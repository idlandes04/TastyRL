STAGE 0h, REVISED (replaces the earlier Stage 0h; inference only; run before the pilot)

32B-DPO and 32B-Instruct, same NF4 setup as Stage 0g, 8 draws per condition, new-token ceiling 1,024 in every condition. State the ceiling Stage 0g used.

Scoring: the number following "So the answer is". Report the share of answers containing that marker and agreement with the last-number rule.

a. MATH test split, problems whose gold answer is a single integer. Sizing run first: 50 problems at each of levels 3, 4, 5, uncapped, both checkpoints. Use the hardest level at which both score at least 40%; if none, level 3. Then 300 problems at that level in hash order (all of them if fewer exist). Per-item m = median words of 32B-Instruct's own uncapped draws. Conditions: uncapped; "Answer in at most N words" at 1.0m, 0.75m, 0.5m; the "up to N, as needed" wording at 1.0m.

b. GSM8K test split, 300 questions in hash order. Per-item m from 32B-Instruct's own uncapped draws on these questions. Conditions: uncapped; "Answer in at most N words" at 1.0m, 0.5m, N = 30, N = 40.

Report per condition and checkpoint: accuracy, CON, JOINT, natural JOINT, mean words, words/N, no-work share. Also, per limited condition: limited minus uncapped accuracy on the same questions for each checkpoint, and the difference of that quantity between checkpoints (Instruct minus DPO), each with a question-bootstrap interval. If projected time exceeds 10 GPU-hours, cut both sets to 200 and say so.
