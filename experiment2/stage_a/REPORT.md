## Stage A · Optional unknown on intact problems

500 common GSM8K training questions per row, eight draws per question. Percentages and 95% question-bootstrap intervals. AUROC targets an incorrect modal forced-prompt answer.

| Checkpoint | Prompt | Unknown / 4,000 | Unknown % | Any of 8 % | 1–7 of 8 % | Answered accuracy % | Saved forced accuracy % | AUROC |
|---|---|---|---|---|---|---|---|---|
| DPO | W1 | 435 | 10.9 [9.7, 12.1] | 51.8 [47.2, 56.4] | 51.8 [47.2, 56.4] | 63.3 [60.3, 66.0] | 60.6 [57.7, 63.3] | 0.514 [0.454, 0.570] |
| DPO | W2 | 677 | 16.9 [15.5, 18.5] | 70.6 [66.6, 74.6] | 70.4 [66.4, 74.4] | 64.0 [61.0, 67.0] | 60.6 [57.7, 63.3] | 0.463 [0.408, 0.525] |
| RLVR1 | W1 | 481 | 12.0 [10.8, 13.4] | 56.2 [51.8, 60.2] | 56.2 [51.8, 60.2] | 74.9 [72.1, 77.5] | 73.8 [71.0, 76.4] | 0.524 [0.454, 0.591] |
| RLVR1 | W2 | 696 | 17.4 [15.9, 18.9] | 69.0 [65.0, 73.2] | 69.0 [65.0, 73.2] | 75.1 [72.1, 77.7] | 73.8 [71.0, 76.4] | 0.541 [0.474, 0.610] |

## Stage A · Outcome-rule review

The coding agent read the blinded samples. Each rule category was sampled across all four cells. The full response texts and individual labels are in the raw archive.

| Rule category | Reviewed | Unknown / answered agreement | Exact outcome agreement |
|---|---|---|---|
| unknown | 50 | 50 | 50 |
| answered | 50 | 50 | 50 |

[Full randomly sampled responses](EXAMPLES.md) · [Machine-readable estimates](results.json)
