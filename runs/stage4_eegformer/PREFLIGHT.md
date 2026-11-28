# EEGformer preflight (update 8), 2026-11-25T15:00:47Z

No result was produced or inspected: the repeatability runs are compared array by array and deleted.

## Environment

- commit: 9ab65fb9a97f1ac1e11fdc59f29d9579fefcdd79
- Ubuntu 26.04.1 LTS
- NVIDIA driver 595.99.02; GPUs: NVIDIA GeForce RTX 4090, 24564 MiB;NVIDIA GeForce RTX 4090, 24564 MiB
- CPU: AMD Ryzen Threadripper PRO 5955WX 16-Cores, 32 threads; RAM 123 GB
- Python 3.12.15, torch 2.14.1+cu132 (CUDA 13.2, cuDNN 92400), onnxruntime 1.31.0; CUDA available: True

## Checks

- unit tests: PASS (41 passed in 299.13s (0:04:59))
- fidelity check A (architecture): PASS (runs/stage4_eegformer/fidelity_check_a.md)
- smoke run, 2 epochs on real data (main design and check C, chb02 fold 0, both phases): PASS
- repeatability (chb02 pre-training + fold 0 seed 0, GPU 0 vs GPU 1, all saved arrays): PASS (compared 2 files: identical)

## Time per job (one job per GPU; the run uses 2 per GPU)

- pre-training (chb02's pool): 549 s and 546 s
- fold job (chb02 fold 0): 504 s and 503 s
- rough estimate, ignoring slowdown from sharing a GPU: main run (120 pre-training + 690 fold jobs) about 29 h; check C (24 smaller pre-trainings + 120 fold jobs) a few hours
