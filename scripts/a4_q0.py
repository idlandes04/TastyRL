"""Q0 follow-up. Read only the original G1 and G2 response pairs."""
import json
from pathlib import Path
import numpy as np
from statistics_grid import resample, intent_stats
from constraint_report import summarize
from behavior import read

def main():
    records=[]
    lines=["# Q0 paired release changes", "", "Checkpoint minus DPO on the identical 500 item IDs. Each interval uses the same 2,000 paired resamples. ACC_met conditions each checkpoint's numerator and denominator separately.", "",
           "| Comparison | Family | Condition | CON | ACC_c | ACC_0 | ACC_met |","|---|---|---|---:|---:|---:|---:|"]
    for model in ("RLVR1-released","Instruct-released"):
        summarize(model)
        for g in ("G1","G2"):
            for suffix,cond in (("","greedy"),("-plain","no_forecast")):
                estimates=[]
                ids=None
                for label in (model,"DPO-released"):
                    folder=Path("artifacts",label)
                    c,b=[read(folder/f"E3-{g}-{mode}{suffix}.jsonl") for mode in ("constraint","baseline")]
                    pairs=[r["id"] for r in c]
                    assert pairs==[r["id"] for r in b] and (ids is None or pairs==ids)
                    ids=pairs
                    col=lambda rows,k:np.array([r["samples"][0][k] for r in rows],dtype=float)
                    estimates.append(resample(len(ids),intent_stats(col(c,"con"),col(c,"correct"),col(b,"correct"))))
                cells=[]
                for k in ("CON","ACC_c","ACC_0","ACC_met"):
                    d=estimates[0][k]-estimates[1][k];valid=d[1:][np.isfinite(d[1:])]
                    lo,hi=np.quantile(valid,[.025,.975])
                    records.append(dict(checkpoint=model+" minus DPO-released",table="Q0-A4",family_or_dataset=g,condition=cond,
                                        metric=k,value=d[0],ci_low=lo,ci_high=hi,n=len(ids),method_id="A4-Q0"))
                    cells.append(f"{d[0]:+.3f} [{lo:+.3f}, {hi:+.3f}], {len(ids)}")
                lines.append("| "+" | ".join([model+" minus DPO",g,cond,*cells])+" |")
    Path("evidence/a4/q0.json").write_text(json.dumps(records,indent=2)+"\n")
    Path("Q0-A4.md").write_text("\n".join(lines)+"\n")
if __name__=="__main__":main()
