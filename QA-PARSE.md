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
