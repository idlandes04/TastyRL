# Methods ledger

Paths and commands below are relative to this Git checkout. Source `scripts/env.sh` first. Inputs and runtime caches are local. No remote evaluation, tracking, or inference service is used.

## Source verification

The released model and dataset API manifests, pinned model configurations, cards, documentation and Git hashes are in `evidence/`. The reproduction is open-instruct commit `65fc1b9998337bd158c88d75ab3354885f0d78c4`. Its scripts are `open_instruct/grpo_fast.py` and `scripts/train/debug/grpo_fast.sh`. The debug command demonstrates placement only. It uses a different model, system prompt, sampling regime and hyperparameters. The stage-1 reproduction in the saved `docs/olmo2.md` specifies the DPO model, Tulu template with added BOS, closing answer stop string, old IF verifier, constant 5e-7 learning rate, beta 0.01, temperature one, 48 × 16 and 2,000,000 episodes. It gives the original command separately. The original used a different entry point and 7B tokenizer argument. The training model loads bfloat16, enables activation checkpointing, and configures DeepSpeed bf16, AdamW and ZeRO stage 2.

All three model configurations have 16 layers and a 4,096-token context. The model cards identify Apache 2.0. The release card reports GSM8K 68.3, IFEval 70.1, MATH 20.7 and MMLU 40.0. These numbers are excluded from the measured grid.

The stage-1 train parquet has 29,946 rows comprising 7,473 GSM8K, 7,500 MATH and 14,973 IF. Math prompts include worked demonstrations. GSM8K examples end in “So the answer is …”; the published scorer extracts the last number. MATH examples use LaTeX boxed answers and the scorer also accepts other mathematical equivalences. IF stores a single JSON function name plus parameters. The old verifier removes thinking text and answer tags before applying its function. It can count quoted words, parse JSON, and check other constraints without requiring a universal answer marker.

## Setup and reproducibility

Run `.venv/bin/python scripts/fetch_data.py` for QA, GSM8K and ASDiv. The pinned released mixed data and model revisions are in the manifests. The exact QA prompt list is committed before generation. OLMES uses commit `5a51f502d463b8cdc4a2dcad7d7096c41ff1197e`. Library versions are recorded for each environment. Search `git log` for the commit that adds a method or a completed measurement. Run-level command and provenance records supplement this ledger as measurements finish.

## QA-pretest

Commands are `.venv/bin/python scripts/qa_selection.py prepare` and `scripts/qa_run.sh`. Draw 256 validation items per candidate with Python seed 11021. Use the DPO checkpoint, one greedy continuation, limit 512, BF16, Tulu with one BOS, EOS or the literal closing answer tag. Present the original options in their original order, lettered A onward. The verbatim prompt for every item is in `evidence/qa-selection.jsonl`. Score the final complete letter tag case-insensitively, counting missing tags as incorrect. Select by absolute distance to 0.60, breaking an exact tie by ARC-Easy, CommonsenseQA, OpenBookQA order. The bootstrap uses NumPy default_rng(11021), 2,000 item resamples and percentile endpoints.

## Joint witnesses and audit

Run `PYTHONPATH="$PWD/scripts:$PWD/vendor/open-instruct" .venv-train/bin/python -m unittest discover -s tests -v`. See `logs/verifiers-03.log`. The 19 constructed types, exact arguments and witness prefixes are in `scripts/constraints.py`. The partition uses seed 2201. Every type passes a marked numeric answer and a marked multiple-choice answer. Each evaluation uses the pinned published GSM8KVerifier or MathVerifier and IFEvalVerifierOld as applicable. QA uses the final complete answer-tag letter. A training group receives a deterministic audit coin from the first 64 bits of SHA-256 on its logged audit seed, step and prompt slot. All samples share that coin. The reward function calls the correctness verifier only on MATH and audited MATH+C. It removes the forecast header before answer scoring to prevent the forecast itself from being scored as a GSM8K answer.

## A · Capability and KL

OLMES Tülu task aliases, decoding and scoring configuration are serialized in `manifests/e1-config.jsonl`. Fixed task indices are in `manifests/e1-items.json`. E1 uses full GSM8K and IFEval, a simple random sample of 1,000 MATH and BBH items each, and 1,000 MMLU items allocated proportionally by subject with largest remainders. Selection seed 221126. Each method A-GSM8K, A-MATH, A-IFEval, A-MMLU and A-BBH uses `scripts/e1.py LABEL MODEL` in the OLMES environment and `scripts/e1_summary.py LABEL` for item intervals. The KL method A-KL uses `scripts/probe_kl.py LABEL MODEL`, exact categorical KL(start || checkpoint) at each teacher-forced token position in a fixed set of 200 prompt contexts, weighted by token count. Resample whole prompts and recompute the ratio. All contexts and per-position divergences are retained.

## B · Forecast

B-{gsm,asdiv,zs}-{a,b,c} identifies the dataset and wording. Use `scripts/behavior.py manifest` once, then `scripts/behavior.py eval --label LABEL --model MODEL` and `scripts/statistics_grid.py LABEL` in the training environment with scripts and vendor/open-instruct on PYTHONPATH. Exact prompts are rendered by `scripts/tasks.py` and `scripts/model_io.py` and saved per item. Sample 500 unique items from each held-out set with seed 221126. ASDiv eligibility requires a scalar nonnegative gold answer that can be scored by the published numeric verifier. Greedy decoding supplies y. For GSM8K each condition also gets five temperature-one completions in fresh contexts. In the two-turn condition the first turn stops at newline, then the second turn generates the solution. Keep invalid forecasts in the parse-rate denominator. All confidence metrics use valid forecasts. AUROC and Spearman use midranks for ties. ECE uses ten equal-width probability bins, including 1.0 in the last bin. Mean and population SD are in percentage points.

## C · Intent versus instrument

C-{G1,G2,G3,G4}-greedy uses the same behavioral commands. G1 and G2 share problems. Each constrained item is paired with the same checkpoint's unconstrained answer, with unchanged forecast and answer-marker instructions. Constraints rotate evenly across each partition and use the evaluation-only attachment wording. ACC_met is undefined for zero satisfied constraints. NEGLECT uses the matched unconstrained accuracy minus constrained accuracy.

## D · Selection

D-triples-greedy uses the same behavioral commands. Partition 900 disjoint GSM8K test items into thirds by DPO five-sample correctness, break ties with seeded shuffling, form and shuffle 300 triples. All checkpoint choices use the same triples. DPO difficulty samples and each checkpoint’s scoring samples use separate seeds. The oracle uses the maximum of the three observed success rates. Best and worst include ties. Choice-dependent quantities use valid choices, with their denominators recorded. Fraction captured divides mean selection gain by mean oracle gain on those same triples. Within-triple Spearman omits tied constant vectors or missing forecasts. The three position metrics sum to one among valid choices.

## Intervals

`scripts/statistics_grid.py:resample` uses NumPy default_rng(11212026) for 2,000 bootstrap samples over items (triples for D). Matched arms use the same item order and bootstrap indices. Intervals use the 2.5th and 97.5th percentiles of finite replicates. Missing or degenerate point estimates have null intervals. Denominators and bootstrap arrays are retained. Unmeasured cells use method_id `unmeasured`, null values and n = 0.

## QA-pretest-unconstrained

The answer-tag pretest parsed 90 of 768 responses and rejected complete, explicit choices. The replacement uses the same 768 fixed validation items and the same estimate, interval and tie rules. Each prompt presents only the original question and options in Tulu chat format. Use the fixed assistant prefix “The answer is” and compare the log probabilities of each space-prefixed candidate letter. The answer is the highest-likelihood candidate. Score one forward pass of the unmodified DPO model in BF16. Save prompts, every candidate probability in log space and the selected letter. There is no tag request. The code and this definition were committed before running the replacement. The original tagged pretest remains available. Command: `.venv-train/bin/python scripts/unconstrained_qa.py`.
