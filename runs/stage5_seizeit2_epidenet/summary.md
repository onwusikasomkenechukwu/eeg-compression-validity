# Stage 0 summary

## sub-001

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 6.68e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 6/20 [(3, 0, 0.9775), (2, 1, 0.9896), (3, 1, 0.9892), (2, 2, 0.9874), (3, 2, 0.9876), (2, 4, 0.9898)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.22 | 2.13 | 0.570 | 0.9971 | 4/4 |
| 1 | 5.03 | 2.19 | 0.537 | 0.9965 | 4/4 |
| 2 | 5.72 | 2.32 | 0.626 | 0.9963 | 4/4 |
| 3 | 4.14 | 1.55 | 0.540 | 0.9978 | 4/4 |
| 4 | 4.79 | 1.85 | 0.604 | 0.9972 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.13 | 0.27 | 7.8 |
| 1 | 2.19 | 0.35 | 6.3 |
| 2 | 2.32 | 0.29 | 8.0 |
| 3 | 1.55 | 0.22 | 7.2 |
| 4 | 1.85 | 0.36 | 5.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.5 | 10.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.1 | 13.0 | 4/4 | inf | n/a | 5.5 |
| 0 | sim8 | 10.1 | 13.0 | 4/4 | inf | n/a | 6.2 |
| 0 | sim6 | 3.8 | inf | 2/4 | inf | n/a | n/a |
| 0 | sim4 | 11.5 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 6.3 | 11.0 | 4/4 | 0.4 | 11.8 | 1.0 |
| 1 | fp32 | 8.3 | 10.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.3 | 11.5 | 4/4 | 1.0 | 12.0 | 1.6 |
| 1 | sim8 | 7.9 | 11.5 | 4/4 | 0.7 | 11.3 | 0.9 |
| 1 | sim6 | 2.9 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 10.4 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 8.3 | 9.5 | 4/4 | -1.0 | 12.0 | -1.0 |
| 2 | fp32 | 7.0 | 10.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.4 | 11.5 | 4/4 | 2.1 | 13.1 | 2.8 |
| 2 | sim8 | 6.3 | 11.5 | 4/4 | 1.0 | 11.1 | 1.5 |
| 2 | sim6 | 3.8 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim4 | 4.5 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 8.6 | 10.5 | 4/4 | 1.4 | 13.7 | 3.0 |
| 3 | fp32 | 5.2 | 10.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.0 | 12.5 | 4/4 | 2.4 | 11.8 | 9.9 |
| 3 | sim8 | 5.4 | 13.0 | 4/4 | 3.2 | 12.4 | 15.4 |
| 3 | sim6 | 4.3 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim4 | 3.4 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 5.4 | 10.0 | 4/4 | 0.3 | 12.6 | 0.2 |
| 4 | fp32 | 8.6 | 10.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.8 | 11.5 | 3/4 | 0.2 | 10.3 | 0.3 |
| 4 | sim8 | 7.4 | 11.5 | 4/4 | 0.1 | 10.2 | 0.1 |
| 4 | sim6 | 6.8 | inf | 0/4 | inf | n/a | n/a |
| 4 | sim4 | 13.1 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 8.6 | 11.5 | 4/4 | 1.0 | 12.0 | 2.5 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.6', '-0.1', '-0.9', '1.2', '-0.5', '-1.1', '-1.5', '0.1', '0.4', '1.7', '-0.6', '1.4', '2.9', '4.1', '1.6', '2.5', '-0.6', '-0.1', '-1.2', '-1.5']
95% band: (-1.5017241379310344, 3.5511111111111084)

![sub-001 frontier](sub-001_frontier.png)

## sub-002

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 8.58e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9459 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9530 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9544 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9299 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9371 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 13/35 [(1, 0, 0.9828), (4, 0, 0.8109), (1, 1, 0.9838), (4, 1, 0.8363), (6, 1, 0.967), (1, 2, 0.9835), (4, 2, 0.8406), (6, 2, 0.9883), (1, 3, 0.9801), (4, 3, 0.7514), (1, 4, 0.9821), (4, 4, 0.7777), (6, 4, 0.9898)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 48.37 | 45.12 | 0.375 | 0.9727 | 14/15 |
| 1 | 42.40 | 40.86 | 0.399 | 0.9715 | 13/15 |
| 2 | 40.75 | 37.61 | 0.360 | 0.9766 | 12/15 |
| 3 | 62.78 | 61.00 | 0.393 | 0.9629 | 14/15 |
| 4 | 56.30 | 54.17 | 0.351 | 0.9666 | 14/15 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 45.12 | 1.22 | 37.0 |
| 1 | 40.86 | 1.35 | 30.2 |
| 2 | 37.61 | 1.17 | 32.2 |
| 3 | 61.00 | 1.35 | 45.1 |
| 4 | 54.17 | 1.34 | 40.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 29.3 | 41.0 | 14/15 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 27.1 | 44.0 | 13/15 | 1.8 | 9.6 | 5.2 |
| 0 | sim8 | 26.9 | 43.0 | 14/15 | 1.0 | 10.0 | 2.4 |
| 0 | sim6 | 23.5 | inf | 5/15 | inf | n/a | n/a |
| 0 | sim4 | 24.0 | inf | 4/15 | inf | n/a | n/a |
| 0 | qat8 | 27.8 | 45.0 | 12/15 | 3.2 | 11.0 | 7.7 |
| 1 | fp32 | 32.4 | 44.0 | 13/15 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 15.2 | 43.0 | 13/15 | -5.2 | 7.0 | -19.6 |
| 1 | sim8 | 17.4 | 42.0 | 14/15 | -5.3 | 7.3 | -18.4 |
| 1 | sim6 | 23.7 | inf | 7/15 | 15.5 | 7.1 | n/a |
| 1 | sim4 | 17.4 | inf | 2/15 | inf | n/a | n/a |
| 1 | qat8 | 31.2 | 43.0 | 14/15 | -1.8 | 10.9 | -2.4 |
| 2 | fp32 | 28.1 | 43.0 | 12/15 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 12.8 | 44.0 | 12/15 | -4.1 | 5.8 | -13.8 |
| 2 | sim8 | 13.3 | 43.0 | 12/15 | -2.9 | 6.2 | -14.8 |
| 2 | sim6 | 1.0 | inf | 4/15 | inf | n/a | n/a |
| 2 | sim4 | 0.2 | inf | 0/15 | inf | n/a | n/a |
| 2 | qat8 | 30.2 | 43.0 | 12/15 | 4.0 | 20.0 | 2.2 |
| 3 | fp32 | 32.4 | 36.0 | 14/15 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 31.0 | 39.0 | 14/15 | 2.1 | 10.9 | 3.6 |
| 3 | sim8 | 31.7 | 38.0 | 14/15 | 1.5 | 11.1 | 2.4 |
| 3 | sim6 | 24.9 | 46.0 | 13/15 | 7.1 | 7.3 | n/a |
| 3 | sim4 | 17.7 | inf | 3/15 | inf | n/a | n/a |
| 3 | qat8 | 31.2 | 43.0 | 12/15 | 6.6 | 10.6 | 10.4 |
| 4 | fp32 | 32.2 | 44.0 | 13/15 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 31.7 | 45.0 | 12/15 | -0.1 | 11.4 | -0.0 |
| 4 | sim8 | 30.7 | 45.0 | 13/15 | -3.5 | 10.0 | -1.1 |
| 4 | sim6 | 27.6 | 47.0 | 13/15 | -2.4 | 7.7 | -2.6 |
| 4 | sim4 | 9.4 | inf | 1/15 | inf | n/a | n/a |
| 4 | qat8 | 31.7 | 38.0 | 14/15 | -6.4 | 11.5 | -4.9 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['4.5', '1.7', '-1.0', '5.6', '-4.7', '-2.2', '-8.0', '-0.4', '-0.8', '3.3', '3.3', '5.0', '3.3', '8.0', '5.8', '7.6', '-4.6', '0.1', '-2.1', '-7.8']
95% band: (-7.88125, 7.827272727272729)

![sub-002 frontier](sub-002_frontier.png)

## sub-011

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 8.17e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9925 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9925 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9897 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9918 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9918 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/15 [(1, 1, 0.9882), (0, 2, 0.9865), (1, 2, 0.9896), (1, 3, 0.9865), (1, 4, 0.9895)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.45 | 4.39 | 0.206 | 0.9956 | 1/4 |
| 1 | 6.71 | 4.47 | 0.111 | 0.9956 | 1/4 |
| 2 | 9.36 | 6.99 | 0.222 | 0.9930 | 1/4 |
| 3 | 7.56 | 6.12 | 0.032 | 0.9941 | 1/4 |
| 4 | 7.39 | 4.78 | 0.095 | 0.9953 | 1/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 4.39 | 0.53 | 8.3 |
| 1 | 4.47 | 0.55 | 8.2 |
| 2 | 6.99 | 0.68 | 10.3 |
| 3 | 6.12 | 0.45 | 13.6 |
| 4 | 4.78 | 0.56 | 8.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.7 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.7 | inf | 1/4 | n/a | n/a | n/a |
| 0 | sim8 | 11.6 | inf | 2/4 | n/a | n/a | n/a |
| 0 | sim6 | 7.8 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 6.4 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 15.2 | inf | 2/4 | n/a | n/a | n/a |
| 1 | fp32 | 13.1 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 13.1 | inf | 1/4 | n/a | n/a | n/a |
| 1 | sim8 | 13.3 | inf | 1/4 | n/a | n/a | n/a |
| 1 | sim6 | 5.9 | inf | 1/4 | n/a | n/a | n/a |
| 1 | sim4 | 4.2 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 12.3 | inf | 2/4 | n/a | n/a | n/a |
| 2 | fp32 | 16.3 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 14.6 | inf | 2/4 | n/a | n/a | n/a |
| 2 | sim8 | 14.4 | inf | 2/4 | n/a | n/a | n/a |
| 2 | sim6 | 13.1 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 7.8 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 15.9 | inf | 2/4 | n/a | n/a | n/a |
| 3 | fp32 | 10.8 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 11.4 | inf | 2/4 | n/a | n/a | n/a |
| 3 | sim8 | 11.4 | inf | 2/4 | n/a | n/a | n/a |
| 3 | sim6 | 12.9 | inf | 1/4 | n/a | n/a | n/a |
| 3 | sim4 | 7.2 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 11.2 | inf | 2/4 | n/a | n/a | n/a |
| 4 | fp32 | 13.6 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 19.9 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim8 | 13.8 | inf | 2/4 | n/a | n/a | n/a |
| 4 | sim6 | 12.3 | inf | 1/4 | n/a | n/a | n/a |
| 4 | sim4 | 7.0 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 15.5 | inf | 2/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-011 frontier](sub-011_frontier.png)

## sub-015

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 30/30 jobs; ONNX FP32 export max |logit diff| 1.29e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9906 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9914 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9904 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9884 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9902 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 16/30 [(1, 0, 0.9681), (4, 0, 1.0), (5, 0, 0.965), (1, 1, 0.9691), (4, 1, 1.0), (5, 1, 0.968), (1, 2, 0.9669), (4, 2, 1.0), (5, 2, 0.9674), (1, 3, 0.9682), (4, 3, 1.0), (5, 3, 0.9572), (1, 4, 0.9738), (3, 4, 0.9884), (4, 4, 1.0), (5, 4, 0.9728)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 8.41 | 6.50 | 0.169 | 0.9921 | 5/9 |
| 1 | 7.72 | 6.34 | 0.348 | 0.9913 | 7/9 |
| 2 | 8.82 | 7.31 | 0.402 | 0.9903 | 7/9 |
| 3 | 10.46 | 8.32 | 0.390 | 0.9900 | 8/9 |
| 4 | 8.56 | 5.73 | 0.240 | 0.9928 | 6/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 6.50 | 0.36 | 18.0 |
| 1 | 6.34 | 0.33 | 19.4 |
| 2 | 7.31 | 0.46 | 15.8 |
| 3 | 8.32 | 0.43 | 19.4 |
| 4 | 5.73 | 0.55 | 10.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.7 | inf | 4/9 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 21.7 | 27.0 | 6/9 | n/a | n/a | n/a |
| 0 | sim8 | 8.4 | 27.0 | 6/9 | n/a | n/a | n/a |
| 0 | sim6 | 9.2 | 35.0 | 5/9 | n/a | n/a | n/a |
| 0 | sim4 | 8.1 | inf | 0/9 | n/a | n/a | n/a |
| 0 | qat8 | 7.9 | 20.0 | 7/9 | n/a | n/a | n/a |
| 1 | fp32 | 7.9 | 21.0 | 7/9 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.1 | 21.0 | 7/9 | inf | n/a | 0.3 |
| 1 | sim8 | 8.4 | 21.0 | 6/9 | inf | n/a | 0.5 |
| 1 | sim6 | 4.9 | inf | 4/9 | 8.4 | 7.7 | n/a |
| 1 | sim4 | 20.6 | inf | 0/9 | inf | n/a | n/a |
| 1 | qat8 | 8.7 | 21.0 | 7/9 | 4.3 | 13.7 | 0.8 |
| 2 | fp32 | 11.1 | 17.0 | 7/9 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 11.4 | 16.0 | 7/9 | -0.8 | 12.4 | -0.9 |
| 2 | sim8 | 11.4 | 17.0 | 7/9 | 0.3 | 12.6 | 0.3 |
| 2 | sim6 | 8.1 | inf | 3/9 | inf | n/a | n/a |
| 2 | sim4 | 6.0 | inf | 0/9 | inf | n/a | n/a |
| 2 | qat8 | 10.8 | 18.0 | 7/9 | 0.8 | 11.6 | 1.1 |
| 3 | fp32 | 10.3 | 17.0 | 8/9 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 10.8 | 17.0 | 8/9 | 1.1 | 12.7 | 0.5 |
| 3 | sim8 | 10.3 | 19.0 | 8/9 | 2.0 | 12.0 | 2.2 |
| 3 | sim6 | 6.0 | 35.0 | 5/9 | 10.6 | 7.9 | 20.5 |
| 3 | sim4 | 19.5 | inf | 4/9 | inf | n/a | n/a |
| 3 | qat8 | 10.6 | 17.0 | 8/9 | 0.3 | 12.6 | 0.3 |
| 4 | fp32 | 13.3 | 33.0 | 5/9 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 19.0 | inf | 3/9 | inf | n/a | 14.5 |
| 4 | sim8 | 16.8 | inf | 3/9 | inf | n/a | n/a |
| 4 | sim6 | 4.3 | inf | 1/9 | inf | n/a | n/a |
| 4 | sim4 | 26.0 | inf | 1/9 | inf | n/a | n/a |
| 4 | qat8 | 15.2 | 26.0 | 6/9 | -6.1 | 13.9 | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'inf', '2.0', '0.9', 'inf', 'inf', '-1.4', '-0.4', 'inf', 'inf', '-1.2', '1.2', 'inf', 'inf', '-17.8', '-18.2', '-17.6']
95% band: (-18.10238095238095, 1.8400000000000003)

![sub-015 frontier](sub-015_frontier.png)

## sub-022

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 7.39e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9929 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 4/20 [(0, 1, 0.9893), (1, 2, 0.9892), (3, 2, 0.9793), (0, 3, 0.9892)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.22 | 0.71 | 0.208 | 0.9993 | 5/7 |
| 1 | 5.99 | 1.39 | 0.223 | 0.9986 | 5/7 |
| 2 | 6.43 | 2.54 | 0.175 | 0.9936 | 5/7 |
| 3 | 6.46 | 2.57 | 0.245 | 0.9974 | 6/7 |
| 4 | 3.90 | 0.93 | 0.219 | 0.9989 | 3/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.71 | 0.17 | 4.2 |
| 1 | 1.39 | 0.26 | 5.3 |
| 2 | 2.54 | 0.31 | 8.2 |
| 3 | 2.57 | 0.36 | 7.1 |
| 4 | 0.93 | 0.16 | 5.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.0 | 40.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.5 | inf | 2/7 | inf | n/a | n/a |
| 0 | sim8 | 3.0 | inf | 2/7 | inf | n/a | n/a |
| 0 | sim6 | 0.0 | inf | 1/7 | inf | n/a | n/a |
| 0 | sim4 | 2.1 | inf | 0/7 | inf | n/a | n/a |
| 0 | qat8 | 2.1 | inf | 3/7 | inf | n/a | 20.2 |
| 1 | fp32 | 6.3 | 61.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 2.1 | inf | 3/7 | inf | n/a | n/a |
| 1 | sim8 | 3.6 | inf | 2/7 | inf | n/a | n/a |
| 1 | sim6 | 0.6 | inf | 0/7 | inf | n/a | n/a |
| 1 | sim4 | 28.3 | inf | 1/7 | inf | n/a | n/a |
| 1 | qat8 | 3.2 | 86.0 | 4/7 | 14.2 | 9.6 | n/a |
| 2 | fp32 | 7.4 | 69.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.4 | inf | 1/7 | inf | n/a | n/a |
| 2 | sim8 | 4.0 | inf | 1/7 | inf | n/a | n/a |
| 2 | sim6 | 0.6 | inf | 1/7 | inf | n/a | n/a |
| 2 | sim4 | 2.3 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 2.7 | inf | 3/7 | 12.2 | 7.8 | 4.7 |
| 3 | fp32 | 8.7 | 30.0 | 5/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 3.4 | inf | 2/7 | inf | n/a | n/a |
| 3 | sim8 | 5.1 | inf | 3/7 | inf | n/a | n/a |
| 3 | sim6 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 3 | sim4 | 18.2 | inf | 0/7 | inf | n/a | n/a |
| 3 | qat8 | 3.2 | 89.0 | 4/7 | 36.2 | 7.5 | n/a |
| 4 | fp32 | 3.8 | inf | 3/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.2 | inf | 2/7 | n/a | n/a | n/a |
| 4 | sim8 | 5.9 | inf | 2/7 | n/a | n/a | n/a |
| 4 | sim6 | 0.6 | inf | 0/7 | n/a | n/a | n/a |
| 4 | sim4 | 13.1 | inf | 0/7 | n/a | n/a | n/a |
| 4 | qat8 | 4.2 | inf | 2/7 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['25.4', '5.5', '0.0', 'inf', '-27.2', '-1.7', '-29.0', 'inf', '-38.0', '-8.3', '-37.9', 'inf', '-2.3', '30.3', '30.4', '0.9', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: (-37.94472727272728, 30.39375000000001)

![sub-022 frontier](sub-022_frontier.png)

## sub-026

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9963 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9960 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9970 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 11/20 [(1, 0, 0.9839), (3, 0, 0.9728), (0, 1, 0.9896), (1, 1, 0.9847), (1, 2, 0.9837), (3, 2, 0.9754), (0, 3, 1.0), (1, 3, 0.9852), (3, 3, 0.9776), (1, 4, 0.9834), (3, 4, 0.9799)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.51 | 2.61 | 0.930 | 0.9903 | 4/4 |
| 1 | 5.93 | 4.20 | 0.620 | 0.9945 | 3/4 |
| 2 | 3.60 | 2.54 | 0.651 | 0.9922 | 3/4 |
| 3 | 2.75 | 1.50 | 0.639 | 0.9946 | 3/4 |
| 4 | 3.11 | 1.99 | 0.733 | 0.9931 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.61 | 0.27 | 9.8 |
| 1 | 4.20 | 0.39 | 10.9 |
| 2 | 2.54 | 0.34 | 7.4 |
| 3 | 1.50 | 0.24 | 6.2 |
| 4 | 1.99 | 0.25 | 7.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.4 | 9.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.7 | 10.0 | 3/4 | -1.4 | 7.3 | -1.9 |
| 0 | sim8 | 5.6 | 8.0 | 4/4 | -2.0 | 10.0 | -1.1 |
| 0 | sim6 | 3.4 | 29.5 | 3/4 | 5.7 | 7.5 | n/a |
| 0 | sim4 | 6.4 | 71.5 | 3/4 | 62.5 | 12.0 | n/a |
| 0 | qat8 | 5.3 | 11.0 | 4/4 | 1.3 | 10.5 | 1.9 |
| 1 | fp32 | 9.3 | 15.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 2.7 | 19.0 | 4/4 | -0.5 | 5.7 | -1.1 |
| 1 | sim8 | 3.2 | 19.0 | 4/4 | 0.9 | 5.7 | n/a |
| 1 | sim6 | 2.9 | inf | 2/4 | inf | n/a | n/a |
| 1 | sim4 | 11.4 | inf | 1/4 | inf | n/a | n/a |
| 1 | qat8 | 4.8 | 20.5 | 4/4 | -2.6 | 5.2 | -1.8 |
| 2 | fp32 | 8.2 | 11.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.6 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim8 | 5.3 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim6 | 7.4 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim4 | 5.6 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 8.5 | 18.5 | 3/4 | 7.0 | 12.5 | 3.6 |
| 3 | fp32 | 5.8 | 21.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 2.9 | 37.0 | 3/4 | 2.0 | 6.9 | 4.5 |
| 3 | sim8 | 3.4 | 34.5 | 3/4 | 0.7 | 7.8 | 1.0 |
| 3 | sim6 | 6.6 | 46.5 | 3/4 | inf | n/a | n/a |
| 3 | sim4 | 3.4 | inf | 1/4 | inf | n/a | n/a |
| 3 | qat8 | 6.6 | 23.0 | 4/4 | 3.0 | 15.0 | 0.9 |
| 4 | fp32 | 6.1 | 15.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.7 | 56.0 | 3/4 | 38.0 | 6.7 | n/a |
| 4 | sim8 | 2.4 | 22.5 | 4/4 | 4.5 | 8.0 | n/a |
| 4 | sim6 | 4.8 | inf | 2/4 | inf | n/a | n/a |
| 4 | sim4 | 4.2 | inf | 1/4 | inf | n/a | n/a |
| 4 | qat8 | 6.6 | 16.0 | 4/4 | 1.1 | 13.1 | 1.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['9.0', '7.5', '4.0', '6.4', '-8.9', '-6.0', '-3.4', '-1.8', '-4.6', '4.8', '0.9', '3.2', '-11.9', '-2.5', '-4.4', '-5.8', '-6.2', '3.0', '1.3', '1.7']
95% band: (-10.49, 8.287499999999998)

![sub-026 frontier](sub-026_frontier.png)

## sub-028

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 6.44e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 2/15 [(1, 0, 0.989), (1, 1, 0.988)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.37 | 4.08 | 0.306 | 0.9966 | 1/4 |
| 1 | 6.57 | 4.07 | 0.515 | 0.9966 | 3/4 |
| 2 | 4.98 | 2.99 | 0.491 | 0.9975 | 3/4 |
| 3 | 4.61 | 2.38 | 0.306 | 0.9980 | 1/4 |
| 4 | 4.08 | 1.65 | 0.491 | 0.9984 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 4.08 | 0.58 | 7.1 |
| 1 | 4.07 | 0.51 | 8.0 |
| 2 | 2.99 | 0.42 | 7.2 |
| 3 | 2.38 | 0.38 | 6.2 |
| 4 | 1.65 | 0.29 | 5.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 13.8 | inf | 1/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 12.7 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 13.8 | inf | 1/4 | n/a | n/a | n/a |
| 0 | sim6 | 14.6 | inf | 1/4 | n/a | n/a | n/a |
| 0 | sim4 | 6.0 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 14.1 | inf | 1/4 | n/a | n/a | n/a |
| 1 | fp32 | 12.2 | 9.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.4 | 18.5 | 3/4 | 6.7 | 9.9 | n/a |
| 1 | sim8 | 8.4 | 19.0 | 3/4 | 6.2 | 9.3 | n/a |
| 1 | sim6 | 14.9 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 4.6 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 10.0 | inf | 2/4 | inf | n/a | n/a |
| 2 | fp32 | 10.0 | 17.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.0 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim8 | 5.7 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim6 | 7.1 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim4 | 1.9 | inf | 1/4 | inf | n/a | n/a |
| 2 | qat8 | 7.3 | inf | 2/4 | inf | n/a | 19.3 |
| 3 | fp32 | 9.2 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 11.7 | inf | 2/4 | n/a | n/a | n/a |
| 3 | sim8 | 11.7 | inf | 2/4 | n/a | n/a | n/a |
| 3 | sim6 | 11.4 | inf | 1/4 | n/a | n/a | n/a |
| 3 | sim4 | 8.1 | inf | 1/4 | n/a | n/a | n/a |
| 3 | qat8 | 10.8 | inf | 2/4 | n/a | n/a | n/a |
| 4 | fp32 | 7.1 | 12.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.9 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim8 | 1.6 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim6 | 7.6 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim4 | 7.3 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 4.1 | inf | 1/4 | inf | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'inf', '6.1', 'inf', '1.0', 'inf', '-5.7', 'inf', '-5.7', 'n/a', 'n/a', 'n/a', 'n/a', 'inf', '0.8', '6.8', 'inf']
95% band: (-5.714181286549707, 6.70373774509804)

![sub-028 frontier](sub-028_frontier.png)

## sub-030

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 7.63e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9876 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9970 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/15 [(1, 3, 0.8865)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.09 | 0.78 | 0.017 | 0.9978 | 2/7 |
| 1 | 2.90 | 0.55 | 0.000 | 0.9987 | 0/7 |
| 2 | 3.83 | 0.31 | 0.000 | 0.9991 | 0/7 |
| 3 | 11.17 | 7.97 | 0.040 | 0.9621 | 1/7 |
| 4 | 2.73 | 0.62 | 0.000 | 0.9984 | 0/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.78 | 0.10 | 7.7 |
| 1 | 0.55 | 0.08 | 7.2 |
| 2 | 0.31 | 0.08 | 4.0 |
| 3 | 7.97 | 0.26 | 31.2 |
| 4 | 0.62 | 0.14 | 4.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 2.5 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.2 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim8 | 2.0 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim6 | 0.8 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim4 | 3.3 | inf | 0/7 | n/a | n/a | n/a |
| 0 | qat8 | 2.2 | inf | 0/7 | n/a | n/a | n/a |
| 1 | fp32 | 1.8 | inf | 0/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.6 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim8 | 1.2 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim6 | 2.0 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim4 | 1.8 | inf | 0/7 | n/a | n/a | n/a |
| 1 | qat8 | 1.0 | inf | 0/7 | n/a | n/a | n/a |
| 2 | fp32 | 1.8 | inf | 0/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.6 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim8 | 1.4 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim6 | 1.0 | inf | 1/7 | n/a | n/a | n/a |
| 2 | sim4 | 1.2 | inf | 0/7 | n/a | n/a | n/a |
| 2 | qat8 | 0.6 | inf | 0/7 | n/a | n/a | n/a |
| 3 | fp32 | 6.1 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.7 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim8 | 4.7 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim6 | 5.3 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim4 | 4.5 | inf | 0/7 | n/a | n/a | n/a |
| 3 | qat8 | 2.9 | inf | 1/7 | n/a | n/a | n/a |
| 4 | fp32 | 3.5 | inf | 0/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.6 | inf | 0/7 | n/a | n/a | n/a |
| 4 | sim8 | 2.9 | inf | 0/7 | n/a | n/a | n/a |
| 4 | sim6 | 3.3 | inf | 0/7 | n/a | n/a | n/a |
| 4 | sim4 | 2.2 | inf | 0/7 | n/a | n/a | n/a |
| 4 | qat8 | 3.7 | inf | 0/7 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-030 frontier](sub-030_frontier.png)

## sub-034

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 9.54e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/35 [(6, 0, 0.9802), (3, 1, 0.9883), (3, 2, 0.989), (6, 2, 0.9876), (3, 3, 0.989), (3, 4, 0.9864), (6, 4, 0.982)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.60 | 2.72 | 0.774 | 0.9956 | 29/30 |
| 1 | 4.72 | 2.65 | 0.735 | 0.9968 | 29/30 |
| 2 | 4.19 | 2.21 | 0.741 | 0.9966 | 29/30 |
| 3 | 4.75 | 2.64 | 0.789 | 0.9965 | 29/30 |
| 4 | 6.11 | 3.89 | 0.755 | 0.9947 | 29/30 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.72 | 0.39 | 7.0 |
| 1 | 2.65 | 0.42 | 6.3 |
| 2 | 2.21 | 0.36 | 6.2 |
| 3 | 2.64 | 0.42 | 6.3 |
| 4 | 3.89 | 0.58 | 6.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.3 | 8.0 | 29/30 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.3 | 21.0 | 19/30 | 13.0 | 13.1 | 35.6 |
| 0 | sim8 | 7.3 | 22.5 | 16/30 | 13.7 | 11.1 | n/a |
| 0 | sim6 | 8.3 | inf | 4/30 | inf | n/a | n/a |
| 0 | sim4 | 4.3 | inf | 1/30 | inf | n/a | n/a |
| 0 | qat8 | 11.1 | 9.0 | 29/30 | 2.8 | 15.5 | 4.5 |
| 1 | fp32 | 10.1 | 8.0 | 29/30 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 7.6 | 11.5 | 22/30 | 2.5 | 10.4 | 9.7 |
| 1 | sim8 | 7.6 | 11.0 | 23/30 | 2.3 | 10.6 | 11.7 |
| 1 | sim6 | 5.3 | inf | 5/30 | inf | n/a | n/a |
| 1 | sim4 | 1.3 | inf | 0/30 | inf | n/a | n/a |
| 1 | qat8 | 10.6 | 8.0 | 29/30 | 0.3 | 12.6 | 0.5 |
| 2 | fp32 | 8.6 | 8.0 | 29/30 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.1 | 11.0 | 25/30 | 2.2 | 10.5 | 12.8 |
| 2 | sim8 | 7.1 | 11.0 | 24/30 | 2.3 | 10.7 | 13.3 |
| 2 | sim6 | 4.3 | inf | 1/30 | inf | n/a | n/a |
| 2 | sim4 | 5.5 | inf | 1/30 | inf | n/a | n/a |
| 2 | qat8 | 11.6 | 9.0 | 29/30 | 2.0 | 14.7 | 5.8 |
| 3 | fp32 | 10.1 | 8.0 | 29/30 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.8 | 11.5 | 22/30 | 2.5 | 9.9 | 13.8 |
| 3 | sim8 | 7.1 | 11.5 | 22/30 | 2.6 | 10.3 | 14.9 |
| 3 | sim6 | 0.3 | inf | 1/30 | inf | n/a | n/a |
| 3 | sim4 | 2.8 | inf | 0/30 | inf | n/a | n/a |
| 3 | qat8 | 12.3 | 8.0 | 29/30 | 1.3 | 14.6 | 2.3 |
| 4 | fp32 | 13.8 | 8.0 | 29/30 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 9.8 | inf | 10/30 | inf | n/a | n/a |
| 4 | sim8 | 10.3 | 9.0 | 26/30 | 0.2 | 10.3 | 0.6 |
| 4 | sim6 | 10.1 | inf | 7/30 | inf | n/a | n/a |
| 4 | sim4 | 0.5 | inf | 0/30 | inf | n/a | n/a |
| 4 | qat8 | 12.8 | 8.0 | 29/30 | -0.3 | 11.3 | -1.0 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.4', '-0.2', '0.4', '2.0', '-0.3', '-0.3', '0.0', '1.7', '0.5', '0.7', '0.9', '2.5', '-0.3', '0.0', '-0.3', '1.7', '-1.7', '-1.2', '-1.2', '-1.4']
95% band: (-1.5477272727272735, 2.2863636363636353)

![sub-034 frontier](sub-034_frontier.png)

## sub-035

Folds per seed: {0: 8, 1: 8, 2: 8, 3: 8, 4: 8}

- Early stopping fired in 40/40 jobs; ONNX FP32 export max |logit diff| 1.12e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9861 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9912 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9892 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 11/40 [(1, 0, 0.9607), (5, 0, 0.9866), (6, 0, 0.1882), (1, 1, 0.9381), (6, 1, 0.9218), (1, 2, 0.9736), (6, 2, 0.1728), (1, 3, 0.9846), (6, 3, 0.9154), (1, 4, 0.9685), (6, 4, 0.9027)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 12.27 | 8.49 | 0.163 | 0.8924 | 3/55 |
| 1 | 8.06 | 4.04 | 0.006 | 0.9881 | 1/55 |
| 2 | 9.83 | 7.19 | 0.135 | 0.8922 | 3/55 |
| 3 | 4.47 | 1.85 | 0.024 | 0.9927 | 4/55 |
| 4 | 6.00 | 2.34 | 0.115 | 0.9875 | 5/55 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 8.49 | 0.53 | 16.2 |
| 1 | 4.04 | 0.61 | 6.6 |
| 2 | 7.19 | 0.47 | 15.3 |
| 3 | 1.85 | 0.35 | 5.4 |
| 4 | 2.34 | 0.41 | 5.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.6 | inf | 5/55 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 11.6 | inf | 2/55 | n/a | n/a | n/a |
| 0 | sim8 | 8.0 | inf | 1/55 | n/a | n/a | n/a |
| 0 | sim6 | 10.6 | inf | 3/55 | n/a | n/a | n/a |
| 0 | sim4 | 8.3 | inf | 2/55 | n/a | n/a | n/a |
| 0 | qat8 | 11.0 | inf | 5/55 | n/a | n/a | n/a |
| 1 | fp32 | 14.6 | inf | 8/55 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.0 | inf | 4/55 | n/a | n/a | n/a |
| 1 | sim8 | 6.3 | inf | 4/55 | n/a | n/a | n/a |
| 1 | sim6 | 15.3 | inf | 4/55 | n/a | n/a | n/a |
| 1 | sim4 | 6.6 | inf | 2/55 | n/a | n/a | n/a |
| 1 | qat8 | 11.6 | inf | 7/55 | n/a | n/a | n/a |
| 2 | fp32 | 11.3 | inf | 7/55 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.3 | inf | 6/55 | n/a | n/a | n/a |
| 2 | sim8 | 7.6 | inf | 6/55 | n/a | n/a | n/a |
| 2 | sim6 | 4.0 | inf | 4/55 | n/a | n/a | n/a |
| 2 | sim4 | 4.6 | inf | 5/55 | n/a | n/a | n/a |
| 2 | qat8 | 16.6 | inf | 7/55 | n/a | n/a | n/a |
| 3 | fp32 | 8.3 | inf | 7/55 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.0 | inf | 3/55 | n/a | n/a | n/a |
| 3 | sim8 | 6.3 | inf | 4/55 | n/a | n/a | n/a |
| 3 | sim6 | 6.6 | inf | 6/55 | n/a | n/a | n/a |
| 3 | sim4 | 5.6 | inf | 8/55 | n/a | n/a | n/a |
| 3 | qat8 | 5.3 | inf | 6/55 | n/a | n/a | n/a |
| 4 | fp32 | 10.0 | inf | 8/55 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.3 | inf | 5/55 | n/a | n/a | n/a |
| 4 | sim8 | 7.6 | inf | 4/55 | n/a | n/a | n/a |
| 4 | sim6 | 6.3 | inf | 5/55 | n/a | n/a | n/a |
| 4 | sim4 | 8.3 | inf | 5/55 | n/a | n/a | n/a |
| 4 | qat8 | 5.3 | inf | 6/55 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-035 frontier](sub-035_frontier.png)

## sub-039

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 1.34e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9914 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 11/35 [(1, 0, 0.9632), (5, 0, 0.9593), (1, 1, 0.9835), (5, 1, 0.957), (1, 2, 0.9651), (4, 2, 0.9877), (5, 2, 0.9445), (1, 3, 0.9729), (5, 3, 0.9512), (1, 4, 0.9657), (5, 4, 0.9511)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.73 | 2.36 | 0.257 | 0.9927 | 18/75 |
| 1 | 4.58 | 2.25 | 0.286 | 0.9953 | 18/75 |
| 2 | 7.74 | 5.57 | 0.411 | 0.9892 | 9/75 |
| 3 | 4.67 | 2.82 | 0.373 | 0.9925 | 17/75 |
| 4 | 4.85 | 2.63 | 0.472 | 0.9918 | 22/75 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.36 | 0.39 | 6.0 |
| 1 | 2.25 | 0.33 | 6.9 |
| 2 | 5.57 | 0.56 | 10.0 |
| 3 | 2.82 | 0.27 | 10.4 |
| 4 | 2.63 | 0.35 | 7.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.4 | inf | 18/75 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.1 | inf | 11/75 | n/a | n/a | n/a |
| 0 | sim8 | 8.4 | inf | 14/75 | n/a | n/a | n/a |
| 0 | sim6 | 2.9 | inf | 4/75 | n/a | n/a | n/a |
| 0 | sim4 | 1.0 | inf | 0/75 | n/a | n/a | n/a |
| 0 | qat8 | 7.3 | inf | 13/75 | n/a | n/a | n/a |
| 1 | fp32 | 7.8 | inf | 15/75 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.2 | inf | 9/75 | n/a | n/a | n/a |
| 1 | sim8 | 5.2 | inf | 9/75 | n/a | n/a | n/a |
| 1 | sim6 | 12.3 | inf | 1/75 | n/a | n/a | n/a |
| 1 | sim4 | 1.0 | inf | 0/75 | n/a | n/a | n/a |
| 1 | qat8 | 7.1 | inf | 16/75 | n/a | n/a | n/a |
| 2 | fp32 | 13.3 | inf | 13/75 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 13.3 | inf | 10/75 | n/a | n/a | n/a |
| 2 | sim8 | 13.3 | inf | 11/75 | n/a | n/a | n/a |
| 2 | sim6 | 11.0 | inf | 12/75 | n/a | n/a | n/a |
| 2 | sim4 | 5.0 | inf | 1/75 | n/a | n/a | n/a |
| 2 | qat8 | 11.8 | inf | 11/75 | n/a | n/a | n/a |
| 3 | fp32 | 6.5 | inf | 13/75 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.2 | inf | 10/75 | n/a | n/a | n/a |
| 3 | sim8 | 5.7 | inf | 11/75 | n/a | n/a | n/a |
| 3 | sim6 | 0.8 | inf | 0/75 | n/a | n/a | n/a |
| 3 | sim4 | 1.8 | inf | 1/75 | n/a | n/a | n/a |
| 3 | qat8 | 5.7 | inf | 12/75 | n/a | n/a | n/a |
| 4 | fp32 | 8.4 | inf | 17/75 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 7.8 | inf | 16/75 | n/a | n/a | n/a |
| 4 | sim8 | 7.3 | inf | 15/75 | n/a | n/a | n/a |
| 4 | sim6 | 0.5 | inf | 3/75 | n/a | n/a | n/a |
| 4 | sim4 | 3.7 | inf | 1/75 | n/a | n/a | n/a |
| 4 | qat8 | 7.8 | inf | 19/75 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-039 frontier](sub-039_frontier.png)

## sub-042

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 25/25 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9458 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9896 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9901 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9776 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 8/25 [(2, 0, 0.9887), (4, 0, 0.9887), (2, 1, 0.9893), (4, 1, 0.7725), (4, 2, 0.9634), (4, 3, 0.9645), (2, 4, 0.99), (4, 4, 0.9117)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.29 | 1.34 | 0.000 | 0.9981 | 0/11 |
| 1 | 48.77 | 42.13 | 0.050 | 0.9585 | 2/11 |
| 2 | 9.16 | 3.10 | 0.037 | 0.9961 | 1/11 |
| 3 | 8.93 | 5.28 | 0.013 | 0.9939 | 1/11 |
| 4 | 20.53 | 14.67 | 0.037 | 0.9848 | 1/11 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.34 | 0.14 | 9.8 |
| 1 | 42.13 | 1.71 | 24.7 |
| 2 | 3.10 | 0.37 | 8.4 |
| 3 | 5.28 | 0.70 | 7.6 |
| 4 | 14.67 | 1.18 | 12.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.3 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.3 | inf | 1/11 | n/a | n/a | n/a |
| 0 | sim8 | 3.6 | inf | 1/11 | n/a | n/a | n/a |
| 0 | sim6 | 0.3 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim4 | 2.6 | inf | 0/11 | n/a | n/a | n/a |
| 0 | qat8 | 2.0 | inf | 0/11 | n/a | n/a | n/a |
| 1 | fp32 | 41.0 | inf | 3/11 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.0 | inf | 0/11 | n/a | n/a | n/a |
| 1 | sim8 | 1.0 | inf | 0/11 | n/a | n/a | n/a |
| 1 | sim6 | 2.3 | inf | 0/11 | n/a | n/a | n/a |
| 1 | sim4 | 0.3 | inf | 0/11 | n/a | n/a | n/a |
| 1 | qat8 | 6.2 | inf | 0/11 | n/a | n/a | n/a |
| 2 | fp32 | 8.9 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.0 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim8 | 1.3 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim6 | 0.7 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim4 | 9.8 | inf | 2/11 | n/a | n/a | n/a |
| 2 | qat8 | 1.6 | inf | 1/11 | n/a | n/a | n/a |
| 3 | fp32 | 16.7 | inf | 2/11 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 18.4 | inf | 2/11 | n/a | n/a | n/a |
| 3 | sim8 | 18.4 | inf | 2/11 | n/a | n/a | n/a |
| 3 | sim6 | 0.7 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim4 | 1.6 | inf | 0/11 | n/a | n/a | n/a |
| 3 | qat8 | 16.7 | inf | 2/11 | n/a | n/a | n/a |
| 4 | fp32 | 28.2 | inf | 3/11 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 23.0 | inf | 3/11 | n/a | n/a | n/a |
| 4 | sim8 | 25.9 | inf | 3/11 | n/a | n/a | n/a |
| 4 | sim6 | 7.2 | inf | 1/11 | n/a | n/a | n/a |
| 4 | sim4 | 0.7 | inf | 0/11 | n/a | n/a | n/a |
| 4 | qat8 | 8.5 | inf | 0/11 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-042 frontier](sub-042_frontier.png)

## sub-043

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 4.29e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9919 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/20 [(0, 0, 0.9852), (3, 0, 0.988), (2, 2, 0.989)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 7.38 | 4.16 | 0.682 | 0.9954 | 5/5 |
| 1 | 3.70 | 1.92 | 0.609 | 0.9976 | 5/5 |
| 2 | 5.63 | 2.89 | 0.682 | 0.9967 | 5/5 |
| 3 | 4.27 | 2.32 | 0.755 | 0.9972 | 5/5 |
| 4 | 4.13 | 1.84 | 0.636 | 0.9980 | 5/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 4.16 | 0.46 | 9.1 |
| 1 | 1.92 | 0.32 | 6.0 |
| 2 | 2.89 | 0.39 | 7.4 |
| 3 | 2.32 | 0.34 | 6.8 |
| 4 | 1.84 | 0.32 | 5.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.9 | 10.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 11.5 | 10.0 | 4/5 | 0.3 | 12.7 | 0.5 |
| 0 | sim8 | 9.6 | 9.0 | 5/5 | -1.6 | 10.9 | -2.6 |
| 0 | sim6 | 5.5 | 23.0 | 3/5 | 7.8 | 9.0 | 27.6 |
| 0 | sim4 | 2.5 | inf | 0/5 | inf | n/a | n/a |
| 0 | qat8 | 9.9 | 10.0 | 5/5 | -0.3 | 11.3 | -1.1 |
| 1 | fp32 | 7.7 | 11.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.0 | 12.0 | 5/5 | 0.4 | 10.7 | 1.0 |
| 1 | sim8 | 5.2 | 12.0 | 5/5 | 0.3 | 10.6 | 1.0 |
| 1 | sim6 | 5.5 | 12.0 | 5/5 | 0.2 | 10.4 | 0.5 |
| 1 | sim4 | 5.7 | inf | 0/5 | inf | n/a | n/a |
| 1 | qat8 | 6.6 | 11.0 | 5/5 | -0.4 | 11.3 | -1.1 |
| 2 | fp32 | 9.3 | 11.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.2 | 19.0 | 3/5 | -2.0 | 8.0 | -0.8 |
| 2 | sim8 | 5.5 | 19.0 | 3/5 | 0.1 | 8.5 | 0.1 |
| 2 | sim6 | 3.6 | inf | 1/5 | inf | n/a | n/a |
| 2 | sim4 | 3.6 | inf | 0/5 | inf | n/a | n/a |
| 2 | qat8 | 7.1 | 14.0 | 4/5 | 0.5 | 10.0 | 0.4 |
| 3 | fp32 | 8.2 | 10.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.7 | 11.0 | 4/5 | 0.8 | 11.6 | 2.5 |
| 3 | sim8 | 7.7 | 11.0 | 5/5 | 0.8 | 11.6 | 2.2 |
| 3 | sim6 | 5.5 | 13.0 | 4/5 | 1.6 | 10.1 | 3.0 |
| 3 | sim4 | 5.5 | inf | 0/5 | inf | n/a | n/a |
| 3 | qat8 | 9.3 | 10.0 | 5/5 | 0.5 | 13.1 | 1.1 |
| 4 | fp32 | 7.7 | 11.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.5 | 11.0 | 5/5 | 0.6 | 13.2 | 0.8 |
| 4 | sim8 | 7.9 | 11.0 | 5/5 | 0.2 | 12.4 | 0.3 |
| 4 | sim6 | 6.3 | 12.0 | 5/5 | 0.4 | 10.8 | 1.0 |
| 4 | sim4 | 9.3 | inf | 1/5 | inf | n/a | n/a |
| 4 | qat8 | 6.6 | 11.0 | 5/5 | -0.4 | 11.1 | -1.1 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-0.5', '0.5', '-1.2', '-0.5', '0.7', '0.8', '-0.5', '0.0', '-0.1', '-0.8', '-1.5', '-0.8', '1.4', '0.8', '1.5', '0.8', '0.7', '0.0', '0.8', '-0.5']
95% band: (-1.381250000000001, 1.4660714285714287)

![sub-043 frontier](sub-043_frontier.png)

## sub-047

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 30/30 jobs; ONNX FP32 export max |logit diff| 1.00e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9924 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 8/30 [(4, 0, 0.9601), (5, 1, 0.9824), (0, 2, 0.9777), (2, 2, 0.9862), (4, 2, 0.986), (0, 3, 0.9867), (0, 4, 0.9876), (2, 4, 0.9888)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.40 | 2.52 | 0.103 | 0.9930 | 14/64 |
| 1 | 6.82 | 2.87 | 0.148 | 0.9971 | 19/64 |
| 2 | 4.79 | 1.52 | 0.109 | 0.9972 | 11/64 |
| 3 | 3.95 | 1.86 | 0.245 | 0.9971 | 26/64 |
| 4 | 4.24 | 1.74 | 0.174 | 0.9973 | 18/64 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.52 | 0.20 | 12.3 |
| 1 | 2.87 | 0.50 | 5.8 |
| 2 | 1.52 | 0.22 | 6.9 |
| 3 | 1.86 | 0.22 | 8.5 |
| 4 | 1.74 | 0.22 | 7.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.9 | inf | 11/40 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.6 | inf | 0/40 | n/a | n/a | n/a |
| 0 | sim8 | 6.0 | inf | 0/40 | n/a | n/a | n/a |
| 0 | sim6 | 11.6 | inf | 0/40 | n/a | n/a | n/a |
| 0 | sim4 | 6.7 | inf | 0/40 | n/a | n/a | n/a |
| 0 | qat8 | 9.8 | inf | 3/40 | n/a | n/a | n/a |
| 1 | fp32 | 11.9 | inf | 16/40 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 19.0 | inf | 0/40 | n/a | n/a | n/a |
| 1 | sim8 | 19.3 | inf | 0/40 | n/a | n/a | n/a |
| 1 | sim6 | 3.5 | inf | 0/40 | n/a | n/a | n/a |
| 1 | sim4 | 9.1 | inf | 0/40 | n/a | n/a | n/a |
| 1 | qat8 | 7.0 | inf | 4/40 | n/a | n/a | n/a |
| 2 | fp32 | 5.3 | inf | 8/40 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.6 | inf | 0/40 | n/a | n/a | n/a |
| 2 | sim8 | 5.3 | inf | 1/40 | n/a | n/a | n/a |
| 2 | sim6 | 10.9 | inf | 0/40 | n/a | n/a | n/a |
| 2 | sim4 | 9.1 | inf | 0/40 | n/a | n/a | n/a |
| 2 | qat8 | 2.1 | inf | 1/40 | n/a | n/a | n/a |
| 3 | fp32 | 5.3 | inf | 19/40 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 8.8 | inf | 0/40 | n/a | n/a | n/a |
| 3 | sim8 | 9.1 | inf | 0/40 | n/a | n/a | n/a |
| 3 | sim6 | 14.0 | inf | 0/40 | n/a | n/a | n/a |
| 3 | sim4 | 8.1 | inf | 0/40 | n/a | n/a | n/a |
| 3 | qat8 | 3.2 | inf | 5/40 | n/a | n/a | n/a |
| 4 | fp32 | 5.3 | inf | 12/40 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.9 | inf | 0/40 | n/a | n/a | n/a |
| 4 | sim8 | 4.2 | inf | 0/40 | n/a | n/a | n/a |
| 4 | sim6 | 14.8 | inf | 0/40 | n/a | n/a | n/a |
| 4 | sim4 | 9.1 | inf | 0/40 | n/a | n/a | n/a |
| 4 | qat8 | 1.4 | inf | 5/40 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-047 frontier](sub-047_frontier.png)

## sub-052

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 25/25 jobs; ONNX FP32 export max |logit diff| 1.43e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.8690 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9165 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9038 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.8835 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.8427 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 12/25 [(0, 0, 0.4209), (3, 0, 0.9865), (4, 0, 1.0), (0, 1, 0.634), (4, 1, 1.0), (0, 2, 0.5792), (3, 2, 0.9859), (0, 3, 0.4852), (3, 3, 0.9888), (0, 4, 0.3045), (3, 4, 0.9827), (4, 4, 1.0)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 117.13 | 121.14 | 0.157 | 0.8763 | 5/9 |
| 1 | 74.72 | 66.60 | 0.070 | 0.9319 | 5/9 |
| 2 | 87.10 | 80.12 | 0.095 | 0.9181 | 4/9 |
| 3 | 104.73 | 103.27 | 0.011 | 0.8945 | 3/9 |
| 4 | 140.77 | 149.79 | 0.023 | 0.8467 | 4/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 121.14 | 2.82 | 43.0 |
| 1 | 66.60 | 2.50 | 26.6 |
| 2 | 80.12 | 2.64 | 30.4 |
| 3 | 103.27 | 2.54 | 40.7 |
| 4 | 149.79 | 2.82 | 53.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 67.7 | inf | 4/10 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 64.2 | inf | 3/10 | n/a | n/a | n/a |
| 0 | sim8 | 63.6 | inf | 3/10 | n/a | n/a | n/a |
| 0 | sim6 | 26.5 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim4 | 17.8 | inf | 0/10 | n/a | n/a | n/a |
| 0 | qat8 | 68.0 | inf | 3/10 | n/a | n/a | n/a |
| 1 | fp32 | 60.1 | inf | 4/10 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 61.0 | inf | 4/10 | n/a | n/a | n/a |
| 1 | sim8 | 63.3 | inf | 3/10 | n/a | n/a | n/a |
| 1 | sim6 | 31.5 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim4 | 21.0 | inf | 0/10 | n/a | n/a | n/a |
| 1 | qat8 | 64.7 | inf | 4/10 | n/a | n/a | n/a |
| 2 | fp32 | 63.3 | inf | 4/10 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 63.3 | inf | 2/10 | n/a | n/a | n/a |
| 2 | sim8 | 61.0 | inf | 4/10 | n/a | n/a | n/a |
| 2 | sim6 | 23.6 | inf | 0/10 | n/a | n/a | n/a |
| 2 | sim4 | 19.0 | inf | 0/10 | n/a | n/a | n/a |
| 2 | qat8 | 63.9 | inf | 2/10 | n/a | n/a | n/a |
| 3 | fp32 | 61.0 | inf | 1/10 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 62.4 | inf | 1/10 | n/a | n/a | n/a |
| 3 | sim8 | 61.5 | inf | 1/10 | n/a | n/a | n/a |
| 3 | sim6 | 64.5 | inf | 2/10 | n/a | n/a | n/a |
| 3 | sim4 | 25.7 | inf | 1/10 | n/a | n/a | n/a |
| 3 | qat8 | 62.1 | inf | 1/10 | n/a | n/a | n/a |
| 4 | fp32 | 67.7 | inf | 4/10 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 66.2 | inf | 3/10 | n/a | n/a | n/a |
| 4 | sim8 | 65.6 | inf | 3/10 | n/a | n/a | n/a |
| 4 | sim6 | 29.7 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim4 | 35.9 | inf | 1/10 | n/a | n/a | n/a |
| 4 | qat8 | 66.2 | inf | 3/10 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-052 frontier](sub-052_frontier.png)

## sub-055

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 14/15 jobs; ONNX FP32 export max |logit diff| 7.63e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9900 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9907 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9960 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9894 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 4/15 [(0, 0, 0.9764), (1, 1, 0.9856), (1, 3, 0.9858), (2, 3, 0.9858)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 9.03 | 3.65 | 0.019 | 0.9955 | 1/8 |
| 1 | 8.43 | 2.65 | 0.000 | 0.9972 | 0/8 |
| 2 | 3.67 | 0.73 | 0.000 | 0.9992 | 0/8 |
| 3 | 9.24 | 2.61 | 0.169 | 0.9972 | 3/8 |
| 4 | 5.97 | 1.16 | 0.002 | 0.9988 | 2/8 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 3.65 | 0.43 | 8.6 |
| 1 | 2.65 | 0.54 | 4.9 |
| 2 | 0.73 | 0.17 | 4.4 |
| 3 | 2.61 | 0.47 | 5.5 |
| 4 | 1.16 | 0.17 | 7.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.2 | inf | 1/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.1 | inf | 0/8 | n/a | n/a | n/a |
| 0 | sim8 | 10.2 | inf | 2/8 | n/a | n/a | n/a |
| 0 | sim6 | 9.7 | inf | 0/8 | n/a | n/a | n/a |
| 0 | sim4 | 4.0 | inf | 0/8 | n/a | n/a | n/a |
| 0 | qat8 | 11.4 | inf | 1/8 | n/a | n/a | n/a |
| 1 | fp32 | 13.1 | inf | 0/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.8 | inf | 0/8 | n/a | n/a | n/a |
| 1 | sim8 | 7.4 | inf | 0/8 | n/a | n/a | n/a |
| 1 | sim6 | 1.7 | inf | 0/8 | n/a | n/a | n/a |
| 1 | sim4 | 23.9 | inf | 0/8 | n/a | n/a | n/a |
| 1 | qat8 | 14.2 | inf | 0/8 | n/a | n/a | n/a |
| 2 | fp32 | 4.0 | inf | 0/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.7 | inf | 0/8 | n/a | n/a | n/a |
| 2 | sim8 | 1.7 | inf | 0/8 | n/a | n/a | n/a |
| 2 | sim6 | 3.4 | inf | 0/8 | n/a | n/a | n/a |
| 2 | sim4 | 0.6 | inf | 0/8 | n/a | n/a | n/a |
| 2 | qat8 | 1.1 | inf | 0/8 | n/a | n/a | n/a |
| 3 | fp32 | 11.4 | inf | 0/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.8 | inf | 1/8 | n/a | n/a | n/a |
| 3 | sim8 | 6.8 | inf | 1/8 | n/a | n/a | n/a |
| 3 | sim6 | 11.9 | inf | 2/8 | n/a | n/a | n/a |
| 3 | sim4 | 8.0 | inf | 0/8 | n/a | n/a | n/a |
| 3 | qat8 | 3.4 | inf | 1/8 | n/a | n/a | n/a |
| 4 | fp32 | 4.0 | inf | 2/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.0 | inf | 1/8 | n/a | n/a | n/a |
| 4 | sim8 | 8.0 | inf | 1/8 | n/a | n/a | n/a |
| 4 | sim6 | 13.1 | inf | 1/8 | n/a | n/a | n/a |
| 4 | sim4 | 0.6 | inf | 0/8 | n/a | n/a | n/a |
| 4 | qat8 | 0.6 | inf | 1/8 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-055 frontier](sub-055_frontier.png)

## sub-056

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 7.15e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9970 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9959 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9968 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9962 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/20

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.50 | 0.62 | 0.452 | 0.9993 | 13/13 |
| 1 | 3.41 | 0.78 | 0.506 | 0.9991 | 13/13 |
| 2 | 2.68 | 0.65 | 0.415 | 0.9993 | 13/13 |
| 3 | 3.35 | 0.64 | 0.385 | 0.9993 | 13/13 |
| 4 | 2.77 | 0.53 | 0.475 | 0.9995 | 13/13 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.62 | 0.10 | 6.5 |
| 1 | 0.78 | 0.16 | 4.9 |
| 2 | 0.65 | 0.10 | 6.8 |
| 3 | 0.64 | 0.05 | 13.3 |
| 4 | 0.53 | 0.06 | 8.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 2.3 | 62.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.9 | 111.0 | 7/13 | 48.7 | 11.4 | n/a |
| 0 | sim8 | 4.6 | 74.0 | 11/13 | 13.5 | 15.0 | 16.3 |
| 0 | sim6 | 3.4 | inf | 4/13 | inf | n/a | n/a |
| 0 | sim4 | 0.8 | inf | 0/13 | inf | n/a | n/a |
| 0 | qat8 | 3.1 | 62.0 | 13/13 | 1.3 | 14.7 | 0.8 |
| 1 | fp32 | 3.8 | 34.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 9.6 | 47.0 | 13/13 | 26.2 | 15.5 | n/a |
| 1 | sim8 | 8.0 | 60.0 | 13/13 | 29.5 | 18.0 | n/a |
| 1 | sim6 | 2.3 | inf | 4/13 | inf | n/a | n/a |
| 1 | sim4 | 14.5 | inf | 2/13 | inf | n/a | n/a |
| 1 | qat8 | 3.1 | 52.0 | 12/13 | 14.5 | 11.3 | 3.2 |
| 2 | fp32 | 2.3 | 61.0 | 12/13 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.6 | 67.0 | 11/13 | 37.5 | 18.0 | 4.6 |
| 2 | sim8 | 4.2 | 66.0 | 11/13 | 19.0 | 16.0 | 3.8 |
| 2 | sim6 | 11.5 | inf | 1/13 | inf | n/a | n/a |
| 2 | sim4 | 0.8 | inf | 0/13 | inf | n/a | n/a |
| 2 | qat8 | 1.5 | 43.0 | 12/13 | -18.4 | 11.2 | -1.5 |
| 3 | fp32 | 1.1 | 40.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.1 | 74.0 | 11/13 | 34.0 | 12.0 | n/a |
| 3 | sim8 | 2.3 | 71.0 | 12/13 | 35.0 | 16.0 | n/a |
| 3 | sim6 | 0.8 | inf | 4/13 | inf | n/a | n/a |
| 3 | sim4 | 6.9 | inf | 0/13 | inf | n/a | n/a |
| 3 | qat8 | 3.8 | 40.0 | 13/13 | 61.0 | 75.0 | 2.7 |
| 4 | fp32 | 1.5 | 39.0 | 13/13 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.8 | 63.0 | 12/13 | 42.0 | 24.0 | n/a |
| 4 | sim8 | 4.2 | 66.0 | 12/13 | 51.0 | 32.0 | n/a |
| 4 | sim6 | 11.1 | inf | 4/13 | inf | n/a | n/a |
| 4 | sim4 | 2.7 | inf | 0/13 | inf | n/a | n/a |
| 4 | qat8 | 1.1 | 58.0 | 12/13 | 17.2 | 11.6 | 3.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-26.0', '-1.0', '-22.4', '-23.3', '15.0', '17.5', '5.0', '4.2', '1.0', '-25.0', '-21.4', '-22.3', '24.0', '3.0', '27.5', '0.0', '24.3', '-1.0', '26.0', '0.9']
95% band: (-25.525, 26.787499999999998)

![sub-056 frontier](sub-056_frontier.png)

## sub-060

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 7.15e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9722 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9888 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9670 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9822 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 6/20 [(1, 0, 0.9852), (3, 0, 0.9435), (3, 1, 0.9804), (3, 3, 0.9199), (1, 4, 0.9885), (3, 4, 0.9651)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 25.03 | 16.96 | 0.047 | 0.9868 | 5/25 |
| 1 | 10.15 | 3.51 | 0.013 | 0.9973 | 4/25 |
| 2 | 2.87 | 0.60 | 0.002 | 0.9987 | 1/25 |
| 3 | 29.83 | 24.39 | 0.058 | 0.9814 | 7/25 |
| 4 | 15.21 | 7.30 | 0.037 | 0.9945 | 6/25 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 16.96 | 1.40 | 12.1 |
| 1 | 3.51 | 0.58 | 6.1 |
| 2 | 0.60 | 0.12 | 4.8 |
| 3 | 24.39 | 1.24 | 19.7 |
| 4 | 7.30 | 1.05 | 6.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 33.7 | inf | 7/25 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 49.5 | inf | 12/25 | n/a | n/a | n/a |
| 0 | sim8 | 43.6 | inf | 11/25 | n/a | n/a | n/a |
| 0 | sim6 | 8.9 | inf | 1/25 | n/a | n/a | n/a |
| 0 | sim4 | 3.5 | inf | 0/25 | n/a | n/a | n/a |
| 0 | qat8 | 51.0 | inf | 11/25 | n/a | n/a | n/a |
| 1 | fp32 | 13.9 | inf | 7/25 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 33.7 | inf | 11/25 | n/a | n/a | n/a |
| 1 | sim8 | 33.2 | inf | 11/25 | n/a | n/a | n/a |
| 1 | sim6 | 8.4 | inf | 0/25 | n/a | n/a | n/a |
| 1 | sim4 | 5.9 | inf | 1/25 | n/a | n/a | n/a |
| 1 | qat8 | 22.8 | inf | 7/25 | n/a | n/a | n/a |
| 2 | fp32 | 3.0 | inf | 1/25 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 0/25 | n/a | n/a | n/a |
| 2 | sim8 | 0.0 | inf | 0/25 | n/a | n/a | n/a |
| 2 | sim6 | 8.4 | inf | 2/25 | n/a | n/a | n/a |
| 2 | sim4 | 2.0 | inf | 0/25 | n/a | n/a | n/a |
| 2 | qat8 | 24.3 | inf | 6/25 | n/a | n/a | n/a |
| 3 | fp32 | 29.7 | inf | 10/25 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 56.4 | inf | 3/25 | n/a | n/a | n/a |
| 3 | sim8 | 54.0 | inf | 4/25 | n/a | n/a | n/a |
| 3 | sim6 | 1.5 | inf | 0/25 | n/a | n/a | n/a |
| 3 | sim4 | 6.9 | inf | 1/25 | n/a | n/a | n/a |
| 3 | qat8 | 56.9 | inf | 12/25 | n/a | n/a | n/a |
| 4 | fp32 | 25.3 | inf | 7/25 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 52.0 | inf | 9/25 | n/a | n/a | n/a |
| 4 | sim8 | 47.5 | inf | 9/25 | n/a | n/a | n/a |
| 4 | sim6 | 3.0 | inf | 0/25 | n/a | n/a | n/a |
| 4 | sim4 | 9.4 | inf | 2/25 | n/a | n/a | n/a |
| 4 | qat8 | 30.7 | inf | 7/25 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-060 frontier](sub-060_frontier.png)

## sub-062

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9959 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9858 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9894 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9903 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 4/15 [(1, 1, 0.9802), (2, 1, 0.9847), (1, 3, 0.9797), (1, 4, 0.9831)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.62 | 1.84 | 0.000 | 0.9977 | 0/3 |
| 1 | 12.72 | 8.44 | 0.048 | 0.9910 | 1/3 |
| 2 | 4.50 | 3.06 | 0.000 | 0.9967 | 0/3 |
| 3 | 9.55 | 5.44 | 0.048 | 0.9949 | 1/3 |
| 4 | 8.66 | 4.71 | 0.143 | 0.9953 | 1/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.84 | 0.28 | 6.5 |
| 1 | 8.44 | 1.11 | 7.6 |
| 2 | 3.06 | 0.31 | 9.8 |
| 3 | 5.44 | 0.83 | 6.5 |
| 4 | 4.71 | 0.85 | 5.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.8 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.9 | inf | 0/3 | n/a | n/a | n/a |
| 0 | sim8 | 5.0 | inf | 0/3 | n/a | n/a | n/a |
| 0 | sim6 | 3.6 | inf | 0/3 | n/a | n/a | n/a |
| 0 | sim4 | 7.5 | inf | 0/3 | n/a | n/a | n/a |
| 0 | qat8 | 5.0 | inf | 0/3 | n/a | n/a | n/a |
| 1 | fp32 | 26.7 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 25.0 | inf | 0/3 | n/a | n/a | n/a |
| 1 | sim8 | 23.2 | inf | 0/3 | n/a | n/a | n/a |
| 1 | sim6 | 16.8 | inf | 0/3 | n/a | n/a | n/a |
| 1 | sim4 | 14.3 | inf | 0/3 | n/a | n/a | n/a |
| 1 | qat8 | 23.9 | inf | 0/3 | n/a | n/a | n/a |
| 2 | fp32 | 7.5 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 3.2 | inf | 0/3 | n/a | n/a | n/a |
| 2 | sim8 | 5.0 | inf | 0/3 | n/a | n/a | n/a |
| 2 | sim6 | 3.9 | inf | 0/3 | n/a | n/a | n/a |
| 2 | sim4 | 3.6 | inf | 0/3 | n/a | n/a | n/a |
| 2 | qat8 | 3.6 | inf | 0/3 | n/a | n/a | n/a |
| 3 | fp32 | 20.0 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 18.9 | inf | 0/3 | n/a | n/a | n/a |
| 3 | sim8 | 19.6 | inf | 0/3 | n/a | n/a | n/a |
| 3 | sim6 | 19.3 | inf | 0/3 | n/a | n/a | n/a |
| 3 | sim4 | 18.9 | inf | 0/3 | n/a | n/a | n/a |
| 3 | qat8 | 20.0 | inf | 0/3 | n/a | n/a | n/a |
| 4 | fp32 | 20.3 | inf | 0/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.1 | inf | 0/3 | n/a | n/a | n/a |
| 4 | sim8 | 7.5 | inf | 0/3 | n/a | n/a | n/a |
| 4 | sim6 | 7.1 | inf | 0/3 | n/a | n/a | n/a |
| 4 | sim4 | 9.3 | inf | 0/3 | n/a | n/a | n/a |
| 4 | qat8 | 8.9 | inf | 0/3 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-062 frontier](sub-062_frontier.png)

## sub-066

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 8.58e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9819 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/20 [(1, 3, 0.9665), (0, 4, 0.9889), (2, 4, 0.9887)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.61 | 1.27 | 0.000 | 0.9984 | 0/4 |
| 1 | 4.11 | 1.39 | 0.000 | 0.9983 | 0/4 |
| 2 | 4.58 | 1.42 | 0.000 | 0.9980 | 0/4 |
| 3 | 16.26 | 7.65 | 0.000 | 0.9942 | 0/4 |
| 4 | 6.24 | 1.82 | 0.000 | 0.9973 | 0/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.27 | 0.20 | 6.3 |
| 1 | 1.39 | 0.23 | 6.1 |
| 2 | 1.42 | 0.16 | 8.8 |
| 3 | 7.65 | 0.59 | 12.9 |
| 4 | 1.82 | 0.18 | 10.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.9 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.6 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 0.2 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim6 | 4.9 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 4.9 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 2.2 | inf | 0/4 | n/a | n/a | n/a |
| 1 | fp32 | 5.5 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.4 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim8 | 0.2 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim6 | 8.1 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim4 | 13.9 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 3.9 | inf | 0/4 | n/a | n/a | n/a |
| 2 | fp32 | 3.9 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 3.9 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim8 | 2.6 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim6 | 6.3 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 10.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 1.0 | inf | 0/4 | n/a | n/a | n/a |
| 3 | fp32 | 14.3 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.0 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim8 | 0.6 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim6 | 4.9 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim4 | 12.8 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 3.3 | inf | 0/4 | n/a | n/a | n/a |
| 4 | fp32 | 4.3 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.4 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim8 | 0.0 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim6 | 1.6 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim4 | 9.8 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 2.2 | inf | 0/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-066 frontier](sub-066_frontier.png)

## sub-068

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9970 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9913 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9966 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9972 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 2/15 [(0, 0, 0.9844), (0, 2, 0.9803)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.18 | 3.62 | 0.306 | 0.9960 | 2/3 |
| 1 | 2.62 | 1.24 | 0.373 | 0.9985 | 2/3 |
| 2 | 7.91 | 6.12 | 0.264 | 0.9934 | 1/3 |
| 3 | 3.32 | 1.04 | 0.310 | 0.9988 | 1/3 |
| 4 | 2.66 | 1.07 | 0.276 | 0.9987 | 1/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 3.62 | 0.49 | 7.4 |
| 1 | 1.24 | 0.15 | 8.2 |
| 2 | 6.12 | 0.17 | 36.1 |
| 3 | 1.04 | 0.09 | 11.0 |
| 4 | 1.07 | 0.17 | 6.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.8 | 33.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.5 | inf | 0/3 | inf | n/a | n/a |
| 0 | sim8 | 14.0 | 104.0 | 2/3 | 72.2 | 14.5 | n/a |
| 0 | sim6 | 4.1 | 100.0 | 2/3 | 64.8 | 7.5 | n/a |
| 0 | sim4 | 2.7 | inf | 1/3 | inf | n/a | n/a |
| 0 | qat8 | 17.2 | 32.0 | 2/3 | 24.0 | 17.1 | 4.5 |
| 1 | fp32 | 3.6 | 57.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.2 | 57.0 | 2/3 | -0.2 | 11.6 | -0.5 |
| 1 | sim8 | 4.1 | inf | 1/3 | inf | n/a | n/a |
| 1 | sim6 | 2.7 | inf | 1/3 | inf | n/a | n/a |
| 1 | sim4 | 5.4 | inf | 1/3 | inf | n/a | n/a |
| 1 | qat8 | 3.6 | inf | 1/3 | inf | n/a | n/a |
| 2 | fp32 | 4.1 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.5 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim8 | 4.1 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim6 | 4.1 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim4 | 2.3 | inf | 1/3 | n/a | n/a | n/a |
| 2 | qat8 | 4.1 | inf | 1/3 | n/a | n/a | n/a |
| 3 | fp32 | 2.3 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.1 | 78.0 | 2/3 | n/a | n/a | n/a |
| 3 | sim8 | 5.0 | inf | 1/3 | n/a | n/a | n/a |
| 3 | sim6 | 1.8 | inf | 1/3 | n/a | n/a | n/a |
| 3 | sim4 | 8.6 | inf | 1/3 | n/a | n/a | n/a |
| 3 | qat8 | 5.0 | 76.0 | 2/3 | n/a | n/a | n/a |
| 4 | fp32 | 4.1 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 15.8 | inf | 1/3 | n/a | n/a | n/a |
| 4 | sim8 | 4.5 | inf | 1/3 | n/a | n/a | n/a |
| 4 | sim6 | 1.8 | inf | 1/3 | n/a | n/a | n/a |
| 4 | sim4 | 9.5 | inf | 1/3 | n/a | n/a | n/a |
| 4 | qat8 | 4.1 | inf | 1/3 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['21.6', 'inf', 'inf', 'inf', '91.6', 'inf', 'inf', 'inf', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: (23.31537267080745, 89.82127329192548)

![sub-068 frontier](sub-068_frontier.png)

## sub-071

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 30/30 jobs; ONNX FP32 export max |logit diff| 1.29e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/30 [(0, 3, 0.9896)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.62 | 2.76 | 0.071 | 0.9970 | 2/6 |
| 1 | 5.21 | 2.77 | 0.042 | 0.9969 | 1/6 |
| 2 | 4.87 | 2.18 | 0.062 | 0.9976 | 2/6 |
| 3 | 4.95 | 2.45 | 0.043 | 0.9973 | 2/6 |
| 4 | 4.94 | 2.13 | 0.099 | 0.9976 | 3/6 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.76 | 0.36 | 7.6 |
| 1 | 2.77 | 0.37 | 7.5 |
| 2 | 2.18 | 0.30 | 7.3 |
| 3 | 2.45 | 0.34 | 7.1 |
| 4 | 2.13 | 0.33 | 6.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.7 | inf | 2/6 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.1 | inf | 0/6 | n/a | n/a | n/a |
| 0 | sim8 | 10.5 | inf | 0/6 | n/a | n/a | n/a |
| 0 | sim6 | 7.4 | inf | 0/6 | n/a | n/a | n/a |
| 0 | sim4 | 1.2 | inf | 0/6 | n/a | n/a | n/a |
| 0 | qat8 | 10.5 | inf | 0/6 | n/a | n/a | n/a |
| 1 | fp32 | 8.9 | inf | 1/6 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.9 | inf | 1/6 | n/a | n/a | n/a |
| 1 | sim8 | 3.6 | inf | 1/6 | n/a | n/a | n/a |
| 1 | sim6 | 7.3 | inf | 0/6 | n/a | n/a | n/a |
| 1 | sim4 | 2.0 | inf | 0/6 | n/a | n/a | n/a |
| 1 | qat8 | 8.0 | inf | 1/6 | n/a | n/a | n/a |
| 2 | fp32 | 7.1 | inf | 1/6 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.8 | inf | 0/6 | n/a | n/a | n/a |
| 2 | sim8 | 7.4 | inf | 0/6 | n/a | n/a | n/a |
| 2 | sim6 | 3.1 | inf | 0/6 | n/a | n/a | n/a |
| 2 | sim4 | 2.2 | inf | 0/6 | n/a | n/a | n/a |
| 2 | qat8 | 7.0 | inf | 0/6 | n/a | n/a | n/a |
| 3 | fp32 | 8.3 | inf | 1/6 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.8 | inf | 0/6 | n/a | n/a | n/a |
| 3 | sim8 | 6.8 | inf | 0/6 | n/a | n/a | n/a |
| 3 | sim6 | 5.7 | inf | 0/6 | n/a | n/a | n/a |
| 3 | sim4 | 3.8 | inf | 0/6 | n/a | n/a | n/a |
| 3 | qat8 | 7.1 | inf | 0/6 | n/a | n/a | n/a |
| 4 | fp32 | 8.0 | inf | 3/6 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.3 | inf | 0/6 | n/a | n/a | n/a |
| 4 | sim8 | 7.6 | inf | 0/6 | n/a | n/a | n/a |
| 4 | sim6 | 4.1 | inf | 0/6 | n/a | n/a | n/a |
| 4 | sim4 | 4.7 | inf | 0/6 | n/a | n/a | n/a |
| 4 | qat8 | 7.8 | inf | 0/6 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-071 frontier](sub-071_frontier.png)

## sub-072

Folds per seed: {0: 8, 1: 8, 2: 8, 3: 8, 4: 8}

- Early stopping fired in 40/40 jobs; ONNX FP32 export max |logit diff| 1.82e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9874 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9898 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9900 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 14/40 [(3, 0, 0.9818), (5, 0, 0.9863), (6, 0, 0.9879), (3, 1, 0.9258), (6, 1, 0.9828), (1, 2, 0.9873), (3, 2, 0.972), (5, 2, 0.9857), (6, 2, 0.9758), (3, 3, 0.9672), (5, 3, 0.9863), (6, 3, 0.9823), (5, 4, 0.989), (6, 4, 0.9886)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.97 | 2.74 | 0.370 | 0.9967 | 16/20 |
| 1 | 11.29 | 7.90 | 0.487 | 0.9888 | 17/20 |
| 2 | 8.98 | 4.90 | 0.400 | 0.9941 | 17/20 |
| 3 | 8.97 | 5.14 | 0.514 | 0.9935 | 19/20 |
| 4 | 4.89 | 1.95 | 0.460 | 0.9979 | 17/20 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.74 | 0.40 | 6.8 |
| 1 | 7.90 | 0.52 | 15.3 |
| 2 | 4.90 | 0.67 | 7.3 |
| 3 | 5.14 | 0.62 | 8.3 |
| 4 | 1.95 | 0.33 | 5.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.7 | 34.0 | 17/21 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 15.6 | inf | 4/21 | inf | n/a | n/a |
| 0 | sim8 | 13.3 | inf | 3/21 | inf | n/a | n/a |
| 0 | sim6 | 8.0 | inf | 2/21 | inf | n/a | n/a |
| 0 | sim4 | 4.9 | inf | 0/21 | inf | n/a | n/a |
| 0 | qat8 | 7.8 | 45.5 | 11/21 | 10.9 | 10.9 | n/a |
| 1 | fp32 | 12.4 | 30.5 | 18/21 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 14.8 | inf | 3/21 | inf | n/a | n/a |
| 1 | sim8 | 14.8 | inf | 3/21 | inf | n/a | n/a |
| 1 | sim6 | 9.3 | inf | 3/21 | inf | n/a | n/a |
| 1 | sim4 | 5.9 | inf | 0/21 | inf | n/a | n/a |
| 1 | qat8 | 7.4 | inf | 11/21 | inf | n/a | n/a |
| 2 | fp32 | 16.2 | 28.0 | 18/21 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.7 | inf | 1/21 | inf | n/a | n/a |
| 2 | sim8 | 9.5 | inf | 1/21 | inf | n/a | n/a |
| 2 | sim6 | 10.7 | inf | 0/21 | inf | n/a | n/a |
| 2 | sim4 | 4.9 | inf | 0/21 | inf | n/a | n/a |
| 2 | qat8 | 9.5 | 46.0 | 16/21 | 16.2 | 8.5 | n/a |
| 3 | fp32 | 14.8 | 24.5 | 19/21 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 15.0 | inf | 9/21 | inf | n/a | n/a |
| 3 | sim8 | 18.1 | inf | 9/21 | inf | n/a | n/a |
| 3 | sim6 | 14.7 | inf | 0/21 | inf | n/a | n/a |
| 3 | sim4 | 5.9 | inf | 0/21 | inf | n/a | n/a |
| 3 | qat8 | 12.9 | 42.0 | 14/21 | 16.6 | 10.9 | n/a |
| 4 | fp32 | 8.0 | 31.5 | 18/21 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.9 | inf | 5/21 | inf | n/a | n/a |
| 4 | sim8 | 6.1 | inf | 4/21 | inf | n/a | n/a |
| 4 | sim6 | 9.7 | inf | 2/21 | inf | n/a | n/a |
| 4 | sim4 | 6.9 | inf | 0/21 | inf | n/a | n/a |
| 4 | qat8 | 5.1 | 33.5 | 17/21 | -0.6 | 9.9 | -0.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-2.6', '-0.8', '-3.3', '-3.1', '1.9', '0.0', '-2.9', '-0.6', '2.1', '1.5', '-4.3', '0.5', '6.4', '5.3', '4.4', '4.6', '3.0', '0.5', '3.3', '0.2']
95% band: (-3.818482905982906, 5.880308493589742)

![sub-072 frontier](sub-072_frontier.png)

## sub-073

Folds per seed: {0: 26, 1: 26, 2: 26, 3: 26, 4: 26}

- Early stopping fired in 130/130 jobs; ONNX FP32 export max |logit diff| 4.22e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9900 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9880 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9894 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9877 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9882 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 42/130 [(0, 0, 0.9805), (10, 0, 0.9735), (15, 0, 0.9803), (24, 0, 0.9862), (3, 0, 0.9892), (6, 0, 0.9357), (8, 0, 0.9857), (0, 1, 0.9726), (10, 1, 0.9845), (13, 1, 0.9894), (15, 1, 0.9818), (17, 1, 0.9812), (22, 1, 0.9872), (23, 1, 0.9828), (24, 1, 0.9846), (6, 1, 0.8987), (0, 2, 0.9761), (10, 2, 0.9793), (17, 2, 0.9888), (22, 2, 0.9883), (23, 2, 0.983), (24, 2, 0.9891), (3, 2, 0.9879), (6, 2, 0.916), (8, 2, 0.9896), (0, 3, 0.9626), (10, 3, 0.9749), (14, 3, 0.9892), (15, 3, 0.9891), (17, 3, 0.9834), (23, 3, 0.9866), (5, 3, 1.0), (6, 3, 0.903), (8, 3, 0.9859), (0, 4, 0.9572), (10, 4, 0.9781), (15, 4, 0.9822), (17, 4, 0.9807), (24, 4, 0.988), (3, 4, 0.9896), (5, 4, 1.0), (6, 4, 0.9106)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 8.81 | 6.03 | 0.257 | 0.9938 | 44/75 |
| 1 | 10.63 | 8.28 | 0.283 | 0.9916 | 53/75 |
| 2 | 9.38 | 6.81 | 0.247 | 0.9932 | 55/75 |
| 3 | 10.96 | 8.64 | 0.250 | 0.9914 | 48/75 |
| 4 | 10.50 | 8.06 | 0.271 | 0.9921 | 45/75 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 6.03 | 0.56 | 10.8 |
| 1 | 8.28 | 0.55 | 15.1 |
| 2 | 6.81 | 0.48 | 14.2 |
| 3 | 8.64 | 0.57 | 15.1 |
| 4 | 8.06 | 0.54 | 15.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 13.4 | 53.0 | 45/74 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 7.2 | inf | 26/74 | inf | n/a | n/a |
| 0 | sim8 | 9.1 | inf | 27/74 | inf | n/a | n/a |
| 0 | sim6 | 11.8 | inf | 23/74 | inf | n/a | n/a |
| 0 | sim4 | 4.6 | inf | 6/74 | inf | n/a | n/a |
| 0 | qat8 | 11.5 | 138.0 | 37/74 | 58.5 | 10.6 | 15.1 |
| 1 | fp32 | 13.2 | 43.0 | 49/74 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 10.4 | inf | 31/74 | inf | n/a | n/a |
| 1 | sim8 | 11.1 | inf | 34/74 | inf | n/a | n/a |
| 1 | sim6 | 11.6 | inf | 28/74 | inf | n/a | n/a |
| 1 | sim4 | 8.6 | inf | 12/74 | inf | n/a | n/a |
| 1 | qat8 | 10.1 | 60.0 | 42/74 | 13.8 | 9.5 | n/a |
| 2 | fp32 | 11.5 | 49.0 | 47/74 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.9 | inf | 21/74 | inf | n/a | n/a |
| 2 | sim8 | 8.5 | inf | 22/74 | inf | n/a | n/a |
| 2 | sim6 | 11.4 | inf | 19/74 | inf | n/a | n/a |
| 2 | sim4 | 7.3 | inf | 8/74 | inf | n/a | n/a |
| 2 | qat8 | 10.4 | inf | 35/74 | inf | n/a | 13.9 |
| 3 | fp32 | 13.8 | 43.0 | 46/74 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 11.5 | inf | 37/74 | inf | n/a | n/a |
| 3 | sim8 | 12.8 | inf | 34/74 | inf | n/a | n/a |
| 3 | sim6 | 10.5 | inf | 27/74 | inf | n/a | n/a |
| 3 | sim4 | 8.1 | inf | 9/74 | inf | n/a | n/a |
| 3 | qat8 | 12.5 | 74.0 | 40/74 | 27.0 | 11.2 | 14.8 |
| 4 | fp32 | 12.9 | 48.0 | 43/74 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.7 | inf | 35/74 | inf | n/a | 13.3 |
| 4 | sim8 | 12.8 | inf | 34/74 | inf | n/a | 12.7 |
| 4 | sim6 | 11.3 | inf | 29/74 | inf | n/a | n/a |
| 4 | sim4 | 8.5 | inf | 10/74 | inf | n/a | n/a |
| 4 | qat8 | 12.3 | 87.0 | 38/74 | 35.7 | 11.5 | 11.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-10.5', '-7.6', '-9.0', '-5.8', '11.2', '2.9', '1.7', '4.6', '12.8', '1.1', '0.2', '0.0', '8.9', '-1.2', '1.7', '3.6', '7.4', '-3.9', '-1.6', '-2.6']
95% band: (-9.819170771756982, 12.039999999999997)

![sub-073 frontier](sub-073_frontier.png)

## sub-074

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 1.53e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9915 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9918 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/35 [(4, 0, 0.9872), (1, 1, 0.988), (4, 1, 0.9799), (4, 2, 0.9788), (4, 3, 0.9759), (0, 4, 0.9828), (4, 4, 0.9762)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.83 | 1.95 | 0.000 | 0.9977 | 0/9 |
| 1 | 7.74 | 4.74 | 0.122 | 0.9946 | 4/9 |
| 2 | 5.93 | 3.15 | 0.118 | 0.9960 | 2/9 |
| 3 | 5.89 | 3.62 | 0.084 | 0.9956 | 1/9 |
| 4 | 7.38 | 4.93 | 0.062 | 0.9943 | 2/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.95 | 0.29 | 6.7 |
| 1 | 4.74 | 0.49 | 9.6 |
| 2 | 3.15 | 0.43 | 7.3 |
| 3 | 3.62 | 0.37 | 9.7 |
| 4 | 4.93 | 0.43 | 11.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.0 | inf | 1/9 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.4 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim8 | 6.4 | inf | 1/9 | n/a | n/a | n/a |
| 0 | sim6 | 1.7 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim4 | 3.7 | inf | 0/9 | n/a | n/a | n/a |
| 0 | qat8 | 8.1 | inf | 1/9 | n/a | n/a | n/a |
| 1 | fp32 | 11.8 | inf | 2/9 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 7.8 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim8 | 8.2 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim6 | 7.1 | inf | 1/9 | n/a | n/a | n/a |
| 1 | sim4 | 7.9 | inf | 0/9 | n/a | n/a | n/a |
| 1 | qat8 | 10.1 | inf | 2/9 | n/a | n/a | n/a |
| 2 | fp32 | 10.4 | inf | 1/9 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.7 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim8 | 6.2 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim6 | 5.1 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim4 | 6.4 | inf | 1/9 | n/a | n/a | n/a |
| 2 | qat8 | 12.7 | inf | 2/9 | n/a | n/a | n/a |
| 3 | fp32 | 9.0 | inf | 1/9 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 9.5 | inf | 1/9 | n/a | n/a | n/a |
| 3 | sim8 | 8.4 | inf | 1/9 | n/a | n/a | n/a |
| 3 | sim6 | 5.3 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim4 | 9.6 | inf | 0/9 | n/a | n/a | n/a |
| 3 | qat8 | 8.2 | inf | 3/9 | n/a | n/a | n/a |
| 4 | fp32 | 10.4 | inf | 1/9 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 5.9 | inf | 1/9 | n/a | n/a | n/a |
| 4 | sim8 | 8.4 | inf | 1/9 | n/a | n/a | n/a |
| 4 | sim6 | 8.4 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim4 | 5.4 | inf | 1/9 | n/a | n/a | n/a |
| 4 | qat8 | 11.0 | inf | 1/9 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-074 frontier](sub-074_frontier.png)

## sub-076

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 7.15e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9958 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/15 [(2, 0, 0.9898), (1, 1, 0.9896), (2, 2, 0.9896)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.43 | 2.15 | 0.439 | 0.9976 | 3/3 |
| 1 | 6.36 | 3.05 | 0.406 | 0.9964 | 3/3 |
| 2 | 5.16 | 2.09 | 0.456 | 0.9976 | 3/3 |
| 3 | 4.07 | 1.41 | 0.467 | 0.9984 | 3/3 |
| 4 | 3.64 | 1.19 | 0.322 | 0.9987 | 2/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.15 | 0.36 | 6.0 |
| 1 | 3.05 | 0.40 | 7.5 |
| 2 | 2.09 | 0.35 | 6.0 |
| 3 | 1.41 | 0.35 | 4.0 |
| 4 | 1.19 | 0.25 | 4.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.6 | 26.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.0 | inf | 1/3 | inf | n/a | n/a |
| 0 | sim8 | 7.3 | 19.0 | 3/3 | -7.5 | 11.1 | -5.9 |
| 0 | sim6 | 5.9 | 9.0 | 2/3 | -17.9 | 10.2 | n/a |
| 0 | sim4 | 10.8 | inf | 1/3 | inf | n/a | n/a |
| 0 | qat8 | 10.0 | 51.0 | 2/3 | 25.6 | 13.2 | 28.0 |
| 1 | fp32 | 9.7 | 18.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.9 | 54.0 | 2/3 | 33.5 | 8.0 | 17.7 |
| 1 | sim8 | 5.4 | 53.0 | 2/3 | 33.1 | 8.2 | 18.5 |
| 1 | sim6 | 6.2 | 57.0 | 2/3 | 37.1 | 8.3 | n/a |
| 1 | sim4 | 11.1 | inf | 0/3 | inf | n/a | n/a |
| 1 | qat8 | 9.7 | 13.0 | 3/3 | -5.0 | 12.0 | -5.3 |
| 2 | fp32 | 8.4 | 31.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.9 | 18.0 | 3/3 | -14.6 | 9.8 | n/a |
| 2 | sim8 | 5.4 | 19.0 | 3/3 | -12.9 | 10.2 | n/a |
| 2 | sim6 | 4.6 | 10.0 | 2/3 | -22.6 | 8.7 | n/a |
| 2 | sim4 | 4.6 | inf | 0/3 | inf | n/a | n/a |
| 2 | qat8 | 7.8 | 52.0 | 2/3 | 19.6 | 11.7 | 18.1 |
| 3 | fp32 | 8.4 | 21.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.7 | 21.0 | 3/3 | -1.0 | 10.0 | -3.8 |
| 3 | sim8 | 5.9 | 21.0 | 3/3 | -1.0 | 10.0 | -4.9 |
| 3 | sim6 | 6.2 | 52.0 | 2/3 | 30.4 | 10.7 | n/a |
| 3 | sim4 | 7.0 | inf | 0/3 | inf | n/a | n/a |
| 3 | qat8 | 8.4 | 10.0 | 3/3 | -11.0 | 12.0 | -6.7 |
| 4 | fp32 | 5.9 | 30.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.0 | inf | 1/3 | inf | n/a | n/a |
| 4 | sim8 | 4.6 | inf | 1/3 | inf | n/a | n/a |
| 4 | sim6 | 1.9 | inf | 1/3 | inf | n/a | n/a |
| 4 | sim4 | 4.6 | inf | 0/3 | inf | n/a | n/a |
| 4 | qat8 | 4.0 | inf | 1/3 | inf | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['3.7', '4.9', '-5.4', '2.3', '7.7', '12.6', '1.2', '10.0', '-2.9', '1.6', '-10.0', '-2.5', '7.1', '11.6', '10.0', '7.5', '16.9', '23.6', '2.3', '-5.4']
95% band: (-7.815000000000001, 20.40681818181817)

![sub-076 frontier](sub-076_frontier.png)

## sub-077

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9907 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9899 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 4/20 [(2, 0, 0.9865), (2, 1, 0.9732), (2, 3, 0.9754), (2, 4, 0.9854)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.22 | 2.17 | 0.004 | 0.9980 | 1/9 |
| 1 | 8.41 | 4.09 | 0.000 | 0.9954 | 0/9 |
| 2 | 5.73 | 2.58 | 0.000 | 0.9968 | 0/9 |
| 3 | 9.30 | 4.37 | 0.000 | 0.9948 | 0/9 |
| 4 | 5.26 | 1.30 | 0.000 | 0.9987 | 0/9 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.17 | 0.42 | 5.2 |
| 1 | 4.09 | 0.47 | 8.7 |
| 2 | 2.58 | 0.31 | 8.4 |
| 3 | 4.37 | 0.52 | 8.4 |
| 4 | 1.30 | 0.29 | 4.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.1 | inf | 0/9 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.9 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim8 | 3.9 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim6 | 10.5 | inf | 0/9 | n/a | n/a | n/a |
| 0 | sim4 | 6.6 | inf | 0/9 | n/a | n/a | n/a |
| 0 | qat8 | 7.8 | inf | 0/9 | n/a | n/a | n/a |
| 1 | fp32 | 11.3 | inf | 0/9 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.6 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim8 | 7.4 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim6 | 15.6 | inf | 0/9 | n/a | n/a | n/a |
| 1 | sim4 | 9.3 | inf | 0/9 | n/a | n/a | n/a |
| 1 | qat8 | 6.2 | inf | 0/9 | n/a | n/a | n/a |
| 2 | fp32 | 7.4 | inf | 0/9 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 12.9 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim8 | 11.7 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim6 | 5.5 | inf | 0/9 | n/a | n/a | n/a |
| 2 | sim4 | 5.8 | inf | 0/9 | n/a | n/a | n/a |
| 2 | qat8 | 12.1 | inf | 0/9 | n/a | n/a | n/a |
| 3 | fp32 | 12.5 | inf | 0/9 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.2 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim8 | 1.2 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim6 | 13.6 | inf | 0/9 | n/a | n/a | n/a |
| 3 | sim4 | 13.2 | inf | 0/9 | n/a | n/a | n/a |
| 3 | qat8 | 8.2 | inf | 0/9 | n/a | n/a | n/a |
| 4 | fp32 | 7.0 | inf | 0/9 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 7.0 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim8 | 1.2 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim6 | 23.0 | inf | 0/9 | n/a | n/a | n/a |
| 4 | sim4 | 12.1 | inf | 0/9 | n/a | n/a | n/a |
| 4 | qat8 | 3.1 | inf | 0/9 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-077 frontier](sub-077_frontier.png)

## sub-079

Folds per seed: {0: 9, 1: 9, 2: 9, 3: 9, 4: 9}

- Early stopping fired in 45/45 jobs; ONNX FP32 export max |logit diff| 2.00e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9918 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/45 [(3, 0, 0.9863), (6, 0, 0.9809), (6, 1, 0.99), (3, 2, 0.9881), (6, 2, 0.9802), (3, 3, 0.9837), (6, 3, 0.9671), (3, 4, 0.98), (6, 4, 0.9854)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.39 | 1.91 | 0.154 | 0.9976 | 3/15 |
| 1 | 5.06 | 1.78 | 0.149 | 0.9980 | 4/15 |
| 2 | 6.03 | 2.38 | 0.149 | 0.9972 | 4/15 |
| 3 | 7.49 | 3.16 | 0.051 | 0.9959 | 3/15 |
| 4 | 6.07 | 2.15 | 0.101 | 0.9974 | 4/15 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.91 | 0.34 | 5.7 |
| 1 | 1.78 | 0.28 | 6.3 |
| 2 | 2.38 | 0.37 | 6.5 |
| 3 | 3.16 | 0.51 | 6.2 |
| 4 | 2.15 | 0.39 | 5.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.0 | inf | 4/15 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.0 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim8 | 1.5 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim6 | 5.5 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim4 | 1.3 | inf | 1/15 | n/a | n/a | n/a |
| 0 | qat8 | 2.5 | inf | 3/15 | n/a | n/a | n/a |
| 1 | fp32 | 6.8 | inf | 4/15 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.8 | inf | 0/15 | n/a | n/a | n/a |
| 1 | sim8 | 5.3 | inf | 0/15 | n/a | n/a | n/a |
| 1 | sim6 | 9.8 | inf | 0/15 | n/a | n/a | n/a |
| 1 | sim4 | 1.5 | inf | 0/15 | n/a | n/a | n/a |
| 1 | qat8 | 1.5 | inf | 3/15 | n/a | n/a | n/a |
| 2 | fp32 | 8.8 | inf | 6/15 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.1 | inf | 2/15 | n/a | n/a | n/a |
| 2 | sim8 | 9.6 | inf | 1/15 | n/a | n/a | n/a |
| 2 | sim6 | 3.3 | inf | 0/15 | n/a | n/a | n/a |
| 2 | sim4 | 0.3 | inf | 0/15 | n/a | n/a | n/a |
| 2 | qat8 | 10.8 | inf | 4/15 | n/a | n/a | n/a |
| 3 | fp32 | 12.3 | inf | 3/15 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.8 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim8 | 5.5 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim6 | 12.6 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim4 | 1.8 | inf | 1/15 | n/a | n/a | n/a |
| 3 | qat8 | 6.5 | inf | 6/15 | n/a | n/a | n/a |
| 4 | fp32 | 9.3 | inf | 4/15 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.8 | inf | 1/15 | n/a | n/a | n/a |
| 4 | sim8 | 7.3 | inf | 2/15 | n/a | n/a | n/a |
| 4 | sim6 | 5.0 | inf | 0/15 | n/a | n/a | n/a |
| 4 | sim4 | 1.0 | inf | 1/15 | n/a | n/a | n/a |
| 4 | qat8 | 1.8 | inf | 4/15 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-079 frontier](sub-079_frontier.png)

## sub-080

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 1.42e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/35 [(6, 0, 0.9877), (5, 1, 0.988), (6, 1, 0.9873), (2, 2, 0.989), (5, 2, 0.9882), (6, 2, 0.9878), (5, 4, 0.9889)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.39 | 1.49 | 0.110 | 0.9982 | 3/8 |
| 1 | 5.30 | 2.07 | 0.089 | 0.9973 | 2/8 |
| 2 | 5.96 | 2.74 | 0.095 | 0.9965 | 2/8 |
| 3 | 4.44 | 1.48 | 0.070 | 0.9983 | 2/8 |
| 4 | 4.73 | 1.65 | 0.125 | 0.9981 | 3/8 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.49 | 0.21 | 6.9 |
| 1 | 2.07 | 0.30 | 6.8 |
| 2 | 2.74 | 0.29 | 9.4 |
| 3 | 1.48 | 0.21 | 7.1 |
| 4 | 1.65 | 0.25 | 6.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 5.1 | 45.0 | 7/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.4 | inf | 1/8 | inf | n/a | n/a |
| 0 | sim8 | 4.5 | inf | 0/8 | inf | n/a | n/a |
| 0 | sim6 | 6.4 | inf | 0/8 | inf | n/a | n/a |
| 0 | sim4 | 13.7 | inf | 0/8 | inf | n/a | n/a |
| 0 | qat8 | 5.6 | inf | 3/8 | inf | n/a | n/a |
| 1 | fp32 | 7.3 | 52.5 | 5/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.9 | inf | 0/8 | inf | n/a | n/a |
| 1 | sim8 | 4.0 | inf | 1/8 | inf | n/a | n/a |
| 1 | sim6 | 4.5 | inf | 0/8 | inf | n/a | n/a |
| 1 | sim4 | 1.4 | inf | 0/8 | inf | n/a | n/a |
| 1 | qat8 | 7.2 | inf | 1/8 | inf | n/a | n/a |
| 2 | fp32 | 7.0 | 53.0 | 6/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.1 | inf | 1/8 | inf | n/a | n/a |
| 2 | sim8 | 7.5 | inf | 1/8 | inf | n/a | n/a |
| 2 | sim6 | 7.3 | inf | 0/8 | inf | n/a | n/a |
| 2 | sim4 | 0.8 | inf | 0/8 | inf | n/a | n/a |
| 2 | qat8 | 8.9 | inf | 3/8 | inf | n/a | n/a |
| 3 | fp32 | 5.0 | 49.5 | 6/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 8.7 | inf | 2/8 | inf | n/a | n/a |
| 3 | sim8 | 7.2 | inf | 3/8 | inf | n/a | n/a |
| 3 | sim6 | 3.6 | inf | 0/8 | inf | n/a | n/a |
| 3 | sim4 | 7.2 | inf | 0/8 | inf | n/a | n/a |
| 3 | qat8 | 7.0 | inf | 3/8 | inf | n/a | n/a |
| 4 | fp32 | 5.9 | 51.5 | 6/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.0 | inf | 2/8 | inf | n/a | n/a |
| 4 | sim8 | 7.2 | inf | 3/8 | inf | n/a | n/a |
| 4 | sim6 | 5.0 | inf | 0/8 | inf | n/a | n/a |
| 4 | sim4 | 14.8 | inf | 0/8 | inf | n/a | n/a |
| 4 | qat8 | 5.9 | inf | 3/8 | inf | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['10.0', '10.2', '4.4', '6.9', '-8.7', '0.4', '-4.0', '-2.6', '-9.0', '-0.2', '-4.4', '-2.7', '-4.1', '5.8', '5.9', '2.5', '-6.9', '2.5', '2.8', '-2.4']
95% band: (-8.888586956521738, 10.0984375)

![sub-080 frontier](sub-080_frontier.png)

## sub-081

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 5.25e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 4/20 [(3, 0, 0.9878), (3, 1, 0.9894), (3, 2, 0.9896), (3, 3, 0.9893)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.95 | 2.51 | 0.810 | 0.9971 | 4/4 |
| 1 | 5.58 | 2.12 | 0.863 | 0.9976 | 4/4 |
| 2 | 4.84 | 2.03 | 0.813 | 0.9977 | 4/4 |
| 3 | 6.24 | 2.96 | 0.850 | 0.9967 | 4/4 |
| 4 | 5.80 | 1.98 | 0.766 | 0.9978 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.51 | 0.28 | 9.0 |
| 1 | 2.12 | 0.32 | 6.7 |
| 2 | 2.03 | 0.27 | 7.6 |
| 3 | 2.96 | 0.32 | 9.3 |
| 4 | 1.98 | 0.36 | 5.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.7 | 12.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.3 | 11.5 | 3/4 | -1.7 | 10.6 | -2.4 |
| 0 | sim8 | 6.0 | 11.5 | 4/4 | -1.3 | 11.4 | -2.0 |
| 0 | sim6 | 3.8 | 11.5 | 4/4 | -2.8 | 8.3 | -3.5 |
| 0 | sim4 | 13.6 | inf | 1/4 | inf | n/a | n/a |
| 0 | qat8 | 6.5 | 12.0 | 4/4 | -0.6 | 11.8 | -1.0 |
| 1 | fp32 | 7.7 | 11.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.2 | 10.5 | 4/4 | -1.0 | 11.1 | -2.2 |
| 1 | sim8 | 6.2 | 10.5 | 4/4 | -0.9 | 11.1 | -2.3 |
| 1 | sim6 | 2.4 | 11.0 | 3/4 | -2.7 | 7.8 | -5.3 |
| 1 | sim4 | 5.7 | inf | 2/4 | inf | n/a | n/a |
| 1 | qat8 | 7.4 | 10.0 | 4/4 | -1.1 | 11.9 | -1.7 |
| 2 | fp32 | 6.5 | 10.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.3 | 10.0 | 4/4 | -0.5 | 10.9 | -1.2 |
| 2 | sim8 | 5.5 | 9.5 | 4/4 | -0.8 | 11.3 | -1.4 |
| 2 | sim6 | 5.5 | 12.0 | 4/4 | 1.4 | 10.9 | 2.4 |
| 2 | sim4 | 5.7 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 5.7 | 10.5 | 4/4 | 0.2 | 11.5 | 0.7 |
| 3 | fp32 | 7.7 | 10.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.0 | 10.5 | 4/4 | -1.5 | 9.1 | -2.6 |
| 3 | sim8 | 6.5 | 10.0 | 4/4 | -1.1 | 10.8 | -1.6 |
| 3 | sim6 | 8.1 | 11.5 | 4/4 | 1.4 | 12.7 | 2.5 |
| 3 | sim4 | 4.3 | inf | 1/4 | inf | n/a | n/a |
| 3 | qat8 | 7.2 | 10.0 | 4/4 | -0.7 | 11.6 | -1.1 |
| 4 | fp32 | 8.6 | 10.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 5.0 | 37.5 | 3/4 | 25.0 | 7.9 | n/a |
| 4 | sim8 | 5.7 | 10.5 | 3/4 | -1.2 | 9.6 | -2.9 |
| 4 | sim6 | 5.5 | 10.5 | 4/4 | -1.1 | 9.8 | -3.1 |
| 4 | sim4 | 5.3 | inf | 1/4 | inf | n/a | n/a |
| 4 | qat8 | 7.9 | 10.5 | 4/4 | -0.2 | 11.5 | -0.7 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-0.8', '-2.6', '-1.2', '-0.9', '0.9', '-1.3', '-0.5', '0.0', '2.7', '1.8', '1.5', '1.7', '1.4', '0.5', '-0.8', '0.5', '0.9', '0.2', '-1.1', '-0.6']
95% band: (-1.9874999999999998, 2.264102564102563)

![sub-081 frontier](sub-081_frontier.png)

## sub-084

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 8.82e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/20 [(2, 1, 0.9882)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.51 | 2.75 | 0.342 | 0.9970 | 3/4 |
| 1 | 4.90 | 3.68 | 0.421 | 0.9960 | 3/4 |
| 2 | 3.77 | 2.27 | 0.378 | 0.9975 | 3/4 |
| 3 | 4.09 | 2.42 | 0.418 | 0.9973 | 3/4 |
| 4 | 4.00 | 2.27 | 0.407 | 0.9975 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.75 | 0.42 | 6.6 |
| 1 | 3.68 | 0.42 | 8.8 |
| 2 | 2.27 | 0.40 | 5.7 |
| 3 | 2.42 | 0.45 | 5.3 |
| 4 | 2.27 | 0.33 | 6.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.0 | 37.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.0 | inf | 2/4 | inf | n/a | n/a |
| 0 | sim8 | 10.0 | 127.0 | 3/4 | 90.0 | 12.0 | 13.9 |
| 0 | sim6 | 7.4 | inf | 0/4 | inf | n/a | n/a |
| 0 | sim4 | 4.8 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 8.7 | 25.5 | 3/4 | -11.9 | 10.8 | -7.4 |
| 1 | fp32 | 10.0 | 31.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 7.9 | inf | 2/4 | inf | n/a | n/a |
| 1 | sim8 | 8.3 | inf | 2/4 | inf | n/a | n/a |
| 1 | sim6 | 8.7 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 8.7 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 8.7 | 29.5 | 3/4 | -3.4 | 10.9 | -3.9 |
| 2 | fp32 | 9.6 | 29.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.6 | inf | 2/4 | inf | n/a | n/a |
| 2 | sim8 | 6.1 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim6 | 8.7 | inf | 0/4 | inf | n/a | n/a |
| 2 | sim4 | 2.2 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 10.0 | 23.5 | 3/4 | -5.6 | 12.5 | -6.4 |
| 3 | fp32 | 10.9 | 34.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 10.9 | inf | 2/4 | inf | n/a | n/a |
| 3 | sim8 | 10.0 | 39.5 | 3/4 | 4.8 | 11.3 | 8.2 |
| 3 | sim6 | 4.8 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim4 | 7.0 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 8.7 | 28.5 | 3/4 | -11.6 | 9.8 | -6.1 |
| 4 | fp32 | 7.9 | 33.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 7.4 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim8 | 9.6 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim6 | 4.8 | inf | 0/4 | inf | n/a | n/a |
| 4 | sim4 | 7.0 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 8.3 | 22.0 | 3/4 | -11.2 | 12.4 | -6.1 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-5.5', '-8.3', '-2.1', '-4.5', '5.5', '-2.8', '3.4', '1.0', '7.9', '3.0', '6.2', '3.7', '1.0', '-3.3', '-6.5', '-2.4', '3.1', '1.0', '-3.2', '2.6']
95% band: (-7.4624999999999995, 7.091666666666664)

![sub-084 frontier](sub-084_frontier.png)

## sub-085

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 13/15 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/15 [(0, 1, 0.9897), (1, 2, 0.9866), (1, 4, 0.9898)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.06 | 2.72 | 0.222 | 0.9970 | 1/3 |
| 1 | 6.13 | 3.45 | 0.347 | 0.9961 | 2/3 |
| 2 | 7.33 | 3.26 | 0.204 | 0.9964 | 1/3 |
| 3 | 4.38 | 1.95 | 0.329 | 0.9978 | 2/3 |
| 4 | 6.28 | 3.86 | 0.287 | 0.9957 | 2/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.72 | 0.25 | 10.9 |
| 1 | 3.45 | 0.45 | 7.7 |
| 2 | 3.26 | 0.48 | 6.7 |
| 3 | 1.95 | 0.30 | 6.4 |
| 4 | 3.86 | 0.72 | 5.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.0 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.4 | inf | 1/3 | n/a | n/a | n/a |
| 0 | sim8 | 6.9 | inf | 1/3 | n/a | n/a | n/a |
| 0 | sim6 | 1.3 | inf | 1/3 | n/a | n/a | n/a |
| 0 | sim4 | 1.7 | inf | 1/3 | n/a | n/a | n/a |
| 0 | qat8 | 6.4 | inf | 1/3 | n/a | n/a | n/a |
| 1 | fp32 | 10.7 | 30.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 12.4 | inf | 1/3 | inf | n/a | n/a |
| 1 | sim8 | 9.0 | inf | 1/3 | inf | n/a | n/a |
| 1 | sim6 | 12.0 | inf | 1/3 | inf | n/a | n/a |
| 1 | sim4 | 2.1 | inf | 1/3 | inf | n/a | n/a |
| 1 | qat8 | 10.7 | inf | 1/3 | inf | n/a | n/a |
| 2 | fp32 | 11.6 | inf | 1/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.0 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim8 | 11.6 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim6 | 8.2 | inf | 1/3 | n/a | n/a | n/a |
| 2 | sim4 | 6.9 | 80.0 | 2/3 | n/a | n/a | n/a |
| 2 | qat8 | 11.2 | inf | 1/3 | n/a | n/a | n/a |
| 3 | fp32 | 7.3 | 31.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.0 | 30.0 | 2/3 | -1.4 | 11.2 | -1.9 |
| 3 | sim8 | 6.4 | 30.0 | 2/3 | -1.3 | 11.5 | -1.5 |
| 3 | sim6 | 5.6 | 28.0 | 2/3 | -3.6 | 10.9 | -1.7 |
| 3 | sim4 | 4.3 | 79.0 | 2/3 | 46.0 | 8.0 | n/a |
| 3 | qat8 | 8.2 | 31.0 | 2/3 | 0.4 | 12.8 | 0.9 |
| 4 | fp32 | 17.2 | 32.0 | 2/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.2 | 33.0 | 2/3 | -1.1 | 7.9 | -3.2 |
| 4 | sim8 | 15.9 | 33.0 | 2/3 | 0.6 | 11.3 | 2.4 |
| 4 | sim6 | 14.6 | 27.0 | 2/3 | -5.8 | 10.5 | n/a |
| 4 | sim4 | 2.6 | 39.0 | 2/3 | 3.0 | 4.0 | n/a |
| 4 | qat8 | 17.6 | 31.0 | 2/3 | -0.7 | 12.6 | -1.1 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'inf', 'inf', '-0.1', 'inf', 'n/a', 'n/a', 'n/a', 'n/a', 'inf', 'inf', 'inf', 'inf', 'inf', '-4.2', '-1.2', '-3.5']
95% band: (-4.12870813397129, -0.22490601503759367)

![sub-085 frontier](sub-085_frontier.png)

## sub-086

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 7.15e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 2/20 [(3, 0, 0.9855), (3, 3, 0.988)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.43 | 1.77 | 0.102 | 0.9980 | 3/4 |
| 1 | 5.00 | 1.92 | 0.119 | 0.9979 | 2/4 |
| 2 | 4.60 | 1.71 | 0.105 | 0.9981 | 3/4 |
| 3 | 5.31 | 2.00 | 0.162 | 0.9978 | 3/4 |
| 4 | 4.79 | 0.82 | 0.149 | 0.9991 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.77 | 0.19 | 9.3 |
| 1 | 1.92 | 0.15 | 13.2 |
| 2 | 1.71 | 0.28 | 6.1 |
| 3 | 2.00 | 0.26 | 7.7 |
| 4 | 0.82 | 0.18 | 4.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.6 | inf | 2/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 1.6 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 4.0 | inf | 1/4 | n/a | n/a | n/a |
| 0 | sim6 | 2.4 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 7.0 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 6.7 | inf | 2/4 | n/a | n/a | n/a |
| 1 | fp32 | 3.5 | 72.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.1 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim8 | 1.6 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim6 | 6.7 | inf | 0/4 | inf | n/a | n/a |
| 1 | sim4 | 3.8 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 4.6 | inf | 2/4 | inf | n/a | n/a |
| 2 | fp32 | 6.7 | 73.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.9 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim8 | 5.9 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim6 | 4.6 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim4 | 5.9 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 6.5 | 76.0 | 3/4 | 2.8 | 11.8 | 3.0 |
| 3 | fp32 | 6.2 | 64.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.5 | inf | 1/4 | inf | n/a | n/a |
| 3 | sim8 | 6.7 | inf | 1/4 | inf | n/a | n/a |
| 3 | sim6 | 4.6 | inf | 0/4 | inf | n/a | n/a |
| 3 | sim4 | 6.2 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 6.2 | inf | 2/4 | inf | n/a | n/a |
| 4 | fp32 | 4.3 | 47.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.4 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim8 | 2.4 | inf | 1/4 | inf | n/a | n/a |
| 4 | sim6 | 6.7 | inf | 0/4 | inf | n/a | n/a |
| 4 | sim4 | 6.5 | inf | 1/4 | inf | n/a | n/a |
| 4 | qat8 | 5.1 | inf | 2/4 | inf | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'inf', '4.0', '0.5', '-24.0', 'inf', '-2.8', '-8.7', '-26.9', 'inf', '6.1', '9.1', '-18.2', 'inf', '24.9', '28.6', '24.5']
95% band: (-26.1025, 27.60848214285714)

![sub-086 frontier](sub-086_frontier.png)

## sub-087

Folds per seed: {0: 24, 1: 24, 2: 24, 3: 24, 4: 24}

- Early stopping fired in 120/120 jobs; ONNX FP32 export max |logit diff| 4.20e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9716 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9764 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9686 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9710 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9559 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 59/120 [(11, 0, 0.9883), (12, 0, 0.973), (13, 0, 1.0), (16, 0, 0.9828), (17, 0, 0.9764), (21, 0, 0.9872), (22, 0, 1.0), (2, 0, 0.9617), (3, 0, 1.0), (6, 0, 0.5932), (8, 0, 1.0), (9, 0, 0.99), (12, 1, 0.9765), (14, 1, 0.9858), (16, 1, 0.9862), (17, 1, 0.9886), (21, 1, 0.9746), (22, 1, 1.0), (2, 1, 0.9459), (3, 1, 1.0), (6, 1, 0.7052), (9, 1, 0.99), (12, 2, 0.9788), (13, 2, 1.0), (14, 2, 0.9751), (16, 2, 0.9862), (17, 2, 0.984), (18, 2, 1.0), (19, 2, 0.989), (22, 2, 1.0), (2, 2, 0.9544), (3, 2, 1.0), (6, 2, 0.5311), (11, 3, 0.9536), (12, 3, 0.9624), (13, 3, 1.0), (14, 3, 0.9879), (16, 3, 0.9897), (17, 3, 0.9848), (19, 3, 0.9872), (21, 3, 0.9794), (2, 3, 0.9626), (3, 3, 1.0), (4, 3, 1.0), (5, 3, 1.0), (6, 3, 0.6257), (8, 3, 1.0), (11, 4, 0.9821), (12, 4, 0.9802), (13, 4, 1.0), (14, 4, 0.9672), (16, 4, 0.9828), (17, 4, 0.9784), (21, 4, 0.9514), (22, 4, 1.0), (2, 4, 0.964), (4, 4, 1.0), (6, 4, 0.3139), (9, 4, 0.9863)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 23.78 | 20.52 | 0.470 | 0.9797 | 34/42 |
| 1 | 19.80 | 15.04 | 0.482 | 0.9851 | 38/42 |
| 2 | 27.29 | 24.07 | 0.467 | 0.9762 | 36/42 |
| 3 | 25.27 | 20.95 | 0.489 | 0.9792 | 38/42 |
| 4 | 38.29 | 35.27 | 0.456 | 0.9651 | 33/42 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 20.52 | 0.82 | 25.1 |
| 1 | 15.04 | 0.72 | 20.9 |
| 2 | 24.07 | 0.67 | 35.8 |
| 3 | 20.95 | 0.86 | 24.2 |
| 4 | 35.27 | 0.91 | 38.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 19.6 | 10.0 | 34/42 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 18.5 | 75.0 | 22/42 | 56.1 | 11.0 | n/a |
| 0 | sim8 | 17.3 | 21.0 | 27/42 | 10.0 | 9.3 | 16.1 |
| 0 | sim6 | 24.2 | inf | 16/42 | inf | n/a | n/a |
| 0 | sim4 | 15.0 | inf | 7/42 | inf | n/a | n/a |
| 0 | qat8 | 21.9 | 10.0 | 37/42 | 2.2 | 14.0 | 2.3 |
| 1 | fp32 | 17.3 | 10.0 | 35/42 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 25.4 | 30.0 | 23/42 | inf | n/a | n/a |
| 1 | sim8 | 21.9 | 28.5 | 25/42 | 50.8 | 27.0 | 36.4 |
| 1 | sim6 | 8.1 | inf | 6/42 | inf | n/a | n/a |
| 1 | sim4 | 0.0 | inf | 1/42 | inf | n/a | n/a |
| 1 | qat8 | 12.7 | 11.0 | 36/42 | -1.0 | 10.0 | -2.3 |
| 2 | fp32 | 16.1 | 10.5 | 36/42 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 24.2 | 14.0 | 34/42 | 23.0 | 20.0 | 15.6 |
| 2 | sim8 | 26.5 | 14.0 | 34/42 | 20.0 | 20.0 | 15.9 |
| 2 | sim6 | 18.5 | inf | 15/42 | inf | n/a | n/a |
| 2 | sim4 | 1.2 | inf | 1/42 | inf | n/a | n/a |
| 2 | qat8 | 13.8 | 10.0 | 37/42 | -1.0 | 11.0 | -2.4 |
| 3 | fp32 | 20.8 | 10.5 | 38/42 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 25.4 | 27.0 | 27/42 | 45.4 | 16.8 | 19.6 |
| 3 | sim8 | 18.5 | 28.0 | 27/42 | 15.1 | 10.9 | 19.6 |
| 3 | sim6 | 28.8 | inf | 11/42 | inf | n/a | n/a |
| 3 | sim4 | 3.5 | inf | 1/42 | inf | n/a | n/a |
| 3 | qat8 | 11.5 | 10.0 | 39/42 | -2.1 | 8.8 | -10.1 |
| 4 | fp32 | 21.9 | 14.0 | 33/42 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 19.6 | inf | 19/42 | inf | n/a | n/a |
| 4 | sim8 | 32.3 | 21.0 | 29/42 | 30.1 | 28.5 | 24.2 |
| 4 | sim6 | 27.7 | inf | 9/42 | inf | n/a | n/a |
| 4 | sim4 | 1.2 | inf | 0/42 | inf | n/a | n/a |
| 4 | qat8 | 19.6 | 11.5 | 36/42 | -5.8 | 7.6 | -2.9 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.0', '-1.0', '3.5', '5.0', '3.5', '0.0', '16.2', '6.0', '4.0', '5.8', '18.9', '8.3', '-0.5', '-2.0', '-2.0', '4.0', '-4.0', '-6.0', '-6.0', '-3.9']
95% band: (-6.0, 17.617499999999993)

![sub-087 frontier](sub-087_frontier.png)

## sub-089

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 25/25 jobs; ONNX FP32 export max |logit diff| 2.05e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9963 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/25

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.11 | 2.71 | 0.340 | 0.9970 | 5/5 |
| 1 | 5.61 | 3.77 | 0.277 | 0.9959 | 4/5 |
| 2 | 3.98 | 2.50 | 0.436 | 0.9973 | 4/5 |
| 3 | 3.16 | 1.67 | 0.313 | 0.9982 | 4/5 |
| 4 | 4.60 | 2.67 | 0.386 | 0.9970 | 5/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.71 | 0.65 | 4.1 |
| 1 | 3.77 | 0.84 | 4.5 |
| 2 | 2.50 | 0.53 | 4.7 |
| 3 | 1.67 | 0.50 | 3.4 |
| 4 | 2.67 | 0.59 | 4.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 15.7 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.0 | inf | 2/5 | -2.7 | 6.6 | n/a |
| 0 | sim8 | 10.1 | inf | 2/5 | -3.1 | 7.8 | -3.8 |
| 0 | sim6 | 13.8 | 16.0 | 3/5 | 1.5 | 11.0 | 5.9 |
| 0 | sim4 | 7.3 | inf | 1/5 | inf | n/a | n/a |
| 0 | qat8 | 13.6 | 16.0 | 5/5 | 0.8 | 11.0 | 1.4 |
| 1 | fp32 | 20.1 | 17.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 10.8 | 17.0 | 4/5 | -2.5 | 7.5 | -9.4 |
| 1 | sim8 | 11.5 | 17.0 | 4/5 | -2.3 | 7.7 | -8.7 |
| 1 | sim6 | 13.6 | 23.0 | 3/5 | 4.5 | 9.0 | 13.8 |
| 1 | sim4 | 4.2 | inf | 2/5 | inf | n/a | n/a |
| 1 | qat8 | 15.2 | 12.0 | 5/5 | -6.4 | 9.2 | -11.9 |
| 2 | fp32 | 12.6 | 13.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.6 | 13.0 | 4/5 | -1.0 | 10.0 | -3.0 |
| 2 | sim8 | 10.1 | 13.0 | 4/5 | -0.8 | 10.3 | -2.6 |
| 2 | sim6 | 13.8 | 18.0 | 3/5 | 6.2 | 13.2 | 19.3 |
| 2 | sim4 | 4.4 | inf | 1/5 | inf | n/a | n/a |
| 2 | qat8 | 14.3 | 13.0 | 4/5 | 0.9 | 13.9 | 1.6 |
| 3 | fp32 | 11.9 | 14.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 10.8 | 15.0 | 3/5 | 0.6 | 11.1 | 1.5 |
| 3 | sim8 | 11.2 | 15.0 | 3/5 | 0.8 | 11.5 | 2.1 |
| 3 | sim6 | 12.2 | inf | 2/5 | inf | n/a | n/a |
| 3 | sim4 | 7.3 | inf | 1/5 | inf | n/a | n/a |
| 3 | qat8 | 13.6 | 14.0 | 3/5 | 0.7 | 13.5 | 1.6 |
| 4 | fp32 | 14.0 | 12.0 | 4/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 14.3 | 17.0 | 5/5 | 5.2 | 12.3 | 23.3 |
| 4 | sim8 | 14.5 | 16.0 | 5/5 | 4.3 | 12.4 | 7.2 |
| 4 | sim6 | 11.5 | 26.0 | 4/5 | 13.1 | 10.8 | 24.5 |
| 4 | sim4 | 9.8 | inf | 2/5 | inf | n/a | n/a |
| 4 | qat8 | 14.5 | 12.0 | 4/5 | 0.3 | 12.6 | 0.5 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['4.8', '-2.4', '-1.5', '-2.3', '-4.4', '-7.2', '-6.0', '-6.1', '3.9', '7.3', '0.7', '0.0', '3.6', '7.3', '-0.3', '-0.5', '3.6', '7.5', '0.3', '1.2']
95% band: (-6.633627087198517, 7.4293010752688176)

![sub-089 frontier](sub-089_frontier.png)

## sub-090

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 2.00e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9909 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9896 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9895 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9824 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 13/20 [(1, 0, 0.9535), (3, 0, 1.0), (1, 1, 0.9429), (3, 1, 1.0), (1, 2, 0.9564), (2, 2, 0.9864), (3, 2, 1.0), (1, 3, 0.9584), (2, 3, 0.9861), (3, 3, 1.0), (1, 4, 0.8964), (2, 4, 0.977), (3, 4, 1.0)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.20 | 2.82 | 0.042 | 0.9950 | 1/4 |
| 1 | 6.48 | 2.54 | 0.159 | 0.9933 | 2/4 |
| 2 | 8.73 | 4.51 | 0.041 | 0.9932 | 2/4 |
| 3 | 8.73 | 4.23 | 0.137 | 0.9948 | 2/4 |
| 4 | 13.80 | 8.73 | 0.207 | 0.9841 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.82 | 1.69 | 1.7 |
| 1 | 2.54 | 1.13 | 2.2 |
| 2 | 4.51 | 1.69 | 2.7 |
| 3 | 4.23 | 1.69 | 2.5 |
| 4 | 8.73 | 2.25 | 3.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 40.6 | inf | 2/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.0 | inf | 0/8 | n/a | n/a | n/a |
| 0 | sim8 | 6.8 | inf | 2/8 | n/a | n/a | n/a |
| 0 | sim6 | 6.8 | inf | 0/8 | n/a | n/a | n/a |
| 0 | sim4 | 6.8 | inf | 0/8 | n/a | n/a | n/a |
| 0 | qat8 | 6.8 | inf | 2/8 | n/a | n/a | n/a |
| 1 | fp32 | 27.0 | inf | 3/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.0 | inf | 1/8 | n/a | n/a | n/a |
| 1 | sim8 | 6.8 | inf | 1/8 | n/a | n/a | n/a |
| 1 | sim6 | 20.3 | inf | 2/8 | n/a | n/a | n/a |
| 1 | sim4 | 0.0 | inf | 0/8 | n/a | n/a | n/a |
| 1 | qat8 | 6.8 | 187.0 | 4/8 | n/a | n/a | n/a |
| 2 | fp32 | 40.6 | inf | 3/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 3/8 | n/a | n/a | n/a |
| 2 | sim8 | 6.8 | inf | 3/8 | n/a | n/a | n/a |
| 2 | sim6 | 13.5 | inf | 0/8 | n/a | n/a | n/a |
| 2 | sim4 | 6.8 | inf | 0/8 | n/a | n/a | n/a |
| 2 | qat8 | 20.3 | inf | 3/8 | n/a | n/a | n/a |
| 3 | fp32 | 40.6 | inf | 3/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 0.0 | inf | 1/8 | n/a | n/a | n/a |
| 3 | sim8 | 13.5 | inf | 3/8 | n/a | n/a | n/a |
| 3 | sim6 | 33.8 | inf | 2/8 | n/a | n/a | n/a |
| 3 | sim4 | 13.5 | inf | 0/8 | n/a | n/a | n/a |
| 3 | qat8 | 27.0 | inf | 3/8 | n/a | n/a | n/a |
| 4 | fp32 | 54.1 | 153.5 | 4/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 13.5 | inf | 3/8 | inf | n/a | n/a |
| 4 | sim8 | 13.5 | 170.5 | 4/8 | -65.1 | 5.7 | -27.0 |
| 4 | sim6 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 4 | sim4 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 4 | qat8 | 54.1 | 152.0 | 4/8 | -3.5 | 8.0 | -1.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'inf', '-3.0', '-14.5', 'inf']
95% band: (-14.2125, -3.2875)

![sub-090 frontier](sub-090_frontier.png)

## sub-091

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 25/25 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9766 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9755 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9723 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9775 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9735 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 15/25 [(1, 0, 0.9898), (2, 0, 1.0), (3, 0, 0.9243), (2, 1, 1.0), (3, 1, 0.9176), (2, 2, 1.0), (3, 2, 0.9098), (4, 2, 0.9879), (1, 3, 0.9898), (2, 3, 1.0), (3, 3, 0.9287), (4, 3, 0.9892), (2, 4, 1.0), (3, 4, 0.9232), (4, 4, 0.9758)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 21.72 | 17.00 | 0.737 | 0.9835 | 5/5 |
| 1 | 21.72 | 16.05 | 0.631 | 0.9847 | 5/5 |
| 2 | 23.61 | 18.89 | 0.763 | 0.9817 | 5/5 |
| 3 | 19.83 | 17.00 | 0.673 | 0.9835 | 5/5 |
| 4 | 18.89 | 17.00 | 0.673 | 0.9835 | 5/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 17.00 | 2.83 | 6.0 |
| 1 | 16.05 | 1.89 | 8.5 |
| 2 | 18.89 | 2.83 | 6.7 |
| 3 | 17.00 | 2.83 | 6.0 |
| 4 | 17.00 | 1.89 | 9.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 68.0 | 15.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 68.0 | 15.0 | 5/5 | -2.0 | 8.0 | 0.0 |
| 0 | sim8 | 68.0 | 15.0 | 5/5 | -2.0 | 8.0 | 0.0 |
| 0 | sim6 | 68.0 | 14.0 | 5/5 | -3.0 | 8.0 | 0.0 |
| 0 | sim4 | 90.7 | 15.0 | 5/5 | 2.0 | 16.0 | 22.7 |
| 0 | qat8 | 68.0 | 15.0 | 5/5 | -2.0 | 8.0 | 0.0 |
| 1 | fp32 | 45.3 | 15.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 45.3 | 14.0 | 5/5 | -1.0 | 12.0 | 0.0 |
| 1 | sim8 | 45.3 | 14.0 | 5/5 | -1.0 | 12.0 | 0.0 |
| 1 | sim6 | 45.3 | 15.0 | 5/5 | -2.0 | 8.0 | 0.0 |
| 1 | sim4 | 90.7 | 17.0 | 5/5 | 4.0 | 16.0 | 22.7 |
| 1 | qat8 | 45.3 | 15.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | fp32 | 68.0 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 68.0 | 14.0 | 5/5 | -2.0 | 8.0 | 0.0 |
| 2 | sim8 | 68.0 | 14.0 | 5/5 | -2.0 | 8.0 | 0.0 |
| 2 | sim6 | 68.0 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | sim4 | 45.3 | 14.0 | 5/5 | -2.7 | 6.7 | -22.7 |
| 2 | qat8 | 68.0 | 14.0 | 5/5 | -2.0 | 8.0 | 0.0 |
| 3 | fp32 | 68.0 | 15.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 68.0 | 15.0 | 5/5 | -3.0 | 8.0 | 0.0 |
| 3 | sim8 | 68.0 | 15.0 | 5/5 | -3.0 | 8.0 | 0.0 |
| 3 | sim6 | 68.0 | 15.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | sim4 | 90.7 | 15.0 | 5/5 | 6.0 | 24.0 | 22.7 |
| 3 | qat8 | 68.0 | 15.0 | 5/5 | -3.0 | 8.0 | 0.0 |
| 4 | fp32 | 45.3 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 45.3 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | sim8 | 45.3 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | sim6 | 45.3 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | sim4 | 22.7 | 15.0 | 4/5 | -1.0 | 8.0 | -11.3 |
| 4 | qat8 | 45.3 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-2.7', '-3.0', '-3.0', '-3.0', 'inf', '3.0', 'inf', '-1.0', '-1.0', '-1.7', '-2.0', '-2.0', '-2.0', '-2.7', '-3.0', '-3.0', 'inf', '-1.0', '4.0', 'inf']
95% band: (-3.0, 3.625)

![sub-091 frontier](sub-091_frontier.png)

## sub-092

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 30/30 jobs; ONNX FP32 export max |logit diff| 9.54e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9959 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/30

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.37 | 2.20 | 0.566 | 0.9976 | 5/6 |
| 1 | 4.76 | 1.59 | 0.614 | 0.9982 | 5/6 |
| 2 | 3.87 | 1.23 | 0.587 | 0.9987 | 5/6 |
| 3 | 4.50 | 1.78 | 0.464 | 0.9980 | 5/6 |
| 4 | 4.29 | 1.65 | 0.542 | 0.9981 | 5/6 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.20 | 0.41 | 5.4 |
| 1 | 1.59 | 0.38 | 4.2 |
| 2 | 1.23 | 0.20 | 6.3 |
| 3 | 1.78 | 0.42 | 4.2 |
| 4 | 1.65 | 0.36 | 4.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.8 | 23.5 | 5/6 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 4.7 | inf | 3/6 | inf | n/a | n/a |
| 0 | sim8 | 9.2 | 26.0 | 5/6 | 2.0 | 11.5 | 3.0 |
| 0 | sim6 | 7.4 | inf | 2/6 | inf | n/a | n/a |
| 0 | sim4 | 2.0 | inf | 0/6 | inf | n/a | n/a |
| 0 | qat8 | 12.3 | 21.0 | 5/6 | -0.7 | 15.7 | -1.5 |
| 1 | fp32 | 9.2 | 20.0 | 5/6 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.3 | 46.5 | 4/6 | 7.4 | 7.8 | n/a |
| 1 | sim8 | 4.3 | 32.5 | 4/6 | 7.2 | 7.4 | n/a |
| 1 | sim6 | 7.8 | inf | 0/6 | inf | n/a | n/a |
| 1 | sim4 | 2.0 | inf | 0/6 | inf | n/a | n/a |
| 1 | qat8 | 6.3 | 13.0 | 5/6 | -8.1 | 9.8 | -6.3 |
| 2 | fp32 | 4.7 | 23.5 | 5/6 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.3 | 36.0 | 4/6 | 14.2 | 15.5 | n/a |
| 2 | sim8 | 10.1 | 34.5 | 4/6 | 14.8 | 19.6 | n/a |
| 2 | sim6 | 1.1 | inf | 1/6 | inf | n/a | n/a |
| 2 | sim4 | 1.1 | inf | 0/6 | inf | n/a | n/a |
| 2 | qat8 | 9.8 | 21.5 | 5/6 | 1.9 | 20.8 | 1.7 |
| 3 | fp32 | 10.1 | 26.0 | 5/6 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.0 | inf | 3/6 | inf | n/a | n/a |
| 3 | sim8 | 5.8 | inf | 3/6 | inf | n/a | n/a |
| 3 | sim6 | 11.9 | inf | 1/6 | inf | n/a | n/a |
| 3 | sim4 | 2.9 | inf | 0/6 | inf | n/a | n/a |
| 3 | qat8 | 14.3 | 28.0 | 5/6 | 3.9 | 15.8 | 7.2 |
| 4 | fp32 | 8.7 | 23.0 | 5/6 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 5.1 | 28.5 | 4/6 | 5.5 | 9.1 | 12.5 |
| 4 | sim8 | 5.8 | 28.0 | 5/6 | 5.0 | 9.9 | 15.8 |
| 4 | sim6 | 9.6 | inf | 2/6 | inf | n/a | n/a |
| 4 | sim4 | 1.8 | inf | 0/6 | inf | n/a | n/a |
| 4 | qat8 | 9.8 | 26.0 | 5/6 | 2.7 | 13.1 | 4.5 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-3.6', '-1.5', '2.6', '-1.0', '3.2', '2.2', '6.4', '2.8', '3.5', '4.2', '5.9', '3.0', '-2.7', '-6.2', '-4.0', '-3.6', '0.0', '-1.9', '-0.7', '3.6']
95% band: (-5.153753101736972, 6.187124060150375)

![sub-092 frontier](sub-092_frontier.png)

## sub-094

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 7.63e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9881 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9928 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9912 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9917 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9924 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/15 [(1, 0, 0.9777), (1, 1, 0.9889), (1, 2, 0.9865), (1, 3, 0.9855), (1, 4, 0.9888)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 10.56 | 6.03 | 0.085 | 0.9931 | 1/3 |
| 1 | 6.56 | 2.63 | 0.085 | 0.9970 | 1/3 |
| 2 | 7.95 | 3.43 | 0.055 | 0.9961 | 1/3 |
| 3 | 7.70 | 4.18 | 0.045 | 0.9952 | 1/3 |
| 4 | 6.61 | 2.58 | 0.065 | 0.9971 | 1/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 6.03 | 0.82 | 7.3 |
| 1 | 2.63 | 0.37 | 7.2 |
| 2 | 3.43 | 0.59 | 5.8 |
| 3 | 4.18 | 0.50 | 8.3 |
| 4 | 2.58 | 0.43 | 5.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 19.7 | inf | 1/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 7.7 | inf | 1/5 | n/a | n/a | n/a |
| 0 | sim8 | 8.2 | inf | 1/5 | n/a | n/a | n/a |
| 0 | sim6 | 6.6 | 202.0 | 2/5 | n/a | n/a | n/a |
| 0 | sim4 | 6.0 | inf | 0/5 | n/a | n/a | n/a |
| 0 | qat8 | 10.4 | inf | 1/5 | n/a | n/a | n/a |
| 1 | fp32 | 8.8 | inf | 1/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.3 | inf | 1/5 | n/a | n/a | n/a |
| 1 | sim8 | 3.8 | inf | 1/5 | n/a | n/a | n/a |
| 1 | sim6 | 5.5 | inf | 1/5 | n/a | n/a | n/a |
| 1 | sim4 | 9.9 | inf | 0/5 | n/a | n/a | n/a |
| 1 | qat8 | 8.8 | inf | 1/5 | n/a | n/a | n/a |
| 2 | fp32 | 14.3 | inf | 1/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.1 | 214.0 | 2/5 | n/a | n/a | n/a |
| 2 | sim8 | 6.0 | inf | 1/5 | n/a | n/a | n/a |
| 2 | sim6 | 2.2 | inf | 1/5 | n/a | n/a | n/a |
| 2 | sim4 | 0.5 | inf | 0/5 | n/a | n/a | n/a |
| 2 | qat8 | 12.6 | inf | 1/5 | n/a | n/a | n/a |
| 3 | fp32 | 12.1 | inf | 1/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 9.3 | inf | 1/5 | n/a | n/a | n/a |
| 3 | sim8 | 8.8 | inf | 1/5 | n/a | n/a | n/a |
| 3 | sim6 | 7.1 | inf | 1/5 | n/a | n/a | n/a |
| 3 | sim4 | 6.6 | inf | 0/5 | n/a | n/a | n/a |
| 3 | qat8 | 11.0 | inf | 1/5 | n/a | n/a | n/a |
| 4 | fp32 | 10.4 | inf | 1/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.0 | inf | 1/5 | n/a | n/a | n/a |
| 4 | sim8 | 7.1 | inf | 1/5 | n/a | n/a | n/a |
| 4 | sim6 | 2.2 | inf | 1/5 | n/a | n/a | n/a |
| 4 | sim4 | 5.5 | inf | 0/5 | n/a | n/a | n/a |
| 4 | qat8 | 13.2 | inf | 1/5 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-094 frontier](sub-094_frontier.png)

## sub-097

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 30/30 jobs; ONNX FP32 export max |logit diff| 6.44e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9667 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9739 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9630 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9620 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9832 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 12/30 [(2, 0, 0.9655), (4, 0, 0.9055), (2, 1, 0.988), (4, 1, 0.9206), (5, 1, 0.973), (2, 2, 0.9871), (4, 2, 0.8841), (5, 2, 1.0), (2, 3, 0.9844), (4, 3, 0.8819), (2, 4, 0.9822), (4, 4, 0.9562)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 29.89 | 23.01 | 0.394 | 0.9829 | 4/13 |
| 1 | 23.33 | 18.01 | 0.436 | 0.9846 | 4/13 |
| 2 | 33.13 | 27.71 | 0.353 | 0.9814 | 4/13 |
| 3 | 34.24 | 27.25 | 0.278 | 0.9817 | 2/13 |
| 4 | 15.27 | 8.95 | 0.394 | 0.9932 | 4/13 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 23.01 | 2.09 | 11.0 |
| 1 | 18.01 | 1.56 | 11.5 |
| 2 | 27.71 | 1.84 | 15.1 |
| 3 | 27.25 | 2.16 | 12.6 |
| 4 | 8.95 | 1.26 | 7.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 50.3 | inf | 5/13 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 36.5 | inf | 3/13 | n/a | n/a | n/a |
| 0 | sim8 | 37.7 | inf | 4/13 | n/a | n/a | n/a |
| 0 | sim6 | 51.2 | inf | 3/13 | n/a | n/a | n/a |
| 0 | sim4 | 60.9 | inf | 2/13 | n/a | n/a | n/a |
| 0 | qat8 | 38.9 | inf | 4/13 | n/a | n/a | n/a |
| 1 | fp32 | 37.5 | inf | 5/13 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 41.4 | inf | 6/13 | n/a | n/a | n/a |
| 1 | sim8 | 41.6 | inf | 6/13 | n/a | n/a | n/a |
| 1 | sim6 | 26.6 | inf | 2/13 | n/a | n/a | n/a |
| 1 | sim4 | 1.2 | inf | 0/13 | n/a | n/a | n/a |
| 1 | qat8 | 34.0 | inf | 4/13 | n/a | n/a | n/a |
| 2 | fp32 | 44.1 | inf | 5/13 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 49.0 | inf | 5/13 | n/a | n/a | n/a |
| 2 | sim8 | 47.8 | inf | 5/13 | n/a | n/a | n/a |
| 2 | sim6 | 43.1 | inf | 2/13 | n/a | n/a | n/a |
| 2 | sim4 | 11.6 | inf | 1/13 | n/a | n/a | n/a |
| 2 | qat8 | 51.0 | inf | 4/13 | n/a | n/a | n/a |
| 3 | fp32 | 51.7 | inf | 4/13 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 57.7 | inf | 4/13 | n/a | n/a | n/a |
| 3 | sim8 | 56.9 | inf | 3/13 | n/a | n/a | n/a |
| 3 | sim6 | 38.4 | inf | 2/13 | n/a | n/a | n/a |
| 3 | sim4 | 57.7 | inf | 1/13 | n/a | n/a | n/a |
| 3 | qat8 | 53.7 | inf | 2/13 | n/a | n/a | n/a |
| 4 | fp32 | 30.3 | inf | 5/13 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 26.4 | inf | 5/13 | n/a | n/a | n/a |
| 4 | sim8 | 24.4 | inf | 5/13 | n/a | n/a | n/a |
| 4 | sim6 | 17.5 | inf | 4/13 | n/a | n/a | n/a |
| 4 | sim4 | 20.4 | inf | 1/13 | n/a | n/a | n/a |
| 4 | qat8 | 31.3 | inf | 4/13 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-097 frontier](sub-097_frontier.png)

## sub-101

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 30/30 jobs; ONNX FP32 export max |logit diff| 7.15e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9873 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9973 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 10/30 [(2, 0, 0.9832), (1, 1, 0.9807), (2, 1, 0.9809), (1, 2, 0.986), (3, 2, 0.9674), (4, 2, 0.984), (2, 3, 0.9828), (4, 3, 0.9896), (5, 3, 0.9891), (4, 4, 0.9812)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.73 | 2.36 | 0.000 | 0.9965 | 0/7 |
| 1 | 3.96 | 2.64 | 0.000 | 0.9950 | 0/7 |
| 2 | 11.39 | 8.38 | 0.000 | 0.9927 | 0/7 |
| 3 | 4.48 | 1.86 | 0.000 | 0.9971 | 0/7 |
| 4 | 2.48 | 0.50 | 0.000 | 0.9985 | 0/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.36 | 0.15 | 15.9 |
| 1 | 2.64 | 0.05 | 49.0 |
| 2 | 8.38 | 0.55 | 15.2 |
| 3 | 1.86 | 0.11 | 17.2 |
| 4 | 0.50 | 0.09 | 5.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.6 | inf | 0/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.9 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim8 | 3.2 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim6 | 2.3 | inf | 0/7 | n/a | n/a | n/a |
| 0 | sim4 | 8.7 | inf | 0/7 | n/a | n/a | n/a |
| 0 | qat8 | 2.6 | inf | 0/7 | n/a | n/a | n/a |
| 1 | fp32 | 1.3 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 1.6 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim8 | 1.6 | inf | 1/7 | n/a | n/a | n/a |
| 1 | sim6 | 0.0 | inf | 0/7 | n/a | n/a | n/a |
| 1 | sim4 | 4.5 | inf | 0/7 | n/a | n/a | n/a |
| 1 | qat8 | 1.6 | inf | 1/7 | n/a | n/a | n/a |
| 2 | fp32 | 13.3 | inf | 1/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.1 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim8 | 10.0 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim6 | 4.8 | inf | 0/7 | n/a | n/a | n/a |
| 2 | sim4 | 7.8 | inf | 0/7 | n/a | n/a | n/a |
| 2 | qat8 | 8.1 | inf | 1/7 | n/a | n/a | n/a |
| 3 | fp32 | 2.6 | inf | 0/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 2.3 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim8 | 2.3 | inf | 0/7 | n/a | n/a | n/a |
| 3 | sim6 | 1.6 | inf | 1/7 | n/a | n/a | n/a |
| 3 | sim4 | 10.7 | inf | 0/7 | n/a | n/a | n/a |
| 3 | qat8 | 2.3 | inf | 0/7 | n/a | n/a | n/a |
| 4 | fp32 | 2.3 | inf | 0/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.3 | inf | 1/7 | n/a | n/a | n/a |
| 4 | sim8 | 2.3 | inf | 1/7 | n/a | n/a | n/a |
| 4 | sim6 | 1.9 | inf | 2/7 | n/a | n/a | n/a |
| 4 | sim4 | 5.5 | inf | 0/7 | n/a | n/a | n/a |
| 4 | qat8 | 2.3 | inf | 1/7 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-101 frontier](sub-101_frontier.png)

## sub-103

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 1.05e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9850 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9823 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 6/35 [(6, 0, 0.8481), (6, 1, 0.9753), (6, 2, 0.9788), (6, 3, 0.8186), (4, 4, 0.9875), (6, 4, 0.9771)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 13.38 | 9.71 | 0.143 | 0.9804 | 1/15 |
| 1 | 4.73 | 0.79 | 0.000 | 0.9987 | 0/15 |
| 2 | 3.83 | 0.98 | 0.143 | 0.9984 | 1/15 |
| 3 | 16.07 | 12.96 | 0.095 | 0.9740 | 1/15 |
| 4 | 4.21 | 0.77 | 0.000 | 0.9983 | 0/15 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 9.71 | 0.29 | 33.5 |
| 1 | 0.79 | 0.07 | 11.8 |
| 2 | 0.98 | 0.17 | 5.9 |
| 3 | 12.96 | 0.35 | 37.5 |
| 4 | 0.77 | 0.10 | 7.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.0 | inf | 1/15 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.1 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim8 | 2.4 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim6 | 11.3 | inf | 0/15 | n/a | n/a | n/a |
| 0 | sim4 | 7.0 | inf | 1/15 | n/a | n/a | n/a |
| 0 | qat8 | 9.9 | inf | 1/15 | n/a | n/a | n/a |
| 1 | fp32 | 1.6 | inf | 0/15 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.8 | inf | 1/15 | n/a | n/a | n/a |
| 1 | sim8 | 0.3 | inf | 1/15 | n/a | n/a | n/a |
| 1 | sim6 | 0.3 | inf | 0/15 | n/a | n/a | n/a |
| 1 | sim4 | 9.9 | inf | 0/15 | n/a | n/a | n/a |
| 1 | qat8 | 1.1 | inf | 0/15 | n/a | n/a | n/a |
| 2 | fp32 | 4.0 | inf | 1/15 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.7 | inf | 0/15 | n/a | n/a | n/a |
| 2 | sim8 | 2.9 | inf | 0/15 | n/a | n/a | n/a |
| 2 | sim6 | 6.2 | inf | 0/15 | n/a | n/a | n/a |
| 2 | sim4 | 8.3 | inf | 1/15 | n/a | n/a | n/a |
| 2 | qat8 | 2.1 | inf | 0/15 | n/a | n/a | n/a |
| 3 | fp32 | 8.3 | inf | 2/15 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.9 | inf | 2/15 | n/a | n/a | n/a |
| 3 | sim8 | 7.2 | inf | 1/15 | n/a | n/a | n/a |
| 3 | sim6 | 6.4 | inf | 0/15 | n/a | n/a | n/a |
| 3 | sim4 | 9.6 | inf | 1/15 | n/a | n/a | n/a |
| 3 | qat8 | 4.8 | inf | 1/15 | n/a | n/a | n/a |
| 4 | fp32 | 2.4 | inf | 0/15 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.2 | inf | 0/15 | n/a | n/a | n/a |
| 4 | sim8 | 2.7 | inf | 0/15 | n/a | n/a | n/a |
| 4 | sim6 | 3.2 | inf | 0/15 | n/a | n/a | n/a |
| 4 | sim4 | 3.8 | inf | 0/15 | n/a | n/a | n/a |
| 4 | qat8 | 0.5 | inf | 0/15 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-103 frontier](sub-103_frontier.png)

## sub-109

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 9.54e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9760 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9926 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9878 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9896 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/15 [(0, 0, 0.9627), (2, 0, 0.9844), (2, 1, 0.9858), (1, 2, 0.9873), (2, 2, 0.9737), (2, 3, 0.9729), (2, 4, 0.9731)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 21.74 | 20.20 | 0.000 | 0.9835 | 0/37 |
| 1 | 6.70 | 4.13 | 0.005 | 0.9948 | 1/37 |
| 2 | 11.04 | 9.16 | 0.000 | 0.9868 | 0/37 |
| 3 | 6.03 | 4.11 | 0.000 | 0.9932 | 0/37 |
| 4 | 9.29 | 6.98 | 0.002 | 0.9898 | 1/37 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 20.20 | 0.60 | 33.9 |
| 1 | 4.13 | 0.43 | 9.6 |
| 2 | 9.16 | 0.48 | 19.0 |
| 3 | 4.11 | 0.30 | 13.8 |
| 4 | 6.98 | 0.62 | 11.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 14.3 | inf | 0/37 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.7 | inf | 0/37 | n/a | n/a | n/a |
| 0 | sim8 | 11.4 | inf | 0/37 | n/a | n/a | n/a |
| 0 | sim6 | 12.2 | inf | 0/37 | n/a | n/a | n/a |
| 0 | sim4 | 2.5 | inf | 0/37 | n/a | n/a | n/a |
| 0 | qat8 | 12.2 | inf | 0/37 | n/a | n/a | n/a |
| 1 | fp32 | 10.3 | inf | 1/37 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.3 | inf | 2/37 | n/a | n/a | n/a |
| 1 | sim8 | 6.5 | inf | 3/37 | n/a | n/a | n/a |
| 1 | sim6 | 1.9 | inf | 0/37 | n/a | n/a | n/a |
| 1 | sim4 | 11.4 | inf | 0/37 | n/a | n/a | n/a |
| 1 | qat8 | 11.4 | inf | 2/37 | n/a | n/a | n/a |
| 2 | fp32 | 11.6 | inf | 1/37 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 10.1 | inf | 0/37 | n/a | n/a | n/a |
| 2 | sim8 | 10.3 | inf | 0/37 | n/a | n/a | n/a |
| 2 | sim6 | 3.2 | inf | 0/37 | n/a | n/a | n/a |
| 2 | sim4 | 8.0 | inf | 0/37 | n/a | n/a | n/a |
| 2 | qat8 | 13.5 | inf | 1/37 | n/a | n/a | n/a |
| 3 | fp32 | 7.1 | inf | 0/37 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.5 | inf | 0/37 | n/a | n/a | n/a |
| 3 | sim8 | 5.9 | inf | 0/37 | n/a | n/a | n/a |
| 3 | sim6 | 2.5 | inf | 0/37 | n/a | n/a | n/a |
| 3 | sim4 | 5.0 | inf | 0/37 | n/a | n/a | n/a |
| 3 | qat8 | 5.3 | inf | 0/37 | n/a | n/a | n/a |
| 4 | fp32 | 14.9 | inf | 1/37 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.2 | inf | 0/37 | n/a | n/a | n/a |
| 4 | sim8 | 5.5 | inf | 0/37 | n/a | n/a | n/a |
| 4 | sim6 | 5.3 | inf | 0/37 | n/a | n/a | n/a |
| 4 | sim4 | 13.2 | inf | 0/37 | n/a | n/a | n/a |
| 4 | qat8 | 13.2 | inf | 0/37 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-109 frontier](sub-109_frontier.png)

## sub-112

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 4.71e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9973 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9958 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9964 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/20

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.96 | 1.09 | 0.153 | 0.9991 | 4/7 |
| 1 | 2.37 | 0.45 | 0.222 | 0.9994 | 5/7 |
| 2 | 3.75 | 0.75 | 0.198 | 0.9991 | 5/7 |
| 3 | 4.65 | 1.26 | 0.147 | 0.9988 | 5/7 |
| 4 | 3.30 | 0.82 | 0.275 | 0.9990 | 5/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.09 | 0.19 | 5.6 |
| 1 | 0.45 | 0.06 | 7.5 |
| 2 | 0.75 | 0.22 | 3.3 |
| 3 | 1.26 | 0.27 | 4.7 |
| 4 | 0.82 | 0.13 | 6.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.7 | 40.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 0.4 | inf | 2/7 | inf | n/a | n/a |
| 0 | sim8 | 9.7 | inf | 2/7 | inf | n/a | n/a |
| 0 | sim6 | 6.5 | inf | 3/7 | inf | n/a | n/a |
| 0 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 0 | qat8 | 4.7 | inf | 3/7 | inf | n/a | 12.6 |
| 1 | fp32 | 1.4 | 36.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 14.0 | inf | 2/7 | inf | n/a | n/a |
| 1 | sim8 | 12.2 | inf | 2/7 | inf | n/a | n/a |
| 1 | sim6 | 0.4 | inf | 0/7 | inf | n/a | n/a |
| 1 | sim4 | 1.1 | inf | 0/7 | inf | n/a | n/a |
| 1 | qat8 | 3.6 | inf | 3/7 | inf | n/a | n/a |
| 2 | fp32 | 5.4 | 36.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 0.0 | inf | 2/7 | inf | n/a | n/a |
| 2 | sim8 | 1.1 | inf | 2/7 | inf | n/a | n/a |
| 2 | sim6 | 2.5 | inf | 0/7 | inf | n/a | n/a |
| 2 | sim4 | 0.7 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 5.0 | 37.0 | 4/7 | 0.8 | 11.6 | 1.4 |
| 3 | fp32 | 6.5 | 49.0 | 4/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.3 | inf | 1/7 | inf | n/a | n/a |
| 3 | sim8 | 5.0 | inf | 1/7 | inf | n/a | n/a |
| 3 | sim6 | 11.9 | inf | 0/7 | inf | n/a | n/a |
| 3 | sim4 | 0.4 | inf | 0/7 | inf | n/a | n/a |
| 3 | qat8 | 7.2 | 64.0 | 4/7 | 15.2 | 12.6 | 28.8 |
| 4 | fp32 | 3.2 | 36.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.3 | 77.0 | 4/7 | inf | n/a | n/a |
| 4 | sim8 | 4.0 | 77.0 | 4/7 | inf | n/a | n/a |
| 4 | sim6 | 1.8 | inf | 0/7 | inf | n/a | n/a |
| 4 | sim4 | 0.7 | inf | 0/7 | inf | n/a | n/a |
| 4 | qat8 | 3.6 | 35.0 | 5/7 | -0.5 | 13.0 | -0.4 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-5.8', '-3.6', '22.3', '-4.4', '25.0', '3.3', 'inf', '11.0', '3.6', '-2.3', '21.0', '-0.6', '-9.9', '-16.0', '-13.5', '-13.9', '6.7', '-1.0', '1.3', '37.0']
95% band: (-15.061904761904762, 31.60000000000001)

![sub-112 frontier](sub-112_frontier.png)

## sub-113

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 25/25 jobs; ONNX FP32 export max |logit diff| 6.68e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9463 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9628 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9566 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9532 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9500 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/25 [(1, 0, 0.8402), (4, 0, 0.9446), (1, 1, 0.8717), (4, 1, 0.9807), (1, 2, 0.8361), (1, 3, 0.9224), (3, 3, 0.8705), (1, 4, 0.8995), (4, 4, 0.8908)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 48.28 | 39.62 | 0.144 | 0.9639 | 3/10 |
| 1 | 33.46 | 27.83 | 0.064 | 0.9748 | 4/10 |
| 2 | 38.81 | 36.82 | 0.132 | 0.9668 | 3/10 |
| 3 | 41.89 | 32.09 | 0.118 | 0.9678 | 2/10 |
| 4 | 44.42 | 30.67 | 0.090 | 0.9704 | 4/10 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 39.62 | 1.87 | 21.2 |
| 1 | 27.83 | 1.43 | 19.5 |
| 2 | 36.82 | 1.24 | 29.7 |
| 3 | 32.09 | 2.60 | 12.3 |
| 4 | 30.67 | 2.40 | 12.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 44.9 | inf | 5/11 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.6 | inf | 2/11 | n/a | n/a | n/a |
| 0 | sim8 | 26.5 | inf | 5/11 | n/a | n/a | n/a |
| 0 | sim6 | 16.4 | inf | 4/11 | n/a | n/a | n/a |
| 0 | sim4 | 23.7 | inf | 0/11 | n/a | n/a | n/a |
| 0 | qat8 | 30.2 | inf | 5/11 | n/a | n/a | n/a |
| 1 | fp32 | 34.3 | inf | 5/11 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 10.1 | inf | 0/11 | n/a | n/a | n/a |
| 1 | sim8 | 15.1 | inf | 2/11 | n/a | n/a | n/a |
| 1 | sim6 | 54.4 | 100.5 | 7/11 | n/a | n/a | n/a |
| 1 | sim4 | 51.9 | inf | 5/11 | n/a | n/a | n/a |
| 1 | qat8 | 21.2 | inf | 2/11 | n/a | n/a | n/a |
| 2 | fp32 | 29.7 | inf | 5/11 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 29.0 | inf | 5/11 | n/a | n/a | n/a |
| 2 | sim8 | 29.7 | inf | 4/11 | n/a | n/a | n/a |
| 2 | sim6 | 25.5 | inf | 3/11 | n/a | n/a | n/a |
| 2 | sim4 | 59.7 | inf | 5/11 | n/a | n/a | n/a |
| 2 | qat8 | 45.1 | inf | 6/11 | n/a | n/a | n/a |
| 3 | fp32 | 62.5 | inf | 4/11 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 13.4 | inf | 1/11 | n/a | n/a | n/a |
| 3 | sim8 | 19.9 | inf | 2/11 | n/a | n/a | n/a |
| 3 | sim6 | 10.8 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim4 | 39.6 | inf | 3/11 | n/a | n/a | n/a |
| 3 | qat8 | 46.9 | inf | 4/11 | n/a | n/a | n/a |
| 4 | fp32 | 57.7 | inf | 6/11 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.3 | inf | 1/11 | n/a | n/a | n/a |
| 4 | sim8 | 18.1 | inf | 2/11 | n/a | n/a | n/a |
| 4 | sim6 | 8.1 | inf | 1/11 | n/a | n/a | n/a |
| 4 | sim4 | 30.7 | inf | 4/11 | n/a | n/a | n/a |
| 4 | qat8 | 34.8 | inf | 3/11 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-113 frontier](sub-113_frontier.png)

## sub-114

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 7.63e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9954 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9905 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9927 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/20 [(1, 1, 1.0), (2, 1, 0.9863), (2, 2, 0.9762), (2, 3, 0.9781), (2, 4, 0.9799)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.27 | 2.50 | 0.000 | 0.9976 | 0/4 |
| 1 | 4.64 | 4.02 | 0.000 | 0.9964 | 0/4 |
| 2 | 7.11 | 6.08 | 0.000 | 0.9944 | 0/4 |
| 3 | 8.47 | 6.83 | 0.000 | 0.9938 | 0/4 |
| 4 | 6.61 | 5.26 | 0.000 | 0.9952 | 0/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.50 | 0.16 | 15.9 |
| 1 | 4.02 | 0.20 | 20.2 |
| 2 | 6.08 | 0.26 | 23.7 |
| 3 | 6.83 | 0.45 | 15.3 |
| 4 | 5.26 | 0.30 | 17.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 3.8 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.4 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 2.2 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim6 | 6.2 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 0.6 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 1.4 | inf | 0/4 | n/a | n/a | n/a |
| 1 | fp32 | 4.8 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 5.6 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim8 | 4.8 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim6 | 1.8 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim4 | 2.6 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 29.2 | inf | 0/4 | n/a | n/a | n/a |
| 2 | fp32 | 6.2 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.8 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim8 | 5.8 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim6 | 2.8 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 8.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 7.2 | inf | 0/4 | n/a | n/a | n/a |
| 3 | fp32 | 10.7 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.8 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim8 | 9.5 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim6 | 14.1 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim4 | 4.0 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 8.4 | inf | 0/4 | n/a | n/a | n/a |
| 4 | fp32 | 7.2 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.8 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim8 | 6.0 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim6 | 4.8 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim4 | 5.8 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 4.4 | inf | 0/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-114 frontier](sub-114_frontier.png)

## sub-115

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 30/30 jobs; ONNX FP32 export max |logit diff| 1.53e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9946 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9932 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/30 [(1, 0, 0.9846), (1, 2, 0.9863), (3, 3, 0.99)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.11 | 3.40 | 0.634 | 0.9962 | 7/7 |
| 1 | 4.80 | 2.51 | 0.631 | 0.9972 | 7/7 |
| 2 | 6.19 | 3.81 | 0.638 | 0.9958 | 7/7 |
| 3 | 5.29 | 2.57 | 0.618 | 0.9971 | 7/7 |
| 4 | 5.09 | 2.46 | 0.620 | 0.9973 | 7/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 3.40 | 0.44 | 7.7 |
| 1 | 2.51 | 0.31 | 8.1 |
| 2 | 3.81 | 0.44 | 8.6 |
| 3 | 2.57 | 0.38 | 6.7 |
| 4 | 2.46 | 0.35 | 7.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.6 | 27.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 7.0 | 27.0 | 7/7 | -1.9 | 8.2 | -3.5 |
| 0 | sim8 | 7.5 | 27.0 | 7/7 | -1.3 | 9.4 | -3.0 |
| 0 | sim6 | 10.6 | 34.0 | 6/7 | 7.1 | 12.1 | n/a |
| 0 | sim4 | 5.3 | inf | 3/7 | 89.5 | 7.4 | n/a |
| 0 | qat8 | 8.7 | 27.0 | 7/7 | -0.8 | 10.4 | -1.9 |
| 1 | fp32 | 7.4 | 26.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.4 | 34.0 | 5/7 | 7.6 | 11.1 | n/a |
| 1 | sim8 | 6.5 | 34.0 | 5/7 | 8.0 | 11.3 | n/a |
| 1 | sim6 | 7.6 | 32.0 | 6/7 | 6.2 | 12.3 | n/a |
| 1 | sim4 | 7.4 | inf | 3/7 | inf | n/a | n/a |
| 1 | qat8 | 6.3 | 27.0 | 6/7 | 0.5 | 11.1 | 1.3 |
| 2 | fp32 | 10.6 | 32.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.5 | 59.0 | 6/7 | 25.7 | 9.4 | n/a |
| 2 | sim8 | 8.1 | 59.0 | 6/7 | 26.2 | 10.4 | n/a |
| 2 | sim6 | 10.6 | 29.0 | 6/7 | -3.0 | 12.0 | -2.0 |
| 2 | sim4 | 1.8 | inf | 3/7 | inf | n/a | n/a |
| 2 | qat8 | 7.6 | 47.0 | 6/7 | 14.3 | 9.3 | 11.6 |
| 3 | fp32 | 9.2 | 25.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.9 | 31.0 | 6/7 | 5.0 | 9.9 | n/a |
| 3 | sim8 | 7.3 | 32.0 | 6/7 | 5.8 | 10.4 | n/a |
| 3 | sim6 | 7.0 | 31.0 | 5/7 | 5.1 | 10.1 | n/a |
| 3 | sim4 | 2.3 | inf | 1/7 | inf | n/a | n/a |
| 3 | qat8 | 5.5 | 32.0 | 6/7 | 4.9 | 9.2 | n/a |
| 4 | fp32 | 8.4 | 25.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.7 | 60.0 | 5/7 | 32.4 | 8.6 | 13.0 |
| 4 | sim8 | 5.5 | 60.0 | 6/7 | 33.2 | 9.6 | 14.8 |
| 4 | sim6 | 8.5 | 30.0 | 5/7 | 5.4 | 12.3 | 7.9 |
| 4 | sim4 | 6.3 | 118.0 | 4/7 | 92.1 | 10.1 | n/a |
| 4 | qat8 | 6.1 | 25.0 | 7/7 | -0.8 | 10.4 | -2.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-2.2', '5.1', '-2.6', '-2.8', '2.8', '8.2', '0.1', '-0.3', '-5.1', '-7.3', '-7.6', '-7.9', '2.8', '0.3', '8.0', '-0.3', '3.2', '0.6', '8.5', '0.5']
95% band: (-7.7617859384808545, 8.360555555555555)

![sub-115 frontier](sub-115_frontier.png)

## sub-116

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 8.82e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/35 [(4, 0, 0.986), (4, 3, 0.9894), (0, 4, 0.9865)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.72 | 2.43 | 0.719 | 0.9973 | 6/7 |
| 1 | 4.84 | 2.42 | 0.780 | 0.9973 | 6/7 |
| 2 | 4.83 | 2.27 | 0.765 | 0.9975 | 6/7 |
| 3 | 5.36 | 2.32 | 0.758 | 0.9974 | 6/7 |
| 4 | 5.70 | 2.72 | 0.754 | 0.9970 | 6/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.43 | 0.33 | 7.4 |
| 1 | 2.42 | 0.18 | 13.4 |
| 2 | 2.27 | 0.27 | 8.4 |
| 3 | 2.32 | 0.24 | 9.7 |
| 4 | 2.72 | 0.39 | 7.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.9 | 18.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.4 | 26.0 | 6/7 | 8.8 | 13.5 | 17.8 |
| 0 | sim8 | 8.2 | 26.0 | 6/7 | 8.2 | 12.3 | 15.5 |
| 0 | sim6 | 5.3 | 62.0 | 5/7 | 41.8 | 10.2 | n/a |
| 0 | sim4 | 10.6 | inf | 2/7 | inf | n/a | n/a |
| 0 | qat8 | 6.2 | 15.0 | 6/7 | -3.6 | 10.8 | -3.1 |
| 1 | fp32 | 4.3 | 13.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.5 | 20.0 | 5/7 | 8.5 | 15.0 | n/a |
| 1 | sim8 | 4.6 | 20.0 | 5/7 | 7.5 | 13.0 | n/a |
| 1 | sim6 | 8.9 | 50.0 | 5/7 | 48.7 | 19.4 | n/a |
| 1 | sim4 | 3.1 | 76.0 | 4/7 | 63.0 | 8.7 | n/a |
| 1 | qat8 | 4.6 | 17.0 | 6/7 | 4.0 | 12.5 | 22.1 |
| 2 | fp32 | 6.5 | 13.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 4.8 | 24.0 | 5/7 | 6.8 | 9.2 | 14.4 |
| 2 | sim8 | 5.5 | 24.0 | 5/7 | 8.3 | 10.2 | 15.2 |
| 2 | sim6 | 5.5 | inf | 2/7 | inf | n/a | n/a |
| 2 | sim4 | 3.1 | inf | 3/7 | 86.9 | 7.9 | n/a |
| 2 | qat8 | 4.1 | 19.0 | 6/7 | 4.8 | 9.5 | 14.2 |
| 3 | fp32 | 5.8 | 16.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.3 | 19.0 | 6/7 | 2.1 | 10.3 | 4.8 |
| 3 | sim8 | 4.1 | 19.0 | 6/7 | 2.1 | 10.2 | 5.1 |
| 3 | sim6 | 6.0 | 54.0 | 5/7 | 38.1 | 12.6 | n/a |
| 3 | sim4 | 6.7 | inf | 3/7 | inf | n/a | n/a |
| 3 | qat8 | 3.4 | 19.0 | 6/7 | 1.0 | 8.0 | 8.2 |
| 4 | fp32 | 9.4 | 13.0 | 6/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.8 | 18.0 | 6/7 | 2.5 | 7.7 | 9.4 |
| 4 | sim8 | 3.1 | 18.0 | 6/7 | 2.2 | 7.5 | 7.1 |
| 4 | sim6 | 3.1 | 45.0 | 6/7 | 22.7 | 7.7 | n/a |
| 4 | sim4 | 12.0 | 64.0 | 5/7 | 53.3 | 16.6 | n/a |
| 4 | qat8 | 7.0 | 14.0 | 6/7 | -0.5 | 8.9 | -0.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-9.7', '-5.7', '-3.2', '-4.2', '9.0', '4.9', '4.7', '3.2', '7.0', '-2.8', '2.6', '1.5', '4.7', '-4.9', '-1.0', '-1.1', '3.1', '-6.0', '-1.3', '1.0']
95% band: (-7.981633771929825, 8.049999999999997)

![sub-116 frontier](sub-116_frontier.png)

## sub-117

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 1.01e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9868 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9983 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9900 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9890 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/20 [(0, 0, 0.9667), (2, 0, 1.0), (0, 1, 0.9815), (2, 2, 1.0), (0, 3, 0.9813), (3, 3, 0.9874), (0, 4, 0.9746)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 11.94 | 10.92 | 0.000 | 0.9894 | 0/11 |
| 1 | 7.06 | 4.91 | 0.050 | 0.9949 | 1/11 |
| 2 | 1.50 | 0.63 | 0.000 | 0.9994 | 0/11 |
| 3 | 8.95 | 7.60 | 0.000 | 0.9922 | 0/11 |
| 4 | 9.98 | 9.70 | 0.000 | 0.9905 | 0/11 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 10.92 | 0.30 | 36.4 |
| 1 | 4.91 | 0.35 | 13.9 |
| 2 | 0.63 | 0.20 | 3.1 |
| 3 | 7.60 | 0.41 | 18.7 |
| 4 | 9.70 | 0.29 | 33.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.2 | inf | 0/11 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.7 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim8 | 5.7 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim6 | 0.8 | inf | 0/11 | n/a | n/a | n/a |
| 0 | sim4 | 4.1 | inf | 0/11 | n/a | n/a | n/a |
| 0 | qat8 | 4.9 | inf | 0/11 | n/a | n/a | n/a |
| 1 | fp32 | 8.5 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.5 | inf | 1/11 | n/a | n/a | n/a |
| 1 | sim8 | 2.3 | inf | 1/11 | n/a | n/a | n/a |
| 1 | sim6 | 8.0 | inf | 0/11 | n/a | n/a | n/a |
| 1 | sim4 | 11.8 | inf | 0/11 | n/a | n/a | n/a |
| 1 | qat8 | 3.3 | inf | 1/11 | n/a | n/a | n/a |
| 2 | fp32 | 4.9 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 1.5 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim8 | 2.1 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim6 | 0.3 | inf | 0/11 | n/a | n/a | n/a |
| 2 | sim4 | 2.3 | inf | 0/11 | n/a | n/a | n/a |
| 2 | qat8 | 2.6 | inf | 0/11 | n/a | n/a | n/a |
| 3 | fp32 | 9.8 | inf | 1/11 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 4.4 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim8 | 5.7 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim6 | 5.7 | inf | 0/11 | n/a | n/a | n/a |
| 3 | sim4 | 7.4 | inf | 0/11 | n/a | n/a | n/a |
| 3 | qat8 | 5.4 | inf | 0/11 | n/a | n/a | n/a |
| 4 | fp32 | 6.9 | inf | 0/11 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 1.8 | inf | 0/11 | n/a | n/a | n/a |
| 4 | sim8 | 3.3 | inf | 0/11 | n/a | n/a | n/a |
| 4 | sim6 | 5.1 | inf | 0/11 | n/a | n/a | n/a |
| 4 | sim4 | 5.9 | inf | 0/11 | n/a | n/a | n/a |
| 4 | qat8 | 4.9 | inf | 0/11 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-117 frontier](sub-117_frontier.png)

## sub-119

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 1.33e-05
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9961 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9962 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9961 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9962 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/20

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.73 | 1.00 | 0.276 | 0.9989 | 8/14 |
| 1 | 3.54 | 0.98 | 0.436 | 0.9989 | 8/14 |
| 2 | 3.39 | 1.01 | 0.341 | 0.9989 | 6/14 |
| 3 | 3.39 | 1.04 | 0.291 | 0.9988 | 6/14 |
| 4 | 3.36 | 1.00 | 0.354 | 0.9989 | 5/14 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.00 | 0.17 | 6.0 |
| 1 | 0.98 | 0.13 | 7.6 |
| 2 | 1.01 | 0.13 | 7.9 |
| 3 | 1.04 | 0.14 | 7.2 |
| 4 | 1.00 | 0.17 | 5.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.0 | 22.5 | 10/14 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 5.1 | inf | 0/14 | inf | n/a | n/a |
| 0 | sim8 | 3.5 | inf | 0/14 | inf | n/a | n/a |
| 0 | sim6 | 2.6 | inf | 0/14 | inf | n/a | n/a |
| 0 | sim4 | 1.8 | inf | 0/14 | inf | n/a | n/a |
| 0 | qat8 | 2.9 | inf | 1/14 | inf | n/a | n/a |
| 1 | fp32 | 3.1 | 59.0 | 8/14 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.9 | inf | 0/14 | inf | n/a | n/a |
| 1 | sim8 | 1.0 | inf | 0/14 | inf | n/a | n/a |
| 1 | sim6 | 1.8 | inf | 1/14 | inf | n/a | n/a |
| 1 | sim4 | 5.3 | inf | 0/14 | inf | n/a | n/a |
| 1 | qat8 | 4.1 | inf | 0/14 | inf | n/a | n/a |
| 2 | fp32 | 3.1 | inf | 6/14 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 2.0 | inf | 0/14 | n/a | n/a | n/a |
| 2 | sim8 | 1.9 | inf | 0/14 | n/a | n/a | n/a |
| 2 | sim6 | 1.7 | inf | 0/14 | n/a | n/a | n/a |
| 2 | sim4 | 2.8 | inf | 0/14 | n/a | n/a | n/a |
| 2 | qat8 | 4.2 | inf | 0/14 | n/a | n/a | n/a |
| 3 | fp32 | 3.5 | inf | 7/14 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 1.8 | inf | 0/14 | n/a | n/a | n/a |
| 3 | sim8 | 1.3 | inf | 0/14 | n/a | n/a | n/a |
| 3 | sim6 | 4.2 | inf | 1/14 | n/a | n/a | n/a |
| 3 | sim4 | 1.5 | inf | 0/14 | n/a | n/a | n/a |
| 3 | qat8 | 3.3 | inf | 0/14 | n/a | n/a | n/a |
| 4 | fp32 | 4.1 | 75.5 | 8/14 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.8 | inf | 0/14 | inf | n/a | n/a |
| 4 | sim8 | 2.4 | inf | 1/14 | inf | n/a | n/a |
| 4 | sim6 | 2.7 | inf | 0/14 | inf | n/a | n/a |
| 4 | sim4 | 10.6 | inf | 1/14 | inf | n/a | n/a |
| 4 | qat8 | 4.7 | inf | 1/14 | inf | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['28.8', 'inf', 'inf', '53.1', '-35.3', 'inf', 'inf', '17.5', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', '-53.2', '-25.3', 'inf', 'inf']
95% band: (-51.0, 50.08135775862069)

![sub-119 frontier](sub-119_frontier.png)

## sub-120

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 2.62e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9959 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9970 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9922 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 1/15 [(0, 3, 1.0)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.80 | 0.40 | 0.000 | 0.9993 | 0/10 |
| 1 | 5.59 | 1.60 | 0.000 | 0.9974 | 0/10 |
| 2 | 4.40 | 0.80 | 0.000 | 0.9987 | 0/10 |
| 3 | 3.60 | 1.20 | 0.000 | 0.9980 | 0/10 |
| 4 | 7.99 | 1.20 | 0.000 | 0.9988 | 0/10 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.40 | 0.40 | 1.0 |
| 1 | 1.60 | 0.00 | n/a |
| 2 | 0.80 | 0.40 | 2.0 |
| 3 | 1.20 | 0.80 | 1.5 |
| 4 | 1.20 | 0.40 | 3.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.6 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim6 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim4 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 0 | qat8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 1 | fp32 | 0.0 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim6 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 1 | sim4 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 1 | qat8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 2 | fp32 | 9.6 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 2 | sim8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 2 | sim6 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 2 | sim4 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 2 | qat8 | 9.6 | inf | 0/10 | n/a | n/a | n/a |
| 3 | fp32 | 19.2 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim8 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim6 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim4 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 3 | qat8 | 19.2 | inf | 0/10 | n/a | n/a | n/a |
| 4 | fp32 | 9.6 | inf | 0/10 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim6 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim4 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | qat8 | 0.0 | inf | 0/10 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-120 frontier](sub-120_frontier.png)

## sub-121

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 5.60e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/20 [(3, 0, 0.9873), (3, 1, 0.9883), (3, 2, 0.9869), (3, 3, 0.9876), (3, 4, 0.9872)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 6.35 | 3.38 | 0.644 | 0.9962 | 4/4 |
| 1 | 5.27 | 2.63 | 0.507 | 0.9970 | 3/4 |
| 2 | 5.29 | 3.03 | 0.669 | 0.9966 | 4/4 |
| 3 | 5.93 | 3.18 | 0.466 | 0.9963 | 3/4 |
| 4 | 6.10 | 2.98 | 0.561 | 0.9967 | 3/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 3.38 | 0.37 | 9.2 |
| 1 | 2.63 | 0.49 | 5.4 |
| 2 | 3.03 | 0.42 | 7.1 |
| 3 | 3.18 | 0.42 | 7.5 |
| 4 | 2.98 | 0.48 | 6.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.8 | 18.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.2 | 59.5 | 3/4 | 42.5 | 14.0 | n/a |
| 0 | sim8 | 4.9 | inf | 2/4 | inf | n/a | n/a |
| 0 | sim6 | 13.9 | 65.0 | 3/4 | 48.9 | 15.8 | n/a |
| 0 | sim4 | 1.2 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 8.8 | 61.0 | 3/4 | 43.0 | 12.0 | n/a |
| 1 | fp32 | 11.8 | 31.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.3 | 59.5 | 3/4 | 26.8 | 9.7 | n/a |
| 1 | sim8 | 8.8 | 59.5 | 3/4 | 26.9 | 9.7 | n/a |
| 1 | sim6 | 11.8 | 62.5 | 3/4 | 31.0 | 12.0 | n/a |
| 1 | sim4 | 3.5 | inf | 2/4 | inf | n/a | n/a |
| 1 | qat8 | 7.4 | 63.0 | 3/4 | 29.8 | 8.5 | n/a |
| 2 | fp32 | 10.2 | 13.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.1 | 63.5 | 3/4 | 49.2 | 10.4 | n/a |
| 2 | sim8 | 9.0 | 64.0 | 3/4 | 50.0 | 11.0 | n/a |
| 2 | sim6 | 12.3 | 65.5 | 3/4 | 52.9 | 13.8 | n/a |
| 2 | sim4 | 3.2 | inf | 1/4 | inf | n/a | n/a |
| 2 | qat8 | 8.3 | 53.5 | 3/4 | 39.3 | 10.5 | n/a |
| 3 | fp32 | 10.2 | 31.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 9.3 | 37.5 | 3/4 | 6.1 | 11.3 | n/a |
| 3 | sim8 | 9.0 | 37.5 | 3/4 | 6.1 | 11.2 | n/a |
| 3 | sim6 | 10.0 | 68.5 | 3/4 | 37.4 | 11.9 | n/a |
| 3 | sim4 | 5.1 | inf | 2/4 | inf | n/a | n/a |
| 3 | qat8 | 7.6 | 33.0 | 3/4 | -4.6 | 10.2 | -1.8 |
| 4 | fp32 | 11.6 | 31.0 | 3/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.9 | 42.5 | 3/4 | -11.3 | 7.5 | -4.6 |
| 4 | sim8 | 4.9 | 20.5 | 4/4 | -12.7 | 7.7 | -7.5 |
| 4 | sim6 | 9.7 | inf | 2/4 | inf | n/a | n/a |
| 4 | sim4 | 7.4 | inf | 2/4 | inf | n/a | n/a |
| 4 | qat8 | 7.9 | 31.5 | 3/4 | -0.9 | 9.2 | -2.4 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['15.8', '-0.8', '14.2', '14.8', '-14.2', '-18.8', '-0.8', '-1.0', '4.2', '19.2', '17.5', '18.4', '-13.3', '1.7', '-17.5', '0.9', '-13.7', '0.7', '-18.2', '-0.3']
95% band: (-18.530147058823527, 18.813461538461535)

![sub-121 frontier](sub-121_frontier.png)

## sub-122

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 20/20 jobs; ONNX FP32 export max |logit diff| 8.58e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9762 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9747 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9762 (OUTSIDE 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9766 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9757 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 8/20 [(0, 0, 0.9269), (0, 1, 0.9261), (3, 1, 0.9892), (0, 2, 0.9276), (3, 2, 0.9892), (0, 3, 0.9267), (0, 4, 0.9267), (3, 4, 0.9894)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 21.46 | 17.48 | 0.000 | 0.9814 | 0/4 |
| 1 | 23.05 | 18.33 | 0.000 | 0.9804 | 0/4 |
| 2 | 21.58 | 17.55 | 0.000 | 0.9813 | 0/4 |
| 3 | 21.28 | 17.19 | 0.000 | 0.9817 | 0/4 |
| 4 | 21.88 | 17.36 | 0.000 | 0.9815 | 0/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 17.48 | 0.51 | 34.2 |
| 1 | 18.33 | 0.62 | 29.8 |
| 2 | 17.55 | 0.59 | 29.9 |
| 3 | 17.19 | 0.47 | 36.9 |
| 4 | 17.36 | 0.50 | 35.0 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.3 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.3 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim8 | 9.4 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim6 | 4.3 | inf | 0/4 | n/a | n/a | n/a |
| 0 | sim4 | 0.4 | inf | 0/4 | n/a | n/a | n/a |
| 0 | qat8 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 1 | fp32 | 14.8 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim8 | 11.5 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim6 | 1.1 | inf | 0/4 | n/a | n/a | n/a |
| 1 | sim4 | 1.8 | inf | 0/4 | n/a | n/a | n/a |
| 1 | qat8 | 9.0 | inf | 0/4 | n/a | n/a | n/a |
| 2 | fp32 | 14.1 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 13.3 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim8 | 13.7 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim6 | 4.3 | inf | 0/4 | n/a | n/a | n/a |
| 2 | sim4 | 1.4 | inf | 0/4 | n/a | n/a | n/a |
| 2 | qat8 | 13.0 | inf | 0/4 | n/a | n/a | n/a |
| 3 | fp32 | 11.2 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim8 | 11.9 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim6 | 3.2 | inf | 0/4 | n/a | n/a | n/a |
| 3 | sim4 | 1.4 | inf | 0/4 | n/a | n/a | n/a |
| 3 | qat8 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 4 | fp32 | 11.9 | inf | 0/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 13.0 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim8 | 11.2 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim6 | 3.2 | inf | 0/4 | n/a | n/a | n/a |
| 4 | sim4 | 1.8 | inf | 0/4 | n/a | n/a | n/a |
| 4 | qat8 | 11.5 | inf | 0/4 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![sub-122 frontier](sub-122_frontier.png)

## Pooled across patients (pre-registered: median over seeds per patient, then over patients)

- FP32 seed-pair null: n = 1060 ordered pairs, 95% band (-23.1, 24.84)
- int8: pooled excess latency 35.49 s over 53 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 265, censored 52, undefined 141
- sim8: pooled excess latency 14.00 s over 53 patient(s) [inside the null band, at/above the 2 s floor]; patient-seed values 265, censored 45, undefined 141
- sim6: pooled excess latency inf s over 53 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 265, censored 80, undefined 141
- sim4: pooled excess latency inf s over 53 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 265, censored 111, undefined 141
- qat8: pooled excess latency 1.59 s over 53 patient(s) [inside the null band, below the 2 s floor]; patient-seed values 265, censored 22, undefined 141

**Stage 0 kill rule** (stop if INT8, sim6 and sim4 are each inside the band or below 2 s): CONTINUE
