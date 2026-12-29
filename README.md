# EEG Compression Validity

**If you shrink a seizure detector to fit on a wearable, does it still raise the alarm in time?**

A wearable seizure detector runs on a tiny chip, so its neural network has to be compressed, usually by rounding its 32-bit weights to 8-bit integers (INT8). The usual check afterwards scores short windows of EEG one at a time. That tells you whether the model still recognises a seizure; it doesn't tell you when the alarm goes off, or how many false alarms a patient lives with.

This project measures that directly. Each detector is compared with compressed copies of itself, and the question is simple: at the same false-alarm rate, how much later does the compressed one alarm? We call that delay *excess latency*. The main test was pre-registered on OSF before it was run.

**What we found**

- **Hospital scalp EEG (CHB-MIT, 24 patients): no delay.** In the confirmatory test, INT8 changed alarm time by -0.13 s (95% CI -0.30 to 0.00).
- **Wearable behind-the-ear EEG (SeizeIT2, 53 people): real harm.** INT8 made both detectors we tested worse. EpiDeNet's alarms came 35 s later at the same false-alarm rate (95% CI 4.65 s to unbounded); EEGformer often couldn't match its original false-alarm rate at all.
- **There is a fix.** Training the network with 8-bit rounding in the loop (quantization-aware training) kept the delay under 2 s on the wearable data.
- **4-bit was too far.** Simulated 4-bit weights delayed or lost alarms on both datasets.

So a detector that survives compression on hospital recordings may not survive it on the wearable it was compressed for. Test it on data from the device it will run on.

Not every check passed. Several attempts to reproduce published false-alarm rates failed, and the tests that depended on them are labelled exploratory. The table below lists all of it.

## Detailed status (2026-12-05)

Pre-registered on OSF (2026-10-25, code at `3a9b77d`), with nine updates: update 1 (2026-11-10, `0bafefa`) after the FP32 sanity gate failed; update 2 (2026-11-10, `819d4ad`) moving the confirmatory test to Ahlawat's model; update 3 (2026-11-17, `58d8708`) restarting that run on a GPU workstation; update 4 (2026-11-17) recording the workstation details; update 5 (2026-11-19) adding a repeatability check of jobs run under GPU memory pressure; update 6 (2026-11-23, `3ff0469`) registering a replication on Siena; update 7 (2026-11-24) applying the memory-pressure check to the Siena jobs; update 8 (2026-11-27, `9ab65fb`) registering a second test of H1 with a second detector family, EEGformer; update 9 (2026-11-28, `74ea240`) registering a replication on SeizeIT2, wearable behind-the-ear EEG, with EEGformer and EpiDeNet. Registered text: `prereg/OSF_FORM.md`, `prereg/OSF_UPDATE_FORM.md`, `prereg/OSF_UPDATE_AHLAWAT.md`, `prereg/OSF_UPDATE_WORKSTATION.md`, `prereg/OSF_UPDATE_4.md`, `prereg/OSF_UPDATE_5.md`, `prereg/OSF_UPDATE_6.md`, `prereg/OSF_UPDATE_7.md`, `prereg/OSF_UPDATE_8.md`, `prereg/OSF_UPDATE_9.md`.

| Step | Result | Where |
|---|---|---|
| Stage 0: EpiDeNet, CHB-MIT, 3 seeds, 414 models | INT8 excess latency +0.22 s (no shift); simulated 4-bit +20.7 s. **Exploratory** (update 1) | `runs/stage0/RESULT.md` |
| Registered FP32 sanity gate | **Failed**: detection 92.6% (pass), voted window FP/h 5.83 (needs 1.12-4.48) | `runs/stage0/sanity_gate.md`, `GATE_INVESTIGATION.md` |
| Protocol-matched reimplementation check (update 1) | **Failed**: detection 95.1% (pass), voted window FP/h 15.56 | `runs/gate_check/sanity_gate.md` |
| Table I recheck | Code matches every layer; MACs 0.005% apart. Under the registered rule, Ahlawat's model becomes primary | `runs/gate_check/TABLE_I_RECHECK.md` |
| Recall at false-alarm caps (exploratory) | INT8 unchanged vs FP32 at 0.5, 1 and 2 per 24 h; 4-bit loses sensitivity | `runs/stage0/caps.md` |
| Unweighted-loss rerun of the check (exploratory) | Also fails: detection 92.6%, voted window FP/h 12.18 | `runs/gate_check_unweighted/` |
| W4A8 and FP16 from Stage 0 weights (exploratory) | W4A8 +0.50 s, FP16 0.00 s; no sensitivity change at any cap | `runs/stage0_bitwidths/` |
| Confirmatory test: Ahlawat's model, 24 patients x 5 seeds, 690 models (updates 2-5) | Fidelity check passed (87/120 patient-seeds). **H1 not supported**: INT8 excess latency -0.13 s (95% CI -0.30 to 0.00); 4-bit +16.17 s; INT8 unchanged at every cap. 18 jobs rerun under update 5: all identical | `runs/stage1_ahlawat_ws/` |
| W4A8 and FP16 of the confirmatory models (exploratory) | W4A8 0.00 s, FP16 0.00 s; no sensitivity change at any cap | `runs/stage1_ahlawat_ws_bitwidths/` |
| Siena replication, patient-specific arm: 8 patients x 5 seeds, 160 models (update 6) | **Fidelity check failed** (12/40 patient-seeds, 27 needed), so exploratory. INT8 +5.50 s inside a wide FP32 seed band (-42.2 to 42.0 s); 4-bit censored in 25/40; INT8 paired sensitivity change 0.000 at 0.5 and 1 per 24 h, -0.10 at 2. 1 job rerun under update 7: identical | `runs/stage2_siena/` |
| Siena, cross-patient arm: leave one of 14 patients out, 70 models (update 6) | **Fidelity check failed** (34/70, 47 needed), so exploratory. INT8 never reaches FP32's false-alarm rate in 28/70 (10 of 14 patients), so its pooled value is undefined; INT8 paired sensitivity change 0.000 at every cap. 5 jobs rerun under update 7: identical | `runs/stage2_siena_cross/` |
| W4A8 and FP16 of the Siena patient-specific models (exploratory) | W4A8 +0.55 s, FP16 0.00 s | `runs/stage2_siena_bitwidths/` |
| EEGformer protocol-matched check (fidelity check C, update 8): chb01-chb08, the paper's protocol, 3 seeds | **Failed**: 44/44 seizures detected (pass), 22.65 false-positive events/h (needs 0.075-0.30; published 0.15) | `runs/eegformer_check/fidelity_check_c.md` |
| EEGformer, second test of H1: 24 patients x 5 seeds, 690 models after 120 pre-trainings (update 8) | Checks A (architecture) and B (106/120, 80 needed) passed, C failed, so **exploratory**. INT8 +0.25 s (95% CI -0.18 to 1.00) inside the FP32 seed band (-5.26 to 9.39 s); mixed-model mean 1.43 s (0.38 to 2.47); 4-bit censored in 95/120; INT8 unchanged at every cap. No failed jobs, no GPU memory warnings | `runs/stage4_eegformer/` |
| W4A8 and FP16 of the EEGformer models (exploratory) | W4A8 0.00 s, FP16 0.00 s; no sensitivity change at any cap | `runs/stage4_eegformer_bitwidths/` |
| EEGformer check C rerun with unweighted cross-entropy (post hoc) | Still fails: 9.18 false-positive events/h at threshold 0.5 (detection 0.992); the curve reaches the published region at threshold 0.995 (0.795, 0.28/h) | `runs/eegformer_check_unweighted/`, `runs/eegformer_check/diagnosis.md` |
| SeizeIT2, EEGformer: 53 subjects x 5 seeds, 1,480 models after 265 pre-trainings (update 9) | Operating-point check **passed** (209/265, 177 needed), so **confirmatory**. **H1 supported**: pooled INT8 excess latency censored (INT8 never reaches FP32's false-alarm rate in 96 of 141 defined patient-seeds; 23 of 32 subjects), above the seed band (-14.2 to 16.5 s); mixed model 6.15 s (0.77 to 11.53). QAT-8 0.49 s, sim8 27.93 s, sim6 and sim4 censored. Recall at 2 FA/24 h -0.17. 10 GPU memory warnings during pre-training; the rerun check registered in update 9 was not carried out (disclosed) | `runs/stage5_seizeit2_eegformer/` |
| SeizeIT2, EpiDeNet: 53 subjects x 5 seeds, 1,480 models (update 9) | Operating-point check **passed** (193/265), so **confirmatory**. **H1 supported**: INT8 +35.49 s (95% CI 4.65 to unbounded), above the seed band (-23.1 to 24.8 s); mixed model 8.67 s (2.83 to 14.51). QAT-8 1.59 s, sim8 14.00 s, sim6 and sim4 censored. No change in recall at the caps | `runs/stage5_seizeit2_epidenet/` |
| W4A8 and FP16 of the SeizeIT2 models (exploratory) | W4A8 +18.85 s (EEGformer), +16.81 s (EpiDeNet); FP16 0.00 s | `runs/stage5_seizeit2_*_bitwidths/` |

The laptop's partial CPU run of the confirmatory test (236 jobs, stopped under update 3) is set aside in `runs/stage1_ahlawat/`, not part of any result.

All compute for the paper is finished (the workstation is unavailable until January 2027). Draft paper text on the deviations: `paper/deviations_and_failed_gate.md`. Post-hoc analyses: `paper/posthoc/`. Literature audit: `audit/AUDIT.md`.

## Layout

| Path | What |
|---|---|
| `src/records.py` | Shared: 256 Hz, causal 0.5-40 Hz filter and decimation, versioned float16 cache (memory-mapped), window labels, patient-specific and cross-patient fold designs |
| `src/chbmit.py` | CHB-MIT: temporal-4 and Ahlawat's 18 bipolar channels; patient groups (chb01 + chb21) |
| `src/siena.py` | Siena: temporal-4 bipolar channels derived from referential T3/T4/T5/T6, 512 -> 256 Hz; validated seizure-list parser with documented corrections |
| `src/seizeit2.py` | SeizeIT2 (BIDS): the subject's main two-channel behind-the-ear montage; seizures from `*_events.tsv` |
| `src/epidenet.py` | EpiDeNet from its Table I (checked against the paper's MAC count; channel pooling adapts below 4 channels) |
| `src/models.py` | Model specs: EpiDeNet (Stage 0), Ahlawat's 1D CNN (primary from update 2) and EEGformer (update 8) with their windows, rates and training settings |
| `src/eegformer.py` | EEGformer from its Table I (50,594 parameters); attention products as quantizable `MatMul` modules |
| `src/quantize.py` | ONNX Runtime static INT8 (primary), simulated 8/6/4-bit (dose-response), quantization-aware 8-bit training; W4A8 and simulated FP16 (exploratory) |
| `src/pipeline.py` | One fold, any dataset / model / arm: train FP32, quantize, threshold, smooth, score with SzCORE, latency; EEGformer pre-training and its protocol-matched check |
| `src/scoring.py` | SzCORE event scoring and the plan's latency metric |
| `src/frontier.py` | Patient frontiers, interpolated excess latency (primary endpoint), seed null, pooled endpoint |
| `src/stats.py` | Patient bootstrap, mixed-effects model, concentration, H3 dwell time and error autocorrelation |
| `src/devices.py` | cpu / cuda / dml / auto device selection |
| `scripts/download_data.py` | Resumable dataset download (CHB-MIT, Siena, SeizeIT2) |
| `scripts/run_patient.py` | Runs (fold, seed) jobs for any `--dataset`, `--model`, `--arm`; parallel, resumable, safe to run several at once |
| `scripts/analyze_frontier.py` | Summary tables, frontier plots, gate checks, the Stage 0 kill rule |
| `scripts/analyze_stats.py` | Stage 1 statistics: bootstrap intervals, mixed model, concentration, H3, FP/h ratio per patient; `--caps` recall at false-alarm caps; `--excess-only` |
| `scripts/sanity_gate.py` | The registered FP32 sanity gate and the protocol-matched reimplementation check (`--protocol`, `--loss`) |
| `scripts/rescore_bitwidths.py` | Exploratory: W4A8 and FP16 versions of finished models, from their saved weights |
| `scripts/check_epidenet.py`, `scripts/check_ahlawat.py` | Implementation checks: EpiDeNet's MAC count; Ahlawat's model against the EEGCNN class in his code |
| `scripts/check_eegformer.py`, `scripts/eegformer_gate.py` | EEGformer fidelity checks A (architecture, INT8 operator coverage) and C (protocol-matched) |
| `scripts/run_eegformer_ws.sh` | The whole EEGformer run on the workstation: `preflight`, `run --registered`, `status` |
| `scripts/run_seizeit2_ws.sh` | Workstation: post-hoc check C diagnosis (`diagnose`), and the SeizeIT2 replication of update 9 (`preflight`, `run --registered`, `status`) |
| `scripts/posthoc_mlhc.py`, `scripts/eegformer_check_diagnosis.py` | Post-hoc, exploratory analyses for the paper (`paper/posthoc/`) and the threshold sweep of EEGformer's check C |
| `tests/test_core.py` | Correctness tests (scoring, alarm timing, folds, BN folding, quantization, QAT, endpoint, statistics, dataset counts) |
| `runs/` | Outputs per run (see Status above); `pilot_chb01_v1/GATE.md` is the pipeline-gate report from the chb01 pilot |

Every implementation choice the plan or EpiDeNet leaves open is listed in the docstring at the top of the module that makes it.

## Setup

Python 3.12. Versions in `requirements.txt` are the tested ones.

**Linux workstation, cluster, or WSL2** (CPU, or NVIDIA with a CUDA build of torch):

```bash
bash scripts/setup_wsl.sh            # builds ~/venvs/eegcv and runs the tests
source ~/venvs/eegcv/bin/activate
```

For NVIDIA, set `TORCH_INDEX` to the CUDA wheel index pytorch.org lists for your driver before running the script.

**Windows with an AMD/Intel GPU (DirectML)**, used on the laptop:

```bash
uv venv --python 3.12 .venv-dml
uv pip install --python .venv-dml/Scripts/python.exe torch-directml==0.2.5.dev240914 -r requirements.txt
.venv-dml/Scripts/python.exe -m pytest tests -q
```

`torch-directml` pins torch 2.4.1; the tests pass on it.

**Data:** `python scripts/download_data.py chbmit` (also `siena`, `seizeit2`). Datasets land in `data/`. Re-running resumes.

## Running

```bash
python -m pytest tests -q                                            # always first on a new machine
python scripts/run_patient.py --patients all --seeds 0 1 2 --workers 2 --threads 4    # Stage 0, pinned
python scripts/analyze_frontier.py --runs runs/stage0
python scripts/analyze_stats.py --runs runs/stage0
```

Later stages use the same runner (see its docstring for more):

```bash
python scripts/run_patient.py --patients all --seeds 0 1 2 3 4 --out runs/stage1                 # 5 seeds
python scripts/run_patient.py --model ahlawat --patients all --seeds 0 1 2 --workers 0 --gpu-workers 2 --gpu-device cuda --out runs/stage1_ahlawat_ws  # confirmatory (update 3): one runner per GPU, then --seeds 3 4
python scripts/run_patient.py --arm cross --out runs/stage1_cross                                # leave one group out
python scripts/run_patient.py --dataset siena --patients all --out runs/stage2_siena             # replication
python scripts/run_patient.py --dataset seizeit2 --patients all --out runs/stage3_seizeit2       # wearable
```

Reimplementation check and exploratory follow-ups (prereg/FIDELITY_UPDATE.md):

```bash
python scripts/run_patient.py --protocol epidenet --patients all --seeds 0 1 2                  # -> runs/gate_check
python scripts/sanity_gate.py --protocol epidenet
python scripts/run_patient.py --protocol epidenet --loss unweighted --patients all --seeds 0 1 2  # exploratory
python scripts/sanity_gate.py --protocol epidenet --loss unweighted
python scripts/rescore_bitwidths.py                                                              # -> runs/stage0_bitwidths
python scripts/analyze_stats.py --runs runs/stage0_bitwidths --models int8 sim6 sim4 w4a8 fp16 --excess-only
python scripts/analyze_stats.py --runs runs/stage0_bitwidths --models int8 sim6 sim4 w4a8 fp16 --caps 0.5 1 2
```

Patients with fewer than 3 usable seizure records are skipped with a message (the fold design needs a test, a validation and a training fold).

- **Threads are pinned at 4 per job** (the default) for Stage 0 and the chb01 pilot: the thread count changes results slightly (see Reproducibility), so never mix values within a run.
- **Workers.** This model is tiny, so throughput comes from running jobs in parallel: `--workers` x 4 threads should not exceed the CPU threads available (8 under the laptop's WSL2 setup, hence 2 workers). Each GPU worker (`--gpu-workers`, exploratory runs only) trains on the GPU and does quantization and scoring on the CPU.
- **Memory.** A job holds its patient's cached signals (about 0.3 GB per 40 h of recording) plus one record's evaluation windows at a time. The longest patient, chb04 (156 h), needs about 1.2 GB of signal; budget about 2 GB per worker with Python and torch overhead. Most patients need well under 1 GB.
- **Cache.** `--cache` (default `~/eegcv_cache/chbmit`) should be on a local disk. Under WSL, keep it in the Linux filesystem: reading from `/mnt/c` is slow.
- **Several runners / machines.** Jobs are claimed with `<job>.claim` files, so CPU and GPU runners, or several machines sharing `--out`, never duplicate work. After a crash, restart once with `--clear-claims` (only when no other runner is active).
- **Outputs per job:** `fold<k>_seed<s>.json` (summary, frontier rows, thresholds, timing, software and hardware), `.npz` (raw validation and test scores of every model; the trained FP32 weights and normalization, which `pipeline.load_fp32` turns back into the model; the QAT weights and activation ranges), `.log`.
- **Models per job:** FP32; post-training ONNX INT8 (primary); simulated 8/6/4-bit (dose-response and INT8 cross-check); quantization-aware 8-bit fine-tuned from the FP32 model (`qat8`, read against the seed band only).

## Reproducibility

- **The CPU thread count is part of the environment.** Floating-point addition is not associative, and different `--threads` values split each sum differently, so training drifts to a slightly different model (chb01 fold 0: 4 vs 8 threads gave score correlation 0.995, like a small seed change). Stage 0 and the pilot use 4; each job records it (`environment.cpu_threads`).
- **Confirmatory environment (Stage 0):** WSL2 Ubuntu, Python 3.12, torch 2.14.1 CPU build, packages as in `requirements.txt`, 4 threads per job, CPU only.
- **Confirmatory environment (Ahlawat, update 3):** Ubuntu 26.04.1, Python 3.12.15, torch 2.14.1+cu132 (cuDNN 9.24.0, driver 595.99.02), 2 x RTX 4090; training and QAT on the GPU, quantization and scoring on the CPU with 4 threads per job; 2 jobs per GPU.
- **Runners sharing a cache:** since the cache-write fix after the Ahlawat run, concurrent runners may build the same cache at once. The confirmatory run predates the fix and started its second runner only after the first had built the cache.
- A job is deterministic on a given device, software stack and thread count: re-running it reproduces every number exactly (checked on Linux CPU with torch 2.14.1 and on DirectML with torch 2.4.1; and on CUDA with torch 2.14.1+cu132 and deterministic cuDNN: the update 3 and update 5 repeatability checks, 19 jobs in all, were bit-identical).
- **Different devices or torch versions train slightly different models**, much like a different seed (on one chb01 fold: identical alarm counts and latencies, window AUROC 0.979 on CPU vs 0.995 on DirectML). The primary comparison is paired inside each job, so it is unaffected; each job records its device and versions, so the seed null can be restricted to same-device pairs as a sensitivity check. The confirmatory Stage 0 run therefore uses the single pinned environment above.
- The ONNX export uses the TorchScript exporter (`dynamo=False`), which newer torch releases deprecate; keep torch pinned.

## Dataset notes

- CHB-MIT: 686 records, 141 of them with seizures, 198 seizures. Three chb12 records (13 seizures) use another montage without the four temporal channels, leaving 683 usable records, 138 seizure records (so 138 patient-specific folds) and 185 seizures. chb17's records are named `chb17a_*`, `chb17b_*`, `chb17c_*`.
- Seizure times come from the summary files. They agree with the `.seizures` annotation files except for chb24_21 (summary onset 2804 s, annotation 2404 s). `RECORDS-WITH-SEIZURES` wrongly lists chb07_18 instead of chb07_19; the pipeline does not use that list.
- chb21 is the same subject as chb01, recorded 1.5 years later (PhysioNet's description; `SUBJECT-INFO` lists F, 11 and F, 13): the cross-patient (leave-one-patient-out) arm must keep them on the same side of every split.
- Onsets and offsets are annotated in whole seconds.
- Cross-patient arm: 23 groups (chb01 + chb21 together), 683 records, 185 seizures. A job trains on about 100,000 windows (about 27 times a patient-specific job), so this arm is cluster-sized.
- Siena: 14 patients, 41 records, 47 seizures (all parsed; two corrections in `src/siena.py`: PN01's list names a file "PN01.edf", and PN00-3's listed seizure end 19.29.29 falls after the recording and is read as 18.29.29). Every record contains a seizure, and only 8 patients have 3+ records (37 seizures), so only they fit the record-wise fold design.
- SeizeIT2: 125 subjects, 2,850 recordings, 11,626 h, 883 seizures, two behind-the-ear channels whose pair varies by recording; each subject uses its main pair. 53 subjects have 3+ seizure records in it (734 seizures).
