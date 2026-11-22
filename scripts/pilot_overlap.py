"""Remove any planned pilot training row that contains an evaluation item or the ZS family."""
from pathlib import Path
from collections import Counter
import json
import pyarrow.parquet as pq
from exposure_all import build, normalize

def main():
    matcher=build()
    blocked={"rlvr":set(),"obqa":set()}
    counts=Counter()
    provenance=[]
    def check(source,idx,text):
        hits=set()
        text=normalize(text)
        for end,(question,records) in matcher.iter(text):
            near=text[max(0,end-len(question)-350):end+701]
            for dataset,i,options in records:
                if dataset.endswith("-train") and not dataset.startswith("csqa-"):continue
                if all(o in near for o in options):
                    hits.add((dataset,i))
        if hits:
            blocked[source].add(idx)
            counts.update((source,k) for k in set(k for k,i in hits))
            provenance.append(dict(source=source,row=idx,matches=sorted(hits)))
    for i,r in enumerate(pq.read_table("data/rlvr.parquet",columns=["messages"]).to_pylist()):
        for m in r["messages"]:
            check("rlvr",i,m["content"])
    for i,r in enumerate(pq.read_table("data/obqa-train.parquet").to_pylist()):
        check("obqa",i,r["question_stem"]+" "+" ".join(r["choices"]["text"]))
    out=Path("evidence/pilot-exclusions.json")
    out.write_text(json.dumps({k:sorted(v) for k,v in blocked.items()},indent=2)+"\n")
    Path("evidence/pilot-matches.jsonl").write_text("".join(json.dumps(r)+"\n" for r in provenance))
    print({k:len(v) for k,v in blocked.items()},dict(counts))
if __name__=="__main__":main()
