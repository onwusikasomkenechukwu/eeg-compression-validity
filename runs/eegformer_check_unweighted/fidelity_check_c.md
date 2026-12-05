# EEGformer fidelity check C (protocol-matched, chb01-chb08; registered in update 8)

| seed | test records | seizures detected | detection rate | event FP/h | median record FP/h | segment sensitivity | mean latency (s) | hours |
|---|---|---|---|---|---|---|---|---|
| 0 | 40 | 44/44 | 1.000 | 7.986 | 1.000 | 0.863 | 6.2 | 71 |
| 1 | 40 | 43/44 | 0.977 | 9.203 | 1.524 | 0.878 | 5.9 | 71 |
| 2 | 40 | 44/44 | 1.000 | 10.336 | 1.000 | 0.900 | 6.2 | 71 |

Mean over seeds: detection 0.992 (pass if >= 0.455): **PASS**; event FP/h 9.175 (pass if within [0.075, 0.30]): **FAIL**.

Check C: **FAIL**. Published (Table IV): 32/44 detected (0.727), 0.15 FP/h, median 0 FP/h, segment sensitivity 0.655, latency 15.2 s.
