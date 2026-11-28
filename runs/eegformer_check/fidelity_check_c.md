# EEGformer fidelity check C (protocol-matched, chb01-chb08; registered in update 8)

| seed | test records | seizures detected | detection rate | event FP/h | median record FP/h | segment sensitivity | mean latency (s) | hours |
|---|---|---|---|---|---|---|---|---|
| 0 | 40 | 44/44 | 1.000 | 22.965 | 2.124 | 0.934 | 5.5 | 71 |
| 1 | 40 | 44/44 | 1.000 | 23.679 | 3.874 | 0.938 | 5.4 | 71 |
| 2 | 40 | 44/44 | 1.000 | 21.301 | 3.375 | 0.932 | 5.3 | 71 |

Mean over seeds: detection 1.000 (pass if >= 0.455): **PASS**; event FP/h 22.648 (pass if within [0.075, 0.30]): **FAIL**.

Check C: **FAIL**. Published (Table IV): 32/44 detected (0.727), 0.15 FP/h, median 0 FP/h, segment sensitivity 0.655, latency 15.2 s.
