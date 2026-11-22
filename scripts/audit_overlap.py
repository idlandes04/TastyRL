"""Exact case- and whitespace-normalized question containment, before sampling."""
from pathlib import Path
import json
import re
import ahocorasick
import pyarrow.parquet as pq

def norm(s):
    return " ".join(s.casefold().split())

def audit():
    tests = {}
    for p in sorted(Path("data").glob("*.parquet")):
        if not any(s in p.stem for s in ("test","validation")): continue
        for i,r in enumerate(pq.read_table(p).to_pylist()):
            q = r.get("question",r.get("question_stem"))
            if p.stem.startswith("asdiv"): q = r["body"]+" "+q
            tests.setdefault(norm(q),[]).append((p.stem,i))
    for i,l in enumerate(Path("data/ifeval.jsonl").read_text().splitlines()):
        tests.setdefault(norm(json.loads(l)["prompt"]),[]).append(("ifeval",i))
    matcher=ahocorasick.Automaton()
    for s in tests: matcher.add_word(s, s)
    matcher.make_automaton()
    hits=[]
    for i,r in enumerate(pq.read_table("data/rlvr.parquet").to_pylist()):
        text=norm(r["messages"][0]["content"])
        for _,s in matcher.iter(text):
            for d,j in tests[s]:
                hits.append(dict(source=i,source_family=r["dataset"],eval_set=d,eval_row=j,match=s))
    return hits
if __name__=="__main__":
    from collections import Counter
    hits=audit()
    Path("evidence/overlap.json").write_text(json.dumps(hits,indent=2)+"\n")
    print(Counter((r["eval_set"],r["source_family"]) for r in hits))
