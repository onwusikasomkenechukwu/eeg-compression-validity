# Excess latency at FP32's false-alarm rate (s): runs/stage5_seizeit2_eegformer_bitwidths

53 patient(s). Pooled = median over seeds per patient, then over patients.

| model | pooled | 95% patient-bootstrap CI | mixed model mean [95% CI] | censored | undefined |
|---|---|---|---|---|---|
| int8 | inf | [n/a, n/a] | 6.15 [0.77, 11.53] | 96/265 | 124 |
| sim6 | inf | [n/a, n/a] | 24.88 [12.85, 36.92] | 108/265 | 124 |
| sim4 | inf | [n/a, n/a] | n/a | 137/265 | 124 |
| w4a8 | 18.85 | [4.03, n/a] | 4.21 [-4.29, 12.72] | 58/265 | 124 |
| fp16 | 0.00 | [0.00, 0.00] | -0.04 [-0.13, 0.05] | 0/265 | 124 |

