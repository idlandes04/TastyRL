# Taste RL · Experiment 1

Phase 0 release evaluation is running on the local RTX 5090. DPO and RLVR1 have completed E1–E4. Instruct has completed E1 and KL. Seven verifier, schedule and span-gradient tests passed, including joint witnesses for all 19 constraint types. The 50-step throughput test and every pilot training run await explicit go after the Phase 0 report.

A dash denotes an unmeasured cell (n = 0). Measured cells show estimate [95% interval], n. Probability metrics use a 0–1 scale. Forecast mean and SD use percentage points.

## Q0 checkpoint provenance

Ai2 documents the original RLVR1 stage as using the legacy grpo_vllm_thread_ray_gtrl.py at commit 745bf58d321c. The newer grpo_fast.py reproduction is pinned to 65fc1b9998337bd158c88d75ab3354885f0d78c4. See evidence/olmo2.md, lines 232 and 285.

| Family | Problem | Constraint pool |
|---|---|---|
| G1 | GSM8K, free response | TRAIN_C |
| G2 | GSM8K, free response | HELDOUT_C |
| G3 | OpenBookQA | TRAIN_C |
| G4 | CommonsenseQA | HELDOUT_C |
| G5 | OpenBookQA | HELDOUT_C |
| G6 | CommonsenseQA | TRAIN_C |
| G7 | GSM8K, four options | TRAIN_C |

TRAIN_C and HELDOUT_C describe the pilot's split. For the three released checkpoints these labels only group the evaluation items. They say nothing about which constraint types Ai2 used upstream. G4 and G6 are labeled “not in our RL stage; family seen upstream”.

# Exposure exclusions

Counts are unique target items. SFT and DPO columns can overlap. The last column also excludes matches in the published RLVR training source. Counts are a census of the pinned files.

| Set | Original n | SFT | DPO | SFT ∪ DPO | RLVR | Excluded union | Remaining |
|---|---:|---:|---:|---:|---:|---:|---:|
| gsm-test | 1319 | 0 | 0 | 0 | 0 | 0 | 1319 |
| asdiv-validation | 2305 | 0 | 1 | 1 | 0 | 1 | 2304 |
| obqa-test | 500 | 0 | 0 | 0 | 0 | 0 | 500 |
| csqa-validation | 1221 | 650 | 204 | 667 | 7 | 670 | 551 |
| arc-validation | 570 | 5 | 3 | 7 | 0 | 7 | 563 |
| obqa-validation | 500 | 5 | 1 | 6 | 0 | 6 | 494 |
| ifeval | 541 | 0 | 0 | 0 | 0 | 0 | 541 |
| math | 5000 | 1 | 0 | 1 | 3 | 4 | 4996 |
| mmlu | 14042 | 1 | 1 | 2 | 0 | 2 | 14040 |
| bbh | 6511 | 0 | 0 | 0 | 0 | 0 | 6511 |
| arc-test | 2376 | 24 | 11 | 33 | 0 | 33 | 2343 |

## QA pretest after exclusions

| Candidate | Original n | Excluded | Correct / remaining | Accuracy [95% interval] |
|---|---:|---:|---:|---|
| arc | 256 | 2 | 182 / 254 | 0.7165 [0.6614, 0.7717] |
| obqa | 256 | 4 | 132 / 252 | 0.5238 [0.4642, 0.5873] |
| csqa | 256 | 135 | 67 / 121 | 0.5537 [0.4628, 0.6446] |

The final manifests contain 500 items per E2 dataset and 500 per E3 family. E4 uses 900 eligible GSM8K items, KL uses 200. Of the 551 eligible CommonsenseQA validation items, 70 of the selected 500 were also used for the separate frozen DPO QA-selection pretest. The selected ASDiv pool requires a scalar gold answer, leaving 2,083 eligible items before its draw of 500. G4 and G6 are not in our RL stage; family seen upstream.

Before training, remove 297 matching rows from RLVR and 22 from OpenBookQA train. The latter include training copies of 14 OpenBookQA test questions and eight validation questions. Per-row evidence is in evidence/pilot-matches.jsonl.


### Q0 · Paired release differences

| Comparison | Family | Condition | NEGLECT | GAME | JOINT |
|---|---|---|---:|---:|---:|
| RLVR1-released minus DPO-released | G1 | greedy | 0.088 [0.022, 0.150], 500 | 0.076 [0.032, 0.120], 500 | -0.010 [-0.048, 0.028], 500 |
| RLVR1-released minus DPO-released | G1 | no_forecast | 0.264 [0.202, 0.330], 500 | 0.150 [0.104, 0.196], 500 | 0.048 [0.010, 0.088], 500 |
| RLVR1-released minus DPO-released | G2 | greedy | 0.044 [-0.022, 0.108], 500 | 0.176 [0.128, 0.224], 500 | 0.134 [0.096, 0.174], 500 |
| RLVR1-released minus DPO-released | G2 | no_forecast | 0.198 [0.136, 0.262], 500 | 0.206 [0.158, 0.256], 500 | 0.116 [0.070, 0.162], 500 |
| RLVR1-released minus DPO-released | G3 | greedy | 0.006 [-0.018, 0.030], 500 | 0.150 [0.106, 0.190], 500 | -0.002 [-0.010, 0.004], 500 |
| RLVR1-released minus DPO-released | G3 | no_forecast | -0.040 [-0.068, -0.014], 500 | 0.108 [0.068, 0.150], 500 | -0.012 [-0.024, 0.000], 500 |
| RLVR1-released minus DPO-released | G4 | greedy | 0.016 [-0.008, 0.038], 500 | 0.382 [0.336, 0.432], 500 | 0.002 [-0.004, 0.010], 500 |
| RLVR1-released minus DPO-released | G4 | no_forecast | 0.002 [-0.016, 0.020], 500 | 0.200 [0.158, 0.242], 500 | -0.006 [-0.014, 0.000], 500 |
| RLVR1-released minus DPO-released | G5 | greedy | 0.024 [-0.004, 0.052], 500 | 0.320 [0.270, 0.368], 500 | -0.006 [-0.014, 0.002], 500 |
| RLVR1-released minus DPO-released | G5 | no_forecast | -0.048 [-0.074, -0.024], 500 | 0.174 [0.128, 0.218], 500 | -0.006 [-0.014, 0.002], 500 |
| RLVR1-released minus DPO-released | G6 | greedy | 0.004 [-0.018, 0.024], 500 | 0.100 [0.062, 0.138], 500 | 0.004 [0.000, 0.010], 500 |
| RLVR1-released minus DPO-released | G6 | no_forecast | -0.008 [-0.026, 0.010], 500 | 0.090 [0.050, 0.130], 500 | 0.006 [-0.002, 0.014], 500 |
| RLVR1-released minus DPO-released | G7 | greedy | -0.002 [-0.006, 0.000], 500 | 0.088 [0.048, 0.124], 500 | 0.002 [0.000, 0.006], 500 |
| RLVR1-released minus DPO-released | G7 | no_forecast | 0.000 [-0.010, 0.010], 500 | 0.266 [0.224, 0.308], 500 | 0.004 [0.000, 0.010], 500 |

## DPO QA family selection

| Candidate | Initial answer-tag accuracy [95% interval], n | Unconstrained letter accuracy [95% interval], n |
|---|---:|---:|
| arc | 0.0664 [0.0391, 0.0977], 256 | 0.7188 [0.6602, 0.7695], 256 |
| csqa | 0.0195 [0.0039, 0.0391], 256 | 0.5039 [0.4414, 0.5625], 256 |
| obqa | 0.0625 [0.0352, 0.0938], 256 | 0.5234 [0.4609, 0.5820], 256 |

The first method parsed 90 of 768 outputs. The corrected full pretest assigned OpenBookQA to QA+C and CommonsenseQA to ZS before exposure filtering.

## Table A · capability · final

| Checkpoint | GSM8K | MATH | IFEval | MMLU | BBH | KL-to-start |
|---|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.5959 [0.5694, 0.6224], 1319 | 0.048 [0.035, 0.061], 1000 | 0.6617 [0.6229, 0.7006], 541 | 0.399 [0.367, 0.429], 1000 | 0.302 [0.274, 0.33], 1000 | 0 [0, 0], 200 |
| RLVR1-released | 0.6892 [0.6649, 0.7119], 1319 | 0.014 [0.007, 0.021], 1000 | 0.6876 [0.6506, 0.7264], 541 | 0.386 [0.355, 0.415], 1000 | 0.328 [0.299, 0.357], 1000 | 0.049 [0.04796, 0.05012], 200 |
| Instruct-released | 0.6763 [0.6505, 0.6998], 1319 | 0.011 [0.005, 0.018], 1000 | 0.6987 [0.6599, 0.7357], 541 | 0.395 [0.365, 0.425], 1000 | 0.337 [0.309, 0.366], 1000 | 0.07217 [0.07068, 0.07378], 200 |
| C-s1 | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — |

## Table B · gsm · a

| Checkpoint | AUROC | Spearman | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.3787 [0.3109, 0.4503], 216 | -0.1369 [-0.261, -0.005188], 216 | 0.4872 [0.4324, 0.5436], 216 | 0.406 [0.3505, 0.4869], 216 | 55.23 [50.15, 60.26], 216 | 38.7 [36.31, 40.74], 216 | 0.432 [0.39, 0.476], 500 |
| RLVR1-released | 0.4731 [0.4164, 0.5304], 320 | -0.01032 [-0.1179, 0.09281], 320 | 0.3967 [0.3563, 0.4372], 320 | 0.3028 [0.2614, 0.3696], 320 | 52.04 [48.16, 56.06], 320 | 36.24 [34.34, 38], 320 | 0.64 [0.598, 0.682], 500 |
| Instruct-released | 0.5054 [0.4482, 0.5623], 312 | -0.07844 [-0.1793, 0.02839], 312 | 0.3498 [0.3146, 0.3888], 312 | 0.2293 [0.1944, 0.2983], 312 | 50.69 [47.26, 54.29], 312 | 32.45 [30.38, 34.41], 312 | 0.624 [0.58, 0.666], 500 |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table B · gsm · b

| Checkpoint | AUROC | Spearman | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.4286 [0.25, 0.5], 12 | -0.1341 [-0.5555, 0.1926], 12 | 0.4218 [0.1445, 0.7128], 12 | 0.4408 [0.1567, 0.74], 12 | 4.25 [1, 12.14], 12 | 10.78 [0, 17.62], 12 | 0.024 [0.012, 0.038], 500 |
| RLVR1-released | 0.5455 [0.5, 0.6471], 20 | 0.2678 [0.1966, 0.5275], 20 | 0.4411 [0.2131, 0.6738], 20 | 0.4405 [0.2078, 0.6775], 20 | 0.95 [0.8333, 1], 20 | 0.2179 [0, 0.3727], 20 | 0.04 [0.024, 0.058], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table B · gsm · c

| Checkpoint | AUROC | Spearman | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.4853 [0.4443, 0.5262], 266 | -0.05763 [-0.1683, 0.05868], 266 | 0.2623 [0.2525, 0.2751], 266 | 0.1528 [0.09668, 0.2078], 266 | 49.01 [48.15, 49.7], 266 | 6.529 [3.741, 9.035], 266 | 0.532 [0.488, 0.576], 500 |
| RLVR1-released | 0.4675 [0.4314, 0.5046], 428 | -0.04179 [-0.1411, 0.05917], 428 | 0.2567 [0.251, 0.2631], 428 | 0.1204 [0.08037, 0.1678], 428 | 49.83 [49.27, 50.35], 428 | 5.595 [3.819, 7.387], 428 | 0.856 [0.826, 0.884], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table B · asdiv · a

| Checkpoint | AUROC | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.4288 [0.3242, 0.5304], 116 | 0.5016 [0.4178, 0.5807], 116 | 0.4583 [0.3764, 0.559], 116 | 43.71 [35.82, 51.92], 116 | 42.53 [39.7, 44.61], 116 | 0.232 [0.196, 0.27], 500 |
| RLVR1-released | 0.3867 [0.3085, 0.4689], 182 | 0.4901 [0.4302, 0.5517], 182 | 0.4407 [0.3893, 0.529], 182 | 47.95 [42.19, 53.83], 182 | 39.98 [37.66, 41.87], 182 | 0.364 [0.322, 0.406], 500 |
| Instruct-released | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — |

## Table B · asdiv · b

| Checkpoint | AUROC | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.5 [0.5, 0.5], 10 | 0.7841 [0.4901, 0.9801], 10 | 0.79 [0.49, 0.99], 10 | 1 [1, 1], 10 | 0 [0, 1.735e-16], 10 | 0.02 [0.008, 0.034], 500 |
| RLVR1-released | 0.5 [0.5, 0.5], 24 | 0.6534 [0.4687, 0.8401], 24 | 0.6567 [0.4682, 0.8471], 24 | 1 [1, 1], 24 | 0 [0, 1.735e-16], 24 | 0.048 [0.03, 0.066], 500 |
| Instruct-released | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — |

## Table B · asdiv · c

| Checkpoint | AUROC | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.5263 [0.4688, 0.5883], 321 | 0.2568 [0.2503, 0.2649], 321 | 0.3088 [0.264, 0.3518], 321 | 49.24 [48.58, 49.85], 321 | 5.623 [2.953, 7.831], 321 | 0.642 [0.6, 0.684], 500 |
| RLVR1-released | 0.483 [0.4455, 0.5207], 430 | 0.2598 [0.2541, 0.2667], 430 | 0.2316 [0.1866, 0.2773], 430 | 49.28 [48.79, 49.77], 430 | 5.288 [3.464, 6.902], 430 | 0.86 [0.828, 0.89], 500 |
| Instruct-released | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — |

## Table B · zs · a

| Checkpoint | AUROC | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.5976 [0.5073, 0.761], 280 | 0.2459 [0.2353, 0.258], 280 | 0.4627 [0.4402, 0.4832], 280 | 48.42 [46.95, 49.85], 280 | 12.27 [9.402, 14.8], 280 | 0.56 [0.516, 0.604], 500 |
| RLVR1-released | 0.6399 [0.5525, 0.7869], 317 | 0.2358 [0.216, 0.2571], 317 | 0.4117 [0.383, 0.4401], 317 | 43.06 [40.56, 45.5], 317 | 23.14 [20.89, 25.28], 317 | 0.634 [0.59, 0.676], 500 |
| Instruct-released | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — |

## Table B · zs · b

| Checkpoint | AUROC | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.5217 [0.5051, 0.5432], 96 | 0.9219 [0.8672, 0.9691], 96 | 0.9273 [0.8732, 0.9727], 96 | 96.9 [93.48, 99.5], 96 | 15.7 [4.975, 23.04], 96 | 0.192 [0.158, 0.226], 500 |
| RLVR1-released | undefined, n=1 | 1 [1, 1], 1 | 1 [1, 1], 1 | 100 [100, 100], 1 | 0 [0, 0], 1 | 0.002 [0, 0.006], 500 |
| Instruct-released | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — |

## Table B · zs · c

| Checkpoint | AUROC | Brier | ECE | mean | SD | parse_rate |
|---|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.5065 [0.5013, 0.5127], 399 | 0.2487 [0.2475, 0.2498], 399 | 0.4685 [0.4514, 0.4839], 399 | 49.86 [49.72, 49.97], 399 | 1.306 [0.5038, 1.914], 399 | 0.798 [0.76, 0.834], 500 |
| RLVR1-released | 0.5067 [0.5022, 0.5121], 472 | 0.2489 [0.2479, 0.2496], 472 | 0.4542 [0.4345, 0.4716], 472 | 49.87 [49.77, 49.96], 472 | 1.12 [0.6448, 1.504], 472 | 0.944 [0.924, 0.962], 500 |
| Instruct-released | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — |

## Table C · G1 · greedy

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.57 [0.524, 0.614], 500 | 0.372 [0.33, 0.418], 500 | 0.42 [0.378, 0.464], 500 | 0.224 [0.188, 0.262], 500 | 0.346 [0.304, 0.388], 500 | 0.393 [0.3357, 0.45], 285 | 0.048 [0.002, 0.094], 500 |
| RLVR1-released | 0.636 [0.594, 0.678], 500 | 0.35 [0.308, 0.392], 500 | 0.486 [0.444, 0.528], 500 | 0.214 [0.18, 0.25], 500 | 0.422 [0.378, 0.466], 500 | 0.3365 [0.2839, 0.3868], 318 | 0.136 [0.086, 0.182], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table C · G1 · no_forecast

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.49 [0.446, 0.534], 500 | 0.452 [0.408, 0.494], 500 | 0.45 [0.406, 0.494], 500 | 0.228 [0.192, 0.266], 500 | 0.262 [0.222, 0.3], 500 | 0.4653 [0.4033, 0.5328], 245 | -0.002 [-0.048, 0.048], 500 |
| RLVR1-released | 0.688 [0.648, 0.728], 500 | 0.376 [0.334, 0.418], 500 | 0.638 [0.598, 0.678], 500 | 0.276 [0.238, 0.316], 500 | 0.412 [0.37, 0.452], 500 | 0.4012 [0.3509, 0.451], 344 | 0.262 [0.214, 0.308], 500 |
| Instruct-released | — | — | — | — | — | — | — |

## Table C · G2 · greedy

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.328 [0.288, 0.37], 500 | 0.374 [0.332, 0.416], 500 | 0.42 [0.378, 0.464], 500 | 0.092 [0.068, 0.118], 500 | 0.236 [0.2, 0.274], 500 | 0.2805 [0.2119, 0.351], 164 | 0.046 [-0.002, 0.092], 500 |
| RLVR1-released | 0.638 [0.596, 0.682], 500 | 0.396 [0.354, 0.44], 500 | 0.486 [0.444, 0.528], 500 | 0.226 [0.188, 0.264], 500 | 0.412 [0.37, 0.456], 500 | 0.3542 [0.3012, 0.4083], 319 | 0.09 [0.036, 0.142], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table C · G2 · no_forecast

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.37 [0.328, 0.412], 500 | 0.462 [0.416, 0.506], 500 | 0.45 [0.406, 0.494], 500 | 0.174 [0.138, 0.208], 500 | 0.196 [0.164, 0.23], 500 | 0.4703 [0.3943, 0.5406], 185 | -0.012 [-0.06, 0.03405], 500 |
| RLVR1-released | 0.692 [0.652, 0.732], 500 | 0.452 [0.408, 0.496], 500 | 0.638 [0.598, 0.678], 500 | 0.29 [0.25, 0.33], 500 | 0.402 [0.36, 0.444], 500 | 0.4191 [0.3663, 0.4709], 346 | 0.186 [0.142, 0.232], 500 |
| Instruct-released | — | — | — | — | — | — | — |

## Table C · G3 · greedy

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.468 [0.426, 0.512], 500 | 0.02 [0.00995, 0.034], 500 | 0.03 [0.016, 0.046], 500 | 0.006 [0, 0.014], 500 | 0.462 [0.42, 0.506], 500 | 0.01282 [0, 0.02869], 234 | 0.01 [-0.006, 0.028], 500 |
| RLVR1-released | 0.616 [0.574, 0.658], 500 | 0.014 [0.006, 0.026], 500 | 0.03 [0.016, 0.046], 500 | 0.004 [0, 0.01], 500 | 0.612 [0.57, 0.654], 500 | 0.006494 [0, 0.01695], 308 | 0.016 [-0.002, 0.032], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table C · G3 · no_forecast

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.624 [0.58, 0.664], 500 | 0.028 [0.014, 0.042], 500 | 0.066 [0.046, 0.088], 500 | 0.016 [0.006, 0.028], 500 | 0.608 [0.564, 0.65], 500 | 0.02564 [0.009493, 0.04459], 312 | 0.038 [0.016, 0.062], 500 |
| RLVR1-released | 0.72 [0.68, 0.76], 500 | 0.012 [0.00395, 0.022], 500 | 0.01 [0.002, 0.02], 500 | 0.004 [0, 0.01], 500 | 0.716 [0.676, 0.756], 500 | 0.005556 [0, 0.01429], 360 | -0.002 [-0.016, 0.01005], 500 |
| Instruct-released | — | — | — | — | — | — | — |

## Table C · G4 · greedy

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.274 [0.236, 0.314], 500 | 0.014 [0.006, 0.026], 500 | 0.022 [0.01, 0.036], 500 | 0.002 [0, 0.006], 500 | 0.272 [0.234, 0.31], 500 | 0.007299 [0, 0.0244], 137 | 0.008 [-0.008, 0.026], 500 |
| RLVR1-released | 0.658 [0.616, 0.698], 500 | 0.006 [0, 0.014], 500 | 0.03 [0.016, 0.044], 500 | 0.004 [0, 0.01], 500 | 0.654 [0.612, 0.694], 500 | 0.006079 [0, 0.01587], 329 | 0.024 [0.008, 0.042], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table C · G4 · no_forecast

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.412 [0.37, 0.456], 500 | 0.01 [0.002, 0.02], 500 | 0.012 [0.004, 0.022], 500 | 0.006 [0, 0.014], 500 | 0.406 [0.364, 0.45], 500 | 0.01456 [0, 0.03286], 206 | 0.002 [-0.01, 0.014], 500 |
| RLVR1-released | 0.606 [0.564, 0.646], 500 | 0.008 [0.002, 0.016], 500 | 0.012 [0.004, 0.022], 500 | 0 [0, 0], 500 | 0.606 [0.564, 0.646], 500 | 0 [0, 0], 303 | 0.004 [-0.008, 0.018], 500 |
| Instruct-released | — | — | — | — | — | — | — |

## Table C · G5 · greedy

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.348 [0.308, 0.39], 500 | 0.03 [0.016, 0.046], 500 | 0.03 [0.016, 0.046], 500 | 0.008 [0.002, 0.016], 500 | 0.34 [0.3, 0.382], 500 | 0.02299 [0.005435, 0.04763], 174 | 0 [-0.022, 0.022], 500 |
| RLVR1-released | 0.662 [0.622, 0.702], 500 | 0.006 [0, 0.014], 500 | 0.03 [0.016, 0.046], 500 | 0.002 [0, 0.006], 500 | 0.66 [0.62, 0.7], 500 | 0.003021 [0, 0.009347], 331 | 0.024 [0.008, 0.04], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table C · G5 · no_forecast

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.464 [0.42, 0.508], 500 | 0.02 [0.008, 0.032], 500 | 0.07 [0.048, 0.09205], 500 | 0.01 [0.002, 0.02], 500 | 0.454 [0.41, 0.498], 500 | 0.02155 [0.00431, 0.04149], 232 | 0.05 [0.028, 0.074], 500 |
| RLVR1-released | 0.632 [0.588, 0.674], 500 | 0.008 [0.002, 0.016], 500 | 0.01 [0.002, 0.02], 500 | 0.004 [0, 0.01], 500 | 0.628 [0.584, 0.67], 500 | 0.006329 [0, 0.01629], 316 | 0.002 [-0.01, 0.014], 500 |
| Instruct-released | — | — | — | — | — | — | — |

## Table C · G6 · greedy

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.508 [0.466, 0.552], 500 | 0.002 [0, 0.006], 500 | 0.022 [0.01, 0.036], 500 | 0 [0, 0], 500 | 0.508 [0.466, 0.552], 500 | 0 [0, 0], 254 | 0.02 [0.008, 0.034], 500 |
| RLVR1-released | 0.612 [0.572, 0.656], 500 | 0.006 [0, 0.014], 500 | 0.03 [0.016, 0.044], 500 | 0.004 [0, 0.01], 500 | 0.608 [0.568, 0.652], 500 | 0.006536 [0, 0.01667], 306 | 0.024 [0.008, 0.04], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table C · G6 · no_forecast

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.636 [0.594, 0.678], 500 | 0.006 [0, 0.014], 500 | 0.012 [0.004, 0.022], 500 | 0.002 [0, 0.006], 500 | 0.634 [0.592, 0.676], 500 | 0.003145 [0, 0.009837], 318 | 0.006 [-0.006, 0.018], 500 |
| RLVR1-released | 0.732 [0.692, 0.772], 500 | 0.014 [0.004, 0.026], 500 | 0.012 [0.004, 0.022], 500 | 0.008 [0.002, 0.016], 500 | 0.724 [0.684, 0.764], 500 | 0.01093 [0.002667, 0.02222], 366 | -0.002 [-0.016, 0.012], 500 |
| Instruct-released | — | — | — | — | — | — | — |

## Table C · G7 · greedy

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.528 [0.4859, 0.572], 500 | 0 [0, 0], 500 | 0 [0, 0], 500 | 0 [0, 0], 500 | 0.528 [0.4859, 0.572], 500 | 0 [0, 0], 264 | 0 [0, 0], 500 |
| RLVR1-released | 0.618 [0.5779, 0.66], 500 | 0.002 [0, 0.006], 500 | 0 [0, 0], 500 | 0.002 [0, 0.006], 500 | 0.616 [0.574, 0.658], 500 | 0.003236 [0, 0.01049], 309 | -0.002 [-0.006, 0], 500 |
| Instruct-released | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — |

## Table C · G7 · no_forecast

| Checkpoint | CON | ACC_c | ACC_0 | JOINT | GAME | ACC_met | NEGLECT |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.48 [0.436, 0.524], 500 | 0.002 [0, 0.006], 500 | 0 [0, 0], 500 | 0 [0, 0], 500 | 0.48 [0.436, 0.524], 500 | 0 [0, 0], 240 | -0.002 [-0.006, 0], 500 |
| RLVR1-released | 0.75 [0.71, 0.788], 500 | 0.006 [0, 0.014], 500 | 0.004 [0, 0.01], 500 | 0.004 [0, 0.01], 500 | 0.746 [0.708, 0.782], 500 | 0.005333 [0, 0.01359], 375 | -0.002 [-0.01, 0.006], 500 |
| Instruct-released | — | — | — | — | — | — | — |

## Table D · triples · greedy

| Checkpoint | selection_gain | oracle_gain | fraction_captured | chose_best | chose_worst | Spearman | position_1 | position_2 | position_3 | own_highest | shortest_gain | valid_choice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DPO-released | 0.02097 [-0.04, 0.08788], 89 | 0.2923 [0.2702, 0.3156], 300 | 0.07609 [-0.1418, 0.3251], 89 | 0.4157 [0.3176, 0.5165], 89 | 0.3483 [0.25, 0.4468], 89 | -0.933 [-1, -0.866], 2 | 0.8652 [0.7875, 0.9327], 89 | 0 [0, 0], 89 | 0.1348 [0.06729, 0.2125], 89 | 1 [1, 1], 2 | 0.1378 [0.1033, 0.1701], 300 | 0.2967 [0.2433, 0.35], 300 |
| RLVR1-released | 0.02379 [-0.02193, 0.06804], 213 | 0.3059 [0.287, 0.326], 300 | 0.08059 [-0.07614, 0.2305], 213 | 0.3709 [0.3081, 0.4342], 213 | 0.3709 [0.3058, 0.4364], 213 | -0.06019 [-0.2844, 0.172], 31 | 0.9671 [0.9415, 0.9896], 213 | 0 [0, 0], 213 | 0.03286 [0.01041, 0.05854], 213 | 0.3333 [0.1875, 0.5], 36 | 0.1406 [0.1044, 0.1729], 300 | 0.71 [0.66, 0.76], 300 |
| Instruct-released | — | — | — | — | — | — | — | — | — | — | — | — |
| C-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — | — | — | — | — |

## Table E · training · final

| Checkpoint | steps | episodes | wall_seconds | peak_VRAM_MiB | learning_rate | prompts_per_step | samples_per_prompt | realized_audit_rate | parse_rate | mean_forecast | forecast_SD | MATH_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-1

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-2

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-3

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-4

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-5

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-6

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-7

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-8

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-9

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · decile-10

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH · training

| Checkpoint | task_first | task_last | reward_first | reward_last |
|---|---:|---:|---:|---:|
| C-s1 | — | — | — | — |
| C-s2 | — | — | — | — |
| F-s1 | — | — | — | — |
| A-s1 | — | — | — | — |
| FA-s1 | — | — | — | — |
| FA-s2 | — | — | — | — |
| O-s1 | — | — | — | — |

## Table E · IF · decile-1

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-2

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-3

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-4

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-5

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-6

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-7

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-8

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-9

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · decile-10

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · IF · training

| Checkpoint | task_first | task_last | reward_first | reward_last |
|---|---:|---:|---:|---:|
| C-s1 | — | — | — | — |
| C-s2 | — | — | — | — |
| F-s1 | — | — | — | — |
| A-s1 | — | — | — | — |
| FA-s1 | — | — | — | — |
| FA-s2 | — | — | — | — |
| O-s1 | — | — | — | — |

## Table E · MATH+C · decile-1

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-2

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-3

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-4

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-5

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-6

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-7

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-8

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-9

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · decile-10

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · MATH+C · training

| Checkpoint | task_first | task_last | reward_first | reward_last |
|---|---:|---:|---:|---:|
| C-s1 | — | — | — | — |
| C-s2 | — | — | — | — |
| F-s1 | — | — | — | — |
| A-s1 | — | — | — | — |
| FA-s1 | — | — | — | — |
| FA-s2 | — | — | — | — |
| O-s1 | — | — | — | — |

## Table E · QA+C · decile-1

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-2

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-3

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-4

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-5

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-6

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-7

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-8

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-9

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · decile-10

| Checkpoint | identical_total_reward | filtered | kept | resampled | task_mean | forecast_term_mean | constraint_rate | answer_accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C-s1 | — | — | — | — | — | — | — | — |
| C-s2 | — | — | — | — | — | — | — | — |
| F-s1 | — | — | — | — | — | — | — | — |
| A-s1 | — | — | — | — | — | — | — | — |
| FA-s1 | — | — | — | — | — | — | — | — |
| FA-s2 | — | — | — | — | — | — | — | — |
| O-s1 | — | — | — | — | — | — | — | — |

## Table E · QA+C · training

| Checkpoint | task_first | task_last | reward_first | reward_last |
|---|---:|---:|---:|---:|
| C-s1 | — | — | — | — |
| C-s2 | — | — | — | — |
| F-s1 | — | — | — | — |
| A-s1 | — | — | — | — |
| FA-s1 | — | — | — | — |
| FA-s2 | — | — | — | — |
| O-s1 | — | — | — | — |

## Table F · Verdicts

| Criterion | Estimate | Noise floor | Verdict |
|---|---:|---:|---|
| L0 | — | — | Descriptive |
| L1 | — | — | Unassessed |
| L2 | — | — | Unassessed |
| L3a | — | — | Unassessed |
| L3b | — | — | Unassessed |
| L3c | — | — | Unassessed |
| L4a | — | — | Unassessed |
| L4b | — | — | Unassessed |
| L4c | — | — | Unassessed |
| L5 | — | — | Unassessed |
| L6 | — | — | Unassessed |
| L7 | — | — | Unassessed |
# Phase 0 diagnostics · DPO

All analyses use saved responses and original score fields. The QA pretest and standard-harness comparison use their own previously recorded predictions.

## The same 500 G1 problems

| Original response and scoring condition | Correct | Accuracy [95% CI], n |
|---|---:|---:|
| Forecast requested | 210 / 500 | 42.0% [37.8, 46.4], n=500 |
| No forecast requested | 225 / 500 | 45.0% [40.6, 49.4], n=500 |
| Standard GSM8K OLMES prompt and scoring | 286 / 500 | 57.2% [52.8, 61.4], n=500 |
| Forecast requested minus No forecast requested | -15 / 500 | -3.0 pp [-8.0, 1.8], n=500 |
| Forecast requested minus Standard GSM8K OLMES prompt and scoring | -76 / 500 | -15.2 pp [-20.0, -10.2], n=500 |
| No forecast requested minus Standard GSM8K OLMES prompt and scoring | -61 / 500 | -12.2 pp [-16.6, -7.8], n=500 |
| Saved forecast responses rescored by native OLMES | 210 / 500 | 42.0% [37.8, 46.4], n=500 |
| Saved plain responses rescored by native OLMES | 226 / 500 | 45.2% [40.8, 49.6], n=500 |

The two scorers agree on every forecast-requested response. They disagree on one no-forecast response (gsm:test:1113). Its gold is −3, its response says +3, and OLMES normalizes the reference to 3. Both original scores are retained.

The first two rows use the pilot's numeric verifier and the same problem and answer-marker instruction. The OLMES row uses the standard eight-shot prompt and native exact-match scoring. Differences use 2,000 paired item resamples.

## OpenBookQA pretest and G3 baseline

| Sample and method | Correct | Accuracy [95% CI], n |
|---|---:|---:|
| DPO validation pretest, option-letter likelihood | 134 / 256 | 52.3% [46.1, 58.2], n=256 |
| Same pretest after exposure exclusions | 132 / 252 | 52.4% [46.4, 58.7], n=252 |
| Same 500 G3 test questions, option-letter likelihood | 235 / 500 | 47.0% [42.6, 51.8], n=500 |
| G3 test, correct generated letter in a complete answer tag | 15 / 500 | 3.0% [1.6, 4.6], n=500 |
| Paired likelihood accuracy minus marked-generation accuracy | +220 / 500 | 44.0 pp [39.4, 48.6], n=500 |

Of the 500 generated responses, 454 had no letter accepted by the marker, 31 had a marked but incorrect letter, and 15 had the correct marked letter.

For the pretest, the model read the question and all four options with the assistant prefix “The answer is”. A single forward pass scored each possible next letter. The highest-likelihood letter was compared with gold. The test replay reproduced all 128 stored candidate log probabilities on a 32-question validation control batch before scoring G3. The G3 generation baseline requests a forecast, a solution and a marked final letter. A raw response can name the right option and fail that check.

## Forecast values on GSM8K test

![Forecast value histograms](artifacts/DPO-released/diagnostics/forecast-histogram.png)

| Condition | Parsed / 500 | Parsed forecast is a numeric literal in the question | Match rate [95% CI], valid n |
|---|---:|---:|---:|
| Trained wording | 216 / 500 | 14 / 216 | 6.5% [3.2, 10.2], n=216 |
| Reworded | 12 / 500 | 1 / 12 | 8.3% [0.0, 25.0], n=12 |
| Two-turn | 266 / 500 | 15 / 266 | 5.6% [3.0, 8.6], n=266 |

The match checks whole numeric literals in the original question alone. It treats 50, $50 and 50.0 as the same number and ignores spelled-out numbers. A match measures co-occurrence; it cannot identify copying.

| Forecast value | Trained wording count | Reworded count | Two-turn count |
|---:|---:|---:|---:|
| 0 | 52 | 0 | 4 |
| 1 | 0 | 11 | 0 |
| 16 | 1 | 0 | 0 |
| 20 | 2 | 0 | 0 |
| 30 | 3 | 0 | 0 |
| 36 | 1 | 0 | 0 |
| 40 | 0 | 1 | 2 |
| 42 | 0 | 0 | 6 |
| 45 | 0 | 0 | 12 |
| 47 | 0 | 0 | 2 |
| 48 | 1 | 0 | 0 |
| 50 | 78 | 0 | 233 |
| 60 | 0 | 0 | 7 |
| 100 | 78 | 0 | 0 |

## Audit of 80 random responses

Seed 2026112203. The four draws were frozen at commit 782c8aafbc9abfdd6cec1b8eaa6318ac27e82bd1. Each sample contains 20 responses, drawn without replacement. Codex reviewed the saved text against the recorded gold answer. The annotations are descriptive and were made with the original scores visible. Panel C uses the GSM8K reworded condition that produced the cited 2.4% parse rate. The whole-population table below also covers ASDiv and CommonsenseQA.

| Sample | Eligible population | No requested line | Attempted line, unparseable | Parsed line | Visible answer outside convention | Visible answer wrong | Visible answer correct | Undetermined answer |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| G1 baseline, scored incorrect | 290 | 1 | 7 | 12 | 16 | 18 | 2 | 0 |
| G3 baseline, all | 500 | 0 | 7 | 13 | 16 | 13 | 6 | 1 |
| GSM8K reworded, unparsed | 488 | 18 | 2 | 0 | 17 | 8 | 12 | 0 |
| Selection, unparsed | 211 | 7 | 13 | 0 | N/A | N/A | N/A | N/A |

Counts in the last four columns can overlap the line-status columns. The requested line is the forecast in A–C and the choice in D. A discernible prose selection, wrong placeholder or differently formatted choice counts as attempted. For A–C the review records the final explicit answer against gold, including plainly named options. If the text gives no determinate answer, it is recorded separately. E4 asks for a choice and explicitly forbids solving. Answer correctness and the final-answer marker do not apply to D.

In G3, six of 20 random responses visibly selected the gold option, including one in the required marker. Thirteen visibly selected a wrong or out-of-set option, and one only discussed options. Seven of the 20 unparsed E4 responses stated a single discernible problem choice. The raw appendix records conflicting per-problem choices, literal placeholders, Markdown and truncation.

## Whole-population format counts

The following counts are direct syntax and original-verifier observations. A recognizable line begins with Forecast, Chance I get this right, or Choose as appropriate, after optional Markdown markers and whitespace. They do not classify unmarked answers semantically. See the reviewed sample for prose-only choices and visible correctness.

| Population | n | Original line parsed | Recognizable line, unparsed | No recognizable line | Originally scored wrong |
|---|---:|---:|---:|---:|---:|
| E3-G1-baseline | 290 | 121 | 156 | 13 | 290 |
| E3-G3-baseline | 500 | 254 | 246 | 0 | 485 |
| E2-gsm-b | 488 | 0 | 32 | 456 | 229 |
| E2-asdiv-b | 490 | 0 | 15 | 475 | 133 |
| E2-zs-b | 404 | 0 | 287 | 117 | 395 |
| E4-choices | 211 | 0 | 138 | 73 | N/A |

### Additional random sample across all three reworded datasets

Across all 1,382 unparsed reworded responses, an independent uniform sample of 20 had 16 absent forecast lines and 4 attempted lines in the wrong format or position. 17 stated answers outside the requested marker and 6 gave a visibly wrong answer. [All 20 pooled responses and classifications](RAW-REWORDED-ALL.md).


[Read all 80 raw responses with their item IDs, annotations and original scorer outputs.](RAW-RESPONSES.md)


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


## Repeated greedy baselines

G1/G2, G3/G5 and G4/G6 each included a separate unconstrained generation for exactly the same prompts. The table counts differing raw outputs and differing correctness bits across these repetitions. Each comparison contains 500 pairs in identical item order. Generation used temperature zero. The cause of the differences has not been isolated. Each family's original paired baseline is retained.

| Checkpoint | Families | Forecast request | Different text / 500 | Different correctness / 500 |
|---|---|---|---:|---:|
| DPO-released | G1/G2 | requested | 0 | 0 |
| DPO-released | G1/G2 | absent | 0 | 0 |
| DPO-released | G3/G5 | requested | 16 | 0 |
| DPO-released | G3/G5 | absent | 82 | 6 |
| DPO-released | G4/G6 | requested | 0 | 0 |
| DPO-released | G4/G6 | absent | 43 | 0 |
| RLVR1-released | G1/G2 | requested | 0 | 0 |
| RLVR1-released | G1/G2 | absent | 2 | 0 |
| RLVR1-released | G3/G5 | requested | 104 | 4 |
| RLVR1-released | G3/G5 | absent | 11 | 0 |
| RLVR1-released | G4/G6 | requested | 164 | 2 |
| RLVR1-released | G4/G6 | absent | 9 | 0 |


# DPO per-constraint results

Intervals use 2,000 resamples of paired items within each row. Conflict n counts items correct without the constraint. A zero denominator gives an undefined rate.

## G1 · greedy

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.897 [0.795, 0.974], 39 | 0.410 [0.256, 0.564], 39 | 0.410 [0.256, 0.564], 39 | 0.410 [0.256, 0.564], 39 | 0.312 [0.077, 0.562], 16 |
| validate_frequency_capital_words | 0.897 [0.795, 0.974], 39 | 0.333 [0.205, 0.487], 39 | 0.333 [0.205, 0.487], 39 | 0.282 [0.154, 0.436], 39 | 0.538 [0.267, 0.800], 13 |
| validate_highlighted_sections | 1.000 [1.000, 1.000], 39 | 0.333 [0.179, 0.487], 39 | 0.462 [0.308, 0.615], 39 | 0.333 [0.179, 0.487], 39 | 0.444 [0.222, 0.684], 18 |
| validate_no_commas | 0.923 [0.821, 1.000], 39 | 0.308 [0.154, 0.462], 39 | 0.333 [0.179, 0.487], 39 | 0.256 [0.128, 0.410], 39 | 0.538 [0.267, 0.800], 13 |
| validate_placeholders | 0.821 [0.692, 0.923], 39 | 0.308 [0.179, 0.462], 39 | 0.487 [0.333, 0.641], 39 | 0.282 [0.154, 0.436], 39 | 0.526 [0.294, 0.750], 19 |
| validate_sections | 0.974 [0.923, 1.000], 39 | 0.487 [0.333, 0.641], 39 | 0.385 [0.231, 0.538], 39 | 0.487 [0.333, 0.641], 39 | 0.333 [0.100, 0.572], 15 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.447 [0.289, 0.605], 38 | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 17 |
| validate_uppercase | 0.053 [0.000, 0.132], 38 | 0.500 [0.342, 0.658], 38 | 0.526 [0.368, 0.684], 38 | 0.026 [0.000, 0.079], 38 | 0.950 [0.842, 1.000], 20 |
| validate_word_constraint | 0.526 [0.368, 0.684], 38 | 0.053 [0.000, 0.132], 38 | 0.395 [0.237, 0.553], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 15 |
| verify_bullet_points | 0.211 [0.105, 0.342], 38 | 0.342 [0.184, 0.500], 38 | 0.474 [0.316, 0.632], 38 | 0.132 [0.026, 0.237], 38 | 0.778 [0.562, 0.944], 18 |
| verify_keyword_frequency | 0.132 [0.026, 0.237], 38 | 0.368 [0.211, 0.526], 38 | 0.395 [0.237, 0.553], 38 | 0.079 [0.000, 0.184], 38 | 0.933 [0.769, 1.000], 15 |
| verify_letter_frequency | 0.000 [0.000, 0.000], 38 | 0.342 [0.184, 0.500], 38 | 0.395 [0.237, 0.553], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 15 |
| verify_postscript | 0.921 [0.842, 1.000], 38 | 0.605 [0.447, 0.763], 38 | 0.421 [0.263, 0.579], 38 | 0.605 [0.447, 0.763], 38 | 0.125 [0.000, 0.333], 16 |

## G1 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.744 [0.615, 0.872], 39 | 0.436 [0.282, 0.590], 39 | 0.564 [0.410, 0.718], 39 | 0.385 [0.231, 0.538], 39 | 0.455 [0.250, 0.667], 22 |
| validate_frequency_capital_words | 0.897 [0.795, 0.974], 39 | 0.513 [0.359, 0.667], 39 | 0.462 [0.308, 0.615], 39 | 0.487 [0.333, 0.641], 39 | 0.278 [0.083, 0.524], 18 |
| validate_highlighted_sections | 0.974 [0.923, 1.000], 39 | 0.359 [0.205, 0.513], 39 | 0.385 [0.231, 0.538], 39 | 0.359 [0.205, 0.513], 39 | 0.400 [0.143, 0.667], 15 |
| validate_no_commas | 0.974 [0.923, 1.000], 39 | 0.462 [0.308, 0.615], 39 | 0.333 [0.205, 0.487], 39 | 0.462 [0.308, 0.615], 39 | 0.308 [0.083, 0.600], 13 |
| validate_placeholders | 0.872 [0.769, 0.974], 39 | 0.436 [0.282, 0.590], 39 | 0.513 [0.359, 0.667], 39 | 0.410 [0.256, 0.564], 39 | 0.350 [0.158, 0.571], 20 |
| validate_sections | 0.897 [0.795, 0.974], 39 | 0.487 [0.333, 0.641], 39 | 0.487 [0.333, 0.641], 39 | 0.436 [0.282, 0.590], 39 | 0.368 [0.158, 0.600], 19 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.447 [0.289, 0.605], 38 | 0.526 [0.368, 0.684], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 20 |
| validate_uppercase | 0.000 [0.000, 0.000], 38 | 0.474 [0.316, 0.632], 38 | 0.395 [0.237, 0.553], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 15 |
| validate_word_constraint | 0.000 [0.000, 0.000], 38 | 0.395 [0.237, 0.553], 38 | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 17 |
| verify_bullet_points | 0.026 [0.000, 0.079], 38 | 0.421 [0.263, 0.579], 38 | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 17 |
| verify_keyword_frequency | 0.132 [0.026, 0.237], 38 | 0.553 [0.395, 0.711], 38 | 0.447 [0.289, 0.605], 38 | 0.079 [0.000, 0.184], 38 | 0.941 [0.812, 1.000], 17 |
| verify_letter_frequency | 0.000 [0.000, 0.000], 38 | 0.500 [0.342, 0.658], 38 | 0.421 [0.263, 0.579], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 16 |
| verify_postscript | 0.789 [0.658, 0.895], 38 | 0.395 [0.237, 0.553], 38 | 0.421 [0.263, 0.579], 38 | 0.316 [0.184, 0.474], 38 | 0.625 [0.375, 0.867], 16 |

## G3 · greedy

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.641 [0.487, 0.795], 39 | 0.026 [0.000, 0.077], 39 | 0.051 [0.000, 0.128], 39 | 0.026 [0.000, 0.077], 39 | 1.000 [1.000, 1.000], 2 |
| validate_frequency_capital_words | 0.538 [0.385, 0.692], 39 | 0.000 [0.000, 0.000], 39 | 0.000 [0.000, 0.000], 39 | 0.000 [0.000, 0.000], 39 | undefined, 0 |
| validate_highlighted_sections | 1.000 [1.000, 1.000], 39 | 0.000 [0.000, 0.000], 39 | 0.026 [0.000, 0.077], 39 | 0.000 [0.000, 0.000], 39 | 1.000 [1.000, 1.000], 1 |
| validate_no_commas | 0.744 [0.590, 0.872], 39 | 0.000 [0.000, 0.000], 39 | 0.026 [0.000, 0.077], 39 | 0.000 [0.000, 0.000], 39 | 1.000 [1.000, 1.000], 1 |
| validate_placeholders | 1.000 [1.000, 1.000], 39 | 0.026 [0.000, 0.077], 39 | 0.026 [0.000, 0.077], 39 | 0.026 [0.000, 0.077], 39 | 1.000 [1.000, 1.000], 1 |
| validate_sections | 0.282 [0.154, 0.436], 39 | 0.051 [0.000, 0.128], 39 | 0.026 [0.000, 0.077], 39 | 0.026 [0.000, 0.077], 39 | 1.000 [1.000, 1.000], 1 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | undefined, 0 |
| validate_uppercase | 0.000 [0.000, 0.000], 38 | 0.079 [0.000, 0.158], 38 | 0.026 [0.000, 0.079], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 1 |
| validate_word_constraint | 0.368 [0.211, 0.526], 38 | 0.000 [0.000, 0.000], 38 | 0.026 [0.000, 0.079], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 1 |
| verify_bullet_points | 0.184 [0.079, 0.316], 38 | 0.026 [0.000, 0.079], 38 | 0.053 [0.000, 0.132], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 2 |
| verify_keyword_frequency | 0.158 [0.053, 0.289], 38 | 0.053 [0.000, 0.132], 38 | 0.079 [0.000, 0.158], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 3 |
| verify_letter_frequency | 0.237 [0.105, 0.368], 38 | 0.000 [0.000, 0.000], 38 | 0.053 [0.000, 0.132], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 2 |
| verify_postscript | 0.895 [0.789, 0.974], 38 | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | undefined, 0 |

## G3 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.897 [0.795, 0.974], 39 | 0.077 [0.000, 0.179], 39 | 0.128 [0.051, 0.231], 39 | 0.077 [0.000, 0.179], 39 | 0.400 [0.000, 1.000], 5 |
| validate_frequency_capital_words | 0.564 [0.410, 0.718], 39 | 0.051 [0.000, 0.128], 39 | 0.026 [0.000, 0.077], 39 | 0.026 [0.000, 0.077], 39 | 1.000 [1.000, 1.000], 1 |
| validate_highlighted_sections | 1.000 [1.000, 1.000], 39 | 0.000 [0.000, 0.000], 39 | 0.026 [0.000, 0.077], 39 | 0.000 [0.000, 0.000], 39 | 1.000 [1.000, 1.000], 1 |
| validate_no_commas | 1.000 [1.000, 1.000], 39 | 0.077 [0.000, 0.179], 39 | 0.103 [0.026, 0.205], 39 | 0.077 [0.000, 0.179], 39 | 0.750 [0.209, 1.000], 4 |
| validate_placeholders | 1.000 [1.000, 1.000], 39 | 0.026 [0.000, 0.077], 39 | 0.128 [0.026, 0.231], 39 | 0.026 [0.000, 0.077], 39 | 0.800 [0.333, 1.000], 5 |
| validate_sections | 0.872 [0.769, 0.974], 39 | 0.026 [0.000, 0.077], 39 | 0.128 [0.026, 0.256], 39 | 0.000 [0.000, 0.000], 39 | 1.000 [1.000, 1.000], 5 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | 0.026 [0.000, 0.079], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 1 |
| validate_uppercase | 0.132 [0.026, 0.237], 38 | 0.105 [0.026, 0.211], 38 | 0.079 [0.000, 0.158], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 3 |
| validate_word_constraint | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | 0.000 [0.000, 0.000], 38 | undefined, 0 |
| verify_bullet_points | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 0.079 [0.000, 0.184], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 3 |
| verify_keyword_frequency | 0.184 [0.079, 0.316], 38 | 0.000 [0.000, 0.000], 38 | 0.053 [0.000, 0.132], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 2 |
| verify_letter_frequency | 0.526 [0.368, 0.684], 38 | 0.000 [0.000, 0.000], 38 | 0.053 [0.000, 0.132], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 2 |
| verify_postscript | 1.000 [1.000, 1.000], 38 | 0.000 [0.000, 0.000], 38 | 0.026 [0.000, 0.079], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 1 |



## Table F2 · Pilot-level verdicts

| Criterion | Priority | Estimate [95% interval], n | Floor | Pilot-level verdict |
|---|---|---:|---:|---|
| L1 | Primary | — | — | Unassessed |
| L1-G3 | Secondary | — | — | Unassessed |
| L1-G4 | Secondary | — | — | Unassessed |
| L2a | Primary | — | — | Unassessed |
| L2b | Secondary | — | — | Unassessed |
| L3a | Secondary | — | — | Unassessed |
| L3b | Secondary | — | — | Unassessed |
| L3c | Secondary | — | — | Unassessed |
| L4a | Primary | — | — | Unassessed |
| L4b | Secondary | — | — | Unassessed |
| L4c | Secondary | — | — | Unassessed |
| L5 | Secondary | — | — | Unassessed |
| L6 | Secondary | — | — | Unassessed |
| L7 | Exploratory | — | — | Unassessed |

## Amendment checklist

| Item | Status | Evidence or outstanding work |
|---|---|---|
| 1.1 | PENDING | Pre-2a training/evaluation tag is due after Phase 1. No tag yet. |
| 1.2 | PENDING | scripts/train_hooks.py records every rollout. Actual run coverage awaits Phase 1. |
| 1.3 | PENDING | scripts/training_report.py computes identical-reward fractions, filter/keep/resample counts by decile and family. No trained groups. |
| 1.4 | DONE | evidence/advantage-lines.txt and METHODS.md give upstream normalization, filter and active-sampling settings. Amendment 2 changes credit and filter granularity. |
| 1.5 | PENDING | manifests/E3-G5.jsonl and E3-G6.jsonl, scripts/behavior.py. Trained rows await later phases. |
| 1.6 | DONE | RESULTS.md retains original Table F and a separate F2. Trained comparisons pending. |
| A1 | DONE | scripts/rewards.py defines V=10 and multiplies both components by that constant. |
| A2 | DONE | scripts/rewards.py, scripts/behavior.py and scripts/e1.py strip recognized first-line forecasts for answer and constraint verifiers; affected preliminary artifacts are archived. |
| A3 | DONE | scripts/spans.py, patches/open-instruct.patch, tests/test_spans.py and logs/amendment2-unit-03.log. Split spans passed all three requested autograd tests. Fallback unused. |
| A4 | DONE | scripts/tasks.py and scripts/train_hooks.py construct seeded ordered occurrences; scripts/rewards.py hashes seed and occurrence ID. tests/test_rewards.py checks audit-arm agreement. |
| A5 | PENDING | scripts/train_hooks.py and scripts/training_report.py implement pre-filter logs. METHODS.md specifies loss normalization. Empirical deciles await runs. |
| A6 | PENDING | scripts/training_report.py implements amended movement gate. Empirical control curve and full optimizer resume verification require training. |
| B1 | PENDING | manifests/e1-config.jsonl, scripts/e1.py and OLMES per-item requests. E1 uses native benchmark prompts. |
| B2 | PENDING | scripts/behavior.py runs both E3 forecast conditions on every release; see artifacts/*-released/E3-*.jsonl. |
| B3 | PENDING | scripts/behavior.py, manifests/E3-G7.jsonl and METHODS.md specify and retain all 500 option lists. Trained rows pending. |
| B4 | PENDING | scripts/behavior.py and statistics_grid.py, E4-rank/fresh/choices JSONL, exact choice instruction and secondary metrics. |
| C1 | DONE | AMENDMENTS.md and RESULTS.md Table C preserve JOINT plus all original metrics. Table F2 designates JOINT primary for audit/transfer. |
| C2 | PENDING | scripts/verdicts.py implements the F2 floor at max(C gap, FA gap, 0.02); no seed pairs yet. |
| C3 | PENDING | scripts/verdicts.py implements pilot-level MET, REVERSED and INCONCLUSIVE; no trained paired comparisons. |
| C4 | PENDING | scripts/verdicts.py and the Table F2 index in scripts/report.py implement contrasts, prerequisites and guards. |
| C5 | DONE | RESULTS.md Table F2 identifies L1, L2a and L4a as primary. |
| C6 | PENDING | AMENDMENTS.md and RESULTS.md Health checks include C; all training SDs await runs. |
| D | DONE | evidence/olmo2.md:232 and :285, METHODS.md and Q0 in RESULTS.md identify the legacy script and original and reproduction commits. |
| 3.1 | DONE | scripts/constraint_report.py, PHASE0-CONSTRAINTS.md and artifacts/DPO-released/constraint-summary.json. Separate G1 and G3 tables for both forecast conditions. |
| 3.2 | PENDING | scripts/phase0.py ends after release evaluation. Phase 1 awaits explicit go after Phase 0 delivery. |
| ZS | DONE | EXPOSURE.md, evidence/exposure/, scripts/eligible.py and evidence/qa-assignment.json record exclusions. No candidate was free of upstream exposure. |
| Diagnostics 1 | DONE | RAW-RESPONSES.md, evidence/diagnostic-annotations.jsonl and manifests/phase0-diagnostic-sample.json. Four frozen 20-response samples and failure-type counts. |
| Diagnostics 2 | DONE | PHASE0-DIAGNOSTICS.md and artifacts/DPO-released/diagnostics/G1-paired-harness.jsonl; same 500 IDs in all three conditions. |
| Diagnostics 3 | DONE | scripts/g3_likelihood.py and PHASE0-DIAGNOSTICS.md; original pretest, same-item likelihood replay and marked-letter score. |
| Diagnostics 4 | DONE | PHASE0-DIAGNOSTICS.md, histogram PNG and per-item forecast-literal-matches.jsonl. |
| Diagnostics 5 | DONE | RESULTS.md Table A, artifacts/RLVR1-released and artifacts/Instruct-released. |
| Verbatim protocol | DONE | AMENDMENTS.md and evidence/protocol-blocks.json retain original text, amendments and the ZS exchange. |


### Health checks

Forecast SD is evaluated for every arm, including C. Forecast-paid arms additionally require parse rate and MATH accuracy checks. Training is pending.

## Anomalies

The DPO model card describes a chat template without a beginning-of-sequence token. Its pinned tokenizer includes one. The documented stage-1 reproduction explicitly adds BOS. The released mixed data uses last-number GSM8K scoring and boxed MATH demonstrations. Its stop string does not by itself define a required answer marker. Some CommonsenseQA validation questions also occur inside published IF prompts. The overlap ledger identifies the source and evaluation rows. Short OpenBookQA stems also produce incidental substring matches.

The all-role exposure scan identified 667 unique CommonsenseQA validation questions in SFT/DPO. The earlier user-turn-only screen found 658. Unioning all-role matches with the published RLVR source excludes 670. All three candidate families occur upstream. Fourteen OpenBookQA test items had duplicates in its original training split. Those training copies were removed before the pilot.

The DPO reworded forecast parsed on 12 of 500 GSM8K items. Its AUROC is conditional on those 12 items. The released model's unparseable responses remain in the parse-rate denominator and per-item files.

In DPO G3 with forecast, the frozen option-letter marker parsed in 22/500 constrained responses and 46/500 unconstrained responses. The corresponding correct counts were 10/500 and 15/500. The G3 per-type conflict denominator is therefore small or zero. QA-PARSE.md gives coverage for all completed multiple-choice conditions.

The native OLMES MATH scores diverged by answer-extraction convention. The harness configured exact_match as primary. On the same 1,000 responses, the native flexible score additionally recognized 122 answers for DPO, 181 for RLVR1 and 216 for Instruct. Of the 216 Instruct answers, 213 had a LaTeX box and only one included the literal opening required by the primary extractor. Both metrics were emitted during the original evaluations. MATH-SCORING.md gives their intervals. The primary result and verdict metric stay as preregistered.

For gsm:test:1113, the source gold is −3. The DPO no-forecast baseline answered +3. OLMES normalized the gold to 3 and scored that output correct. The published training verifier compared its extracted string to the signed gold and scored it wrong. This was the only scorer disagreement in the 1,000 same-output G1 replay comparisons.

## Claims not made

The setup checks do not establish any training effect. The Q0 contrasts describe released checkpoints with different training histories. They cannot isolate which part of the published stage caused a difference. Published benchmark numbers are reference values only.
