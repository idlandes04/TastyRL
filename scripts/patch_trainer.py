"""Install minimal hooks in the pinned private clone; store a reproducible unified diff."""
from pathlib import Path
import subprocess
base=Path('vendor/open-instruct')
sha=Path('evidence/open-instruct.sha').read_text().strip()
def patch(file,edits):
    p=base/file
    orig=subprocess.check_output(['git','-C',str(base),'show',sha+':'+file],text=True)
    s=orig
    for a,b in edits:
        if s.count(a)!=1:raise RuntimeError((file,a[:80],s.count(a)))
        s=s.replace(a,b)
    if p.read_text() not in (s,orig) and not Path('patches/open-instruct.patch').exists():raise RuntimeError(f'Unrecognized local modifications to {p}')
    p.write_text(s)
patch('open_instruct/data_types.py',[('    prompt_id: str\n    is_eval: bool = False','    prompt_id: str\n    is_eval: bool = False\n    sample_stream: tuple[int,int,int] | None = None')])
grpo='open_instruct/grpo_fast.py'
patch(grpo,[
('    system_prompt_override = None\n','    from train_hooks import dataset\n    return dataset(args, tokenizer, streaming_config)\n\n    system_prompt_override = None\n'),
('        checkpoint_path = os.path.join(args.checkpoint_state_dir, "global_0", "state.pt")\n        if os.path.exists(checkpoint_path):\n            checkpoint_state = torch.load(checkpoint_path, map_location="cpu", weights_only=False)\n            logger.info(f"Loaded checkpoint state from {checkpoint_path}")', '        from train_hooks import load_driver_state\n        checkpoint_state = load_driver_state(args.checkpoint_state_dir)\n        if checkpoint_state:\n            logger.info(f"Loaded native client state from {args.checkpoint_state_dir}")'),
('    logger.info("======== ✅ model update group setup successfully =========")','    logger.info("======== ✅ model update group setup successfully =========")\n    if data_prep_actor_state is not None:\n        assert resume_training_step == data_prep_actor_state["training_step"] + 1\n        ray.get([m.broadcast_to_vllm.remote() for m in policy_group.models])\n        ray.get(_data_prep_actor.allow_generation.remote())'),
('ray.init(dashboard_host="0.0.0.0",','ray.init(dashboard_host="127.0.0.1",')])
vllm='open_instruct/vllm_utils.py'
patch(vllm,[('        sub_sampling_params = dataclasses.replace(sampling_params, seed=seed)', '        if request.sample_stream is not None:\n            from sample_stream import sample_seed\n            seed = sample_seed(*request.sample_stream, j)\n        sub_sampling_params = dataclasses.replace(sampling_params, seed=seed)'),('    k = len(result.responses)\n    k_ground_truths', '''    if not is_eval and example[VERIFIER_SOURCE_KEY] == "taste":
        from train_hooks import score_group
        return score_group(result, example, decoded_responses)

    k = len(result.responses)
    k_ground_truths''')])
loader='open_instruct/data_loader.py'
p=base/loader
orig=subprocess.check_output(['git','-C',str(base),'show',sha+':'+loader],text=True)
start=orig.index('        num_initial_prompts = self.config.async_steps')
end=orig.index('        for step in range(self.training_step',start)
patch(loader,[('            prompt_id=f"{epoch_number}_{index}",','            prompt_id=f"{epoch_number}_{index}",\n            sample_stream=example.get("_taste_stream"),'),(orig[start:end],'        from train_hooks import enqueue_step\n        self.generation_ready.wait()\n\n'),
('        self._prep_future = self._executor.submit(self._data_preparation_loop)','        self.generation_ready = threading.Event()\n        if initial_state is None:\n            self.generation_ready.set()\n        self._prep_future = self._executor.submit(self._data_preparation_loop)\n\n    def allow_generation(self):\n        self.generation_ready.set()'),
('            if self.shutdown_requested:\n                return\n','            if self.shutdown_requested:\n                return\n            enqueue_step(self, step, add_prompt_to_generator)\n'),
('            result, batch, reward_metrics, batch_stats = accumulate_inference_batches(\n                self.inference_results_Q,', '            from train_hooks import OrderedResults\n            ordered_results = OrderedResults(self.inference_results_Q, step*self.global_batch_size, self.global_batch_size)\n            result, batch, reward_metrics, batch_stats = accumulate_inference_batches(\n                ordered_results,'),
('                replenish_prompts=True,','                replenish_prompts=False,'),
('        if filter_zero_std_samples and np.std(result.reward_scores) == 0:', '        from spans import both_constant\n        if filter_zero_std_samples and both_constant(result.reward_metrics):'),
('            packed_sequences.advantages = packed_advantages', '            from spans import apply_packed\n            apply_packed(packed_sequences, reward_metrics, tokenizer, self.config.num_samples_per_prompt_rollout)'.replace('tokenizer, self.config','self.tokenizer, self.config'))])
# The pinned logger rejects unknown device names even when MFU is unrequested.
# Mark theoretical utilization unavailable; never publish an invented peak value.
patch('open_instruct/utils.py',[('GPU_SPECS = {\n','GPU_SPECS = {\n    "rtx 5090": {"flops": float("nan"), "memory_size": 32 * 2**30, "memory_bandwidth": float("nan")},\n')])
from patch_alternation import install
install(base)
Path('patches/open-instruct.patch').write_bytes(subprocess.check_output(['git','-C',str(base),'diff','--','open_instruct']))
