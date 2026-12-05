# Post-hoc findings for the MLHC paper (exploratory)

Computed 2026-11-28 from the committed job summaries, after every registered result had been read; none is pre-registered, and none changes a registered result. Tables and figures: `POSTHOC.md` (regenerate with `scripts/posthoc_mlhc.py`, command in its header). Check C diagnosis: `runs/eegformer_check/diagnosis.md` (`scripts/eegformer_check_diagnosis.py`). Siena is included where it adds something; its fidelity check failed, so it is exploratory twice over. SeizeIT2 (update 9, both operating-point checks passed) was added on 2026-12-05 with the same script, unchanged apart from extra columns (subjects with a defined value, subjects whose median is censored), a grid layout for the figures, the SeizeIT2 rows of the fidelity table, and within-dataset patient comparisons.

## 1. The null is informative: INT8 is equivalent within ±2 s

- Two one-sided tests with a ±2 s margin (the registered floor, used as margin after the fact) on the pooled INT8 excess latency:
  - **Patient bootstrap:** equivalent for all three CHB-MIT detectors. The 90% intervals are EpiDeNet 0.00 to 0.50 s, Ahlawat −0.30 to 0.00 s and EEGformer −0.14 to 1.00 s.
  - **Mixed model:** equivalent for EpiDeNet (−0.30 to 0.94 s) and Ahlawat (−0.15 to 0.18 s), but **not** for EEGformer (0.55 to 2.30 s, upper limit just above 2 s).
  - **Siena:** not equivalent (censoring).
- **Sensitivity of the registered rule.** The rule needs the pooled value above the FP32 seed band, so on CHB-MIT it could only have declared a shift of at least 9.4–14.9 s. The patient bootstrap, by contrast, detects a pooled shift of 0.3–1.1 s with 80% power.
- **For the paper:** the registered rule was conservative. The equivalence result, not "not supported", is the informative statement, and the paper should say plainly that it is post hoc.

## 2. Window metrics and the frontier: same direction, different size

- **INT8 and 4-bit:** INT8 moved window AUROC by at most 0.003 (median) and the frontier by at most 0.25 s, so both say "no change". Simulated 4-bit lowered AUROC by 0.10–0.14 and broke the frontier, so both say "harm". Within patient-seeds, the change in AUROC tracks excess latency for 4-bit (Spearman −0.59 to −0.72) but not for INT8 (|rho| ≤ 0.17).
- **Where they disagree:** window AUPRC overstates harm that the deployment frontier does not show.
  - EEGformer simulated 6-bit: AUPRC −0.11, but excess latency −0.50 s.
  - EEGformer INT8: AUPRC −0.036, but +0.25 s.
- **Consequence:** the study's motivating idea, that window metrics hide a frontier shift, is not supported for INT8, because there is no shift to hide. The reverse is supported: window metrics, AUPRC especially, can report harm that disappears once alarms are smoothed and scored as events. Figure: `window_vs_frontier.png`.

## 3. "False alarms per hour" is not one quantity

- **Per window vs per event:** for the same FP32 models, false positives counted per window are 4.8–21 times the SzCORE event count. Counted per voted window, they are 2.9–14 times. Even inside EEGformer's own protocol, the false-positive windows are 5.6 times the events they merge into.
- **Our reimplementations against their papers:** 6 of 8 checks failed. Every failure concerned false positives or specificity; no detection criterion failed.
  - EpiDeNet: three checks, all failed.
  - Siena operating point: failed in both arms.
  - EEGformer check C: failed.
  - Ahlawat's and EEGformer's operating-point checks: passed.
- **For the paper:** published false-alarm rates are hard to compare across papers, and hard to reproduce from a paper's text alone. This is a section of its own.

## 4. Cost-weighted operating point

- **Set-up:** each model picks its smoothing width to maximize sensitivity − lam × false alarms per 24 h, for lam from 0.003 to 0.3.
- **INT8:** the median paired change in best utility against FP32 is 0.000 at every lam for EpiDeNet and Ahlawat. For EEGformer it is between −0.010 and 0.000, with intervals down to −0.06.
- **Simulated 4-bit:** loses up to 0.26 (EpiDeNet), 0.10 (Ahlawat) and 0.84 (EEGformer).
- The three fixed caps (0.5, 1 and 2 per 24 h) are points on this curve. Figure: `cost_curve.png`.

## 5. Recalibrate the threshold after quantizing

- **With its own threshold** (chosen on validation data), a quantized model's test specificity matched FP32's (median change at most 0.0003).
- **Reusing FP32's threshold** instead hurts INT8:
  - EEGformer: excess +0.25 s becomes +3.43 s, and censored values go from 4/120 to 38/120.
  - Ahlawat: −0.13 s becomes +0.11 s, censored 0 becomes 9/120.
  - EpiDeNet: +0.22 s becomes +1.00 s.
- **Simulated 6-bit** fares worse that way: +25 to +36 s for EEGformer and EpiDeNet, and 32/120 values censored for Ahlawat.
- **Practical message:** the no-change result for INT8 holds when the threshold is re-chosen after quantization, which costs one pass over validation data.

## 6. No patient is "vulnerable" across models

- **Characteristics:** none predicts a patient's INT8 shift strongly; every |rho| is at most 0.45. The largest are with FP32's false-alarm rate (Ahlawat −0.45, EEGformer −0.39). That covers seizures, hours, latency, training seizure windows and dwell (H3).
- **Across detectors:** the patients that move most differ by detector. Per-patient INT8 shifts correlate at rho −0.22 to 0.29 between detectors.
- **Reading:** per-patient INT8 shifts look like model-specific noise, not a property of the patient. This is consistent with H3's failure.

## EEGformer check C diagnosis

- **Threshold sweep:** re-scored at decision thresholds above the registered 0.5 (registered report reproduced exactly at 0.5), the model's curve passes the published operating point.

  | threshold | detection | event FP/h |
  |---|---|---|
  | 0.995 | 0.871 | 0.39 |
  | 0.998 | 0.788 | 0.065 |
  | published | 0.727 | 0.15 |

  So the failure is the operating point that class-weighted training and a 0.5 threshold produce, not the model's ability to separate seizures. Caveat: these thresholds are picked on the test data, so the sweep only shows the curve can reach that point. It does not show a threshold chosen on validation data would.
- **Where the false positives are:** one patient, chb06, produces 76% of them (47.8 per hour).
- **Unweighted cross-entropy in both phases** (144 jobs, seeds 0–2, `runs/eegformer_check_unweighted`): at the registered 0.5 threshold, detection 0.992 (43–44/44) and 9.18 false-positive events per hour. Check C still fails, but false positives fall to about 40% of the class-weighted model's 22.65 per hour.
  - **Threshold sweep:** the unweighted model reaches the published region at lower thresholds than the weighted one.

    | threshold | detection | event FP/h |
    |---|---|---|
    | 0.995 | 0.795 | 0.28 |
    | 0.999 | 0.727 | 0.014 |

    At 0.995 it would meet the registered pass rule, but that threshold was picked on test data, so this does not rescue check C.
  - **chb06** still produces most of the false positives (62%).
  - **Reading:** both unstated choices matter. Class weighting raises the false positives about 2.5-fold. The decision threshold matters more: at 0.5, neither loss comes within a factor of 30 of the published 0.15 per hour. The published operating point needs a threshold near 0.99 or above, or an equivalent calibration step, and the paper does not state one.

## SeizeIT2 (added 2026-12-05)

The registered result (H1 supported for both detectors) is in `runs/stage5_seizeit2_*/stats.md` and `paper/deviations_and_failed_gate.md`. Post hoc, from `POSTHOC.md`:

- **Equivalence and power.** No INT8 result is equivalent to zero; only EEGformer's QAT-8 is (90% interval 0.00 to 1.00 s). The seed bands are wide (registered rule could only declare shifts above 16.5 and 24.8 s), and INT8 exceeds both. Pooled values come from the 32 (EEGformer) and 28 (EpiDeNet) subjects where FP32 detects at least half the seizures; INT8's median is censored in 23 and 12 of them.
- **Window metrics agree here.** INT8 lowered median window AUROC by 0.175 (EEGformer) and 0.058 (EpiDeNet), and the AUROC change tracked excess latency within subject-seeds (rho -0.69 and -0.43). Only 2 and 3 of 265 subject-seeds were discordant. Unlike CHB-MIT, the window metrics would have flagged the problem.
- **False-alarm definitions.** Window FP/h was 9.0x (EEGformer) and 21.0x (EpiDeNet) the SzCORE event count; voted windows 4.4x and 15.0x.
- **Cost-weighted operating point.** INT8 lost 0.18-0.25 utility at every lambda for EEGformer (with up to 0.29 sensitivity given up), 0.00-0.06 for EpiDeNet. QAT-8: 0.000.
- **Threshold transfer.** Own-threshold test specificity matched FP32 (median change +0.0008 and +0.0004), yet INT8 still failed; reusing FP32's threshold made it worse (censored in 114 and 80 of 265).
- **Which subjects move.** The same subjects moved in both detectors (rho 0.54 over 28), unlike CHB-MIT (rho -0.22 to 0.29). No characteristic predicted it strongly (largest |rho| 0.57, FP32 latency with EpiDeNet); the H3 dwell measure correlated negatively.
