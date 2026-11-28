# Statistics: runs/stage4_eegformer

24 patient(s); seeds per patient: [5]

## Excess latency at FP32's false-alarm rate (s)

| model | pooled (median of patient medians) | 95% patient-bootstrap CI | mixed model mean [95% CI] | patient SD | concentration (worst 20%) | censored |
|---|---|---|---|---|---|---|
| int8 | 0.25 | [-0.18, 1.00] | 1.43 [0.38, 2.47] | 1.99 | 0.80 | 4 |
| sim6 | -0.50 | [-2.00, 0.88] | 1.23 [-1.30, 3.75] | 5.55 | 1.00 | 10 |
| sim4 | inf | [n/a, n/a] | 27.74 [16.63, 38.85] | 12.67 | 1.00 | 95 |
| qat8 | 0.00 | [-0.17, 0.40] | 0.59 [0.07, 1.11] | 0.00 | 0.80 | 0 |

## H3: FP32 dwell near the threshold predicts each patient's shift

Dwell = share of FP32 test windows within 0.5 logits of the FP32 threshold (pre-registered width; others are sensitivity analyses). Spearman correlation across patients with the patient's median excess latency.

| model | rho, delta=0.25 | rho, delta=0.5 | rho, delta=1.0 |
|---|---|---|---|
| int8 | -0.18 | -0.17 | -0.17 |
| sim6 | -0.15 | -0.15 | -0.16 |
| sim4 | 0.40 | 0.40 | 0.40 |
| qat8 | 0.18 | 0.11 | 0.12 |

Per-patient dwell (delta = 0.5): chb01 0.0046, chb02 0.0046, chb03 0.0038, chb04 0.0019, chb05 0.0032, chb06 0.0033, chb07 0.0019, chb08 0.0035, chb09 0.0051, chb10 0.0056, chb11 0.0029, chb12 0.0040, chb13 0.0028, chb14 0.0031, chb15 0.0027, chb16 0.0080, chb17 0.0031, chb18 0.0032, chb19 0.0020, chb20 0.0030, chb21 0.0021, chb22 0.0027, chb23 0.0018, chb24 0.0053

## H3 premise: quantization error over time

Autocorrelation of (quantized - FP32) logit differences within test records, median over jobs:

| model | lag 1 s | lag 2 s | lag 4 s | lag 8 s |
|---|---|---|---|---|
| int8 | 0.26 | 0.23 | 0.28 | 0.15 |
| sim4 | 0.49 | 0.45 | 0.47 | 0.30 |

Overlapping windows share 3 of 4 s of input at lag 1 s, so some correlation at short lags is expected from the input alone; the question is how fast it decays relative to the smoothing width.

## Window-counted FP/h vs SzCORE false alarms (FP32, 12 s smoothing), per patient

chb01 3.6x, chb02 2.3x, chb03 4.6x, chb04 2.2x, chb05 1.5x, chb06 2.5x, chb07 3.2x, chb08 2.5x, chb09 5.2x, chb10 2.3x, chb11 1.9x, chb12 5.8x, chb13 4.4x, chb14 2.3x, chb15 6.9x, chb16 6.8x, chb17 3.8x, chb18 5.2x, chb19 4.0x, chb20 4.1x, chb21 2.6x, chb22 2.4x, chb23 4.0x, chb24 3.0x

Median ratio 3.4x over 24 patient(s) with at least one alarm.

