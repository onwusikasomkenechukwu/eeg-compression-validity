# Statistics: runs/stage5_seizeit2_eegformer

53 patient(s); seeds per patient: [5]

## Excess latency at FP32's false-alarm rate (s)

| model | pooled (median of patient medians) | 95% patient-bootstrap CI | mixed model mean [95% CI] | patient SD | concentration (worst 20%) | censored |
|---|---|---|---|---|---|---|
| int8 | inf | [n/a, n/a] | 6.15 [0.77, 11.53] | 7.70 | 1.00 | 96 |
| sim6 | inf | [n/a, n/a] | 24.88 [12.85, 36.92] | 18.36 | 1.00 | 108 |
| sim4 | inf | [n/a, n/a] | n/a (fewer than 3 patients) | n/a | 1.00 | 137 |
| qat8 | 0.49 | [0.00, 1.16] | 1.66 [-0.21, 3.53] | 4.74 | 1.00 | 7 |

## H3: FP32 dwell near the threshold predicts each patient's shift

Dwell = share of FP32 test windows within 0.5 logits of the FP32 threshold (pre-registered width; others are sensitivity analyses). Spearman correlation across patients with the patient's median excess latency.

| model | rho, delta=0.25 | rho, delta=0.5 | rho, delta=1.0 |
|---|---|---|---|
| int8 | -0.42 | -0.42 | -0.42 |
| sim6 | -0.68 | -0.68 | -0.68 |
| sim4 | n/a | n/a | n/a |
| qat8 | 0.09 | 0.09 | 0.09 |

Per-patient dwell (delta = 0.5): sub-001 0.0035, sub-002 0.0074, sub-011 0.0043, sub-015 0.0044, sub-022 0.0036, sub-026 0.0117, sub-028 0.0032, sub-030 0.0046, sub-034 0.0020, sub-035 0.0100, sub-039 0.0025, sub-042 0.0099, sub-043 0.0028, sub-047 0.0051, sub-052 0.0241, sub-055 0.0045, sub-056 0.0033, sub-060 0.0163, sub-062 0.0043, sub-066 0.0051, sub-068 0.0027, sub-071 0.0033, sub-072 0.0044, sub-073 0.0068, sub-074 0.0057, sub-076 0.0030, sub-077 0.0108, sub-079 0.0043, sub-080 0.0034, sub-081 0.0037, sub-084 0.0029, sub-085 0.0048, sub-086 0.0039, sub-087 0.0107, sub-089 0.0025, sub-090 0.0468, sub-091 0.0288, sub-092 0.0035, sub-094 0.0077, sub-097 0.0355, sub-101 0.0035, sub-103 0.0041, sub-109 0.0094, sub-112 0.0045, sub-113 0.0185, sub-114 0.0072, sub-115 0.0030, sub-116 0.0032, sub-117 0.0024, sub-119 0.0021, sub-120 0.0162, sub-121 0.0026, sub-122 0.0060

## H3 premise: quantization error over time

Autocorrelation of (quantized - FP32) logit differences within test records, median over jobs:

| model | lag 1 s | lag 2 s | lag 4 s | lag 8 s |
|---|---|---|---|---|
| int8 | 0.63 | 0.59 | 0.59 | 0.43 |
| sim4 | 0.74 | 0.70 | 0.69 | 0.52 |

Overlapping windows share 3 of 4 s of input at lag 1 s, so some correlation at short lags is expected from the input alone; the question is how fast it decays relative to the smoothing width.

## Window-counted FP/h vs SzCORE false alarms (FP32, 12 s smoothing), per patient

sub-001 2.4x, sub-002 2.6x, sub-011 3.3x, sub-015 4.1x, sub-022 3.5x, sub-026 15.6x, sub-028 2.7x, sub-030 2.4x, sub-034 2.7x, sub-035 4.9x, sub-039 3.1x, sub-042 3.4x, sub-043 1.8x, sub-047 3.4x, sub-052 9.7x, sub-055 3.2x, sub-056 4.8x, sub-060 3.6x, sub-062 1.7x, sub-066 4.7x, sub-068 1.5x, sub-071 2.1x, sub-072 2.7x, sub-073 4.1x, sub-074 3.6x, sub-076 1.6x, sub-077 1.7x, sub-079 1.4x, sub-080 2.6x, sub-081 4.0x, sub-084 3.9x, sub-085 2.0x, sub-086 5.5x, sub-087 5.0x, sub-089 1.7x, sub-090 3.9x, sub-091 9.0x, sub-092 2.3x, sub-094 2.3x, sub-097 5.3x, sub-101 6.6x, sub-103 5.9x, sub-109 5.7x, sub-112 2.1x, sub-113 5.9x, sub-114 4.6x, sub-115 2.8x, sub-116 4.4x, sub-117 4.5x, sub-119 4.1x, sub-120 3.0x, sub-121 2.9x, sub-122 17.3x

Median ratio 3.4x over 53 patient(s) with at least one alarm.

