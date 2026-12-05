# NRCB 2027 abstract (draft for advisor review)

Early submission deadline: January 10, 2027 (free; $60 by January 17 if accepted). Conference: March 20, 2027, in person. Limit: 300 words.

Status (2026-12-05): rewritten with the SeizeIT2 results (update 9; both tests confirmatory, fidelity checks passed: H1 supported for both detectors on wearable EEG). The scalp-EEG sentence is still the Ahlawat confirmatory result. All compute for the project is finished. Word count: 298 (limit 300). Pending: advisor review (Dec 15). Earlier versions are kept below as fallbacks.

**Title:** Does Compressing a Wearable Seizure Detector Change When It Alarms? A Pre-Registered Test of Quantization on Scalp and Wearable EEG

**Co-authors:** Somkene Onwusika [university]; Saurav Aryal [university, department]

**Research category:** [pick from the form's list; closest is likely biomedical or translational science]

**Oral presentation:** [yes / no]

## Abstract

Wearable seizure detectors run on microcontrollers, so their neural networks are compressed, typically to 8-bit integers (INT8). Compressed detectors are certified with window-level metrics such as AUROC, which ignore time order and cannot show whether compression changes when a detector alarms. Of the compressed seizure detectors we reviewed, none compared event-level false alarms or alarm latency before and after compression.

We pre-registered a test of whether quantization delays alarms. The outcome was excess latency: how much later a compressed model must alarm to match the original's false-alarm rate, judged against variation between training seeds. We reimplemented three published detectors and trained patient-specific models on hospital scalp EEG (CHB-MIT, 24 patients) and on wearable behind-the-ear EEG (SeizeIT2, 53 people, two channels), about 5,000 models, comparing each with compressed versions of the same weights.

On scalp EEG, in the confirmatory test (690 models; fidelity check passed), INT8 excess latency was -0.13 seconds (95% CI -0.30 to 0.00): the hypothesis was not supported, and in post-hoc equivalence tests all three detectors were within 2 seconds of no change, provided the alarm threshold was re-chosen after compression. On wearable EEG the result reversed, in two confirmatory tests: at the original's false-alarm rate, INT8 made both detectors miss seizures the originals caught (excess latency 35 seconds for one detector, unbounded for the other), and one detector lost 17 percentage points of sensitivity at two false alarms per day. Quantization-aware training, which adapts the model to 8-bit arithmetic, removed the effect (under 2 seconds). Simulated 4-bit quantization delayed or missed alarms everywhere.

Whether INT8 compression is safe depended on the data: results from hospital recordings did not carry over to the wearable setting compression is meant for. We propose certifying compressed detectors on event-level false alarms and latency, on data from the deployment setting.

---

## Previous version (2026-11-28, fallback; CHB-MIT only)

Wearable seizure detectors run on microcontrollers, so their neural networks are compressed, typically to 8-bit integers (INT8). Compressed detectors are certified with window-level metrics such as AUROC, which ignore time order and cannot show whether compression changes when a detector alarms. Of the compressed seizure detectors we reviewed, none compared event-level false alarms or alarm latency before and after compression.

We pre-registered a test of whether quantization delays alarms. The outcome was excess latency: how much later a compressed model must alarm to match the original's false-alarm rate, judged against variation between training seeds. We reimplemented three published detectors (two convolutional networks and a compact transformer) and trained patient-specific models on the CHB-MIT dataset (24 patients; over 1,800 models), comparing each with compressed versions of the same weights.

In the confirmatory test (Ahlawat's detector, 690 models; fidelity check passed), INT8 excess latency was -0.13 seconds (95% CI -0.30 to 0.00): the hypothesis was not supported. The two exploratory detectors agreed (+0.22 and +0.25 seconds), and in post-hoc patient-bootstrap equivalence tests all three were within 2 seconds of no change. Simulated 4-bit quantization delayed alarms by 16-21 seconds or prevented detectors from reaching their original false-alarm rate, yet window AUROC fell by only 0.10-0.14. INT8's safety depended on re-choosing the alarm threshold after compression: reusing the original threshold raised one detector's excess latency to 3.4 seconds. Two reimplementations matched their papers' detection rates but not their false-alarm rates, and the same model's false-alarm rate differed up to 21-fold depending on whether windows or events were counted.

INT8 compression does not change when these detectors alarm, provided the threshold is recalibrated; lower bit widths do, and window metrics largely miss it. We propose certifying compressed detectors on event-level false alarms and latency at a matched operating point.

## Older version (2026-11-19, fallback; EpiDeNet and Ahlawat)

Wearable seizure detectors must run on microcontrollers, so their neural networks are compressed, typically to 8-bit integers (INT8). Compressed models are certified with window-level metrics (AUROC, sensitivity, specificity), which ignore time order and cannot show whether compression changes false alarms or alarm timing. Of 14 compression studies we reviewed, none compared event-level false alarms or latency before and after compression.

We pre-registered a test of whether quantization moves a detector along its false-alarm/latency trade-off. We reimplemented EpiDeNet, a four-channel wearable detector, and trained patient-specific models on the CHB-MIT dataset (24 cases, 185 seizures; 414 models over 3 seeds), comparing each with compressed versions of the same weights. The primary outcome was excess latency: how much later the compressed model must alarm to match the original's false-alarm rate.

INT8 showed no measurable shift: excess latency was 0.22 seconds (95% CI 0.00-0.67), within seed-to-seed variation, and sensitivity at caps of 0.5, 1 and 2 false alarms per day was unchanged. 4-bit weights with 8-bit activations cost at most 0.5 seconds in either detector. Simulated 4-bit throughout, which mainstream microcontrollers cannot run natively, delayed alarms by 20.7 seconds and lowered sensitivity at every cap. These results are exploratory: our reimplementation did not reproduce EpiDeNet's published false-alarm rate under either of two protocols. In the pre-registered confirmatory test on a second published detector (Ahlawat, 2026; 690 models over 5 seeds; fidelity check passed), INT8 excess latency was -0.13 seconds (95% CI -0.30 to 0.00), ruling out delays above 0.3 seconds: the hypothesis was not supported, sensitivity at every cap was unchanged, and simulated 4-bit again delayed alarms (16.2 seconds).

INT8 appears safe for both detectors, while lower bit widths cost alarm time. Both conclusions require time-ordered, event-level evaluation, which window-level certification lacks. We propose evaluating compressed detectors by recall under a fixed false-alarm cap.
