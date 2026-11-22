# OLMES MATH scoring

Table A uses the pinned harness primary metric, exact_match. OLMES also emitted exact_match_flex on each of the same responses. Its additional answer extraction and equivalence checks are in oe_eval/tasks/oe_eval_tasks/minerva_math.py, lines 204–225 and 267–276.

| Checkpoint | exact_match [95% CI], n | exact_match_flex [95% CI], n |
|---|---:|---:|
| DPO-released | 0.048 [0.035, 0.061], 1000 | 0.170 [0.148, 0.194], 1000 |
| RLVR1-released | 0.014 [0.007, 0.021], 1000 | 0.195 [0.170, 0.220], 1000 |
| Instruct-released | 0.011 [0.005, 0.018], 1000 | 0.227 [0.201, 0.253], 1000 |

With the pinned Minerva configuration, the primary extractor looks for the literal opening “Final Answer: The final answer is”. The native flexible scorer also tries a boxed answer and additional answer-equivalence tests. The following counts describe the saved completions that only the flexible scorer accepted. The presence of a box is a text observation. See lm-eval 0.4.3, lm_eval/tasks/minerva_math/utils.py lines 67–73 and 187–198.

| Checkpoint | Flexible only | Contains a LaTeX box | Contains the primary opening |
|---|---:|---:|---:|
| DPO-released | 122 | 108 | 0 |
| RLVR1-released | 181 | 173 | 0 |
| Instruct-released | 216 | 213 | 1 |
