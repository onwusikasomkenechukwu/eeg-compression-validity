# EEGformer check C: post-hoc diagnosis (exploratory)

Saved FP32 scores of `runs/eegformer_check_unweighted` re-scored with the paper's protocol at decision thresholds above the registered 0.5. Reproduces the registered report at 0.5: **yes**.

| threshold | seizures detected (mean over seeds) | event FP/h | segment sensitivity | mean latency (s) |
|---|---|---|---|---|
| 0.5 | 0.992 | 9.175 | 0.880 | 6.1 |
| 0.7 | 0.977 | 8.508 | 0.859 | 6.4 |
| 0.9 | 0.902 | 4.695 | 0.815 | 6.8 |
| 0.95 | 0.864 | 2.471 | 0.785 | 6.8 |
| 0.98 | 0.826 | 1.110 | 0.739 | 7.4 |
| 0.99 | 0.811 | 0.681 | 0.708 | 8.3 |
| 0.995 | 0.795 | 0.284 | 0.658 | 8.7 |
| 0.998 | 0.773 | 0.065 | 0.565 | 10.6 |
| 0.999 | 0.727 | 0.014 | 0.453 | 13.6 |
| 0.9995 | 0.659 | 0.000 | 0.337 | 15.5 |
| 0.9999 | 0.402 | 0.000 | 0.104 | 19.2 |

Published (Table IV): 0.727 detected, 0.15 FP/h, segment sensitivity 0.655, latency 15.2 s. Registered pass rule: detection >= 0.455, FP/h 0.075-0.30.

## Where the false positives are (threshold 0.5, mean over seeds)

| patient | records | hours | event FP/h | share of all FP events |
|---|---|---|---|---|
| chb01 | 7 | 7 | 0.95 | 0.01 |
| chb02 | 3 | 2 | 15.00 | 0.05 |
| chb03 | 7 | 7 | 1.48 | 0.02 |
| chb04 | 3 | 11 | 10.10 | 0.16 |
| chb05 | 5 | 5 | 6.27 | 0.05 |
| chb06 | 7 | 26 | 15.77 | 0.62 |
| chb07 | 3 | 9 | 2.25 | 0.03 |
| chb08 | 5 | 5 | 7.53 | 0.06 |

Per record (mean over seeds): median 1.21 FP/h, 6/40 records with none, max 52.94.
