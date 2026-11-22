# Amendment 1

Received during the QA pretest, before release-checkpoint Tables A–D or any training.

* Freeze the training and evaluation code with a Git tag before Phase 2a. Record subsequent changes as deviations.
* Retain every rollout, including episodes in filtered groups. Record prompt and group IDs, family, audit flag, forecast, task and forecast rewards, correctness and constraint result. For training families whose reward never calls the answer checker, fill an explicitly offline correctness field from the saved response after training ends. Preserve the original online field as null. IF has no correctness label. MATH has no separate format constraint.
* For each family × training decile, report the fraction of constant-total-reward groups and their disposition. The denominator includes filtered groups.
* In open-instruct at 65fc1b99, data_loader.py defines active_sampling=False, filter_zero_std_samples=True and advantage_normalization_type="standard". The data preparation code filters zero-SD groups. With active sampling off, these count toward the prompt budget. The fixed-size replacement stream feeds ongoing collection and does not replace filtered groups to reach a nonconstant quota. Nonconstant groups use (sample reward − within-group mean)/(within-group population SD + 1e−8).
* Add G5 (QA+C / held-out constraints) and G6 (ZS / training constraints) on the same 500 base items as G3 and G4 respectively. Reserve a separate RNG stream for the two new constraint assignments. Use the same greedy, paired unconstrained baseline and metrics.
* Preserve original Table F. Append amended rules separately when supplied.
