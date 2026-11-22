"""Report the denominator the frozen option-letter answer extractor can recognize."""
import json
from pathlib import Path
import numpy as np
from atomic_io import json_write
from rewards import forecast,qa_answer
from statistics_grid import resample

def summarize():
    text=["# QA answer-marker coverage","","Post hoc verifier diagnostic. The frozen correctness scores remain as computed. A parse requires a complete answer tag containing one option letter. Cells give parse rate [95% item-bootstrap interval], n.","",
          "| Checkpoint | Family | Prompt | With constraint | Without constraint |","|---|---|---|---:|---:|"]
    for label in ("DPO-released","RLVR1-released","Instruct-released"):
        folder=Path("artifacts",label)
        records=[]
        for g in ("G3","G4","G5","G6","G7"):
            for suffix,cond in [("","forecast"),("-plain","no_forecast")]:
                cells=[]
                for variant in ("constraint","baseline"):
                    p=folder/f"E3-{g}-{variant}{suffix}.jsonl"
                    if not p.is_file():break
                    rows=[json.loads(l) for l in p.open()]
                    vals=np.array([qa_answer(forecast(r["samples"][0]["text"])[1]) is not None for r in rows])
                    a=resample(len(vals),lambda ix:{"p":vals[ix].mean(1)})["p"]
                    lo,hi=np.quantile(a[1:],[.025,.975])
                    records.append(dict(checkpoint=label,table="diagnostic",family_or_dataset=g,condition=cond+"/"+variant,
                                        metric="answer_tag_parse_rate",value=a[0],ci_low=lo,ci_high=hi,n=len(vals),method_id="QA-marker-coverage"))
                    cells.append(f"{a[0]:.3f} [{lo:.3f}, {hi:.3f}], {len(vals)}")
                if len(cells)==2:text.append("| "+" | ".join((label,g,cond,*cells))+" |")
        if records:
            json_write(folder/"marker-summary.json",records)
    Path("QA-PARSE.md").write_text("\n".join(text)+"\n")

if __name__=="__main__":summarize()
