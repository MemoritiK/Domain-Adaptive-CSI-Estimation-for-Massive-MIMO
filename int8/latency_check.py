"""
Latency only: LS, LMMSE (NumPy), SlimNet FP32 and INT8 (ONNX Runtime) on the same CPU. Reuses the ONNX models that run_int8.py already made (results_int8/onnx); no NMSE, no quantisation, no PyTorch.
Put this file next to run_int8.py.

  python latency_only.py --hdf5 data/trace.hdf5

Everything is measured in several rounds with pauses, FP32 and INT8 alternating, so drift and background load become visible.
"""
import argparse, json, os, statistics, time
import numpy as np
import run_int8 as r


def load_time_reps(path):
    import h5py
    with h5py.File(path, "r") as f:
        ds = f["Data/Pilot_Samples"]
        split = int(min(r.N_FRAMES, ds.shape[0] - r.FRAME_START) * r.SPLIT_FRAC)
        raw = ds[r.FRAME_START + split: r.FRAME_START + split + 2, 0].astype(np.float32) * r.IQ_SCALE
    z = (raw[..., 0::2] + 1j * raw[..., 1::2]).astype(np.complex64)
    return z[..., r.FIRST_WIN - r.CP_LEN: r.FIRST_WIN + r.FFT_SIZE].reshape(-1, r.N_ANT, r.SYM_LEN)[:max(r.BATCHES)].copy()


# ---- LMMSE (ramp-compensated), NumPy, single precision; same maths as the notebooks ----
def make_lmmse():
    """cost does not depend on the covariance values, so a random positive-definite matrix is used (as in the cost notebook)"""
    rs = np.random.RandomState(0)
    A = rs.randn(52, 52) + 1j * rs.randn(52, 52)
    lam, U = np.linalg.eigh(A @ A.conj().T / 52)
    lam, U = lam.astype(np.float32), U.astype(np.complex64)
    return lam, np.conj(U), np.ascontiguousarray(U.T)

def fft_ls_noise(t):
    """LMMSE front end: LS plus the noise power on the 11 null bins"""
    y = np.fft.fftshift(np.fft.fft(t[..., r.CP_LEN:], axis=-1), axes=-1).astype(np.complex64)
    return y[..., r.ACTIVE_IDX] * r.PILOT_SIGN, np.mean(np.abs(y[..., r.EDGE_NULL]) ** 2, axis=-1)

def lmmse_core(zd, rot, s2a, lam, Uc, UT):
    p = np.maximum(np.mean(np.abs(zd) ** 2, axis=-1) - s2a, 1e-2 * s2a + 1e-30)
    d = lam / (lam + (s2a / p)[..., None] + 1e-12)
    return (((zd @ Uc) * d) @ UT) * np.conj(rot)

def lmmse(t, L):
    z, s2a = fft_ls_noise(t)
    zd, rot = r.derotate(z)
    return lmmse_core(zd, rot, s2a, *L)


def high_priority():
    try:
        import psutil
        psutil.Process().nice(psutil.HIGH_PRIORITY_CLASS if os.name == "nt" else -10)
        return True
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results_int8")
    ap.add_argument("--threads", type=int, nargs="+", default=[1, 4])
    ap.add_argument("--rounds", type=int, default=5)
    ap.add_argument("--seconds", type=float, default=3.0, help="time per measurement")
    ap.add_argument("--pause", type=float, default=30.0, help="cooling pause between rounds (s)")
    ap.add_argument("--no-pin", action="store_true")
    args = ap.parse_args()

    names = [f"zeroshot_t{t}" for t in r.TRAIN_SEEDS] + [f"adapted_t{t}_a{a}" for t in r.TRAIN_SEEDS for a in r.ADAPT_SEEDS]
    path = lambda n, prec: os.path.join(args.results, "onnx", f"{n}_fp32.onnx" if prec == "fp32" else f"{n}_int8_{r.LAT_PCT}.onnx")
    missing = [path(n, p) for n in names for p in ("int8", "fp32") if not os.path.exists(path(n, p))]
    assert not missing, f"run run_int8.py first, missing e.g. {missing[0]}"
    hdf5 = os.path.join("data/", "trace-uplink-2022-11-20-16-4-26_1_64x7_0_63_chA_static_NLoS_7node_mob_LoS_half_bar_speed_back_and_forth.hdf5")

    reps = load_time_reps(hdf5)
    from threadpoolctl import threadpool_limits
    L = make_lmmse()
    METHODS = ["LS", "LMMSE", "SlimNet FP32", "SlimNet INT8"]
    print("high priority:", high_priority())
    main_model = "adapted_t0_a0"
    rec, sweep = {}, {}
    for rnd in range(args.rounds):
        if rnd:
            time.sleep(args.pause)
        r.bench(lambda: r.prepare(r.front_end(reps)), 5.0)    # warm the CPU up after the pause
        for nt in args.threads:
            if not args.no_pin:
                r.pin(nt)
            threadpool_limits(limits=min(nt, os.cpu_count()))   # NumPy / BLAS threads, never above the core count
            for k in range(len(METHODS)):
                method = METHODS[(k + rnd) % len(METHODS)]    # rotate the order every round
                ses = r.make_session(path(main_model, "fp32" if "FP32" in method else "int8"), nt) if "SlimNet" in method else None
                for bs in r.BATCHES:
                    t = np.resize(reps, (bs, r.N_ANT, r.SYM_LEN)).astype(np.complex64)
                    none = dict(med=0.0, p95=0.0)
                    if method == "LS":
                        m = dict(fft_ls=r.bench(lambda: r.front_end(t), args.seconds / 3), derot_norm=none, core=none,
                                 e2e=r.bench(lambda: r.front_end(t), args.seconds))
                    elif method == "LMMSE":
                        z, s2a = fft_ls_noise(t)
                        zd, rot = r.derotate(z)
                        m = dict(fft_ls=r.bench(lambda: fft_ls_noise(t), args.seconds / 3),
                                 derot_norm=r.bench(lambda: r.derotate(z), args.seconds / 3),
                                 core=r.bench(lambda: lmmse_core(zd, rot, s2a, *L), args.seconds),
                                 e2e=r.bench(lambda: lmmse(t, L), args.seconds))
                    else:
                        z = r.front_end(t)
                        xn = r.prepare(z)[0]
                        m = dict(fft_ls=r.bench(lambda: r.front_end(t), args.seconds / 3),
                                 derot_norm=r.bench(lambda: r.prepare(z), args.seconds / 3),
                                 core=r.bench(lambda: ses.run(None, {"x": xn}), args.seconds),
                                 e2e=r.bench(lambda: r.estimate(ses, r.front_end(t)), args.seconds))
                    rec.setdefault((method, nt, bs), []).append(m)
            one = reps[:1]                                    # all 12 INT8 models, random order each round
            for i in np.random.RandomState(rnd).permutation(len(names)):
                ses = r.make_session(path(names[i], "int8"), nt)
                sweep.setdefault((names[i], nt), []).append(
                    r.bench(lambda: r.estimate(ses, r.front_end(one)), args.seconds / 3)["med"])
        print(f"round {rnd + 1}/{args.rounds} done")

    med = statistics.median
    rows = []
    print(f"\nEND-TO-END latency on one CPU, SlimNet = {main_model} (ms): median over {args.rounds} rounds")
    print(f"{'method':13s} {'thr':>3s} {'batch':>5s} | {'fft+LS':>7s} {'derot':>7s} {'core':>7s} | {'END-TO-END':>10s} {'min':>7s} {'max':>7s} {'p95':>7s}")
    for (method, nt, bs), ms in sorted(rec.items(), key=lambda kv: (kv[0][2], kv[0][1], METHODS.index(kv[0][0]))):
        e = [m["e2e"]["med"] for m in ms]
        row = dict(method=method, threads=nt, batch=bs, **{f"{k}_ms": med(m[k]["med"] for m in ms) for k in ms[0]},
                   e2e_min=min(e), e2e_max=max(e), e2e_p95=med(m["e2e"]["p95"] for m in ms), rounds=e)
        row["stable"] = (max(e) - min(e)) / row["e2e_ms"] <= 0.10
        rows.append(row)
        print(f"{method:13s} {nt:3d} {bs:5d} | {row['fft_ls_ms']:7.3f} {row['derot_norm_ms']:7.3f} {row['core_ms']:7.3f} | "
              f"{row['e2e_ms']:10.3f} {min(e):7.3f} {max(e):7.3f} {row['e2e_p95']:7.3f}" + ("" if row["stable"] else "  UNSTABLE"))
    print("\nINT8 batch 1, all models (ms), mean +- std over training seeds")
    summary = []
    for nt in args.threads:
        for kind, prefix in (("zero-shot", "zeroshot"), ("adapted", "adapted")):
            mu, sg = r.seed_stats([(n.split("_")[1], med(sweep[n, nt])) for n in names if n.startswith(prefix)])
            summary.append(dict(kind=kind, threads=nt, mean=mu, std=sg))
            print(f"  {kind:10s} threads {nt} : {mu:.3f} +- {sg:.3f}")

    out = os.path.join(args.results, "latency_only.json")
    with open(out, "w") as f:
        json.dump(dict(rows=rows, sweep_summary=summary, sweep={f"{n}|{t}": v for (n, t), v in sweep.items()},
                       pinned=not args.no_pin, rounds=args.rounds), f, indent=2)
    print("saved", out)


if __name__ == "__main__":
    main()
