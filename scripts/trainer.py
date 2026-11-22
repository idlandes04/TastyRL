"""Run one published full-weight GRPO stage. Call only in an authorized training phase."""
import argparse
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]


def command(arm,seed,steps,learning_rate,folder,state_freq):
    checkpoint=str(ROOT/"models/DPO")
    args=[str(ROOT/".venv-train/bin/python"),str(ROOT/"vendor/open-instruct/open_instruct/grpo_fast.py"),
          "--exp_name",f"taste_{arm}_s{seed}","--seed",str(seed),"--output_dir",str(folder/"weights"),
          "--model_name_or_path",checkpoint,"--tokenizer_name_or_path",checkpoint,"--add_bos","--chat_template_name","tulu",
          "--apply_verifiable_reward","true","--verification_reward","10","--remap_verifier","ifeval=ifeval_old",
          "--dataset_mixer_list","allenai/RLVR-GSM-MATH-IF-Mixed-Constraints","1.0","--dataset_mixer_list_splits","train",
          "--num_unique_prompts_rollout","32","--num_samples_per_prompt_rollout","8","--total_episodes",str(steps*256),
          "--max_prompt_token_length","2048","--response_length","512","--stop_strings","</answer>","--temperature","1.0",
          "--learning_rate",str(learning_rate),"--lr_scheduler_type","constant","--beta","0.01","--kl_estimator","3",
          "--num_epochs","1","--num_mini_batches","2","--pack_length","2560","--per_device_train_batch_size","1",
          "--gradient_checkpointing","--deepspeed_stage","2","--deepspeed_zpg","12","--num_learners_per_node","1",
          "--vllm_num_engines","1","--vllm_tensor_parallel_size","1","--vllm_sync_backend","gloo","--vllm_enforce_eager",
          "--vllm_gpu_memory_utilization","0.3","--single_gpu_mode","--push_to_hub","false","--save_freq","-1",
          "--local_eval_every","5"]
    if state_freq:
        args+=["--checkpoint_state_freq",str(state_freq),"--checkpoint_state_dir",str(folder/"native-state")]
    return args


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("label")
    cli.add_argument("--arm",choices=["C","F","A","FA","O"],required=True)
    cli.add_argument("--seed",type=int,required=True)
    cli.add_argument("--steps",type=int,required=True)
    cli.add_argument("--learning-rate",type=float,default=2e-6)
    cli.add_argument("--state-freq",type=int,default=0)
    cli.add_argument("--resume",action="store_true")
    cli.add_argument("--print-command",action="store_true")
    opts=cli.parse_args()
    if not opts.label.replace("-","").isalnum() or opts.steps<=0:cli.error("Invalid label or step count")
    folder=ROOT/"runs"/opts.label
    args=command(opts.arm,opts.seed,opts.steps,opts.learning_rate,folder,opts.state_freq)
    if opts.print_command:
        import shlex
        print(shlex.join(args));return
    if not (ROOT/"evidence/phase0-complete.json").exists():
        cli.error("The release-checkpoint evaluation must be delivered before Phase 1")
    gate_path=ROOT/"evidence/a4/go.json"
    if not gate_path.is_file() or not json.loads(gate_path.read_text())["proceed"]:
        cli.error("Amendment 4 conditional go is required")
    if opts.resume:
        if not (folder/"native-state/latest").exists():cli.error("Missing native resume state")
    elif folder.exists():
        cli.error("Use a new attempt label to preserve the original attempt")
    folder.mkdir(parents=True,exist_ok=opts.resume)
    env=dict(os.environ)
    env.update(PYTHONPATH=f"{ROOT}/scripts:{ROOT}/vendor/open-instruct", PATH=f"{ROOT}/.venv-train/bin:"+env["PATH"],
               TASTY_ARM=opts.arm,TASTY_SEED=str(opts.seed),TASTY_RUN=opts.label,TASTY_RUN_DIR=str(folder),
               VLLM_ALLOW_INSECURE_SERIALIZATION="1",VLLM_DISABLE_COMPILE_CACHE="1",VLLM_USE_V1="1",
               OMP_NUM_THREADS="1",RAY_USAGE_STATS_ENABLED="0",HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",
               TORCH_EXTENSIONS_DIR=str(ROOT/".local/cache/torch-extensions"),
               WANDB_DIR=str(ROOT/".local/wandb"),WANDB_MODE="disabled",CUDA_VISIBLE_DEVICES="0")
    if "TASTY_ROOT" not in env:cli.error("Source scripts/env.sh to put runtime caches inside TastyRL")
    def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
    meta=dict(label=opts.label,arm=opts.arm,seed=opts.seed,steps=opts.steps,episode_target=256*opts.steps,
              learning_rate=opts.learning_rate,resume=opts.resume,command=args,
              project_commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
              start=now(),upstream=Path("evidence/open-instruct.sha").read_text().strip())
    tag=f"to-{opts.steps}"; ledger=ROOT/"logs/training-attempts.jsonl"
    with ledger.open("a") as log:print(json.dumps(meta),file=log)
    start=time.monotonic()
    with (folder/f"{tag}-gpu.csv").open("x") as gpu,(folder/f"{tag}.log").open("x") as output:
        sampler=subprocess.Popen(["nvidia-smi","--query-gpu=timestamp,memory.used,memory.total,utilization.gpu","--format=csv,noheader,nounits","-l","1"],stdout=gpu,env=env)
        try:
            result=subprocess.run(args,env=env,cwd=ROOT,stdout=output,stderr=subprocess.STDOUT)
        finally:
            sampler.terminate();sampler.wait()
    rows=(folder/f"{tag}-gpu.csv").read_text().splitlines()
    meta.update(end=now(),wall_seconds=time.monotonic()-start,exit_code=result.returncode,
                peak_device_MiB=max(int(r.split(",")[1]) for r in rows) if rows else None)
    (folder/f"{tag}-run.json").write_text(json.dumps(meta,indent=2)+"\n")
    with ledger.open("a") as log:print(json.dumps(meta),file=log)
    sys.exit(result.returncode)
if __name__=="__main__":main()
