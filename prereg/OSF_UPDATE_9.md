# OSF registration update 9: wearable replication on SeizeIT2 (EEGformer and EpiDeNet)

**Status:** ready to submit, not submitted. Filled from the workstation preflight of 2026-11-28 (passed, commit 74ea240; `runs/stage5_seizeit2_eegformer/PREFLIGHT.md`). Commits after 74ea240 change only the paper, the review and `scripts/paper_figures.py`, which the run does not use. No SeizeIT2 model may be trained beyond the preflight before this update is submitted. Decisions taken 2026-11-28: seeds 0-4; both EEGformer and EpiDeNet are run on SeizeIT2, each as a separate replication of H1; as for Siena (update 6), each counts as confirmatory only if its operating-point check (check B) passes. Same mechanics as earlier updates: append each paragraph to the end of its field; cite the commit.

## Justification tab

> Ninth update. The three detectors tested so far were trained and tested on scalp EEG from hospital recordings (CHB-MIT, Siena). The question this study asks matters most for wearable devices, so this update registers a replication on SeizeIT2 (OpenNeuro ds005873), a dataset of behind-the-ear wearable EEG with two channels per recording, before any model has been trained on it. Ahlawat's model, the primary confirmatory model, needs 18 scalp channels and cannot run on two; the two models that can are EEGformer (update 8; designed for wearable devices) and EpiDeNet (Stage 0). Both are run, each as its own test. Disclosed: (1) before this update, SeizeIT2's metadata (recording lengths, seizure annotations, channel labels) was read to size the design; no signal was analysed and no model was trained on it. (2) Post-hoc, exploratory analyses of the finished CHB-MIT and Siena runs were done before this update (equivalence tests, window metrics against the frontier, false-alarm definitions, a cost-weighted operating point, threshold transfer, per-patient characteristics; `paper/posthoc/POSTHOC.md`), as was a post-hoc diagnosis of EEGformer's failed check C (a decision-threshold sweep on its saved scores, and a rerun with unweighted cross-entropy; `runs/eegformer_check/diagnosis.md`, `runs/eegformer_check_unweighted/`). None of them uses SeizeIT2, and none changes a registered result. (3) A 2-epoch smoke run of both models on one SeizeIT2 subject is part of the preflight; its output is deleted and not used.

## Page 2: Hypotheses (add at the end)

> Update 9. H1 is tested on SeizeIT2, separately with EEGformer and with EpiDeNet, by the rule registered in update 2. The tests are reported side by side with the CHB-MIT and Siena results, and none changes another; no combined decision is made across models or datasets.

## Page 5: Variables → Manipulated variables (add at the end)

> Update 9. Data: SeizeIT2, two behind-the-ear EEG channels per recording at 256 Hz. Each subject's recordings use one of three channel pairs (left behind-the-ear with cross-head, right with cross-head, or left with right); each subject uses its pair with the most recording hours, and recordings with another pair are left out (`src/seizeit2.py`). Seizures: events whose type starts with "sz" in each recording's events file. Preprocessing as for the other datasets (causal 0.5-40 Hz band-pass, standardization from training windows). Models: EEGformer exactly as in update 8 apart from its input, two channels instead of four (only the first convolution changes: 50,274 parameters instead of 50,594), with the same two-phase training; its pre-training pool is the seizure recordings of every other SeizeIT2 subject recorded with the test subject's channel pair, in the same order, so that every input channel means the same thing. EpiDeNet as in Stage 0, with its channel pooling adapted to two channels (9,470 parameters), no pre-training. Precisions as registered: FP32; post-training INT8 (ONNX Runtime static, QDQ; primary); simulated 8-, 6- and 4-bit; quantization-aware 8-bit; exploratory W4A8 and FP16.

## Page 6: Analysis Plan → Inference criteria (add at the end)

> Update 9: replication of H1 on SeizeIT2.
>
> Design: patient-specific, as registered (each subject's recordings grouped into folds, one per seizure recording, with seizure-free recordings dealt round-robin; fold k tests on fold k, validates on fold k+1, trains on the rest), on every subject with at least three seizure recordings in its channel pair: 53 subjects, 296 folds, 5,005 test hours per seed. Seeds 0-4 (as in updates 2 and 8). EEGformer: one pre-training job per subject and seed, shared by that subject's folds. Environment: the GPU workstation of update 3, unchanged (as in update 8), code at commit 74ea240; training on the GPU with cuDNN's deterministic mode, quantization and scoring on the CPU at 4 threads per job; one runner per GPU, 2 jobs per GPU. Repeatability check before the run, as in update 3, for each model: one full job (EEGformer: sub-001's pre-training and fold 0, seed 0; EpiDeNet: the same fold) run at the same time on both GPUs must give identical saved arrays, compared without inspecting metrics; outputs deleted. Result (2026-11-28): identical for both models (EEGformer 2 files, EpiDeNet 1 file). The rule of update 5 applies: if the runner logs show GPU memory allocator warnings, the affected jobs are rerun one per GPU and compared array by array before the analysis, which uses the original jobs.
>
> Fidelity check, per model: the operating-point check registered for Ahlawat's model (update 2, part B): FP32 test window specificity pooled over all held-out hours within 0.995 +/- 0.005 for at least two thirds of subject-seed values. A model's SeizeIT2 test counts as confirmatory only if its check passes; otherwise it is reported as exploratory, with the failure. No protocol-matched check is possible: neither model's paper reports results on SeizeIT2. EEGformer's failed check C on CHB-MIT (update 8) is reported with the SeizeIT2 result and is not a criterion here.
>
> Primary test and decision, per model: as registered in update 2. Pooled excess latency of post-training INT8 against the FP32 seed-noise null (95% band from all ordered pairs of FP32 seeds within a subject), with patient-bootstrap intervals and the mixed-effects model. H1 is supported for that model on SeizeIT2 if the pooled INT8 excess latency lies above the null band and is at least 2 s; not supported if it lies inside the band or below 2 s.

## Page 6: Analysis Plan → Exploratory analysis (add at the end)

> Update 9. Exploratory on SeizeIT2, per model: every registered exploratory analysis; recall under false-alarm caps of 0.5, 1 and 2 per 24 h; W4A8 and FP16 built from the saved FP32 weights; and the post-hoc analyses of `scripts/posthoc_mlhc.py`, applied unchanged: two one-sided tests of INT8 equivalence within +/-2 s, window metrics against the frontier, false-alarm definitions, the cost-weighted operating point, threshold transfer and per-subject characteristics.

## Page 7: Other (add at the end)

> Update 9: code at commit 74ea240 (`SEEDS="0 1 2 3 4" bash scripts/run_seizeit2_ws.sh run --registered`, which runs EEGformer (pre-training, then folds), then EpiDeNet, then the W4A8/FP16 rescore and the registered analyses for both; `src/seizeit2.py`, `scripts/run_patient.py` (channel-pair-matched pre-training pool)). Measured on the workstation, one job per GPU (sub-001, fold 0): EEGformer pre-training 1,938 s, EEGformer fold job 1,535 s (49.7 h tested), EpiDeNet fold job 105 s; about 93 h (3.9 days) for the whole run with seeds 0-4, before any slowdown from sharing a GPU and before the rescore. Preflight: 42 unit tests passed; signal cache of 2,848 recordings built; 2-epoch smoke run of both models passed (output deleted).

---

## Checklist before submitting

1. **Commit and push** the code (EEGformer's SeizeIT2 channel set, the channel-pair-matched pool, the run script); pull on the workstation.
2. **SeizeIT2 on the workstation:** about 118 GB; if missing, `~/venvs/eegcv/bin/python scripts/download_data.py seizeit2` (resumable). The preflight stops if the 125 subjects are not all there.
3. **Preflight:** `bash scripts/run_seizeit2_ws.sh preflight`. Fill the brackets from `PREFLIGHT.md`. If anything fails, stop.
4. **Seeds: 0-4** (decided 2026-11-28, matching updates 2 and 8). If the preflight estimate is well over a week, tell Aryal before starting; it does not change the seeds.
5. **Submit** this update on OSF, citing the commit the preflight ran on.
6. **Start:** `SEEDS="0 1 2 3 4" bash scripts/run_seizeit2_ws.sh run --registered`. Do not open any SeizeIT2 output before the run and its analyses finish (`DONE` in `runs/stage5_seizeit2_eegformer`).
