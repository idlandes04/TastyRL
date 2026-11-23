"""Publish a complete uncapped cohort before the remaining release cells finish."""
import json
import sys
from pathlib import Path
import numpy as np
from infer_g import ROOT,ITEMS,load_raw
from archived import native_value
from design import bare,key,clean
from failure_kinds import features
from statistics_e import means
def main(label,n):
    raw=load_raw(label)
    rows=[];rawrows=[];scores=[]
    for item in ITEMS[:n]:
        prompt=bare(item["question"]);r=raw[key(prompt)]
        assert len(r["samples"])==8
        observations=[]
        for s in r["samples"]:
            a=native_value(s["text"])==str(item["gold"])
            observations.append([a,len(clean(s["text"]).split()),features(s["text"],a,s["finish"])["no_work"]])
        scores.append(np.mean(observations,axis=0))
        rows.append(dict(id=item["id"],gold=item["gold"],case="uncapped",cap=None,prompt=prompt,outcomes=observations))
        rawrows.append(r)
    folder=ROOT/"partial";folder.mkdir(exist_ok=True)
    stats=means(dict(zip(["acc","words","no_work"],np.array(scores).T,strict=True)))
    (folder/(label+"-summary.json")).write_text(json.dumps(dict(uncapped=stats),indent=2)+"\n")
    for suffix,rr in [("items",rows),("raw",rawrows)]:
        (folder/f"{label}-{suffix}.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rr))
if __name__=="__main__":main(sys.argv[1],int(sys.argv[2]))
