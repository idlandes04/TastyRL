"""Execute one complete run and score exactly its six specified snapshots."""

import argparse
import fcntl
import json
from pathlib import Path
import subprocess
import sys
from milestones import export
from steps import summarize
from protocol import ROOT


def gpu_command(args, log):
    with Path(".t/gpu-1b.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with log.open("a") as stream:
            subprocess.run(args, stdout=stream, stderr=subprocess.STDOUT, check=True)


def full(label, arm, seed, lr, proxy, fallback=False):
    out = ROOT / "runs" / label
    logs = ROOT / "logs"
    training = [
        sys.executable,
        "-u",
        "experiment1b/run.py",
        label,
        arm,
        str(seed),
        str(lr),
    ]
    if fallback:
        training.append("--fallback")
    if not (out / "attempt.json").exists():
        gpu_command(training, logs / (label + "-driver.log"))
    meta = json.loads((out / "attempt.json").read_text())
    assert (
        meta["arm"],
        meta["seed"],
        meta["lr"],
        meta["fallback"],
        meta.get("returncode"),
    ) == (arm, seed, lr, fallback, 0), meta
    start = ROOT / "baselines" / ("DPO" if arm[0] == "A" else "RLVR1")
    for step in (50, 100, 150, 200, 250, 300):
        model = (
            out / "weights"
            if step == 300
            else out / "weights_checkpoints" / f"step_{step}"
        )
        assert model.joinpath("config.json").exists()
        gpu_command(
            [
                sys.executable,
                "-u",
                "experiment1b/evaluation.py",
                str(model),
                str(out),
                str(seed),
                str(step),
            ],
            logs / (label + "-eval.log"),
        )
    summarize(out)
    export(out, start, proxy)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("label")
    p.add_argument("arm")
    p.add_argument("seed", type=int)
    p.add_argument("lr", type=float)
    p.add_argument("--proxy-cells", required=True)
    p.add_argument("--fallback", action="store_true")
    a = p.parse_args()
    full(
        a.label,
        a.arm,
        a.seed,
        a.lr,
        set(map(int, a.proxy_cells.split(","))),
        a.fallback,
    )
