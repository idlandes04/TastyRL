"""Schedule frozen grid cells during Stage 0g host-only downloads."""

import fcntl
import json
from pathlib import Path
import subprocess
import sys
import time

root = Path("experiment1b")


def main():
    while not (Path("stage0g") / "13B-RLVR1-summary.json").exists():
        time.sleep(30)
    for ckpt in ("RLVR1", "DPO"):
        out = root / "baselines" / ckpt
        out.mkdir(parents=True, exist_ok=True)
        for cell in range(1, 24):
            path = out / "eval-0.jsonl"
            existing = 0
            if path.exists():
                with path.open() as f:
                    for line in f:
                        row = json.loads(line)
                        if row["cell"] == cell:
                            existing += 1
            if existing == (200 if cell >= 22 else 300):
                continue
            with Path(".t/gpu-1b.lock").open("a") as lock:
                fcntl.flock(lock, fcntl.LOCK_EX)
                with (root / "logs" / (ckpt + "-baseline-grid.log")).open("a") as log:
                    subprocess.run(
                        [
                            sys.executable,
                            "-u",
                            "experiment1b/evaluation.py",
                            "models/" + ckpt,
                            str(out),
                            "0",
                            "0",
                            "--cells",
                            str(cell),
                        ],
                        stdout=log,
                        stderr=subprocess.STDOUT,
                        check=True,
                    )
            time.sleep(1)


if __name__ == "__main__":
    main()
