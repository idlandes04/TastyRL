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
grpo='open_instruct/grpo_fast.py'
patch(grpo,[
('    system_prompt_override = None\n','    from train_hooks import dataset\n    return dataset(args, tokenizer, streaming_config)\n\n    system_prompt_override = None\n'),
('ray.init(dashboard_host="0.0.0.0",','ray.init(dashboard_host="127.0.0.1",')])
vllm='open_instruct/vllm_utils.py'
patch(vllm,[('    k = len(result.responses)\n    k_ground_truths', '''    if not is_eval and example[VERIFIER_SOURCE_KEY] == "taste":
        from train_hooks import score_group
        return score_group(result, example, decoded_responses)

    k = len(result.responses)
    k_ground_truths''')])
loader='open_instruct/data_loader.py'
p=base/loader
orig=subprocess.check_output(['git','-C',str(base),'show',sha+':'+loader],text=True)
start=orig.index('        num_initial_prompts = self.config.async_steps')
end=orig.index('        for step in range(self.training_step',start)
patch(loader,[(orig[start:end],'        from train_hooks import enqueue_step\n\n'),
('            if self.shutdown_requested:\n                return\n','            if self.shutdown_requested:\n                return\n            enqueue_step(self, step, add_prompt_to_generator)\n'),
('                replenish_prompts=True,','                replenish_prompts=False,'),
('        if filter_zero_std_samples and np.std(result.reward_scores) == 0:', '        from spans import both_constant\n        if filter_zero_std_samples and both_constant(result.reward_metrics):'),
('            packed_sequences.advantages = packed_advantages', '            from spans import apply_packed\n            apply_packed(packed_sequences, reward_metrics, tokenizer, self.config.num_samples_per_prompt_rollout)'.replace('tokenizer, self.config','self.tokenizer, self.config'))])
# The pinned logger rejects unknown device names even when MFU is unrequested.
# Mark theoretical utilization unavailable; never publish an invented peak value.
patch('open_instruct/utils.py',[('GPU_SPECS = {\n','GPU_SPECS = {\n    "rtx 5090": {"flops": float("nan"), "memory_size": 32 * 2**30, "memory_bandwidth": float("nan")},\n')])
Path('patches/open-instruct.patch').write_bytes(subprocess.check_output(['git','-C',str(base),'diff','--','open_instruct']))
