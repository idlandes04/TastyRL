"""Index verified scientific rows in the project ledger."""
import csv
import hashlib
import json
from pathlib import Path
from panel import ROOT,write_json
from report import TARGET

if __name__=="__main__":
    receipt=json.loads((ROOT/"verification.json").read_text())
    assert receipt["total_draws"]==60480
    method="experiment2-stage-c"
    dest=Path("results.json")
    data=[r for r in json.loads(dest.read_text()) if r["method_id"]!=method]
    with TARGET.open(encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            typ=r["record_type"]
            if typ not in ("share","paired_change","audit_agreement"):continue
            data.append(dict(checkpoint=r["model"],table=f"{method}/{typ}",
                family_or_dataset=r["family"] or r["panel_class"] or "UP and DOWN",
                condition=r["comparison"] or r["prompt_version"],metric=r["metric"],value=float(r["value"]),
                ci_low=float(r["ci_low"]) if r["ci_low"] else None,ci_high=float(r["ci_high"]) if r["ci_high"] else None,
                n=int(r["n_questions"]),method_id=method,unit=r["unit"]))
    write_json(dest,data)
    summary=Path("RESULTS.md");heading="## Experiment 2 · Stage C purpose panel"
    if heading not in summary.read_text():
        with summary.open("a") as f:
            f.write(f"\n{heading}\n\n60,480 draws from six released checkpoints. [Results CSV]({TARGET}) · [Raw draws]({ROOT}/raw) · [Methods]({ROOT}/METHODS.md).\n")
    print("CSV SHA-256",hashlib.sha256(TARGET.read_bytes()).hexdigest())
