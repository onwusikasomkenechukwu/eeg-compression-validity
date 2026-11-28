# Stage 0 summary

## chb01

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 28/35 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9887 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9910 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9896 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9906 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 14/35 [(0, 0, 0.9845), (2, 0, 0.9723), (6, 0, 0.9724), (2, 1, 0.9776), (6, 1, 0.9823), (0, 2, 0.9887), (2, 2, 0.9839), (6, 2, 0.9731), (0, 3, 0.984), (2, 3, 0.9737), (6, 3, 0.9763), (0, 4, 0.9849), (2, 4, 0.9816), (6, 4, 0.9767)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.50 | 3.50 | 0.856 | 0.9922 | 7/7 |
| 1 | 3.85 | 1.90 | 0.880 | 0.9958 | 7/7 |
| 2 | 3.95 | 2.27 | 0.856 | 0.9949 | 7/7 |
| 3 | 4.64 | 2.27 | 0.880 | 0.9950 | 7/7 |
| 4 | 4.07 | 2.10 | 0.856 | 0.9953 | 7/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 3.50 | 0.74 | 4.7 |
| 1 | 1.90 | 0.67 | 2.9 |
| 2 | 2.27 | 0.54 | 4.2 |
| 3 | 2.27 | 0.91 | 2.5 |
| 4 | 2.10 | 0.49 | 4.2 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 17.8 | 10.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 21.9 | 11.0 | 7/7 | 2.4 | 14.8 | 7.4 |
| 0 | sim8 | 20.1 | 10.0 | 7/7 | 0.7 | 13.5 | 2.4 |
| 0 | sim6 | 12.4 | 11.0 | 7/7 | -0.1 | 9.8 | -0.6 |
| 0 | sim4 | 6.5 | inf | 1/7 | inf | n/a | n/a |
| 0 | qat8 | 24.9 | 10.0 | 7/7 | 1.4 | 14.8 | 7.1 |
| 1 | fp32 | 16.0 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 12.4 | 10.0 | 7/7 | -0.1 | 9.8 | -0.3 |
| 1 | sim8 | 14.8 | 9.0 | 7/7 | -0.3 | 11.4 | -1.2 |
| 1 | sim6 | 8.3 | 10.0 | 7/7 | -0.9 | 8.3 | -3.6 |
| 1 | sim4 | 0.6 | inf | 0/7 | inf | n/a | n/a |
| 1 | qat8 | 15.4 | 10.0 | 7/7 | 0.9 | 11.8 | 4.1 |
| 2 | fp32 | 13.0 | 10.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 10.7 | 10.0 | 7/7 | -0.4 | 11.3 | -2.4 |
| 2 | sim8 | 11.8 | 10.0 | 7/7 | -0.2 | 11.7 | -1.2 |
| 2 | sim6 | 13.0 | 10.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | sim4 | 0.6 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 13.6 | 10.0 | 7/7 | 0.2 | 12.5 | 0.6 |
| 3 | fp32 | 21.9 | 10.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 14.2 | 10.0 | 7/7 | -1.5 | 8.9 | -7.7 |
| 3 | sim8 | 21.3 | 10.0 | 7/7 | -0.1 | 11.8 | -0.6 |
| 3 | sim6 | 17.8 | 10.0 | 7/7 | -0.9 | 10.2 | -4.1 |
| 3 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 3 | qat8 | 18.9 | 10.0 | 7/7 | -0.6 | 10.9 | -3.0 |
| 4 | fp32 | 11.8 | 8.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.8 | inf | 3/7 | inf | n/a | n/a |
| 4 | sim8 | 15.4 | 8.0 | 7/7 | 1.5 | 15.0 | 3.6 |
| 4 | sim6 | 6.5 | 9.0 | 7/7 | -0.5 | 9.0 | -1.8 |
| 4 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 4 | qat8 | 17.8 | 8.0 | 7/7 | 2.7 | 17.3 | 5.9 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.5', '-0.9', '1.1', '-2.7', '1.9', '0.4', '2.5', '-1.5', '2.4', '0.4', '2.6', '-2.1', '-0.8', '-2.5', '-1.7', '-3.2', '5.2', '3.0', '2.7', '5.1']
95% band: (-2.9431034482758625, 5.172857142857143)

![chb01 frontier](chb01_frontier.png)

## chb02

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 2/15 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9929 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9925 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9921 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9917 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 5/15 [(0, 0, 0.9859), (0, 1, 0.9857), (0, 2, 0.9889), (0, 3, 0.9848), (0, 4, 0.9844)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.26 | 1.08 | 0.545 | 0.9977 | 2/3 |
| 1 | 3.91 | 1.05 | 0.879 | 0.9977 | 3/3 |
| 2 | 2.72 | 0.68 | 0.545 | 0.9985 | 2/3 |
| 3 | 3.60 | 1.08 | 0.545 | 0.9976 | 2/3 |
| 4 | 3.86 | 1.79 | 0.545 | 0.9961 | 2/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.08 | 0.57 | 1.9 |
| 1 | 1.05 | 0.40 | 2.6 |
| 2 | 0.68 | 0.45 | 1.5 |
| 3 | 1.08 | 0.45 | 2.4 |
| 4 | 1.79 | 0.57 | 3.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 13.6 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 12.2 | 13.0 | 3/3 | -0.4 | 11.3 | -1.4 |
| 0 | sim8 | 11.6 | 13.0 | 3/3 | -0.4 | 11.1 | -2.0 |
| 0 | sim6 | 6.8 | 13.0 | 3/3 | -2.3 | 7.3 | -6.8 |
| 0 | sim4 | 0.7 | 62.0 | 2/3 | 44.0 | 4.0 | n/a |
| 0 | qat8 | 14.3 | 13.0 | 3/3 | 0.3 | 12.6 | 0.7 |
| 1 | fp32 | 9.5 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.1 | 14.0 | 2/3 | -0.6 | 8.8 | -2.0 |
| 1 | sim8 | 8.8 | 13.0 | 3/3 | -0.2 | 11.6 | -0.7 |
| 1 | sim6 | 2.7 | 13.0 | 3/3 | -3.6 | 4.9 | -6.8 |
| 1 | sim4 | 0.7 | inf | 1/3 | inf | n/a | n/a |
| 1 | qat8 | 16.3 | 12.0 | 3/3 | 1.8 | 17.6 | 4.1 |
| 2 | fp32 | 10.9 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 10.9 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | sim8 | 10.2 | 13.0 | 3/3 | -0.3 | 11.4 | -0.7 |
| 2 | sim6 | 4.8 | 13.0 | 3/3 | -2.0 | 8.0 | -6.1 |
| 2 | sim4 | 0.7 | 71.0 | 2/3 | 38.0 | 4.0 | n/a |
| 2 | qat8 | 10.2 | 13.0 | 3/3 | -0.2 | 11.6 | -0.7 |
| 3 | fp32 | 10.9 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 15.7 | 13.0 | 3/3 | 2.4 | 16.8 | 4.8 |
| 3 | sim8 | 10.2 | 13.0 | 3/3 | -0.2 | 11.7 | -0.7 |
| 3 | sim6 | 4.1 | 13.0 | 3/3 | -4.0 | 4.0 | -6.8 |
| 3 | sim4 | 0.7 | inf | 1/3 | 50.0 | 4.0 | n/a |
| 3 | qat8 | 18.4 | 13.0 | 3/3 | 1.8 | 15.7 | 7.5 |
| 4 | fp32 | 13.6 | 12.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.6 | 12.0 | 3/3 | -0.6 | 10.8 | -2.0 |
| 4 | sim8 | 15.0 | 12.0 | 3/3 | 0.8 | 13.6 | 1.4 |
| 4 | sim6 | 8.8 | 12.0 | 3/3 | -2.1 | 7.8 | -4.8 |
| 4 | sim4 | 0.7 | inf | 1/3 | inf | n/a | n/a |
| 4 | qat8 | 17.7 | 11.0 | 3/3 | 2.3 | 18.7 | 3.4 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.0', '-0.7', '-0.7', '-1.0', '1.3', '1.0', '0.7', '3.0', '0.9', '-0.3', '0.0', '2.0', '0.9', '-0.3', '0.0', '2.0', '1.0', '0.0', '0.3', '0.3']
95% band: (-1.0, 2.5249999999999986)

![chb02 frontier](chb02_frontier.png)

## chb03

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 35/35 jobs; ONNX FP32 export max |logit diff| 5.48e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9897 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9891 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9901 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9907 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9904 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 19/35 [(1, 0, 0.9827), (2, 0, 0.98), (4, 0, 0.9863), (6, 0, 0.9845), (1, 1, 0.9875), (2, 1, 0.9678), (4, 1, 0.986), (6, 1, 0.9884), (2, 2, 0.9701), (4, 2, 0.9882), (6, 2, 0.9873), (1, 3, 0.9828), (2, 3, 0.9835), (4, 3, 0.9873), (6, 3, 0.9862), (1, 4, 0.9869), (2, 4, 0.978), (4, 4, 0.988), (6, 4, 0.9844)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.63 | 2.95 | 0.870 | 0.9935 | 7/7 |
| 1 | 4.84 | 3.21 | 0.854 | 0.9931 | 7/7 |
| 2 | 4.82 | 3.34 | 0.849 | 0.9928 | 7/7 |
| 3 | 3.89 | 2.55 | 0.846 | 0.9944 | 7/7 |
| 4 | 4.79 | 3.16 | 0.870 | 0.9930 | 7/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.95 | 0.61 | 4.9 |
| 1 | 3.21 | 0.76 | 4.2 |
| 2 | 3.34 | 0.66 | 5.1 |
| 3 | 2.55 | 0.58 | 4.4 |
| 4 | 3.16 | 0.74 | 4.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 14.5 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 13.9 | 9.0 | 7/7 | -0.2 | 11.6 | -0.6 |
| 0 | sim8 | 12.6 | 9.0 | 7/7 | -0.5 | 11.0 | -1.9 |
| 0 | sim6 | 4.4 | 9.0 | 7/7 | -4.0 | 4.0 | -10.1 |
| 0 | sim4 | 0.0 | inf | 2/7 | 24.0 | 4.0 | n/a |
| 0 | qat8 | 17.1 | 9.0 | 7/7 | 1.3 | 14.7 | 2.5 |
| 1 | fp32 | 18.3 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 11.4 | 9.0 | 7/7 | -1.7 | 8.6 | -6.9 |
| 1 | sim8 | 14.5 | 9.0 | 7/7 | -0.9 | 10.2 | -3.8 |
| 1 | sim6 | 3.2 | 9.0 | 7/7 | -4.0 | 4.0 | -15.2 |
| 1 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 1 | qat8 | 15.8 | 9.0 | 7/7 | -0.6 | 10.9 | -2.5 |
| 2 | fp32 | 15.8 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 12.0 | 9.0 | 7/7 | -2.1 | 7.8 | -3.8 |
| 2 | sim8 | 15.2 | 9.0 | 7/7 | -0.3 | 11.3 | -0.6 |
| 2 | sim6 | 5.7 | 9.0 | 7/7 | -3.5 | 5.0 | -10.1 |
| 2 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 16.4 | 9.0 | 7/7 | 0.4 | 12.8 | 0.6 |
| 3 | fp32 | 13.9 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 10.1 | 9.0 | 6/7 | -1.5 | 9.0 | -3.8 |
| 3 | sim8 | 12.6 | 9.0 | 7/7 | -0.4 | 11.3 | -1.3 |
| 3 | sim6 | 6.9 | 10.0 | 7/7 | -1.5 | 6.9 | -5.4 |
| 3 | sim4 | 10.7 | 38.0 | 5/7 | 26.5 | 6.0 | n/a |
| 3 | qat8 | 14.5 | 9.0 | 7/7 | 0.2 | 12.5 | 0.6 |
| 4 | fp32 | 17.7 | 8.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 17.1 | 9.0 | 7/7 | 0.7 | 11.4 | 1.6 |
| 4 | sim8 | 15.2 | 8.0 | 7/7 | -0.7 | 10.5 | -2.5 |
| 4 | sim6 | 9.5 | 9.0 | 7/7 | -1.2 | 7.4 | -5.1 |
| 4 | sim4 | 3.8 | 36.0 | 5/7 | 11.0 | 4.0 | n/a |
| 4 | qat8 | 18.9 | 9.0 | 7/7 | 1.7 | 13.3 | 3.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.2', '0.8', '-0.2', '0.7', '-0.8', '-1.6', '-1.6', '-1.2', '-0.3', '0.8', '-0.7', '0.0', '0.7', '1.4', '1.2', '1.0', '0.3', '1.2', '-0.2', '-0.3']
95% band: (-1.5788888888888895, 1.3050000000000004)

![chb03 frontier](chb03_frontier.png)

## chb04

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 3/15 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9970 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9963 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9960 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9969 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 1.31 | 0.56 | 0.334 | 0.9988 | 2/4 |
| 1 | 1.82 | 0.81 | 0.495 | 0.9982 | 3/4 |
| 2 | 1.72 | 0.74 | 0.347 | 0.9983 | 3/4 |
| 3 | 1.73 | 0.84 | 0.458 | 0.9981 | 3/4 |
| 4 | 1.32 | 0.42 | 0.502 | 0.9991 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.56 | 0.20 | 2.8 |
| 1 | 0.81 | 0.37 | 2.2 |
| 2 | 0.74 | 0.30 | 2.4 |
| 3 | 0.84 | 0.35 | 2.4 |
| 4 | 0.42 | 0.29 | 1.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.8 | 18.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 3.2 | 18.5 | 3/4 | -1.4 | 9.1 | -1.5 |
| 0 | sim8 | 3.5 | 18.5 | 3/4 | -1.6 | 8.8 | -1.2 |
| 0 | sim6 | 0.9 | inf | 1/4 | inf | n/a | n/a |
| 0 | sim4 | 0.5 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 5.7 | 14.5 | 4/4 | -3.1 | 13.7 | -1.4 |
| 1 | fp32 | 8.8 | 17.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.8 | 16.5 | 3/4 | -2.7 | 8.6 | -5.0 |
| 1 | sim8 | 7.1 | 17.0 | 3/4 | -1.0 | 10.7 | -2.0 |
| 1 | sim6 | 1.2 | inf | 1/4 | inf | n/a | n/a |
| 1 | sim4 | 4.5 | inf | 2/4 | inf | n/a | n/a |
| 1 | qat8 | 10.3 | 18.0 | 4/4 | 1.6 | 14.1 | 2.7 |
| 2 | fp32 | 7.2 | 19.5 | 3/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 5.7 | 19.0 | 3/4 | -1.1 | 10.8 | -1.9 |
| 2 | sim8 | 5.4 | 18.5 | 3/4 | -2.1 | 9.8 | -2.5 |
| 2 | sim6 | 0.2 | inf | 1/4 | inf | n/a | n/a |
| 2 | sim4 | 0.2 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 8.6 | 17.0 | 3/4 | -1.6 | 13.9 | -1.9 |
| 3 | fp32 | 8.5 | 15.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.5 | 18.5 | 4/4 | 2.2 | 10.4 | 4.6 |
| 3 | sim8 | 7.2 | 15.5 | 4/4 | -0.9 | 10.5 | -1.2 |
| 3 | sim6 | 1.8 | 24.0 | 3/4 | 5.3 | 5.1 | n/a |
| 3 | sim4 | 3.2 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 12.0 | 16.0 | 4/4 | 3.6 | 16.9 | 4.2 |
| 4 | fp32 | 6.9 | 18.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.5 | 19.0 | 4/4 | 0.1 | 11.3 | 0.2 |
| 4 | sim8 | 6.5 | 19.0 | 4/4 | 0.1 | 11.3 | 0.2 |
| 4 | sim6 | 3.1 | inf | 2/4 | inf | n/a | n/a |
| 4 | sim4 | 0.9 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 6.2 | 18.0 | 4/4 | -1.0 | 10.9 | -1.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['4.6', '3.5', '1.3', '1.9', '-4.1', '1.1', '-2.2', '-0.3', '-5.7', '-0.6', '-2.7', '-1.2', '-2.0', '2.3', '3.3', '1.9', '-4.6', '0.7', '1.3', '-1.3']
95% band: (-5.147, 4.077499999999999)

![chb04 frontier](chb04_frontier.png)

## chb05

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 20/25 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9929 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/25 [(4, 1, 0.9874), (1, 2, 0.9889), (4, 2, 0.9888), (1, 3, 0.9887), (4, 3, 0.9884), (1, 4, 0.9867), (4, 4, 0.9899)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.13 | 0.62 | 0.912 | 0.9986 | 5/5 |
| 1 | 2.67 | 0.77 | 0.912 | 0.9982 | 5/5 |
| 2 | 3.23 | 0.79 | 0.899 | 0.9982 | 5/5 |
| 3 | 2.77 | 0.77 | 0.926 | 0.9982 | 5/5 |
| 4 | 2.92 | 1.23 | 0.912 | 0.9973 | 5/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.62 | 0.49 | 1.3 |
| 1 | 0.77 | 0.51 | 1.5 |
| 2 | 0.79 | 0.56 | 1.4 |
| 3 | 0.77 | 0.49 | 1.6 |
| 4 | 1.23 | 0.69 | 1.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.7 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.2 | 12.0 | 5/5 | -1.3 | 9.3 | -2.5 |
| 0 | sim8 | 9.8 | 12.0 | 5/5 | -1.0 | 10.0 | -1.8 |
| 0 | sim6 | 6.2 | 12.0 | 5/5 | -2.3 | 7.4 | -5.5 |
| 0 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 0 | qat8 | 11.7 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | fp32 | 12.3 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 12.9 | 12.0 | 5/5 | 0.4 | 12.8 | 0.6 |
| 1 | sim8 | 11.7 | 12.0 | 5/5 | -0.1 | 11.8 | -0.6 |
| 1 | sim6 | 5.5 | 12.0 | 5/5 | -2.0 | 8.0 | -6.8 |
| 1 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 1 | qat8 | 12.9 | 13.0 | 5/5 | 1.2 | 12.5 | 4.6 |
| 2 | fp32 | 13.5 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 11.7 | 11.0 | 5/5 | -1.4 | 11.1 | -3.7 |
| 2 | sim8 | 13.5 | 11.0 | 5/5 | -1.0 | 12.0 | -1.5 |
| 2 | sim6 | 6.8 | 11.0 | 5/5 | -2.7 | 8.6 | -8.9 |
| 2 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 2 | qat8 | 11.1 | 11.0 | 5/5 | -1.6 | 10.9 | -4.0 |
| 3 | fp32 | 11.7 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 12.3 | 12.0 | 5/5 | 0.2 | 12.3 | 0.6 |
| 3 | sim8 | 12.3 | 12.0 | 5/5 | 0.2 | 12.4 | 0.6 |
| 3 | sim6 | 4.3 | 13.0 | 5/5 | -1.4 | 7.3 | -4.3 |
| 3 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 3 | qat8 | 12.9 | 12.0 | 5/5 | 0.5 | 13.0 | 1.2 |
| 4 | fp32 | 16.6 | 11.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 15.4 | 10.0 | 5/5 | -1.3 | 11.4 | -3.4 |
| 4 | sim8 | 16.0 | 11.0 | 5/5 | -0.2 | 11.7 | -0.6 |
| 4 | sim6 | 11.1 | 11.0 | 5/5 | -2.0 | 8.0 | -5.5 |
| 4 | sim4 | 0.6 | inf | 0/5 | inf | n/a | n/a |
| 4 | qat8 | 15.4 | 12.0 | 5/5 | 0.5 | 11.0 | 1.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.4', '0.9', '0.0', '0.8', '-0.3', '0.6', '-0.1', '0.6', '-0.9', '-0.2', '-0.4', '0.1', '0.0', '0.4', '0.9', '0.8', '-1.1', '0.2', '0.1', '0.0']
95% band: (-0.9846428571428572, 0.8571428571428577)

![chb05 frontier](chb05_frontier.png)

## chb06

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 18/35 jobs; ONNX FP32 export max |logit diff| 4.29e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/35 [(2, 0, 0.9871), (2, 1, 0.9874), (2, 2, 0.9877)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.23 | 0.39 | 0.148 | 0.9991 | 4/10 |
| 1 | 2.55 | 0.45 | 0.143 | 0.9990 | 3/10 |
| 2 | 2.64 | 0.57 | 0.052 | 0.9987 | 2/10 |
| 3 | 2.05 | 0.58 | 0.148 | 0.9985 | 4/10 |
| 4 | 2.07 | 0.30 | 0.100 | 0.9994 | 3/10 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.39 | 0.18 | 2.2 |
| 1 | 0.45 | 0.15 | 3.0 |
| 2 | 0.57 | 0.27 | 2.1 |
| 3 | 0.58 | 0.16 | 3.5 |
| 4 | 0.30 | 0.16 | 1.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 4.3 | 14.5 | 8/10 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 2.9 | 17.0 | 7/10 | 1.8 | 10.9 | 3.6 |
| 0 | sim8 | 2.9 | 15.0 | 8/10 | -0.4 | 10.8 | -0.7 |
| 0 | sim6 | 0.0 | inf | 1/10 | inf | n/a | n/a |
| 0 | sim4 | 0.4 | inf | 0/10 | inf | n/a | n/a |
| 0 | qat8 | 4.0 | 14.5 | 8/10 | -0.1 | 11.8 | -0.4 |
| 1 | fp32 | 3.6 | 15.5 | 9/10 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.7 | 16.0 | 8/10 | 3.1 | 13.7 | 1.9 |
| 1 | sim8 | 4.3 | 16.0 | 8/10 | 1.2 | 13.1 | 1.4 |
| 1 | sim6 | 0.0 | inf | 0/10 | inf | n/a | n/a |
| 1 | sim4 | 0.0 | inf | 0/10 | inf | n/a | n/a |
| 1 | qat8 | 4.0 | 14.0 | 8/10 | -1.2 | 12.7 | -1.3 |
| 2 | fp32 | 6.5 | 15.5 | 10/10 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 3.2 | inf | 4/10 | inf | n/a | 12.6 |
| 2 | sim8 | 5.0 | 17.5 | 10/10 | 0.3 | 10.7 | 0.3 |
| 2 | sim6 | 0.7 | inf | 0/10 | inf | n/a | n/a |
| 2 | sim4 | 0.0 | inf | 0/10 | inf | n/a | n/a |
| 2 | qat8 | 6.5 | 14.5 | 9/10 | -1.0 | 12.0 | -0.6 |
| 3 | fp32 | 4.0 | 13.0 | 10/10 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.0 | 14.0 | 10/10 | 2.7 | 13.7 | 2.5 |
| 3 | sim8 | 5.0 | 15.0 | 10/10 | 2.8 | 13.5 | 3.4 |
| 3 | sim6 | 0.7 | inf | 1/10 | inf | n/a | n/a |
| 3 | sim4 | 0.0 | inf | 0/10 | inf | n/a | n/a |
| 3 | qat8 | 5.0 | 13.0 | 10/10 | 1.0 | 14.0 | 1.1 |
| 4 | fp32 | 4.0 | 15.0 | 10/10 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 4.0 | 29.0 | 6/10 | 14.0 | 12.0 | 5.8 |
| 4 | sim8 | 4.7 | 15.0 | 9/10 | 1.8 | 14.0 | 0.7 |
| 4 | sim6 | 1.1 | inf | 2/10 | inf | n/a | n/a |
| 4 | sim4 | 0.4 | inf | 0/10 | inf | n/a | n/a |
| 4 | qat8 | 5.8 | 15.0 | 9/10 | 2.1 | 15.3 | 1.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.7', '5.0', '-1.6', '0.4', '1.9', '5.2', '-2.1', '11.5', '-2.0', '-1.2', '-3.4', '-1.5', '4.0', '2.4', '7.1', '2.0', '2.0', '0.4', '5.1', '-2.0']
95% band: (-2.8, 9.409999999999993)

![chb06 frontier](chb06_frontier.png)

## chb07

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 9/15 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.07 | 1.13 | 0.914 | 0.9975 | 3/3 |
| 1 | 2.22 | 1.45 | 0.886 | 0.9969 | 3/3 |
| 2 | 2.39 | 1.45 | 0.886 | 0.9969 | 3/3 |
| 3 | 2.04 | 1.03 | 0.886 | 0.9977 | 3/3 |
| 4 | 2.68 | 1.60 | 0.914 | 0.9966 | 3/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.13 | 0.45 | 2.5 |
| 1 | 1.45 | 0.42 | 3.5 |
| 2 | 1.45 | 0.43 | 3.3 |
| 3 | 1.03 | 0.37 | 2.8 |
| 4 | 1.60 | 0.39 | 4.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.7 | 13.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 8.9 | 13.0 | 3/3 | -2.2 | 7.7 | -1.8 |
| 0 | sim8 | 9.7 | 13.0 | 3/3 | -1.0 | 10.0 | -1.1 |
| 0 | sim6 | 1.8 | 33.0 | 2/3 | 7.0 | 4.0 | n/a |
| 0 | sim4 | 0.7 | inf | 0/3 | inf | n/a | n/a |
| 0 | qat8 | 10.0 | 10.0 | 3/3 | -3.3 | 11.4 | -2.7 |
| 1 | fp32 | 10.0 | 12.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 10.0 | 14.0 | 2/3 | 2.0 | 12.0 | 2.5 |
| 1 | sim8 | 8.9 | 12.0 | 3/3 | -1.2 | 9.6 | -1.1 |
| 1 | sim6 | 3.6 | 12.0 | 2/3 | -3.0 | 6.0 | -6.4 |
| 1 | sim4 | 0.4 | inf | 0/3 | inf | n/a | n/a |
| 1 | qat8 | 10.0 | 12.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | fp32 | 10.4 | 12.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.2 | 12.0 | 3/3 | -1.1 | 9.8 | -2.1 |
| 2 | sim8 | 9.7 | 12.0 | 3/3 | -0.8 | 10.4 | -0.7 |
| 2 | sim6 | 5.4 | 12.0 | 3/3 | -2.8 | 6.5 | -5.0 |
| 2 | sim4 | 0.4 | inf | 0/3 | inf | n/a | n/a |
| 2 | qat8 | 11.8 | 12.0 | 3/3 | 1.6 | 15.2 | 1.4 |
| 3 | fp32 | 8.9 | 11.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.2 | 14.0 | 3/3 | 1.8 | 10.5 | 2.9 |
| 3 | sim8 | 7.2 | 11.0 | 3/3 | -0.6 | 10.8 | -1.8 |
| 3 | sim6 | 6.1 | 12.0 | 3/3 | -0.5 | 9.1 | -0.9 |
| 3 | sim4 | 1.1 | 118.0 | 2/3 | 20.4 | 4.8 | n/a |
| 3 | qat8 | 10.0 | 10.0 | 3/3 | -0.1 | 13.7 | -0.2 |
| 4 | fp32 | 9.3 | 12.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.9 | 14.0 | 3/3 | -1.0 | 4.0 | -5.7 |
| 4 | sim8 | 7.5 | 12.0 | 3/3 | -1.2 | 9.5 | -1.8 |
| 4 | sim6 | 3.2 | 15.0 | 3/3 | -4.0 | 4.0 | -4.3 |
| 4 | sim4 | 1.8 | inf | 0/3 | inf | n/a | n/a |
| 4 | qat8 | 13.2 | 12.0 | 3/3 | 1.7 | 15.4 | 3.9 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.6', '-1.2', '-2.7', '-1.8', '1.8', '0.4', '-1.4', '-0.4', '1.4', '-0.3', '-1.5', '-0.6', '4.0', '1.9', '2.6', '1.2', '2.6', '0.6', '1.2', '-1.1']
95% band: (-2.255, 3.3349999999999977)

![chb07 frontier](chb07_frontier.png)

## chb08

Folds per seed: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5}

- Early stopping fired in 24/25 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9955 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/25 [(0, 0, 0.9892), (0, 3, 0.9815), (0, 4, 0.983)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.20 | 1.45 | 0.760 | 0.9967 | 5/5 |
| 1 | 1.85 | 0.75 | 0.738 | 0.9983 | 5/5 |
| 2 | 2.30 | 1.05 | 0.772 | 0.9976 | 5/5 |
| 3 | 2.80 | 1.00 | 0.736 | 0.9978 | 5/5 |
| 4 | 2.70 | 0.95 | 0.777 | 0.9979 | 5/5 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.45 | 0.50 | 2.9 |
| 1 | 0.75 | 0.35 | 2.1 |
| 2 | 1.05 | 0.30 | 3.5 |
| 3 | 1.00 | 0.40 | 2.5 |
| 4 | 0.95 | 0.50 | 1.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.0 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 12.0 | 15.0 | 5/5 | 3.0 | 12.0 | 7.8 |
| 0 | sim8 | 12.0 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | sim6 | 12.0 | 14.0 | 5/5 | 2.0 | 12.0 | 3.6 |
| 0 | sim4 | 0.0 | inf | 1/5 | inf | n/a | n/a |
| 0 | qat8 | 13.2 | 12.0 | 5/5 | 0.4 | 12.8 | 1.2 |
| 1 | fp32 | 8.4 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 9.6 | 13.0 | 5/5 | 0.5 | 13.0 | 1.2 |
| 1 | sim8 | 8.4 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | sim6 | 8.4 | 15.0 | 5/5 | 2.0 | 12.0 | 2.4 |
| 1 | sim4 | 0.0 | inf | 2/5 | 79.0 | 4.0 | n/a |
| 1 | qat8 | 8.4 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | fp32 | 7.2 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.4 | 17.0 | 5/5 | 4.5 | 13.0 | 9.6 |
| 2 | sim8 | 6.0 | 13.0 | 5/5 | -0.4 | 11.2 | -1.2 |
| 2 | sim6 | 8.4 | 14.0 | 5/5 | 2.0 | 14.0 | 4.2 |
| 2 | sim4 | 0.0 | inf | 1/5 | inf | n/a | n/a |
| 2 | qat8 | 7.2 | 13.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | fp32 | 9.6 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 8.4 | 14.0 | 5/5 | -0.5 | 11.0 | -1.2 |
| 3 | sim8 | 9.6 | 14.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | sim6 | 7.2 | 18.0 | 5/5 | 3.3 | 10.7 | 8.0 |
| 3 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 3 | qat8 | 12.0 | 14.0 | 5/5 | 2.0 | 16.0 | 2.4 |
| 4 | fp32 | 12.0 | 12.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.4 | 17.0 | 5/5 | 3.5 | 9.0 | n/a |
| 4 | sim8 | 10.8 | 12.0 | 5/5 | -0.5 | 11.0 | -1.2 |
| 4 | sim6 | 10.8 | 13.0 | 5/5 | 0.7 | 11.4 | 3.0 |
| 4 | sim4 | 1.2 | inf | 0/5 | inf | n/a | n/a |
| 4 | qat8 | 10.8 | 12.0 | 5/5 | -0.4 | 11.2 | -1.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.0', '-0.6', '1.0', '0.0', '1.0', '-0.4', '2.0', '0.5', '2.0', '1.0', '3.0', '1.0', '-0.7', '-1.7', '-1.8', '-1.0', '0.0', '-1.0', '-0.6', '1.0']
95% band: (-1.7366666666666668, 2.5249999999999986)

![chb08 frontier](chb08_frontier.png)

## chb09

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 7/15 jobs; ONNX FP32 export max |logit diff| 5.01e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9859 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9915 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9860 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9929 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 9/15 [(2, 0, 0.9855), (1, 1, 0.9861), (2, 1, 0.9668), (1, 2, 0.9859), (0, 3, 1.0), (1, 3, 0.9832), (2, 3, 0.9691), (1, 4, 0.9884), (2, 4, 0.9898)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.05 | 1.56 | 0.864 | 0.9961 | 4/4 |
| 1 | 6.14 | 4.23 | 0.781 | 0.9896 | 4/4 |
| 2 | 4.08 | 2.36 | 0.822 | 0.9949 | 4/4 |
| 3 | 6.45 | 4.26 | 0.781 | 0.9897 | 4/4 |
| 4 | 3.12 | 2.22 | 0.781 | 0.9951 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.56 | 0.47 | 3.3 |
| 1 | 4.23 | 0.72 | 5.9 |
| 2 | 2.36 | 0.46 | 5.2 |
| 3 | 4.26 | 0.81 | 5.3 |
| 4 | 2.22 | 0.35 | 6.3 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.3 | 12.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 11.3 | 12.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | sim8 | 11.0 | 12.0 | 4/4 | -2.0 | 8.0 | -0.4 |
| 0 | sim6 | 6.4 | 12.0 | 4/4 | -2.8 | 5.9 | -5.0 |
| 0 | sim4 | 3.5 | 16.5 | 4/4 | 1.0 | 4.0 | n/a |
| 0 | qat8 | 10.3 | 12.0 | 4/4 | -0.8 | 10.5 | -1.1 |
| 1 | fp32 | 17.3 | 11.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 15.2 | 11.0 | 4/4 | -0.9 | 10.3 | -2.1 |
| 1 | sim8 | 15.2 | 11.0 | 4/4 | -0.8 | 10.4 | -2.1 |
| 1 | sim6 | 5.3 | 11.5 | 4/4 | -2.5 | 4.0 | -11.8 |
| 1 | sim4 | 0.0 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 20.9 | 11.0 | 4/4 | 1.8 | 15.6 | 3.5 |
| 2 | fp32 | 11.0 | 12.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 11.7 | 11.5 | 4/4 | -0.1 | 12.9 | -0.1 |
| 2 | sim8 | 10.3 | 12.0 | 4/4 | -0.4 | 11.1 | -0.7 |
| 2 | sim6 | 8.5 | 11.0 | 4/4 | -2.4 | 9.2 | -3.9 |
| 2 | sim4 | 0.7 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 17.3 | 11.5 | 4/4 | 2.5 | 18.0 | 5.0 |
| 3 | fp32 | 19.4 | 11.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 17.0 | 11.5 | 4/4 | -0.9 | 10.3 | -2.5 |
| 3 | sim8 | 19.1 | 11.0 | 4/4 | -0.7 | 11.7 | -1.6 |
| 3 | sim6 | 7.1 | 11.5 | 4/4 | -4.0 | 4.0 | -12.4 |
| 3 | sim4 | 0.7 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 21.6 | 11.5 | 4/4 | 0.9 | 13.7 | 2.1 |
| 4 | fp32 | 8.5 | 11.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 9.5 | 11.0 | 4/4 | 1.5 | 15.0 | 1.1 |
| 4 | sim8 | 9.9 | 11.0 | 4/4 | 1.1 | 14.3 | 1.4 |
| 4 | sim6 | 5.0 | 10.5 | 4/4 | -2.0 | 8.9 | -3.8 |
| 4 | sim4 | 0.0 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 11.3 | 11.0 | 4/4 | 2.0 | 16.0 | 2.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['4.4', '-0.2', '4.5', '-1.8', '-3.0', '-1.8', '1.6', '-3.2', '0.2', '4.7', '5.5', '-1.7', '-3.5', '-2.0', '-2.8', '-4.5', '3.0', '9.7', '2.8', '11.0']
95% band: (-4.025, 10.406249999999996)

![chb09 frontier](chb09_frontier.png)

## chb10

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 24/35 jobs; ONNX FP32 export max |logit diff| 3.34e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9913 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9913 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9926 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9929 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9925 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 10/35 [(1, 0, 0.9775), (2, 0, 0.9858), (1, 1, 0.9843), (2, 1, 0.982), (1, 2, 0.9883), (2, 2, 0.985), (1, 3, 0.9826), (2, 3, 0.9893), (1, 4, 0.9822), (2, 4, 0.989)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.62 | 1.10 | 0.928 | 0.9977 | 7/7 |
| 1 | 3.96 | 1.20 | 0.928 | 0.9973 | 7/7 |
| 2 | 3.32 | 0.90 | 0.928 | 0.9980 | 7/7 |
| 3 | 3.24 | 0.90 | 0.928 | 0.9981 | 7/7 |
| 4 | 2.88 | 0.78 | 0.928 | 0.9983 | 7/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.10 | 0.52 | 2.1 |
| 1 | 1.20 | 0.46 | 2.6 |
| 2 | 0.90 | 0.36 | 2.5 |
| 3 | 0.90 | 0.30 | 3.0 |
| 4 | 0.78 | 0.50 | 1.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.5 | 8.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 13.4 | 8.0 | 7/7 | 0.7 | 13.3 | 1.0 |
| 0 | sim8 | 10.1 | 8.0 | 7/7 | -0.8 | 10.9 | -2.4 |
| 0 | sim6 | 1.0 | 9.0 | 7/7 | -3.0 | 4.0 | -11.0 |
| 0 | sim4 | 0.0 | inf | 2/7 | 30.0 | 4.0 | n/a |
| 0 | qat8 | 11.5 | 8.0 | 7/7 | -0.2 | 11.7 | -1.0 |
| 1 | fp32 | 11.0 | 8.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 6.2 | 9.0 | 7/7 | -0.8 | 8.4 | -2.2 |
| 1 | sim8 | 8.6 | 8.0 | 7/7 | -0.6 | 10.8 | -2.4 |
| 1 | sim6 | 1.9 | 9.0 | 7/7 | -2.8 | 4.3 | -7.4 |
| 1 | sim4 | 0.0 | inf | 3/7 | inf | n/a | n/a |
| 1 | qat8 | 13.4 | 7.0 | 7/7 | -0.2 | 13.5 | -0.7 |
| 2 | fp32 | 8.6 | 8.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.2 | 10.0 | 4/7 | 1.3 | 10.6 | 4.3 |
| 2 | sim8 | 7.7 | 9.0 | 7/7 | 0.7 | 11.4 | 2.2 |
| 2 | sim6 | 2.4 | 9.0 | 7/7 | -1.8 | 6.3 | -5.0 |
| 2 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 8.6 | 8.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | fp32 | 7.2 | 8.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 9.1 | 8.0 | 7/7 | 1.1 | 14.3 | 1.9 |
| 3 | sim8 | 6.7 | 8.0 | 7/7 | -0.1 | 11.7 | -0.5 |
| 3 | sim6 | 1.9 | 9.0 | 7/7 | -1.9 | 6.2 | -4.3 |
| 3 | sim4 | 0.0 | 19.0 | 5/7 | 7.0 | 4.0 | n/a |
| 3 | qat8 | 5.8 | 8.0 | 7/7 | -0.4 | 11.1 | -1.4 |
| 4 | fp32 | 12.0 | 7.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.2 | 9.0 | 5/7 | 0.2 | 8.4 | 0.5 |
| 4 | sim8 | 11.0 | 8.0 | 7/7 | 0.8 | 11.6 | 3.8 |
| 4 | sim6 | 2.9 | 8.0 | 7/7 | -2.7 | 4.7 | -7.0 |
| 4 | sim4 | 0.0 | inf | 2/7 | inf | n/a | n/a |
| 4 | qat8 | 10.1 | 8.0 | 7/7 | 0.6 | 11.2 | 2.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-0.4', '-0.5', '-1.4', '-1.1', '0.7', '-0.3', '-1.0', '-0.7', '1.8', '0.8', '-0.4', '0.1', '2.5', '1.2', '0.6', '0.5', '1.2', '0.8', '0.6', '-0.2']
95% band: (-1.249652777777778, 2.1569444444444428)

![chb10 frontier](chb10_frontier.png)

## chb11

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 12/15 jobs; ONNX FP32 export max |logit diff| 2.86e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9947 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.10 | 0.72 | 0.798 | 0.9983 | 3/3 |
| 1 | 2.27 | 0.83 | 0.910 | 0.9981 | 3/3 |
| 2 | 1.78 | 0.40 | 0.802 | 0.9991 | 3/3 |
| 3 | 1.98 | 0.52 | 0.910 | 0.9988 | 3/3 |
| 4 | 2.21 | 0.98 | 0.910 | 0.9977 | 3/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.72 | 0.46 | 1.6 |
| 1 | 0.83 | 0.43 | 1.9 |
| 2 | 0.40 | 0.32 | 1.3 |
| 3 | 0.52 | 0.26 | 2.0 |
| 4 | 0.98 | 0.37 | 2.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 11.0 | 7.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 7.6 | 7.0 | 5/5 | -1.0 | 10.0 | -3.4 |
| 0 | sim8 | 11.0 | 7.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 0 | sim6 | 8.3 | 6.0 | 5/5 | -2.3 | 9.3 | -4.1 |
| 0 | sim4 | 0.7 | 16.0 | 4/5 | 5.0 | 4.0 | n/a |
| 0 | qat8 | 11.7 | 7.0 | 5/5 | 0.3 | 12.6 | 0.7 |
| 1 | fp32 | 10.3 | 6.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 12.4 | 6.0 | 5/5 | 1.2 | 14.4 | 2.1 |
| 1 | sim8 | 10.3 | 6.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 1 | sim6 | 4.8 | 5.0 | 5/5 | -17.9 | 6.3 | -6.6 |
| 1 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 1 | qat8 | 8.3 | 7.0 | 5/5 | 0.3 | 10.7 | 1.0 |
| 2 | fp32 | 7.6 | 6.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.7 | 6.0 | 5/5 | 1.2 | 14.4 | 2.1 |
| 2 | sim8 | 8.3 | 7.0 | 5/5 | 1.5 | 13.0 | 3.8 |
| 2 | sim6 | 6.9 | 7.0 | 5/5 | 0.7 | 11.3 | 1.4 |
| 2 | sim4 | 0.0 | inf | 0/5 | inf | n/a | n/a |
| 2 | qat8 | 9.7 | 6.0 | 5/5 | 1.0 | 14.0 | 2.1 |
| 3 | fp32 | 6.2 | -8.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.6 | -2.0 | 5/5 | 7.3 | 14.7 | 9.7 |
| 3 | sim8 | 8.3 | -8.0 | 5/5 | 3.0 | 14.0 | 2.1 |
| 3 | sim6 | 6.2 | -9.0 | 5/5 | -1.0 | 12.0 | -1.4 |
| 3 | sim4 | 0.0 | 14.0 | 4/5 | 20.0 | 4.0 | n/a |
| 3 | qat8 | 9.7 | -8.0 | 5/5 | 5.0 | 17.3 | 3.4 |
| 4 | fp32 | 9.0 | -7.0 | 5/5 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.3 | 5.0 | 5/5 | 10.3 | 11.5 | 4.0 |
| 4 | sim8 | 9.7 | -7.0 | 5/5 | 2.8 | 12.8 | 0.7 |
| 4 | sim6 | 6.9 | 6.0 | 5/5 | 10.0 | 9.6 | 3.8 |
| 4 | sim4 | 2.8 | inf | 1/5 | 22.0 | 4.0 | n/a |
| 4 | qat8 | 9.0 | 6.0 | 5/5 | 13.0 | 12.0 | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.2', '-2.4', '-16.1', '-14.8', '1.2', '-1.1', '-14.9', '-13.5', '2.2', '2.0', '-14.3', '-6.0', '16.8', '16.8', '15.3', '15.0', '14.8', '14.0', '12.4', '-1.6']
95% band: (-15.528846153846153, 16.77625)

![chb11 frontier](chb11_frontier.png)

## chb12

Folds per seed: {0: 10, 1: 10, 2: 10, 3: 10, 4: 10}

- Early stopping fired in 40/50 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9919 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9912 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9926 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9913 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 10/50 [(4, 0, 0.9898), (9, 0, 0.9641), (4, 1, 0.9844), (9, 1, 0.9526), (1, 2, 0.9889), (9, 2, 0.9611), (4, 3, 0.9891), (9, 3, 0.9535), (4, 4, 0.9826), (9, 4, 0.9591)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.43 | 1.98 | 0.518 | 0.9954 | 21/27 |
| 1 | 3.53 | 2.47 | 0.552 | 0.9943 | 23/27 |
| 2 | 3.58 | 2.22 | 0.494 | 0.9949 | 21/27 |
| 3 | 3.87 | 2.61 | 0.531 | 0.9940 | 22/27 |
| 4 | 3.53 | 2.47 | 0.511 | 0.9943 | 21/27 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.98 | 0.39 | 5.1 |
| 1 | 2.47 | 0.53 | 4.6 |
| 2 | 2.22 | 0.34 | 6.6 |
| 3 | 2.61 | 0.34 | 7.7 |
| 4 | 2.47 | 0.44 | 5.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.3 | 12.0 | 24/27 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.3 | 13.0 | 24/27 | 1.0 | 12.0 | 1.2 |
| 0 | sim8 | 9.3 | 13.0 | 24/27 | 1.0 | 12.0 | 0.8 |
| 0 | sim6 | 7.0 | 14.0 | 23/27 | 0.7 | 9.3 | 1.2 |
| 0 | sim4 | 0.0 | inf | 0/27 | inf | n/a | n/a |
| 0 | qat8 | 8.1 | 12.0 | 24/27 | -0.7 | 10.7 | -1.2 |
| 1 | fp32 | 12.8 | 11.0 | 25/27 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 11.6 | 14.0 | 20/27 | 0.2 | 7.0 | 0.4 |
| 1 | sim8 | 12.8 | 11.0 | 25/27 | 0.0 | 12.0 | 0.0 |
| 1 | sim6 | 12.8 | 13.0 | 25/27 | 1.0 | 8.0 | 1.7 |
| 1 | sim4 | 0.0 | inf | 0/27 | inf | n/a | n/a |
| 1 | qat8 | 11.6 | 11.0 | 24/27 | -1.0 | 10.0 | -1.2 |
| 2 | fp32 | 8.1 | 11.0 | 25/27 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.1 | 11.0 | 25/27 | 0.0 | 12.0 | 0.0 |
| 2 | sim8 | 8.1 | 11.0 | 25/27 | 0.0 | 12.0 | 0.0 |
| 2 | sim6 | 10.4 | 15.0 | 23/27 | 6.0 | 16.0 | 4.6 |
| 2 | sim4 | 2.3 | inf | 1/27 | inf | n/a | n/a |
| 2 | qat8 | 9.3 | 11.0 | 25/27 | 0.7 | 13.3 | 1.2 |
| 3 | fp32 | 8.1 | 12.0 | 24/27 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.0 | 12.0 | 24/27 | -0.5 | 11.3 | -1.2 |
| 3 | sim8 | 8.1 | 12.0 | 24/27 | 0.0 | 12.0 | 0.0 |
| 3 | sim6 | 10.4 | 15.0 | 22/27 | 5.0 | 16.0 | 7.5 |
| 3 | sim4 | 0.0 | inf | 0/27 | inf | n/a | n/a |
| 3 | qat8 | 11.6 | 11.0 | 22/27 | 2.0 | 16.0 | 2.3 |
| 4 | fp32 | 10.4 | 12.0 | 25/27 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 10.4 | 13.0 | 24/27 | 1.0 | 12.0 | 1.2 |
| 4 | sim8 | 9.3 | 13.0 | 25/27 | 0.5 | 11.3 | 1.2 |
| 4 | sim6 | 12.8 | 16.0 | 21/27 | 8.8 | 21.6 | 7.3 |
| 4 | sim4 | 1.2 | inf | 0/27 | inf | n/a | n/a |
| 4 | qat8 | 12.8 | 11.0 | 25/27 | 2.0 | 18.0 | 1.7 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.5', '-1.7', '-0.6', '2.0', '-1.5', '-2.3', '-1.4', '0.2', '2.5', '2.0', '1.0', '4.0', '1.5', '1.0', '-1.0', '3.0', '-1.0', '0.0', '-2.3', '-1.2']
95% band: (-2.333333333333334, 3.5249999999999986)

![chb12 frontier](chb12_frontier.png)

## chb13

Folds per seed: {0: 8, 1: 8, 2: 8, 3: 8, 4: 8}

- Early stopping fired in 34/40 jobs; ONNX FP32 export max |logit diff| 5.72e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9948 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9940 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9942 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 8/40 [(7, 0, 0.9877), (5, 1, 0.9881), (7, 1, 0.9827), (7, 2, 0.9812), (5, 3, 0.9876), (7, 3, 0.9818), (5, 4, 0.989), (7, 4, 0.981)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.39 | 1.39 | 0.249 | 0.9968 | 8/12 |
| 1 | 2.52 | 1.64 | 0.300 | 0.9963 | 8/12 |
| 2 | 2.79 | 1.97 | 0.334 | 0.9955 | 7/12 |
| 3 | 2.82 | 1.52 | 0.188 | 0.9965 | 5/12 |
| 4 | 2.58 | 1.88 | 0.229 | 0.9957 | 7/12 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.39 | 0.33 | 4.2 |
| 1 | 1.64 | 0.33 | 4.9 |
| 2 | 1.97 | 0.42 | 4.6 |
| 3 | 1.52 | 0.42 | 3.6 |
| 4 | 1.88 | 0.39 | 4.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.0 | 16.5 | 10/12 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.5 | 16.5 | 10/12 | 1.0 | 14.0 | 1.5 |
| 0 | sim8 | 8.7 | 16.5 | 10/12 | 0.7 | 13.3 | 0.7 |
| 0 | sim6 | 8.0 | 16.0 | 10/12 | -0.5 | 12.0 | -0.2 |
| 0 | sim4 | 0.0 | inf | 0/12 | inf | n/a | n/a |
| 0 | qat8 | 9.5 | 16.5 | 10/12 | 1.3 | 14.7 | 1.5 |
| 1 | fp32 | 8.0 | 16.5 | 10/12 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.7 | 20.0 | 8/12 | 6.5 | 13.3 | 6.2 |
| 1 | sim8 | 8.0 | 16.0 | 9/12 | -0.5 | 12.0 | -0.2 |
| 1 | sim6 | 9.5 | 17.0 | 10/12 | 3.5 | 16.0 | 2.7 |
| 1 | sim4 | 2.2 | inf | 5/12 | inf | n/a | n/a |
| 1 | qat8 | 11.6 | 16.0 | 10/12 | 4.5 | 20.0 | 3.3 |
| 2 | fp32 | 10.2 | 16.0 | 9/12 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.7 | 16.0 | 9/12 | -1.0 | 10.0 | -1.5 |
| 2 | sim8 | 10.2 | 16.0 | 9/12 | 0.0 | 12.0 | 0.0 |
| 2 | sim6 | 10.2 | 17.5 | 9/12 | -1.0 | 8.0 | 0.0 |
| 2 | sim4 | 0.7 | inf | 0/12 | inf | n/a | n/a |
| 2 | qat8 | 9.5 | 16.0 | 9/12 | -0.3 | 11.3 | -0.7 |
| 3 | fp32 | 10.2 | 18.0 | 9/12 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 13.1 | 18.5 | 8/12 | 1.8 | 14.7 | 4.5 |
| 3 | sim8 | 10.9 | 18.0 | 9/12 | 0.5 | 13.0 | 0.7 |
| 3 | sim6 | 8.7 | 19.5 | 8/12 | 0.9 | 11.0 | 2.0 |
| 3 | sim4 | 0.0 | inf | 0/12 | inf | n/a | n/a |
| 3 | qat8 | 11.6 | 16.5 | 9/12 | -0.7 | 13.6 | -1.3 |
| 4 | fp32 | 9.5 | 17.0 | 9/12 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 5.1 | inf | 5/12 | 16.8 | 5.6 | n/a |
| 4 | sim8 | 8.7 | 17.0 | 9/12 | -1.0 | 10.0 | -0.7 |
| 4 | sim6 | 10.2 | 17.0 | 10/12 | 1.0 | 13.3 | 0.7 |
| 4 | sim4 | 0.7 | inf | 3/12 | inf | n/a | n/a |
| 4 | qat8 | 10.2 | 15.5 | 9/12 | -3.5 | 8.0 | 0.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.0', '6.0', '3.5', '2.0', '0.0', '6.0', '3.5', '2.0', '-1.5', '-1.5', '2.0', '-0.3', '-3.5', '-3.5', '-2.0', '-2.3', '-1.8', '-1.8', '0.2', '1.7']
95% band: (-3.5, 6.0)

![chb13 frontier](chb13_frontier.png)

## chb14

Folds per seed: {0: 7, 1: 7, 2: 7, 3: 7, 4: 7}

- Early stopping fired in 20/35 jobs; ONNX FP32 export max |logit diff| 4.53e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9939 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9932 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/35 [(1, 2, 0.9893), (2, 2, 0.9886), (1, 3, 0.9878)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.46 | 1.23 | 0.376 | 0.9973 | 5/8 |
| 1 | 2.77 | 0.35 | 0.367 | 0.9992 | 6/8 |
| 2 | 2.65 | 0.77 | 0.400 | 0.9984 | 6/8 |
| 3 | 2.19 | 0.65 | 0.352 | 0.9986 | 5/8 |
| 4 | 3.35 | 0.96 | 0.281 | 0.9980 | 4/8 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.23 | 0.50 | 2.5 |
| 1 | 0.35 | 0.19 | 1.8 |
| 2 | 0.77 | 0.42 | 1.8 |
| 3 | 0.65 | 0.27 | 2.4 |
| 4 | 0.96 | 0.31 | 3.1 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 12.0 | 13.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 12.9 | 21.5 | 5/8 | inf | n/a | 9.5 |
| 0 | sim8 | 11.1 | 14.0 | 8/8 | 0.6 | 11.3 | 1.3 |
| 0 | sim6 | 3.7 | 15.0 | 5/8 | -0.7 | 7.6 | -3.1 |
| 0 | sim4 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 0 | qat8 | 8.3 | 13.0 | 8/8 | -0.8 | 10.4 | -3.7 |
| 1 | fp32 | 4.6 | 13.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 4.6 | 14.5 | 7/8 | 1.5 | 12.0 | 7.6 |
| 1 | sim8 | 3.7 | 13.0 | 8/8 | -0.2 | 11.7 | -0.9 |
| 1 | sim6 | 2.8 | 15.5 | 5/8 | 1.3 | 10.4 | 2.0 |
| 1 | sim4 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 1 | qat8 | 6.5 | 13.0 | 8/8 | 1.3 | 14.7 | 1.8 |
| 2 | fp32 | 10.2 | 14.5 | 6/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.3 | 14.0 | 6/8 | -0.9 | 11.1 | -2.4 |
| 2 | sim8 | 10.2 | 14.5 | 6/8 | 0.0 | 12.0 | 0.0 |
| 2 | sim6 | 6.5 | inf | 4/8 | -1.0 | 8.0 | n/a |
| 2 | sim4 | 6.5 | inf | 1/8 | inf | n/a | n/a |
| 2 | qat8 | 7.4 | 14.0 | 8/8 | -1.2 | 10.5 | -3.7 |
| 3 | fp32 | 6.5 | 14.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 5.5 | 14.0 | 8/8 | -0.2 | 11.6 | -0.9 |
| 3 | sim8 | 7.4 | 13.5 | 8/8 | 0.2 | 13.3 | 0.2 |
| 3 | sim6 | 5.5 | 15.5 | 5/8 | 1.0 | 11.0 | 1.8 |
| 3 | sim4 | 1.8 | inf | 0/8 | inf | n/a | n/a |
| 3 | qat8 | 7.4 | 13.0 | 8/8 | -0.2 | 13.3 | -0.2 |
| 4 | fp32 | 7.4 | 13.5 | 8/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 2.8 | 14.0 | 5/8 | -0.5 | 10.3 | -2.4 |
| 4 | sim8 | 5.5 | 13.5 | 8/8 | -0.6 | 11.1 | -1.8 |
| 4 | sim6 | 4.6 | 15.0 | 6/8 | 0.3 | 9.6 | 0.7 |
| 4 | sim4 | 3.7 | inf | 0/8 | inf | n/a | n/a |
| 4 | qat8 | 8.3 | 13.5 | 7/8 | 0.4 | 12.8 | 0.9 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.3', '0.7', '-1.1', '-1.3', '8.2', '5.8', '3.0', '2.0', '-0.5', '-2.5', '-1.9', '-2.1', '2.0', '-1.3', '2.1', '0.0', '2.0', '-1.0', '2.2', '0.1']
95% band: (-2.2964285714285713, 7.018749999999997)

![chb14 frontier](chb14_frontier.png)

## chb15

Folds per seed: {0: 14, 1: 14, 2: 14, 3: 14, 4: 14}

- Early stopping fired in 58/70 jobs; ONNX FP32 export max |logit diff| 8.58e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9890 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9893 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9905 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9890 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9898 (OUTSIDE 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 30/70 [(0, 0, 0.9761), (10, 0, 0.9493), (12, 0, 0.9885), (2, 0, 0.9828), (5, 0, 0.9892), (8, 0, 0.9896), (9, 0, 1.0), (0, 1, 0.9675), (10, 1, 0.9506), (12, 1, 0.9832), (2, 1, 0.9859), (5, 1, 0.9897), (9, 1, 1.0), (0, 2, 0.9768), (10, 2, 0.9555), (12, 2, 0.9824), (2, 2, 0.9898), (9, 2, 1.0), (0, 3, 0.9655), (10, 3, 0.9515), (12, 3, 0.9872), (13, 3, 1.0), (2, 3, 0.9838), (9, 3, 1.0), (0, 4, 0.9665), (10, 4, 0.9534), (12, 4, 0.9841), (2, 4, 0.9878), (5, 4, 0.9895), (9, 4, 1.0)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 4.65 | 3.30 | 0.859 | 0.9927 | 19/20 |
| 1 | 4.72 | 3.30 | 0.873 | 0.9926 | 20/20 |
| 2 | 4.15 | 3.22 | 0.847 | 0.9928 | 19/20 |
| 3 | 4.47 | 3.15 | 0.822 | 0.9930 | 19/20 |
| 4 | 4.45 | 3.17 | 0.855 | 0.9929 | 19/20 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 3.30 | 0.42 | 7.8 |
| 1 | 3.30 | 0.50 | 6.6 |
| 2 | 3.22 | 0.45 | 7.2 |
| 3 | 3.15 | 0.47 | 6.6 |
| 4 | 3.17 | 0.47 | 6.7 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.2 | 7.0 | 20/20 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.2 | 8.0 | 18/20 | 1.0 | 12.0 | 0.3 |
| 0 | sim8 | 8.4 | 9.0 | 18/20 | 0.5 | 9.0 | 0.6 |
| 0 | sim6 | 4.8 | 15.5 | 17/20 | 2.5 | 4.0 | n/a |
| 0 | sim4 | 8.4 | inf | 0/20 | inf | n/a | n/a |
| 0 | qat8 | 17.4 | 7.0 | 20/20 | 14.7 | 42.0 | 7.2 |
| 1 | fp32 | 12.0 | 7.0 | 19/20 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 12.0 | 7.5 | 15/20 | -1.5 | 8.0 | 0.0 |
| 1 | sim8 | 13.8 | 7.0 | 19/20 | 1.5 | 15.0 | 1.8 |
| 1 | sim6 | 0.0 | inf | 0/20 | inf | n/a | n/a |
| 1 | sim4 | 27.0 | inf | 1/20 | inf | n/a | n/a |
| 1 | qat8 | 10.8 | 7.0 | 19/20 | -2.0 | 8.0 | -1.2 |
| 2 | fp32 | 10.8 | 7.5 | 19/20 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.6 | 8.0 | 17/20 | -0.8 | 9.3 | -0.7 |
| 2 | sim8 | 9.6 | 8.0 | 19/20 | -0.5 | 10.0 | -0.6 |
| 2 | sim6 | 4.2 | 12.0 | 17/20 | 1.6 | 6.2 | n/a |
| 2 | sim4 | 18.0 | inf | 2/20 | inf | n/a | n/a |
| 2 | qat8 | 9.6 | 8.0 | 19/20 | -0.3 | 10.4 | -0.4 |
| 3 | fp32 | 11.4 | 7.5 | 19/20 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 9.0 | 10.5 | 16/20 | 1.7 | 9.3 | n/a |
| 3 | sim8 | 9.6 | 8.5 | 19/20 | -0.1 | 9.0 | -0.2 |
| 3 | sim6 | 8.4 | 22.0 | 13/20 | 12.3 | 9.5 | n/a |
| 3 | sim4 | 16.8 | inf | 0/20 | inf | n/a | n/a |
| 3 | qat8 | 10.2 | 8.0 | 19/20 | 0.1 | 11.1 | 0.1 |
| 4 | fp32 | 11.4 | 7.0 | 19/20 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 13.2 | 9.0 | 17/20 | 3.5 | 15.0 | 4.8 |
| 4 | sim8 | 9.6 | 7.5 | 19/20 | -1.0 | 9.0 | -1.2 |
| 4 | sim6 | 10.2 | 17.0 | 18/20 | 9.2 | 10.4 | n/a |
| 4 | sim4 | 17.4 | inf | 0/20 | inf | n/a | n/a |
| 4 | qat8 | 12.6 | 7.5 | 19/20 | 2.5 | 16.0 | 1.7 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['2.7', '1.5', '4.5', '1.0', '-1.5', '-0.8', '-0.2', '-2.0', '-1.0', '1.5', '3.3', '0.0', '-1.5', '0.5', '-0.7', '-0.5', '-1.0', '1.0', '-0.2', '0.5']
95% band: (-1.7625, 3.906249999999999)

![chb15 frontier](chb15_frontier.png)

## chb16

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 13/30 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9866 (OUTSIDE 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9708 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9909 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 8/30 [(0, 0, 0.965), (1, 0, 0.9771), (1, 1, 0.99), (1, 2, 0.9863), (0, 3, 0.8825), (1, 3, 0.9807), (0, 4, 0.9791), (1, 4, 0.9837)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 5.74 | 3.58 | 0.000 | 0.9929 | 0/10 |
| 1 | 1.79 | 0.32 | 0.000 | 0.9993 | 0/10 |
| 2 | 2.68 | 0.63 | 0.000 | 0.9986 | 0/10 |
| 3 | 13.16 | 11.89 | 0.000 | 0.9787 | 0/10 |
| 4 | 3.32 | 1.11 | 0.000 | 0.9977 | 0/10 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 3.58 | 0.79 | 4.5 |
| 1 | 0.32 | 0.26 | 1.2 |
| 2 | 0.63 | 0.32 | 2.0 |
| 3 | 11.89 | 0.53 | 22.6 |
| 4 | 1.11 | 0.68 | 1.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 18.9 | inf | 2/10 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 15.2 | inf | 1/10 | n/a | n/a | n/a |
| 0 | sim8 | 17.7 | inf | 2/10 | n/a | n/a | n/a |
| 0 | sim6 | 1.3 | inf | 0/10 | n/a | n/a | n/a |
| 0 | sim4 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 0 | qat8 | 12.6 | inf | 2/10 | n/a | n/a | n/a |
| 1 | fp32 | 6.3 | inf | 3/10 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 7.6 | inf | 2/10 | n/a | n/a | n/a |
| 1 | sim8 | 3.8 | inf | 2/10 | n/a | n/a | n/a |
| 1 | sim6 | 6.3 | inf | 1/10 | n/a | n/a | n/a |
| 1 | sim4 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 1 | qat8 | 10.1 | inf | 4/10 | n/a | n/a | n/a |
| 2 | fp32 | 7.6 | inf | 2/10 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.8 | inf | 2/10 | n/a | n/a | n/a |
| 2 | sim8 | 6.3 | inf | 3/10 | n/a | n/a | n/a |
| 2 | sim6 | 5.1 | inf | 1/10 | n/a | n/a | n/a |
| 2 | sim4 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 2 | qat8 | 6.3 | inf | 4/10 | n/a | n/a | n/a |
| 3 | fp32 | 12.6 | inf | 1/10 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 12.6 | inf | 1/10 | n/a | n/a | n/a |
| 3 | sim8 | 12.6 | inf | 1/10 | n/a | n/a | n/a |
| 3 | sim6 | 10.1 | inf | 0/10 | n/a | n/a | n/a |
| 3 | sim4 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 3 | qat8 | 15.2 | inf | 1/10 | n/a | n/a | n/a |
| 4 | fp32 | 16.4 | inf | 3/10 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.4 | inf | 3/10 | n/a | n/a | n/a |
| 4 | sim8 | 13.9 | inf | 3/10 | n/a | n/a | n/a |
| 4 | sim6 | 2.5 | inf | 0/10 | n/a | n/a | n/a |
| 4 | sim4 | 0.0 | inf | 0/10 | n/a | n/a | n/a |
| 4 | qat8 | 16.4 | inf | 4/10 | n/a | n/a | n/a |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a', 'n/a']
95% band: None

![chb16 frontier](chb16_frontier.png)

## chb17

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 3.10e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9967 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9936 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9962 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 3/15 [(1, 0, 0.983), (1, 2, 0.9838), (1, 4, 0.9885)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.00 | 1.90 | 0.449 | 0.9957 | 3/3 |
| 1 | 1.67 | 0.52 | 0.551 | 0.9988 | 3/3 |
| 2 | 3.38 | 1.90 | 0.562 | 0.9957 | 3/3 |
| 3 | 1.95 | 0.90 | 0.620 | 0.9980 | 3/3 |
| 4 | 2.43 | 1.19 | 0.578 | 0.9973 | 3/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.90 | 0.43 | 4.4 |
| 1 | 0.52 | 0.24 | 2.2 |
| 2 | 1.90 | 0.38 | 5.0 |
| 3 | 0.90 | 0.24 | 3.8 |
| 4 | 1.19 | 0.43 | 2.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 10.3 | 26.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 26.3 | 34.0 | 3/3 | 16.8 | 25.5 | n/a |
| 0 | sim8 | 11.4 | 26.0 | 3/3 | 0.3 | 13.3 | 1.1 |
| 0 | sim6 | 6.9 | 81.0 | 2/3 | 42.6 | 6.4 | n/a |
| 0 | sim4 | 0.0 | inf | 0/3 | inf | n/a | n/a |
| 0 | qat8 | 8.0 | 20.0 | 3/3 | -7.0 | 10.0 | -5.4 |
| 1 | fp32 | 5.7 | 27.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 3.4 | 37.0 | 3/3 | 3.8 | 7.5 | 1.9 |
| 1 | sim8 | 4.6 | 27.0 | 3/3 | 0.0 | 11.0 | -1.1 |
| 1 | sim6 | 1.1 | 80.0 | 2/3 | 17.0 | 4.0 | n/a |
| 1 | sim4 | 0.0 | inf | 0/3 | inf | n/a | n/a |
| 1 | qat8 | 4.6 | 27.0 | 3/3 | 0.0 | 8.0 | -2.3 |
| 2 | fp32 | 9.1 | 27.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 12.6 | 21.0 | 3/3 | -2.5 | 17.0 | -4.0 |
| 2 | sim8 | 8.0 | 27.0 | 3/3 | 0.0 | 11.5 | -1.1 |
| 2 | sim6 | 18.3 | 27.0 | 3/3 | 3.0 | 16.0 | 9.1 |
| 2 | sim4 | 0.0 | inf | 0/3 | inf | n/a | n/a |
| 2 | qat8 | 8.0 | 26.0 | 3/3 | -2.3 | 10.7 | -2.9 |
| 3 | fp32 | 5.7 | 23.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 17.1 | 29.0 | 3/3 | 12.0 | 22.7 | 29.7 |
| 3 | sim8 | 6.9 | 25.0 | 3/3 | 2.7 | 13.3 | 5.0 |
| 3 | sim6 | 13.7 | 32.0 | 3/3 | 19.0 | 20.0 | 19.3 |
| 3 | sim4 | 0.0 | inf | 0/3 | inf | n/a | n/a |
| 3 | qat8 | 8.0 | 21.0 | 3/3 | -0.7 | 14.7 | -1.1 |
| 4 | fp32 | 10.3 | 20.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 3.4 | 50.0 | 2/3 | 20.0 | 6.7 | n/a |
| 4 | sim8 | 10.3 | 20.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 4 | sim6 | 10.3 | 58.0 | 2/3 | 38.0 | 12.0 | n/a |
| 4 | sim4 | 0.0 | inf | 0/3 | inf | n/a | n/a |
| 4 | qat8 | 13.7 | 35.0 | 3/3 | 16.0 | 14.0 | 5.3 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['0.2', '0.7', '-5.0', '-6.0', '0.0', '5.0', '-4.0', '10.3', '-0.8', '0.0', '-5.5', '-6.0', '4.0', '4.0', '9.0', '14.3', '6.0', '6.2', '6.7', '1.0']
95% band: (-6.0, 12.433333333333337)

![chb17 frontier](chb17_frontier.png)

## chb18

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 26/30 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9931 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9937 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9922 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/30 [(5, 0, 0.9767), (0, 1, 0.9872), (5, 1, 0.9874), (5, 2, 0.9725), (2, 3, 1.0), (5, 3, 0.9833), (5, 4, 0.9834)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.11 | 2.05 | 0.726 | 0.9955 | 5/6 |
| 1 | 2.55 | 1.57 | 0.679 | 0.9965 | 5/6 |
| 2 | 3.54 | 1.96 | 0.724 | 0.9957 | 5/6 |
| 3 | 2.72 | 1.94 | 0.631 | 0.9957 | 5/6 |
| 4 | 2.67 | 1.91 | 0.603 | 0.9958 | 5/6 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 2.05 | 0.36 | 5.6 |
| 1 | 1.57 | 0.31 | 5.1 |
| 2 | 1.96 | 0.48 | 4.1 |
| 3 | 1.94 | 0.39 | 4.9 |
| 4 | 1.91 | 0.25 | 7.6 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 8.8 | 13.0 | 6/6 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 6.7 | 13.5 | 6/6 | -0.1 | 10.3 | -0.4 |
| 0 | sim8 | 8.1 | 13.5 | 6/6 | 0.2 | 11.5 | 0.4 |
| 0 | sim6 | 3.4 | 15.5 | 6/6 | -1.3 | 6.2 | -4.7 |
| 0 | sim4 | 2.0 | 47.0 | 4/6 | 29.0 | 4.0 | n/a |
| 0 | qat8 | 8.8 | 11.0 | 6/6 | -2.0 | 12.0 | 0.7 |
| 1 | fp32 | 7.4 | 12.0 | 6/6 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 7.4 | 12.0 | 6/6 | 0.0 | 12.0 | 0.0 |
| 1 | sim8 | 7.4 | 12.0 | 6/6 | 0.0 | 12.0 | 0.0 |
| 1 | sim6 | 0.7 | 30.0 | 5/6 | 14.0 | 4.0 | n/a |
| 1 | sim4 | 2.0 | inf | 0/6 | inf | n/a | n/a |
| 1 | qat8 | 7.4 | 11.5 | 6/6 | -0.5 | 12.0 | -0.8 |
| 2 | fp32 | 11.4 | 12.0 | 6/6 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 8.8 | 12.5 | 6/6 | -0.3 | 10.7 | -1.1 |
| 2 | sim8 | 10.1 | 11.0 | 6/6 | -1.5 | 11.0 | -2.7 |
| 2 | sim6 | 3.4 | 13.0 | 5/6 | -2.5 | 4.0 | -6.4 |
| 2 | sim4 | 0.7 | inf | 0/6 | inf | n/a | n/a |
| 2 | qat8 | 8.1 | 11.5 | 6/6 | -2.5 | 8.0 | -3.7 |
| 3 | fp32 | 9.4 | 13.0 | 6/6 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.4 | 13.0 | 6/6 | -1.2 | 10.0 | -2.0 |
| 3 | sim8 | 6.7 | 13.0 | 6/6 | -1.6 | 8.8 | -2.7 |
| 3 | sim6 | 2.7 | 14.5 | 6/6 | -5.0 | 4.0 | -5.9 |
| 3 | sim4 | 0.7 | inf | 0/6 | inf | n/a | n/a |
| 3 | qat8 | 11.4 | 12.0 | 6/6 | 1.4 | 16.8 | 1.3 |
| 4 | fp32 | 6.1 | 12.5 | 6/6 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 8.1 | 12.5 | 6/6 | 3.0 | 17.0 | 2.0 |
| 4 | sim8 | 6.1 | 12.5 | 6/6 | 0.0 | 12.0 | 0.0 |
| 4 | sim6 | 2.0 | 15.0 | 5/6 | -1.4 | 7.2 | -2.1 |
| 4 | sim4 | 1.3 | inf | 0/6 | inf | n/a | n/a |
| 4 | qat8 | 7.4 | 13.0 | 6/6 | 1.5 | 14.0 | 2.9 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-1.7', '1.0', '0.5', '-1.6', '3.0', '3.2', '2.5', '-0.1', '-0.5', '-2.0', '-0.2', '-1.8', '-0.4', '-2.0', '0.5', '-1.9', '3.8', '0.8', '4.0', '4.5']
95% band: (-2.0, 4.262499999999999)

![chb18 frontier](chb18_frontier.png)

## chb19

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 11/15 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9930 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9935 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.04 | 1.60 | 0.833 | 0.9964 | 3/3 |
| 1 | 2.91 | 1.74 | 0.900 | 0.9961 | 3/3 |
| 2 | 3.01 | 1.84 | 0.800 | 0.9959 | 3/3 |
| 3 | 2.74 | 1.60 | 0.800 | 0.9964 | 3/3 |
| 4 | 3.21 | 2.24 | 0.800 | 0.9950 | 3/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.60 | 0.40 | 4.0 |
| 1 | 1.74 | 0.43 | 4.0 |
| 2 | 1.84 | 0.37 | 5.0 |
| 3 | 1.60 | 0.57 | 2.8 |
| 4 | 2.24 | 0.50 | 4.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.6 | 10.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 11.2 | 10.0 | 3/3 | 0.7 | 13.3 | 1.6 |
| 0 | sim8 | 10.4 | 10.0 | 3/3 | 0.5 | 13.0 | 0.8 |
| 0 | sim6 | 4.8 | 11.0 | 3/3 | -4.0 | 4.0 | -4.3 |
| 0 | sim4 | 4.8 | 64.0 | 2/3 | 15.7 | 4.7 | n/a |
| 0 | qat8 | 10.4 | 9.0 | 3/3 | -0.7 | 12.7 | -1.6 |
| 1 | fp32 | 10.4 | 10.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 9.6 | 11.0 | 3/3 | -0.0 | 10.0 | 0.0 |
| 1 | sim8 | 9.6 | 10.0 | 3/3 | -0.5 | 11.0 | -0.8 |
| 1 | sim6 | 2.4 | 10.0 | 3/3 | -5.0 | 4.0 | -8.0 |
| 1 | sim4 | 0.0 | inf | 0/3 | inf | n/a | n/a |
| 1 | qat8 | 10.4 | 10.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | fp32 | 8.8 | 11.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 12.8 | 12.0 | 3/3 | 3.0 | 16.0 | 7.6 |
| 2 | sim8 | 11.2 | 11.0 | 3/3 | 1.2 | 14.4 | 2.4 |
| 2 | sim6 | 4.8 | 12.0 | 3/3 | -2.1 | 6.5 | -3.2 |
| 2 | sim4 | 0.8 | inf | 0/3 | inf | n/a | n/a |
| 2 | qat8 | 9.6 | 11.0 | 3/3 | 0.3 | 12.7 | 0.8 |
| 3 | fp32 | 13.6 | 10.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 12.8 | 10.0 | 3/3 | -0.2 | 11.5 | -0.8 |
| 3 | sim8 | 12.0 | 10.0 | 3/3 | -0.3 | 11.3 | -1.6 |
| 3 | sim6 | 3.2 | 28.0 | 3/3 | -1.0 | 4.0 | -5.0 |
| 3 | sim4 | 0.8 | inf | 0/3 | inf | n/a | n/a |
| 3 | qat8 | 18.4 | 9.0 | 3/3 | 0.5 | 15.0 | 1.6 |
| 4 | fp32 | 12.0 | 11.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 12.8 | 10.0 | 3/3 | 0.6 | 12.8 | 0.3 |
| 4 | sim8 | 12.8 | 11.0 | 3/3 | 0.5 | 13.0 | 0.8 |
| 4 | sim6 | 8.8 | 13.0 | 3/3 | -1.0 | 8.0 | -1.1 |
| 4 | sim4 | 0.0 | inf | 0/3 | inf | n/a | n/a |
| 4 | qat8 | 12.8 | 11.0 | 3/3 | 0.5 | 13.0 | 0.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.0', '0.8', '1.4', '2.5', '-0.2', '0.5', '1.1', '2.0', '-0.3', '1.0', '0.7', '2.0', '-1.0', '-2.0', '-0.5', '0.0', '-1.6', '-2.0', '-1.0', '-0.4']
95% band: (-2.0, 2.2624999999999993)

![chb19 frontier](chb19_frontier.png)

## chb20

Folds per seed: {0: 6, 1: 6, 2: 6, 3: 6, 4: 6}

- Early stopping fired in 25/30 jobs; ONNX FP32 export max |logit diff| 3.81e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9941 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9934 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9933 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 7/30 [(5, 0, 0.9881), (5, 1, 0.9811), (2, 2, 0.9884), (5, 2, 0.9863), (2, 3, 0.9866), (5, 3, 0.9843), (5, 4, 0.989)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.57 | 1.27 | 0.624 | 0.9970 | 8/8 |
| 1 | 2.75 | 1.45 | 0.657 | 0.9963 | 7/8 |
| 2 | 3.30 | 1.56 | 0.572 | 0.9963 | 8/8 |
| 3 | 3.26 | 1.30 | 0.461 | 0.9971 | 6/8 |
| 4 | 2.54 | 1.23 | 0.465 | 0.9973 | 8/8 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.27 | 0.29 | 4.4 |
| 1 | 1.45 | 0.40 | 3.6 |
| 2 | 1.56 | 0.36 | 4.3 |
| 3 | 1.30 | 0.29 | 4.5 |
| 4 | 1.23 | 0.33 | 3.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 7.0 | 16.5 | 8/8 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 6.1 | 17.5 | 8/8 | -0.6 | 11.2 | -0.3 |
| 0 | sim8 | 7.8 | 16.5 | 8/8 | 0.5 | 13.0 | 0.9 |
| 0 | sim6 | 2.6 | 28.0 | 7/8 | 7.4 | 7.0 | n/a |
| 0 | sim4 | 0.9 | inf | 1/8 | inf | n/a | n/a |
| 0 | qat8 | 7.8 | 16.0 | 8/8 | 0.0 | 13.0 | 0.0 |
| 1 | fp32 | 9.6 | 16.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 8.7 | 16.0 | 8/8 | -0.7 | 11.2 | -0.9 |
| 1 | sim8 | 9.6 | 15.0 | 8/8 | -1.0 | 12.0 | -1.4 |
| 1 | sim6 | 6.1 | 32.0 | 7/8 | 14.0 | 8.0 | n/a |
| 1 | sim4 | 0.9 | inf | 0/8 | inf | n/a | n/a |
| 1 | qat8 | 10.4 | 16.5 | 8/8 | 1.2 | 12.7 | 1.4 |
| 2 | fp32 | 8.7 | 16.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 9.6 | 21.5 | 8/8 | 5.9 | 12.7 | n/a |
| 2 | sim8 | 6.1 | 21.5 | 8/8 | 4.5 | 10.7 | n/a |
| 2 | sim6 | 4.3 | 27.0 | 6/8 | 9.4 | 7.4 | n/a |
| 2 | sim4 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 2 | qat8 | 9.6 | 15.0 | 8/8 | -0.4 | 12.8 | -0.6 |
| 3 | fp32 | 7.0 | 15.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 7.0 | 19.5 | 8/8 | 4.5 | 12.0 | n/a |
| 3 | sim8 | 7.0 | 17.0 | 8/8 | 2.0 | 12.0 | 6.9 |
| 3 | sim6 | 1.7 | 30.5 | 7/8 | 3.0 | 4.0 | n/a |
| 3 | sim4 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 3 | qat8 | 7.0 | 11.0 | 8/8 | -4.0 | 12.0 | -4.1 |
| 4 | fp32 | 7.8 | 15.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 7.8 | inf | 3/8 | inf | n/a | n/a |
| 4 | sim8 | 7.8 | 15.0 | 8/8 | 0.0 | 12.0 | 0.0 |
| 4 | sim6 | 5.2 | 26.0 | 7/8 | 7.2 | 6.4 | n/a |
| 4 | sim4 | 0.0 | inf | 0/8 | inf | n/a | n/a |
| 4 | qat8 | 7.8 | 12.0 | 8/8 | -3.0 | 12.0 | -2.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.0', '1.0', '-1.5', '-0.5', '-4.0', '-0.3', '-2.2', '-5.5', '-2.5', '0.5', '-1.8', '-3.3', '1.5', '2.5', '2.5', '1.0', '0.0', '2.0', '1.8', '-0.4']
95% band: (-4.7875, 2.5)

![chb20 frontier](chb20_frontier.png)

## chb21

Folds per seed: {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}

- Early stopping fired in 15/20 jobs; ONNX FP32 export max |logit diff| 6.20e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9952 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9944 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9943 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/20

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.25 | 0.79 | 0.745 | 0.9982 | 4/4 |
| 1 | 2.35 | 1.22 | 0.766 | 0.9973 | 4/4 |
| 2 | 2.28 | 0.94 | 0.906 | 0.9979 | 4/4 |
| 3 | 2.35 | 0.91 | 0.906 | 0.9980 | 4/4 |
| 4 | 2.53 | 1.31 | 0.870 | 0.9971 | 4/4 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.79 | 0.40 | 2.0 |
| 1 | 1.22 | 0.37 | 3.3 |
| 2 | 0.94 | 0.37 | 2.6 |
| 3 | 0.91 | 0.55 | 1.7 |
| 4 | 1.31 | 0.34 | 3.9 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.5 | 10.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 11.0 | 11.0 | 4/4 | 1.5 | 14.0 | 2.2 |
| 0 | sim8 | 11.0 | 10.5 | 4/4 | 0.8 | 13.6 | 1.5 |
| 0 | sim6 | 4.4 | 11.0 | 4/4 | -1.9 | 6.5 | -4.4 |
| 0 | sim4 | 0.7 | inf | 0/4 | inf | n/a | n/a |
| 0 | qat8 | 11.7 | 10.5 | 4/4 | 1.2 | 14.4 | 2.2 |
| 1 | fp32 | 8.8 | 12.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 9.5 | 24.0 | 3/4 | 12.1 | 13.0 | n/a |
| 1 | sim8 | 8.0 | 12.5 | 4/4 | -0.4 | 11.2 | -0.7 |
| 1 | sim6 | 3.7 | 25.5 | 4/4 | -4.0 | 4.0 | -3.2 |
| 1 | sim4 | 0.0 | inf | 0/4 | inf | n/a | n/a |
| 1 | qat8 | 7.3 | 12.5 | 4/4 | -0.5 | 11.0 | -1.5 |
| 2 | fp32 | 8.8 | 10.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 6.6 | 11.5 | 4/4 | 0.2 | 10.5 | 0.7 |
| 2 | sim8 | 7.3 | 10.5 | 4/4 | -0.8 | 10.7 | -1.5 |
| 2 | sim6 | 3.7 | 12.5 | 4/4 | -2.5 | 4.0 | -3.7 |
| 2 | sim4 | 0.0 | inf | 0/4 | inf | n/a | n/a |
| 2 | qat8 | 9.5 | 10.0 | 4/4 | 0.2 | 13.3 | 0.2 |
| 3 | fp32 | 13.2 | 9.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 11.7 | 9.5 | 3/4 | -0.6 | 10.9 | -1.5 |
| 3 | sim8 | 12.4 | 9.5 | 4/4 | -0.2 | 11.6 | -0.7 |
| 3 | sim6 | 8.0 | 10.5 | 4/4 | -1.0 | 7.1 | -3.2 |
| 3 | sim4 | 0.0 | inf | 0/4 | inf | n/a | n/a |
| 3 | qat8 | 13.2 | 9.5 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | fp32 | 8.0 | 10.0 | 4/4 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 7.3 | 10.0 | 4/4 | -1.0 | 10.0 | -0.7 |
| 4 | sim8 | 7.3 | 11.0 | 4/4 | 0.9 | 11.2 | 3.3 |
| 4 | sim6 | 3.7 | 13.5 | 4/4 | 0.8 | 6.5 | 2.2 |
| 4 | sim4 | 0.0 | inf | 0/4 | inf | n/a | n/a |
| 4 | qat8 | 8.8 | 9.5 | 4/4 | 0.0 | 13.0 | 0.0 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['1.5', '-1.3', '1.3', '-1.8', '-1.0', '-2.0', '-0.3', '-3.1', '1.0', '2.0', '1.7', '-1.1', '-0.7', '0.2', '-2.4', '-3.1', '2.5', '4.8', '0.8', '2.5']
95% band: (-3.099553571428572, 3.6812499999999986)

![chb21 frontier](chb21_frontier.png)

## chb22

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 4/15 jobs; ONNX FP32 export max |logit diff| 2.86e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9949 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9957 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9945 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9938 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.29 | 0.94 | 0.952 | 0.9979 | 3/3 |
| 1 | 2.35 | 1.16 | 0.963 | 0.9974 | 3/3 |
| 2 | 2.19 | 1.06 | 0.952 | 0.9976 | 3/3 |
| 3 | 2.58 | 1.16 | 0.915 | 0.9974 | 3/3 |
| 4 | 2.84 | 1.26 | 0.915 | 0.9972 | 3/3 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 0.94 | 0.39 | 2.4 |
| 1 | 1.16 | 0.52 | 2.2 |
| 2 | 1.06 | 0.45 | 2.4 |
| 3 | 1.16 | 0.45 | 2.6 |
| 4 | 1.26 | 0.52 | 2.4 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 9.3 | 5.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 9.3 | 6.0 | 3/3 | 1.0 | 12.0 | 6.9 |
| 0 | sim8 | 9.3 | 5.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 0 | sim6 | 7.0 | 4.0 | 3/3 | -7.0 | 8.0 | -3.5 |
| 0 | sim4 | 0.0 | 30.0 | 3/3 | 5.0 | 4.0 | n/a |
| 0 | qat8 | 10.8 | 4.0 | 3/3 | -0.4 | 13.1 | -1.2 |
| 1 | fp32 | 12.4 | 8.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 15.5 | 8.0 | 3/3 | 1.6 | 15.2 | 3.1 |
| 1 | sim8 | 12.4 | 8.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 1 | sim6 | 6.2 | 9.0 | 3/3 | -1.0 | 8.0 | -3.1 |
| 1 | sim4 | 0.0 | 53.0 | 2/3 | 41.0 | 4.0 | n/a |
| 1 | qat8 | 12.4 | 8.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | fp32 | 10.8 | 7.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 11.6 | 10.0 | 3/3 | 3.5 | 13.0 | 10.1 |
| 2 | sim8 | 9.3 | 7.0 | 3/3 | -0.5 | 11.0 | -1.5 |
| 2 | sim6 | 6.2 | 8.0 | 3/3 | -1.0 | 8.0 | -2.3 |
| 2 | sim4 | 0.0 | inf | 1/3 | inf | n/a | n/a |
| 2 | qat8 | 10.8 | 7.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | fp32 | 10.8 | 10.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 11.6 | 10.0 | 3/3 | 0.4 | 12.8 | 0.8 |
| 3 | sim8 | 11.6 | 10.0 | 3/3 | 0.2 | 12.7 | 0.8 |
| 3 | sim6 | 4.6 | 10.0 | 3/3 | -1.8 | 8.4 | -6.2 |
| 3 | sim4 | 0.8 | 43.0 | 3/3 | 29.0 | 4.0 | n/a |
| 3 | qat8 | 12.4 | 10.0 | 3/3 | 0.5 | 14.0 | 1.5 |
| 4 | fp32 | 12.4 | 8.0 | 3/3 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 11.6 | 8.0 | 3/3 | -0.3 | 11.3 | -0.8 |
| 4 | sim8 | 10.8 | 8.0 | 3/3 | -1.3 | 9.3 | -1.5 |
| 4 | sim6 | 7.7 | 9.0 | 3/3 | -0.5 | 9.0 | -1.5 |
| 4 | sim4 | 0.8 | inf | 1/3 | 62.0 | 4.0 | n/a |
| 4 | qat8 | 13.9 | 7.0 | 3/3 | -0.4 | 13.1 | -1.2 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['4.3', '2.7', '5.4', '5.0', '-1.0', '-1.7', '1.4', '0.0', '-1.0', '1.7', '3.0', '2.0', '-4.0', '-1.3', '-3.0', '-1.0', '-1.0', '0.0', '-1.7', '1.4']
95% band: (-3.525, 5.21)

![chb22 frontier](chb22_frontier.png)

## chb23

Folds per seed: {0: 3, 1: 3, 2: 3, 3: 3, 4: 3}

- Early stopping fired in 15/15 jobs; ONNX FP32 export max |logit diff| 2.86e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9953 (within 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9950 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9951 (within 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9956 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 0/15

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 2.11 | 1.24 | 0.968 | 0.9974 | 7/7 |
| 1 | 2.00 | 1.28 | 0.978 | 0.9975 | 7/7 |
| 2 | 2.30 | 1.28 | 0.957 | 0.9971 | 7/7 |
| 3 | 2.15 | 1.54 | 0.925 | 0.9966 | 7/7 |
| 4 | 2.15 | 1.32 | 0.965 | 0.9971 | 7/7 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.24 | 0.26 | 4.7 |
| 1 | 1.28 | 0.30 | 4.2 |
| 2 | 1.28 | 0.38 | 3.4 |
| 3 | 1.54 | 0.34 | 4.6 |
| 4 | 1.32 | 0.38 | 3.5 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 6.3 | 5.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 10.8 | 6.0 | 7/7 | 5.0 | 20.0 | 6.8 |
| 0 | sim8 | 5.4 | 6.0 | 7/7 | 0.7 | 11.4 | 2.3 |
| 0 | sim6 | 5.4 | 7.0 | 7/7 | 1.2 | 11.0 | 1.5 |
| 0 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 0 | qat8 | 8.1 | 7.0 | 7/7 | 4.0 | 16.0 | 5.4 |
| 1 | fp32 | 7.2 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 9.0 | 9.0 | 7/7 | 1.3 | 14.7 | 1.8 |
| 1 | sim8 | 8.1 | 9.0 | 7/7 | 1.0 | 14.0 | 0.9 |
| 1 | sim6 | 6.3 | 8.0 | 7/7 | -1.4 | 11.2 | -1.8 |
| 1 | sim4 | 0.9 | inf | 0/7 | inf | n/a | n/a |
| 1 | qat8 | 9.0 | 10.0 | 7/7 | 3.0 | 16.0 | 3.6 |
| 2 | fp32 | 9.0 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 7.2 | 7.0 | 7/7 | -3.3 | 9.3 | -2.7 |
| 2 | sim8 | 9.0 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 2 | sim6 | 7.2 | 8.0 | 7/7 | -4.0 | 8.0 | -2.3 |
| 2 | sim4 | 0.0 | inf | 0/7 | inf | n/a | n/a |
| 2 | qat8 | 8.1 | 9.0 | 7/7 | -0.5 | 11.0 | -0.9 |
| 3 | fp32 | 8.1 | 9.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 6.3 | 11.0 | 7/7 | 1.2 | 10.4 | 2.7 |
| 3 | sim8 | 8.1 | 8.0 | 7/7 | -1.0 | 12.0 | -1.4 |
| 3 | sim6 | 5.4 | 11.0 | 7/7 | 0.8 | 9.6 | 1.8 |
| 3 | sim4 | 0.0 | inf | 1/7 | inf | n/a | n/a |
| 3 | qat8 | 7.2 | 12.0 | 7/7 | 2.5 | 11.0 | 6.3 |
| 4 | fp32 | 9.0 | 6.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 6.3 | 7.0 | 6/7 | -3.0 | 4.0 | -2.7 |
| 4 | sim8 | 9.0 | 6.0 | 7/7 | 0.0 | 12.0 | 0.0 |
| 4 | sim6 | 7.2 | 7.0 | 7/7 | -0.3 | 9.3 | -0.5 |
| 4 | sim4 | 0.9 | inf | 0/7 | inf | n/a | n/a |
| 4 | qat8 | 7.2 | 8.0 | 7/7 | 0.5 | 10.0 | 0.6 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['5.0', '6.0', '6.0', '2.5', '-4.5', '1.3', '1.0', '-2.0', '-5.5', '-0.5', '-0.4', '-3.0', '-5.0', '-0.2', '0.7', '-2.5', '-2.5', '2.5', '0.0', '2.6']
95% band: (-5.262499999999999, 6.0)

![chb23 frontier](chb23_frontier.png)

## chb24

Folds per seed: {0: 12, 1: 12, 2: 12, 3: 12, 4: 12}

- Early stopping fired in 53/60 jobs; ONNX FP32 export max |logit diff| 4.77e-06
- Seed 0: FP32 test specificity pooled over all held-out hours 0.9917 (within 0.995 +/- 0.005)
- Seed 1: FP32 test specificity pooled over all held-out hours 0.9893 (OUTSIDE 0.995 +/- 0.005)
- Seed 2: FP32 test specificity pooled over all held-out hours 0.9905 (within 0.995 +/- 0.005)
- Seed 3: FP32 test specificity pooled over all held-out hours 0.9886 (OUTSIDE 0.995 +/- 0.005)
- Seed 4: FP32 test specificity pooled over all held-out hours 0.9920 (within 0.995 +/- 0.005)
- Diagnostic: single folds outside the band 27/60 [(11, 0, 1.0), (4, 0, 0.9881), (6, 0, 0.9736), (9, 0, 0.9732), (11, 1, 1.0), (5, 1, 1.0), (6, 1, 0.9642), (7, 1, 0.9814), (9, 1, 0.9603), (10, 2, 0.9895), (11, 2, 1.0), (4, 2, 0.9884), (6, 2, 0.9754), (7, 2, 0.9841), (9, 2, 0.9659), (10, 3, 0.9884), (2, 3, 0.9862), (4, 3, 0.9897), (5, 3, 1.0), (6, 3, 0.9795), (7, 3, 0.9801), (9, 3, 0.9422), (10, 4, 0.9884), (11, 4, 1.0), (6, 4, 0.9791), (7, 4, 0.9834), (9, 4, 0.9827)]

### FP32 against EpiDeNet's reporting (4 s windows, pooled over folds)

| seed | FP/h raw | FP/h 3-window vote | window sens (vote) | spec (vote) | seizures detected |
|---|---|---|---|---|---|
| 0 | 3.66 | 1.83 | 0.506 | 0.9959 | 14/16 |
| 1 | 4.98 | 2.63 | 0.516 | 0.9937 | 14/16 |
| 2 | 4.23 | 1.69 | 0.516 | 0.9960 | 14/16 |
| 3 | 4.51 | 2.68 | 0.516 | 0.9930 | 14/16 |
| 4 | 3.76 | 1.83 | 0.566 | 0.9958 | 15/16 |

EpiDeNet (all CHB-MIT, LOOCV, 5 seeds): 4.29 raw, 2.24 with vote, 165/181 seizures.

### Two meanings of "FP/h" for the same FP32 model (pooled over folds)

| seed | window FP/h (3-window vote, 4 s grid) | SzCORE false alarms/h (12 s smoothing) | ratio |
|---|---|---|---|
| 0 | 1.83 | 0.70 | 2.6 |
| 1 | 2.63 | 0.56 | 4.7 |
| 2 | 1.69 | 0.66 | 2.6 |
| 3 | 2.68 | 0.94 | 2.9 |
| 4 | 1.83 | 0.66 | 2.8 |

Window FP/h is (1 - specificity) x windows per hour, so it depends on window length and hop, and one long artifact counts many times; SzCORE merges detections within 90 s into one alarm.

### Operating point (default smoothing, own threshold) and excess latency

| seed | model | FA/24h at 12 s | median latency at 12 s | detected | excess latency at FP32's FA (s) | smoothing there (s) | ΔFA/24h at FP32's latency |
|---|---|---|---|---|---|---|---|
| 0 | fp32 | 16.9 | 13.0 | 14/16 | 0.0 | 12.0 | 0.0 |
| 0 | int8 | 15.8 | 13.0 | 14/16 | -0.2 | 11.5 | -1.1 |
| 0 | sim8 | 21.4 | 13.0 | 15/16 | 1.6 | 15.2 | 4.5 |
| 0 | sim6 | 15.8 | 13.0 | 15/16 | -0.4 | 11.2 | -1.1 |
| 0 | sim4 | 3.4 | inf | 4/16 | inf | n/a | n/a |
| 0 | qat8 | 12.4 | 13.0 | 15/16 | -0.8 | 10.4 | -4.5 |
| 1 | fp32 | 13.5 | 13.0 | 15/16 | 0.0 | 12.0 | 0.0 |
| 1 | int8 | 13.5 | 13.0 | 14/16 | 0.0 | 12.0 | 0.0 |
| 1 | sim8 | 12.4 | 13.0 | 15/16 | -0.5 | 11.0 | -1.1 |
| 1 | sim6 | 18.0 | 14.5 | 14/16 | 4.0 | 16.0 | 6.9 |
| 1 | sim4 | 5.6 | inf | 1/16 | inf | n/a | n/a |
| 1 | qat8 | 15.8 | 13.0 | 14/16 | 1.0 | 14.0 | 2.3 |
| 2 | fp32 | 15.8 | 12.0 | 16/16 | 0.0 | 12.0 | 0.0 |
| 2 | int8 | 19.2 | 12.5 | 16/16 | 2.5 | 16.0 | 5.6 |
| 2 | sim8 | 14.7 | 12.0 | 16/16 | -0.3 | 11.4 | -1.1 |
| 2 | sim6 | 11.3 | 13.0 | 15/16 | -0.6 | 8.8 | -1.7 |
| 2 | sim4 | 0.0 | inf | 0/16 | inf | n/a | n/a |
| 2 | qat8 | 16.9 | 12.5 | 16/16 | 0.8 | 12.7 | 4.2 |
| 3 | fp32 | 22.5 | 12.0 | 16/16 | 0.0 | 12.0 | 0.0 |
| 3 | int8 | 19.2 | 12.0 | 16/16 | -1.0 | 10.0 | -3.4 |
| 3 | sim8 | 21.4 | 12.0 | 16/16 | -0.2 | 11.5 | -1.1 |
| 3 | sim6 | 14.7 | 13.0 | 16/16 | -0.3 | 9.5 | -1.7 |
| 3 | sim4 | 1.1 | inf | 0/16 | inf | n/a | n/a |
| 3 | qat8 | 21.4 | 12.0 | 16/16 | -0.3 | 11.4 | -1.1 |
| 4 | fp32 | 15.8 | 12.5 | 16/16 | 0.0 | 12.0 | 0.0 |
| 4 | int8 | 10.1 | 12.5 | 15/16 | -2.0 | 7.1 | -5.6 |
| 4 | sim8 | 14.7 | 12.5 | 16/16 | -0.3 | 11.3 | -1.1 |
| 4 | sim6 | 12.4 | 13.0 | 14/16 | -1.5 | 8.0 | -2.5 |
| 4 | sim4 | 1.1 | inf | 0/16 | inf | n/a | n/a |
| 4 | qat8 | 13.5 | 12.0 | 16/16 | -2.5 | 8.0 | -2.8 |

FP32 seed-to-seed excess latency (the null), all ordered seed pairs: ['-0.8', '-1.4', '1.0', '-0.8', '2.0', '0.0', '2.0', '0.5', '1.7', '0.5', '2.3', '0.5', '-1.5', '-1.0', '-2.2', '-1.2', '1.2', '0.0', '-0.5', '1.8']
95% band: (-1.8499999999999988, 2.175)

![chb24 frontier](chb24_frontier.png)

## Pooled across patients (pre-registered: median over seeds per patient, then over patients)

- FP32 seed-pair null: n = 480 ordered pairs, 95% band (-5.26, 9.39)
- int8: pooled excess latency 0.25 s over 24 patient(s) [inside the null band, below the 2 s floor]; patient-seed values 120, censored 4, undefined 5
- sim8: pooled excess latency 0.00 s over 24 patient(s) [inside the null band, below the 2 s floor]; patient-seed values 120, censored 0, undefined 5
- sim6: pooled excess latency -0.50 s over 24 patient(s) [inside the null band, below the 2 s floor]; patient-seed values 120, censored 10, undefined 5
- sim4: pooled excess latency inf s over 24 patient(s) [outside the null band, at/above the 2 s floor]; patient-seed values 120, censored 95, undefined 5
- qat8: pooled excess latency 0.00 s over 24 patient(s) [inside the null band, below the 2 s floor]; patient-seed values 120, censored 0, undefined 5

**Stage 0 kill rule** (stop if INT8, sim6 and sim4 are each inside the band or below 2 s): CONTINUE
