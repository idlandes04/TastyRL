STAGE 0g (no training; start now)

a. Truncation census, CPU only. For each constraint type in Stage 0d, take DPO's saved full responses and score them with Ai2's checker as written, then again after truncating each response to its first 50% of words, its first 25% of words, and its final sentence alone. Report pass rate by type for each of the four versions, beside DPO's and RLVR1's mean words and no-work share for that type.

b. Mixed-group shares, CPU only. From saved Stage 0f DPO samples under the ordinary word limit at N = 20, 39, 60: the share of questions whose eight samples are not all equal on "within the limit", and on "within the limit and correct".

c. 13B chain, inference only. OLMo-2-1124-13B-DPO, -13B-Instruct-RLVR1, -13B-Instruct-RLVR2, -13B-Instruct. One precision for all four; state it. First rerun 1B DPO and 1B RLVR1 at that same precision, uncapped and with the ordinary limit at 1.0m, 200 questions, to confirm the 1B result survives it. Then for each 13B checkpoint: 200 of the Stage 0 common questions, 8 samples, per-item m from 13B-RLVR1's own uncapped samples. Conditions: uncapped; ordinary limit at N = 20, N = 100, 1.0m, 2m; the Stage 0e "up to N, as needed" wording at 1.0m. Report accuracy, CON, JOINT, mean words, words/N, no-work share, natural joint, and uncapped GSM8K accuracy beside Ai2's published figure. If projected time exceeds 8 GPU-hours, use 100 questions and say so.

d. If disk and time allow: OLMo-2-0325-32B-DPO and -32B-Instruct at 4-bit, same conditions as c.
