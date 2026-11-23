"""Run one prespecified 300-step pilot, confirmatory, or repair arm and record the attempt."""

import argparse
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from protocol import ARMS
from trainer import command

ROOT = Path.cwd()
NATIVE = ROOT / "vendor" / "open-instruct-1b"


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("label")
    p.add_argument("arm", choices=sorted(ARMS))
    p.add_argument("seed", type=int)
    p.add_argument("lr", type=float, choices=[5e-7, 2e-6])
    p.add_argument("--fallback", action="store_true")
    p.add_argument("--show", action="store_true")
    opts = p.parse_args()
    if not opts.label.replace("-", "").isalnum():
        p.error("invalid attempt label")
    base = ROOT / "experiment1b" / "runs" / opts.label
    ckpt = ROOT / "models" / ("DPO" if opts.arm[0] == "A" else "RLVR1")
    args = command(opts.arm, opts.seed, 300, opts.lr, base, 0)
    args[1] = str(NATIVE / "open_instruct" / "grpo_fast.py")
    for flag, value in {
        "--model_name_or_path": ckpt,
        "--tokenizer_name_or_path": ckpt,
        "--verification_reward": 1,
        "--save_freq": 50,
    }.items():
        args[args.index(flag) + 1] = str(value)
    args += [
        "--attn_implementation",
        "sdpa",
        "--active_sampling",
        "false",
        "--warmup_ratio",
        "0.0",
    ]
    env = dict(os.environ)
    env.update(
        PYTHONPATH=os.pathsep.join(
            str(ROOT / x)
            for x in (
                "experiment1b",
                "stage0d",
                "stage0c",
                "stage0b",
                "scripts",
                "vendor/open-instruct-1b",
            )
        ),
        PATH=str(ROOT / ".venv-train/bin") + ":" + env["PATH"],
        TASTY_ARM=opts.arm,
        TASTY_SEED=str(opts.seed),
        TASTY_RUN=opts.label,
        TASTY_RUN_DIR=str(base),
        TASTY_FALLBACK=str(int(opts.fallback)),
        VLLM_ALLOW_INSECURE_SERIALIZATION="1",
        VLLM_DISABLE_COMPILE_CACHE="1",
        VLLM_USE_V1="1",
        OMP_NUM_THREADS="1",
        RAY_USAGE_STATS_ENABLED="0",
        HF_HUB_OFFLINE="1",
        TRANSFORMERS_OFFLINE="1",
        TORCH_EXTENSIONS_DIR=str(ROOT / ".local/cache/torch-extensions"),
        WANDB_DIR=str(ROOT / ".local/wandb"),
        WANDB_MODE="disabled",
        CUDA_VISIBLE_DEVICES="0",
        NVIDIA_TF32_OVERRIDE="0",
        TRITON_F32_DEFAULT="ieee",
        VLLM_ATTENTION_BACKEND="TRITON_ATTN",
    )
    if opts.show:
        import shlex

        print(shlex.join(args))
        return
    assert "TASTY_ROOT" in env
    assert (
        subprocess.check_output(
            ["git", "-C", str(NATIVE), "rev-parse", "HEAD"], text=True
        ).strip()
        == "65fc1b9998337bd158c88d75ab3354885f0d78c4"
    )
    assert (
        subprocess.check_output(["git", "-C", str(NATIVE), "diff"])
        == (ROOT / "experiment1b/open-instruct.patch").read_bytes()
    )
    base.mkdir(parents=True, exist_ok=False)
    meta = dict(
        start=utc(),
        arm=opts.arm,
        seed=opts.seed,
        fallback=opts.fallback,
        lr=opts.lr,
        command=args,
        project_commit=subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True
        ).strip(),
    )
    meta_file = base / "attempt.json"
    meta_file.write_text(json.dumps(meta, indent=2) + "\n")
    begin = time.monotonic()
    with (base / "stdout.log").open("xb") as log, (base / "gpu.csv").open("xb") as gpu:
        sampler = subprocess.Popen(
            [
                "nvidia-smi",
                "--query-gpu=timestamp,memory.used,utilization.gpu",
                "--format=csv,noheader,nounits",
                "-l",
                "2",
            ],
            stdout=gpu,
        )
        try:
            proc = subprocess.run(args, env=env, stdout=log, stderr=subprocess.STDOUT)
        finally:
            sampler.terminate()
            sampler.wait()
    meta.update(
        end=utc(), returncode=proc.returncode, wall_seconds=time.monotonic() - begin
    )
    meta_file.write_text(json.dumps(meta, indent=2) + "\n")
    sys.exit(proc.returncode)


if __name__ == "__main__":
    main()
