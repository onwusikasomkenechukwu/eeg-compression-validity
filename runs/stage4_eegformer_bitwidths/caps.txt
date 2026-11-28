# Recall at a false-alarm cap (exploratory): runs/stage4_eegformer_bitwidths

24 patient(s), 120 patient-seed values per model. SzCORE event sensitivity at the smoothing width with the most detected seizures among those with false alarms per 24 h at or below the cap.

## Cap: 0.5 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.410 | n/a | n/a | n/a | 64/120 |
| int8 | 0.344 | 0.000 | [0.000, 0.000] | 15 | 57/120 |
| sim6 | 0.347 | 0.000 | [0.000, 0.000] | 15 | 48/120 |
| sim4 | 0.079 | -0.354 | [-0.600, -0.125] | 16 | 25/120 |
| w4a8 | 0.423 | 0.000 | [0.000, 0.000] | 16 | 62/120 |
| fp16 | 0.410 | 0.000 | [0.000, 0.000] | 16 | 64/120 |

## Cap: 1 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.483 | n/a | n/a | n/a | 38/120 |
| int8 | 0.446 | 0.000 | [0.000, 0.000] | 22 | 32/120 |
| sim6 | 0.394 | 0.000 | [0.000, 0.000] | 22 | 22/120 |
| sim4 | 0.096 | -0.500 | [-0.800, -0.292] | 22 | 10/120 |
| w4a8 | 0.545 | 0.000 | [0.000, 0.000] | 22 | 35/120 |
| fp16 | 0.483 | 0.000 | [0.000, 0.000] | 22 | 38/120 |

## Cap: 2 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.503 | n/a | n/a | n/a | 15/120 |
| int8 | 0.460 | 0.000 | [0.000, 0.000] | 23 | 13/120 |
| sim6 | 0.503 | 0.000 | [0.000, 0.000] | 23 | 2/120 |
| sim4 | 0.093 | -0.571 | [-0.833, -0.500] | 23 | 6/120 |
| w4a8 | 0.472 | 0.000 | [0.000, 0.000] | 23 | 15/120 |
| fp16 | 0.509 | 0.000 | [0.000, 0.000] | 23 | 15/120 |

