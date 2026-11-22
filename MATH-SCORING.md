# OLMES MATH scoring

Table A uses the pinned harness primary metric, exact_match. OLMES also emitted exact_match_flex on each of the same responses. Its additional answer extraction and equivalence checks are in oe_eval/tasks/oe_eval_tasks/minerva_math.py, lines 204–225 and 267–276.

| Checkpoint | exact_match [95% CI], n | exact_match_flex [95% CI], n |
|---|---:|---:|
| DPO-released | 0.048 [0.035, 0.061], 1000 | 0.170 [0.148, 0.194], 1000 |
| RLVR1-released | 0.014 [0.007, 0.021], 1000 | 0.195 [0.170, 0.220], 1000 |
