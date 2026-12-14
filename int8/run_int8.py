"""
SlimNet true INT8 evaluation with ONNX Runtime on a CPU: NMSE + latency for 3 zero-shot and 9 adapted models.

What is INT8 : every convolution and skip addition of SlimNet (ONNX Runtime QLinearConv / QLinearAdd).
What is FP32 : FFT, LS, derotation, rms scaling, the final residual (input + correction) and re-rotation.

Protocol (same as the Kaggle notebooks):
  test frames 150-299, all users, corrected NMSE; calibration on 512 grids from adaptation frames 0-49;
  latency end to end from the 64 x 80 time-domain LTS repetition to the 64 x 52 complex estimate, batch 1 and 8.

Run:
  python run_int8.py --hdf5 data/trace.hdf5 --zeroshot-dir models/SlimNet --adapted-dir models/SlimNet_Adapted/models --quick
  (remove --quick for the reported numbers)
"""
import argparse, csv, json, os, platform, statistics, sys, time
import numpy as np

# ---------------------------------------------------------------- constants (identical to the notebooks)
TRAIN_SEEDS, ADAPT_SEEDS = [0, 1, 2], [0, 1, 2]
FRAME_START, N_FRAMES, CHUNK = 34, 300, 50
SPLIT_FRAC, VAL_FRAMES, ACTIVE_SNR_DB = 0.5, 20, 5.0
N_ADAPT, N_CAL = 50, 512
CAL_PCTS = [99.99, 99.9]
LAT_PCT = 99.9                     # calibration used for the latency models (speed does not depend on it)
FFT_SIZE, CP_LEN, N_REP = 64, 16, 10
SYM_LEN, FIRST_WIN, IQ_SCALE = 80, 176, 2.0 ** -15
N_USERS, N_ANT, N_SC = 7, 64, 52
BIN_EDGES = [5, 10, 15, 20, 25, 30, 40]
BATCHES = [1, 8]
PILOT_FD = np.array([0,0,0,0,0,0, 1,1,-1,-1,1,1,-1,1,-1,1,1,1,1,1,1,-1,-1,1, 1,-1,1,-1,1,1,1,1, 0,
                     1,-1,-1,1,1,-1,1,-1,1,-1,-1,-1,-1,-1,1,1, -1,-1,1,-1,1,-1,1,1,1,1, 0,0,0,0,0], dtype=np.complex64)
ACTIVE_IDX = np.where(np.abs(PILOT_FD) > 0)[0]
EDGE_NULL = np.r_[0:6, 59:64]
PILOT_SIGN = PILOT_FD[ACTIVE_IDX].real.astype(np.float32)
PAIR = np.diff(ACTIVE_IDX) == 1
OFFS = (ACTIVE_IDX - ACTIVE_IDX[0]).astype(np.float32)
EXPECT_FP32 = {"zero-shot": -22.97, "adapted": -25.52}      # accuracy notebook, used only to check the export


# ---------------------------------------------------------------- data (same processing as the notebooks)
def load_data(path):
    import h5py
    with h5py.File(path, "r") as f:
        ds = f["Data/Pilot_Samples"]
        assert ds.shape[2] == N_USERS and ds.shape[3] == N_ANT and ds.shape[4] == 2240, f"unexpected layout {ds.shape}"
        F = min(N_FRAMES, ds.shape[0] - FRAME_START)
        LS = np.empty((F, N_USERS, N_ANT, N_REP, N_SC), np.complex64)
        s2 = np.empty((F, N_USERS, N_ANT, N_REP), np.float32)
        tot = np.empty_like(s2)
        time_reps = None                                    # raw repetitions of test grids, for latency
        split = int(F * SPLIT_FRAC)
        for s in range(0, F, CHUNK):
            e = min(s + CHUNK, F)
            raw = ds[FRAME_START + s:FRAME_START + e, 0].astype(np.float32) * IQ_SCALE
            Z = (raw[..., 0::2] + 1j * raw[..., 1::2]).astype(np.complex64)
            W = np.stack([Z[..., FIRST_WIN + SYM_LEN * k: FIRST_WIN + SYM_LEN * k + FFT_SIZE] for k in range(N_REP)], axis=3)
            Y = np.fft.fftshift(np.fft.fft(W, axis=-1), axes=-1).astype(np.complex64)
            LS[s:e] = Y[..., ACTIVE_IDX] / PILOT_FD[ACTIVE_IDX]
            s2[s:e] = np.mean(np.abs(Y[..., EDGE_NULL]) ** 2, axis=-1)
            tot[s:e] = np.mean(np.abs(Y[..., ACTIVE_IDX]) ** 2, axis=-1)
            if time_reps is None and e > split:             # CP included: samples [FIRST_WIN-16, FIRST_WIN+64)
                fr = max(split - s, 0)
                time_reps = Z[fr:, :, :, FIRST_WIN - CP_LEN: FIRST_WIN + FFT_SIZE].reshape(-1, N_ANT, SYM_LEN)[:max(BATCHES)].copy()

    sig = np.maximum(tot - s2, 0)
    snr = 10 * np.log10((sig.sum(axis=2) + 1e-30) / (s2.sum(axis=2) + 1e-30))
    active = np.median(snr, axis=-1) > ACTIVE_SNR_DB
    off = ~np.eye(N_REP, dtype=bool)
    REF = np.empty_like(LS)
    for s in range(0, F, CHUNK):
        L = LS[s:s + CHUNK]
        C = L @ np.conj(np.swapaxes(L, -1, -2))
        REF[s:s + CHUNK] = ((np.exp(1j * np.angle(C)) * off).astype(np.complex64) @ L) / (N_REP - 1)
    ref_noise = (s2.sum(axis=-1, keepdims=True) - s2) / float((N_REP - 1) ** 2)

    def grids(lo, hi):
        mask = np.zeros((F, N_USERS), bool); mask[lo:hi] = active[lo:hi]
        fi, ui = np.where(mask)
        return dict(inp=LS[fi, ui].transpose(0, 2, 1, 3).reshape(-1, N_ANT, N_SC),
                    tgt=REF[fi, ui].transpose(0, 2, 1, 3).reshape(-1, N_ANT, N_SC),
                    rn=(52.0 * ref_noise[fi, ui].sum(axis=1)).reshape(-1).astype(np.float64),
                    snr=snr[fi, ui].reshape(-1), user=np.repeat(ui, N_REP), fr=np.repeat(fi, N_REP))

    pool = split - VAL_FRAMES
    adapt, test = grids(0, pool), grids(split, F)
    print(f"frames {F} | calibration pool = frames 0..{N_ADAPT - 1} | test = frames {split}..{F - 1} ({len(test['inp'])} grids)")
    return adapt, test, time_reps


# ---------------------------------------------------------------- signal processing around the network (FP32, numpy)
def derotate(z):
    """z (B, 64, 52) complex64 -> derotated z0 and the rotation that was applied"""
    s = np.angle(np.sum(z[..., 1:] * np.conj(z[..., :-1]) * PAIR, axis=-1, keepdims=True))
    ramp = np.exp(-1j * (s * OFFS)).astype(np.complex64)
    ph = np.angle(np.sum(z * ramp, axis=-1, keepdims=True))
    rot = ramp * np.exp(-1j * ph).astype(np.complex64)
    return z * rot, rot

def prepare(z):
    """LS grids -> network input (B, 2, 64, 52), rms, rotation"""
    z0, rot = derotate(z)
    rms = np.sqrt(np.mean(np.abs(z0) ** 2, axis=(1, 2), keepdims=True))
    rms = np.maximum(rms, 1e-12).astype(np.float32)
    zn = z0 / rms
    return np.stack([zn.real, zn.imag], axis=1).astype(np.float32), rms, rot

def finish(xn, corr, rms, rot):
    y = xn + corr                                            # final residual in FP32
    return ((y[:, 0] + 1j * y[:, 1]) * rms) * np.conj(rot)

def estimate(session, z):
    xn, rms, rot = prepare(z)
    corr = session.run(None, {"x": xn})[0]
    return finish(xn, corr, rms, rot)

def front_end(time_rep):
    """CP removal -> FFT -> active bins x pilot sign (= LS)"""
    y = np.fft.fftshift(np.fft.fft(time_rep[..., CP_LEN:], axis=-1), axes=-1).astype(np.complex64)
    return y[..., ACTIVE_IDX] * PILOT_SIGN


# ---------------------------------------------------------------- NMSE
def nmse(session, test, batch=256):
    out = np.concatenate([estimate(session, test["inp"][i:i + batch]) for i in range(0, len(test["inp"]), batch)])
    err = np.sum(np.abs(out - test["tgt"]) ** 2, axis=(1, 2)).astype(np.float64)
    den = np.maximum(np.sum(np.abs(test["tgt"]) ** 2, axis=(1, 2)).astype(np.float64) - test["rn"], 1e-12)
    ratio = (err - test["rn"]) / den
    db = lambda v: float(10 * np.log10(v)) if v > 0 else float("nan")
    res = {"overall": db(ratio.mean()), "bins": {}, "users": {}}
    for lo, hi in zip(BIN_EDGES[:-1], BIN_EDGES[1:]):
        m = (test["snr"] >= lo) & (test["snr"] < hi)
        if m.sum() >= 20:
            res["bins"][f"{lo}-{hi}"] = db(ratio[m].mean())
    for u in np.unique(test["user"]):
        res["users"][f"user{u}"] = db(ratio[test["user"] == u].mean())
    return res


# ---------------------------------------------------------------- models: load .pt, export ONNX, quantise
def load_models(zeroshot_dir, adapted_dir):
    import torch
    specs = [(f"zeroshot_t{t}", "zero-shot", t, None, os.path.join(zeroshot_dir, f"run_{t}", "best.pt")) for t in TRAIN_SEEDS]
    specs += [(f"adapted_t{t}_a{a}", "adapted", t, a,
               os.path.join(adapted_dir, f"slim_trainseed{t}_full_n{N_ADAPT:03d}_adaptseed{a}.pt"))
              for t in TRAIN_SEEDS for a in ADAPT_SEEDS]
    missing = [p for *_, p in specs if not os.path.exists(p)]
    if missing:
        sys.exit("missing model files:\n  " + "\n  ".join(missing))
    models = {}
    for name, kind, ts, ad, path in specs:
        ck = torch.load(path, map_location="cpu", weights_only=True)
        if kind == "adapted":
            assert (ck["train_seed"], ck["adapt_seed"], ck["n"]) == (ts, ad, N_ADAPT), f"wrong contents in {path}"
        sd = {k: v.numpy().astype(np.float32) for k, v in ck["model"].items() if v.dim() > 0}
        models[name] = dict(kind=kind, ts=ts, ad=ad, sd=sd)
    print(f"loaded {len(models)} models (3 zero-shot + 9 adapted)")
    return models

def export_onnx(sd, path):
    """network correction only (the residual 'input +' is added outside); BatchNorm folded into the 1x1 conv"""
    import onnx
    from onnx import TensorProto, helper, numpy_helper
    nodes, inits = [], []

    def const(name, arr):
        inits.append(numpy_helper.from_array(np.ascontiguousarray(arr, dtype=np.float32), name))
        return name

    def conv(x, out, w, b=None, pads=(0, 0), dil=(1, 1), group=1):
        inputs = [x, const(out + "_w", w)] + ([const(out + "_b", b)] if b is not None else [])
        nodes.append(helper.make_node("Conv", inputs, [out], name=out, kernel_shape=list(w.shape[2:]),
                                      pads=[pads[0], pads[1], pads[0], pads[1]], dilations=list(dil), group=group))
        return out

    def op(kind, inputs, out):
        nodes.append(helper.make_node(kind, inputs, [out], name=out))
        return out

    c = sd["head.weight"].shape[0]
    h = op("Relu", [conv("x", "head", sd["head.weight"], sd["head.bias"])], "head_relu")
    for i, d in enumerate((1, 2, 4)):
        p = f"body.{i}."
        sc = sd[p + "bn.weight"] / np.sqrt(sd[p + "bn.running_var"] + 1e-5)
        w = sd[p + "mix.weight"] * sc[:, None, None, None]
        b = sd[p + "bn.bias"] - sd[p + "bn.running_mean"] * sc
        y = conv(h, f"freq{i}", sd[p + "freq.weight"], pads=(0, 2 * d), dil=(1, d), group=c)
        y = conv(y, f"ant{i}", sd[p + "ant.weight"], pads=(1, 0), group=c)
        y = conv(y, f"mix{i}", w, b)
        h = op("Relu", [op("Add", [h, y], f"add{i}")], f"relu{i}")
    conv(h, "corr", sd["tail.weight"], sd["tail.bias"])

    shape = ["N", 2, N_ANT, N_SC]
    graph = helper.make_graph(nodes, "slimnet", [helper.make_tensor_value_info("x", TensorProto.FLOAT, shape)],
                              [helper.make_tensor_value_info("corr", TensorProto.FLOAT, shape)], inits)
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 17)])
    model.ir_version = 9
    onnx.checker.check_model(model)
    onnx.save(model, path)

def quantize(fp32_path, int8_path, cal_x, pct):
    """static post-training quantisation: per-channel int8 weights, uint8 activations, percentile calibration"""
    from onnxruntime.quantization import (CalibrationDataReader, CalibrationMethod, QuantFormat, QuantType, quantize_static)

    class Reader(CalibrationDataReader):
        def __init__(self):
            self.it = iter([{"x": cal_x[i:i + 64]} for i in range(0, len(cal_x), 64)])
        def get_next(self):
            return next(self.it, None)

    quantize_static(fp32_path, int8_path, Reader(), quant_format=QuantFormat.QDQ, per_channel=True,
                    activation_type=QuantType.QUInt8, weight_type=QuantType.QInt8,
                    calibrate_method=CalibrationMethod.Percentile, extra_options={"CalibPercentile": pct})

def make_session(path, threads, save_optimized=None):
    import onnxruntime as ort
    so = ort.SessionOptions()
    so.intra_op_num_threads = threads
    so.inter_op_num_threads = 1
    so.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
    so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
    if save_optimized:
        so.optimized_model_filepath = save_optimized
    return ort.InferenceSession(path, so, providers=["CPUExecutionProvider"])

def check_int8(path, opt_path):
    """proof that the executed graph is integer: ORT must have fused every convolution into QLinearConv"""
    import onnx
    make_session(path, 1, save_optimized=opt_path)
    ops = [n.op_type for n in onnx.load(opt_path).graph.node]
    counts = {k: ops.count(k) for k in sorted(set(ops))}
    float_ops = [o for o in ops if o in ("Conv", "FusedConv", "Add")]
    ok = counts.get("QLinearConv", 0) == 11 and not float_ops
    return ok, counts


# ---------------------------------------------------------------- latency
def bench(fn, target, min_iters=20, max_iters=2000, warmup=20):
    for _ in range(warmup):
        fn()
    t0 = time.perf_counter(); fn(); one = time.perf_counter() - t0
    iters = int(min(max_iters, max(min_iters, target / max(one, 1e-7))))
    ts = []
    for _ in range(iters):
        t0 = time.perf_counter(); fn(); ts.append((time.perf_counter() - t0) * 1e3)
    ts = np.array(ts)
    return dict(med=float(np.median(ts)), mean=float(ts.mean()), std=float(ts.std(ddof=1)), p10=float(np.percentile(ts, 10)),
                p90=float(np.percentile(ts, 90)), p95=float(np.percentile(ts, 95)), p99=float(np.percentile(ts, 99)), iters=iters)

def pin(threads):
    """i5-1335U: logical CPUs 0-3 are the two P-cores. Pinning avoids jumps between P- and E-cores."""
    try:
        import psutil
        p, total = psutil.Process(), os.cpu_count()
        cpus = {1: [0], 2: [0, 2]}.get(threads, list(range(total)))
        p.cpu_affinity([c for c in cpus if c < total])
        return True
    except Exception as e:
        print("  (CPU pinning not available:", repr(e)[:80], ")")
        return False

def latency_all(models, paths, time_reps, thread_list, target, sweep_target, do_pin):
    rows, sweep = [], []
    for nt in thread_list:
        if do_pin:
            pin(nt)
        ses = make_session(paths["adapted_t0_a0"], nt)
        for bs in BATCHES:
            t = np.resize(time_reps, (bs, N_ANT, SYM_LEN)).astype(np.complex64)
            z = front_end(t)
            xn, rms, rot = prepare(z)
            stages = dict(fft_ls=bench(lambda: front_end(t), target),
                          derot_norm=bench(lambda: prepare(z), target),
                          network=bench(lambda: ses.run(None, {"x": xn}), target),
                          e2e=bench(lambda: estimate(ses, front_end(t)), target))
            r = dict(threads=nt, batch=bs, **{f"{k}_ms": v["med"] for k, v in stages.items()},
                     **{f"e2e_{k}": stages["e2e"][k] for k in ("mean", "std", "p10", "p90", "p95", "p99", "iters")},
                     ms_per_grid=stages["e2e"]["med"] / bs, grids_per_s=1e3 * bs / stages["e2e"]["med"])
            rows.append(r)
            print(f"  threads {nt:2d} batch {bs} | fft+LS {r['fft_ls_ms']:.3f} | derot+norm {r['derot_norm_ms']:.3f} | "
                  f"network {r['network_ms']:.3f} | END-TO-END {r['e2e_ms']:.3f} ms (p95 {r['e2e_p95']:.3f})")
        one = time_reps[:1]
        for name, m in models.items():                        # seed sweep, batch 1
            s = make_session(paths[name], nt)
            res = bench(lambda: estimate(s, front_end(one)), sweep_target)
            sweep.append(dict(model=name, kind=m["kind"], ts=m["ts"], ad=m["ad"], threads=nt, ms=res["med"], p95=res["p95"]))
    return rows, sweep


# ---------------------------------------------------------------- statistics (adaptation seeds averaged first)
def seed_stats(items):
    """items: list of (train_seed, value) -> mean and sample std over training seeds"""
    by = {}
    for ts, v in items:
        by.setdefault(ts, []).append(v)
    v = [statistics.fmean(x) for x in by.values()]
    return statistics.fmean(v), (statistics.stdev(v) if len(v) > 1 else 0.0)


def main():
    DATA_DIR = "data/"
    ZEROSHOT_DIR = "models/SlimNet"
    ADAPTED_DIR = "models/SlimNet_Adapted/models"

    hdf5 = os.path.join(DATA_DIR, "trace-uplink-2022-11-20-16-4-26_1_64x7_0_63_chA_static_NLoS_7node_mob_LoS_half_bar_speed_back_and_forth.hdf5")
    zeroshot_dir = ZEROSHOT_DIR
    adapted_dir = ADAPTED_DIR
    
    ap = argparse.ArgumentParser()
    
    ap.add_argument("--out", default="results_int8")
    ap.add_argument("--threads", type=int, nargs="+", default=sorted({1, 4, os.cpu_count() or 1}))
    ap.add_argument("--no-pin", action="store_true")
    ap.add_argument("--fp32-latency", action="store_true", help="also time FP32 on this CPU (optional reference)")
    ap.add_argument("--quick", action="store_true", help="smoke test: short timings, do not report these")
    args = ap.parse_args()
    target, sweep_target = (0.2, 0.1) if args.quick else (5.0, 2.0)
    os.makedirs(os.path.join(args.out, "onnx"), exist_ok=True)

    import onnxruntime as ort
    env = dict(cpu=platform.processor(), logical_cpus=os.cpu_count(), os=platform.platform(), python=platform.python_version(),
               numpy=np.__version__, onnxruntime=ort.__version__)
    print(json.dumps(env, indent=2))

    models = load_models(zeroshot_dir, adapted_dir)
    adapt, test, time_reps = load_data(hdf5)

    pool = np.where(adapt["fr"] < N_ADAPT)[0]
    cal_idx = np.random.RandomState(0).permutation(pool)[:N_CAL]       # same grids as the notebooks
    cal_x = prepare(adapt["inp"][cal_idx])[0]

    # ---- export, quantise, verify, NMSE ----
    nmse_res, quant_s, paths, fp32_paths, sizes = {}, [], {}, {}, {}
    for name, m in models.items():
        fp32 = os.path.join(args.out, "onnx", f"{name}_fp32.onnx")
        export_onnx(m["sd"], fp32)
        fp32_paths[name] = fp32
        nmse_res[name] = {"fp32 check": nmse(make_session(fp32, os.cpu_count()), test)}
        for pct in CAL_PCTS:
            int8 = os.path.join(args.out, "onnx", f"{name}_int8_{pct}.onnx")
            t0 = time.perf_counter(); quantize(fp32, int8, cal_x, pct); quant_s.append(time.perf_counter() - t0)
            ok, counts = check_int8(int8, int8.replace(".onnx", "_optimized.onnx"))
            if not ok:
                sys.exit(f"{int8}: graph is NOT fully integer after optimisation: {counts}")
            nmse_res[name][f"int8 {pct}"] = nmse(make_session(int8, os.cpu_count()), test)
            if pct == LAT_PCT:
                paths[name], sizes[name] = int8, os.path.getsize(int8)
        print(f"{name:14s} | " + " | ".join(f"{k} {v['overall']:7.2f}" for k, v in nmse_res[name].items()))
    print("integer graph verified for every INT8 model:", counts)

    def group(kind, key, get):
        return seed_stats([(m["ts"], get(nmse_res[n][key])) for n, m in models.items() if m["kind"] == kind])

    print("\nexport check (FP32 ONNX vs accuracy notebook)")
    for kind, expect in EXPECT_FP32.items():
        mu, _ = group(kind, "fp32 check", lambda r: r["overall"])
        print(f"  {kind:10s} {mu:7.2f} dB (notebook {expect:.2f})" + ("" if abs(mu - expect) < 0.1 else "   <-- MISMATCH, do not report"))

    print("\nTABLE 1 - TRUE INT8 NMSE (dB), mean +- std over training seeds")
    summary = {}
    for kind in ("zero-shot", "adapted"):
        for pct in CAL_PCTS:
            mu, sg = group(kind, f"int8 {pct}", lambda r: r["overall"])
            summary[f"{kind} int8 {pct}"] = dict(mean=mu, std=sg)
            print(f"  {kind:10s} {pct:6} pct : {mu:7.2f} +- {sg:.2f}")
    for field, title in (("bins", "TABLE 2 - per SNR bin"), ("users", "TABLE 3 - per user")):
        print(f"\n{title} (dB)")
        keys = list(next(iter(nmse_res.values()))[f"int8 {LAT_PCT}"][field])
        print(f"  {'model, calibration':24s} " + " ".join(f"{k:>14s}" for k in keys))
        for kind in ("zero-shot", "adapted"):
            for pct in CAL_PCTS:
                cells = [group(kind, f"int8 {pct}", lambda r: r[field][k]) for k in keys]
                print(f"  {kind + ' ' + str(pct):24s} " + " ".join(f"{m:7.2f}+-{s:4.2f}" for m, s in cells))

    # ---- latency ----
    print("\nLATENCY (median ms), true INT8, adapted model train 0 adapt 0")
    rows, sweep = latency_all(models, paths, time_reps, args.threads, target, sweep_target, not args.no_pin)
    print("\nTABLE 4 - batch-1 end-to-end latency over all models (ms), mean +- std over training seeds")
    sweep_summary = []
    for nt in args.threads:
        for kind in ("zero-shot", "adapted"):
            mu, sg = seed_stats([(r["ts"], r["ms"]) for r in sweep if r["threads"] == nt and r["kind"] == kind])
            sweep_summary.append(dict(kind=kind, threads=nt, mean=mu, std=sg))
            print(f"  {kind:10s} threads {nt:2d} : {mu:.3f} +- {sg:.3f}")
    fp32_rows = []
    if args.fp32_latency:
        print("\nFP32 reference on this CPU")
        fp32_rows, _ = latency_all({"adapted_t0_a0": models["adapted_t0_a0"]}, fp32_paths, time_reps, args.threads,
                                   target, sweep_target, not args.no_pin)

    offline = dict(quantisation_s_median=statistics.median(quant_s), int8_weight_bytes=2128,
                   onnx_file_bytes=int(statistics.median(sizes.values())))
    print("\nOFFLINE:", offline)

    with open(os.path.join(args.out, "nmse_runs.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["model", "kind", "train_seed", "adapt_seed", "variant", "nmse_db"])
        for n, m in models.items():
            for k, v in nmse_res[n].items():
                w.writerow([n, m["kind"], m["ts"], "" if m["ad"] is None else m["ad"], k, v["overall"]])
    with open(os.path.join(args.out, "latency.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(args.out, "results.json"), "w") as f:
        json.dump(dict(env=env, quick=args.quick, pinned=not args.no_pin, nmse=nmse_res, nmse_summary=summary, latency=rows,
                       sweep=sweep, sweep_summary=sweep_summary, fp32_latency=fp32_rows, offline=offline), f, indent=2)
    print("\nsaved to", args.out + ("   (QUICK run: do not report these timings)" if args.quick else ""))


if __name__ == "__main__":
    main()
