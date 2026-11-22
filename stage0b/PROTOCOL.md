# Experiment 1b stage 0 numerics

Both updated models are disposable optimizer tests, never inputs to scientific inference. Measure every parameter including the untied token embeddings. Use 20 optimizer steps, AdamW8bit, effective weight decay zero, LR 2e-6, a BF16 working model and FP32 ZeRO-2 master weights. All measurements start from the same released RLVR1 checkpoint. Compare both master and effective BF16 values with the on-disk start. Log device memory and times.

The first diagnostic uses 2,560 GSM8K train question/solution pairs sampled uniformly without replacement with seed 11222026. Each optimizer update covers 128 examples. Training uses teacher forcing on solution tokens with masks for question and padding. It is an optimizer test, not a GRPO throughput measurement.

The second diagnostic uses a single uniform draw of 10,240 existing Tulu OLMo-2 SFT training documents across all six shards, same seed, first 384 tokens per document, next-token prediction, 512 documents per optimizer update. No selection on tokens, gradients or measured outcomes. Report the arithmetic and broader-vocabulary results separately. Never change weight decay to produce apparent movement. Stop if neither test reaches 90 percent of all actual master values.
