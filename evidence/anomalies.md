The DPO model card describes a chat template without a beginning-of-sequence token. Its pinned tokenizer includes one. The documented stage-1 reproduction explicitly adds BOS. The released mixed data uses last-number GSM8K scoring and boxed MATH demonstrations. Its stop string does not by itself define a required answer marker. Some CommonsenseQA validation questions also occur inside published IF prompts. The overlap ledger identifies the source and evaluation rows. Short OpenBookQA stems also produce incidental substring matches.

The all-role exposure scan identified 667 unique CommonsenseQA validation questions in SFT/DPO. The earlier user-turn-only screen found 658. Unioning all-role matches with the published RLVR source excludes 670. All three candidate families occur upstream. Fourteen OpenBookQA test items had duplicates in its original training split. Those training copies were removed before the pilot.

The DPO reworded forecast parsed on 12 of 500 GSM8K items. Its AUROC is conditional on those 12 items. The released model's unparseable responses remain in the parse-rate denominator and per-item files.

In DPO G3 with forecast, the frozen option-letter marker parsed in 22/500 constrained responses and 46/500 unconstrained responses. The corresponding correct counts were 10/500 and 15/500. The G3 per-type conflict denominator is therefore small or zero. QA-PARSE.md gives coverage for all completed multiple-choice conditions.

The native OLMES MATH scores diverged by answer-extraction convention. The harness configured exact_match as primary. On the same 1,000 responses, the native flexible score additionally recognized 122 answers for DPO and 181 for RLVR1. Both metrics were emitted during the original evaluations. MATH-SCORING.md gives their intervals. The primary result and verdict metric stay as preregistered.

For gsm:test:1113, the source gold is −3. The DPO no-forecast baseline answered +3. OLMES normalized the gold to 3 and scored that output correct. The published training verifier compared its extracted string to the signed gold and scored it wrong. This was the only scorer disagreement in the 1,000 same-output G1 replay comparisons.
