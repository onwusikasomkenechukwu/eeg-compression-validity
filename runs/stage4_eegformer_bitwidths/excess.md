# Excess latency at FP32's false-alarm rate (s): runs/stage4_eegformer_bitwidths

24 patient(s). Pooled = median over seeds per patient, then over patients.

| model | pooled | 95% patient-bootstrap CI | mixed model mean [95% CI] | censored | undefined |
|---|---|---|---|---|---|
| int8 | 0.25 | [-0.18, 1.00] | 1.43 [0.38, 2.47] | 4/120 | 5 |
| sim6 | -0.50 | [-2.00, 0.88] | 1.23 [-1.30, 3.75] | 10/120 | 5 |
| sim4 | inf | [n/a, n/a] | 27.74 [16.63, 38.85] | 95/120 | 5 |
| w4a8 | 0.00 | [-0.44, 0.57] | 0.34 [-0.07, 0.75] | 0/120 | 5 |
| fp16 | 0.00 | [0.00, 0.00] | -0.02 [-0.07, 0.03] | 0/120 | 5 |

