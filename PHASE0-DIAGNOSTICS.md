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
