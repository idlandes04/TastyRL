"""Evaluate a final full-weight run, writing each stage to the run register."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess

def run(cmd,label):
    log=Path("logs",label+".log")
    index=1
    while log.exists():
        index+=1;log=Path("logs",f"{label}-{index}.log")
    now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
    receipt=dict(label=label,command=cmd,start=now(),log=str(log))
    ledger=Path("logs/trained-evaluation-attempts.jsonl")
    with ledger.open("a") as f:print(json.dumps(receipt),file=f)
    with log.open("x") as f:
        p=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
    with ledger.open("a") as f:print(json.dumps(dict(**receipt,end=now(),returncode=p.returncode)),file=f)
    p.check_returncode()

def main(label,model):
    if not (model/"config.json").is_file():raise ValueError("Missing final checkpoint config")
    raw=list(model.glob("*.safetensors"))+list(model.glob("pytorch_model*.bin"))
    if not raw or any("adapter" in p.name for p in raw):raise ValueError("Missing full model weights")
    folder=Path("artifacts",label);folder.mkdir(exist_ok=True)
    frozen=folder/"checkpoint-source.json"
    def digest(path):
        with path.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
    created=int(model.name.rsplit("__",1)[1])
    receipts=[json.loads(p.read_text()) for p in model.parent.parent.glob("to-*-run.json")]
    matches=[r for r in receipts if r["exit_code"]==0 and int(datetime.datetime.fromisoformat(r["start"]).timestamp())<=created<=datetime.datetime.fromisoformat(r["end"]).timestamp()]
    if len(matches)!=1:raise ValueError("No unique training receipt for final checkpoint")
    receipt=matches[0]
    source=dict(model=str(model.resolve()),joint_label=label,train_steps=receipt["steps"],
                train_commit=receipt["project_commit"],open_instruct=receipt["upstream"],
                olmes=Path("evidence/olmes.sha").read_text().strip(),
                evaluation_commit=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
                code_tag=json.loads(Path("evidence/a4/tag.json").read_text()),
                sha256={p.name:digest(p) for p in sorted(model.iterdir()) if p.is_file()})
    if frozen.exists():
        # A report-only commit can intervene before a re-entry.
        source["evaluation_commit"]=json.loads(frozen.read_text())["evaluation_commit"]
    if frozen.exists():assert json.loads(frozen.read_text())==source
    else:frozen.write_text(json.dumps(source,indent=2)+"\n")
    train=".venv-train/bin/python";harness=".venv-olmes/bin/python"
    if not (folder/"olmes/metrics.json").exists():run([harness,"scripts/e1.py",label,str(model)],label+"-E1")
    run([train,"scripts/e1_summary.py",label],label+"-A")
    if not (folder/"kl-summary.json").exists():run([train,"scripts/probe_kl.py",label,str(model)],label+"-KL")
    run([train,"scripts/behavior.py","eval","--label",label,"--model",str(model)],label+"-behavior")
    run([train,"scripts/statistics_grid.py",label],label+"-BCD")
    run([train,"scripts/check_phase0_files.py",label],label+"-item-check")
    run([train,"scripts/item_export.py",label],label+"-item-export")
    run([train,"scripts/report.py"],label+"-grid")
if __name__=="__main__":
    cli=argparse.ArgumentParser();cli.add_argument("label");cli.add_argument("model",type=Path)
    args=cli.parse_args();main(args.label,args.model)
