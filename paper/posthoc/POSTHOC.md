# Post-hoc analyses for the MLHC paper (exploratory)

Not pre-registered: computed after the registered results were read, from the job summaries (`scripts/posthoc_mlhc.py`). Run folders: EpiDeNet `runs/stage0`, Ahlawat `runs/stage1_ahlawat_ws`, EEGformer `runs/stage4_eegformer`, Siena `runs/stage2_siena`, SeizeIT2-EEGformer `runs/stage5_seizeit2_eegformer`, SeizeIT2-EpiDeNet `runs/stage5_seizeit2_epidenet`.

## 1. Equivalence (TOST, margin +/-2 s) and the smallest detectable shift

Equivalent: the 90% interval lies inside (-2, 2) s, i.e. both one-sided tests reject at 5%. Shift detected with 80% power: (1.96 + 0.84) x the bootstrap standard error of the pooled value (inf if censored values enter the bootstrap).

### EpiDeNet

FP32 seed band -5.87 to 9.57 s. The registered rule (above the band and >= 2 s) could declare a pooled shift only from 9.57 s.

| model | pooled | 90% bootstrap CI | equivalent within +/-2 s (bootstrap) | mixed-model mean [90% CI] | equivalent (mixed model) | bootstrap SE | shift detected with 80% power | patients with a defined value | patients whose median is censored |
|---|---|---|---|---|---|---|---|---|---|
| int8 | 0.22 | [0.00, 0.50] | yes | 0.32 [-0.30, 0.94] | yes | 0.18 | 0.50 | 23/24 | 0 |
| sim8 | 0.00 | [0.00, 0.57] | yes | 0.31 [-0.36, 0.97] | yes | 0.24 | 0.68 | 23/24 | 0 |
| sim6 | 0.83 | [-0.24, 2.00] | no | 2.37 [0.99, 3.74] | no | 0.93 | 2.62 | 23/24 | 1 |
| sim4 | 20.71 | [6.42, inf] | no | 10.55 [7.45, 13.66] | no | inf | inf | 23/24 | 9 |
| qat8 | 0.33 | [-0.00, 1.00] | yes | 0.90 [0.04, 1.76] | yes | 0.42 | 1.18 | 23/24 | 0 |

### Ahlawat

FP32 seed band -9.91 to 14.93 s. The registered rule (above the band and >= 2 s) could declare a pooled shift only from 14.93 s.

| model | pooled | 90% bootstrap CI | equivalent within +/-2 s (bootstrap) | mixed-model mean [90% CI] | equivalent (mixed model) | bootstrap SE | shift detected with 80% power | patients with a defined value | patients whose median is censored |
|---|---|---|---|---|---|---|---|---|---|
| int8 | -0.13 | [-0.30, 0.00] | yes | 0.01 [-0.15, 0.18] | yes | 0.10 | 0.29 | 23/24 | 0 |
| sim8 | 0.00 | [0.00, 0.00] | yes | 0.13 [-0.07, 0.33] | yes | 0.02 | 0.06 | 23/24 | 0 |
| sim6 | 0.00 | [-0.27, 0.31] | yes | 3.70 [-1.89, 9.28] | no | 0.18 | 0.51 | 23/24 | 1 |
| sim4 | 16.17 | [3.00, 32.75] | no | 10.34 [5.49, 15.18] | no | inf | inf | 23/24 | 7 |
| qat8 | 0.00 | [-0.11, 0.00] | yes | 0.22 [-0.59, 1.03] | yes | 0.04 | 0.12 | 23/24 | 0 |

### EEGformer

FP32 seed band -5.26 to 9.39 s. The registered rule (above the band and >= 2 s) could declare a pooled shift only from 9.39 s.

| model | pooled | 90% bootstrap CI | equivalent within +/-2 s (bootstrap) | mixed-model mean [90% CI] | equivalent (mixed model) | bootstrap SE | shift detected with 80% power | patients with a defined value | patients whose median is censored |
|---|---|---|---|---|---|---|---|---|---|
| int8 | 0.25 | [-0.14, 1.00] | yes | 1.43 [0.55, 2.30] | no | 0.38 | 1.08 | 23/24 | 0 |
| sim8 | 0.00 | [-0.17, 0.00] | yes | 0.03 [-0.18, 0.25] | yes | 0.07 | 0.19 | 23/24 | 0 |
| sim6 | -0.50 | [-1.88, 0.88] | yes | 1.23 [-0.89, 3.34] | no | 0.84 | 2.36 | 23/24 | 2 |
| sim4 | inf | [inf, inf] | no | 27.74 [18.41, 37.06] | no | inf | inf | 23/24 | 19 |
| qat8 | 0.00 | [-0.17, 0.40] | yes | 0.59 [0.15, 1.03] | yes | 0.16 | 0.45 | 23/24 | 0 |

### Siena

FP32 seed band -42.16 to 41.97 s. The registered rule (above the band and >= 2 s) could declare a pooled shift only from 41.97 s.

| model | pooled | 90% bootstrap CI | equivalent within +/-2 s (bootstrap) | mixed-model mean [90% CI] | equivalent (mixed model) | bootstrap SE | shift detected with 80% power | patients with a defined value | patients whose median is censored |
|---|---|---|---|---|---|---|---|---|---|
| int8 | 5.50 | [1.00, inf] | no | -1.33 [-8.00, 5.33] | no | inf | inf | 8/8 | 3 |
| sim8 | 0.16 | [-1.29, 2.12] | no | -0.17 [-2.60, 2.25] | no | inf | inf | 8/8 | 1 |
| sim6 | 11.50 | [4.19, inf] | no | 3.70 [-1.27, 8.66] | no | inf | inf | 8/8 | 3 |
| sim4 | inf | [inf, inf] | no | n/a | no | inf | inf | 8/8 | 7 |
| qat8 | 0.58 | [-0.75, 4.25] | no | -1.08 [-4.95, 2.78] | no | inf | inf | 8/8 | 1 |

### SeizeIT2-EEGformer

FP32 seed band -14.21 to 16.50 s. The registered rule (above the band and >= 2 s) could declare a pooled shift only from 16.50 s.

| model | pooled | 90% bootstrap CI | equivalent within +/-2 s (bootstrap) | mixed-model mean [90% CI] | equivalent (mixed model) | bootstrap SE | shift detected with 80% power | patients with a defined value | patients whose median is censored |
|---|---|---|---|---|---|---|---|---|---|
| int8 | inf | [inf, inf] | no | 6.15 [1.63, 10.66] | no | inf | inf | 32/53 | 23 |
| sim8 | 27.93 | [5.32, inf] | no | 9.85 [4.65, 15.05] | no | inf | inf | 32/53 | 13 |
| sim6 | inf | [inf, inf] | no | 24.88 [14.78, 34.98] | no | inf | inf | 32/53 | 25 |
| sim4 | inf | [inf, inf] | no | n/a | no | inf | inf | 32/53 | 31 |
| qat8 | 0.49 | [0.00, 1.00] | yes | 1.66 [0.09, 3.23] | no | 0.30 | 0.85 | 32/53 | 4 |

### SeizeIT2-EpiDeNet

FP32 seed band -23.10 to 24.84 s. The registered rule (above the band and >= 2 s) could declare a pooled shift only from 24.84 s.

| model | pooled | 90% bootstrap CI | equivalent within +/-2 s (bootstrap) | mixed-model mean [90% CI] | equivalent (mixed model) | bootstrap SE | shift detected with 80% power | patients with a defined value | patients whose median is censored |
|---|---|---|---|---|---|---|---|---|---|
| int8 | 35.49 | [7.18, inf] | no | 8.67 [3.77, 13.57] | no | inf | inf | 28/53 | 12 |
| sim8 | 14.00 | [1.69, inf] | no | 7.90 [0.33, 15.47] | no | inf | inf | 28/53 | 11 |
| sim6 | inf | [inf, inf] | no | 13.25 [4.35, 22.15] | no | inf | inf | 28/53 | 18 |
| sim4 | inf | [inf, inf] | no | 48.91 [22.07, 75.75] | no | inf | inf | 28/53 | 25 |
| qat8 | 1.59 | [0.63, 15.70] | no | 5.08 [1.82, 8.33] | no | 5.75 | 16.12 | 28/53 | 5 |

## 2. Window metrics against the false-alarm/latency frontier

### EpiDeNet

Median over patient-seeds of the change against FP32 (fold-weighted by test hours). Discordant: |change in AUROC| < 0.005 while the excess latency is >= 2 s or censored.

| model | d AUROC | d AUPRC | d specificity | d voted window sensitivity | pooled excess (s) | censored | discordant | Spearman(d AUROC, excess) |
|---|---|---|---|---|---|---|---|---|
| int8 | -0.0001 | +0.0005 | +0.0000 | +0.000 | 0.22 | 0/72 | 8/72 | 0.17 |
| sim8 | -0.0001 | +0.0012 | +0.0000 | +0.000 | 0.00 | 0/72 | 8/72 | 0.06 |
| sim6 | -0.0057 | -0.0376 | +0.0003 | -0.054 | 0.83 | 4/72 | 7/72 | -0.28 |
| sim4 | -0.1029 | -0.3085 | +0.0018 | -0.410 | 20.71 | 24/72 | 5/72 | -0.71 |
| qat8 | +0.0002 | +0.0075 | +0.0000 | +0.000 | 0.33 | 0/72 | 13/72 | -0.11 |

### Ahlawat

Median over patient-seeds of the change against FP32 (fold-weighted by test hours). Discordant: |change in AUROC| < 0.005 while the excess latency is >= 2 s or censored.

| model | d AUROC | d AUPRC | d specificity | d voted window sensitivity | pooled excess (s) | censored | discordant | Spearman(d AUROC, excess) |
|---|---|---|---|---|---|---|---|---|
| int8 | +0.0001 | -0.0014 | +0.0003 | +0.000 | -0.13 | 0/120 | 4/120 | -0.08 |
| sim8 | +0.0001 | +0.0003 | -0.0000 | +0.000 | 0.00 | 1/120 | 3/120 | 0.05 |
| sim6 | -0.0011 | -0.0044 | +0.0003 | +0.000 | 0.00 | 3/120 | 5/120 | 0.05 |
| sim4 | -0.1441 | -0.1978 | +0.0016 | -0.196 | 16.17 | 31/120 | 0/120 | -0.72 |
| qat8 | +0.0002 | +0.0029 | +0.0001 | +0.000 | 0.00 | 0/120 | 4/120 | -0.02 |

### EEGformer

Median over patient-seeds of the change against FP32 (fold-weighted by test hours). Discordant: |change in AUROC| < 0.005 while the excess latency is >= 2 s or censored.

| model | d AUROC | d AUPRC | d specificity | d voted window sensitivity | pooled excess (s) | censored | discordant | Spearman(d AUROC, excess) |
|---|---|---|---|---|---|---|---|---|
| int8 | -0.0030 | -0.0362 | +0.0001 | -0.031 | 0.25 | 4/120 | 12/120 | -0.17 |
| sim8 | -0.0001 | -0.0043 | +0.0000 | +0.000 | 0.00 | 0/120 | 5/120 | -0.14 |
| sim6 | -0.0063 | -0.1130 | +0.0002 | -0.062 | -0.50 | 10/120 | 3/120 | -0.58 |
| sim4 | -0.1323 | -0.6401 | +0.0010 | -0.645 | inf | 95/120 | 0/120 | -0.59 |
| qat8 | +0.0002 | +0.0145 | -0.0003 | +0.000 | 0.00 | 0/120 | 18/120 | -0.09 |

### Siena

Median over patient-seeds of the change against FP32 (fold-weighted by test hours). Discordant: |change in AUROC| < 0.005 while the excess latency is >= 2 s or censored.

| model | d AUROC | d AUPRC | d specificity | d voted window sensitivity | pooled excess (s) | censored | discordant | Spearman(d AUROC, excess) |
|---|---|---|---|---|---|---|---|---|
| int8 | -0.0043 | -0.0017 | +0.0000 | +0.000 | 5.50 | 9/40 | 4/40 | -0.45 |
| sim8 | +0.0007 | +0.0012 | -0.0001 | +0.000 | 0.16 | 3/40 | 3/40 | 0.01 |
| sim6 | -0.0361 | -0.0641 | +0.0014 | -0.033 | 11.50 | 9/40 | 2/40 | 0.24 |
| sim4 | -0.2704 | -0.2044 | +0.0109 | -0.190 | inf | 25/40 | 1/40 | -0.15 |
| qat8 | +0.0063 | +0.0044 | -0.0003 | +0.000 | 0.58 | 4/40 | 4/40 | 0.07 |

### SeizeIT2-EEGformer

Median over patient-seeds of the change against FP32 (fold-weighted by test hours). Discordant: |change in AUROC| < 0.005 while the excess latency is >= 2 s or censored.

| model | d AUROC | d AUPRC | d specificity | d voted window sensitivity | pooled excess (s) | censored | discordant | Spearman(d AUROC, excess) |
|---|---|---|---|---|---|---|---|---|
| int8 | -0.1751 | -0.0426 | +0.0008 | -0.096 | inf | 96/265 | 2/265 | -0.69 |
| sim8 | -0.0728 | -0.0241 | +0.0001 | -0.041 | 27.93 | 55/265 | 0/265 | -0.75 |
| sim6 | -0.2300 | -0.0544 | -0.0003 | -0.108 | inf | 108/265 | 1/265 | -0.50 |
| sim4 | -0.3516 | -0.0778 | -0.0000 | -0.150 | inf | 137/265 | 0/265 | -0.07 |
| qat8 | -0.0012 | +0.0002 | -0.0000 | +0.000 | 0.49 | 7/265 | 17/265 | -0.10 |

### SeizeIT2-EpiDeNet

Median over patient-seeds of the change against FP32 (fold-weighted by test hours). Discordant: |change in AUROC| < 0.005 while the excess latency is >= 2 s or censored.

| model | d AUROC | d AUPRC | d specificity | d voted window sensitivity | pooled excess (s) | censored | discordant | Spearman(d AUROC, excess) |
|---|---|---|---|---|---|---|---|---|
| int8 | -0.0582 | -0.0107 | +0.0004 | -0.058 | 35.49 | 52/265 | 3/265 | -0.43 |
| sim8 | -0.0377 | -0.0075 | +0.0002 | -0.050 | 14.00 | 45/265 | 2/265 | -0.39 |
| sim6 | -0.1603 | -0.0255 | +0.0007 | -0.126 | inf | 80/265 | 1/265 | -0.62 |
| sim4 | -0.2710 | -0.0497 | +0.0025 | -0.139 | inf | 111/265 | 0/265 | -0.36 |
| qat8 | +0.0110 | -0.0000 | +0.0002 | +0.000 | 1.59 | 22/265 | 5/265 | -0.13 |

![window vs frontier](window_vs_frontier.png)

## 3. What "false alarms per hour" counts

Same FP32 models, pooled over all held-out hours, mean over seeds: false positives per hour counted per window, per window after the 3-window vote, and as SzCORE events (12 s smoothing, detections within 90 s merged).

| detector | window FP/h | voted window FP/h | SzCORE false alarms/h | window / event | voted / event |
|---|---|---|---|---|---|
| EpiDeNet | 8.66 | 5.83 | 0.415 | 20.9x | 14.0x |
| Ahlawat | 3.34 | 1.99 | 0.689 | 4.8x | 2.9x |
| EEGformer | 2.94 | 1.49 | 0.420 | 7.0x | 3.5x |
| Siena | 16.47 | 14.31 | 1.741 | 9.5x | 8.2x |
| SeizeIT2-EEGformer | 3.68 | 1.81 | 0.409 | 9.0x | 4.4x |
| SeizeIT2-EpiDeNet | 10.27 | 7.34 | 0.489 | 21.0x | 15.0x |

EEGformer's check C (its own protocol, 8 s windows every 2 s, voted): 126.02 false-positive windows per hour against 22.65 false-positive events per hour (consecutive windows merged), a factor of 5.6; the paper reports the event count (0.15 per hour).

Each reimplementation against its paper (from the registered check reports):

| check | detection | false positives | published | result |
|---|---|---|---|---|
| EpiDeNet, registered gate (this study's protocol) | 0.926 | 5.83 voted window FP/h | 0.912; 2.24 voted window FP/h | fail |
| EpiDeNet, protocol-matched (update 1) | 0.951 | 15.56 voted window FP/h | 0.912; 2.24 | fail |
| EpiDeNet, protocol-matched, unweighted loss (exploratory) | 0.926 | 12.18 voted window FP/h | 0.912; 2.24 | fail |
| Ahlawat, operating point (check B) | n/a | 87/120 patient-seeds at specificity 0.995 +/- 0.005 | (target) | pass |
| Siena patient-specific, operating point | n/a | 12/40 in band | (target) | fail |
| Siena cross-patient, operating point | n/a | 34/70 in band | (target) | fail |
| EEGformer, operating point (check B) | n/a | 106/120 in band | (target) | pass |
| EEGformer, protocol-matched (check C) | 1.000 | 22.65 event FP/h | 0.727; 0.15 event FP/h | fail |
| SeizeIT2 EEGformer, operating point (check B) | n/a | 209/265 in band | (target) | pass |
| SeizeIT2 EpiDeNet, operating point (check B) | n/a | 193/265 in band | (target) | pass |

## 4. Cost-weighted operating point

### EpiDeNet

Utility = sensitivity - lam x false alarms per 24 h, each model at its best smoothing width (own threshold). Median over seeds, then patients, of the paired change against FP32; 95% patient-bootstrap interval.

| model | lam 0.003: d utility [95% CI]; d sensitivity | lam 0.01: d utility [95% CI]; d sensitivity | lam 0.03: d utility [95% CI]; d sensitivity | lam 0.1: d utility [95% CI]; d sensitivity | lam 0.3: d utility [95% CI]; d sensitivity |
|---|---|---|---|---|---|
| int8 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim8 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim6 | 0.000 [-0.064, 0.000]; 0.000 | 0.000 [-0.075, 0.000]; 0.000 | 0.000 [-0.022, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.037]; 0.000 |
| sim4 | -0.198 [-0.520, -0.004]; -0.094 | -0.259 [-0.409, -0.012]; -0.243 | -0.223 [-0.381, -0.018]; -0.267 | -0.068 [-0.262, 0.000]; -0.292 | -0.017 [-0.189, 0.000]; -0.113 |
| qat8 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |

### Ahlawat

Utility = sensitivity - lam x false alarms per 24 h, each model at its best smoothing width (own threshold). Median over seeds, then patients, of the paired change against FP32; 95% patient-bootstrap interval.

| model | lam 0.003: d utility [95% CI]; d sensitivity | lam 0.01: d utility [95% CI]; d sensitivity | lam 0.03: d utility [95% CI]; d sensitivity | lam 0.1: d utility [95% CI]; d sensitivity | lam 0.3: d utility [95% CI]; d sensitivity |
|---|---|---|---|---|---|
| int8 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.003]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim8 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim6 | 0.000 [-0.003, 0.000]; 0.000 | 0.000 [-0.009, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim4 | -0.050 [-0.296, 0.000]; -0.062 | -0.099 [-0.323, 0.000]; -0.062 | -0.048 [-0.308, 0.000]; 0.000 | -0.054 [-0.155, 0.000]; -0.071 | 0.000 [0.000, 0.035]; 0.000 |
| qat8 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |

### EEGformer

Utility = sensitivity - lam x false alarms per 24 h, each model at its best smoothing width (own threshold). Median over seeds, then patients, of the paired change against FP32; 95% patient-bootstrap interval.

| model | lam 0.003: d utility [95% CI]; d sensitivity | lam 0.01: d utility [95% CI]; d sensitivity | lam 0.03: d utility [95% CI]; d sensitivity | lam 0.1: d utility [95% CI]; d sensitivity | lam 0.3: d utility [95% CI]; d sensitivity |
|---|---|---|---|---|---|
| int8 | -0.001 [-0.004, 0.000]; 0.000 | -0.003 [-0.015, 0.000]; 0.000 | -0.010 [-0.036, 0.000]; 0.000 | 0.000 [-0.062, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim8 | 0.000 [0.000, 0.001]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim6 | 0.000 [-0.021, 0.000]; 0.000 | 0.000 [-0.044, 0.000]; 0.000 | 0.000 [-0.053, 0.000]; 0.000 | 0.000 [-0.050, 0.032]; 0.000 | 0.000 [0.000, 0.178]; 0.000 |
| sim4 | -0.841 [-0.990, -0.605]; -0.863 | -0.799 [-0.968, -0.572]; -0.863 | -0.785 [-0.912, -0.623]; -0.863 | -0.703 [-0.800, -0.553]; -0.863 | -0.409 [-0.613, -0.268]; -0.775 |
| qat8 | 0.000 [-0.002, 0.000]; 0.000 | 0.000 [-0.006, 0.000]; 0.000 | 0.000 [-0.018, 0.000]; 0.000 | 0.000 [-0.004, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |

### Siena

Utility = sensitivity - lam x false alarms per 24 h, each model at its best smoothing width (own threshold). Median over seeds, then patients, of the paired change against FP32; 95% patient-bootstrap interval.

| model | lam 0.003: d utility [95% CI]; d sensitivity | lam 0.01: d utility [95% CI]; d sensitivity | lam 0.03: d utility [95% CI]; d sensitivity | lam 0.1: d utility [95% CI]; d sensitivity | lam 0.3: d utility [95% CI]; d sensitivity |
|---|---|---|---|---|---|
| int8 | -0.011 [-0.131, 0.004]; 0.000 | -0.023 [-0.080, 0.000]; 0.000 | -0.112 [-0.119, 0.000]; 0.000 | -0.001 [-0.299, 0.000]; 0.000 | -0.100 [-0.696, 0.000]; 0.000 |
| sim8 | -0.002 [-0.011, 0.004]; 0.000 | 0.000 [-0.035, 0.000]; 0.000 | 0.000 [-0.105, 0.000]; 0.000 | 0.000 [-0.107, 0.000]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |
| sim6 | -0.017 [-0.028, 0.000]; 0.000 | 0.000 [-0.039, 0.040]; 0.000 | 0.000 [-0.105, 0.000]; 0.000 | -0.001 [-0.250, 0.000]; 0.000 | 0.000 [-0.250, 0.098]; 0.000 |
| sim4 | -0.202 [-0.534, -0.047]; -0.292 | -0.197 [-0.501, 0.000]; -0.250 | -0.055 [-0.473, 0.208]; -0.292 | 0.000 [-0.250, 1.282]; -0.167 | 0.709 [-0.004, 3.873]; -0.167 |
| qat8 | 0.000 [-0.021, 0.024]; 0.000 | 0.000 [-0.070, 0.080]; 0.000 | 0.030 [-0.132, 0.106]; 0.000 | 0.000 [-0.250, 0.064]; 0.000 | 0.000 [-0.250, 0.384]; 0.000 |

### SeizeIT2-EEGformer

Utility = sensitivity - lam x false alarms per 24 h, each model at its best smoothing width (own threshold). Median over seeds, then patients, of the paired change against FP32; 95% patient-bootstrap interval.

| model | lam 0.003: d utility [95% CI]; d sensitivity | lam 0.01: d utility [95% CI]; d sensitivity | lam 0.03: d utility [95% CI]; d sensitivity | lam 0.1: d utility [95% CI]; d sensitivity | lam 0.3: d utility [95% CI]; d sensitivity |
|---|---|---|---|---|---|
| int8 | -0.247 [-0.383, -0.126]; -0.286 | -0.215 [-0.333, -0.092]; -0.273 | -0.245 [-0.406, -0.057]; -0.250 | -0.249 [-0.318, -0.067]; -0.143 | -0.184 [-0.333, -0.004]; 0.000 |
| sim8 | -0.042 [-0.084, -0.013]; -0.040 | -0.040 [-0.100, -0.017]; 0.000 | -0.033 [-0.073, -0.008]; 0.000 | -0.068 [-0.154, 0.000]; 0.000 | -0.046 [-0.119, 0.000]; 0.000 |
| sim6 | -0.278 [-0.422, -0.180]; -0.286 | -0.223 [-0.438, -0.108]; -0.286 | -0.267 [-0.507, -0.065]; -0.267 | -0.191 [-0.425, -0.084]; -0.143 | -0.398 [-0.527, -0.218]; -0.040 |
| sim4 | -0.454 [-0.625, -0.324]; -0.500 | -0.400 [-0.648, -0.219]; -0.500 | -0.366 [-0.663, -0.221]; -0.429 | -0.324 [-0.571, -0.167]; -0.333 | -0.492 [-0.682, -0.189]; -0.125 |
| qat8 | 0.000 [0.000, 0.001]; 0.000 | 0.000 [0.000, 0.004]; 0.000 | 0.000 [0.000, 0.008]; 0.000 | 0.000 [0.000, 0.020]; 0.000 | 0.000 [0.000, 0.000]; 0.000 |

### SeizeIT2-EpiDeNet

Utility = sensitivity - lam x false alarms per 24 h, each model at its best smoothing width (own threshold). Median over seeds, then patients, of the paired change against FP32; 95% patient-bootstrap interval.

| model | lam 0.003: d utility [95% CI]; d sensitivity | lam 0.01: d utility [95% CI]; d sensitivity | lam 0.03: d utility [95% CI]; d sensitivity | lam 0.1: d utility [95% CI]; d sensitivity | lam 0.3: d utility [95% CI]; d sensitivity |
|---|---|---|---|---|---|
| int8 | -0.057 [-0.149, -0.008]; -0.077 | -0.028 [-0.117, -0.002]; 0.000 | -0.027 [-0.069, -0.008]; 0.000 | -0.025 [-0.070, 0.000]; 0.000 | 0.000 [-0.071, 0.008]; 0.000 |
| sim8 | -0.027 [-0.082, -0.001]; 0.000 | -0.005 [-0.036, 0.000]; 0.000 | -0.008 [-0.037, 0.000]; 0.000 | 0.000 [-0.035, 0.000]; 0.000 | 0.000 [0.000, 0.025]; 0.000 |
| sim6 | -0.149 [-0.257, -0.096]; -0.200 | -0.140 [-0.246, -0.056]; -0.182 | -0.042 [-0.216, 0.000]; -0.143 | -0.016 [-0.140, 0.000]; -0.091 | 0.000 [-0.125, 0.109]; 0.000 |
| sim4 | -0.353 [-0.491, -0.186]; -0.429 | -0.287 [-0.471, -0.106]; -0.333 | -0.172 [-0.370, -0.034]; -0.250 | -0.036 [-0.306, 0.000]; -0.200 | 0.000 [-0.136, 0.075]; -0.040 |
| qat8 | -0.003 [-0.025, 0.000]; 0.000 | 0.000 [-0.008, 0.000]; 0.000 | 0.000 [-0.006, 0.006]; 0.000 | 0.000 [0.000, 0.025]; 0.000 | 0.000 [0.000, 0.015]; 0.000 |

![cost curve](cost_curve.png)

## 5. Threshold transfer

### EpiDeNet

Test window specificity pooled over each patient-seed's held-out hours, at the threshold chosen on validation data for 0.995. Excess latency with FP32's threshold reused (no recalibration) against the registered own-threshold value.

| model | median test specificity | in 0.995 +/- 0.005 | median d specificity vs FP32 | pooled excess, own threshold | pooled excess, FP32's threshold | censored with FP32's threshold |
|---|---|---|---|---|---|---|
| fp32 | 0.9931 | 52/72 | n/a | n/a | n/a | n/a |
| int8 | 0.9931 | 54/72 | +0.0000 | 0.22 | 1.00 | 4/72 |
| sim8 | 0.9929 | 54/72 | +0.0000 | 0.00 | 0.86 | 3/72 |
| sim6 | 0.9931 | 57/72 | +0.0003 | 0.83 | 35.71 | 30/72 |
| sim4 | 0.9945 | 68/72 | +0.0018 | 20.71 | inf | 60/72 |
| qat8 | 0.9929 | 58/72 | +0.0000 | 0.33 | 0.97 | 2/72 |

### Ahlawat

Test window specificity pooled over each patient-seed's held-out hours, at the threshold chosen on validation data for 0.995. Excess latency with FP32's threshold reused (no recalibration) against the registered own-threshold value.

| model | median test specificity | in 0.995 +/- 0.005 | median d specificity vs FP32 | pooled excess, own threshold | pooled excess, FP32's threshold | censored with FP32's threshold |
|---|---|---|---|---|---|---|
| fp32 | 0.9927 | 87/120 | n/a | n/a | n/a | n/a |
| int8 | 0.9930 | 93/120 | +0.0003 | -0.13 | 0.11 | 9/120 |
| sim8 | 0.9926 | 88/120 | -0.0000 | 0.00 | 0.00 | 1/120 |
| sim6 | 0.9934 | 92/120 | +0.0003 | 0.00 | 2.00 | 32/120 |
| sim4 | 0.9944 | 109/120 | +0.0016 | 16.17 | inf | 108/120 |
| qat8 | 0.9927 | 87/120 | +0.0001 | 0.00 | 0.95 | 7/120 |

### EEGformer

Test window specificity pooled over each patient-seed's held-out hours, at the threshold chosen on validation data for 0.995. Excess latency with FP32's threshold reused (no recalibration) against the registered own-threshold value.

| model | median test specificity | in 0.995 +/- 0.005 | median d specificity vs FP32 | pooled excess, own threshold | pooled excess, FP32's threshold | censored with FP32's threshold |
|---|---|---|---|---|---|---|
| fp32 | 0.9937 | 106/120 | n/a | n/a | n/a | n/a |
| int8 | 0.9936 | 111/120 | +0.0001 | 0.25 | 3.43 | 38/120 |
| sim8 | 0.9936 | 108/120 | +0.0000 | 0.00 | 0.50 | 1/120 |
| sim6 | 0.9940 | 113/120 | +0.0002 | -0.50 | 25.00 | 35/120 |
| sim4 | 0.9948 | 113/120 | +0.0010 | inf | inf | 113/120 |
| qat8 | 0.9936 | 105/120 | -0.0003 | 0.00 | -1.00 | 0/120 |

### Siena

Test window specificity pooled over each patient-seed's held-out hours, at the threshold chosen on validation data for 0.995. Excess latency with FP32's threshold reused (no recalibration) against the registered own-threshold value.

| model | median test specificity | in 0.995 +/- 0.005 | median d specificity vs FP32 | pooled excess, own threshold | pooled excess, FP32's threshold | censored with FP32's threshold |
|---|---|---|---|---|---|---|
| fp32 | 0.9673 | 12/40 | n/a | n/a | n/a | n/a |
| int8 | 0.9692 | 10/40 | +0.0000 | 5.50 | inf | 15/40 |
| sim8 | 0.9677 | 12/40 | -0.0001 | 0.16 | -0.04 | 4/40 |
| sim6 | 0.9802 | 14/40 | +0.0014 | 11.50 | inf | 22/40 |
| sim4 | 0.9904 | 21/40 | +0.0109 | inf | inf | 27/40 |
| qat8 | 0.9671 | 10/40 | -0.0003 | 0.58 | 1.00 | 8/40 |

### SeizeIT2-EEGformer

Test window specificity pooled over each patient-seed's held-out hours, at the threshold chosen on validation data for 0.995. Excess latency with FP32's threshold reused (no recalibration) against the registered own-threshold value.

| model | median test specificity | in 0.995 +/- 0.005 | median d specificity vs FP32 | pooled excess, own threshold | pooled excess, FP32's threshold | censored with FP32's threshold |
|---|---|---|---|---|---|---|
| fp32 | 0.9938 | 208/265 | n/a | n/a | n/a | n/a |
| int8 | 0.9948 | 209/265 | +0.0008 | inf | inf | 114/265 |
| sim8 | 0.9938 | 201/265 | +0.0001 | 27.93 | inf | 77/265 |
| sim6 | 0.9932 | 191/265 | -0.0003 | inf | inf | 114/265 |
| sim4 | 0.9943 | 207/265 | -0.0000 | inf | inf | 140/265 |
| qat8 | 0.9939 | 208/265 | -0.0000 | 0.49 | 0.33 | 8/265 |

### SeizeIT2-EpiDeNet

Test window specificity pooled over each patient-seed's held-out hours, at the threshold chosen on validation data for 0.995. Excess latency with FP32's threshold reused (no recalibration) against the registered own-threshold value.

| model | median test specificity | in 0.995 +/- 0.005 | median d specificity vs FP32 | pooled excess, own threshold | pooled excess, FP32's threshold | censored with FP32's threshold |
|---|---|---|---|---|---|---|
| fp32 | 0.9934 | 193/265 | n/a | n/a | n/a | n/a |
| int8 | 0.9942 | 205/265 | +0.0004 | 35.49 | inf | 80/265 |
| sim8 | 0.9940 | 203/265 | +0.0002 | 14.00 | inf | 76/265 |
| sim6 | 0.9944 | 204/265 | +0.0007 | inf | inf | 103/265 |
| sim4 | 0.9957 | 227/265 | +0.0025 | inf | inf | 119/265 |
| qat8 | 0.9938 | 208/265 | +0.0002 | 1.59 | 43.14 | 62/265 |

## 6. Which patients move (CHB-MIT and SeizeIT2 detectors)

Spearman correlation across patients between the patient's median INT8 excess latency (censored as largest) and each characteristic; dwell is the registered H3 predictor (share of FP32 test windows within 0.5 logits of the threshold).

| detector | worst 5 patients (median INT8 excess, s) | rho with seizures | rho with hours | rho with FP32 FA/24h | rho with FP32 latency | rho with train seizure windows | rho with dwell |
|---|---|---|---|---|---|---|---|
| EpiDeNet | chb02 6.4, chb12 3.0, chb15 1.9, chb04 1.3, chb14 1.0 | 0.11 | -0.01 | 0.17 | -0.18 | 0.02 | 0.12 |
| Ahlawat | chb03 0.8, chb12 0.7, chb02 0.5, chb20 0.4, chb17 0.2 | -0.15 | -0.26 | -0.45 | 0.01 | -0.11 | -0.14 |
| EEGformer | chb17 12.0, chb20 4.5, chb06 3.1, chb08 3.0, chb13 1.8 | 0.15 | -0.39 | -0.39 | 0.10 | 0.02 | -0.16 |
| SeizeIT2-EEGformer | sub-022 inf, sub-026 inf, sub-028 inf, sub-034 inf, sub-043 inf | 0.15 | 0.09 | -0.18 | 0.20 | 0.22 | -0.13 |
| SeizeIT2-EpiDeNet | sub-015 inf, sub-022 inf, sub-028 inf, sub-068 inf, sub-072 inf | 0.25 | 0.07 | -0.29 | 0.57 | 0.35 | -0.12 |

Do the same patients move? Spearman correlation of per-patient median INT8 excess latency between detectors on the same dataset:

- EpiDeNet vs Ahlawat: rho 0.29 over 23 patients
- EpiDeNet vs EEGformer: rho -0.20 over 23 patients
- Ahlawat vs EEGformer: rho -0.22 over 23 patients
- SeizeIT2-EEGformer vs SeizeIT2-EpiDeNet: rho 0.54 over 28 patients

