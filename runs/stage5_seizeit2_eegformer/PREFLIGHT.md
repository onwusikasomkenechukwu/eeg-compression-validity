# SeizeIT2 preflight (update 9), 2026-11-28T22:03:21Z

No result was produced or inspected: the repeatability runs are compared array by array and deleted.

## Environment

- commit: 74ea240f435f873e0af5c6abe94a5478d14e667c
- Ubuntu 26.04.1 LTS
- NVIDIA driver 595.99.02; GPUs: NVIDIA GeForce RTX 4090, 24564 MiB;NVIDIA GeForce RTX 4090, 24564 MiB
- CPU: AMD Ryzen Threadripper PRO 5955WX 16-Cores, 32 threads; RAM 123 GB; free disk for the cache 1.3T
- Python 3.12.15, torch 2.14.1+cu132 (CUDA 13.2, cuDNN 92400), onnxruntime 1.31.0

## Checks

- unit tests: PASS (42 passed in 306.74s (0:05:06))
- two-channel models: EEGformer 50,274 parameters (50,594 with 4 channels; only the first convolution changes); EpiDeNet 9,470
- design: 53 subjects with at least 3 seizure recordings, 296 folds, 5005 test hours per seed
- smoke run, 2 epochs on real data (sub-001 fold 0, EEGformer both phases and EpiDeNet): PASS
- repeatability (eegformer, sub-001 pre-training if any + fold 0 seed 0, GPU 0 vs GPU 1, all saved arrays): PASS (compared 2 files: identical)
- repeatability (epidenet, sub-001 pre-training if any + fold 0 seed 0, GPU 0 vs GPU 1, all saved arrays): PASS (compared 1 files: identical)

## Time per job (one job per GPU; the run uses 2 per GPU)

- EEGformer pre-training (sub-001's pool: 211 268690 records/windows): 1938 s; EEGformer fold job (sub-001 fold 0, 49.71 h tested): 1535 s; EpiDeNet fold job: 105 s
- rough estimate with 3 seeds, ignoring slowdown from sharing a GPU: EEGformer 54 h, EpiDeNet 2 h, total 56 h (2.3 days) before the rescore
- rough estimate with 5 seeds, ignoring slowdown from sharing a GPU: EEGformer 89 h, EpiDeNet 4 h, total 93 h (3.9 days) before the rescore
