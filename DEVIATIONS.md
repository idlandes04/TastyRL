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
