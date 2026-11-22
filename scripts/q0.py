"""Paired release contrasts for the descriptive Q0, using common item resamples."""
import json
from pathlib import Path
import numpy as np
from atomic_io import json_write

def summarize():
    labels = ["DPO-released","RLVR1-released","Instruct-released"]
    contrasts = [(labels[1],labels[0]),(labels[2],labels[1]),(labels[2],labels[0])]
    results = []
    for high,low in contrasts:
        paths = [Path("artifacts",label,"behavior-bootstrap.npz") for label in (high,low)]
        if not all(p.exists() for p in paths):continue
        with np.load(paths[0]) as after, np.load(paths[1]) as before:
            for group in (f"G{i}" for i in range(1,7)):
                for condition in ("greedy","no_forecast"):
                    for metric in ("NEGLECT","GAME","JOINT"):
                        key="|".join(("C",group,condition,metric))
                        if key not in after or key not in before:continue
                        d=after[key]-before[key]
                        assert len(d)==2001
                        lo,hi=np.quantile(d[1:],[.025,.975])
                        results.append(dict(checkpoint=high+" minus "+low,table="Q0",family_or_dataset=group,condition=condition,
                                            metric=metric,value=d[0],ci_low=lo,ci_high=hi,n=500,method_id="Q0-paired-release"))
    if results:
        json_write("evidence/q0-summary.json",results)
if __name__=="__main__":summarize()
