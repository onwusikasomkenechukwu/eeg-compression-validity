# Excess latency at FP32's false-alarm rate (s): runs/stage5_seizeit2_epidenet_bitwidths

53 patient(s). Pooled = median over seeds per patient, then over patients.

| model | pooled | 95% patient-bootstrap CI | mixed model mean [95% CI] | censored | undefined |
|---|---|---|---|---|---|
| int8 | 35.49 | [4.65, n/a] | 8.67 [2.83, 14.51] | 52/265 | 141 |
| sim6 | inf | [45.36, n/a] | 13.25 [2.64, 23.86] | 80/265 | 141 |
| sim4 | inf | [n/a, n/a] | 48.91 [16.93, 80.89] | 111/265 | 141 |
| w4a8 | 16.81 | [1.59, n/a] | 3.48 [-7.87, 14.82] | 47/265 | 141 |
| fp16 | 0.00 | [0.00, 0.00] | -4.17 [-12.42, 4.08] | 0/265 | 141 |

