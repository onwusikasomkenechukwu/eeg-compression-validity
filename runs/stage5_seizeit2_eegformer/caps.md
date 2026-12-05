# Recall at a false-alarm cap (exploratory): runs/stage5_seizeit2_eegformer

53 patient(s), 265 patient-seed values per model. SzCORE event sensitivity at the smoothing width with the most detected seizures among those with false alarms per 24 h at or below the cap.

## Cap: 0.5 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.196 | n/a | n/a | n/a | 124/265 |
| int8 | 0.082 | -0.027 | [-0.286, 0.000] | 34 | 111/265 |
| sim6 | 0.035 | -0.023 | [-0.250, 0.000] | 30 | 156/265 |
| sim4 | 0.009 | 0.000 | [-0.333, 0.000] | 25 | 174/265 |
| qat8 | 0.220 | 0.000 | [0.000, 0.000] | 37 | 122/265 |

## Cap: 1 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.200 | n/a | n/a | n/a | 75/265 |
| int8 | 0.099 | -0.040 | [-0.214, 0.000] | 47 | 65/265 |
| sim6 | 0.042 | -0.090 | [-0.275, 0.000] | 38 | 125/265 |
| sim4 | 0.009 | -0.125 | [-0.310, 0.000] | 38 | 118/265 |
| qat8 | 0.237 | 0.000 | [0.000, 0.000] | 46 | 74/265 |

## Cap: 2 false alarms per 24 h

| model | pooled sensitivity (median over seeds) | paired change vs FP32 (median of patients) | 95% patient-bootstrap CI | patients in paired change | cannot reach cap (of patient-seeds) |
|---|---|---|---|---|---|
| fp32 | 0.325 | n/a | n/a | n/a | 36/265 |
| int8 | 0.121 | -0.171 | [-0.335, -0.040] | 50 | 44/265 |
| sim6 | 0.075 | -0.155 | [-0.397, 0.000] | 46 | 77/265 |
| sim4 | 0.017 | -0.375 | [-0.517, -0.127] | 44 | 74/265 |
| qat8 | 0.372 | 0.000 | [0.000, 0.000] | 49 | 40/265 |

