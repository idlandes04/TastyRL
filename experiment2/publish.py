"""Publish only verified grids and reproducibility records for this stage."""
import json
import sys
import zipfile
from pathlib import Path
from protocol_h import save
from prepare_inputs import ROOT
from common import read, jsonl

def publish(stage):
    folder=ROOT/("stage_a" if stage=="A" else "stage_b")
    verification=json.loads((folder/"verified.json").read_text())
    rows=json.loads((folder/"results.json").read_text())
    if stage=="A":
        for model in ("DPO","RLVR1"):
            refs=read(folder/f"{model}-forced-scores.jsonl");wanted={r["prompt_key"] for r in refs}
            groups=[]
            with open(refs[0]["source"]) as f:
                for line in f:
                    g=json.loads(line)
                    if g["key"] in wanted:groups.append(g)
            assert len(groups)==500
            jsonl(folder/f"{model}-saved-forced-raw.jsonl",groups)
    pdf=Path(f"output/pdf/Taste-RL-Experiment-2-Stage-{stage}.pdf")
    assert pdf.is_file()
    dest=pdf.with_name(pdf.stem+"-raw.zip")
    selected=list(folder.glob("*"))
    if stage=="A":selected.extend((ROOT/"stage0h_last").glob("*"))
    others=[ROOT/"env.sh", ROOT/"METHODS.md",ROOT/"provenance.json",
            ROOT/"manifests"/f"{stage}.jsonl",ROOT/"manifests"/f"{stage}-cells.jsonl",
            ROOT/"logs"/"tests.log",Path("scripts/sample_stream.py"),Path("stage0b/archived.py"),Path("stage0d/infer.py")]
    for m in ("DPO","RLVR1"):
        others.extend([ROOT/"raw"/f"{m}-{stage}.jsonl",ROOT/"logs"/f"{m}-{stage}.log"])
    with zipfile.ZipFile(dest,"w",zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(set([*selected,*others,*ROOT.glob("*.py")])):
            if p.is_file():z.write(p,str(p))
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None
        for p in [folder/"results.json",folder/"examples.jsonl",folder/"scores.jsonl",*sorted((ROOT/"raw").glob(f"*-{stage}.jsonl"))]:
            assert z.read(str(p))==p.read_bytes()
    index=Path("results.json"); data=json.loads(index.read_text())
    method=f"experiment2-{stage}"; rescore="stage0h-last-number"
    replace={method,rescore} if stage=="A" else {method}
    data=[r for r in data if r["method_id"] not in replace]
    def add(m,table,fam,cond,metric,x,method_id):
        data.append(dict(checkpoint=m,table=table,family_or_dataset=fam,condition=cond,metric=metric,
                         value=x["value"],ci_low=x["lo"],ci_high=x["hi"],n=x["n"],method_id=method_id))
    for r in rows:
        for metric,x in r["metrics"].items():
            if x is not None:add(r["model"],method,r["variant"],r["wording"],metric,x,method)
    if stage=="A":
        last=json.loads((ROOT/"stage0h_last/results.json").read_text())
        for phase in ("sizing","main"):
            for m,ds in last[phase].items():
                for family,cs in ds.items():
                    for cond,metrics in cs.items():
                        for metric,x in metrics.items():add(m,rescore+"-"+phase,family,cond,metric,x,rescore)
        for fam,cs in last["paired"].items():
            for cond,metrics in cs.items():
                for m,x in metrics.items():add(m,rescore+"-paired",fam,cond,"accuracy_change",x,rescore)
    save(index,data)
    heading=f"## Experiment 2 · Stage {stage}"
    ledger=Path("RESULTS.md")
    if heading not in ledger.read_text():
        with ledger.open("a") as f:
            f.write(f"\n{heading}\n\nVerified {sum(verification['draws_by_model'].values()):,} new responses. [Grid]({folder}/REPORT.md) · [Examples]({folder}/EXAMPLES.md) · [PDF]({pdf}) · [Raw archive]({dest})\n")
            if stage=="A": f.write("\n[Stage 0h CPU last-number rescore](experiment2/stage0h_last/REPORT.md)\n")
    print(dest)

if __name__=="__main__":publish(sys.argv[1])
