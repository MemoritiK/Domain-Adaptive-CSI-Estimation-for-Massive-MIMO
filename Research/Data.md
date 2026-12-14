# Data

## Training

### 1. Overall Mean NMSE — Clean Condition

| Seed | arm1_none (dB) |
| --- | --- |
| 0 | −24.81 |
| 1 | −23.44 |
| 2 | −24.18 |
| **Mean ± Std** | **−24.14 ± 0.69** |

### 2. Detailed NMSE — Clean Condition

| SNR (dB) | arm1_none (Mean ± Std) |
| --- | --- |
| 0 | −6.96 ± 0.83 |
| 5 | −12.39 ± 0.91 |
| 10 | −17.42 ± 0.74 |
| 15 | −22.44 ± 0.61 |
| 20 | −27.42 ± 0.62 |
| 25 | −32.06 ± 0.64 |
| 30 | −35.92 ± 0.60 |
| 35 | −38.53 ± 0.57 |

### 3. Best Validation NMSE

| Seed | Best Validation NMSE (dB) |
| --- | --- |
| 0 | −24.79 |
| 1 | −23.52 |
| 2 | −24.18 |
| **Mean ± Std** | **−24.16 ± 0.64** |

## Adaptation for Dataset 1

### 1. Overall NMSE

| Method | Mean NMSE (dB) |
| --- | --- |
| LS | −18.62 |
| Zero-shot | −22.97 ± 0.50 |
| Adapted | **−25.52 ± 0.23** |
| Adaptation gain | **2.55 dB** |

### 2. Adaptation Across Training Seeds

| Training seed | Zero-shot (dB) | Adapted (dB) | Adapt-seed Std | Gain (dB) |
| --- | --- | --- | --- | --- |
| 0 | −23.01 | −25.47 | 0.01 | 2.46 |
| 1 | −22.46 | −25.31 | 0.01 | 2.86 |
| 2 | −23.45 | −25.76 | 0.00 | 2.32 |
| **Mean ± Std** | **−22.97 ± 0.50** | **−25.52 ± 0.23** | — | **2.55 ± 0.27** |

### 3. NMSE by SNR and User

**(a) NMSE by SNR range**

| SNR bin (dB) | LS (dB) | Zero-shot (dB) | Adapted (Mean ± Std) |
| --- | --- | --- | --- |
| 15–20 | −15.58 | −20.80 | −22.51 ± 0.19 |
| 20–25 | −18.73 | −23.20 | −25.99 ± 0.18 |
| 25–30 | −21.78 | −24.50 | −28.26 ± 0.24 |
| 30–40 | −23.79 | −26.02 | −30.54 ± 0.23 |

**(b) NMSE by user**

| User | LS (dB) | Zero-shot (dB) | Adapted (Mean ± Std) |
| --- | --- | --- | --- |
| 0 | −14.85 | −20.38 | −21.88 ± 0.26 |
| 1 | −20.34 | −24.34 | −27.59 ± 0.21 |
| 2 | −18.33 | −22.89 | −25.52 ± 0.20 |
| 3 | −16.47 | −21.26 | −23.25 ± 0.18 |
| 4 | −22.26 | −24.42 | −28.55 ± 0.34 |
| 5 | −21.85 | −24.37 | −28.03 ± 0.30 |
| 6 | −23.56 | −25.90 | −30.34 ± 0.27 |

## Adaptation for Dataset 2

### 1. Overall NMSE 

| Method | Mean NMSE (dB) |
| --- | --- |
| LS | −19.79 |
| Zero-shot | −23.52 ± 0.50 |
| Adapted | **−26.98 ± 0.36** |
| Adaptation gain | **3.46 dB** |

### 2. Adaptation Across Training Seeds

| Training seed | Zero-shot (dB) | Adapted (dB) | Adapt-seed Std | Gain (dB) |
| --- | --- | --- | --- | --- |
| 0 | −23.53 | −27.04 | 0.02 | 3.51 |
| 1 | −23.01 | −26.58 | 0.02 | 3.57 |
| 2 | −24.01 | −27.30 | 0.01 | 3.29 |
| **Mean ± Std** | **−23.52 ± 0.50** | **−26.98 ± 0.36** | — | **3.46 ± 0.14** |

### 3. NMSE by SNR and User

**(a) NMSE by SNR range**

| SNR bin (dB) | LS (dB) | Zero-shot (dB) | Adapted (Mean ± Std) |
| --- | --- | --- | --- |
| 15–20 | −17.10 | −21.86 | **−24.46 ± 0.32** |
| 20–25 | −18.84 | −22.61 | **−25.85 ± 0.31** |
| 25–30 | −22.59 | −25.37 | **−30.02 ± 0.33** |
| 30–40 | −23.40 | −25.93 | **−30.74 ± 0.34** |

**(b) NMSE by user**

| User | LS (dB) | Zero-shot (dB) | Adapted (Mean ± Std) |
| --- | --- | --- | --- |
| 0 | −17.10 | −21.92 | −24.48 ± 0.37 |
| 1 | −20.27 | −23.90 | −27.35 ± 0.31 |
| 2 | −18.60 | −22.02 | −25.29 ± 0.41 |
| 3 | −18.18 | −22.27 | −25.42 ± 0.33 |
| 4 | −22.64 | −25.17 | −30.13 ± 0.40 |
| 5 | −22.86 | −25.62 | −30.17 ± 0.36 |
| 6 | −22.98 | −25.83 | −30.57 ± 0.41 |

## Cross-Session Comparison

The four tables are internally consistent in presentation. Here they are in clean, paper-ready Markdown format.

### Table 1. Corrected NMSE (dB), lower is better

| Method | Test D1 | Test D2 |
| --- | --- | --- |
| LS | −18.62 | −19.79 |
| LMMSE (cov. D1) | −23.45 | −23.76 |
| LMMSE (cov. D2) | −22.57 | −22.84 |
| SlimNet zero-shot | −22.97 ± 0.50 | −23.52 ± 0.50 |
| SlimNet adapted on D1 | −25.52 ± 0.23 | −26.69 ± 0.28 |
| SlimNet adapted on D2 | −25.65 ± 0.33 | −26.98 ± 0.36 |

### Table 2. Cross-session summary (dB), paired by training seed

Positive gain is better; cross minus same compares cross-session and same-session adaptation.

| Test | Gain same-session | Gain cross-session | Cross minus same |
| --- | --- | --- | --- |
| D1 | 2.54 ± 0.28 | 2.67 ± 0.17 | −0.13 ± 0.15 |
| D2 | 3.46 ± 0.15 | 3.17 ± 0.32 | 0.29 ± 0.25 |

### Table 3a. Per-SNR-bin NMSE on test D1 (dB)

| Method | 15–20 | 20–25 | 25–30 | 30–40 |
| --- | --- | --- | --- | --- |
| LS | −15.58 | −18.73 | −21.78 | −23.79 |
| LMMSE (cov. D1) | −22.28 | −23.46 | −24.10 | −24.92 |
| LMMSE (cov. D2) | −21.27 | −22.36 | −23.39 | −24.53 |
| SlimNet zero-shot | −20.80 | −23.20 | −24.50 | −26.02 |
| SlimNet adapted on D1 | −22.51 | −25.99 | −28.26 | −30.54 |
| SlimNet adapted on D2 | −22.64 | −26.11 | −28.40 | −30.68 |

### Table 3b. Per-SNR-bin NMSE on test D2 (dB)

| Method | 15–20 | 20–25 | 25–30 | 30–40 |
| --- | --- | --- | --- | --- |
| LS | −17.10 | −18.84 | −22.59 | −23.40 |
| LMMSE (cov. D1) | −23.29 | −23.40 | −24.26 | −24.45 |
| LMMSE (cov. D2) | −21.97 | −22.33 | −23.67 | −24.07 |
| SlimNet zero-shot | −21.86 | −22.61 | −25.37 | −25.93 |
| SlimNet adapted on D1 | −24.14 | −25.55 | −29.80 | −30.59 |
| SlimNet adapted on D2 | −24.46 | −25.85 | −30.02 | −30.74 |

*Note: Table 3a and 3b are labeled separately to avoid repeating the same table number. Retain the stated mean ± standard deviation convention for the summary results.*


## Cross-User Adaptation

| Config. | Adaptation users | Test users | Evaluation |
| --- | --- | --- | --- |
| A | 0, 1, 2, 3 | 4, 5, 6 | Cross-user |
| B | 4, 5, 6 | 0, 1, 2, 3 | Cross-user |
| C | 0, 1, 2, 3 | 0, 1, 2, 3 | Same-user |
| D | 4, 5, 6 | 4, 5, 6 | Same-user |
| E | 0, 2, 5, 6 | 1, 3, 4 | Cross-user |
| F | 1, 3, 4 | 0, 2, 5, 6 | Cross-user |
| G | 0, 2, 5, 6 | 0, 2, 5, 6 | Same-user |
| H | 1, 3, 4 | 1, 3, 4 | Same-user |

The paired comparisons are particularly useful:

- A vs D: identical test users \[4, 5, 6].
- B vs C: identical test users \[0, 1, 2, 3].
- E vs H: identical test users \[1, 3, 4].
- F vs G: identical test users \[0, 2, 5, 6].
- 

### Overall adaptation results

| Config. | Adaptation type | LS | Zero-shot | Adapted | Gain |
| --- | --- | --- | --- | --- | --- |
| A | Cross-user | −22.50 | −24.84 ± 0.58 | −28.58 ± 0.39 | 3.75 ± 0.19 |
| B | Cross-user | −17.03 | −21.96 ± 0.47 | −23.74 ± 0.24 | 1.78 ± 0.25 |
| C | Same-user | −17.03 | −21.96 ± 0.47 | −24.51 ± 0.14 | 2.55 ± 0.33 |
| D | Same-user | −22.50 | −24.84 ± 0.58 | −28.88 ± 0.34 | 4.04 ± 0.26 |
| E | Cross-user | −19.00 | −23.07 ± 0.51 | −25.73 ± 0.25 | 2.66 ± 0.26 |
| F | Cross-user | −18.36 | −22.90 ± 0.49 | −25.19 ± 0.24 | 2.29 ± 0.29 |
| G | Same-user | −18.36 | −22.90 ± 0.49 | −25.30 ± 0.28 | 2.40 ± 0.21 |
| H | Same-user | −19.00 | −23.07 ± 0.51 | −25.78 ± 0.20 | 2.70 ± 0.33 |

### Paired cross-user transfer results

| Comparison | Test users | Cross-user gain | Same-user gain | Cross/same gain |
| --- | --- | --- | --- | --- |
| A vs D | \[4, 5, 6] | 3.75 ± 0.19 | 4.04 ± 0.26 | 0.93 ± 0.02 |
| B vs C | \[0, 1, 2, 3] | 1.78 ± 0.25 | 2.55 ± 0.33 | 0.70 ± 0.03 |
| E vs H | \[1, 3, 4] | 2.66 ± 0.26 | 2.70 ± 0.33 | 0.99 ± 0.04 |
| F vs G | \[0, 2, 5, 6] | 2.29 ± 0.29 | 2.40 ± 0.21 | 0.95 ± 0.04 |

## BER - Dataset 1

This is the BER evaluation for test D1, and it adds an important practical dimension to your NMSE adaptation results: whether improved channel estimation actually translates into better communication performance.

### Table 1. BER on D1 test frames

Frames ≥ 184 · 1,737 frames · Mean ± standard deviation across training seeds

| Method | 8 antennas | 16 antennas | 32 antennas | 64 antennas |
| --- | --- | --- | --- | --- |
| LS (10 rep) | 3.188e−02 | 2.067e−03 | 1.345e−04 | 2.210e−05 |
| LS (1 rep) | 4.991e−02 | 4.148e−03 | 3.699e−04 | 4.649e−05 |
| LMMSE freq-domain (1 rep) | 3.803e−02 | 2.779e−03 | 3.485e−04 | 5.617e−05 |
| LMMSE ramp-comp (cov. D1) | 3.365e−02 | 2.411e−03 | 1.475e−04 | 2.467e−05 |
| LMMSE ramp-comp (cov. D2) | 3.472e−02 | 2.516e−03 | 1.585e−04 | 2.593e−05 |
| SlimNet zero-shot | 3.173e−02 ± 3.2e−03 | 1.919e−03 ± 4.8e−04 | 1.097e−04 ± 4.9e−05 | 1.434e−05 ± 7.4e−06 |
| SlimNet adapted on D1 | 2.682e−02 ± 1.5e−04 | 1.334e−03 ± 3.9e−05 | 7.839e−05 ± 1.2e−05 | 9.284e−06 ± 1.5e−06 |
| SlimNet adapted on D2 | 2.653e−02 ± 3.1e−04 | 1.303e−03 ± 5.3e−05 | 7.469e−05 ± 1.2e−05 | 9.303e−06 ± 1.6e−06 |

### Table 2. BER ratio to LS (1 repetition)

95% bootstrap confidence intervals over frames · Below 1 indicates improvement

| Method | 8 antennas | 16 antennas | 32 antennas | 64 antennas |
| --- | --- | --- | --- | --- |
| LS (10 rep) | 0.639 \[0.633, 0.645] | 0.498 \[0.483, 0.514] | 0.364 \[0.342, 0.385] | 0.475 \[0.427, 0.525] |
| LMMSE freq-domain (1 rep) | 0.762 \[0.757, 0.767] | 0.670 \[0.653, 0.686] | 0.942 \[0.909, 0.974] | 1.208 \[1.124, 1.302] |
| LMMSE ramp-comp (cov. D1) | 0.674 \[0.669, 0.680] | 0.581 \[0.566, 0.596] | 0.399 \[0.381, 0.415] | 0.531 \[0.485, 0.574] |
| LMMSE ramp-comp (cov. D2) | 0.696 \[0.690, 0.701] | 0.607 \[0.591, 0.621] | 0.428 \[0.411, 0.445] | 0.558 \[0.512, 0.602] |
| SlimNet zero-shot | 0.636 \[0.631, 0.641] | 0.463 \[0.451, 0.474] | 0.297 \[0.282, 0.313] | 0.308 \[0.272, 0.345] |
| SlimNet adapted on D1 | 0.537 \[0.532, 0.543] | 0.322 \[0.309, 0.334] | 0.212 \[0.199, 0.225] | 0.200 \[0.172, 0.228] |
| SlimNet adapted on D2 | 0.532 \[0.526, 0.537] | 0.314 \[0.301, 0.327] | 0.202 \[0.189, 0.215] | 0.200 \[0.171, 0.230] |

### Table 3. BER ratio to SlimNet zero-shot

95% bootstrap confidence intervals over frames · Below 1 indicates improvement

| Method | 8 antennas | 16 antennas | 32 antennas | 64 antennas |
| --- | --- | --- | --- | --- |
| LS (10 rep) | 1.005 \[0.997, 1.012] | 1.077 \[1.052, 1.103] | 1.226 \[1.154, 1.299] | 1.542 \[1.339, 1.796] |
| LS (1 rep) | 1.573 \[1.560, 1.586] | 2.161 \[2.110, 2.217] | 3.373 \[3.196, 3.552] | 3.243 \[2.895, 3.678] |
| LMMSE freq-domain (1 rep) | 1.198 \[1.190, 1.207] | 1.448 \[1.419, 1.477] | 3.177 \[2.987, 3.368] | 3.918 \[3.444, 4.488] |
| LMMSE ramp-comp (cov. D1) | 1.060 \[1.054, 1.067] | 1.256 \[1.234, 1.280] | 1.345 \[1.283, 1.411] | 1.721 \[1.514, 1.973] |
| LMMSE ramp-comp (cov. D2) | 1.094 \[1.087, 1.101] | 1.311 \[1.288, 1.336] | 1.445 \[1.379, 1.516] | 1.809 \[1.594, 2.066] |
| SlimNet adapted on D1 | 0.845 \[0.841, 0.849] | 0.695 \[0.680, 0.709] | 0.715 \[0.691, 0.738] | 0.648 \[0.581, 0.711] |
| SlimNet adapted on D2 | 0.836 \[0.832, 0.840] | 0.679 \[0.663, 0.694] | 0.681 \[0.658, 0.704] | 0.649 \[0.578, 0.716] |

## BER - Dataset 2

### Table 1. BER on D2 test frames

Frames ≥ 186 · 732 frames · Mean ± standard deviation across training seeds

| Method | 8 antennas | 16 antennas | 32 antennas | 64 antennas |
| --- | --- | --- | --- | --- |
| LS (10 rep) | 1.199e−01 | 1.763e−02 | 8.731e−04 | 3.604e−04 |
| LS (1 rep) | 1.362e−01 | 2.292e−02 | 1.563e−03 | 5.713e−04 |
| LMMSE freq-domain (1 rep) | 1.353e−01 | 2.125e−02 | 1.447e−03 | 6.449e−04 |
| LMMSE ramp-comp (cov. D1) | 1.191e−01 | 1.760e−02 | 8.837e−04 | 3.169e−04 |
| LMMSE ramp-comp (cov. D2) | 1.227e−01 | 1.912e−02 | 9.856e−04 | 3.672e−04 |
| SlimNet zero-shot | 1.101e−01 ± 4.3e−03 | 1.396e−02 ± 1.7e−03 | 5.773e−04 ± 2.5e−04 | 1.900e−04 ± 8.3e−05 |
| SlimNet adapted on D1 | 1.028e−01 ± 5.2e−04 | 1.160e−02 ± 1.5e−04 | 3.724e−04 ± 3.2e−05 | 1.227e−04 ± 1.0e−05 |
| SlimNet adapted on D2 | 1.026e−01 ± 1.1e−03 | 1.154e−02 ± 2.4e−04 | 3.610e−04 ± 2.8e−05 | 1.213e−04 ± 9.2e−06 |

### Table 2. BER ratio to LS (1 repetition)

95% bootstrap confidence intervals over frames · Below 1 indicates improvement

| Method | 8 antennas | 16 antennas | 32 antennas | 64 antennas |
| --- | --- | --- | --- | --- |
| LS (10 rep) | 0.880 \[0.875, 0.885] | 0.769 \[0.762, 0.776] | 0.559 \[0.541, 0.576] | 0.631 \[0.603, 0.657] |
| LMMSE freq-domain (1 rep) | 0.993 \[0.985, 1.001] | 0.927 \[0.917, 0.937] | 0.926 \[0.900, 0.950] | 1.129 \[1.074, 1.182] |
| LMMSE ramp-comp (cov. D1) | 0.874 \[0.870, 0.879] | 0.768 \[0.762, 0.774] | 0.565 \[0.550, 0.580] | 0.555 \[0.534, 0.576] |
| LMMSE ramp-comp (cov. D2) | 0.901 \[0.897, 0.905] | 0.834 \[0.828, 0.840] | 0.631 \[0.617, 0.644] | 0.643 \[0.623, 0.662] |
| SlimNet zero-shot | 0.808 \[0.803, 0.813] | 0.609 \[0.602, 0.616] | 0.369 \[0.357, 0.381] | 0.333 \[0.314, 0.350] |
| SlimNet adapted on D1 | 0.754 \[0.750, 0.759] | 0.506 \[0.498, 0.514] | 0.238 \[0.227, 0.249] | 0.215 \[0.197, 0.233] |
| SlimNet adapted on D2 | 0.753 \[0.748, 0.758] | 0.503 \[0.496, 0.511] | 0.231 \[0.219, 0.242] | 0.212 \[0.194, 0.230] |

### Table 3. BER ratio to SlimNet zero-shot

95% bootstrap confidence intervals over frames · Below 1 indicates improvement

| Method | 8 antennas | 16 antennas | 32 antennas | 64 antennas |
| --- | --- | --- | --- | --- |
| LS (10 rep) | 1.089 \[1.083, 1.095] | 1.263 \[1.249, 1.276] | 1.512 \[1.454, 1.570] | 1.897 \[1.784, 2.021] |
| LS (1 rep) | 1.238 \[1.230, 1.245] | 1.642 \[1.625, 1.660] | 2.708 \[2.622, 2.797] | 3.007 \[2.858, 3.181] |
| LMMSE freq-domain (1 rep) | 1.229 \[1.219, 1.239] | 1.522 \[1.502, 1.542] | 2.507 \[2.419, 2.598] | 3.395 \[3.190, 3.604] |
| LMMSE ramp-comp (cov. D1) | 1.082 \[1.077, 1.087] | 1.261 \[1.250, 1.272] | 1.531 \[1.480, 1.580] | 1.668 \[1.585, 1.759] |
| LMMSE ramp-comp (cov. D2) | 1.115 \[1.110, 1.121] | 1.369 \[1.357, 1.382] | 1.707 \[1.653, 1.764] | 1.933 \[1.831, 2.042] |
| SlimNet adapted on D1 | 0.934 \[0.931, 0.936] | 0.831 \[0.825, 0.836] | 0.645 \[0.625, 0.663] | 0.646 \[0.614, 0.678] |
| SlimNet adapted on D2 | 0.932 \[0.930, 0.935] | 0.826 \[0.820, 0.832] | 0.625 \[0.603, 0.644] | 0.638 \[0.605, 0.670] |

# Efficiency of Methods

## Summary comparison

SlimNet (FP32) stores less than LMMSE but needs about 3 times the estimator FLOPs. At batch 1 it is 1.6 to 3.9 times slower than LMMSE. LS is the cheapest on every cost measure.

| Measure (per 64 × 52 grid) | LS | LMMSE | SlimNet |
| --- | --- | --- | --- |
| Stored model data (bytes) | 0 | 22,048 | 5,128 |
| Estimator MACs | 0 | 1,465,216 | 4,119,552 |
| Estimator FLOPs | 0 | 2,937,216 | 8,851,456 |
| End-to-end FLOPs | 129,536 | 3,066,752 | 8,980,992 |
| Offline step per site | None | Covariance, 1.20 s on CPU | Zero-shot: none. Adapted: 27.7 s on GPU |
| Latency, CPU 1 thread (ms) | 0.089 | 0.685 | 2.687 |
| Latency, CPU 4 threads (ms) | 0.105 | 0.855 | 3.335 |
| Latency, GPU T4 (ms) | 0.200 | 0.994 | 1.577 |
| Throughput, GPU T4, batch 256 (grids/s) | 62,291 | 47,253 | 12,193 |

Latencies are batch-1, end-to-end medians of the PyTorch implementations. These tables measure cost only; estimation accuracy (NMSE, BER) is reported separately.

## What each term means

Every cost is counted for one grid: the channel estimate of one user over 64 antennas × 52 active subcarriers (3,328 complex values).

### Cost terms

| Term | Meaning |
| --- | --- |
| Offline cost | Work done once per deployment site, before estimation starts |
| Online cost | Work repeated for every new channel estimate |
| MAC | One multiply plus one add. One complex MAC counts as 4 real MACs |
| FLOP | One basic arithmetic operation. FLOPs = 2 × real MACs + other adds, sign flips and ReLUs |
| Special operations | Divisions, square roots, sin/cos and atan2, counted separately from FLOPs |
| Latency | Measured wall-clock time for one call, in ms |
| Batch size | Number of grids processed in one call |
| Throughput | Grids per second = batch size ÷ batch latency in seconds |
| Estimator | In the operation counts: everything after FFT and LS. In the timings: everything after the FFT, so it includes LS |
| End-to-end | From received time-domain samples to the final 64 × 52 estimate |
| Grid | One complete channel estimate (CSI) for one user: a table of **64 antennas × 52 subcarriers**. |

### Frames and data

| Item | Value | How it arises |
| --- | --- | --- |
| Input per grid | 64 antennas × 80 samples | 64-point FFT window plus 16-sample cyclic prefix |
| Users per frame | 7 | Each user is estimated separately |
| Pilot repetitions (LTS) per user-frame | 10 | Each repetition gives one grid |
| Adaptation data | 3,490 grids | 50 frames; 349 of 350 user-frames were active, × 10 |
| Validation data | 1,400 grids | 20 frames × 7 users × 10 |

A user-frame counts as active when its median SNR exceeds 5 dB.

## Online cost

Online cost is found by counting the arithmetic in each processing stage, then adding the stages each method uses. It is an analytical count, not a timing. Below, A = 64 antennas and K = 52 subcarriers.

### Cost of each stage

| Stage | Calculation | Real MACs | FLOPs | LS | LMMSE | SlimNet |
| --- | --- | --- | --- | --- | --- | --- |
| FFT | A × 5 × 64 × log2(64) | 0 | 122,880 | ✓ | ✓ | ✓ |
| LS selection and pilot sign | A × K × 2 | 0 | 6,656 | ✓ | ✓ | ✓ |
| Noise power (11 null bins) | A × 11 × 2 MACs | 1,408 | 2,816 |  | ✓ |  |
| RMS scaling and rescaling | 2AK MACs + 4AK other | 6,656 | 26,624 |  |  | ✓ |
| Phase derotation | A × 206 complex MACs × 4 | 52,736 | 105,472 |  | ✓ | ✓ |
| Phase re-rotation | A × K complex MACs × 4 | 13,312 | 26,624 |  | ✓ | ✓ |
| LMMSE power, NSR, gains | 4AK MACs + 2AK + 2A other | 13,312 | 33,408 |  | ✓ |  |
| LMMSE eigenbasis products | 2 × A × K × K complex MACs × 4 | 1,384,448 | 2,768,896 |  | ✓ |  |
| SlimNet, 11 convolutions | 1,216 weights × 3,328 positions | 4,046,848 | 8,692,736 |  |  | ✓ |

The SlimNet network FLOPs are 2 × 4,046,848 = 8,093,696 for convolution MACs, plus 599,040 for ReLU, skip and bias additions.

### Total per method

| Method | Estimator MACs | Estimator FLOPs | End-to-end FLOPs | Special operations |
| --- | --- | --- | --- | --- |
| LS | 0 | 0 | 129,536 | 0 |
| LMMSE | 1,465,216 | 2,937,216 | 3,066,752 | 6,976 |
| SlimNet | 4,119,552 | 8,851,456 | 8,980,992 | 3,523 |

- **SlimNet estimator MACs:** network 4,046,848 + derotation 52,736 + re-rotation 13,312 + RMS scaling 6,656 = 4,119,552.
- **End-to-end FLOPs:** estimator FLOPs + 129,536 (FFT and LS).
- **SlimNet versus LMMSE:** 2.81 × the estimator MACs and 3.01 × the estimator FLOPs.

## Offline cost

Offline cost is paid once per site. LS and zero-shot SlimNet have none. LMMSE builds a covariance matrix, and adapted SlimNet runs a short training.

| Item | LS | LMMSE | SlimNet zero-shot | SlimNet adapted |
| --- | --- | --- | --- | --- |
| Site-specific step | None | Covariance and eigen-decomposition | None | 1,000 AdamW steps |
| Real MACs | 0 | 2.62 billion | 0 | 1,818 billion |
| FLOPs | 0 | 5.27 billion + about 5 million | 0 | 3.64 trillion |
| Time on CPU | 0 | 1.20 s | 0 | 584 s (4 threads, extrapolated) |
| Time on GPU T4 | 0 | Not measured | 0 | 27.7 ± 1.3 s (9 runs) |

On a CPU with 4 threads, adaptation takes about 485 times as long as the LMMSE covariance step. The CPU figure is extrapolated from 10 training steps.

### LMMSE: time per step

| Step | 1 BLAS thread (ms) | 4 BLAS threads (ms) |
| --- | --- | --- |
| Derotation and normalization | 1,043.75 | 1,070.72 |
| Covariance accumulation | 115.92 | 88.46 |
| Noise-bias removal | 37.34 | 44.36 |
| Eigen-decomposition | 0.81 | 1.10 |
| Matrix preparation | 0.04 | 0.05 |
| Total | 1,197.86 | 1,204.69 |

### SlimNet adaptation: how the MACs are calculated

| Part | Calculation | Real MACs |
| --- | --- | --- |
| Training | 1,000 steps × 128 grids × 3 × 4,119,552 | 1,581.9 billion |
| Validation | 41 passes × 1,400 grids × 4,119,552 | 236.5 billion |
| Total | Training + validation | 1,818.4 billion |

The factor 3 is one forward pass plus a backward pass taken as twice the forward cost. Validation runs before training and then every 25 steps. The learning rate is 0.0003.

### Reference construction (LMMSE and adapted SlimNet)

Both methods first build label-free reference channels from the 10 pilot repetitions. This costs 2,662,400 real MACs, 6,400 atan2 and 6,400 sin/cos per user-frame, or 0.94 ms on 1 thread. It is not included in the times above. For the 349 adaptation user-frames it adds about 0.33 s; adapted SlimNet's 140 validation user-frames add about 0.13 s.

## Latency

At batch 1, LS is fastest, then LMMSE, then SlimNet, when timed with the normal PyTorch calls.

### How it is measured

1. Run the call 3 times as warm-up.
2. Repeat it for about 2 seconds (5 to 500 repetitions). On GPU, wait for the GPU to finish before stopping the timer.
3. Report the median time of one call.

FFT, estimator and end-to-end are three separate measurements. FFT + estimator therefore need not equal end-to-end. On GPU, end-to-end also includes copying data to and from the device.

Latency per grid = batch latency ÷ batch size. For example, SlimNet at batch 256 takes 20.996 ms ÷ 256 = 0.082 ms per grid.

### Batch 1 on CPU (ms)

| Method | 1 thread: FFT | 1 thread: estimator | 1 thread: end-to-end | 4 threads: FFT | 4 threads: estimator | 4 threads: end-to-end |
| --- | --- | --- | --- | --- | --- | --- |
| LS (NumPy) | 0.080 | 0.025 | 0.119 | 0.059 | 0.014 | 0.078 |
| LMMSE (NumPy) | 0.080 | 0.559 | 0.699 | 0.059 | 0.718 | 0.951 |
| LS (PyTorch) | 0.037 | 0.033 | 0.089 | 0.052 | 0.038 | 0.105 |
| LMMSE (PyTorch) | 0.034 | 0.604 | 0.685 | 0.048 | 0.687 | 0.855 |
| SlimNet (PyTorch) | 0.034 | 2.675 | 2.687 | 0.051 | 3.247 | 3.335 |

### Batch 1 on GPU T4 (ms)

| Method | FFT | Estimator | Copy to GPU | Copy back | End-to-end | CUDA graph |
| --- | --- | --- | --- | --- | --- | --- |
| LS | 0.079 | 0.056 | 0.042 | 0.035 | 0.200 | 0.044 |
| LMMSE | 0.059 | 0.778 | 0.043 | 0.037 | 0.994 | 0.291 |
| SlimNet | 0.064 | 1.277 | 0.046 | 0.037 | 1.577 | 0.262 |

The CUDA graph column times FFT plus estimator with data already on the GPU and most launch overhead removed. On that measure SlimNet (0.262 ms) is slightly faster than LMMSE (0.291 ms).

### SlimNet relative to the others (batch 1, end-to-end)

| Platform | SlimNet ÷ LS | SlimNet ÷ LMMSE |
| --- | --- | --- |
| CPU, 1 thread | 30.3 × | 3.92 × |
| CPU, 4 threads | 31.8 × | 3.90 × |
| GPU T4 | 7.87 × | 1.59 × |

### Batch 8 on CPU

| Method | 1 thread: ms per batch | 1 thread: ms per grid | 1 thread: grids/s | 4 threads: ms per batch | 4 threads: ms per grid | 4 threads: grids/s |
| --- | --- | --- | --- | --- | --- | --- |
| LS (NumPy) | 0.397 | 0.050 | 20,171 | 0.405 | 0.051 | 19,731 |
| LMMSE (NumPy) | 3.334 | 0.417 | 2,399 | 3.978 | 0.497 | 2,011 |
| LS (PyTorch) | 0.301 | 0.038 | 26,559 | 0.285 | 0.036 | 28,067 |
| LMMSE (PyTorch) | 2.044 | 0.256 | 3,915 | 2.294 | 0.287 | 3,487 |
| SlimNet (PyTorch) | 10.967 | 1.371 | 729 | 9.201 | 1.150 | 869 |

### Batches on GPU T4

| Method | Batch | ms per batch | ms per grid | grids/s |
| --- | --- | --- | --- | --- |
| LS | 1 | 0.200 | 0.200 | 4,993 |
| LMMSE | 1 | 0.994 | 0.994 | 1,007 |
| SlimNet | 1 | 1.577 | 1.577 | 634 |
| LS | 64 | 1.275 | 0.020 | 50,196 |
| LMMSE | 64 | 1.988 | 0.031 | 32,193 |
| SlimNet | 64 | 5.709 | 0.089 | 11,210 |
| LS | 256 | 4.110 | 0.016 | 62,291 |
| LMMSE | 256 | 5.418 | 0.021 | 47,253 |
| SlimNet | 256 | 20.996 | 0.082 | 12,193 |

### SlimNet across all 12 models (batch 1, end-to-end, ms)

| Platform | Zero-shot (3 models) | Adapted (9 models) |
| --- | --- | --- |
| CPU, 1 thread | 2.758 ± 0.041 | 2.798 ± 0.044 |
| CPU, 4 threads | 3.403 ± 0.024 | 3.453 ± 0.041 |
| GPU T4 | 1.519 ± 0.059 | 1.586 ± 0.051 |

Values are mean ± standard deviation across the 3 training seeds; adaptation seeds are averaged first. These are separate runs from the tables above, which time one adapted model (training seed 0, adaptation seed 0).

## Model, memory and hardware

SlimNet has 1,330 trainable parameters and runs as 1,282 after BatchNorm is merged into the convolutions.

### SlimNet architecture

| Property | Value |
| --- | --- |
| Trainable parameters | 1,330 |
| Deployed parameters | 1,282 (1,216 weights + 66 biases) |
| Convolution layers | 11 |
| Receptive field | 29 subcarriers × 7 antennas |
| Models evaluated | 3 zero-shot (training seeds 0–2) + 9 adapted (3 × adaptation seeds 0–2) |
| Merged versus trained model, maximum output difference | 0.00000325 (zero-shot seed 0, 4 random grids) |

All 12 models have identical tensor names and shapes, so their operation counts and storage are the same.

### Memory (bytes)

| Item | LS | LMMSE | SlimNet | How SlimNet and LMMSE values arise |
| --- | --- | --- | --- | --- |
| Stored model data | 0 | 22,048 | 5,128 | LMMSE: 52 × 52 × 8 + 52 × 8. SlimNet: 1,282 × 4 |
| Peak activations (estimate) | Not estimated | Not estimated | 638,976 | 3 feature maps × 16 channels × 3,328 × 4 |
| Input and output grids | 53,248 | 53,248 | 53,248 | 2 × 3,328 × 8 |

### Test hardware and software

| Component | Specification |
| --- | --- |
| CPU | Intel Xeon @ 2.00 GHz, 4 logical cores |
| RAM | 32.9 GB |
| GPU | NVIDIA Tesla T4 (compute capability 7.5) |
| CUDA and PyTorch | 13.0 and 2.11.0+cu130 |
| NumPy and Python | 2.1.3 and 3.13.16 |
| Threads (default) | OpenBLAS 4, OpenMP 2 |
| Operating system | Linux 6.18.55 |

## Limits to state in the paper

- **Timing inputs:** latency and offline timings use random inputs of the real shapes, and LMMSE latency uses a random covariance. The counted operations do not depend on the values.
- **Software overhead:** latencies include Python and GPU launch overhead on this one machine. They are not embedded-hardware figures.
- **Operation counts:** FLOPs exclude the special operations listed separately. Derotation is counted as implemented; a leaner version would cost less.
- **Activation memory:** 638,976 bytes is an estimate assuming 3 live feature maps, not a measured peak.
- **Pre-training:** the cost of training SlimNet before deployment is not counted.


## INT8 on ONNX Runtime 

### 1. Environment

| Component | Specification |
| --- | --- |
| Processor | Intel Core i5-1335U |
| CPU cores | 10 (2 Performance + 8 Efficient) |
| Logical threads | 12 |
| Execution environment | Linux |
| Runtime | ONNX Runtime 1.23.2 |
| Python | 3.10.13 |
| NumPy | 2.2.6 |

### 2. Overall NMSE comparison

NMSE in dB; lower (more negative) is better.

| Model | FP32 reference | INT8 (99.99%) | INT8 (99.9%) |
| --- | --- | --- | --- |
| Zero-shot | −22.97 ± 0.50 | −22.66 ± 0.44 | −22.63 ± 0.49 |
| Adapted | −25.52 ± 0.20 | −23.62 ± 0.48 | −24.10 ± 0.26 |

### 3. SNR-wise NMSE: adapted models

| SNR bin (dB) | FP32 | INT8 (99.99%) | INT8 (99.9%) |
| --- | --- | --- | --- |
| 15–20 | −22.51 | −21.32 | −21.62 |
| 20–25 | −25.99 | −24.03 | −24.83 |
| 25–30 | −28.26 | −25.98 | −26.43 |
| 30–40 | −30.54 | −27.07 | −27.96 |

Means across nine adapted runs


# SlimNet INT8 latency comparison

Real INT8 SlimNet is **1.27 to 1.41 times slower** than FP32 SlimNet on this laptop. INT8 is also slower than LS and LMMSE in every case measured.

All results here come from one laptop run. Do not compare them directly with the Kaggle (Xeon and Tesla T4) results, because the hardware and software differ.

## 1. Test environment

| Component | Specification |
| --- | --- |
| Processor | Intel Core i5-1335U |
| CPU cores | 10 (2 performance + 8 efficiency) |
| Logical threads | 12 |
| Execution environment | Linux, CPU only |
| Runtime | ONNX Runtime 1.23.2 |
| Python | 3.10.13 |
| NumPy | 2.2.6 |
| Timing | 5 rounds per case, median reported, threads pinned |

## 2. What the terms mean

| Term | Meaning |
| --- | --- |
| Grid | One user's channel estimate: 64 antennas × 52 subcarriers |
| Batch 1 or 8 | Number of grids processed in one call |
| FFT and LS | Time to transform the received samples and form the LS estimate |
| Derotation and normalization | Time to remove the phase ramp and scale the input |
| Filter or network | LMMSE filtering, or the SlimNet convolutions |
| End-to-end | The time to produce one new estimate (or one batch), from the received samples to the final channel estimate. |
| Stable | The stability flag recorded in the results file |

End to End phases:

- 
- **LS:** FFT and LS.
- **LMMSE:** FFT, LS and noise estimate, then derotation, filtering and re-rotation.
- **SlimNet:** FFT and LS, then derotation and scaling, the network, and re-rotation with rescaling.

## 3. End-to-end comparison (ms per call)

| Method | Batch 1, 1 thread | Batch 1, 4 threads | Batch 8, 1 thread | Batch 8, 4 threads |
| --- | --- | --- | --- | --- |
| LS | 0.032 | 0.034 \* | 0.174 \* | 0.184 \* |
| LMMSE | 0.235 | 0.267 \* | 1.578 | 1.721 |
| SlimNet FP32 | 0.387 | 0.354 | 2.738 | 2.236 \* |
| SlimNet INT8 | 0.544 | 0.459 \* | 3.866 | 2.843 |

\* Marked unstable in the results file.

## 4. INT8 compared with the other methods

A value above 1 means INT8 is slower.

| Case | INT8 ÷ FP32 | INT8 ÷ LMMSE | INT8 ÷ LS |
| --- | --- | --- | --- |
| Batch 1, 1 thread | 1.41 | 2.31 | 16.9 |
| Batch 1, 4 threads | 1.30 | 1.72 | 13.3 |
| Batch 8, 1 thread | 1.41 | 2.45 | 22.2 |
| Batch 8, 4 threads | 1.27 | 1.65 | 15.4 |

## 5. Batch 1 by stage (ms)

| Method | Threads | FFT and LS | Derotation and normalization | Filter or network | End-to-end | 95th percentile | Round range | Stable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LS | 1 | 0.032 | 0 | 0 | 0.032 | 0.034 | 0.031–0.032 | Yes |
| LMMSE | 1 | 0.039 | 0.137 | 0.051 | 0.235 | 0.249 | 0.230–0.244 | Yes |
| SlimNet FP32 | 1 | 0.032 | 0.164 | 0.156 | 0.387 | 0.417 | 0.377–0.392 | Yes |
| SlimNet INT8 | 1 | 0.032 | 0.165 | 0.311 | 0.544 | 0.582 | 0.532–0.553 | Yes |
| LS | 4 | 0.035 | 0 | 0 | 0.034 | 0.037 | 0.033–0.038 | No |
| LMMSE | 4 | 0.041 | 0.150 | 0.053 | 0.267 | 0.276 | 0.254–0.783 | No |
| SlimNet FP32 | 4 | 0.037 | 0.177 | 0.104 | 0.354 | 0.369 | 0.352–0.379 | Yes |
| SlimNet INT8 | 4 | 0.037 | 0.180 | 0.201 | 0.459 | 0.476 | 0.439–0.697 | No |

At batch 1, the network stage takes about twice as long with INT8 as with FP32 (0.311 against 0.156 ms on 1 thread). Derotation time is almost the same for both.

## 6. Batch 8 by stage (ms per batch)

| Method | Threads | FFT and LS | Derotation and normalization | Filter or network | End-to-end | 95th percentile | Round range | Stable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LS | 1 | 0.173 | 0 | 0 | 0.174 | 0.186 | 0.168–0.185 | No |
| LMMSE | 1 | 0.192 | 1.014 | 0.332 | 1.578 | 1.627 | 1.538–1.616 | Yes |
| SlimNet FP32 | 1 | 0.177 | 1.152 | 1.239 | 2.738 | 2.838 | 2.668–2.776 | Yes |
| SlimNet INT8 | 1 | 0.179 | 1.153 | 2.381 | 3.866 | 4.022 | 3.809–3.911 | Yes |
| LS | 4 | 0.185 | 0 | 0 | 0.184 | 0.192 | 0.175–0.198 | No |
| LMMSE | 4 | 0.212 | 1.104 | 0.321 | 1.721 | 1.784 | 1.671–1.755 | Yes |
| SlimNet FP32 | 4 | 0.199 | 1.215 | 1.665 | 2.236 | 2.313 | 2.101–6.452 | No |
| SlimNet INT8 | 4 | 0.207 | 1.209 | 1.213 | 2.843 | 2.935 | 2.761–2.958 | Yes |

## 7. Time per grid and throughput

| Method | Batch | 1 thread: ms per grid | 1 thread: grids/s | 4 threads: ms per grid | 4 threads: grids/s |
| --- | --- | --- | --- | --- | --- |
| LS | 1 | 0.032 | 31,092 | 0.034 | 29,033 |
| LMMSE | 1 | 0.235 | 4,255 | 0.267 | 3,750 |
| SlimNet FP32 | 1 | 0.387 | 2,586 | 0.354 | 2,822 |
| SlimNet INT8 | 1 | 0.544 | 1,838 | 0.459 | 2,177 |
| LS | 8 | 0.022 | 46,014 | 0.023 | 43,399 |
| LMMSE | 8 | 0.197 | 5,071 | 0.215 | 4,648 |
| SlimNet FP32 | 8 | 0.342 | 2,922 | 0.279 | 3,578 |
| SlimNet INT8 | 8 | 0.483 | 2,069 | 0.355 | 2,814 |

Time per grid = batch time ÷ batch size. Grids per second = batch size ÷ batch time in seconds.


## INT8 across all 12 models (batch 1, end-to-end, ms)

| Models | 1 thread | 4 threads |
| --- | --- | --- |
| Zero-shot (3) | 0.558 ± 0.0003 | 0.469 ± 0.004 |
| Adapted (9) | 0.557 ± 0.001 | 0.470 ± 0.002 |

Values are mean ± standard deviation across the 3 training seeds; adaptation seeds are averaged first. Each model is timed for about 1 s per round, in random order. Adaptation makes no practical difference to INT8 latency.

## 9. To confirm before publication

- **Unstable cases:** rerun every case marked unstable.
- **12-model sweep:** the results file reports about 0.557 ms (1 thread) and 0.470 ms (4 threads) without saying whether this is FP32 or INT8. It is left out here.
- **LS and LMMSE runtime:** the file does not say whether ONNX Runtime or NumPy timed them.
- **INT8 accuracy:** these are speed results only. NMSE and BER for this real INT8 model are still needed.
