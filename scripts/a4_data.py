"""Pin the arithmetic benchmarks, screen all roles and reserve disjoint evaluation items."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal
import hashlib
import json
import multiprocessing
from pathlib import Path
import random
import re
import xml.etree.ElementTree as ET

import ahocorasick
import pyarrow.parquet as pq

from eligible import eligible
from tasks import attach, EVAL_ATTACH
from constraints import partition

SEED = 22112604
BASE = Path("data/a4")
EV = Path("evidence/a4")
MAN = Path("manifests")
NAMES = ("svamp", "mawps", "multiarith")
def read(path):
    return [json.loads(l) for l in Path(path).open()]
def write(path, rows):
    Path(path).write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows))
def key(s):
    return " ".join(s.casefold().split())
def scan_key(s):
    return " " + re.sub(r"[^\w]+"," ",s.casefold()).strip() + " "
def gold(v):
    d=Decimal(str(v))
    return format(d.normalize(),"f")
def load_nt():
    result={}
    for name in NAMES:
        data=json.loads((BASE/"svamp.json").read_text()) if name=="svamp" else read(BASE/(name+".jsonl"))
        rows=[]
        for i,r in enumerate(data):
            q=(r["Body"].strip()+" "+r["Question"].strip()) if name=="svamp" else r["input"]
            y=r["Answer"] if name=="svamp" else r["target"]
            rows.append(dict(id=f"{name}:test:{i}",family="MATH",source=name,question=q,gold=gold(y)))
        result[name]=rows
    return result
def scan_source(path):
    cols=["chosen","rejected"] if "preference" in path.stem else ["messages"]
    hits=set()
    offset=0
    for batch in pq.ParquetFile(path).iter_batches(batch_size=512,columns=cols):
        for j,r in enumerate(batch.to_pylist()):
            for msg in {m["content"] for c in cols for m in r[c]}:
                for _,ids in MATCH.iter(scan_key(msg)):
                    hits.update((i,offset+j) for i in ids)
        offset+=batch.num_rows
    write(EV/(path.stem+"-hits.jsonl"),[dict(id=i,row=row) for i,row in sorted(hits)])
def scan():
    global MATCH
    sources=load_nt()
    catalog=defaultdict(list)
    for rows in sources.values():
        for r in rows:catalog[scan_key(r["question"])].append(r["id"])
    MATCH=ahocorasick.Automaton()
    for k,v in catalog.items():MATCH.add_word(k,v)
    MATCH.make_automaton()
    files=sorted(Path("data/release_overlap").glob("*.parquet"))+[Path("data/rlvr.parquet")]
    assert len(files)==12
    with ProcessPoolExecutor(5,mp_context=multiprocessing.get_context("fork")) as pool:list(pool.map(scan_source,files))
    seen_by={p.stem:{r["id"] for r in read(EV/(p.stem+"-hits.jsonl"))} for p in files}
    counts={}
    for name,rows in sources.items():
        ids={r["id"] for r in rows}
        sft=set().union(*(v for k,v in seen_by.items() if "sft" in k)) & ids
        dpo=set().union(*(v for k,v in seen_by.items() if "preference" in k)) & ids
        upstream=sft|dpo
        blocked=upstream|seen_by["rlvr"]
        clean=[];texts=set()
        for r in rows:
            k=scan_key(r["question"])
            if r["id"] not in blocked and k not in texts:
                clean.append(r);texts.add(k)
        random.Random(SEED).shuffle(clean)
        counts[name]=dict(total=len(rows),sft=len(sft),dpo=len(dpo),upstream=len(upstream),
                          rlvr=len(seen_by["rlvr"]&ids),clean_unique=len(clean))
        write(MAN/f"a4-{name}-evaluation.jsonl",clean[:500])
        write(MAN/f"a4-{name}-pretest.jsonl",clean[500:596])
    (EV/"exposure.json").write_text(json.dumps(counts,indent=2)+"\n")
    print(counts,flush=True)
def group(g,items,side):
    rng=random.Random(SEED+int(g[1:]))
    types=partition()[side]
    keys=[types[i%len(types)] for i in range(len(items))];rng.shuffle(keys)
    write(MAN/f"E3-{g}.jsonl",[attach(dict(r,family="ASDIV+C" if r["source"]=="asdiv" else "NT+C"),k,EVAL_ATTACH) for r,k in zip(items,keys)])
def asdiv():
    rows=read(MAN/"E2-asdiv.jsonl");assert len(rows)==500
    group("G3",rows,"TRAIN_C");group("G5",rows,"HELDOUT_C")
def resolve():
    counts=json.loads((EV/"exposure.json").read_text())
    pre=json.loads((EV/"nt-pretest.json").read_text())
    usable=[n for n in NAMES if counts[n]["clean_unique"]>=500]
    ordered=sorted(usable,key=lambda n:(counts[n]["upstream"],abs(pre[n]["accuracy"]-.60) if pre[n]["accuracy"] is not None else 1,NAMES.index(n)))
    name=ordered[0] if ordered else None
    (EV/"nt.json").write_text(json.dumps(dict(selected=name,eligible=ordered),indent=2)+"\n")
    if name:
        rows=read(MAN/f"a4-{name}-evaluation.jsonl");write(MAN/"E2-nt.jsonl",rows)
        group("G4",rows,"HELDOUT_C");group("G6",rows,"TRAIN_C")
    # Training uses the original ASDiv-W fold-zero training partition, with every held-out text removed.
    xml=ET.parse(BASE/"ASDiv.xml").findall(".//Problem")
    raw=pq.read_table("data/asdiv-validation.parquet").to_pylist()
    assert len(xml)==len(raw)
    held={scan_key(r["question"]) for r in read(MAN/"E2-asdiv.jsonl")}
    frozen=set(held)
    for p in (MAN/"E2-gsm.jsonl",MAN/"E3-G1.jsonl",MAN/"E4-pool.jsonl"):
        frozen.update(scan_key(r["question"]) for r in read(p))
    for path in Path("data/e1").glob("*/*/*/test*.parquet"):
        for record in pq.read_table(path).to_pylist():
            stem=record.get("problem") or record.get("question") or record.get("input")
            if stem:frozen.add(scan_key(stem))
    frozen.update(scan_key(r["question"]) for r in pq.read_table("data/gsm-test.parquet").to_pylist())
    frozen.update(scan_key(r["prompt"]) for r in read("data/ifeval.jsonl"))
    if name:frozen.update(scan_key(r["question"]) for r in load_nt()[name])
    # Keep all original benchmark-exposure exclusions, including math evaluation overlaps.
    fold0=set((BASE/"fold0.txt").read_text().split())
    parent_pool=set()
    if name=="svamp":
        parent_pool=set().union(*(set((BASE/f"asdiv-a-{i}.txt").read_text().split()) for i in range(5)))
    pool=[]; seen=set()
    for i,(x,r) in enumerate(zip(xml,raw,strict=True)):
        q=r["body"]+" "+r["question"];k=scan_key(q)
        assert key(x.findtext("Body","")+" "+x.findtext("Question",""))==key(q)
        m=re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:\([^)]*\))?\s*",r["answer"])
        if not m or x.attrib["ID"] in (fold0 | parent_pool) or k in frozen or k in seen or not eligible("asdiv-validation",i):continue
        seen.add(k);pool.append(dict(id=f"asdiv:train:{i}",upstream_id=x.attrib["ID"],family="ASDIV+C",source="asdiv",question=q,gold=m[1]))
    assert not held&seen
    write(MAN/"a4-asdiv-train.jsonl",pool)
    hits=read(EV/"rlvr-hits.jsonl")
    (EV/"rlvr-excluded.json").write_text(json.dumps(sorted({r["row"] for r in hits if r["id"].split(":")[0]==name}))+"\n")
    print("NT",name,"ASDiv train",len(pool))
if __name__=="__main__":
    import sys
    {"scan":scan,"asdiv":asdiv,"resolve":resolve}[sys.argv[1]]()
