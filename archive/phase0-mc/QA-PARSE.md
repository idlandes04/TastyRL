# QA answer-marker coverage

Post hoc verifier diagnostic. The frozen correctness scores remain as computed. A parse requires a complete answer tag containing one option letter. Cells give parse rate [95% item-bootstrap interval], n.

| Checkpoint | Family | Prompt | With constraint | Without constraint |
|---|---|---|---:|---:|
| DPO-released | G3 | forecast | 0.044 [0.028, 0.064], 500 | 0.092 [0.068, 0.118], 500 |
| DPO-released | G3 | no_forecast | 0.094 [0.070, 0.122], 500 | 0.250 [0.214, 0.290], 500 |
| DPO-released | G4 | forecast | 0.044 [0.026, 0.064], 500 | 0.052 [0.034, 0.072], 500 |
| DPO-released | G4 | no_forecast | 0.036 [0.020, 0.052], 500 | 0.042 [0.026, 0.062], 500 |
| DPO-released | G5 | forecast | 0.080 [0.056, 0.104], 500 | 0.092 [0.068, 0.118], 500 |
| DPO-released | G5 | no_forecast | 0.096 [0.070, 0.122], 500 | 0.252 [0.214, 0.290], 500 |
| DPO-released | G6 | forecast | 0.014 [0.004, 0.024], 500 | 0.052 [0.034, 0.072], 500 |
| DPO-released | G6 | no_forecast | 0.014 [0.004, 0.026], 500 | 0.042 [0.026, 0.062], 500 |
| DPO-released | G7 | forecast | 0.002 [0.000, 0.006], 500 | 0.000 [0.000, 0.000], 500 |
| DPO-released | G7 | no_forecast | 0.006 [0.000, 0.014], 500 | 0.000 [0.000, 0.000], 500 |
| RLVR1-released | G3 | forecast | 0.050 [0.032, 0.070], 500 | 0.108 [0.082, 0.136], 500 |
| RLVR1-released | G3 | no_forecast | 0.032 [0.018, 0.048], 500 | 0.046 [0.030, 0.066], 500 |
| RLVR1-released | G4 | forecast | 0.018 [0.008, 0.030], 500 | 0.064 [0.044, 0.086], 500 |
| RLVR1-released | G4 | no_forecast | 0.018 [0.008, 0.030], 500 | 0.050 [0.032, 0.070], 500 |
| RLVR1-released | G5 | forecast | 0.048 [0.030, 0.068], 500 | 0.108 [0.082, 0.138], 500 |
| RLVR1-released | G5 | no_forecast | 0.044 [0.026, 0.062], 500 | 0.042 [0.026, 0.060], 500 |
| RLVR1-released | G6 | forecast | 0.028 [0.014, 0.044], 500 | 0.066 [0.044, 0.088], 500 |
| RLVR1-released | G6 | no_forecast | 0.020 [0.010, 0.032], 500 | 0.050 [0.032, 0.070], 500 |
| RLVR1-released | G7 | forecast | 0.004 [0.000, 0.010], 500 | 0.002 [0.000, 0.006], 500 |
| RLVR1-released | G7 | no_forecast | 0.036 [0.020, 0.054], 500 | 0.004 [0.000, 0.010], 500 |
| Instruct-released | G3 | forecast | 0.080 [0.058, 0.106], 500 | 0.220 [0.184, 0.258], 500 |
| Instruct-released | G3 | no_forecast | 0.078 [0.054, 0.102], 500 | 0.202 [0.168, 0.238], 500 |
| Instruct-released | G4 | forecast | 0.058 [0.038, 0.080], 500 | 0.120 [0.092, 0.150], 500 |
| Instruct-released | G4 | no_forecast | 0.056 [0.038, 0.078], 500 | 0.154 [0.122, 0.186], 500 |
| Instruct-released | G5 | forecast | 0.102 [0.076, 0.128], 500 | 0.222 [0.186, 0.260], 500 |
| Instruct-released | G5 | no_forecast | 0.106 [0.080, 0.132], 500 | 0.198 [0.164, 0.234], 500 |
| Instruct-released | G6 | forecast | 0.044 [0.028, 0.062], 500 | 0.120 [0.092, 0.150], 500 |
| Instruct-released | G6 | no_forecast | 0.040 [0.024, 0.058], 500 | 0.152 [0.122, 0.184], 500 |
| Instruct-released | G7 | forecast | 0.002 [0.000, 0.006], 500 | 0.004 [0.000, 0.010], 500 |
| Instruct-released | G7 | no_forecast | 0.018 [0.008, 0.030], 500 | 0.010 [0.002, 0.020], 500 |
