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
