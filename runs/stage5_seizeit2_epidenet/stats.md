# Statistics: runs/stage5_seizeit2_epidenet

53 patient(s); seeds per patient: [5]

## Excess latency at FP32's false-alarm rate (s)

| model | pooled (median of patient medians) | 95% patient-bootstrap CI | mixed model mean [95% CI] | patient SD | concentration (worst 20%) | censored |
|---|---|---|---|---|---|---|
| int8 | 35.49 | [4.65, n/a] | 8.67 [2.83, 14.51] | 11.21 | 1.00 | 52 |
| sim6 | inf | [45.36, n/a] | 13.25 [2.64, 23.86] | 18.17 | 1.00 | 80 |
| sim4 | inf | [n/a, n/a] | 48.91 [16.93, 80.89] | 35.12 | 1.00 | 111 |
| qat8 | 1.59 | [0.54, 17.91] | 5.08 [1.20, 8.95] | 8.09 | 1.00 | 22 |

## H3: FP32 dwell near the threshold predicts each patient's shift

Dwell = share of FP32 test windows within 0.5 logits of the FP32 threshold (pre-registered width; others are sensitivity analyses). Spearman correlation across patients with the patient's median excess latency.

| model | rho, delta=0.25 | rho, delta=0.5 | rho, delta=1.0 |
|---|---|---|---|
| int8 | -0.32 | -0.36 | -0.32 |
| sim6 | -0.59 | -0.58 | -0.53 |
| sim4 | -0.50 | -0.50 | -0.50 |
| qat8 | -0.12 | -0.13 | -0.13 |

Per-patient dwell (delta = 0.5): sub-001 0.0063, sub-002 0.0187, sub-011 0.0068, sub-015 0.0043, sub-022 0.0096, sub-026 0.0056, sub-028 0.0245, sub-030 0.0110, sub-034 0.0034, sub-035 0.0078, sub-039 0.0095, sub-042 0.0343, sub-043 0.0054, sub-047 0.0058, sub-052 0.0325, sub-055 0.2058, sub-056 0.0043, sub-060 0.0244, sub-062 0.3039, sub-066 0.0205, sub-068 0.1439, sub-071 0.0077, sub-072 0.0067, sub-073 0.0088, sub-074 0.0072, sub-076 0.0060, sub-077 0.0149, sub-079 0.0098, sub-080 0.0059, sub-081 0.0364, sub-084 0.0029, sub-085 0.1510, sub-086 0.0065, sub-087 0.0283, sub-089 0.0052, sub-090 0.0712, sub-091 0.0490, sub-092 0.0129, sub-094 0.0089, sub-097 0.0682, sub-101 0.0415, sub-103 0.0542, sub-109 0.3473, sub-112 0.0053, sub-113 0.0357, sub-114 0.2373, sub-115 0.0047, sub-116 0.0040, sub-117 0.0119, sub-119 0.0042, sub-120 0.7851, sub-121 0.0125, sub-122 0.0104

## H3 premise: quantization error over time

Autocorrelation of (quantized - FP32) logit differences within test records, median over jobs:

| model | lag 1 s | lag 2 s | lag 4 s | lag 8 s |
|---|---|---|---|---|
| int8 | 0.82 | 0.67 | 0.43 | 0.37 |
| sim4 | 0.85 | 0.72 | 0.48 | 0.40 |

Overlapping windows share 3 of 4 s of input at lag 1 s, so some correlation at short lags is expected from the input alone; the question is how fast it decays relative to the smoothing width.

## Window-counted FP/h vs SzCORE false alarms (FP32, 12 s smoothing), per patient

sub-001 6.8x, sub-002 37.1x, sub-011 9.7x, sub-015 16.0x, sub-022 6.5x, sub-026 8.6x, sub-028 7.0x, sub-030 15.6x, sub-034 6.5x, sub-035 10.1x, sub-039 8.3x, sub-042 16.3x, sub-043 7.2x, sub-047 7.7x, sub-052 39.1x, sub-055 6.1x, sub-056 7.0x, sub-060 12.0x, sub-062 6.9x, sub-066 9.9x, sub-068 12.2x, sub-071 7.2x, sub-072 8.9x, sub-073 14.0x, sub-074 9.1x, sub-076 5.8x, sub-077 7.2x, sub-079 6.0x, sub-080 7.4x, sub-081 7.5x, sub-084 6.6x, sub-085 6.9x, sub-086 7.8x, sub-087 29.0x, sub-089 4.3x, sub-090 2.7x, sub-091 7.0x, sub-092 4.8x, sub-094 6.9x, sub-097 11.8x, sub-101 16.5x, sub-103 26.0x, sub-109 18.4x, sub-112 4.9x, sub-113 17.5x, sub-114 18.2x, sub-115 7.7x, sub-116 8.6x, sub-117 21.8x, sub-119 6.8x, sub-120 2.6x, sub-121 6.9x, sub-122 32.9x

Median ratio 7.7x over 53 patient(s) with at least one alarm.

