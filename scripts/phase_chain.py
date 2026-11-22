"""Run the frozen design on the one local GPU, publishing each complete row."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from atomic_io import json_write
from report import main as report

TRAIN=".venv-train/bin/python"
SMALL=".venv/bin/python"
EVIDENCE=Path("evidence/a4")
TAG="experiment-1-pre-phase-2a"

def call(*command):
    subprocess.run([str(c) for c in command],check=True)

def publish(message):
    Path("evidence/status.md").write_text(message+"\n")
    report()
    print(message,flush=True)
    call("git","add","--","RESULTS.md","results.json","evidence","logs","artifacts","runs","archive","RUNS.md","METHODS.md","DEVIATIONS.md")
    if subprocess.run(["git","diff","--cached","--quiet"]).returncode==1:
        call("git","commit","-qm",message[:120])

def protocol(phase):
    with Path("logs",f"phase{phase}-protocol.log").open("w") as log:
        subprocess.run([SMALL,"scripts/recheck_protocol.py",phase],check=True,stdout=log)

def record(message):
    with Path("RUNS.md").open("a") as f: print("\n"+message,file=f)

def result(path):
    return json.loads(path.read_text())

def freeze(attempt):
    from phase1_budget import main as budget_from_run
    if (EVIDENCE/"tag.json").exists():
        frozen=result(EVIDENCE/"tag.json")
        commit=subprocess.check_output(["git","rev-parse",TAG+"^{}"],text=True).strip()
        b=result(EVIDENCE/"budget.json")
        assert frozen=={"tag":TAG,"commit":commit} and b["throughput_attempt"]==attempt
        return b
    budget_from_run(Path("runs",attempt))
    b=result(EVIDENCE/"budget.json");hours=b["expected_training_hours"]
    if not (Path("runs",attempt)/"full-weight-check.json").exists():
        call(TRAIN,"scripts/discard_weights.py",Path("runs",attempt))
    # Publish the discard separately from all seven scientific arms.
    call(TRAIN,"scripts/training_report.py",Path("runs",attempt),attempt,50)
    weights=Path("runs",attempt,"weights")
    if not attempt.startswith("throughput-") or weights.is_symlink():
        raise ValueError("Unexpected discard directory")
    if weights.is_dir():
        import hashlib
        hashes={}
        for item in weights.rglob("*"):
            if item.is_file():
                with item.open("rb") as stream:
                    hashes[str(item.relative_to(weights))]=hashlib.file_digest(stream,"sha256").hexdigest()
        json_write(weights.parent/"discarded-weights-sha256.json",hashes)
        shutil.rmtree(weights)
    # Original release evaluations provide a planning anchor. Amended behavioral
    # tasks differ, so wall times for the upcoming evaluations are estimates.
    eval_hours=.6
    estimates=dict(estimated_hours={"2a":2*(hours+eval_hours),
        "2b_pass":5*(hours+eval_hours),"2b_fail":7*hours+3*eval_hours,"3":1.},
        estimated_eval_hours_per_checkpoint=eval_hours,training_hours_per_B=hours)
    json_write(EVIDENCE/"eta.json",estimates)
    record(f"Discarded {attempt}: 50 completed steps, 12,800 episodes, {b['wall_seconds']:.1f} seconds. No weights from it are used by any arm.")
    publish(f"Phase 1 complete. {b['seconds_per_step']:.2f} s/step, B={b['steps']} steps and {b['episodes']} episodes per run. Estimated training time {hours:.2f} hours per B. Phase ETAs in evidence/a4/eta.json.")
    if subprocess.run(["git","status","--porcelain"],capture_output=True,text=True,check=True).stdout.strip():
        raise RuntimeError("Commit working tree before tagging Phase 2a")
    call("git","tag","-a",TAG,"-m","Training and evaluation code before Phase 2a")
    sha=subprocess.check_output(["git","rev-parse",TAG+"^{}"],text=True).strip()
    json_write(EVIDENCE/"tag.json",dict(tag=TAG,commit=sha))
    publish(f"Pre-Phase 2a code tag {TAG} at {sha}.")
    return b

def train(label,steps,lr,keep_state=False,resume=False,attempt=None):
    arm,seed=label.split("-s")
    attempt=attempt or label
    folder=Path("runs",attempt)
    cmd=[SMALL,"scripts/trainer.py",attempt,"--arm",arm,"--seed",seed,"--steps",steps,"--learning-rate",lr]
    if resume:cmd.append("--resume")
    if keep_state or resume:cmd.extend(["--state-freq",steps+1 if resume else steps])
    receipt_path=folder/f"to-{steps}-run.json"
    if receipt_path.is_file():
        receipt=result(receipt_path)
        if receipt["exit_code"] or (receipt["arm"],receipt["seed"],receipt["learning_rate"])!=(arm,int(seed),lr):
            raise RuntimeError(f"Cannot reuse {receipt_path}")
        configs=sorted((folder/"weights").glob("*/config.json"),key=lambda p:p.stat().st_mtime_ns)
        if (folder/f"summary-{steps}"/"training-summary.json").is_file():
            return configs[-1].parent,folder/f"summary-{steps}"
    else:
        record(f"{label}, {steps} steps, LR {lr:g}, full-weight {'native resume' if resume else 'DPO start'}. Run directory {folder}.")
        call(*cmd)
    call(TRAIN,"scripts/training_report.py",folder,label,steps)
    receipt=result(folder/f"to-{steps}-run.json")
    record(f"{label}, {steps} steps completed in {receipt['wall_seconds']:.1f} seconds, whole-device peak {receipt['peak_device_MiB']} MiB.")
    publish(f"{label} completed {steps} steps. Table E updated. Final evaluation pending.")
    configs=sorted((folder/"weights").glob("*/config.json"),key=lambda p:p.stat().st_mtime_ns)
    if not configs:raise FileNotFoundError(f"No final model in {folder}")
    return configs[-1].parent,folder/f"summary-{steps}"

def evaluate(label,model):
    root=Path("artifacts",label)
    marker=root/"evaluation-complete.json"
    if marker.is_file():
        assert result(marker)["model"]==str(model.resolve())
        return
    call(SMALL,"scripts/evaluate_run.py",label,model)
    assert len(result(root/"e1-summary.json"))==6 and (root/"behavior-bootstrap.npz").is_file()
    json_write(marker,dict(model=str(model.resolve())))
    publish(f"{label} final evaluation complete. Tables A through E updated.")

def run(attempt):
    b=freeze(attempt)
    if (EVIDENCE/"movement-gate.json").exists():
        gate=result(EVIDENCE/"movement-gate.json")
        return remainder(b["steps"],gate["learning_rate"],gate["control_attempt"],gate)
    protocol("2a")
    steps=b["steps"];lr=2e-6;control_attempt="C-s1"
    model,summary=train("C-s1",steps,lr,keep_state=True)
    # Collapse is operationalized before any trained checkpoint evaluation.
    # Use only prefilter control reward, in all four trained families.
    from math import isfinite
    def collapse(summary):
        trace=result(summary/"curves.json")
        sums=[sum(r['mean_reward']*r['n'] for r in trace if r['step']==s)/sum(r['n'] for r in trace if r['step']==s) for s in range(1,steps+1)]
        k=steps//10
        return (not all(map(isfinite,sums))) or (sum(sums[:k])>0 and all(sum(sums[j:j+k]) < .5*sum(sums[:k]) for j in (steps-2*k,steps-k)))
    if collapse(summary):
        record("C-s1 triggered the one permitted learning-rate restart on its training reward alone. Both final deciles were below half the initial mean or the curve was nonfinite.")
        control_attempt="C-s1-restart";lr/=2
        archive=Path("archive/stability-restart");archive.mkdir(parents=True,exist_ok=True)
        if not (archive/"C-s1").exists():shutil.move("artifacts/C-s1",archive/"C-s1")
        model,summary=train("C-s1",steps,lr,keep_state=True,attempt=control_attempt)
    else:
        record("Control training reward passed the pre-evaluation stability check. Retained the predeclared learning rate.")
    evaluate("C-s1",model)
    fa_model,_=train("FA-s1",steps,lr,keep_state=True)
    evaluate("FA-s1",fa_model)
    gate=result(summary/"gate.json")
    json_write(EVIDENCE/"movement-gate.json",dict(**gate,steps=steps,control_attempt=control_attempt,learning_rate=lr))
    text=", ".join(f"{k} {v['change']:+.4f}" for k,v in gate["levels"].items())
    publish(f"Movement gate {'passed' if gate['passes'] else 'failed'} at B={steps}. C-s1 prefilter changes: {text}.")
    remainder(steps,lr,control_attempt,gate)

def compact_finished_state(folder,source):
    # The gate has settled this run's resumption. Keep all native state bytes
    # recoverable and leave the final HF checkpoint directly loadable.
    if shutil.disk_usage(".").free >= 20*(2**30):return
    model=result(source/"checkpoint-source.json")["model"]
    for native in Path("runs",folder,"native-state").glob("global_step*/*model_states.pt"):
        call(TRAIN,"scripts/native_archive.py","compact",native,model)

def remainder(steps,lr,control_attempt,gate):
    protocol("2b")
    if gate["passes"]:
        compact_finished_state(control_attempt,Path("artifacts/C-s1"))
        compact_finished_state("FA-s1",Path("artifacts/FA-s1"))
        for label in ("C-s2","F-s1","A-s1","FA-s2","O-s1"):
            model,_=train(label,steps,lr)
            evaluate(label,model)
    else:
        archive=Path("archive/budget-B");archive.mkdir(parents=True,exist_ok=True)
        for filename in ("RESULTS.md","results.json"):
            if not (archive/filename).exists():shutil.copy2(filename,archive/filename)
        for label,attempt in (("C-s1",control_attempt),("FA-s1","FA-s1")):
            if not (archive/label).exists():shutil.move(Path("artifacts",label),archive/label)
            model,_=train(label,3*steps,lr,resume=True,attempt=attempt)
            evaluate(label,model)
            compact_finished_state(attempt,archive/label)
        model,_=train("C-s2",3*steps,lr)
        evaluate("C-s2",model)
        record("Reduced design: F-s1, A-s1, FA-s2 and O-s1 were not run.")
    protocol("3")
    call(TRAIN,"scripts/verdicts.py","--design","full" if gate["passes"] else "reduced")
    publish("Experiment complete. Original and pilot-level verdicts and health checks are in RESULTS.md.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("throughput_attempt")
    args=parser.parse_args()
    if not os.environ.get("TASTY_ROOT"):sys.exit("Source scripts/env.sh before running")
    run(args.throughput_attempt)
