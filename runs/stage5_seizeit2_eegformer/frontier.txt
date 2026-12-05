# Stage 0 summary

## sub-001

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 8/20 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9914 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/20 [(1, 0, 0.9872), (3, 0, 0.9886), (3, 1, 0.9875), (1, 2, 0.9826), (3, 2, 0.9885), (3, 3, 0.9857), (1, 4, 0.977)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.89 | 0.86 | 0.753 | 0.9975 | 4/4 |
| 1 | 2.59 | 0.91 | 0.725 | 0.9975 | 4/4 |
| 2 | 3.01 | 0.92 | 0.753 | 0.9975 | 4/4 |
| 3 | 2.71 | 0.87 | 0.683 | 0.9974 | 4/4 |
| 4 | 3.72 | 1.29 | 0.656 | 0.9965 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.86 | 0.44 | 2.0 |
| 1 | 0.91 | 0.45 | 2.0 |
| 2 | 0.92 | 0.39 | 2.3 |
| 3 | 0.87 | 0.33 | 2.7 |
| 4 | 1.29 | 0.44 | 2.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.6 | 13.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 7.4 | 15.0 | 4/4 | -0.2 | 8.5 | -0.5 |
| 0 | sim8 | 7.9 | 14.0 | 4/4 | -0.8 | 9.3 | -1.7 |
| 0 | sim6 | 3.4 | inf | 2/4 | 58.5 | 4.0 | n/a |
| 0 | sim4 | 17.3 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 11.3 | 13.5 | 4/4 | 0.4 | 12.8 | 0.7 |
| 1 | fp32 | 10.8 | 14.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.3 | 22.5 | 3/4 | 5.0 | 4.9 | n/a |
| 1 | sim8 | 7.9 | 13.5 | 4/4 | -2.1 | 8.8 | -3.5 |
| 1 | sim6 | 4.5 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 10.6 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 11.3 | 13.5 | 4/4 | -0.3 | 12.4 | -0.6 |
| 2 | fp32 | 9.5 | 13.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.4 | 17.5 | 4/4 | 0.5 | 6.7 | 1.4 |
| 2 | sim8 | 6.1 | 14.0 | 4/4 | -0.9 | 9.1 | -2.2 |
| 2 | sim6 | 8.3 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim4 | 7.7 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 10.4 | 13.5 | 4/4 | 0.7 | 13.5 | 0.9 |
| 3 | fp32 | 7.9 | 12.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.8 | 25.5 | 3/4 | 11.3 | 10.8 | n/a |
| 3 | sim8 | 6.3 | 13.5 | 4/4 | 0.2 | 10.4 | 0.5 |
| 3 | sim6 | 5.6 | inf | 1/4 | inf | n/a | n/a |
| 3 | sim4 | 9.7 | inf | 1/4 | inf | n/a | n/a |
| 3 | qat8 | 6.3 | 12.5 | 4/4 | -0.7 | 10.6 | -1.6 |
| 4 | fp32 | 10.6 | 13.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 5.9 | 15.0 | 4/4 | -1.2 | 6.1 | -2.5 |
| 4 | sim8 | 5.9 | 14.0 | 4/4 | -1.3 | 7.3 | -3.2 |
| 4 | sim6 | 8.8 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim4 | 22.1 | inf | 1/4 | inf | n/a | n/a |
| 4 | qat8 | 10.6 | 13.0 | 4/4 | 0.0 | 12.0 | 0.0 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.6', '-0.4', '-2.5', '-0.5', '-0.6', '-0.9', '-3.1', '-1.1', '0.7', '1.2', '-1.9', '0.6', '2.7', '3.0', '2.2', '3.2', '0.5', '1.1', '0.1', '-2.0']
95% band: (-2.828125, 3.1014705882352955)

![sub-001 frontier](sub-001_frontier.png)

## sub-002

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 29/35 jobs; ONNX FP32 export max |logit diff| 6.68e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/35 [(3, 0, 0.9886), (1, 1, 0.988), (3, 1, 0.9886), (6, 1, 0.9888), (1, 2, 0.989), (3, 3, 0.9895), (6, 3, 0.9883), (3, 4, 0.9885), (6, 4, 0.9848)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.91 | 1.17 | 0.412 | 0.9978 | 14/15 |
| 1 | 3.52 | 1.14 | 0.402 | 0.9983 | 14/15 |
| 2 | 3.10 | 1.26 | 0.384 | 0.9979 | 13/15 |
| 3 | 3.16 | 1.07 | 0.398 | 0.9973 | 13/15 |
| 4 | 3.56 | 1.29 | 0.409 | 0.9979 | 14/15 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.17 | 0.49 | 2.4 |
| 1 | 1.14 | 0.43 | 2.6 |
| 2 | 1.26 | 0.41 | 3.0 |
| 3 | 1.07 | 0.41 | 2.6 |
| 4 | 1.29 | 0.52 | 2.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.9 | 41.0 | 14/15 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.7 | 40.0 | 14/15 | -1.6 | 10.8 | -4.2 |
| 0 | sim8 | 10.2 | 39.0 | 14/15 | -3.3 | 10.7 | -4.4 |
| 0 | sim6 | 2.9 | 53.0 | 11/15 | 5.0 | 4.0 | n/a |
| 0 | sim4 | 32.4 | inf | 3/15 | inf | n/a | n/a |
| 0 | qat8 | 8.2 | 40.0 | 14/15 | -2.9 | 8.2 | -6.4 |
| 1 | fp32 | 10.4 | 40.0 | 14/15 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.6 | 39.0 | 14/15 | -4.5 | 5.1 | -6.9 |
| 1 | sim8 | 7.7 | 42.0 | 14/15 | 0.7 | 9.4 | 1.5 |
| 1 | sim6 | 2.2 | 58.0 | 10/15 | 13.6 | 5.3 | n/a |
| 1 | sim4 | 35.6 | inf | 4/15 | inf | n/a | n/a |
| 1 | qat8 | 9.9 | 43.0 | 14/15 | 2.1 | 11.4 | 1.2 |
| 2 | fp32 | 9.9 | 43.0 | 14/15 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.3 | 45.0 | 13/15 | -1.1 | 9.6 | -0.9 |
| 2 | sim8 | 8.7 | 42.0 | 14/15 | -1.4 | 11.2 | -1.6 |
| 2 | sim6 | 15.2 | inf | 3/15 | inf | n/a | n/a |
| 2 | sim4 | 29.8 | inf | 3/15 | inf | n/a | n/a |
| 2 | qat8 | 10.2 | 45.0 | 14/15 | 2.2 | 12.3 | 2.8 |
| 3 | fp32 | 9.9 | 40.0 | 13/15 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 3.4 | 38.0 | 13/15 | -4.0 | 6.2 | -6.9 |
| 3 | sim8 | 9.9 | 38.0 | 13/15 | -2.0 | 12.0 | -2.1 |
| 3 | sim6 | 2.4 | 47.0 | 12/15 | 3.0 | 4.0 | n/a |
| 3 | sim4 | 35.3 | inf | 4/15 | inf | n/a | n/a |
| 3 | qat8 | 10.9 | 39.0 | 13/15 | -0.5 | 13.0 | -1.0 |
| 4 | fp32 | 12.6 | 38.0 | 14/15 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.8 | 41.0 | 13/15 | 0.9 | 7.8 | 7.5 |
| 4 | sim8 | 10.6 | 39.0 | 14/15 | -0.3 | 10.2 | -0.5 |
| 4 | sim6 | 18.9 | 49.0 | 12/15 | 26.0 | 40.5 | 16.2 |
| 4 | sim4 | 10.2 | inf | 1/15 | inf | n/a | n/a |
| 4 | qat8 | 11.1 | 39.0 | 14/15 | 0.5 | 11.0 | 1.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.0', '1.3', '-2.7', '-2.2', '1.9', '2.8', '-0.4', '0.2', '-0.9', '-2.8', '-3.0', '-2.2', '2.1', '0.2', '3.0', '0.8', '2.7', '2.0', '4.0', '-0.4']
95% band: (-2.9049999999999985, 3.5249999999999986)

![sub-002 frontier](sub-002_frontier.png)

## sub-011

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 12/15 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9963 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9972 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.75 | 0.78 | 0.220 | 0.9984 | 2/4 |
| 1 | 2.22 | 1.24 | 0.200 | 0.9976 | 1/4 |
| 2 | 1.31 | 0.56 | 0.000 | 0.9989 | 0/4 |
| 3 | 3.06 | 2.00 | 0.081 | 0.9961 | 2/4 |
| 4 | 2.55 | 1.54 | 0.281 | 0.9970 | 2/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.78 | 0.33 | 2.4 |
| 1 | 1.24 | 0.36 | 3.4 |
| 2 | 0.56 | 0.21 | 2.6 |
| 3 | 2.00 | 0.45 | 4.5 |
| 4 | 1.54 | 0.49 | 3.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.8 | inf | 1/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.3 | inf | 1/4 | n/a | n/a | n/a |
| 0 | sim8 | 7.2 | inf | 1/4 | n/a | n/a | n/a |
| 0 | sim6 | 3.6 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 10.6 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 6.4 | inf | 1/4 | n/a | n/a | n/a |
| 1 | fp32 | 8.7 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.0 | inf | 2/4 | n/a | n/a | n/a |
| 1 | sim8 | 8.9 | inf | 2/4 | n/a | n/a | n/a |
| 1 | sim6 | 2.1 | inf | 1/4 | n/a | n/a | n/a |
| 1 | sim4 | 6.6 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 8.7 | inf | 2/4 | n/a | n/a | n/a |
| 2 | fp32 | 5.1 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.3 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim8 | 5.7 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim6 | 1.3 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 13.6 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 7.8 | inf | 0/4 | n/a | n/a | n/a |
| 3 | fp32 | 10.8 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 13.1 | inf | 2/4 | n/a | n/a | n/a |
| 3 | sim8 | 10.6 | inf | 2/4 | n/a | n/a | n/a |
| 3 | sim6 | 9.3 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim4 | 7.0 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 12.1 | inf | 2/4 | n/a | n/a | n/a |
| 4 | fp32 | 11.6 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 12.5 | inf | 1/4 | n/a | n/a | n/a |
| 4 | sim8 | 12.7 | inf | 2/4 | n/a | n/a | n/a |
| 4 | sim6 | 15.5 | inf | 1/4 | n/a | n/a | n/a |
| 4 | sim4 | 5.5 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 11.4 | inf | 2/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-011 frontier](sub-011_frontier.png)

## sub-015

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 14/30 jobs; ONNX FP32 export max |logit diff| 4.05e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9960 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9958 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/30 [(1, 0, 0.9793), (4, 0, 0.9899), (1, 1, 0.9871), (4, 1, 0.9884), (1, 2, 0.9839), (4, 2, 0.9895), (1, 3, 0.9839), (1, 4, 0.9838), (4, 4, 0.9811)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.81 | 0.88 | 0.262 | 0.9960 | 5/9 |
| 1 | 1.85 | 0.88 | 0.325 | 0.9968 | 7/9 |
| 2 | 2.12 | 1.16 | 0.311 | 0.9952 | 6/9 |
| 3 | 2.48 | 1.39 | 0.291 | 0.9966 | 5/9 |
| 4 | 1.92 | 0.97 | 0.322 | 0.9934 | 6/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.88 | 0.20 | 4.3 |
| 1 | 0.88 | 0.21 | 4.1 |
| 2 | 1.16 | 0.37 | 3.1 |
| 3 | 1.39 | 0.28 | 4.9 |
| 4 | 0.97 | 0.21 | 4.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.9 | 27.0 | 6/9 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.8 | 36.0 | 5/9 | 7.5 | 10.8 | 4.8 |
| 0 | sim8 | 4.1 | 25.0 | 7/9 | -2.8 | 10.5 | n/a |
| 0 | sim6 | 2.7 | 32.0 | 5/9 | 1.3 | 6.3 | 0.6 |
| 0 | sim4 | 3.5 | inf | 0/9 | inf | n/a | n/a |
| 0 | qat8 | 4.9 | 24.0 | 6/9 | -3.0 | 12.0 | -0.6 |
| 1 | fp32 | 5.1 | 19.0 | 8/9 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.7 | 19.0 | 8/9 | 4.0 | 13.3 | 0.5 |
| 1 | sim8 | 5.4 | 19.0 | 8/9 | 0.9 | 12.6 | 0.3 |
| 1 | sim6 | 2.2 | inf | 4/9 | 9.3 | 4.6 | n/a |
| 1 | sim4 | 21.4 | inf | 1/9 | inf | n/a | n/a |
| 1 | qat8 | 5.7 | 20.0 | 8/9 | 2.5 | 14.0 | 1.5 |
| 2 | fp32 | 8.9 | 18.0 | 8/9 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.9 | 19.0 | 8/9 | 0.6 | 11.2 | 1.6 |
| 2 | sim8 | 8.9 | 18.0 | 8/9 | 0.0 | 12.0 | 0.0 |
| 2 | sim6 | 12.5 | 30.0 | 6/9 | inf | n/a | n/a |
| 2 | sim4 | 13.5 | inf | 0/9 | inf | n/a | n/a |
| 2 | qat8 | 9.7 | 19.0 | 7/9 | 1.3 | 12.7 | 3.0 |
| 3 | fp32 | 6.8 | 24.0 | 7/9 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 10.0 | 24.0 | 7/9 | 4.0 | 17.1 | 3.2 |
| 3 | sim8 | 4.9 | 25.0 | 7/9 | 0.1 | 10.1 | 0.1 |
| 3 | sim6 | 4.9 | 27.0 | 7/9 | 1.8 | 9.7 | 5.0 |
| 3 | sim4 | 21.9 | inf | 2/9 | inf | n/a | n/a |
| 3 | qat8 | 8.7 | 22.0 | 7/9 | 3.0 | 20.4 | 1.1 |
| 4 | fp32 | 5.1 | 21.0 | 7/9 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.3 | 22.0 | 7/9 | 0.5 | 10.9 | 0.7 |
| 4 | sim8 | 4.9 | 22.0 | 7/9 | 0.5 | 11.3 | 0.3 |
| 4 | sim6 | 1.6 | 27.0 | 7/9 | 2.3 | 6.7 | n/a |
| 4 | sim4 | 17.1 | inf | 1/9 | inf | n/a | n/a |
| 4 | qat8 | 4.9 | 21.0 | 7/9 | -0.1 | 11.7 | -0.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-6.8', '-4.7', '0.8', '-5.6', '7.8', '3.0', '7.0', '2.0', '5.2', '-1.2', '1.6', '0.5', '1.2', '-6.0', '-3.8', '-4.5', '5.8', '-2.0', '1.0', '5.0']
95% band: (-6.42, 7.393749999999999)

![sub-015 frontier](sub-015_frontier.png)

## sub-022

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 17/20 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9922 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9927 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9921 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/20 [(1, 0, 0.9829), (1, 1, 0.9729), (1, 2, 0.9832), (1, 3, 0.9766), (1, 4, 0.9698)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.24 | 0.57 | 0.160 | 0.9985 | 4/7 |
| 1 | 3.33 | 1.33 | 0.149 | 0.9964 | 4/7 |
| 2 | 2.34 | 0.81 | 0.125 | 0.9977 | 3/7 |
| 3 | 3.29 | 1.32 | 0.137 | 0.9968 | 3/7 |
| 4 | 3.71 | 1.64 | 0.171 | 0.9957 | 4/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.57 | 0.19 | 3.1 |
| 1 | 1.33 | 0.43 | 3.1 |
| 2 | 0.81 | 0.27 | 3.0 |
| 3 | 1.32 | 0.40 | 3.3 |
| 4 | 1.64 | 0.33 | 5.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.4 | 38.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.1 | inf | 0/7 | inf | n/a | n/a |
| 0 | sim8 | 8.5 | inf | 3/7 | inf | n/a | n/a |
| 0 | sim6 | 0.2 | inf | 0/7 | inf | n/a | n/a |
| 0 | sim4 | 12.7 | inf | 0/7 | inf | n/a | n/a |
| 0 | qat8 | 2.7 | 56.0 | 5/7 | 16.3 | 10.3 | 7.6 |
| 1 | fp32 | 10.4 | 35.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.0 | inf | 1/7 | inf | n/a | n/a |
| 1 | sim8 | 0.2 | inf | 1/7 | inf | n/a | n/a |
| 1 | sim6 | 1.9 | inf | 0/7 | inf | n/a | n/a |
| 1 | sim4 | 1.9 | inf | 0/7 | inf | n/a | n/a |
| 1 | qat8 | 11.0 | 52.0 | 6/7 | 17.5 | 13.0 | 10.2 |
| 2 | fp32 | 6.6 | 45.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.9 | inf | 2/7 | inf | n/a | n/a |
| 2 | sim8 | 3.0 | inf | 0/7 | inf | n/a | n/a |
| 2 | sim6 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 2 | sim4 | 30.2 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 6.3 | 69.0 | 5/7 | 22.6 | 11.8 | 3.4 |
| 3 | fp32 | 9.5 | 36.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.8 | inf | 2/7 | inf | n/a | n/a |
| 3 | sim8 | 1.7 | inf | 1/7 | inf | n/a | n/a |
| 3 | sim6 | 8.2 | inf | 0/7 | inf | n/a | n/a |
| 3 | sim4 | 38.3 | inf | 0/7 | inf | n/a | n/a |
| 3 | qat8 | 11.8 | 36.0 | 6/7 | 27.1 | 18.1 | 2.3 |
| 4 | fp32 | 7.8 | 53.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.5 | inf | 2/7 | inf | n/a | n/a |
| 4 | sim8 | 0.8 | inf | 1/7 | inf | n/a | n/a |
| 4 | sim6 | 8.7 | inf | 0/7 | inf | n/a | n/a |
| 4 | sim4 | 26.9 | inf | 0/7 | inf | n/a | n/a |
| 4 | qat8 | 8.9 | 51.0 | 5/7 | -0.1 | 14.5 | -0.1 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['25.4', '12.5', '36.9', 'inf', '-1.0', '-1.0', '0.6', '5.3', '-9.0', '13.4', '14.9', '13.0', '-1.7', '5.3', '0.4', '8.5', '-18.1', '1.0', '-11.7', '6.2']
95% band: (-15.193421052631578, 31.728151260504205)

![sub-022 frontier](sub-022_frontier.png)

## sub-026

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 8/20 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9741 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9830 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9869 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9853 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/20 [(0, 0, 0.9478), (1, 0, 0.9763), (0, 1, 0.9669), (1, 1, 0.9761), (1, 2, 0.9799), (0, 3, 0.976), (1, 3, 0.9766), (0, 4, 0.9719), (1, 4, 0.9796)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 11.73 | 11.03 | 0.898 | 0.9829 | 4/4 |
| 1 | 7.73 | 7.06 | 0.898 | 0.9880 | 4/4 |
| 2 | 2.13 | 1.21 | 0.898 | 0.9944 | 4/4 |
| 3 | 6.30 | 5.64 | 0.853 | 0.9894 | 4/4 |
| 4 | 6.53 | 6.10 | 0.898 | 0.9895 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 11.03 | 0.45 | 24.4 |
| 1 | 7.06 | 0.38 | 18.8 |
| 2 | 1.21 | 0.34 | 3.5 |
| 3 | 5.64 | 0.44 | 12.8 |
| 4 | 6.10 | 0.38 | 16.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.9 | 11.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.5 | inf | 1/4 | inf | n/a | n/a |
| 0 | sim8 | 8.5 | 15.0 | 4/4 | 1.9 | 7.4 | n/a |
| 0 | sim6 | 11.1 | 32.0 | 3/4 | 21.2 | 13.3 | n/a |
| 0 | sim4 | 9.0 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 10.9 | 12.0 | 4/4 | 0.5 | 12.0 | 0.5 |
| 1 | fp32 | 9.0 | 11.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.5 | inf | 2/4 | inf | n/a | n/a |
| 1 | sim8 | 8.2 | 26.0 | 4/4 | 11.8 | 10.3 | n/a |
| 1 | sim6 | 10.1 | inf | 2/4 | inf | n/a | n/a |
| 1 | sim4 | 8.2 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 10.1 | 11.0 | 4/4 | 1.6 | 15.2 | 1.1 |
| 2 | fp32 | 8.2 | 12.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.7 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim8 | 4.5 | 55.0 | 3/4 | 29.0 | 4.0 | n/a |
| 2 | sim6 | 0.5 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim4 | 2.9 | inf | 1/4 | inf | n/a | n/a |
| 2 | qat8 | 4.5 | 11.5 | 4/4 | -3.8 | 6.0 | -3.8 |
| 3 | fp32 | 10.6 | 12.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.1 | inf | 1/4 | inf | n/a | n/a |
| 3 | sim8 | 8.5 | 34.0 | 3/4 | 2.7 | 5.1 | n/a |
| 3 | sim6 | 7.7 | inf | 1/4 | inf | n/a | n/a |
| 3 | sim4 | 10.6 | inf | 1/4 | inf | n/a | n/a |
| 3 | qat8 | 6.1 | 12.0 | 4/4 | -3.5 | 4.0 | -4.5 |
| 4 | fp32 | 9.0 | 11.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 10.9 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim8 | 8.5 | 28.0 | 4/4 | 15.3 | 9.3 | n/a |
| 4 | sim6 | 9.3 | inf | 2/4 | inf | n/a | n/a |
| 4 | sim4 | 9.5 | inf | 1/4 | inf | n/a | n/a |
| 4 | qat8 | 9.0 | 10.5 | 4/4 | -0.5 | 12.0 | -0.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-2.8', '-2.2', '0.2', '-2.8', '6.5', '-0.5', '5.0', '0.0', '20.7', '3.0', '5.5', '2.0', '0.0', '-3.1', '-2.6', '-3.2', '6.5', '0.0', '-0.5', '5.0']
95% band: (-3.1441025641025653, 13.95499999999998)

![sub-026 frontier](sub-026_frontier.png)

## sub-028

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 4/15 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/15 [(1, 3, 0.9863)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.73 | 1.18 | 0.587 | 0.9978 | 3/4 |
| 1 | 2.19 | 0.84 | 0.563 | 0.9982 | 3/4 |
| 2 | 2.46 | 1.03 | 0.492 | 0.9976 | 3/4 |
| 3 | 3.70 | 1.72 | 0.563 | 0.9971 | 3/4 |
| 4 | 2.52 | 1.04 | 0.611 | 0.9980 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.18 | 0.47 | 2.5 |
| 1 | 0.84 | 0.32 | 2.6 |
| 2 | 1.03 | 0.38 | 2.7 |
| 3 | 1.72 | 0.51 | 3.4 |
| 4 | 1.04 | 0.43 | 2.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.4 | 8.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 12.5 | inf | 0/4 | inf | n/a | n/a |
| 0 | sim8 | 10.0 | 12.5 | 3/4 | 3.4 | 10.8 | 11.7 |
| 0 | sim6 | 9.8 | inf | 2/4 | inf | n/a | n/a |
| 0 | sim4 | 4.3 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 7.9 | 9.0 | 3/4 | -1.0 | 8.9 | -2.4 |
| 1 | fp32 | 7.6 | 10.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.6 | inf | 0/4 | 33.0 | 4.0 | n/a |
| 1 | sim8 | 11.4 | inf | 2/4 | inf | n/a | n/a |
| 1 | sim6 | 0.3 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 2.2 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 11.4 | 9.0 | 3/4 | 0.5 | 17.0 | 0.5 |
| 2 | fp32 | 9.2 | 8.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 3.5 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim8 | 8.4 | 10.5 | 3/4 | 2.2 | 11.5 | 6.6 |
| 2 | sim6 | 7.1 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim4 | 6.8 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 7.3 | 8.0 | 3/4 | -1.4 | 9.2 | -1.9 |
| 3 | fp32 | 12.2 | 9.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 2.4 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim8 | 8.4 | 12.5 | 3/4 | 1.9 | 8.9 | 8.4 |
| 3 | sim6 | 14.6 | inf | 2/4 | inf | n/a | n/a |
| 3 | sim4 | 7.9 | inf | 1/4 | inf | n/a | n/a |
| 3 | qat8 | 8.1 | 8.5 | 3/4 | -1.6 | 9.8 | -4.5 |
| 4 | fp32 | 10.3 | 6.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.4 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim8 | 10.0 | 13.0 | 3/4 | 6.4 | 11.8 | n/a |
| 4 | sim6 | 17.9 | inf | 2/4 | inf | n/a | n/a |
| 4 | sim4 | 3.8 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 10.6 | 8.0 | 3/4 | 1.6 | 12.3 | 4.1 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.7', '-1.8', '1.4', '-2.4', '-0.4', '-1.6', '3.3', '-2.6', '1.4', '1.9', '4.0', '-0.9', '-0.9', '-0.1', '-2.8', '-3.2', '2.5', '3.0', '0.8', '4.5']
95% band: (-3.045175438596491, 4.262499999999999)

![sub-028 frontier](sub-028_frontier.png)

## sub-030

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 14/15 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9922 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 2/15 [(2, 2, 0.9881), (2, 4, 0.9871)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.40 | 0.53 | 0.000 | 0.9978 | 0/7 |
| 1 | 2.56 | 0.42 | 0.046 | 0.9979 | 1/7 |
| 2 | 2.98 | 0.76 | 0.000 | 0.9975 | 0/7 |
| 3 | 3.00 | 0.61 | 0.044 | 0.9976 | 1/7 |
| 4 | 3.67 | 1.06 | 0.022 | 0.9964 | 1/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.53 | 0.26 | 2.1 |
| 1 | 0.42 | 0.19 | 2.2 |
| 2 | 0.76 | 0.31 | 2.5 |
| 3 | 0.61 | 0.23 | 2.7 |
| 4 | 1.06 | 0.45 | 2.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.1 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.9 | inf | 1/7 | n/a | n/a | n/a |
| 0 | sim8 | 2.5 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim6 | 27.4 | inf | 1/7 | n/a | n/a | n/a |
| 0 | sim4 | 1.4 | inf | 0/7 | n/a | n/a | n/a |
| 0 | qat8 | 7.6 | inf | 2/7 | n/a | n/a | n/a |
| 1 | fp32 | 4.5 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.0 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim8 | 1.6 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim6 | 3.3 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim4 | 2.0 | inf | 0/7 | n/a | n/a | n/a |
| 1 | qat8 | 5.1 | inf | 1/7 | n/a | n/a | n/a |
| 2 | fp32 | 7.4 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.6 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim8 | 3.1 | inf | 1/7 | n/a | n/a | n/a |
| 2 | sim6 | 4.3 | inf | 1/7 | n/a | n/a | n/a |
| 2 | sim4 | 0.8 | inf | 0/7 | n/a | n/a | n/a |
| 2 | qat8 | 5.5 | inf | 2/7 | n/a | n/a | n/a |
| 3 | fp32 | 5.5 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.6 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim8 | 2.2 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim6 | 3.5 | inf | 1/7 | n/a | n/a | n/a |
| 3 | sim4 | 4.9 | inf | 0/7 | n/a | n/a | n/a |
| 3 | qat8 | 5.7 | inf | 1/7 | n/a | n/a | n/a |
| 4 | fp32 | 10.8 | inf | 0/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 7.0 | inf | 1/7 | n/a | n/a | n/a |
| 4 | sim8 | 3.5 | inf | 1/7 | n/a | n/a | n/a |
| 4 | sim6 | 3.1 | inf | 1/7 | n/a | n/a | n/a |
| 4 | sim4 | 1.0 | inf | 1/7 | n/a | n/a | n/a |
| 4 | qat8 | 8.0 | inf | 1/7 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-030 frontier](sub-030_frontier.png)

## sub-034

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 34/35 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/35 [(0, 1, 0.9887), (0, 2, 0.9895), (0, 3, 0.9882)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.95 | 1.32 | 0.659 | 0.9964 | 22/30 |
| 1 | 2.32 | 1.36 | 0.590 | 0.9964 | 18/30 |
| 2 | 2.28 | 1.51 | 0.602 | 0.9956 | 18/30 |
| 3 | 2.21 | 1.28 | 0.654 | 0.9964 | 20/30 |
| 4 | 2.06 | 1.22 | 0.599 | 0.9966 | 20/30 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.32 | 0.48 | 2.7 |
| 1 | 1.36 | 0.55 | 2.5 |
| 2 | 1.51 | 0.52 | 2.9 |
| 3 | 1.28 | 0.50 | 2.5 |
| 4 | 1.22 | 0.45 | 2.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.6 | 9.5 | 29/30 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 6.5 | inf | 9/30 | inf | n/a | n/a |
| 0 | sim8 | 8.8 | 11.0 | 27/30 | 0.0 | 9.1 | 0.1 |
| 0 | sim6 | 10.3 | inf | 10/30 | inf | n/a | n/a |
| 0 | sim4 | 12.3 | inf | 4/30 | inf | n/a | n/a |
| 0 | qat8 | 11.6 | 11.0 | 29/30 | 1.5 | 12.0 | 2.1 |
| 1 | fp32 | 13.1 | 10.5 | 28/30 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.0 | inf | 2/30 | inf | n/a | n/a |
| 1 | sim8 | 6.0 | 13.5 | 20/30 | -1.0 | 7.0 | -3.2 |
| 1 | sim6 | 15.9 | inf | 9/30 | inf | n/a | n/a |
| 1 | sim4 | 18.1 | inf | 2/30 | inf | n/a | n/a |
| 1 | qat8 | 13.6 | 11.0 | 29/30 | 0.8 | 12.6 | 2.2 |
| 2 | fp32 | 12.6 | 11.5 | 28/30 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 0/30 | inf | n/a | n/a |
| 2 | sim8 | 10.1 | 11.0 | 26/30 | -1.2 | 10.3 | -3.5 |
| 2 | sim6 | 14.4 | inf | 11/30 | inf | n/a | n/a |
| 2 | sim4 | 9.8 | inf | 1/30 | inf | n/a | n/a |
| 2 | qat8 | 13.3 | 11.5 | 27/30 | 0.4 | 12.7 | 0.8 |
| 3 | fp32 | 12.1 | 10.0 | 29/30 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.5 | inf | 3/30 | inf | n/a | n/a |
| 3 | sim8 | 10.8 | 12.0 | 25/30 | 1.1 | 10.2 | 1.5 |
| 3 | sim6 | 14.6 | inf | 7/30 | inf | n/a | n/a |
| 3 | sim4 | 14.6 | inf | 3/30 | inf | n/a | n/a |
| 3 | qat8 | 11.6 | 10.5 | 29/30 | 0.3 | 11.6 | 0.7 |
| 4 | fp32 | 10.8 | 10.5 | 29/30 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.3 | inf | 4/30 | inf | n/a | n/a |
| 4 | sim8 | 11.1 | 11.5 | 29/30 | 1.1 | 12.2 | 2.6 |
| 4 | sim6 | 17.1 | inf | 8/30 | inf | n/a | n/a |
| 4 | sim4 | 14.9 | inf | 3/30 | inf | n/a | n/a |
| 4 | qat8 | 11.3 | 10.5 | 29/30 | 0.4 | 12.8 | 0.5 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.8', '2.6', '0.8', '0.6', '-1.7', '0.8', '-1.1', '-1.1', '-2.5', '-0.8', '-1.8', '-1.9', '-0.7', '1.0', '1.8', '-0.1', '-0.6', '1.1', '2.1', '0.3']
95% band: (-2.1876838235294116, 2.3726562499999995)

![sub-034 frontier](sub-034_frontier.png)

## sub-035

Folds per seed: {0: 8, 1: 8, 2: 8, 3: 8, 4: 8}

- Early stopping fired in 36/40 jobs; ONNX FP32 export max |logit diff| 6.44e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9872 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9880 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9895 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9838 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9866 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 15/40 [(1, 0, 0.9535), (6, 0, 0.5418), (1, 1, 0.9389), (5, 1, 0.9883), (6, 1, 0.8798), (7, 1, 1.0), (1, 2, 0.9573), (4, 2, 0.9881), (6, 2, 0.8035), (1, 3, 0.8863), (2, 3, 0.9868), (6, 3, 0.8422), (1, 4, 0.9647), (6, 4, 0.161), (7, 4, 1.0)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.67 | 2.74 | 0.146 | 0.9425 | 2/55 |
| 1 | 5.64 | 2.17 | 0.046 | 0.9827 | 2/55 |
| 2 | 4.90 | 1.87 | 0.007 | 0.9713 | 1/55 |
| 3 | 7.36 | 4.85 | 0.117 | 0.9682 | 3/55 |
| 4 | 5.98 | 3.71 | 0.125 | 0.8919 | 1/55 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.74 | 0.61 | 4.5 |
| 1 | 2.17 | 0.53 | 4.1 |
| 2 | 1.87 | 0.75 | 2.5 |
| 3 | 4.85 | 0.79 | 6.2 |
| 4 | 3.71 | 0.46 | 8.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 14.6 | inf | 7/55 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.6 | inf | 3/55 | n/a | n/a | n/a |
| 0 | sim8 | 9.0 | inf | 5/55 | n/a | n/a | n/a |
| 0 | sim6 | 9.0 | inf | 2/55 | n/a | n/a | n/a |
| 0 | sim4 | 11.3 | inf | 4/55 | n/a | n/a | n/a |
| 0 | qat8 | 14.3 | inf | 6/55 | n/a | n/a | n/a |
| 1 | fp32 | 12.6 | inf | 7/55 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 20.9 | inf | 4/55 | n/a | n/a | n/a |
| 1 | sim8 | 8.6 | inf | 3/55 | n/a | n/a | n/a |
| 1 | sim6 | 5.6 | inf | 3/55 | n/a | n/a | n/a |
| 1 | sim4 | 14.6 | inf | 5/55 | n/a | n/a | n/a |
| 1 | qat8 | 12.3 | inf | 6/55 | n/a | n/a | n/a |
| 2 | fp32 | 17.9 | inf | 9/55 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.0 | inf | 2/55 | n/a | n/a | n/a |
| 2 | sim8 | 14.6 | inf | 6/55 | n/a | n/a | n/a |
| 2 | sim6 | 8.6 | inf | 3/55 | n/a | n/a | n/a |
| 2 | sim4 | 11.6 | inf | 8/55 | n/a | n/a | n/a |
| 2 | qat8 | 16.6 | inf | 6/55 | n/a | n/a | n/a |
| 3 | fp32 | 18.9 | inf | 7/55 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 20.9 | inf | 3/55 | n/a | n/a | n/a |
| 3 | sim8 | 16.6 | inf | 5/55 | n/a | n/a | n/a |
| 3 | sim6 | 9.0 | inf | 4/55 | n/a | n/a | n/a |
| 3 | sim4 | 11.3 | inf | 2/55 | n/a | n/a | n/a |
| 3 | qat8 | 13.9 | inf | 6/55 | n/a | n/a | n/a |
| 4 | fp32 | 11.0 | inf | 4/55 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 33.9 | inf | 10/55 | n/a | n/a | n/a |
| 4 | sim8 | 6.3 | inf | 3/55 | n/a | n/a | n/a |
| 4 | sim6 | 6.3 | inf | 2/55 | n/a | n/a | n/a |
| 4 | sim4 | 2.7 | inf | 2/55 | n/a | n/a | n/a |
| 4 | qat8 | 12.9 | inf | 5/55 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-035 frontier](sub-035_frontier.png)

## sub-039

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 28/35 jobs; ONNX FP32 export max |logit diff| 5.25e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 8/35 [(1, 0, 0.962), (5, 0, 0.982), (1, 1, 0.9677), (1, 2, 0.9674), (5, 2, 0.9837), (1, 3, 0.9724), (5, 3, 0.9798), (1, 4, 0.9622)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.76 | 1.55 | 0.287 | 0.9938 | 16/75 |
| 1 | 2.05 | 1.02 | 0.285 | 0.9959 | 16/75 |
| 2 | 2.30 | 0.96 | 0.319 | 0.9958 | 21/75 |
| 3 | 2.01 | 1.02 | 0.227 | 0.9961 | 14/75 |
| 4 | 2.44 | 1.33 | 0.250 | 0.9948 | 19/75 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.55 | 0.41 | 3.7 |
| 1 | 1.02 | 0.30 | 3.4 |
| 2 | 0.96 | 0.34 | 2.8 |
| 3 | 1.02 | 0.42 | 2.4 |
| 4 | 1.33 | 0.45 | 3.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.9 | 13.0 | 48/75 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.9 | inf | 33/75 | -0.7 | 5.3 | -0.9 |
| 0 | sim8 | 5.5 | 14.0 | 40/75 | -1.1 | 9.2 | -2.4 |
| 0 | sim6 | 3.7 | inf | 9/75 | inf | n/a | n/a |
| 0 | sim4 | 2.9 | inf | 0/75 | inf | n/a | n/a |
| 0 | qat8 | 6.3 | 13.0 | 44/75 | -1.6 | 8.9 | -3.7 |
| 1 | fp32 | 7.3 | 14.0 | 43/75 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.1 | inf | 28/75 | inf | n/a | n/a |
| 1 | sim8 | 4.2 | inf | 29/75 | -0.3 | 6.7 | -0.3 |
| 1 | sim6 | 0.3 | inf | 2/75 | inf | n/a | n/a |
| 1 | sim4 | 20.1 | inf | 10/75 | inf | n/a | n/a |
| 1 | qat8 | 6.8 | 13.0 | 44/75 | -1.3 | 11.3 | n/a |
| 2 | fp32 | 8.1 | 13.0 | 47/75 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.8 | inf | 17/75 | inf | n/a | n/a |
| 2 | sim8 | 4.4 | inf | 31/75 | 1.7 | 7.7 | 2.5 |
| 2 | sim6 | 0.0 | inf | 0/75 | inf | n/a | n/a |
| 2 | sim4 | 10.4 | inf | 5/75 | inf | n/a | n/a |
| 2 | qat8 | 7.3 | 12.0 | 47/75 | -1.7 | 10.7 | -1.6 |
| 3 | fp32 | 10.2 | 13.0 | 45/75 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 3.4 | inf | 34/75 | -1.5 | 6.0 | -3.7 |
| 3 | sim8 | 3.7 | inf | 35/75 | -1.9 | 6.7 | n/a |
| 3 | sim6 | 2.6 | inf | 18/75 | inf | n/a | n/a |
| 3 | sim4 | 2.4 | inf | 3/75 | inf | n/a | n/a |
| 3 | qat8 | 8.9 | 13.0 | 42/75 | -0.6 | 10.8 | -1.3 |
| 4 | fp32 | 10.7 | 12.0 | 49/75 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.6 | inf | 27/75 | -1.0 | 4.0 | n/a |
| 4 | sim8 | 6.0 | inf | 34/75 | inf | n/a | 1.3 |
| 4 | sim6 | 3.9 | inf | 12/75 | inf | n/a | n/a |
| 4 | sim4 | 8.9 | inf | 5/75 | inf | n/a | n/a |
| 4 | qat8 | 10.4 | 12.0 | 48/75 | -0.1 | 11.8 | -0.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-0.9', '-1.0', 'inf', '-0.4', 'inf', '-0.4', 'inf', '0.4', 'inf', '0.4', 'inf', '0.9', '-0.1', '-1.1', '-1.2', '-0.6', '0.7', '-0.4', '-0.5', '0.6']
95% band: (-1.1518749999999995, 0.8232954545454544)

![sub-039 frontier](sub-039_frontier.png)

## sub-042

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 16/25 jobs; ONNX FP32 export max |logit diff| 3.93e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9889 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9883 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9921 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9797 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 11/25 [(1, 0, 1.0), (2, 0, 0.9791), (2, 1, 0.981), (4, 1, 0.9694), (2, 2, 0.9778), (4, 2, 0.971), (2, 3, 0.9814), (4, 3, 0.9862), (2, 4, 0.9783), (3, 4, 0.9866), (4, 4, 0.9379)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.57 | 0.72 | 0.067 | 0.9977 | 1/11 |
| 1 | 4.50 | 1.79 | 0.067 | 0.9955 | 1/11 |
| 2 | 5.10 | 1.71 | 0.200 | 0.9956 | 1/11 |
| 3 | 3.47 | 1.24 | 0.067 | 0.9966 | 1/11 |
| 4 | 8.68 | 5.44 | 0.257 | 0.9883 | 3/11 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.72 | 0.21 | 3.5 |
| 1 | 1.79 | 0.72 | 2.5 |
| 2 | 1.71 | 0.56 | 3.0 |
| 3 | 1.24 | 0.53 | 2.3 |
| 4 | 5.44 | 1.20 | 4.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.9 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.5 | inf | 1/11 | n/a | n/a | n/a |
| 0 | sim8 | 3.6 | inf | 1/11 | n/a | n/a | n/a |
| 0 | sim6 | 1.0 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim4 | 0.7 | inf | 0/11 | n/a | n/a | n/a |
| 0 | qat8 | 4.9 | inf | 1/11 | n/a | n/a | n/a |
| 1 | fp32 | 17.4 | inf | 3/11 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 2.6 | inf | 0/11 | n/a | n/a | n/a |
| 1 | sim8 | 4.6 | inf | 1/11 | n/a | n/a | n/a |
| 1 | sim6 | 0.3 | inf | 0/11 | n/a | n/a | n/a |
| 1 | sim4 | 0.0 | inf | 0/11 | n/a | n/a | n/a |
| 1 | qat8 | 18.4 | inf | 3/11 | n/a | n/a | n/a |
| 2 | fp32 | 13.5 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 3.9 | inf | 1/11 | n/a | n/a | n/a |
| 2 | sim8 | 4.3 | inf | 1/11 | n/a | n/a | n/a |
| 2 | sim6 | 0.7 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim4 | 28.2 | inf | 2/11 | n/a | n/a | n/a |
| 2 | qat8 | 16.7 | inf | 1/11 | n/a | n/a | n/a |
| 3 | fp32 | 12.8 | inf | 2/11 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 3.6 | inf | 1/11 | n/a | n/a | n/a |
| 3 | sim8 | 10.5 | inf | 1/11 | n/a | n/a | n/a |
| 3 | sim6 | 0.0 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim4 | 0.3 | inf | 0/11 | n/a | n/a | n/a |
| 3 | qat8 | 15.1 | inf | 1/11 | n/a | n/a | n/a |
| 4 | fp32 | 28.9 | inf | 3/11 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 5.6 | inf | 1/11 | n/a | n/a | n/a |
| 4 | sim8 | 23.9 | inf | 2/11 | n/a | n/a | n/a |
| 4 | sim6 | 1.6 | inf | 0/11 | n/a | n/a | n/a |
| 4 | sim4 | 0.3 | inf | 0/11 | n/a | n/a | n/a |
| 4 | qat8 | 29.5 | inf | 3/11 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-042 frontier](sub-042_frontier.png)

## sub-043

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 1/20 jobs; ONNX FP32 export max |logit diff| 3.34e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9963 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9964 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 4/20 [(2, 0, 0.9707), (2, 1, 0.9841), (2, 2, 0.9837), (2, 3, 0.9812)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.36 | 0.90 | 0.458 | 0.9960 | 5/5 |
| 1 | 2.05 | 0.80 | 0.500 | 0.9971 | 5/5 |
| 2 | 1.37 | 0.44 | 0.375 | 0.9981 | 4/5 |
| 3 | 2.21 | 0.75 | 0.375 | 0.9974 | 4/5 |
| 4 | 1.68 | 0.54 | 0.375 | 0.9985 | 4/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.90 | 0.40 | 2.3 |
| 1 | 0.80 | 0.46 | 1.8 |
| 2 | 0.44 | 0.32 | 1.4 |
| 3 | 0.75 | 0.47 | 1.6 |
| 4 | 0.54 | 0.27 | 2.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.6 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.3 | 19.0 | 3/5 | 2.0 | 4.0 | n/a |
| 0 | sim8 | 5.2 | 13.0 | 4/5 | -3.3 | 5.4 | -4.4 |
| 0 | sim6 | 4.1 | inf | 0/5 | inf | n/a | n/a |
| 0 | sim4 | 15.3 | inf | 0/5 | inf | n/a | n/a |
| 0 | qat8 | 8.8 | 13.0 | 5/5 | -0.3 | 11.4 | -0.8 |
| 1 | fp32 | 10.9 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 12.3 | inf | 2/5 | inf | n/a | n/a |
| 1 | sim8 | 7.4 | 13.0 | 5/5 | -1.4 | 9.1 | -3.6 |
| 1 | sim6 | 4.9 | inf | 2/5 | 8.7 | 7.3 | n/a |
| 1 | sim4 | 13.7 | inf | 0/5 | inf | n/a | n/a |
| 1 | qat8 | 10.7 | 12.0 | 5/5 | -1.1 | 11.8 | -1.6 |
| 2 | fp32 | 7.7 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.0 | inf | 0/5 | inf | n/a | n/a |
| 2 | sim8 | 1.4 | 16.0 | 5/5 | -0.1 | 5.2 | -0.3 |
| 2 | sim6 | 5.5 | inf | 2/5 | inf | n/a | n/a |
| 2 | sim4 | 16.1 | inf | 0/5 | inf | n/a | n/a |
| 2 | qat8 | 8.2 | 10.0 | 5/5 | -1.7 | 12.5 | -3.6 |
| 3 | fp32 | 11.2 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 3.0 | 14.0 | 4/5 | -3.0 | 4.0 | -5.7 |
| 3 | sim8 | 41.9 | 15.0 | 5/5 | inf | n/a | 35.0 |
| 3 | sim6 | 0.5 | inf | 1/5 | inf | n/a | n/a |
| 3 | sim4 | 1.4 | inf | 0/5 | inf | n/a | n/a |
| 3 | qat8 | 11.8 | 12.0 | 5/5 | 0.2 | 12.4 | 0.5 |
| 4 | fp32 | 6.6 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 46.3 | inf | 2/5 | inf | n/a | n/a |
| 4 | sim8 | 7.4 | 13.0 | 4/5 | 0.5 | 13.1 | 0.8 |
| 4 | sim6 | 6.8 | inf | 2/5 | inf | n/a | n/a |
| 4 | sim4 | 7.7 | inf | 0/5 | inf | n/a | n/a |
| 4 | qat8 | 6.0 | 13.0 | 5/5 | -0.2 | 11.5 | -0.5 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.8', '-1.8', '-0.2', '-1.0', '-0.8', '-2.3', '-0.9', '-1.5', '2.2', '2.8', '1.7', '0.6', '0.1', '0.9', '-1.4', '-0.5', '1.8', '3.0', '-0.2', '1.6']
95% band: (-2.069444444444445, 2.926923076923077)

![sub-043 frontier](sub-043_frontier.png)

## sub-047

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 28/30 jobs; ONNX FP32 export max |logit diff| 9.06e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9963 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9960 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9926 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9919 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 15/30 [(0, 0, 0.9867), (4, 0, 0.9879), (2, 1, 0.9874), (4, 1, 0.9862), (0, 2, 0.9893), (2, 2, 0.9855), (4, 2, 0.985), (0, 3, 0.9829), (2, 3, 0.9896), (3, 3, 0.9896), (4, 3, 0.9814), (0, 4, 0.9815), (1, 4, 0.9858), (2, 4, 0.9875), (4, 4, 0.9817)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.62 | 0.59 | 0.122 | 0.9976 | 13/64 |
| 1 | 1.74 | 0.38 | 0.050 | 0.9983 | 6/64 |
| 2 | 2.47 | 0.64 | 0.068 | 0.9972 | 8/64 |
| 3 | 3.32 | 0.82 | 0.151 | 0.9972 | 17/64 |
| 4 | 3.70 | 1.04 | 0.122 | 0.9965 | 14/64 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.59 | 0.15 | 4.0 |
| 1 | 0.38 | 0.13 | 2.9 |
| 2 | 0.64 | 0.20 | 3.1 |
| 3 | 0.82 | 0.25 | 3.3 |
| 4 | 1.04 | 0.28 | 3.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.5 | inf | 25/40 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.6 | inf | 0/40 | n/a | n/a | n/a |
| 0 | sim8 | 3.5 | inf | 1/40 | n/a | n/a | n/a |
| 0 | sim6 | 13.7 | inf | 1/40 | n/a | n/a | n/a |
| 0 | sim4 | 0.7 | inf | 0/40 | n/a | n/a | n/a |
| 0 | qat8 | 4.6 | 16.0 | 24/40 | n/a | n/a | n/a |
| 1 | fp32 | 3.2 | 32.0 | 24/40 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 18.3 | inf | 0/40 | inf | n/a | n/a |
| 1 | sim8 | 66.0 | inf | 4/40 | inf | n/a | n/a |
| 1 | sim6 | 10.2 | inf | 0/40 | inf | n/a | n/a |
| 1 | sim4 | 1.4 | inf | 0/40 | inf | n/a | n/a |
| 1 | qat8 | 3.9 | inf | 23/40 | inf | n/a | n/a |
| 2 | fp32 | 4.9 | 32.5 | 24/40 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.4 | inf | 0/40 | inf | n/a | n/a |
| 2 | sim8 | 26.3 | inf | 1/40 | inf | n/a | n/a |
| 2 | sim6 | 15.1 | inf | 0/40 | inf | n/a | n/a |
| 2 | sim4 | 10.2 | inf | 0/40 | inf | n/a | n/a |
| 2 | qat8 | 11.6 | 15.0 | 25/40 | inf | n/a | n/a |
| 3 | fp32 | 6.0 | 13.5 | 26/40 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.8 | inf | 2/40 | inf | n/a | n/a |
| 3 | sim8 | 6.3 | inf | 2/40 | inf | n/a | n/a |
| 3 | sim6 | 3.5 | inf | 1/40 | inf | n/a | n/a |
| 3 | sim4 | 9.8 | inf | 0/40 | inf | n/a | n/a |
| 3 | qat8 | 6.7 | 14.5 | 27/40 | inf | n/a | 2.5 |
| 4 | fp32 | 6.7 | 13.0 | 26/40 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 7.4 | inf | 0/40 | inf | n/a | n/a |
| 4 | sim8 | 8.4 | inf | 3/40 | inf | n/a | n/a |
| 4 | sim6 | 10.9 | inf | 0/40 | inf | n/a | n/a |
| 4 | sim4 | 2.5 | inf | 0/40 | inf | n/a | n/a |
| 4 | qat8 | 8.8 | 13.0 | 28/40 | inf | n/a | 2.1 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'inf', 'inf', 'inf', 'inf', 'inf', '-10.5', '-17.5', '-17.5', '-0.5', '2.5', '15.1', '0.3', '-0.5', '-1.0', '12.9', '0.1']
95% band: (-17.5, 14.53125)

![sub-047 frontier](sub-047_frontier.png)

## sub-052

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 24/25 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9681 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9590 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9251 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9569 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9555 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 10/25 [(0, 0, 0.8689), (3, 0, 0.9872), (0, 1, 0.8231), (3, 1, 0.9888), (0, 2, 0.672), (3, 2, 0.9832), (0, 3, 0.8229), (3, 3, 0.9774), (0, 4, 0.8179), (3, 4, 0.9797)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 13.99 | 9.55 | 0.108 | 0.9798 | 2/9 |
| 1 | 18.47 | 14.22 | 0.111 | 0.9704 | 3/9 |
| 2 | 32.80 | 29.24 | 0.094 | 0.9396 | 3/9 |
| 3 | 19.30 | 14.92 | 0.148 | 0.9682 | 3/9 |
| 4 | 19.64 | 14.26 | 0.108 | 0.9697 | 2/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 9.55 | 1.40 | 6.8 |
| 1 | 14.22 | 1.77 | 8.0 |
| 2 | 29.24 | 2.15 | 13.6 |
| 3 | 14.92 | 1.48 | 10.1 |
| 4 | 14.26 | 1.63 | 8.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 33.5 | inf | 3/10 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 27.1 | inf | 3/10 | n/a | n/a | n/a |
| 0 | sim8 | 30.3 | inf | 2/10 | n/a | n/a | n/a |
| 0 | sim6 | 19.5 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim4 | 14.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | qat8 | 28.0 | inf | 4/10 | n/a | n/a | n/a |
| 1 | fp32 | 42.6 | inf | 4/10 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 16.3 | inf | 2/10 | n/a | n/a | n/a |
| 1 | sim8 | 29.5 | inf | 3/10 | n/a | n/a | n/a |
| 1 | sim6 | 21.9 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim4 | 15.5 | inf | 0/10 | n/a | n/a | n/a |
| 1 | qat8 | 43.7 | 36.0 | 5/10 | n/a | n/a | n/a |
| 2 | fp32 | 51.6 | 162.0 | 5/10 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 54.8 | inf | 2/10 | inf | n/a | n/a |
| 2 | sim8 | 50.2 | inf | 3/10 | inf | n/a | n/a |
| 2 | sim6 | 18.1 | inf | 0/10 | inf | n/a | n/a |
| 2 | sim4 | 14.3 | inf | 0/10 | inf | n/a | n/a |
| 2 | qat8 | 53.7 | inf | 4/10 | inf | n/a | 5.8 |
| 3 | fp32 | 35.6 | inf | 4/10 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.3 | inf | 2/10 | n/a | n/a | n/a |
| 3 | sim8 | 30.3 | inf | 2/10 | n/a | n/a | n/a |
| 3 | sim6 | 59.2 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim4 | 9.0 | inf | 0/10 | n/a | n/a | n/a |
| 3 | qat8 | 32.4 | 134.0 | 5/10 | n/a | n/a | n/a |
| 4 | fp32 | 39.1 | inf | 3/10 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 20.1 | inf | 2/10 | n/a | n/a | n/a |
| 4 | sim8 | 32.1 | inf | 3/10 | n/a | n/a | n/a |
| 4 | sim6 | 29.7 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim4 | 15.5 | inf | 0/10 | n/a | n/a | n/a |
| 4 | qat8 | 39.4 | inf | 4/10 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', '-136.0', 'inf', 'inf', '-55.7', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: (-133.99351851851853, -57.74722222222222)

![sub-052 frontier](sub-052_frontier.png)

## sub-055

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 5/15 jobs; ONNX FP32 export max |logit diff| 4.41e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9904 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9969 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9975 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 2/15 [(0, 0, 0.9756), (0, 3, 0.9887)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.31 | 2.01 | 0.004 | 0.9948 | 2/8 |
| 1 | 1.47 | 0.05 | 0.004 | 0.9999 | 2/8 |
| 2 | 1.54 | 0.17 | 0.000 | 0.9996 | 0/8 |
| 3 | 2.72 | 0.40 | 0.008 | 0.9990 | 3/8 |
| 4 | 1.18 | 0.14 | 0.004 | 0.9997 | 1/8 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.01 | 0.52 | 3.9 |
| 1 | 0.05 | 0.14 | 0.3 |
| 2 | 0.17 | 0.05 | 3.5 |
| 3 | 0.40 | 0.09 | 4.2 |
| 4 | 0.14 | 0.07 | 2.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.5 | inf | 3/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.3 | inf | 0/8 | n/a | n/a | n/a |
| 0 | sim8 | 1.7 | inf | 0/8 | n/a | n/a | n/a |
| 0 | sim6 | 2.3 | inf | 0/8 | n/a | n/a | n/a |
| 0 | sim4 | 30.7 | inf | 0/8 | n/a | n/a | n/a |
| 0 | qat8 | 13.6 | inf | 2/8 | n/a | n/a | n/a |
| 1 | fp32 | 3.4 | inf | 4/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 2.8 | inf | 3/8 | n/a | n/a | n/a |
| 1 | sim8 | 1.7 | inf | 3/8 | n/a | n/a | n/a |
| 1 | sim6 | 7.4 | inf | 3/8 | n/a | n/a | n/a |
| 1 | sim4 | 1.1 | inf | 0/8 | n/a | n/a | n/a |
| 1 | qat8 | 4.0 | inf | 4/8 | n/a | n/a | n/a |
| 2 | fp32 | 1.1 | inf | 4/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.7 | inf | 1/8 | n/a | n/a | n/a |
| 2 | sim8 | 0.6 | inf | 3/8 | n/a | n/a | n/a |
| 2 | sim6 | 6.8 | inf | 0/8 | n/a | n/a | n/a |
| 2 | sim4 | 32.4 | inf | 0/8 | n/a | n/a | n/a |
| 2 | qat8 | 1.1 | inf | 2/8 | n/a | n/a | n/a |
| 3 | fp32 | 2.3 | inf | 5/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.0 | inf | 0/8 | n/a | n/a | n/a |
| 3 | sim8 | 0.0 | inf | 0/8 | n/a | n/a | n/a |
| 3 | sim6 | 3.4 | inf | 0/8 | n/a | n/a | n/a |
| 3 | sim4 | 33.0 | inf | 0/8 | n/a | n/a | n/a |
| 3 | qat8 | 10.2 | 17.5 | 5/8 | n/a | n/a | n/a |
| 4 | fp32 | 1.7 | inf | 4/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.0 | inf | 2/8 | n/a | n/a | n/a |
| 4 | sim8 | 2.3 | inf | 2/8 | n/a | n/a | n/a |
| 4 | sim6 | 9.7 | inf | 0/8 | n/a | n/a | n/a |
| 4 | sim4 | 17.1 | inf | 0/8 | n/a | n/a | n/a |
| 4 | qat8 | 1.1 | inf | 3/8 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-055 frontier](sub-055_frontier.png)

## sub-056

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 16/20 jobs; ONNX FP32 export max |logit diff| 1.24e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9973 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9966 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9966 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9962 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/20 [(2, 4, 0.9885)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.16 | 0.33 | 0.567 | 0.9993 | 13/13 |
| 1 | 1.39 | 0.41 | 0.571 | 0.9991 | 13/13 |
| 2 | 1.42 | 0.48 | 0.528 | 0.9990 | 13/13 |
| 3 | 1.55 | 0.40 | 0.576 | 0.9992 | 13/13 |
| 4 | 1.85 | 0.37 | 0.636 | 0.9992 | 13/13 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.33 | 0.08 | 4.2 |
| 1 | 0.41 | 0.08 | 5.2 |
| 2 | 0.48 | 0.06 | 7.5 |
| 3 | 0.40 | 0.10 | 4.2 |
| 4 | 0.37 | 0.10 | 3.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 1.9 | 27.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.3 | inf | 6/13 | inf | n/a | n/a |
| 0 | sim8 | 1.1 | 47.0 | 13/13 | 20.0 | 10.4 | n/a |
| 0 | sim6 | 18.7 | inf | 3/13 | inf | n/a | n/a |
| 0 | sim4 | 23.0 | inf | 2/13 | inf | n/a | n/a |
| 0 | qat8 | 0.8 | 27.0 | 13/13 | -0.4 | 10.5 | -1.1 |
| 1 | fp32 | 1.9 | 28.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.8 | inf | 5/13 | inf | n/a | n/a |
| 1 | sim8 | 1.1 | 55.0 | 12/13 | 26.6 | 11.2 | n/a |
| 1 | sim6 | 12.6 | inf | 3/13 | inf | n/a | n/a |
| 1 | sim4 | 13.0 | inf | 3/13 | inf | n/a | n/a |
| 1 | qat8 | 3.1 | 27.0 | 13/13 | 1.0 | 16.0 | 0.6 |
| 2 | fp32 | 1.5 | 36.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 5/13 | inf | n/a | n/a |
| 2 | sim8 | 0.4 | 65.0 | 11/13 | 25.0 | 8.0 | n/a |
| 2 | sim6 | 19.9 | inf | 4/13 | inf | n/a | n/a |
| 2 | sim4 | 24.5 | inf | 3/13 | inf | n/a | n/a |
| 2 | qat8 | 0.8 | 36.0 | 13/13 | -0.4 | 11.1 | -0.8 |
| 3 | fp32 | 2.3 | 27.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.8 | inf | 2/13 | inf | n/a | n/a |
| 3 | sim8 | 1.9 | 50.0 | 12/13 | 21.9 | 11.4 | n/a |
| 3 | sim6 | 35.2 | inf | 6/13 | inf | n/a | n/a |
| 3 | sim4 | 21.8 | inf | 4/13 | inf | n/a | n/a |
| 3 | qat8 | 4.2 | 29.0 | 13/13 | 8.5 | 18.0 | 2.7 |
| 4 | fp32 | 2.3 | 27.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.4 | inf | 0/13 | inf | n/a | n/a |
| 4 | sim8 | 0.0 | 52.0 | 12/13 | 20.5 | 7.0 | n/a |
| 4 | sim6 | 18.4 | inf | 4/13 | inf | n/a | n/a |
| 4 | sim4 | 9.9 | inf | 0/13 | inf | n/a | n/a |
| 4 | qat8 | 1.9 | 27.0 | 13/13 | -0.3 | 11.6 | -0.4 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.0', '8.8', '1.0', '3.3', '-1.0', '7.8', '0.0', '2.3', '-7.0', '-7.0', '-7.0', '-2.3', '-0.3', '0.8', '8.5', '0.0', '-0.3', '0.8', '8.5', '0.0']
95% band: (-7.0, 8.63125)

![sub-056 frontier](sub-056_frontier.png)

## sub-060

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 16/20 jobs; ONNX FP32 export max |logit diff| 9.06e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9904 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9899 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9864 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9807 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9706 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/20 [(3, 0, 0.9801), (3, 1, 0.9803), (0, 2, 0.99), (3, 2, 0.9725), (0, 3, 0.979), (3, 3, 0.9586), (3, 4, 0.9254)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.48 | 1.63 | 0.015 | 0.9975 | 2/25 |
| 1 | 4.70 | 1.92 | 0.019 | 0.9964 | 2/25 |
| 2 | 5.94 | 2.39 | 0.019 | 0.9962 | 2/25 |
| 3 | 8.05 | 4.35 | 0.038 | 0.9911 | 3/25 |
| 4 | 13.31 | 9.37 | 0.034 | 0.9857 | 5/25 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.63 | 0.78 | 2.1 |
| 1 | 1.92 | 0.74 | 2.6 |
| 2 | 2.39 | 0.74 | 3.2 |
| 3 | 4.35 | 1.30 | 3.3 |
| 4 | 9.37 | 1.86 | 5.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 18.8 | inf | 2/25 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.9 | inf | 0/25 | n/a | n/a | n/a |
| 0 | sim8 | 13.9 | inf | 1/25 | n/a | n/a | n/a |
| 0 | sim6 | 4.5 | inf | 1/25 | n/a | n/a | n/a |
| 0 | sim4 | 7.9 | inf | 0/25 | n/a | n/a | n/a |
| 0 | qat8 | 21.3 | inf | 4/25 | n/a | n/a | n/a |
| 1 | fp32 | 17.8 | inf | 3/25 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 7.9 | inf | 0/25 | n/a | n/a | n/a |
| 1 | sim8 | 6.4 | inf | 0/25 | n/a | n/a | n/a |
| 1 | sim6 | 23.3 | inf | 2/25 | n/a | n/a | n/a |
| 1 | sim4 | 7.9 | inf | 0/25 | n/a | n/a | n/a |
| 1 | qat8 | 34.7 | inf | 7/25 | n/a | n/a | n/a |
| 2 | fp32 | 17.8 | inf | 3/25 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.0 | inf | 0/25 | n/a | n/a | n/a |
| 2 | sim8 | 12.9 | inf | 0/25 | n/a | n/a | n/a |
| 2 | sim6 | 0.5 | inf | 0/25 | n/a | n/a | n/a |
| 2 | sim4 | 12.9 | inf | 0/25 | n/a | n/a | n/a |
| 2 | qat8 | 35.2 | inf | 8/25 | n/a | n/a | n/a |
| 3 | fp32 | 31.2 | inf | 5/25 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 25.3 | inf | 1/25 | n/a | n/a | n/a |
| 3 | sim8 | 14.4 | inf | 1/25 | n/a | n/a | n/a |
| 3 | sim6 | 12.4 | inf | 0/25 | n/a | n/a | n/a |
| 3 | sim4 | 12.9 | inf | 1/25 | n/a | n/a | n/a |
| 3 | qat8 | 42.6 | inf | 11/25 | n/a | n/a | n/a |
| 4 | fp32 | 44.6 | inf | 8/25 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.9 | inf | 0/25 | n/a | n/a | n/a |
| 4 | sim8 | 46.1 | inf | 10/25 | n/a | n/a | n/a |
| 4 | sim6 | 16.3 | inf | 3/25 | n/a | n/a | n/a |
| 4 | sim4 | 17.8 | inf | 0/25 | n/a | n/a | n/a |
| 4 | qat8 | 50.5 | inf | 11/25 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-060 frontier](sub-060_frontier.png)

## sub-062

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 1/15 jobs; ONNX FP32 export max |logit diff| 4.29e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.67 | 0.39 | 0.000 | 0.9992 | 0/3 |
| 1 | 1.81 | 0.31 | 0.000 | 0.9993 | 0/3 |
| 2 | 1.93 | 0.15 | 0.000 | 0.9997 | 0/3 |
| 3 | 2.24 | 0.21 | 0.000 | 0.9996 | 0/3 |
| 4 | 2.12 | 0.43 | 0.000 | 0.9991 | 0/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.39 | 0.19 | 2.0 |
| 1 | 0.31 | 0.09 | 3.5 |
| 2 | 0.15 | 0.10 | 1.4 |
| 3 | 0.21 | 0.10 | 2.0 |
| 4 | 0.43 | 0.37 | 1.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.6 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.9 | inf | 0/3 | n/a | n/a | n/a |
| 0 | sim8 | 15.7 | inf | 1/3 | n/a | n/a | n/a |
| 0 | sim6 | 19.6 | inf | 1/3 | n/a | n/a | n/a |
| 0 | sim4 | 15.3 | inf | 0/3 | n/a | n/a | n/a |
| 0 | qat8 | 5.0 | inf | 0/3 | n/a | n/a | n/a |
| 1 | fp32 | 2.1 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.6 | inf | 0/3 | n/a | n/a | n/a |
| 1 | sim8 | 0.0 | inf | 0/3 | n/a | n/a | n/a |
| 1 | sim6 | 2.1 | inf | 0/3 | n/a | n/a | n/a |
| 1 | sim4 | 11.1 | inf | 0/3 | n/a | n/a | n/a |
| 1 | qat8 | 1.8 | inf | 0/3 | n/a | n/a | n/a |
| 2 | fp32 | 2.5 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 0/3 | n/a | n/a | n/a |
| 2 | sim8 | 0.0 | inf | 0/3 | n/a | n/a | n/a |
| 2 | sim6 | 0.0 | inf | 0/3 | n/a | n/a | n/a |
| 2 | sim4 | 19.3 | inf | 1/3 | n/a | n/a | n/a |
| 2 | qat8 | 2.1 | inf | 0/3 | n/a | n/a | n/a |
| 3 | fp32 | 2.5 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 13.5 | inf | 1/3 | n/a | n/a | n/a |
| 3 | sim8 | 1.4 | inf | 0/3 | n/a | n/a | n/a |
| 3 | sim6 | 2.9 | inf | 0/3 | n/a | n/a | n/a |
| 3 | sim4 | 12.1 | inf | 0/3 | n/a | n/a | n/a |
| 3 | qat8 | 5.3 | inf | 0/3 | n/a | n/a | n/a |
| 4 | fp32 | 8.9 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 16.0 | inf | 0/3 | n/a | n/a | n/a |
| 4 | sim8 | 21.4 | inf | 1/3 | n/a | n/a | n/a |
| 4 | sim6 | 23.2 | inf | 1/3 | n/a | n/a | n/a |
| 4 | sim4 | 14.3 | inf | 0/3 | n/a | n/a | n/a |
| 4 | qat8 | 7.1 | inf | 0/3 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-062 frontier](sub-062_frontier.png)

## sub-066

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 19/20 jobs; ONNX FP32 export max |logit diff| 4.53e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9910 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/20 [(1, 0, 0.9845)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.93 | 0.93 | 0.000 | 0.9983 | 0/4 |
| 1 | 2.52 | 0.38 | 0.000 | 0.9990 | 0/4 |
| 2 | 2.94 | 0.53 | 0.000 | 0.9986 | 0/4 |
| 3 | 2.64 | 0.53 | 0.000 | 0.9988 | 0/4 |
| 4 | 2.89 | 0.48 | 0.000 | 0.9988 | 0/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.93 | 0.14 | 6.4 |
| 1 | 0.38 | 0.08 | 5.0 |
| 2 | 0.53 | 0.13 | 4.2 |
| 3 | 0.53 | 0.12 | 4.4 |
| 4 | 0.48 | 0.14 | 3.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.5 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.2 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 10.6 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim6 | 12.4 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 14.5 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 3.3 | inf | 0/4 | n/a | n/a | n/a |
| 1 | fp32 | 1.8 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.6 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim8 | 7.7 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim6 | 8.1 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim4 | 13.2 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 1.8 | inf | 0/4 | n/a | n/a | n/a |
| 2 | fp32 | 3.1 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.2 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim8 | 0.6 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim6 | 6.5 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 12.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 3.7 | inf | 0/4 | n/a | n/a | n/a |
| 3 | fp32 | 2.9 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.0 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim8 | 5.1 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim6 | 7.3 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim4 | 15.3 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 4.5 | inf | 0/4 | n/a | n/a | n/a |
| 4 | fp32 | 3.5 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.1 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim8 | 6.3 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim6 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim4 | 13.0 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 2.6 | inf | 0/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-066 frontier](sub-066_frontier.png)

## sub-068

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 9/15 jobs; ONNX FP32 export max |logit diff| 4.29e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9971 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9990 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/15 [(1, 0, 0.9891)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.92 | 0.43 | 0.341 | 0.9991 | 2/3 |
| 1 | 1.26 | 0.28 | 0.397 | 0.9994 | 2/3 |
| 2 | 1.56 | 0.41 | 0.286 | 0.9992 | 1/3 |
| 3 | 1.49 | 0.23 | 0.286 | 0.9995 | 1/3 |
| 4 | 0.51 | 0.15 | 0.286 | 0.9997 | 1/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.43 | 0.41 | 1.0 |
| 1 | 0.28 | 0.19 | 1.5 |
| 2 | 0.41 | 0.24 | 1.7 |
| 3 | 0.23 | 0.15 | 1.5 |
| 4 | 0.15 | 0.04 | 4.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.9 | 49.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.0 | 50.0 | 2/3 | -7.0 | 4.0 | -9.8 |
| 0 | sim8 | 15.4 | inf | 1/3 | inf | n/a | n/a |
| 0 | sim6 | 8.6 | 53.0 | 2/3 | 3.3 | 10.7 | 9.5 |
| 0 | sim4 | 17.2 | inf | 1/3 | inf | n/a | n/a |
| 0 | qat8 | 9.9 | 47.0 | 2/3 | -2.0 | 12.0 | -2.7 |
| 1 | fp32 | 4.5 | 42.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.9 | inf | 1/3 | inf | n/a | n/a |
| 1 | sim8 | 7.7 | 37.0 | 2/3 | -3.6 | 14.8 | -3.6 |
| 1 | sim6 | 16.3 | 56.0 | 2/3 | 18.0 | 20.0 | n/a |
| 1 | sim4 | 9.0 | 67.0 | 2/3 | 27.7 | 15.6 | n/a |
| 1 | qat8 | 3.6 | 41.0 | 2/3 | -1.6 | 10.9 | -3.4 |
| 2 | fp32 | 5.9 | 45.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.4 | inf | 0/3 | inf | n/a | n/a |
| 2 | sim8 | 7.7 | inf | 1/3 | inf | n/a | n/a |
| 2 | sim6 | 5.4 | inf | 1/3 | inf | n/a | n/a |
| 2 | sim4 | 13.1 | 71.0 | 2/3 | inf | n/a | n/a |
| 2 | qat8 | 11.3 | 42.0 | 2/3 | -1.1 | 17.7 | -1.8 |
| 3 | fp32 | 3.6 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.0 | inf | 1/3 | n/a | n/a | n/a |
| 3 | sim8 | 14.5 | inf | 1/3 | n/a | n/a | n/a |
| 3 | sim6 | 10.9 | 54.0 | 2/3 | n/a | n/a | n/a |
| 3 | sim4 | 7.7 | 68.0 | 2/3 | n/a | n/a | n/a |
| 3 | qat8 | 3.6 | inf | 1/3 | n/a | n/a | n/a |
| 4 | fp32 | 0.9 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.0 | inf | 0/3 | n/a | n/a | n/a |
| 4 | sim8 | 9.9 | inf | 1/3 | n/a | n/a | n/a |
| 4 | sim6 | 4.1 | inf | 1/3 | n/a | n/a | n/a |
| 4 | sim4 | 0.9 | inf | 0/3 | n/a | n/a | n/a |
| 4 | qat8 | 1.8 | inf | 1/3 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-8.6', '-5.2', 'inf', 'inf', '9.5', '33.4', 'inf', 'inf', '5.6', '-3.4', 'inf', 'inf', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: (-8.149999999999999, 30.390625000000014)

![sub-068 frontier](sub-068_frontier.png)

## sub-071

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 22/30 jobs; ONNX FP32 export max |logit diff| 1.12e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 2/30 [(0, 2, 0.9888), (1, 2, 0.9896)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.40 | 0.59 | 0.069 | 0.9987 | 2/6 |
| 1 | 2.66 | 0.83 | 0.153 | 0.9982 | 3/6 |
| 2 | 2.83 | 0.84 | 0.000 | 0.9981 | 0/6 |
| 3 | 2.30 | 0.55 | 0.183 | 0.9988 | 2/6 |
| 4 | 2.47 | 0.52 | 0.056 | 0.9988 | 1/6 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.59 | 0.32 | 1.8 |
| 1 | 0.83 | 0.37 | 2.2 |
| 2 | 0.84 | 0.32 | 2.6 |
| 3 | 0.55 | 0.32 | 1.7 |
| 4 | 0.52 | 0.25 | 2.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.8 | inf | 2/6 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.5 | inf | 1/6 | n/a | n/a | n/a |
| 0 | sim8 | 14.7 | inf | 0/6 | n/a | n/a | n/a |
| 0 | sim6 | 20.0 | inf | 0/6 | n/a | n/a | n/a |
| 0 | sim4 | 15.2 | inf | 0/6 | n/a | n/a | n/a |
| 0 | qat8 | 10.1 | 74.0 | 4/6 | n/a | n/a | n/a |
| 1 | fp32 | 9.0 | inf | 3/6 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.1 | inf | 1/6 | n/a | n/a | n/a |
| 1 | sim8 | 7.0 | inf | 1/6 | n/a | n/a | n/a |
| 1 | sim6 | 13.9 | inf | 0/6 | n/a | n/a | n/a |
| 1 | sim4 | 8.0 | inf | 0/6 | n/a | n/a | n/a |
| 1 | qat8 | 10.5 | inf | 2/6 | n/a | n/a | n/a |
| 2 | fp32 | 7.8 | inf | 2/6 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.1 | inf | 0/6 | n/a | n/a | n/a |
| 2 | sim8 | 8.7 | inf | 2/6 | n/a | n/a | n/a |
| 2 | sim6 | 18.1 | inf | 0/6 | n/a | n/a | n/a |
| 2 | sim4 | 23.2 | inf | 0/6 | n/a | n/a | n/a |
| 2 | qat8 | 8.0 | inf | 2/6 | n/a | n/a | n/a |
| 3 | fp32 | 7.6 | inf | 3/6 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.7 | inf | 1/6 | n/a | n/a | n/a |
| 3 | sim8 | 5.3 | inf | 0/6 | n/a | n/a | n/a |
| 3 | sim6 | 15.6 | inf | 1/6 | n/a | n/a | n/a |
| 3 | sim4 | 16.1 | inf | 0/6 | n/a | n/a | n/a |
| 3 | qat8 | 7.8 | inf | 2/6 | n/a | n/a | n/a |
| 4 | fp32 | 6.0 | inf | 2/6 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.2 | inf | 0/6 | n/a | n/a | n/a |
| 4 | sim8 | 3.4 | inf | 1/6 | n/a | n/a | n/a |
| 4 | sim6 | 3.9 | inf | 1/6 | n/a | n/a | n/a |
| 4 | sim4 | 3.7 | inf | 0/6 | n/a | n/a | n/a |
| 4 | qat8 | 8.3 | inf | 2/6 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-071 frontier](sub-071_frontier.png)

## sub-072

Folds per seed: {0: 8, 1: 8, 2: 8, 3: 8, 4: 8}

- Early stopping fired in 36/40 jobs; ONNX FP32 export max |logit diff| 1.22e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 10/40 [(0, 0, 0.9862), (5, 0, 0.9862), (0, 1, 0.9882), (5, 1, 0.9892), (6, 1, 0.9884), (0, 2, 0.9879), (5, 2, 0.9825), (5, 3, 0.9832), (5, 4, 0.986), (6, 4, 0.9892)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.93 | 0.92 | 0.512 | 0.9980 | 18/20 |
| 1 | 2.74 | 0.83 | 0.507 | 0.9982 | 19/20 |
| 2 | 3.11 | 1.28 | 0.565 | 0.9973 | 18/20 |
| 3 | 2.99 | 1.30 | 0.451 | 0.9972 | 17/20 |
| 4 | 2.66 | 0.90 | 0.501 | 0.9981 | 17/20 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.92 | 0.40 | 2.3 |
| 1 | 0.83 | 0.42 | 2.0 |
| 2 | 1.28 | 0.35 | 3.7 |
| 3 | 1.30 | 0.41 | 3.2 |
| 4 | 0.90 | 0.38 | 2.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.7 | 23.5 | 19/21 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 12.6 | inf | 2/21 | inf | n/a | n/a |
| 0 | sim8 | 13.1 | inf | 2/21 | inf | n/a | n/a |
| 0 | sim6 | 20.4 | inf | 1/21 | inf | n/a | n/a |
| 0 | sim4 | 20.7 | inf | 1/21 | inf | n/a | n/a |
| 0 | qat8 | 13.1 | 28.5 | 19/21 | 5.9 | 14.5 | 10.1 |
| 1 | fp32 | 10.1 | 28.0 | 19/21 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 15.0 | inf | 2/21 | inf | n/a | n/a |
| 1 | sim8 | 10.5 | inf | 6/21 | inf | n/a | n/a |
| 1 | sim6 | 14.1 | inf | 1/21 | inf | n/a | n/a |
| 1 | sim4 | 12.9 | inf | 0/21 | inf | n/a | n/a |
| 1 | qat8 | 11.8 | 27.5 | 19/21 | 0.6 | 14.1 | 0.9 |
| 2 | fp32 | 8.4 | 21.0 | 19/21 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.1 | inf | 2/21 | inf | n/a | n/a |
| 2 | sim8 | 4.9 | inf | 3/21 | inf | n/a | n/a |
| 2 | sim6 | 19.0 | inf | 1/21 | inf | n/a | n/a |
| 2 | sim4 | 18.1 | inf | 0/21 | inf | n/a | n/a |
| 2 | qat8 | 11.4 | 21.5 | 19/21 | 2.0 | 15.0 | 4.7 |
| 3 | fp32 | 9.9 | 22.5 | 19/21 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 3.0 | inf | 1/21 | inf | n/a | n/a |
| 3 | sim8 | 16.7 | inf | 4/21 | inf | n/a | n/a |
| 3 | sim6 | 26.3 | inf | 1/21 | inf | n/a | n/a |
| 3 | sim4 | 20.9 | inf | 0/21 | inf | n/a | n/a |
| 3 | qat8 | 10.3 | 23.0 | 19/21 | 0.7 | 12.4 | 1.8 |
| 4 | fp32 | 9.1 | 23.0 | 19/21 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.1 | inf | 0/21 | inf | n/a | n/a |
| 4 | sim8 | 4.8 | inf | 4/21 | inf | n/a | n/a |
| 4 | sim6 | 10.8 | inf | 0/21 | inf | n/a | n/a |
| 4 | sim4 | 7.4 | inf | 0/21 | inf | n/a | n/a |
| 4 | qat8 | 10.5 | 23.0 | 19/21 | 0.7 | 13.1 | 1.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['4.7', '-2.8', '-0.8', '-0.7', '-4.7', '-7.3', '-5.6', '-5.3', '5.4', '7.8', '3.1', '2.6', '0.9', '5.6', '-1.8', '0.3', '1.8', '5.4', '-2.2', '0.3']
95% band: (-6.509945054945055, 6.72083333333333)

![sub-072 frontier](sub-072_frontier.png)

## sub-073

Folds per seed: {0: 26, 1: 26, 2: 26, 3: 26, 4: 26}

- Early stopping fired in 109/130 jobs; ONNX FP32 export max |logit diff| 9.54e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9912 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9908 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9906 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9911 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9917 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 44/130 [(0, 0, 0.9792), (10, 0, 0.986), (15, 0, 0.9783), (21, 0, 0.9857), (23, 0, 0.9859), (24, 0, 0.9827), (6, 0, 0.9555), (0, 1, 0.9857), (10, 1, 0.9864), (15, 1, 0.9805), (17, 1, 0.9869), (23, 1, 0.9893), (24, 1, 0.9804), (3, 1, 0.988), (6, 1, 0.9496), (8, 1, 0.9879), (0, 2, 0.9846), (10, 2, 0.9829), (15, 2, 0.9794), (21, 2, 0.988), (23, 2, 0.9849), (24, 2, 0.9844), (3, 2, 0.9864), (6, 2, 0.9544), (8, 2, 0.9881), (0, 3, 0.9883), (10, 3, 0.9796), (15, 3, 0.9824), (17, 3, 0.9885), (21, 3, 0.9816), (23, 3, 0.9853), (24, 3, 0.9815), (3, 3, 0.9894), (6, 3, 0.9592), (8, 3, 0.9854), (0, 4, 0.9828), (10, 4, 0.9802), (15, 4, 0.9867), (17, 4, 0.9882), (21, 4, 0.9857), (23, 4, 0.9853), (24, 4, 0.987), (3, 4, 0.9869), (6, 4, 0.9663)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.91 | 1.88 | 0.326 | 0.9959 | 53/75 |
| 1 | 4.20 | 2.14 | 0.339 | 0.9955 | 50/75 |
| 2 | 4.19 | 2.22 | 0.305 | 0.9953 | 49/75 |
| 3 | 4.01 | 2.00 | 0.317 | 0.9956 | 51/75 |
| 4 | 3.71 | 1.97 | 0.279 | 0.9956 | 47/75 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.88 | 0.47 | 4.0 |
| 1 | 2.14 | 0.50 | 4.3 |
| 2 | 2.22 | 0.54 | 4.1 |
| 3 | 2.00 | 0.50 | 4.0 |
| 4 | 1.97 | 0.48 | 4.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.3 | 31.0 | 60/74 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.3 | inf | 3/74 | inf | n/a | n/a |
| 0 | sim8 | 7.5 | inf | 27/74 | 105.1 | 8.0 | n/a |
| 0 | sim6 | 7.8 | inf | 17/74 | inf | n/a | n/a |
| 0 | sim4 | 16.1 | inf | 15/74 | inf | n/a | n/a |
| 0 | qat8 | 12.1 | 38.0 | 56/74 | 7.7 | 12.9 | 4.4 |
| 1 | fp32 | 12.1 | 42.0 | 50/74 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.0 | inf | 0/74 | inf | n/a | n/a |
| 1 | sim8 | 5.0 | inf | 27/74 | inf | n/a | n/a |
| 1 | sim6 | 9.1 | inf | 16/74 | inf | n/a | n/a |
| 1 | sim4 | 13.3 | inf | 7/74 | inf | n/a | n/a |
| 1 | qat8 | 10.7 | 35.0 | 55/74 | -7.4 | 11.2 | -4.0 |
| 2 | fp32 | 12.9 | 33.0 | 55/74 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 0/74 | inf | n/a | n/a |
| 2 | sim8 | 0.3 | inf | 0/74 | inf | n/a | n/a |
| 2 | sim6 | 0.2 | inf | 1/74 | inf | n/a | n/a |
| 2 | sim4 | 10.6 | inf | 12/74 | inf | n/a | n/a |
| 2 | qat8 | 13.3 | 34.0 | 58/74 | 1.6 | 12.5 | 1.7 |
| 3 | fp32 | 12.1 | 36.0 | 58/74 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.0 | inf | 0/74 | inf | n/a | n/a |
| 3 | sim8 | 6.8 | 62.0 | 40/74 | 19.2 | 7.5 | n/a |
| 3 | sim6 | 11.6 | inf | 27/74 | inf | n/a | n/a |
| 3 | sim4 | 16.5 | inf | 11/74 | inf | n/a | n/a |
| 3 | qat8 | 10.9 | 37.0 | 59/74 | -1.1 | 11.2 | -0.6 |
| 4 | fp32 | 11.5 | 44.0 | 52/74 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.0 | inf | 0/74 | inf | n/a | n/a |
| 4 | sim8 | 7.9 | 66.0 | 41/74 | 14.3 | 8.6 | 7.0 |
| 4 | sim6 | 14.0 | inf | 28/74 | inf | n/a | n/a |
| 4 | sim4 | 14.9 | inf | 13/74 | inf | n/a | n/a |
| 4 | qat8 | 12.9 | 35.0 | 55/74 | -6.5 | 13.7 | -2.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['11.2', '4.7', '6.8', '13.2', '-11.4', '-7.6', '-6.0', '1.0', '-2.9', '7.7', '1.2', '8.5', '-5.4', '6.0', '-1.6', '7.0', '-13.1', '-1.8', '-8.6', '-6.6']
95% band: (-12.29576923076923, 12.272939560439555)

![sub-073 frontier](sub-073_frontier.png)

## sub-074

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 21/35 jobs; ONNX FP32 export max |logit diff| 1.31e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9923 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9917 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/35 [(4, 0, 0.9819), (6, 0, 0.9775), (6, 1, 0.9718), (4, 2, 0.9866), (6, 2, 0.9731), (4, 3, 0.9871), (6, 3, 0.9711), (4, 4, 0.9889), (6, 4, 0.9801)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.30 | 1.44 | 0.148 | 0.9965 | 2/9 |
| 1 | 3.53 | 1.22 | 0.103 | 0.9972 | 3/9 |
| 2 | 3.61 | 1.08 | 0.152 | 0.9975 | 3/9 |
| 3 | 3.85 | 1.61 | 0.217 | 0.9962 | 4/9 |
| 4 | 3.17 | 1.00 | 0.146 | 0.9977 | 2/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.44 | 0.41 | 3.5 |
| 1 | 1.22 | 0.29 | 4.2 |
| 2 | 1.08 | 0.36 | 3.0 |
| 3 | 1.61 | 0.42 | 3.8 |
| 4 | 1.00 | 0.30 | 3.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.8 | inf | 3/9 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.7 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim8 | 9.9 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim6 | 11.2 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim4 | 16.9 | inf | 0/9 | n/a | n/a | n/a |
| 0 | qat8 | 11.6 | inf | 3/9 | n/a | n/a | n/a |
| 1 | fp32 | 7.0 | inf | 4/9 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 7.6 | inf | 1/9 | n/a | n/a | n/a |
| 1 | sim8 | 8.2 | inf | 1/9 | n/a | n/a | n/a |
| 1 | sim6 | 15.4 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim4 | 16.0 | inf | 0/9 | n/a | n/a | n/a |
| 1 | qat8 | 9.0 | 35.0 | 6/9 | n/a | n/a | n/a |
| 2 | fp32 | 8.5 | inf | 3/9 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 11.0 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim8 | 5.9 | inf | 1/9 | n/a | n/a | n/a |
| 2 | sim6 | 11.0 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim4 | 16.8 | inf | 1/9 | n/a | n/a | n/a |
| 2 | qat8 | 10.5 | inf | 3/9 | n/a | n/a | n/a |
| 3 | fp32 | 10.1 | inf | 4/9 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.7 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim8 | 10.9 | inf | 1/9 | n/a | n/a | n/a |
| 3 | sim6 | 15.4 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim4 | 18.8 | inf | 0/9 | n/a | n/a | n/a |
| 3 | qat8 | 10.4 | 26.0 | 5/9 | n/a | n/a | n/a |
| 4 | fp32 | 7.3 | inf | 2/9 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 9.0 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim8 | 5.7 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim6 | 10.2 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim4 | 6.1 | inf | 0/9 | n/a | n/a | n/a |
| 4 | qat8 | 11.3 | inf | 3/9 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-074 frontier](sub-074_frontier.png)

## sub-076

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 0/15 jobs; ONNX FP32 export max |logit diff| 3.34e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9958 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9959 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.84 | 0.29 | 0.773 | 0.9993 | 3/3 |
| 1 | 2.18 | 0.60 | 0.773 | 0.9986 | 3/3 |
| 2 | 1.93 | 0.51 | 0.682 | 0.9988 | 3/3 |
| 3 | 2.06 | 0.53 | 0.754 | 0.9988 | 3/3 |
| 4 | 1.99 | 0.37 | 0.784 | 0.9991 | 3/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.29 | 0.21 | 1.4 |
| 1 | 0.60 | 0.42 | 1.4 |
| 2 | 0.51 | 0.21 | 2.4 |
| 3 | 0.53 | 0.27 | 2.0 |
| 4 | 0.37 | 0.34 | 1.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 5.1 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.1 | 31.0 | 2/3 | 18.0 | 12.0 | n/a |
| 0 | sim8 | 4.3 | 22.0 | 3/3 | 8.8 | 11.2 | n/a |
| 0 | sim6 | 12.1 | inf | 0/3 | inf | n/a | n/a |
| 0 | sim4 | 16.5 | inf | 0/3 | inf | n/a | n/a |
| 0 | qat8 | 6.5 | 14.0 | 3/3 | 1.8 | 13.7 | 3.8 |
| 1 | fp32 | 10.0 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.5 | 16.0 | 3/3 | -1.4 | 7.5 | -2.0 |
| 1 | sim8 | 3.2 | 13.0 | 3/3 | -2.6 | 6.7 | -6.7 |
| 1 | sim6 | 5.4 | inf | 1/3 | inf | n/a | n/a |
| 1 | sim4 | 15.4 | inf | 1/3 | inf | n/a | n/a |
| 1 | qat8 | 7.3 | 13.0 | 3/3 | -0.8 | 10.4 | -2.7 |
| 2 | fp32 | 5.1 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.7 | 57.0 | 2/3 | 48.4 | 18.9 | n/a |
| 2 | sim8 | 5.9 | 18.0 | 3/3 | 5.8 | 13.1 | 7.0 |
| 2 | sim6 | 3.2 | inf | 0/3 | inf | n/a | n/a |
| 2 | sim4 | 24.6 | inf | 1/3 | inf | n/a | n/a |
| 2 | qat8 | 6.2 | 13.0 | 3/3 | 2.0 | 14.7 | 1.1 |
| 3 | fp32 | 6.5 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.6 | 60.0 | 2/3 | 48.0 | 14.0 | n/a |
| 3 | sim8 | 1.3 | 15.0 | 3/3 | 0.0 | 5.5 | -3.2 |
| 3 | sim6 | 8.4 | inf | 0/3 | inf | n/a | n/a |
| 3 | sim4 | 19.4 | inf | 1/3 | inf | n/a | n/a |
| 3 | qat8 | 8.1 | 13.0 | 3/3 | 0.9 | 13.8 | 1.6 |
| 4 | fp32 | 8.1 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 12.4 | 14.0 | 2/3 | 2.5 | 14.9 | 7.0 |
| 4 | sim8 | 7.0 | 13.0 | 3/3 | -0.4 | 11.2 | -1.1 |
| 4 | sim6 | 10.8 | inf | 0/3 | inf | n/a | n/a |
| 4 | sim4 | 1.6 | inf | 0/3 | inf | n/a | n/a |
| 4 | qat8 | 10.0 | 13.0 | 3/3 | 0.8 | 13.6 | 1.9 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.6', '0.0', '0.9', '1.5', '-1.4', '-1.5', '-0.8', '-0.5', '0.0', '1.6', '0.9', '1.5', '-0.4', '1.1', '-0.4', '0.8', '-0.8', '0.6', '-0.9', '-0.4']
95% band: (-1.4451923076923079, 1.5652173913043477)

![sub-076 frontier](sub-076_frontier.png)

## sub-077

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9927 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9921 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9918 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9918 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9912 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 8/20 [(2, 0, 0.9887), (2, 1, 0.9877), (3, 1, 0.9864), (2, 2, 0.9853), (2, 3, 0.9863), (3, 3, 0.989), (2, 4, 0.9845), (3, 4, 0.9898)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.15 | 0.47 | 0.022 | 0.9991 | 1/9 |
| 1 | 3.88 | 0.94 | 0.036 | 0.9979 | 1/9 |
| 2 | 3.57 | 0.62 | 0.000 | 0.9987 | 0/9 |
| 3 | 3.67 | 0.65 | 0.000 | 0.9987 | 0/9 |
| 4 | 3.73 | 1.09 | 0.000 | 0.9979 | 0/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.47 | 0.49 | 1.0 |
| 1 | 0.94 | 0.32 | 2.9 |
| 2 | 0.62 | 0.39 | 1.6 |
| 3 | 0.65 | 0.49 | 1.3 |
| 4 | 1.09 | 0.52 | 2.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.7 | inf | 1/9 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.3 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim8 | 18.3 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim6 | 14.4 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim4 | 26.9 | inf | 0/9 | n/a | n/a | n/a |
| 0 | qat8 | 10.1 | inf | 0/9 | n/a | n/a | n/a |
| 1 | fp32 | 7.8 | inf | 0/9 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.6 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim8 | 9.7 | inf | 1/9 | n/a | n/a | n/a |
| 1 | sim6 | 20.6 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim4 | 17.5 | inf | 1/9 | n/a | n/a | n/a |
| 1 | qat8 | 11.3 | inf | 0/9 | n/a | n/a | n/a |
| 2 | fp32 | 9.3 | inf | 1/9 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 10.1 | inf | 1/9 | n/a | n/a | n/a |
| 2 | sim8 | 13.6 | inf | 1/9 | n/a | n/a | n/a |
| 2 | sim6 | 14.0 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim4 | 21.0 | inf | 0/9 | n/a | n/a | n/a |
| 2 | qat8 | 16.0 | inf | 1/9 | n/a | n/a | n/a |
| 3 | fp32 | 11.7 | inf | 1/9 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 14.4 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim8 | 3.5 | inf | 1/9 | n/a | n/a | n/a |
| 3 | sim6 | 6.2 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim4 | 10.1 | inf | 0/9 | n/a | n/a | n/a |
| 3 | qat8 | 12.5 | inf | 0/9 | n/a | n/a | n/a |
| 4 | fp32 | 12.5 | inf | 0/9 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.8 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim8 | 5.1 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim6 | 14.4 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim4 | 4.7 | inf | 0/9 | n/a | n/a | n/a |
| 4 | qat8 | 7.4 | inf | 0/9 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-077 frontier](sub-077_frontier.png)

## sub-079

Folds per seed: {0: 9, 1: 9, 2: 9, 3: 9, 4: 9}

- Early stopping fired in 37/45 jobs; ONNX FP32 export max |logit diff| 1.08e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/45 [(3, 0, 0.9896), (3, 1, 0.9883), (4, 3, 0.9843), (0, 4, 0.9887), (3, 4, 0.9866)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.87 | 0.30 | 0.043 | 0.9994 | 2/15 |
| 1 | 3.19 | 0.35 | 0.154 | 0.9993 | 4/15 |
| 2 | 2.80 | 0.43 | 0.145 | 0.9991 | 3/15 |
| 3 | 3.22 | 0.39 | 0.154 | 0.9992 | 4/15 |
| 4 | 2.64 | 0.18 | 0.059 | 0.9995 | 2/15 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.30 | 0.13 | 2.4 |
| 1 | 0.35 | 0.27 | 1.3 |
| 2 | 0.43 | 0.31 | 1.4 |
| 3 | 0.39 | 0.28 | 1.4 |
| 4 | 0.18 | 0.17 | 1.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.0 | inf | 6/15 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.6 | inf | 3/15 | n/a | n/a | n/a |
| 0 | sim8 | 4.3 | inf | 1/15 | n/a | n/a | n/a |
| 0 | sim6 | 2.8 | inf | 1/15 | n/a | n/a | n/a |
| 0 | sim4 | 17.1 | inf | 0/15 | n/a | n/a | n/a |
| 0 | qat8 | 3.5 | inf | 6/15 | n/a | n/a | n/a |
| 1 | fp32 | 6.5 | 20.0 | 8/15 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 17.3 | inf | 2/15 | inf | n/a | n/a |
| 1 | sim8 | 5.8 | inf | 1/15 | inf | n/a | n/a |
| 1 | sim6 | 16.3 | inf | 1/15 | inf | n/a | n/a |
| 1 | sim4 | 15.6 | inf | 1/15 | inf | n/a | n/a |
| 1 | qat8 | 5.3 | inf | 7/15 | inf | n/a | n/a |
| 2 | fp32 | 7.5 | inf | 6/15 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.3 | inf | 0/15 | n/a | n/a | n/a |
| 2 | sim8 | 15.6 | inf | 3/15 | n/a | n/a | n/a |
| 2 | sim6 | 17.9 | inf | 3/15 | n/a | n/a | n/a |
| 2 | sim4 | 18.4 | inf | 1/15 | n/a | n/a | n/a |
| 2 | qat8 | 7.0 | inf | 7/15 | n/a | n/a | n/a |
| 3 | fp32 | 6.8 | inf | 4/15 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 2.3 | inf | 0/15 | n/a | n/a | n/a |
| 3 | sim8 | 3.0 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim6 | 6.0 | inf | 2/15 | n/a | n/a | n/a |
| 3 | sim4 | 6.0 | inf | 1/15 | n/a | n/a | n/a |
| 3 | qat8 | 5.8 | inf | 5/15 | n/a | n/a | n/a |
| 4 | fp32 | 4.0 | inf | 4/15 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.0 | inf | 1/15 | n/a | n/a | n/a |
| 4 | sim8 | 12.6 | inf | 2/15 | n/a | n/a | n/a |
| 4 | sim6 | 8.3 | inf | 1/15 | n/a | n/a | n/a |
| 4 | sim4 | 3.3 | inf | 0/15 | n/a | n/a | n/a |
| 4 | qat8 | 4.8 | inf | 3/15 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'inf', 'inf', 'inf', 'inf', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-079 frontier](sub-079_frontier.png)

## sub-080

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 28/35 jobs; ONNX FP32 export max |logit diff| 9.54e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/35 [(6, 0, 0.9882), (6, 1, 0.9863), (6, 2, 0.9873), (5, 3, 0.9878), (6, 3, 0.9863), (5, 4, 0.9891), (6, 4, 0.9865)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.42 | 0.56 | 0.041 | 0.9986 | 2/8 |
| 1 | 2.44 | 0.52 | 0.046 | 0.9988 | 2/8 |
| 2 | 2.74 | 0.78 | 0.017 | 0.9981 | 1/8 |
| 3 | 2.93 | 0.63 | 0.075 | 0.9983 | 3/8 |
| 4 | 3.01 | 0.72 | 0.116 | 0.9982 | 3/8 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.56 | 0.22 | 2.6 |
| 1 | 0.52 | 0.21 | 2.4 |
| 2 | 0.78 | 0.19 | 4.0 |
| 3 | 0.63 | 0.28 | 2.3 |
| 4 | 0.72 | 0.30 | 2.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 5.3 | 46.0 | 6/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.0 | inf | 1/8 | inf | n/a | n/a |
| 0 | sim8 | 4.2 | inf | 2/8 | inf | n/a | n/a |
| 0 | sim6 | 19.0 | inf | 2/8 | inf | n/a | n/a |
| 0 | sim4 | 32.9 | inf | 2/8 | inf | n/a | n/a |
| 0 | qat8 | 4.7 | 53.0 | 7/8 | 5.7 | 11.2 | 2.6 |
| 1 | fp32 | 5.1 | 56.5 | 7/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 2.2 | inf | 1/8 | inf | n/a | n/a |
| 1 | sim8 | 10.3 | inf | 1/8 | inf | n/a | n/a |
| 1 | sim6 | 16.7 | inf | 1/8 | inf | n/a | n/a |
| 1 | sim4 | 25.4 | inf | 1/8 | inf | n/a | n/a |
| 1 | qat8 | 5.9 | 63.0 | 6/8 | 7.8 | 14.0 | 11.3 |
| 2 | fp32 | 4.7 | 57.5 | 7/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.7 | inf | 1/8 | inf | n/a | n/a |
| 2 | sim8 | 1.7 | inf | 1/8 | inf | n/a | n/a |
| 2 | sim6 | 3.0 | inf | 1/8 | inf | n/a | n/a |
| 2 | sim4 | 35.8 | inf | 2/8 | inf | n/a | n/a |
| 2 | qat8 | 4.2 | 64.0 | 5/8 | 5.1 | 11.6 | 1.8 |
| 3 | fp32 | 6.7 | 61.0 | 7/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.7 | inf | 0/8 | inf | n/a | n/a |
| 3 | sim8 | 8.1 | inf | 1/8 | inf | n/a | n/a |
| 3 | sim6 | 6.7 | inf | 0/8 | inf | n/a | n/a |
| 3 | sim4 | 31.5 | inf | 1/8 | inf | n/a | n/a |
| 3 | qat8 | 5.6 | 58.5 | 6/8 | -4.7 | 11.0 | -4.9 |
| 4 | fp32 | 7.3 | 46.5 | 7/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.7 | inf | 0/8 | inf | n/a | n/a |
| 4 | sim8 | 3.9 | inf | 2/8 | inf | n/a | n/a |
| 4 | sim6 | 19.9 | inf | 1/8 | inf | n/a | n/a |
| 4 | sim4 | 2.0 | inf | 0/8 | inf | n/a | n/a |
| 4 | qat8 | 6.2 | 54.0 | 6/8 | 6.5 | 11.4 | 9.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['10.4', '10.3', '15.0', '2.8', '-10.1', '0.1', '4.5', '-7.6', '-10.0', '-0.8', '3.5', '-8.1', '-16.0', '-5.6', '-7.3', '-13.8', '-1.9', '8.5', '6.1', '12.6']
95% band: (-14.934790209790208, 13.845258620689652)

![sub-080 frontier](sub-080_frontier.png)

## sub-081

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 1/20 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/20

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.51 | 1.15 | 0.767 | 0.9974 | 4/4 |
| 1 | 2.28 | 1.37 | 0.725 | 0.9969 | 4/4 |
| 2 | 2.21 | 0.57 | 0.675 | 0.9987 | 4/4 |
| 3 | 2.44 | 0.58 | 0.675 | 0.9987 | 4/4 |
| 4 | 2.64 | 0.77 | 0.525 | 0.9983 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.15 | 0.23 | 5.0 |
| 1 | 1.37 | 0.17 | 8.1 |
| 2 | 0.57 | 0.17 | 3.4 |
| 3 | 0.58 | 0.24 | 2.4 |
| 4 | 0.77 | 0.29 | 2.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 5.5 | 12.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.5 | 18.5 | 3/4 | 4.8 | 10.0 | n/a |
| 0 | sim8 | 7.2 | 13.5 | 4/4 | 2.2 | 14.3 | 4.8 |
| 0 | sim6 | 14.4 | 19.5 | 4/4 | 18.4 | 21.6 | n/a |
| 0 | sim4 | 14.8 | inf | 1/4 | inf | n/a | n/a |
| 0 | qat8 | 5.0 | 12.0 | 4/4 | -0.7 | 11.6 | -0.7 |
| 1 | fp32 | 4.1 | 11.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 2.9 | inf | 2/4 | inf | n/a | n/a |
| 1 | sim8 | 5.5 | 15.5 | 4/4 | 7.0 | 18.0 | 10.1 |
| 1 | sim6 | 4.3 | inf | 1/4 | inf | n/a | n/a |
| 1 | sim4 | 22.7 | inf | 1/4 | inf | n/a | n/a |
| 1 | qat8 | 5.0 | 11.5 | 4/4 | 1.3 | 14.7 | 1.0 |
| 2 | fp32 | 4.1 | 12.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | 19.0 | 3/4 | 1.5 | 4.0 | n/a |
| 2 | sim8 | 0.7 | 16.5 | 3/4 | -0.5 | 4.0 | -2.2 |
| 2 | sim6 | 0.2 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim4 | 10.1 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 4.8 | 12.5 | 4/4 | 2.0 | 16.0 | 0.7 |
| 3 | fp32 | 5.7 | 11.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 8.1 | 17.0 | 3/4 | 7.0 | 15.1 | n/a |
| 3 | sim8 | 8.4 | 15.0 | 4/4 | 5.8 | 15.7 | 12.2 |
| 3 | sim6 | 8.4 | 40.0 | 3/4 | 31.5 | 15.4 | n/a |
| 3 | sim4 | 17.0 | inf | 1/4 | inf | n/a | n/a |
| 3 | qat8 | 6.5 | 12.0 | 4/4 | 1.0 | 13.0 | 2.0 |
| 4 | fp32 | 6.9 | 13.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.2 | 36.0 | 3/4 | 18.8 | 11.3 | 6.2 |
| 4 | sim8 | 8.9 | 14.0 | 4/4 | 1.4 | 13.9 | 2.6 |
| 4 | sim6 | 18.4 | inf | 2/4 | inf | n/a | n/a |
| 4 | sim4 | 24.2 | inf | 1/4 | inf | n/a | n/a |
| 4 | qat8 | 8.4 | 13.0 | 4/4 | 0.2 | 13.4 | 0.4 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-2.3', '-0.9', '-0.8', '2.3', '3.0', '1.0', '1.8', '5.0', '2.0', '-1.0', '0.8', '4.0', '0.9', '-1.6', '-0.1', '3.1', '-1.5', '-4.4', '-2.8', '-2.7']
95% band: (-3.648798076923077, 4.524999999999999)

![sub-081 frontier](sub-081_frontier.png)

## sub-084

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 3.34e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9960 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9961 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9966 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/20

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.07 | 1.33 | 0.450 | 0.9971 | 3/4 |
| 1 | 2.55 | 1.47 | 0.485 | 0.9967 | 3/4 |
| 2 | 1.93 | 1.42 | 0.443 | 0.9969 | 3/4 |
| 3 | 1.82 | 1.16 | 0.492 | 0.9974 | 3/4 |
| 4 | 1.46 | 1.04 | 0.399 | 0.9977 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.33 | 0.31 | 4.3 |
| 1 | 1.47 | 0.56 | 2.6 |
| 2 | 1.42 | 0.33 | 4.3 |
| 3 | 1.16 | 0.27 | 4.3 |
| 4 | 1.04 | 0.18 | 5.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.4 | 22.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.7 | inf | 0/4 | inf | n/a | n/a |
| 0 | sim8 | 5.7 | 31.0 | 3/4 | 7.0 | 8.0 | n/a |
| 0 | sim6 | 10.0 | inf | 0/4 | inf | n/a | n/a |
| 0 | sim4 | 5.2 | inf | 1/4 | inf | n/a | n/a |
| 0 | qat8 | 6.6 | 24.0 | 3/4 | 1.4 | 11.0 | 3.8 |
| 1 | fp32 | 13.5 | 20.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.5 | inf | 1/4 | inf | n/a | n/a |
| 1 | sim8 | 3.5 | 26.5 | 3/4 | -1.0 | 4.0 | -5.0 |
| 1 | sim6 | 10.5 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 5.2 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 11.8 | 18.5 | 3/4 | -2.7 | 10.2 | -3.9 |
| 2 | fp32 | 7.9 | 23.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.4 | 39.0 | 4/4 | 14.3 | 9.5 | n/a |
| 2 | sim8 | 1.7 | inf | 2/4 | 34.0 | 4.0 | n/a |
| 2 | sim6 | 4.8 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim4 | 11.4 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 5.7 | 23.0 | 3/4 | -1.8 | 9.5 | -2.6 |
| 3 | fp32 | 6.6 | 21.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 3.1 | inf | 2/4 | inf | n/a | n/a |
| 3 | sim8 | 1.3 | inf | 2/4 | inf | n/a | n/a |
| 3 | sim6 | 6.1 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim4 | 10.5 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 10.0 | 22.0 | 3/4 | 2.8 | 17.6 | 4.8 |
| 4 | fp32 | 4.4 | 26.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.9 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim8 | 2.6 | inf | 2/4 | inf | n/a | n/a |
| 4 | sim6 | 3.1 | inf | 0/4 | inf | n/a | n/a |
| 4 | sim4 | 0.0 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 3.5 | 31.0 | 3/4 | 4.8 | 10.4 | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['2.0', '1.7', '-1.2', '-3.5', '-2.5', '0.0', '-4.2', '-2.5', '-1.2', '0.5', '-2.3', '-5.5', '2.0', '4.0', '4.0', '-0.5', '0.5', '4.6', '5.5', '-1.7']
95% band: (-4.866666666666665, 5.0725)

![sub-084 frontier](sub-084_frontier.png)

## sub-085

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 4/15 jobs; ONNX FP32 export max |logit diff| 3.10e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9959 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9961 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.88 | 0.66 | 0.000 | 0.9985 | 0/3 |
| 1 | 2.36 | 1.07 | 0.000 | 0.9976 | 0/3 |
| 2 | 2.18 | 0.84 | 0.000 | 0.9981 | 0/3 |
| 3 | 2.25 | 0.86 | 0.000 | 0.9981 | 0/3 |
| 4 | 1.82 | 0.75 | 0.000 | 0.9983 | 0/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.66 | 0.39 | 1.7 |
| 1 | 1.07 | 0.63 | 1.7 |
| 2 | 0.84 | 0.36 | 2.4 |
| 3 | 0.86 | 0.30 | 2.8 |
| 4 | 0.75 | 0.43 | 1.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.4 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.9 | inf | 1/3 | n/a | n/a | n/a |
| 0 | sim8 | 9.0 | inf | 1/3 | n/a | n/a | n/a |
| 0 | sim6 | 9.9 | inf | 0/3 | n/a | n/a | n/a |
| 0 | sim4 | 7.3 | inf | 0/3 | n/a | n/a | n/a |
| 0 | qat8 | 10.3 | inf | 1/3 | n/a | n/a | n/a |
| 1 | fp32 | 15.0 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 12.0 | inf | 1/3 | n/a | n/a | n/a |
| 1 | sim8 | 13.7 | inf | 1/3 | n/a | n/a | n/a |
| 1 | sim6 | 13.3 | inf | 1/3 | n/a | n/a | n/a |
| 1 | sim4 | 2.6 | inf | 0/3 | n/a | n/a | n/a |
| 1 | qat8 | 15.0 | inf | 1/3 | n/a | n/a | n/a |
| 2 | fp32 | 8.6 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.9 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim8 | 7.7 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim6 | 6.4 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim4 | 6.4 | inf | 0/3 | n/a | n/a | n/a |
| 2 | qat8 | 8.2 | inf | 1/3 | n/a | n/a | n/a |
| 3 | fp32 | 7.3 | 27.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.2 | 30.0 | 2/3 | 1.9 | 9.8 | 3.9 |
| 3 | sim8 | 5.6 | 26.0 | 2/3 | -5.0 | 8.0 | -2.1 |
| 3 | sim6 | 12.9 | 29.0 | 2/3 | inf | n/a | 8.0 |
| 3 | sim4 | 3.9 | inf | 1/3 | inf | n/a | n/a |
| 3 | qat8 | 7.7 | 27.0 | 2/3 | inf | n/a | 0.4 |
| 4 | fp32 | 10.3 | 34.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.9 | 31.0 | 2/3 | -6.4 | 7.5 | -3.5 |
| 4 | sim8 | 6.0 | 34.0 | 2/3 | -7.7 | 5.7 | -4.3 |
| 4 | sim6 | 8.6 | inf | 1/3 | inf | n/a | 9.9 |
| 4 | sim4 | 2.6 | inf | 0/3 | inf | n/a | n/a |
| 4 | qat8 | 11.2 | 28.0 | 2/3 | 30.7 | 14.7 | 0.7 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'inf', 'inf', 'inf', 'inf', 'inf', 'inf', 'inf', '-12.0']
95% band: None

![sub-085 frontier](sub-085_frontier.png)

## sub-086

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 14/20 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9919 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 4/20 [(3, 0, 0.9896), (3, 1, 0.9895), (3, 3, 0.9783), (3, 4, 0.988)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.47 | 0.73 | 0.200 | 0.9984 | 3/4 |
| 1 | 2.17 | 0.74 | 0.106 | 0.9983 | 2/4 |
| 2 | 2.20 | 0.93 | 0.117 | 0.9979 | 3/4 |
| 3 | 3.74 | 2.03 | 0.187 | 0.9954 | 3/4 |
| 4 | 2.42 | 0.98 | 0.104 | 0.9978 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.73 | 0.15 | 5.0 |
| 1 | 0.74 | 0.12 | 6.0 |
| 2 | 0.93 | 0.19 | 4.9 |
| 3 | 2.03 | 0.29 | 7.0 |
| 4 | 0.98 | 0.24 | 4.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.5 | 73.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.6 | inf | 0/4 | inf | n/a | n/a |
| 0 | sim8 | 3.0 | inf | 1/4 | inf | n/a | n/a |
| 0 | sim6 | 10.0 | inf | 0/4 | inf | n/a | n/a |
| 0 | sim4 | 9.4 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 3.2 | 68.5 | 3/4 | -5.6 | 11.5 | -1.5 |
| 1 | fp32 | 3.0 | 73.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.1 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim8 | 0.3 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim6 | 10.8 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 13.2 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 4.0 | 73.0 | 3/4 | 1.3 | 14.7 | 1.1 |
| 2 | fp32 | 4.6 | 71.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.3 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim8 | 3.5 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim6 | 9.1 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim4 | 9.7 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 4.0 | 88.5 | 3/4 | 14.1 | 11.4 | 2.6 |
| 3 | fp32 | 7.0 | 53.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.9 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim8 | 0.3 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim6 | 9.7 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim4 | 9.7 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 6.7 | 50.5 | 3/4 | -2.5 | 11.7 | -2.3 |
| 4 | fp32 | 5.6 | 52.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.9 | inf | 0/4 | inf | n/a | n/a |
| 4 | sim8 | 1.9 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim6 | 12.6 | inf | 0/4 | inf | n/a | n/a |
| 4 | sim4 | 16.1 | inf | 1/4 | inf | n/a | n/a |
| 4 | qat8 | 6.2 | 52.5 | 3/4 | 2.7 | 12.8 | 0.5 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.2', '-1.4', 'inf', '-19.0', '0.2', '-0.6', 'inf', '-18.0', '0.9', '-0.5', 'inf', '-18.0', '16.9', '15.8', '16.5', '-2.4', '18.8', '17.2', '18.1', '3.3']
95% band: (-18.6, 18.527272727272724)

![sub-086 frontier](sub-086_frontier.png)

## sub-087

Folds per seed: {0: 24, 1: 24, 2: 24, 3: 24, 4: 24}

- Early stopping fired in 103/120 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9907 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9917 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9861 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9893 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9893 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 41/120 [(16, 0, 0.986), (18, 0, 0.9893), (19, 0, 0.9881), (21, 0, 0.9821), (2, 0, 0.958), (3, 0, 1.0), (5, 0, 0.9711), (6, 0, 0.9832), (7, 0, 0.9888), (8, 0, 1.0), (16, 1, 0.972), (19, 1, 0.9807), (21, 1, 0.9872), (2, 1, 0.9645), (5, 1, 0.982), (6, 1, 0.9715), (8, 1, 1.0), (11, 2, 0.9897), (16, 2, 0.986), (19, 2, 0.9857), (2, 2, 0.9623), (5, 2, 0.9822), (6, 2, 0.8616), (8, 2, 1.0), (11, 3, 0.9853), (13, 3, 1.0), (15, 3, 1.0), (16, 3, 0.9825), (19, 3, 0.9783), (21, 3, 0.9889), (2, 3, 0.943), (4, 3, 1.0), (5, 3, 0.982), (6, 3, 0.9598), (11, 4, 0.9818), (19, 4, 0.9896), (21, 4, 0.9898), (2, 4, 0.9577), (3, 4, 1.0), (5, 4, 0.9834), (6, 4, 0.9358)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.08 | 2.07 | 0.499 | 0.9959 | 34/42 |
| 1 | 3.60 | 1.49 | 0.498 | 0.9971 | 33/42 |
| 2 | 7.40 | 3.70 | 0.528 | 0.9927 | 31/42 |
| 3 | 4.23 | 2.11 | 0.437 | 0.9959 | 30/42 |
| 4 | 4.42 | 2.11 | 0.495 | 0.9957 | 29/42 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.07 | 0.34 | 6.1 |
| 1 | 1.49 | 0.38 | 3.9 |
| 2 | 3.70 | 0.67 | 5.5 |
| 3 | 2.11 | 0.38 | 5.5 |
| 4 | 2.11 | 0.53 | 4.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.1 | 12.0 | 38/42 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.8 | inf | 8/42 | inf | n/a | n/a |
| 0 | sim8 | 2.3 | inf | 21/42 | 32.8 | 6.7 | n/a |
| 0 | sim6 | 39.2 | inf | 14/42 | inf | n/a | n/a |
| 0 | sim4 | 5.8 | inf | 1/42 | inf | n/a | n/a |
| 0 | qat8 | 8.1 | 12.5 | 39/42 | 0.5 | 12.0 | 0.2 |
| 1 | fp32 | 9.2 | 11.0 | 38/42 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.8 | inf | 8/42 | inf | n/a | n/a |
| 1 | sim8 | 6.9 | inf | 18/42 | inf | n/a | n/a |
| 1 | sim6 | 35.7 | inf | 11/42 | inf | n/a | n/a |
| 1 | sim4 | 5.8 | inf | 1/42 | inf | n/a | n/a |
| 1 | qat8 | 13.8 | 11.5 | 39/42 | 3.2 | 14.7 | 4.6 |
| 2 | fp32 | 16.1 | 12.0 | 39/42 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 4/42 | inf | n/a | n/a |
| 2 | sim8 | 15.0 | inf | 16/42 | inf | n/a | n/a |
| 2 | sim6 | 2.3 | inf | 1/42 | inf | n/a | n/a |
| 2 | sim4 | 9.2 | inf | 0/42 | inf | n/a | n/a |
| 2 | qat8 | 17.3 | 11.5 | 40/42 | 0.1 | 12.7 | 0.2 |
| 3 | fp32 | 9.2 | 11.5 | 37/42 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 23.1 | inf | 5/42 | inf | n/a | n/a |
| 3 | sim8 | 8.1 | inf | 12/42 | inf | n/a | n/a |
| 3 | sim6 | 30.0 | inf | 5/42 | inf | n/a | n/a |
| 3 | sim4 | 9.2 | inf | 0/42 | inf | n/a | n/a |
| 3 | qat8 | 6.9 | 11.0 | 38/42 | -3.5 | 6.0 | -2.6 |
| 4 | fp32 | 12.7 | 12.0 | 37/42 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 10.4 | inf | 8/42 | inf | n/a | n/a |
| 4 | sim8 | 20.8 | 30.0 | 26/42 | inf | n/a | n/a |
| 4 | sim6 | 30.0 | inf | 10/42 | inf | n/a | n/a |
| 4 | sim4 | 5.8 | inf | 0/42 | inf | n/a | n/a |
| 4 | qat8 | 8.1 | 12.0 | 40/42 | -1.6 | 8.8 | -4.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.5', '19.5', '1.0', '6.5', '0.2', '17.0', '0.5', '5.9', '-5.0', '-5.0', '-4.7', '-2.2', '-0.3', '-0.5', '16.5', '5.4', '-3.8', '-3.0', '2.0', '-3.7']
95% band: (-5.0, 18.312499999999996)

![sub-087 frontier](sub-087_frontier.png)

## sub-089

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 23/25 jobs; ONNX FP32 export max |logit diff| 6.08e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/25

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.21 | 0.99 | 0.227 | 0.9978 | 3/5 |
| 1 | 2.22 | 0.90 | 0.147 | 0.9980 | 2/5 |
| 2 | 2.45 | 1.10 | 0.289 | 0.9975 | 5/5 |
| 3 | 2.37 | 1.18 | 0.381 | 0.9973 | 5/5 |
| 4 | 2.24 | 1.04 | 0.107 | 0.9977 | 2/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.99 | 0.57 | 1.7 |
| 1 | 0.90 | 0.68 | 1.3 |
| 2 | 1.10 | 0.56 | 2.0 |
| 3 | 1.18 | 0.62 | 1.9 |
| 4 | 1.04 | 0.61 | 1.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 13.6 | 20.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 6.1 | inf | 1/5 | inf | n/a | n/a |
| 0 | sim8 | 9.6 | 18.0 | 3/5 | -3.6 | 8.8 | -7.7 |
| 0 | sim6 | 10.1 | inf | 2/5 | inf | n/a | n/a |
| 0 | sim4 | 21.8 | 17.0 | 3/5 | -0.7 | 16.6 | -1.5 |
| 0 | qat8 | 14.5 | 24.0 | 3/5 | 3.8 | 12.9 | 3.6 |
| 1 | fp32 | 16.4 | 18.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 11.9 | inf | 2/5 | inf | n/a | n/a |
| 1 | sim8 | 7.3 | inf | 0/5 | inf | n/a | n/a |
| 1 | sim6 | 20.6 | inf | 2/5 | inf | n/a | n/a |
| 1 | sim4 | 8.2 | inf | 2/5 | -7.0 | 4.0 | n/a |
| 1 | qat8 | 15.0 | 22.0 | 5/5 | 2.3 | 11.2 | 1.9 |
| 2 | fp32 | 13.3 | 23.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.3 | inf | 1/5 | inf | n/a | n/a |
| 2 | sim8 | 4.7 | inf | 0/5 | inf | n/a | n/a |
| 2 | sim6 | 25.5 | inf | 2/5 | inf | n/a | n/a |
| 2 | sim4 | 24.8 | 15.0 | 3/5 | -4.6 | 18.7 | n/a |
| 2 | qat8 | 12.6 | 16.0 | 5/5 | -7.2 | 11.5 | -6.8 |
| 3 | fp32 | 15.0 | 14.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.2 | inf | 0/5 | inf | n/a | n/a |
| 3 | sim8 | 6.3 | inf | 0/5 | inf | n/a | n/a |
| 3 | sim6 | 13.8 | inf | 1/5 | inf | n/a | n/a |
| 3 | sim4 | 14.7 | inf | 2/5 | inf | n/a | n/a |
| 3 | qat8 | 15.0 | 14.0 | 3/5 | 0.0 | 12.0 | 0.0 |
| 4 | fp32 | 14.7 | inf | 2/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.0 | inf | 0/5 | n/a | n/a | n/a |
| 4 | sim8 | 12.2 | 18.0 | 4/5 | n/a | n/a | n/a |
| 4 | sim6 | 15.2 | inf | 2/5 | n/a | n/a | n/a |
| 4 | sim4 | 22.2 | inf | 2/5 | n/a | n/a | n/a |
| 4 | qat8 | 13.8 | 27.0 | 3/5 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.1', '2.7', '-5.0', 'inf', '-0.8', '0.5', '-4.4', 'inf', '-2.9', '-2.7', '-7.8', 'inf', '4.6', '5.1', '6.6', 'inf', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: (-7.054166666666665, 6.159445701357463)

![sub-089 frontier](sub-089_frontier.png)

## sub-090

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 3.34e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9884 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9784 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9902 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9868 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9864 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 14/20 [(0, 0, 0.9872), (1, 0, 0.9203), (3, 0, 1.0), (0, 1, 0.9513), (1, 1, 0.9427), (0, 2, 0.9845), (1, 2, 0.9504), (3, 2, 1.0), (0, 3, 0.976), (1, 3, 0.967), (3, 3, 1.0), (1, 4, 0.9242), (2, 4, 0.9864), (3, 4, 1.0)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.23 | 1.41 | 0.153 | 0.9903 | 2/4 |
| 1 | 8.17 | 4.51 | 0.170 | 0.9783 | 1/4 |
| 2 | 4.79 | 0.28 | 0.068 | 0.9981 | 1/4 |
| 3 | 5.35 | 0.85 | 0.182 | 0.9955 | 1/4 |
| 4 | 8.17 | 3.94 | 0.216 | 0.9823 | 2/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.41 | 0.28 | 5.0 |
| 1 | 4.51 | 0.85 | 5.3 |
| 2 | 0.28 | 0.85 | 0.3 |
| 3 | 0.85 | 0.00 | n/a |
| 4 | 3.94 | 0.85 | 4.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.8 | 186.0 | 4/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 20.3 | inf | 3/8 | inf | n/a | n/a |
| 0 | sim8 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 0 | sim6 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 0 | sim4 | 13.5 | inf | 1/8 | inf | n/a | n/a |
| 0 | qat8 | 13.5 | 184.0 | 4/8 | 0.5 | 16.0 | 1.4 |
| 1 | fp32 | 20.3 | inf | 2/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.8 | inf | 0/8 | n/a | n/a | n/a |
| 1 | sim8 | 6.8 | inf | 1/8 | n/a | n/a | n/a |
| 1 | sim6 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 1 | sim4 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 1 | qat8 | 13.5 | inf | 2/8 | n/a | n/a | n/a |
| 2 | fp32 | 20.3 | inf | 2/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 74.4 | inf | 2/8 | n/a | n/a | n/a |
| 2 | sim8 | 0.0 | inf | 1/8 | n/a | n/a | n/a |
| 2 | sim6 | 0.0 | inf | 0/8 | n/a | n/a | n/a |
| 2 | sim4 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 2 | qat8 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 3 | fp32 | 0.0 | inf | 2/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 3 | sim8 | 6.8 | inf | 2/8 | n/a | n/a | n/a |
| 3 | sim6 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 3 | sim4 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 3 | qat8 | 27.0 | 185.5 | 4/8 | n/a | n/a | n/a |
| 4 | fp32 | 20.3 | inf | 2/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 87.9 | inf | 3/8 | n/a | n/a | n/a |
| 4 | sim8 | 6.8 | inf | 0/8 | n/a | n/a | n/a |
| 4 | sim6 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 4 | sim4 | 0.0 | inf | 1/8 | n/a | n/a | n/a |
| 4 | qat8 | 27.0 | 187.0 | 4/8 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['inf', 'inf', 'inf', 'inf', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-090 frontier](sub-090_frontier.png)

## sub-091

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 21/25 jobs; ONNX FP32 export max |logit diff| 3.34e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9664 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9705 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9627 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9573 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9702 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 15/25 [(0, 0, 1.0), (2, 0, 1.0), (3, 0, 0.8926), (4, 0, 0.9784), (2, 1, 1.0), (3, 1, 0.9027), (2, 2, 1.0), (3, 2, 0.8993), (4, 2, 0.9527), (2, 3, 1.0), (3, 3, 0.8736), (4, 3, 0.9581), (0, 4, 1.0), (2, 4, 1.0), (3, 4, 0.8926)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 15.11 | 13.22 | 0.273 | 0.9730 | 3/5 |
| 1 | 12.28 | 9.44 | 0.236 | 0.9818 | 3/5 |
| 2 | 16.05 | 12.28 | 0.276 | 0.9743 | 3/5 |
| 3 | 15.11 | 14.17 | 0.404 | 0.9727 | 3/5 |
| 4 | 11.33 | 10.39 | 0.235 | 0.9794 | 3/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 13.22 | 0.94 | 14.0 |
| 1 | 9.44 | 1.89 | 5.0 |
| 2 | 12.28 | 0.94 | 13.0 |
| 3 | 14.17 | 1.89 | 7.5 |
| 4 | 10.39 | 0.94 | 11.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 22.7 | 19.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 45.3 | 21.0 | 4/5 | inf | n/a | 22.7 |
| 0 | sim8 | 22.7 | 21.0 | 4/5 | -2.0 | 4.0 | 0.0 |
| 0 | sim6 | 22.7 | 24.0 | 3/5 | -1.0 | 4.0 | 0.0 |
| 0 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 0 | qat8 | 22.7 | 21.0 | 3/5 | -2.0 | 4.0 | -22.7 |
| 1 | fp32 | 45.3 | 18.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 45.3 | 20.0 | 4/5 | 0.0 | 8.0 | 0.0 |
| 1 | sim8 | 45.3 | 20.0 | 4/5 | -2.0 | 4.0 | 0.0 |
| 1 | sim6 | 22.7 | 27.0 | 3/5 | 2.0 | 4.0 | n/a |
| 1 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 1 | qat8 | 22.7 | 22.0 | 4/5 | 0.0 | 4.0 | 0.0 |
| 2 | fp32 | 22.7 | 20.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 45.3 | 20.0 | 4/5 | 2.0 | 16.0 | 22.7 |
| 2 | sim8 | 22.7 | 20.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 2 | sim6 | 22.7 | inf | 2/5 | 1.0 | 4.0 | n/a |
| 2 | sim4 | 0.0 | inf | 1/5 | inf | n/a | n/a |
| 2 | qat8 | 22.7 | 20.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 3 | fp32 | 45.3 | 18.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 45.3 | 18.0 | 4/5 | -3.0 | 4.0 | 0.0 |
| 3 | sim8 | 45.3 | 18.0 | 4/5 | -3.0 | 4.0 | 0.0 |
| 3 | sim6 | 22.7 | 22.0 | 4/5 | 0.0 | 4.0 | -22.7 |
| 3 | sim4 | 45.3 | inf | 0/5 | inf | n/a | n/a |
| 3 | qat8 | 45.3 | 18.0 | 4/5 | -2.0 | 8.0 | 0.0 |
| 4 | fp32 | 22.7 | 22.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 68.0 | 23.0 | 3/5 | 4.0 | 16.0 | 34.0 |
| 4 | sim8 | 22.7 | 22.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 4 | sim6 | 22.7 | 23.0 | 3/5 | 1.0 | 12.0 | 11.3 |
| 4 | sim4 | 0.0 | inf | 1/5 | inf | n/a | n/a |
| 4 | qat8 | 45.3 | 22.0 | 4/5 | 2.0 | 16.0 | 22.7 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.0', '1.0', '3.0', '3.0', '-2.0', '1.0', '-3.0', '2.0', '-4.0', '0.0', '2.0', '2.0', '-2.0', '-1.0', '1.0', '2.0', '-6.0', '-2.0', '-2.0', '0.0']
95% band: (-5.05, 3.0)

![sub-091 frontier](sub-091_frontier.png)

## sub-092

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 22/30 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/30 [(2, 0, 0.9878), (5, 0, 0.9867), (2, 1, 0.99), (5, 1, 0.9891), (5, 2, 0.9861), (2, 3, 0.9899), (5, 3, 0.9846), (2, 4, 0.9864), (5, 4, 0.9881)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.06 | 1.06 | 0.589 | 0.9975 | 5/6 |
| 1 | 2.89 | 0.89 | 0.547 | 0.9980 | 5/6 |
| 2 | 3.08 | 1.02 | 0.503 | 0.9977 | 5/6 |
| 3 | 2.71 | 0.66 | 0.523 | 0.9985 | 5/6 |
| 4 | 2.74 | 0.79 | 0.466 | 0.9982 | 5/6 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.06 | 0.39 | 2.7 |
| 1 | 0.89 | 0.35 | 2.5 |
| 2 | 1.02 | 0.39 | 2.6 |
| 3 | 0.66 | 0.35 | 1.9 |
| 4 | 0.79 | 0.45 | 1.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.4 | 23.5 | 5/6 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 7.6 | inf | 0/6 | inf | n/a | n/a |
| 0 | sim8 | 13.4 | 31.5 | 5/6 | 11.0 | 18.0 | n/a |
| 0 | sim6 | 12.8 | inf | 0/6 | inf | n/a | n/a |
| 0 | sim4 | 4.7 | inf | 0/6 | inf | n/a | n/a |
| 0 | qat8 | 9.4 | 23.5 | 5/6 | 0.0 | 12.0 | 0.0 |
| 1 | fp32 | 8.5 | 20.5 | 5/6 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.4 | inf | 0/6 | inf | n/a | n/a |
| 1 | sim8 | 2.7 | inf | 3/6 | inf | n/a | n/a |
| 1 | sim6 | 9.8 | inf | 0/6 | inf | n/a | n/a |
| 1 | sim4 | 13.4 | inf | 0/6 | inf | n/a | n/a |
| 1 | qat8 | 10.1 | 21.5 | 5/6 | 1.8 | 13.6 | 4.5 |
| 2 | fp32 | 9.4 | 24.5 | 5/6 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.5 | inf | 2/6 | inf | n/a | n/a |
| 2 | sim8 | 3.6 | 35.5 | 5/6 | 7.8 | 5.5 | n/a |
| 2 | sim6 | 12.3 | inf | 0/6 | inf | n/a | n/a |
| 2 | sim4 | 16.1 | inf | 0/6 | inf | n/a | n/a |
| 2 | qat8 | 8.5 | 24.0 | 5/6 | -1.1 | 11.5 | -4.4 |
| 3 | fp32 | 8.5 | 22.5 | 5/6 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.3 | inf | 0/6 | inf | n/a | n/a |
| 3 | sim8 | 5.8 | inf | 3/6 | 15.3 | 7.7 | n/a |
| 3 | sim6 | 12.1 | inf | 0/6 | inf | n/a | n/a |
| 3 | sim4 | 9.8 | inf | 0/6 | inf | n/a | n/a |
| 3 | qat8 | 7.6 | 22.5 | 5/6 | -0.2 | 11.4 | -0.9 |
| 4 | fp32 | 10.7 | 23.0 | 5/6 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.4 | inf | 0/6 | inf | n/a | n/a |
| 4 | sim8 | 6.3 | inf | 2/6 | inf | n/a | n/a |
| 4 | sim6 | 18.3 | inf | 0/6 | inf | n/a | n/a |
| 4 | sim4 | 14.3 | inf | 0/6 | inf | n/a | n/a |
| 4 | qat8 | 10.1 | 23.0 | 5/6 | -0.1 | 11.4 | -0.7 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-3.2', '1.0', '-1.4', '0.2', '3.6', '4.5', '2.0', '3.7', '-1.0', '-4.2', '-2.4', '-0.8', '1.6', '-2.0', '2.5', '1.7', '-0.1', '-3.1', '0.5', '-1.5']
95% band: (-3.7472222222222213, 4.108823529411763)

![sub-092 frontier](sub-092_frontier.png)

## sub-094

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 5.25e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9921 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9927 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/15 [(1, 1, 0.9892)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.38 | 0.59 | 0.000 | 0.9987 | 0/3 |
| 1 | 3.29 | 1.05 | 0.010 | 0.9976 | 1/3 |
| 2 | 3.68 | 1.14 | 0.000 | 0.9974 | 0/3 |
| 3 | 3.25 | 1.21 | 0.000 | 0.9972 | 0/3 |
| 4 | 2.74 | 0.71 | 0.000 | 0.9984 | 0/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.59 | 0.34 | 1.7 |
| 1 | 1.05 | 0.41 | 2.6 |
| 2 | 1.14 | 0.41 | 2.8 |
| 3 | 1.21 | 0.43 | 2.8 |
| 4 | 0.71 | 0.43 | 1.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.2 | inf | 1/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.6 | inf | 0/5 | n/a | n/a | n/a |
| 0 | sim8 | 6.0 | inf | 0/5 | n/a | n/a | n/a |
| 0 | sim6 | 6.0 | inf | 0/5 | n/a | n/a | n/a |
| 0 | sim4 | 18.1 | inf | 1/5 | n/a | n/a | n/a |
| 0 | qat8 | 7.7 | inf | 1/5 | n/a | n/a | n/a |
| 1 | fp32 | 9.9 | inf | 0/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.8 | inf | 0/5 | n/a | n/a | n/a |
| 1 | sim8 | 12.6 | inf | 0/5 | n/a | n/a | n/a |
| 1 | sim6 | 12.6 | inf | 0/5 | n/a | n/a | n/a |
| 1 | sim4 | 22.5 | inf | 1/5 | n/a | n/a | n/a |
| 1 | qat8 | 9.9 | inf | 1/5 | n/a | n/a | n/a |
| 2 | fp32 | 9.9 | inf | 0/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.5 | inf | 0/5 | n/a | n/a | n/a |
| 2 | sim8 | 9.3 | inf | 0/5 | n/a | n/a | n/a |
| 2 | sim6 | 15.4 | inf | 0/5 | n/a | n/a | n/a |
| 2 | sim4 | 23.0 | inf | 1/5 | n/a | n/a | n/a |
| 2 | qat8 | 8.8 | inf | 0/5 | n/a | n/a | n/a |
| 3 | fp32 | 10.4 | inf | 0/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.1 | inf | 0/5 | n/a | n/a | n/a |
| 3 | sim8 | 0.5 | inf | 0/5 | n/a | n/a | n/a |
| 3 | sim6 | 1.6 | inf | 0/5 | n/a | n/a | n/a |
| 3 | sim4 | 24.1 | inf | 1/5 | n/a | n/a | n/a |
| 3 | qat8 | 8.8 | inf | 0/5 | n/a | n/a | n/a |
| 4 | fp32 | 10.4 | inf | 0/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.1 | inf | 0/5 | n/a | n/a | n/a |
| 4 | sim8 | 13.2 | inf | 0/5 | n/a | n/a | n/a |
| 4 | sim6 | 21.4 | inf | 0/5 | n/a | n/a | n/a |
| 4 | sim4 | 21.9 | inf | 0/5 | n/a | n/a | n/a |
| 4 | qat8 | 11.5 | inf | 0/5 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-094 frontier](sub-094_frontier.png)

## sub-097

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 11/30 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9730 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9829 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9918 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9720 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9454 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 12/30 [(2, 0, 0.9397), (4, 0, 0.9414), (2, 1, 0.9771), (4, 1, 0.9565), (5, 1, 0.9801), (2, 2, 0.9686), (5, 2, 0.9876), (2, 3, 0.9593), (4, 3, 0.929), (2, 4, 0.9472), (4, 4, 0.8375), (5, 4, 1.0)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 11.96 | 6.94 | 0.083 | 0.9869 | 1/13 |
| 1 | 7.81 | 3.31 | 0.250 | 0.9946 | 2/13 |
| 2 | 3.79 | 1.68 | 0.083 | 0.9958 | 1/13 |
| 3 | 12.61 | 7.28 | 0.131 | 0.9880 | 2/13 |
| 4 | 24.95 | 19.97 | 0.250 | 0.9711 | 2/13 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 6.94 | 1.69 | 4.1 |
| 1 | 3.31 | 0.82 | 4.0 |
| 2 | 1.68 | 0.64 | 2.6 |
| 3 | 7.28 | 1.77 | 4.1 |
| 4 | 19.97 | 2.44 | 8.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 40.7 | inf | 5/13 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 32.5 | inf | 2/13 | n/a | n/a | n/a |
| 0 | sim8 | 39.4 | inf | 4/13 | n/a | n/a | n/a |
| 0 | sim6 | 12.1 | inf | 2/13 | n/a | n/a | n/a |
| 0 | sim4 | 50.8 | inf | 2/13 | n/a | n/a | n/a |
| 0 | qat8 | 53.0 | inf | 5/13 | n/a | n/a | n/a |
| 1 | fp32 | 19.7 | inf | 4/13 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 14.3 | inf | 3/13 | n/a | n/a | n/a |
| 1 | sim8 | 20.4 | inf | 4/13 | n/a | n/a | n/a |
| 1 | sim6 | 15.5 | inf | 1/13 | n/a | n/a | n/a |
| 1 | sim4 | 17.7 | inf | 2/13 | n/a | n/a | n/a |
| 1 | qat8 | 29.8 | inf | 5/13 | n/a | n/a | n/a |
| 2 | fp32 | 15.3 | inf | 4/13 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 18.0 | inf | 3/13 | n/a | n/a | n/a |
| 2 | sim8 | 19.5 | inf | 3/13 | n/a | n/a | n/a |
| 2 | sim6 | 23.7 | inf | 4/13 | n/a | n/a | n/a |
| 2 | sim4 | 23.9 | inf | 1/13 | n/a | n/a | n/a |
| 2 | qat8 | 18.5 | inf | 4/13 | n/a | n/a | n/a |
| 3 | fp32 | 42.4 | inf | 6/13 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 26.6 | inf | 3/13 | n/a | n/a | n/a |
| 3 | sim8 | 37.0 | inf | 4/13 | n/a | n/a | n/a |
| 3 | sim6 | 3.4 | inf | 3/13 | n/a | n/a | n/a |
| 3 | sim4 | 32.0 | inf | 1/13 | n/a | n/a | n/a |
| 3 | qat8 | 46.8 | inf | 4/13 | n/a | n/a | n/a |
| 4 | fp32 | 58.6 | inf | 5/13 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 30.8 | inf | 4/13 | n/a | n/a | n/a |
| 4 | sim8 | 50.3 | inf | 4/13 | n/a | n/a | n/a |
| 4 | sim6 | 13.3 | inf | 2/13 | n/a | n/a | n/a |
| 4 | sim4 | 15.8 | inf | 1/13 | n/a | n/a | n/a |
| 4 | qat8 | 69.7 | inf | 5/13 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-097 frontier](sub-097_frontier.png)

## sub-101

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 0/30 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9961 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9963 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 17/30 [(1, 0, 0.9894), (2, 0, 0.9851), (4, 0, 0.9893), (5, 0, 0.9844), (1, 1, 0.9886), (4, 1, 0.9806), (5, 1, 0.9802), (2, 2, 0.99), (4, 2, 0.9849), (5, 2, 0.9849), (1, 3, 0.9838), (2, 3, 0.9731), (4, 3, 0.9878), (5, 3, 0.9881), (2, 4, 0.9754), (4, 4, 0.9849), (5, 4, 0.9896)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.02 | 0.38 | 0.000 | 0.9988 | 0/7 |
| 1 | 1.62 | 0.35 | 0.000 | 0.9985 | 0/7 |
| 2 | 1.95 | 0.26 | 0.000 | 0.9990 | 0/7 |
| 3 | 2.77 | 1.35 | 0.000 | 0.9955 | 0/7 |
| 4 | 2.32 | 1.02 | 0.000 | 0.9969 | 0/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.38 | 0.09 | 4.0 |
| 1 | 0.35 | 0.12 | 2.9 |
| 2 | 0.26 | 0.08 | 3.2 |
| 3 | 1.35 | 0.11 | 12.5 |
| 4 | 1.02 | 0.11 | 9.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 2.3 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.6 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim8 | 0.6 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim6 | 2.6 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim4 | 2.3 | inf | 0/7 | n/a | n/a | n/a |
| 0 | qat8 | 2.3 | inf | 1/7 | n/a | n/a | n/a |
| 1 | fp32 | 2.9 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.3 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim8 | 0.6 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim6 | 3.2 | inf | 1/7 | n/a | n/a | n/a |
| 1 | sim4 | 17.5 | inf | 1/7 | n/a | n/a | n/a |
| 1 | qat8 | 2.6 | inf | 1/7 | n/a | n/a | n/a |
| 2 | fp32 | 1.9 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.3 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim8 | 0.3 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim6 | 12.9 | inf | 1/7 | n/a | n/a | n/a |
| 2 | sim4 | 11.0 | inf | 1/7 | n/a | n/a | n/a |
| 2 | qat8 | 1.6 | inf | 1/7 | n/a | n/a | n/a |
| 3 | fp32 | 2.6 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.2 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim8 | 1.3 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim6 | 1.3 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim4 | 12.3 | inf | 1/7 | n/a | n/a | n/a |
| 3 | qat8 | 3.2 | inf | 1/7 | n/a | n/a | n/a |
| 4 | fp32 | 2.6 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 9.4 | inf | 1/7 | n/a | n/a | n/a |
| 4 | sim8 | 0.6 | inf | 0/7 | n/a | n/a | n/a |
| 4 | sim6 | 10.0 | inf | 0/7 | n/a | n/a | n/a |
| 4 | sim4 | 12.6 | inf | 1/7 | n/a | n/a | n/a |
| 4 | qat8 | 2.9 | inf | 1/7 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-101 frontier](sub-101_frontier.png)

## sub-103

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 22/35 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/35 [(2, 0, 0.9865), (6, 0, 0.9815), (2, 1, 0.9808), (6, 1, 0.9807), (6, 2, 0.9778), (2, 3, 0.9848), (6, 3, 0.9844), (2, 4, 0.982), (6, 4, 0.9885)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.78 | 0.42 | 0.000 | 0.9985 | 0/15 |
| 1 | 2.97 | 0.86 | 0.000 | 0.9968 | 0/15 |
| 2 | 2.54 | 0.66 | 0.000 | 0.9976 | 0/15 |
| 3 | 3.04 | 0.61 | 0.000 | 0.9976 | 0/15 |
| 4 | 2.57 | 0.83 | 0.000 | 0.9973 | 0/15 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.42 | 0.15 | 2.9 |
| 1 | 0.86 | 0.09 | 9.6 |
| 2 | 0.66 | 0.16 | 4.2 |
| 3 | 0.61 | 0.09 | 6.9 |
| 4 | 0.83 | 0.09 | 9.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.5 | inf | 0/15 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.2 | inf | 1/15 | n/a | n/a | n/a |
| 0 | sim8 | 1.1 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim6 | 0.0 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim4 | 9.4 | inf | 0/15 | n/a | n/a | n/a |
| 0 | qat8 | 2.4 | inf | 0/15 | n/a | n/a | n/a |
| 1 | fp32 | 2.1 | inf | 0/15 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.1 | inf | 0/15 | n/a | n/a | n/a |
| 1 | sim8 | 0.3 | inf | 0/15 | n/a | n/a | n/a |
| 1 | sim6 | 9.9 | inf | 1/15 | n/a | n/a | n/a |
| 1 | sim4 | 18.5 | inf | 1/15 | n/a | n/a | n/a |
| 1 | qat8 | 1.9 | inf | 0/15 | n/a | n/a | n/a |
| 2 | fp32 | 3.8 | inf | 0/15 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.4 | inf | 1/15 | n/a | n/a | n/a |
| 2 | sim8 | 7.5 | inf | 0/15 | n/a | n/a | n/a |
| 2 | sim6 | 4.6 | inf | 0/15 | n/a | n/a | n/a |
| 2 | sim4 | 14.7 | inf | 1/15 | n/a | n/a | n/a |
| 2 | qat8 | 3.2 | inf | 0/15 | n/a | n/a | n/a |
| 3 | fp32 | 2.1 | inf | 0/15 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 8.6 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim8 | 9.9 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim6 | 13.7 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim4 | 17.9 | inf | 1/15 | n/a | n/a | n/a |
| 3 | qat8 | 2.1 | inf | 0/15 | n/a | n/a | n/a |
| 4 | fp32 | 2.1 | inf | 0/15 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.8 | inf | 0/15 | n/a | n/a | n/a |
| 4 | sim8 | 1.1 | inf | 0/15 | n/a | n/a | n/a |
| 4 | sim6 | 5.4 | inf | 0/15 | n/a | n/a | n/a |
| 4 | sim4 | 15.0 | inf | 0/15 | n/a | n/a | n/a |
| 4 | qat8 | 2.4 | inf | 0/15 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-103 frontier](sub-103_frontier.png)

## sub-109

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 12/15 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9912 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9871 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9840 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9867 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9885 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/15 [(2, 0, 0.9773), (2, 1, 0.9647), (2, 2, 0.9375), (2, 3, 0.968), (2, 4, 0.9635)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.06 | 1.71 | 0.000 | 0.9949 | 0/37 |
| 1 | 5.83 | 3.92 | 0.000 | 0.9884 | 0/37 |
| 2 | 7.02 | 5.59 | 0.000 | 0.9813 | 0/37 |
| 3 | 5.84 | 4.33 | 0.015 | 0.9879 | 2/37 |
| 4 | 5.12 | 3.84 | 0.000 | 0.9878 | 0/37 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.71 | 0.50 | 3.4 |
| 1 | 3.92 | 0.79 | 5.0 |
| 2 | 5.59 | 0.74 | 7.5 |
| 3 | 4.33 | 0.71 | 6.1 |
| 4 | 3.84 | 0.67 | 5.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.0 | inf | 0/37 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.4 | inf | 0/37 | n/a | n/a | n/a |
| 0 | sim8 | 6.9 | inf | 0/37 | n/a | n/a | n/a |
| 0 | sim6 | 17.0 | inf | 0/37 | n/a | n/a | n/a |
| 0 | sim4 | 14.9 | inf | 0/37 | n/a | n/a | n/a |
| 0 | qat8 | 14.5 | inf | 0/37 | n/a | n/a | n/a |
| 1 | fp32 | 18.9 | inf | 1/37 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 14.3 | inf | 0/37 | n/a | n/a | n/a |
| 1 | sim8 | 6.9 | inf | 1/37 | n/a | n/a | n/a |
| 1 | sim6 | 13.7 | inf | 0/37 | n/a | n/a | n/a |
| 1 | sim4 | 10.1 | inf | 0/37 | n/a | n/a | n/a |
| 1 | qat8 | 20.0 | inf | 0/37 | n/a | n/a | n/a |
| 2 | fp32 | 17.9 | inf | 0/37 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 12.6 | inf | 0/37 | n/a | n/a | n/a |
| 2 | sim8 | 18.5 | inf | 0/37 | n/a | n/a | n/a |
| 2 | sim6 | 12.6 | inf | 0/37 | n/a | n/a | n/a |
| 2 | sim4 | 1.7 | inf | 0/37 | n/a | n/a | n/a |
| 2 | qat8 | 20.0 | inf | 0/37 | n/a | n/a | n/a |
| 3 | fp32 | 17.0 | inf | 1/37 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.3 | inf | 0/37 | n/a | n/a | n/a |
| 3 | sim8 | 8.2 | inf | 0/37 | n/a | n/a | n/a |
| 3 | sim6 | 16.8 | inf | 0/37 | n/a | n/a | n/a |
| 3 | sim4 | 9.3 | inf | 2/37 | n/a | n/a | n/a |
| 3 | qat8 | 20.8 | inf | 0/37 | n/a | n/a | n/a |
| 4 | fp32 | 16.0 | inf | 2/37 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.6 | inf | 0/37 | n/a | n/a | n/a |
| 4 | sim8 | 7.6 | inf | 1/37 | n/a | n/a | n/a |
| 4 | sim6 | 20.4 | inf | 0/37 | n/a | n/a | n/a |
| 4 | sim4 | 15.1 | inf | 0/37 | n/a | n/a | n/a |
| 4 | qat8 | 28.4 | inf | 2/37 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-109 frontier](sub-109_frontier.png)

## sub-112

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9961 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 6/20 [(3, 0, 0.9864), (3, 1, 0.9896), (3, 2, 0.9844), (3, 3, 0.9842), (2, 4, 1.0), (3, 4, 0.9844)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.89 | 0.37 | 0.318 | 0.9989 | 4/7 |
| 1 | 1.89 | 0.55 | 0.255 | 0.9984 | 4/7 |
| 2 | 2.92 | 0.54 | 0.270 | 0.9983 | 5/7 |
| 3 | 1.84 | 0.43 | 0.333 | 0.9984 | 4/7 |
| 4 | 3.13 | 0.78 | 0.298 | 0.9978 | 5/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.37 | 0.27 | 1.4 |
| 1 | 0.55 | 0.18 | 3.1 |
| 2 | 0.54 | 0.27 | 2.0 |
| 3 | 0.43 | 0.28 | 1.5 |
| 4 | 0.78 | 0.30 | 2.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.5 | 36.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.5 | inf | 0/7 | inf | n/a | n/a |
| 0 | sim8 | 5.8 | inf | 1/7 | inf | n/a | n/a |
| 0 | sim6 | 15.8 | inf | 0/7 | inf | n/a | n/a |
| 0 | sim4 | 18.4 | inf | 2/7 | inf | n/a | n/a |
| 0 | qat8 | 6.1 | 36.0 | 5/7 | -0.2 | 11.5 | -0.4 |
| 1 | fp32 | 4.3 | 35.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 2.9 | inf | 0/7 | inf | n/a | n/a |
| 1 | sim8 | 1.4 | 77.0 | 4/7 | 40.8 | 9.5 | n/a |
| 1 | sim6 | 21.6 | inf | 1/7 | inf | n/a | n/a |
| 1 | sim4 | 9.0 | inf | 1/7 | inf | n/a | n/a |
| 1 | qat8 | 4.0 | 36.0 | 6/7 | 0.9 | 11.8 | 3.4 |
| 2 | fp32 | 6.5 | 33.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.4 | inf | 0/7 | inf | n/a | n/a |
| 2 | sim8 | 6.8 | 77.0 | 4/7 | 44.1 | 12.4 | n/a |
| 2 | sim6 | 16.2 | inf | 0/7 | inf | n/a | n/a |
| 2 | sim4 | 10.8 | inf | 1/7 | inf | n/a | n/a |
| 2 | qat8 | 6.5 | 34.0 | 6/7 | 1.0 | 12.0 | 3.4 |
| 3 | fp32 | 6.8 | 37.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.4 | inf | 0/7 | inf | n/a | n/a |
| 3 | sim8 | 3.2 | inf | 3/7 | inf | n/a | n/a |
| 3 | sim6 | 20.9 | inf | 2/7 | inf | n/a | n/a |
| 3 | sim4 | 19.1 | inf | 2/7 | inf | n/a | n/a |
| 3 | qat8 | 6.5 | 35.0 | 6/7 | -2.2 | 11.6 | -1.4 |
| 4 | fp32 | 7.2 | 34.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.0 | inf | 0/7 | inf | n/a | n/a |
| 4 | sim8 | 5.0 | inf | 3/7 | inf | n/a | n/a |
| 4 | sim6 | 12.6 | inf | 0/7 | inf | n/a | n/a |
| 4 | sim4 | 15.1 | inf | 1/7 | inf | n/a | n/a |
| 4 | qat8 | 9.7 | 34.0 | 6/7 | 1.4 | 14.8 | 2.5 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.7', '-3.0', '1.3', '-0.3', '9.6', '1.2', '5.0', '6.7', '3.0', '1.3', '4.3', '2.7', '-1.2', '-2.8', '-4.1', '-2.2', '1.6', '0.1', '-1.2', '2.7']
95% band: (-3.570652173913045, 8.191666666666663)

![sub-112 frontier](sub-112_frontier.png)

## sub-113

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 16/25 jobs; ONNX FP32 export max |logit diff| 8.11e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9833 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9849 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9768 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9707 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9800 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 10/25 [(3, 0, 0.9805), (4, 0, 0.9529), (4, 1, 0.9491), (1, 2, 0.9821), (3, 2, 0.9841), (4, 2, 0.9301), (3, 3, 0.9896), (4, 3, 0.8891), (1, 4, 0.9729), (4, 4, 0.9521)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 7.10 | 4.09 | 0.000 | 0.9915 | 0/10 |
| 1 | 6.69 | 3.81 | 0.000 | 0.9920 | 0/10 |
| 2 | 10.18 | 6.08 | 0.100 | 0.9874 | 1/10 |
| 3 | 13.13 | 10.56 | 0.000 | 0.9778 | 0/10 |
| 4 | 9.16 | 6.21 | 0.000 | 0.9876 | 0/10 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 4.09 | 1.06 | 3.9 |
| 1 | 3.81 | 0.78 | 4.9 |
| 2 | 6.08 | 1.08 | 5.6 |
| 3 | 10.56 | 1.28 | 8.2 |
| 4 | 6.21 | 1.01 | 6.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 25.5 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 6.0 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim8 | 20.2 | inf | 1/11 | n/a | n/a | n/a |
| 0 | sim6 | 89.2 | 14.0 | 8/11 | n/a | n/a | n/a |
| 0 | sim4 | 71.1 | inf | 5/11 | n/a | n/a | n/a |
| 0 | qat8 | 14.6 | inf | 0/11 | n/a | n/a | n/a |
| 1 | fp32 | 18.7 | inf | 2/11 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 40.8 | inf | 5/11 | n/a | n/a | n/a |
| 1 | sim8 | 37.8 | inf | 3/11 | n/a | n/a | n/a |
| 1 | sim6 | 62.0 | 48.5 | 7/11 | n/a | n/a | n/a |
| 1 | sim4 | 18.9 | inf | 2/11 | n/a | n/a | n/a |
| 1 | qat8 | 7.1 | inf | 0/11 | n/a | n/a | n/a |
| 2 | fp32 | 26.0 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 32.0 | inf | 2/11 | n/a | n/a | n/a |
| 2 | sim8 | 66.0 | inf | 5/11 | n/a | n/a | n/a |
| 2 | sim6 | 76.1 | 16.5 | 7/11 | n/a | n/a | n/a |
| 2 | sim4 | 67.3 | inf | 5/11 | n/a | n/a | n/a |
| 2 | qat8 | 23.7 | inf | 0/11 | n/a | n/a | n/a |
| 3 | fp32 | 30.7 | inf | 2/11 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 45.9 | inf | 6/11 | n/a | n/a | n/a |
| 3 | sim8 | 39.3 | inf | 5/11 | n/a | n/a | n/a |
| 3 | sim6 | 82.7 | 22.0 | 7/11 | n/a | n/a | n/a |
| 3 | sim4 | 77.9 | 42.0 | 6/11 | n/a | n/a | n/a |
| 3 | qat8 | 27.7 | inf | 1/11 | n/a | n/a | n/a |
| 4 | fp32 | 24.2 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 55.2 | inf | 2/11 | n/a | n/a | n/a |
| 4 | sim8 | 23.4 | inf | 2/11 | n/a | n/a | n/a |
| 4 | sim6 | 66.5 | inf | 4/11 | n/a | n/a | n/a |
| 4 | sim4 | 17.6 | inf | 3/11 | n/a | n/a | n/a |
| 4 | qat8 | 17.9 | inf | 1/11 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-113 frontier](sub-113_frontier.png)

## sub-114

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 12/20 jobs; ONNX FP32 export max |logit diff| 6.56e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9871 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9973 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9893 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/20 [(2, 0, 0.9745), (1, 1, 1.0), (1, 2, 1.0), (2, 3, 0.9885), (2, 4, 0.9753)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.58 | 2.08 | 0.000 | 0.9958 | 0/4 |
| 1 | 1.19 | 0.53 | 0.000 | 0.9990 | 0/4 |
| 2 | 1.96 | 0.45 | 0.000 | 0.9992 | 0/4 |
| 3 | 2.42 | 0.56 | 0.000 | 0.9988 | 0/4 |
| 4 | 4.64 | 1.88 | 0.000 | 0.9966 | 0/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.08 | 0.44 | 4.7 |
| 1 | 0.53 | 0.12 | 4.6 |
| 2 | 0.45 | 0.11 | 4.2 |
| 3 | 0.56 | 0.14 | 3.9 |
| 4 | 1.88 | 0.38 | 4.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.5 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.5 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 9.3 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim6 | 14.3 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 12.5 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 13.5 | inf | 0/4 | n/a | n/a | n/a |
| 1 | fp32 | 2.8 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.8 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim8 | 8.2 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim6 | 10.1 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim4 | 8.5 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 2.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | fp32 | 2.6 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim8 | 1.8 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim6 | 0.8 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 8.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 2.8 | inf | 0/4 | n/a | n/a | n/a |
| 3 | fp32 | 3.4 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 9.3 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim8 | 2.4 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim6 | 4.6 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim4 | 10.9 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 1.6 | inf | 0/4 | n/a | n/a | n/a |
| 4 | fp32 | 9.1 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.0 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim8 | 4.6 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim6 | 12.9 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim4 | 0.2 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 7.4 | inf | 0/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-114 frontier](sub-114_frontier.png)

## sub-115

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 16/30 jobs; ONNX FP32 export max |logit diff| 1.31e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/30 [(2, 0, 0.9894)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.60 | 0.76 | 0.429 | 0.9984 | 6/7 |
| 1 | 2.12 | 0.44 | 0.470 | 0.9990 | 6/7 |
| 2 | 2.36 | 0.59 | 0.490 | 0.9987 | 5/7 |
| 3 | 2.33 | 0.51 | 0.497 | 0.9989 | 6/7 |
| 4 | 2.16 | 0.53 | 0.427 | 0.9989 | 7/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.76 | 0.28 | 2.7 |
| 1 | 0.44 | 0.16 | 2.7 |
| 2 | 0.59 | 0.18 | 3.3 |
| 3 | 0.51 | 0.20 | 2.5 |
| 4 | 0.53 | 0.20 | 2.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.7 | 29.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.5 | inf | 3/7 | inf | n/a | n/a |
| 0 | sim8 | 5.7 | 32.0 | 6/7 | 1.7 | 10.7 | 1.2 |
| 0 | sim6 | 9.7 | 45.0 | 6/7 | 17.5 | 18.9 | n/a |
| 0 | sim4 | 9.6 | inf | 2/7 | inf | n/a | n/a |
| 0 | qat8 | 8.5 | 31.0 | 6/7 | 3.8 | 15.5 | 4.8 |
| 1 | fp32 | 3.9 | 30.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.3 | inf | 1/7 | inf | n/a | n/a |
| 1 | sim8 | 0.7 | inf | 3/7 | 82.6 | 5.3 | n/a |
| 1 | sim6 | 9.7 | 34.0 | 6/7 | 26.2 | 56.7 | 10.9 |
| 1 | sim4 | 6.8 | inf | 2/7 | inf | n/a | n/a |
| 1 | qat8 | 7.9 | 29.0 | 7/7 | 2.5 | 21.0 | 2.9 |
| 2 | fp32 | 4.2 | 32.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 3.2 | 31.0 | 6/7 | -1.9 | 10.2 | -1.2 |
| 2 | sim8 | 9.0 | 30.0 | 6/7 | 6.7 | 27.4 | 3.5 |
| 2 | sim6 | 1.6 | inf | 1/7 | inf | n/a | n/a |
| 2 | sim4 | 5.9 | inf | 1/7 | inf | n/a | n/a |
| 2 | qat8 | 8.5 | 32.0 | 6/7 | 3.9 | 19.7 | 4.2 |
| 3 | fp32 | 4.8 | 32.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.1 | inf | 0/7 | inf | n/a | n/a |
| 3 | sim8 | 0.3 | inf | 0/7 | inf | n/a | n/a |
| 3 | sim6 | 1.4 | inf | 0/7 | inf | n/a | n/a |
| 3 | sim4 | 9.1 | 80.0 | 4/7 | inf | n/a | n/a |
| 3 | qat8 | 5.5 | 33.0 | 7/7 | 1.7 | 13.5 | 1.3 |
| 4 | fp32 | 4.8 | 35.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.8 | 32.0 | 6/7 | -0.7 | 16.6 | -0.4 |
| 4 | sim8 | 9.8 | 31.0 | 6/7 | 1.9 | 23.8 | 1.5 |
| 4 | sim6 | 7.8 | 72.0 | 5/7 | 84.4 | 20.7 | n/a |
| 4 | sim4 | 0.6 | inf | 0/7 | inf | n/a | n/a |
| 4 | qat8 | 6.9 | 35.0 | 7/7 | 1.9 | 15.8 | 2.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-0.8', '-0.1', '-0.1', '2.9', '1.6', '2.4', '2.8', '6.1', '-1.0', '-2.2', '0.5', '3.7', '-1.4', '-2.6', '-0.7', '3.0', '-4.4', '-5.6', '-3.7', '-3.0']
95% band: (-5.02857142857143, 4.9499999999999975)

![sub-115 frontier](sub-115_frontier.png)

## sub-116

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 30/35 jobs; ONNX FP32 export max |logit diff| 6.68e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9916 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9913 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9926 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9932 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9926 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 11/35 [(0, 0, 0.9792), (2, 0, 0.9838), (0, 1, 0.9842), (2, 1, 0.9838), (4, 1, 0.9894), (5, 1, 0.989), (2, 2, 0.983), (5, 2, 0.9896), (2, 3, 0.9866), (4, 3, 0.9895), (2, 4, 0.9833)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.78 | 2.70 | 0.742 | 0.9941 | 7/7 |
| 1 | 3.85 | 2.49 | 0.733 | 0.9945 | 6/7 |
| 2 | 3.32 | 1.88 | 0.817 | 0.9960 | 7/7 |
| 3 | 3.03 | 1.42 | 0.755 | 0.9969 | 6/7 |
| 4 | 3.40 | 2.00 | 0.774 | 0.9957 | 7/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.70 | 0.55 | 4.9 |
| 1 | 2.49 | 0.57 | 4.4 |
| 2 | 1.88 | 0.39 | 4.8 |
| 3 | 1.42 | 0.40 | 3.5 |
| 4 | 2.00 | 0.47 | 4.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 13.2 | 14.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.0 | 23.0 | 5/7 | 5.0 | 4.0 | n/a |
| 0 | sim8 | 7.7 | 23.0 | 5/7 | 5.3 | 8.3 | 5.5 |
| 0 | sim6 | 12.7 | 62.0 | 5/7 | 47.8 | 11.7 | n/a |
| 0 | sim4 | 10.8 | inf | 0/7 | inf | n/a | n/a |
| 0 | qat8 | 12.5 | 14.0 | 7/7 | -0.4 | 11.2 | -0.7 |
| 1 | fp32 | 13.7 | 17.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.9 | 59.0 | 4/7 | 14.0 | 4.0 | n/a |
| 1 | sim8 | 3.8 | 20.0 | 6/7 | -1.0 | 4.0 | -3.2 |
| 1 | sim6 | 12.7 | 61.0 | 5/7 | 43.7 | 11.4 | n/a |
| 1 | sim4 | 14.9 | inf | 3/7 | inf | n/a | n/a |
| 1 | qat8 | 11.5 | 15.0 | 6/7 | -2.9 | 10.1 | -3.1 |
| 2 | fp32 | 9.4 | 14.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.7 | 81.0 | 4/7 | 46.0 | 4.0 | n/a |
| 2 | sim8 | 4.1 | 21.0 | 6/7 | 5.9 | 5.8 | n/a |
| 2 | sim6 | 12.5 | 63.0 | 5/7 | 51.7 | 17.3 | n/a |
| 2 | sim4 | 10.6 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 10.8 | 13.0 | 6/7 | -0.3 | 13.4 | -0.6 |
| 3 | fp32 | 9.6 | 14.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.8 | 32.0 | 6/7 | 16.0 | 5.6 | n/a |
| 3 | sim8 | 9.9 | 19.0 | 6/7 | 5.3 | 12.7 | 8.2 |
| 3 | sim6 | 16.8 | 59.0 | 5/7 | 52.5 | 27.0 | n/a |
| 3 | sim4 | 15.4 | inf | 1/7 | inf | n/a | n/a |
| 3 | qat8 | 9.6 | 16.0 | 6/7 | 2.0 | 12.0 | 3.8 |
| 4 | fp32 | 11.3 | 14.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.4 | 29.0 | 6/7 | 10.0 | 4.0 | n/a |
| 4 | sim8 | 5.5 | 16.0 | 6/7 | -1.4 | 7.2 | -2.9 |
| 4 | sim6 | 13.9 | 60.0 | 5/7 | 47.8 | 15.7 | n/a |
| 4 | sim4 | 17.3 | inf | 1/7 | inf | n/a | n/a |
| 4 | qat8 | 8.7 | 14.0 | 6/7 | -1.5 | 9.1 | -2.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['4.0', '-2.0', '-2.1', '-1.1', '-3.3', '-5.1', '-5.3', '-4.4', '3.3', '9.0', '0.2', '2.7', '3.1', '8.8', '-0.1', '2.3', '1.6', '7.4', '-1.0', '-1.0']
95% band: (-5.213173491379311, 8.905)

![sub-116 frontier](sub-116_frontier.png)

## sub-117

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 16/20 jobs; ONNX FP32 export max |logit diff| 5.25e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 2/20 [(0, 0, 0.9889), (0, 1, 0.9889)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.95 | 1.99 | 0.119 | 0.9960 | 2/11 |
| 1 | 2.48 | 1.48 | 0.000 | 0.9972 | 0/11 |
| 2 | 1.90 | 1.03 | 0.036 | 0.9979 | 1/11 |
| 3 | 2.68 | 1.56 | 0.000 | 0.9969 | 0/11 |
| 4 | 2.13 | 1.22 | 0.000 | 0.9976 | 0/11 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.99 | 0.36 | 5.5 |
| 1 | 1.48 | 0.28 | 5.3 |
| 2 | 1.03 | 0.31 | 3.3 |
| 3 | 1.56 | 0.39 | 4.1 |
| 4 | 1.22 | 0.29 | 4.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.7 | inf | 3/11 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.9 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim8 | 7.7 | inf | 1/11 | n/a | n/a | n/a |
| 0 | sim6 | 10.5 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim4 | 8.5 | inf | 0/11 | n/a | n/a | n/a |
| 0 | qat8 | 8.5 | inf | 3/11 | n/a | n/a | n/a |
| 1 | fp32 | 6.7 | inf | 2/11 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.9 | inf | 2/11 | n/a | n/a | n/a |
| 1 | sim8 | 3.6 | inf | 3/11 | n/a | n/a | n/a |
| 1 | sim6 | 9.0 | inf | 1/11 | n/a | n/a | n/a |
| 1 | sim4 | 13.1 | inf | 1/11 | n/a | n/a | n/a |
| 1 | qat8 | 6.2 | inf | 2/11 | n/a | n/a | n/a |
| 2 | fp32 | 7.4 | inf | 3/11 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.3 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim8 | 2.3 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim6 | 9.0 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim4 | 15.2 | inf | 0/11 | n/a | n/a | n/a |
| 2 | qat8 | 7.2 | inf | 3/11 | n/a | n/a | n/a |
| 3 | fp32 | 9.2 | inf | 2/11 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.0 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim8 | 4.1 | inf | 1/11 | n/a | n/a | n/a |
| 3 | sim6 | 6.4 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim4 | 14.6 | inf | 0/11 | n/a | n/a | n/a |
| 3 | qat8 | 7.4 | inf | 2/11 | n/a | n/a | n/a |
| 4 | fp32 | 6.9 | inf | 3/11 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 10.0 | inf | 2/11 | n/a | n/a | n/a |
| 4 | sim8 | 3.9 | inf | 1/11 | n/a | n/a | n/a |
| 4 | sim6 | 9.2 | inf | 1/11 | n/a | n/a | n/a |
| 4 | sim4 | 14.1 | inf | 0/11 | n/a | n/a | n/a |
| 4 | qat8 | 5.9 | inf | 2/11 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-117 frontier](sub-117_frontier.png)

## sub-119

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 19/20 jobs; ONNX FP32 export max |logit diff| 5.96e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/20

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.01 | 0.84 | 0.371 | 0.9982 | 6/14 |
| 1 | 2.82 | 1.02 | 0.451 | 0.9978 | 8/14 |
| 2 | 2.24 | 0.94 | 0.505 | 0.9979 | 9/14 |
| 3 | 2.00 | 0.69 | 0.409 | 0.9985 | 7/14 |
| 4 | 2.26 | 0.89 | 0.339 | 0.9981 | 6/14 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.84 | 0.18 | 4.8 |
| 1 | 1.02 | 0.26 | 3.9 |
| 2 | 0.94 | 0.22 | 4.2 |
| 3 | 0.69 | 0.19 | 3.6 |
| 4 | 0.89 | 0.21 | 4.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.2 | 15.5 | 10/14 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.7 | inf | 0/14 | inf | n/a | n/a |
| 0 | sim8 | 5.0 | inf | 0/14 | inf | n/a | n/a |
| 0 | sim6 | 8.1 | inf | 0/14 | inf | n/a | n/a |
| 0 | sim4 | 10.6 | inf | 0/14 | inf | n/a | n/a |
| 0 | qat8 | 3.1 | 16.5 | 10/14 | 0.4 | 10.8 | 0.7 |
| 1 | fp32 | 6.3 | 13.5 | 10/14 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.9 | inf | 0/14 | inf | n/a | n/a |
| 1 | sim8 | 2.3 | inf | 0/14 | inf | n/a | n/a |
| 1 | sim6 | 3.8 | inf | 0/14 | inf | n/a | n/a |
| 1 | sim4 | 9.7 | inf | 0/14 | inf | n/a | n/a |
| 1 | qat8 | 5.3 | 3.0 | 11/14 | -10.8 | 11.0 | -2.4 |
| 2 | fp32 | 5.4 | 1.5 | 12/14 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.7 | inf | 0/14 | inf | n/a | n/a |
| 2 | sim8 | 0.0 | inf | 0/14 | inf | n/a | n/a |
| 2 | sim6 | 1.5 | inf | 0/14 | inf | n/a | n/a |
| 2 | sim4 | 10.2 | inf | 0/14 | inf | n/a | n/a |
| 2 | qat8 | 5.4 | 3.0 | 12/14 | 1.5 | 12.0 | 2.0 |
| 3 | fp32 | 4.6 | 33.5 | 9/14 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.2 | inf | 0/14 | inf | n/a | n/a |
| 3 | sim8 | 0.3 | inf | 0/14 | inf | n/a | n/a |
| 3 | sim6 | 1.8 | inf | 0/14 | inf | n/a | n/a |
| 3 | sim4 | 7.6 | inf | 0/14 | inf | n/a | n/a |
| 3 | qat8 | 3.7 | 34.5 | 8/14 | -1.8 | 10.5 | -0.6 |
| 4 | fp32 | 5.1 | 3.0 | 10/14 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 10.8 | inf | 0/14 | inf | n/a | n/a |
| 4 | sim8 | 1.9 | inf | 0/14 | inf | n/a | n/a |
| 4 | sim6 | 9.6 | inf | 0/14 | inf | n/a | n/a |
| 4 | sim4 | 12.3 | inf | 0/14 | inf | n/a | n/a |
| 4 | qat8 | 5.6 | 4.5 | 10/14 | 11.0 | 14.0 | 0.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-0.6', '8.0', '18.8', '-1.1', '1.1', '-12.8', '14.5', '-11.6', '13.5', '5.6', '29.5', '1.3', '-18.2', '-27.9', '-14.2', '-24.0', '12.1', '2.2', '7.5', '28.8']
95% band: (-26.04166666666666, 29.161184210526315)

![sub-119 frontier](sub-119_frontier.png)

## sub-120

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 12/15 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9840 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9860 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9830 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9960 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 6/15 [(0, 0, 0.9878), (1, 0, 0.9543), (0, 1, 0.9867), (1, 1, 0.9651), (0, 2, 0.9895), (1, 2, 0.946)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.79 | 2.80 | 0.000 | 0.9908 | 0/10 |
| 1 | 7.19 | 0.40 | 0.000 | 0.9987 | 0/10 |
| 2 | 9.99 | 5.59 | 0.000 | 0.9828 | 0/10 |
| 3 | 1.60 | 0.00 | 0.000 | 1.0000 | 0/10 |
| 4 | 3.60 | 0.80 | 0.000 | 0.9974 | 0/10 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.80 | 1.60 | 1.7 |
| 1 | 0.40 | 0.00 | n/a |
| 2 | 5.59 | 1.60 | 3.5 |
| 3 | 0.00 | 0.00 | n/a |
| 4 | 0.80 | 0.00 | n/a |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 38.4 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim8 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim6 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim4 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | qat8 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 1 | fp32 | 0.0 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim8 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim6 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim4 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 1 | qat8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 2 | fp32 | 38.4 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 2 | sim8 | 28.8 | inf | 0/10 | n/a | n/a | n/a |
| 2 | sim6 | 28.8 | inf | 0/10 | n/a | n/a | n/a |
| 2 | sim4 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 2 | qat8 | 28.8 | inf | 0/10 | n/a | n/a | n/a |
| 3 | fp32 | 0.0 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim6 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim4 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 3 | qat8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | fp32 | 0.0 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim6 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim4 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 4 | qat8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-120 frontier](sub-120_frontier.png)

## sub-121

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 14/20 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9926 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/20 [(3, 0, 0.987), (3, 1, 0.9881), (3, 2, 0.9884), (3, 3, 0.9858), (3, 4, 0.9893)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.93 | 1.60 | 0.627 | 0.9964 | 3/4 |
| 1 | 3.17 | 1.62 | 0.597 | 0.9963 | 3/4 |
| 2 | 3.02 | 1.61 | 0.617 | 0.9964 | 3/4 |
| 3 | 3.23 | 1.63 | 0.618 | 0.9963 | 3/4 |
| 4 | 2.91 | 1.21 | 0.558 | 0.9973 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.60 | 0.51 | 3.1 |
| 1 | 1.62 | 0.59 | 2.8 |
| 2 | 1.61 | 0.57 | 2.8 |
| 3 | 1.63 | 0.55 | 3.0 |
| 4 | 1.21 | 0.45 | 2.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.3 | 23.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.3 | inf | 2/4 | inf | n/a | n/a |
| 0 | sim8 | 4.9 | inf | 2/4 | 34.0 | 7.0 | n/a |
| 0 | sim6 | 21.5 | 69.0 | 3/4 | 48.0 | 17.1 | n/a |
| 0 | sim4 | 8.6 | inf | 1/4 | inf | n/a | n/a |
| 0 | qat8 | 11.6 | 23.5 | 3/4 | -0.2 | 11.6 | -0.7 |
| 1 | fp32 | 14.1 | 31.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.9 | inf | 1/4 | inf | n/a | n/a |
| 1 | sim8 | 6.9 | 62.0 | 3/4 | 28.7 | 6.7 | n/a |
| 1 | sim6 | 19.4 | 66.5 | 3/4 | 36.9 | 14.8 | n/a |
| 1 | sim4 | 13.7 | inf | 2/4 | inf | n/a | n/a |
| 1 | qat8 | 14.6 | 31.5 | 3/4 | 0.8 | 12.7 | 0.7 |
| 2 | fp32 | 13.7 | 21.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.1 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim8 | 1.6 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim6 | 10.6 | 62.5 | 3/4 | 40.8 | 10.6 | n/a |
| 2 | sim4 | 13.0 | inf | 2/4 | inf | n/a | n/a |
| 2 | qat8 | 14.6 | 21.5 | 3/4 | 1.0 | 13.0 | 2.3 |
| 3 | fp32 | 13.2 | 16.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 2.5 | inf | 2/4 | inf | n/a | n/a |
| 3 | sim8 | 3.7 | 77.5 | 3/4 | 51.9 | 5.1 | n/a |
| 3 | sim6 | 21.5 | 77.0 | 3/4 | 62.7 | 16.3 | n/a |
| 3 | sim4 | 9.7 | inf | 2/4 | inf | n/a | n/a |
| 3 | qat8 | 13.0 | 15.5 | 4/4 | -0.6 | 11.9 | -0.4 |
| 4 | fp32 | 10.9 | 31.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.6 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim8 | 9.0 | 62.0 | 3/4 | 30.5 | 11.0 | n/a |
| 4 | sim6 | 13.7 | 63.5 | 3/4 | 33.7 | 14.4 | n/a |
| 4 | sim4 | 9.0 | inf | 2/4 | inf | n/a | n/a |
| 4 | qat8 | 11.3 | 24.5 | 3/4 | -4.1 | 13.0 | -0.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['8.4', '-1.3', '-5.4', '4.2', '-8.0', '-10.1', '-15.3', '-7.7', '2.1', '10.2', '-5.2', '3.4', '7.2', '15.4', '5.4', '9.5', '-6.3', '1.6', '-7.4', '-9.7']
95% band: (-12.856908831908832, 12.96388888888888)

![sub-121 frontier](sub-121_frontier.png)

## sub-122

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 12/20 jobs; ONNX FP32 export max |logit diff| 7.03e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9759 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9774 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9759 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9776 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9786 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/20 [(0, 0, 0.9268), (0, 1, 0.9283), (0, 2, 0.9279), (0, 3, 0.928), (0, 4, 0.9296)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 10.59 | 8.63 | 0.000 | 0.9816 | 0/4 |
| 1 | 10.55 | 8.63 | 0.000 | 0.9816 | 0/4 |
| 2 | 10.83 | 8.67 | 0.000 | 0.9815 | 0/4 |
| 3 | 9.75 | 8.63 | 0.000 | 0.9816 | 0/4 |
| 4 | 9.53 | 8.32 | 0.000 | 0.9823 | 0/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 8.63 | 0.59 | 14.7 |
| 1 | 8.63 | 0.45 | 19.1 |
| 2 | 8.67 | 0.66 | 13.1 |
| 3 | 8.63 | 0.38 | 23.0 |
| 4 | 8.32 | 0.41 | 20.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 14.1 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.3 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 13.0 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim6 | 5.8 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 0.0 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 12.6 | inf | 0/4 | n/a | n/a | n/a |
| 1 | fp32 | 10.8 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.0 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim8 | 11.9 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim6 | 0.4 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim4 | 0.4 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 2 | fp32 | 15.9 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.3 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim8 | 14.1 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim6 | 7.9 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 5.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 8.3 | inf | 0/4 | n/a | n/a | n/a |
| 3 | fp32 | 9.0 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 14.4 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim8 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim6 | 6.9 | inf | 1/4 | n/a | n/a | n/a |
| 3 | sim4 | 3.6 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 7.6 | inf | 0/4 | n/a | n/a | n/a |
| 4 | fp32 | 9.7 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.2 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim8 | 12.6 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim6 | 1.8 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim4 | 0.0 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 7.9 | inf | 0/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-122 frontier](sub-122_frontier.png)

## Pooled across patients (pre-registered: median over seeds per patient, then over patients)

- FP32 seed-pair null: n = 1060 ordered pairs, 95% band (-14.21, 16.5)
- int8: pooled excess latency inf s over 53 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 265, censored 96, undefined 124
- sim8: pooled excess latency 27.93 s over 53 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 265, censored 55, undefined 124
- sim6: pooled excess latency inf s over 53 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 265, censored 108, undefined 124
- sim4: pooled excess latency inf s over 53 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 265, censored 137, undefined 124
- qat8: pooled excess latency 0.49 s over 53 patient(s) [inside the null band, below the 2 s floor]; patient-seed values 265, censored 7, undefined 124

**Stage 0 kill rule** (stop if INT8, sim6 and sim4 are each inside the band or below 2 s): CONTINUE
