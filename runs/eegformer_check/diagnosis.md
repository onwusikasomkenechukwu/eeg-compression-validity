# EEGformer check C: post-hoc diagnosis (exploratory)

Saved FP32 scores of `runs/eegformer_check` re-scored with the paper's protocol at decision thresholds above the registered 0.5. Reproduces the registered report at 0.5: **yes**.

| threshold | seizures detected (mean over seeds) | event FP/h | segment sensitivity | mean latency (s) |
|---|---|---|---|---|
| 0.5 | 1.000 | 22.648 | 0.934 | 5.4 |
| 0.7 | 1.000 | 17.418 | 0.920 | 5.8 |
| 0.9 | 0.985 | 9.879 | 0.882 | 6.4 |
| 0.95 | 0.970 | 7.492 | 0.843 | 6.8 |
| 0.98 | 0.917 | 2.527 | 0.791 | 7.0 |
| 0.99 | 0.894 | 0.974 | 0.748 | 7.6 |
| 0.995 | 0.871 | 0.392 | 0.684 | 8.1 |
| 0.998 | 0.788 | 0.065 | 0.558 | 10.0 |
| 0.999 | 0.697 | 0.028 | 0.442 | 13.8 |
| 0.9995 | 0.598 | 0.019 | 0.330 | 16.1 |
| 0.9999 | 0.288 | 0.000 | 0.081 | 17.5 |

Published (Table IV): 0.727 detected, 0.15 FP/h, segment sensitivity 0.655, latency 15.2 s. Registered pass rule: detection >= 0.455, FP/h 0.075-0.30.

## Where the false positives are (threshold 0.5, mean over seeds)

| patient | records | hours | event FP/h | share of all FP events |
|---|---|---|---|---|
| chb01 | 7 | 7 | 1.55 | 0.01 |
| chb02 | 3 | 2 | 30.30 | 0.04 |
| chb03 | 7 | 7 | 2.95 | 0.01 |
| chb04 | 3 | 11 | 13.89 | 0.09 |
| chb05 | 5 | 5 | 9.60 | 0.03 |
| chb06 | 7 | 26 | 47.77 | 0.76 |
| chb07 | 3 | 9 | 3.54 | 0.02 |
| chb08 | 5 | 5 | 10.93 | 0.03 |

Per record (mean over seeds): median 2.83 FP/h, 3/40 records with none, max 68.33.
