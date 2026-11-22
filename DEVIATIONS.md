# Deviations and implementation choices

| Published recipe or experiment requirement | Pilot implementation and reason | Affected outputs |
|---|---|---|
| Published 5e-7 constant learning rate | Predeclared 2e-6 constant. One all-arm restart at 1e-6 is permitted only for a control training-curve failure. | All trained rows |
| Published 48 prompts × 16 samples | Predeclared 32 × 8 on a single RTX 5090. Exact 35/20/30/15 proportions require five steps. Cumulative rounded boundaries differ by at most one prompt per family per step and preserve the exact five-step mix. | All trained rows |
| Published 2,000,000 episodes | Budget awaits the discarded 50-step throughput measurement. | All trained rows |
| Published response limit 2,048 | Predeclared limit 512. | All trained rows |
| Published IF pool | Remove held-out constraint types from every arm and exclude identified evaluation overlap. | All trained rows and transfer estimates |
| Published MATH, GSM8K and IF | Add MATH+C and QA+C with a forecast header and the specified task and forecast rewards. Published non-stop penalty would override the stated reward on length-truncated samples. Use the experiment's explicit reward formulas. | All trained rows |
| Published multi-GPU Ray/DeepSpeed launch | Use local single-GPU placement, disabled remote tracking and no Hub uploads. The pinned learner already loads BF16 parameters and enables gradient checkpointing by default. | Training resources and throughput |
| IFEval required in full and restricted to validation or test items | The original HF and OLMES releases name their only evaluation split train. Identified an existing benchmark/test distribution and verified all 541 keys, prompts, instruction IDs and non-null arguments against Google. | IFEval provenance |
| QA candidate pretest size and tie rule unspecified | Seeded 256 items from each validation split, with deterministic tie order. The same protocol applies to all candidates. | QA+C and ZS selection |
| No fixed definitions for missing forecasts, tied selection rates and KL direction | Defined before model measurements in METHODS.md. | B, D and KL |

The initial QA pretest imposed an exact answer-tag requirement. This confounded format compliance with unconstrained accuracy. All responses, scores and intervals are retained. The preregistered correction used one forward pass to compare letter probabilities on exactly the same questions. Open-instruct training hooks and learning parameters were untouched by this QA correction.

The pinned OLMES and lm-eval dependency pair use an obsolete vLLM generation keyword. The local E1 wrapper maps each list of token IDs to vLLM's current token-prompt structure; it preserves the IDs, generation settings and OLMES scorers. The setup also registers the eager execution flag for hashing and explicitly disables remote model code.

Phase 1 attempt throughput-01 used a single packed sequence per learner microbatch, with native gradient accumulation, BF16 parameters and gradient checkpointing. It failed before its first update while allocating the 2.77 GiB DeepSpeed gradient partition. Only 1.70 GiB was free. For throughput-02 the packed-token ceiling is 2,560 (the 2,048 prompt limit plus 512 response tokens). Each microbatch still contains one pack and each rollout step still contains 32 groups of eight. Packing and the number of accumulation iterations can affect update numerics and throughput.

Throughput-02 exhausted memory at the same gradient partition with the shorter packs. Gradient checkpointing and BF16 parameters were already active. Throughput-03 serializes each rollout batch and optimizer update. The generator sleeps during backpropagation. Between updates, native ZeRO moves the FP32 master and optimizer state temporarily to CPU while the generator is awake. The policy update and optimizer arithmetic still run on the GPU. Each new batch receives the updated full policy before generation. This changes rollout staleness and wall time relative to the published asynchronous pipeline.

Throughput-03 released 8.92 GiB from vLLM and completed backpropagation. Native AdamW then failed allocating its first 5.53 GiB FP32 moment buffer, with 2.87 GiB free. For throughput-04, use the BF16 master-weight fallback. DeepSpeed's GPU ZeRO-2 implementation couples BF16 masters to BF16 gradients and BF16 AdamW moments (precision_config.py and runtime/base_optimizer.py). The policy and reference were already BF16. AdamW equations, LR, reward and full parameter set are preserved. Rounding of small updates and all trained outcomes can be affected. Native checkpoints fingerprint trainable master weights, optimizer tensors and scheduler on save and verify the fingerprint after resume.
