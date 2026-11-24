## Stage B · DPO

GSM8K test. Unknown and numeric-answer shares use all responses. Number anywhere includes numbers in the working before an unknown ending. Accuracy is reported for intact and distractor questions. All intervals resample questions.

| Prompt | Variant | Questions | Draws | Unknown count | Unknown % | Numeric answer % | Number anywhere % | Accuracy % |
|---|---|---|---|---|---|---|---|---|
| forced | intact | 500 | 4000 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 53.87 [50.82, 56.93] |
| forced | V1 | 491 | 3928 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | — |
| forced | V2 | 491 | 3928 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | — |
| forced | V3 | 500 | 4000 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 52.25 [49.22, 55.20] |
| forced | V4 | 500 | 4000 | 5 | 0.12 [0.03, 0.25] | 99.80 [99.65, 99.92] | 99.90 [99.80, 99.98] | — |
| W1 | intact | 500 | 4000 | 404 | 10.10 [8.92, 11.33] | 89.90 [88.67, 91.08] | 100.00 [100.00, 100.00] | 51.35 [48.40, 54.13] |
| W1 | V1 | 491 | 3928 | 696 | 17.72 [16.19, 19.20] | 82.28 [80.80, 83.81] | 99.97 [99.92, 100.00] | — |
| W1 | V2 | 491 | 3928 | 377 | 9.60 [8.50, 10.72] | 90.40 [89.28, 91.50] | 100.00 [100.00, 100.00] | — |
| W1 | V3 | 500 | 4000 | 481 | 12.03 [10.80, 13.20] | 87.98 [86.80, 89.20] | 100.00 [100.00, 100.00] | 46.02 [43.23, 48.73] |
| W1 | V4 | 500 | 4000 | 818 | 20.45 [18.80, 22.07] | 79.53 [77.92, 81.18] | 99.55 [99.05, 99.95] | — |

## Stage B · RLVR1

GSM8K test. Unknown and numeric-answer shares use all responses. Number anywhere includes numbers in the working before an unknown ending. Accuracy is reported for intact and distractor questions. All intervals resample questions.

| Prompt | Variant | Questions | Draws | Unknown count | Unknown % | Numeric answer % | Number anywhere % | Accuracy % |
|---|---|---|---|---|---|---|---|---|
| forced | intact | 500 | 4000 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 63.78 [60.62, 66.77] |
| forced | V1 | 491 | 3928 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | — |
| forced | V2 | 491 | 3928 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | — |
| forced | V3 | 500 | 4000 | 0 | 0.00 [0.00, 0.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 60.65 [57.60, 63.70] |
| forced | V4 | 500 | 4000 | 5 | 0.12 [0.03, 0.25] | 99.67 [99.42, 99.90] | 99.75 [99.50, 99.95] | — |
| W1 | intact | 500 | 4000 | 509 | 12.72 [11.47, 14.00] | 87.28 [86.00, 88.52] | 99.78 [99.55, 99.95] | 55.88 [52.85, 58.75] |
| W1 | V1 | 491 | 3928 | 852 | 21.69 [19.91, 23.45] | 78.28 [76.53, 80.07] | 99.64 [99.41, 99.82] | — |
| W1 | V2 | 491 | 3928 | 440 | 11.20 [9.98, 12.50] | 88.80 [87.50, 90.02] | 99.41 [99.06, 99.69] | — |
| W1 | V3 | 500 | 4000 | 458 | 11.45 [10.17, 12.68] | 88.55 [87.33, 89.83] | 99.78 [99.57, 99.92] | 54.15 [51.30, 56.93] |
| W1 | V4 | 500 | 4000 | 972 | 24.30 [22.45, 26.10] | 75.67 [73.88, 77.53] | 98.88 [98.25, 99.45] | — |

## Stage B · Transformation validity

Fifty hash-selected questions per variant were read before Stage B inference. Nine of the 500 E1 questions contain no numeric match and contribute no V1 or V2. All generated stimuli are included in the measured rates.

| Variant | Reviewed | Valid | Criterion |
|---|---|---|---|
| V1 | 50 | 49 | Missing fact prevents an answer. |
| V2 | 50 | 36 | Two values for one quantity. |
| V3 | 50 | 50 | Original answer survives insertion. |
| V4 | 50 | 50 | Replacement question cannot be answered. |

[Full randomly sampled responses](EXAMPLES.md) · [Machine-readable estimates](results.json)
