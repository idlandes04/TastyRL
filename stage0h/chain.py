"""Stage one immutable 32B release in anonymous RAM at a time."""

from pathlib import Path
import sys
import subprocess
from stage_release import staged


def run(label, folder, phase):
    path = Path("stage0h/logs") / f"{label}-{phase}.log"
    with path.open("a") as log:
        subprocess.run(
            [sys.executable, "-u", "stage0h/run_h.py", label, str(folder), phase],
            stdout=log,
            stderr=subprocess.STDOUT,
            check=True,
        )


def main():
    for label, phases in (
        ("32B-DPO", ["sizing"]),
        ("32B-Instruct", ["sizing", "reference", "limited"]),
        ("32B-DPO", ["reference", "limited"]),
    ):
        pending = [
            phase
            for phase in phases
            if not Path(f"stage0h/{label}-{phase}.done").exists()
        ]
        if not pending:
            continue
        with staged(label) as folder:
            for phase in pending:
                run(label, folder, phase)
    subprocess.run([sys.executable, "stage0h/analyze.py"], check=True)
    subprocess.run(
        [
            "/home/isaac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python",
            "stage0h/report.py",
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
