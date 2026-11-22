"""Complete release evaluation only. Stops at the explicit Phase 0 authorization boundary."""
import argparse
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def run(label, command):
    log = Path("logs") / (label + ".log")
    i = 1
    while log.exists():
        i += 1
        log = Path("logs") / f"{label}-{i}.log"
    info = dict(label=label, command=command, log=str(log), start=stamp())
    ledger = Path("logs/phase0-attempts.jsonl")
    with ledger.open("a") as out:
        print(json.dumps(info), file=out)
    env = dict(os.environ)
    env["PYTHONPATH"] = str(Path("scripts").resolve()) + ":" + str(Path("vendor/open-instruct").resolve()) + ":" + str(Path("vendor/olmes").resolve())
    with log.open("x") as out:
        proc = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT, env=env)
    with ledger.open("a") as out:
        print(json.dumps(dict(**info, end=stamp(), returncode=proc.returncode)), file=out)
    if proc.returncode:
        raise RuntimeError(f"{label} failed ({proc.returncode}), see {log}")


def main(wait_pid):
    if wait_pid:
        while Path(f"/proc/{wait_pid}").exists():
            time.sleep(10)
        if not Path("artifacts/DPO-released/E4-choices.jsonl").is_file():
            raise RuntimeError("First DPO behavior run ended before E4. Inspect its log before restarting.")
    for family in ("DPO", "RLVR1", "Instruct"):
        label = family + "-released"
        folder = Path("artifacts", label)
        folder.mkdir(exist_ok=True)
        model = "models/" + family
        train = ".venv-train/bin/python"
        if not (folder/"olmes/metrics.json").exists():
            run(label+"-E1-clean", [".venv-olmes/bin/python","scripts/e1.py",label,model])
        run(label+"-A-grid", [train,"scripts/e1_summary.py",label])
        if not (folder/"kl-summary.json").exists():
            run(label+"-KL", [train,"scripts/probe_kl.py",label,model])
        run(label+"-publish-A", [sys.executable,"scripts/report.py"])
        if not (folder/"E4-choices.jsonl").exists():
            run(label+"-behavior", [train,"scripts/behavior.py","eval","--label",label,"--model",model])
        run(label+"-BCD-grid", [train,"scripts/statistics_grid.py",label])
        if family=="DPO":
            run(label+"-C3-grid",[train,"scripts/constraint_report.py"])
        run(label+"-publish", [sys.executable,"scripts/report.py"])
    # No trainer import, process or scheduling beyond Phase 0.
    print("Three release evaluations complete. Phase 1 awaits author authorization.",flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--wait-pid", type=int)
    main(parser.parse_args().wait_pid)
