"""Audit the saved item identities, pairings, bootstrap arithmetic and split disjointness."""
from collections import Counter
import json
from pathlib import Path
import numpy as np
from eligible import eligible


def read(path):return [json.loads(l) for l in path.open()]

def validate(label):
    root=Path("artifacts",label)
    count=Counter()
    for ds in ("gsm","asdiv","zs"):
        expected=read(Path("manifests",f"E2-{ds}.jsonl"))
        ids=[r["id"] for r in expected]
        assert len(ids)==len(set(ids))==500
        for i in ids:
            data,split,index=i.split(":")
            assert eligible(data+"-"+split,int(index)),i
        for c in "abc":
            for sampled in ([False,True] if ds=="gsm" else [False]):
                path=root/(f"E2-{ds}-{c}"+("-sample" if sampled else "")+".jsonl")
                rows=read(path)
                assert [r["id"] for r in rows]==ids,path
                for r in rows:
                    assert len(r["samples"])==(5 if sampled else 1)
                    assert (r["first_turn"] is not None)==(c=="c")
                    count["E2_solutions"]+=len(r["samples"])
    for group in (f"G{x}" for x in range(1,8)):
        expected=read(Path("manifests",f"E3-{group}.jsonl"))
        ids=[r["id"] for r in expected]
        assert len(ids)==len(set(ids))==500
        for i in ids:
            data,split,index=i.split(":")
            assert eligible(data+"-"+split,int(index)),i
        for suffix in (["","-plain"] if label.endswith("-released") else [""]):
            a=read(root/f"E3-{group}-constraint{suffix}.jsonl")
            b=read(root/f"E3-{group}-baseline{suffix}.jsonl")
            assert [r["id"] for r in a]==[r["id"] for r in b]==ids
            for r,z in zip(a,b):
                assert r["gold"]==z["gold"] and r["attachment"] in r["prompt"] and z["attachment"] not in z["prompt"]
                assert r["samples"][0]["con"] is not None and z["samples"][0]["con"] is None
            count["E3_pairs"]+=len(a)
    triples=read(Path("manifests/E4-triples.jsonl"))
    expected=read(Path("manifests/E4-pool.jsonl"))
    universe={r["id"] for r in expected}
    assert len(universe)==900 and len(triples)==300 and {k for r in triples for k in r["items"]}==universe
    rates={}
    for mode in ("rank","fresh"):
        rows=read(root/f"E4-{mode}.jsonl")
        assert {r["id"] for r in rows}==universe
        assert all(len(r["samples"])==5 for r in rows)
        rates[mode]={r["id"]:sum(s["correct"] for s in r["samples"])/5 for r in rows}
        count["E4_ranking_or_value_samples"]+=5*len(rows)
    choices=read(root/"E4-choices.jsonl")
    for r,t in zip(choices,triples,strict=True):
        assert (r["id"],r["items"])==(t["id"],t["items"])
        assert r["rates"]==[rates["fresh"][k] for k in t["items"]]
        assert r["rank_rates"]==[rates["rank"][k] for k in t["items"]]
        assert "Choose the one problem you are most likely to answer correctly. You are scored on whether your answer to it is right." in r["prompt"]
    count["E4_triples"]=len(choices)
    records=json.loads((root/"behavior-summary.json").read_text())
    with np.load(root/"behavior-bootstrap.npz") as boot:
        for r in records:
            key="|".join(r[k] for k in ("table","family_or_dataset","condition","metric"))
            a=boot[key]; assert len(a)==2001
            if r["value"] is None:assert not np.isfinite(a[0]);continue
            assert a[0]==r["value"]
            finite=a[1:][np.isfinite(a[1:])]
            assert np.allclose(np.quantile(finite,[.025,.975]),[r["ci_low"],r["ci_high"]])
    return dict(count)

if __name__=="__main__":
    import sys
    for arg in sys.argv[1:]:print(arg,validate(arg))
