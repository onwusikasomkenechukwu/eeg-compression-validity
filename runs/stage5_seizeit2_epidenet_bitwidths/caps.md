# Recall at a false-alarm cap (exploratory): runs/stage5_seizeit2_epidenet_bitwidths

53 patient(s), 265 patient-seed values per model. SzCORE event sensitivity at the smoothing width with the most detected seizures among those with false alarms per 24 h at or below the cap.

## Cap: 0.5 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.154 | n/a | n/a | n/a | 174/265 |
| int8 | 0.094 | 0.000 | [-0.033, 0.000] | 33 | 130/265 |
| sim6 | 0.031 | 0.000 | [-0.105, 0.000] | 28 | 123/265 |
| sim4 | 0.005 | 0.000 | [-0.033, 0.000] | 32 | 114/265 |
| w4a8 | 0.088 | 0.000 | [0.000, 0.000] | 33 | 152/265 |
| fp16 | 0.154 | 0.000 | [0.000, 0.000] | 37 | 174/265 |

## Cap: 1 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.184 | n/a | n/a | n/a | 120/265 |
| int8 | 0.099 | 0.000 | [-0.108, 0.000] | 38 | 96/265 |
| sim6 | 0.064 | 0.000 | [-0.155, 0.000] | 38 | 90/265 |
| sim4 | 0.017 | -0.056 | [-0.286, 0.000] | 39 | 73/265 |
| w4a8 | 0.108 | 0.000 | [-0.028, 0.000] | 38 | 99/265 |
| fp16 | 0.188 | 0.000 | [0.000, 0.000] | 39 | 118/265 |

## Cap: 2 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.232 | n/a | n/a | n/a | 82/265 |
| int8 | 0.124 | 0.000 | [-0.009, 0.000] | 43 | 55/265 |
| sim6 | 0.074 | -0.006 | [-0.171, 0.000] | 42 | 62/265 |
| sim4 | 0.027 | -0.040 | [-0.476, 0.000] | 43 | 40/265 |
| w4a8 | 0.155 | 0.000 | [0.000, 0.000] | 43 | 65/265 |
| fp16 | 0.232 | 0.000 | [0.000, 0.000] | 43 | 82/265 |

