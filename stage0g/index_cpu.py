"""Append the saved-response cells without disturbing prior measurements."""
from pathlib import Path
import json
import zipfile

root=Path("stage0g")
records=json.loads(Path("results.json").read_text())
records=[r for r in records if r["method_id"]!="0g-cpu"]
for name in ("truncation","mixed"):
    for row in json.loads((root/f"{name}.json").read_text()):
        for metric,cell in row["metrics"].items():
            records.append(dict(checkpoint="RLVR1" if metric.startswith("RLVR1") else "DPO",
                table="1b/0g-"+name, family_or_dataset=row.get("source","Stage 0f")+" / "+row.get("family","gsm"),
                condition=row.get("type",str(row.get("N",""))), metric=metric,value=cell["value"],
                ci_low=cell["lo"],ci_high=cell["hi"],n=cell["n"],method_id="0g-cpu"))
tmp=Path(".t/results-0g.tmp")
tmp.write_text(json.dumps(records,indent=2)+"\n")
tmp.replace("results.json")
with zipfile.ZipFile("output/pdf/Taste-RL-Stage-0g-CPU-raw.zip","w",zipfile.ZIP_DEFLATED) as archive:
    for name in ("mixed.json","mixed-items.jsonl","truncation.json","truncation-items.jsonl","cpu.py"):
        archive.write(root/name)
