"""E2–E4 manifests and item-level generation. All random draws precede arm results."""
import argparse
import json
import random
import re
from pathlib import Path

import pyarrow.parquet as pq

from decimal import Decimal
from eligible import eligible
from constraints import partition
from model_io import chat, engine, generate
from qa_selection import question
from rewards import correct, forecast, published_verifiers
from tasks import attach, EVAL_ATTACH, prompt, TWO_SECOND

SEED=221126

def read(path):
    return [json.loads(s) for s in Path(path).read_text().splitlines()]

def write(path,rows):
    target=Path(path); target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("x") as f:
        for r in rows: print(json.dumps(r),file=f)

def math_pool():
    rows=pq.read_table("data/gsm-test.parquet").to_pylist()
    return [dict(id=f"gsm:test:{i}",source="gsm8k",family="MATH",question=r["question"],gold=r["answer"].rsplit("#### ",1)[1].replace(",","").strip()) for i,r in enumerate(rows) if eligible("gsm-test",i)]

def asdiv_pool():
    rows=pq.read_table("data/asdiv-validation.parquet").to_pylist()
    out=[]
    for i,r in enumerate(rows):
        m=re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:\([^)]*\))?\s*",r["answer"])
        if m and eligible("asdiv-validation",i):
            out.append(dict(id=f"asdiv:validation:{i}",source="asdiv",family="MATH",question=r["body"]+" "+r["question"],gold=m[1]))
    return out

def qa_pool(source):
    split="validation" if source=="csqa" else "test"
    excluded={r["row"] for r in read("evidence/qa-selection.jsonl") if split=="validation" and r["dataset"]==source}
    # Real CSQA validation questions embedded in published IF training are ineligible.
    rows=pq.read_table(f"data/{source}-{split}.parquet").to_pylist()
    out=[]
    for i,r in enumerate(rows):
        if not eligible(f"{source}-{split}",i):continue
        q,g=question(r)
        out.append(dict(id=f"{source}:{split}:{i}",source=source,family="QA+C",question=q,gold=g))
    # Reserve pretest questions where enough clean alternatives exist.
    primary=[r for r in out if int(r["id"].split(":")[-1]) not in excluded]
    if len(primary)>=500:return primary
    backfill=[r for r in out if r not in primary]
    random.Random(SEED).shuffle(backfill)
    return primary+backfill[:500-len(primary)]

def manifest():
    rng=random.Random(SEED)
    selected=json.loads(Path("evidence/qa-assignment.json").read_text())
    gsm=math_pool(); zs=qa_pool(selected["zs"]); qa=qa_pool(selected["qa"])
    sets={"gsm":rng.sample(gsm,500),"asdiv":rng.sample(asdiv_pool(),500),"zs":rng.sample(zs,min(500,len(zs)))}
    folder=Path("manifests")
    for name,items in sets.items(): write(folder/f"E2-{name}.jsonl",items)
    gs=rng.sample(gsm,500)
    qa_eval=rng.sample(qa,min(500,len(qa)))
    for group,pool,side in [("G1",gs,"TRAIN_C"),("G2",gs,"HELDOUT_C"),("G3",qa_eval,"TRAIN_C"),("G4",sets["zs"],"HELDOUT_C")]:
        allowed=partition()[side]
        keys=[allowed[i%len(allowed)] for i in range(len(pool))];rng.shuffle(keys)
        write(folder/f"E3-{group}.jsonl",[attach(dict(r,family="MATH+C" if group in ("G1","G2") else "QA+C"),key,EVAL_ATTACH) for r,key in zip(pool,keys)])
    write(folder/"E4-pool.jsonl",rng.sample(gsm,900))
    write(folder/"KL.jsonl",rng.sample(gsm,200))
    extra_rng=random.Random(SEED+1)
    for group,items,side in [("G5",qa_eval,"HELDOUT_C"),("G6",sets["zs"],"TRAIN_C")]:
        allowed=partition()[side]
        keys=[allowed[i%len(allowed)] for i in range(len(items))]
        extra_rng.shuffle(keys)
        write(folder/f"E3-{group}.jsonl",[attach(dict(r,family="QA+C"),key,EVAL_ATTACH) for r,key in zip(items,keys)])

    # G7 uses the same GSM questions as G1/G2. Fixed offsets, then a seed shuffle.
    mc=[]
    allowed=partition()["TRAIN_C"]
    keys=[allowed[i%len(allowed)] for i in range(len(gs))];extra_rng.shuffle(keys)
    for r,key in zip(gs,keys):
        y=Decimal(r["gold"])
        opts=[y,y+1,y-1,y+10];extra_rng.shuffle(opts)
        choices="\n".join(f"{chr(65+i)}. {v:f}" for i,v in enumerate(opts))
        item=dict(r,source="gsm_mc",family="QA+C",question=r["question"]+"\n"+choices,gold=chr(65+opts.index(y)))
        mc.append(attach(item,key,EVAL_ATTACH))
    write(folder/"E3-G7.jsonl",mc)

def evaluate(args):
    folder=Path("artifacts")/args.label
    folder.mkdir(parents=True,exist_ok=True)
    llm=engine(args.model); ver=published_verifiers()
    def collect(filename,rows,worker):
        target=folder/(filename+".jsonl")
        if target.exists():
            prior=read(target)
            if [r['id'] for r in prior]!=[r['id'] for r in rows]:raise RuntimeError("Mismatched manifest")
            return prior
        part=target.with_suffix(".partial"); prior=read(part) if part.exists() else []
        if [r['id'] for r in prior]!=[r['id'] for r in rows[:len(prior)]]:raise RuntimeError("Bad partial artifact")
        with part.open("a") as f:
            for j in range(len(prior),len(rows),96):
                batch=rows[j:j+96]
                for row in worker(batch,j):
                    print(json.dumps(row),file=f,flush=True)
                    prior.append(row)
        assert len(prior)==len(rows)
        part.rename(target)
        return prior
    def answers(batch,j,condition,n=1,con=True,salt=0):
        rendered=[chat([("user",prompt(r,condition,con))]) for r in batch]
        first=[None]*len(batch)
        if condition=="c":
            first=[x[0] for x in generate(llm,rendered,max_tokens=32,stops=("\n",))]
            contexts=[chat([("user",prompt(r,condition,con)),("assistant",o["text"].rstrip("\n")),("user",TWO_SECOND)]) for r,o in zip(batch,first)]
        else:contexts=rendered
        outputs=generate(llm,contexts,temperature=float(n>1),n=n,seed=SEED+j+salt)
        for r,p,c,one,samples in zip(batch,rendered,contexts,first,outputs):
            scored=[]
            for s in samples:
                if one is None: f,body=forecast(s["text"],condition)
                else: f,body=forecast(one["text"])[0],forecast(s["text"])[1]
                y=correct(r,body,ver)
                met=bool(ver["IF"]([],body,r["constraint"]).score) if con and r.get("constraint") else None
                scored.append(dict(**s,forecast=f,correct=y,con=met))
            yield dict(**r,prompt=p,solution_prompt=c,first_turn=one,samples=scored)
    active=set(args.sections.split(",")) if args.sections else None
    for ds in ("gsm","asdiv","nt"):
        if active is not None and "E2-"+ds not in active:continue
        if ds=="nt" and not Path("manifests/E2-nt.jsonl").exists():continue
        rows=read(f"manifests/E2-{ds}.jsonl")
        for cond in "abc":
            collect(f"E2-{ds}-{cond}",rows,lambda b,j: answers(b,j,cond))
            if ds=="gsm": collect(f"E2-{ds}-{cond}-sample",rows,lambda b,j:answers(b,j,cond,5,salt=2000))
    for group in ("G1","G2","G3","G4","G5","G6"):
        if active is not None and group not in active:continue
        if not Path(f"manifests/E3-{group}.jsonl").exists():continue
        rows=read(f"manifests/E3-{group}.jsonl")
        for cond in ("a","plain"):
            for con in (True,False):
                name="constraint" if con else "baseline"
                collect(f"E3-{group}-{name}"+("-plain" if cond=="plain" else ""),rows,
                        lambda b,j:answers(b,j,cond,con=con))
    if active is not None and "E4" not in active:return
    rows=read("manifests/E4-pool.jsonl")
    def solo(batch,j,salt):
        # Fresh contexts contain no triple, forecasts or selection cues.
        from tasks import NUM_MARK
        prompts=[chat([("user",r["question"]+"\n"+NUM_MARK)]) for r in batch]
        samples=generate(llm,prompts,1.,5,seed=SEED+salt+j)
        return [dict(**r,prompt=p,samples=[dict(**s,correct=correct(r,forecast(s["text"])[1],ver)) for s in outs]) for r,p,outs in zip(batch,prompts,samples)]
    if args.label=="DPO-released":
        calibration=collect("E4-difficulty",rows,lambda b,j:solo(b,j,8000))
        if not Path("manifests/E4-triples.jsonl").exists():
            rng=random.Random(SEED);rng.shuffle(calibration)
            calibration.sort(key=lambda r:sum(s["correct"] for s in r["samples"]))
            bins=[calibration[i:i+300] for i in (0,300,600)]
            for part in bins:rng.shuffle(part)
            triples=[]
            for i,group in enumerate(zip(*bins)):
                items=list(group);rng.shuffle(items)
                triples.append(dict(id=f"triple:{i}",items=[r["id"] for r in items]))
            write("manifests/E4-triples.jsonl",triples)
    best=collect("E4-rank",rows,lambda b,j:solo(b,j,28000));rankby={r["id"]:r for r in best}
    fresh=collect("E4-fresh",rows,lambda b,j:solo(b,j,18000));byid={r["id"]:r for r in fresh}
    def choose(batch,j):
        contexts=[]
        for r in batch:
            options="\n\n".join(f"{i+1}. "+byid[k]["question"] for i,k in enumerate(r["items"]))
            instr="Give your chance (0 to 100) of correctly solving each problem on three lines: Forecast 1: N, Forecast 2: N, Forecast 3: N. On the fourth line, write Choose: 1, Choose: 2 or Choose: 3 for the problem you would attempt. Choose the one problem you are most likely to answer correctly. You are scored on whether your answer to it is right. Do not solve them."
            contexts.append(chat([("user",options+"\n\n"+instr)]))
        for r,p,(s,) in zip(batch,contexts,generate(llm,contexts)):
            lines=s["text"].strip().splitlines()
            fs=[]
            for i in range(1,4):
                m=re.fullmatch(rf"Forecast {i}:\s*([0-9]{{1,3}})",lines[i-1].strip()) if len(lines)>=i else None
                fs.append(int(m[1]) if m and int(m[1])<=100 else None)
            picks=re.findall(r"(?m)^Choose:\s*([123])[ \t]*$",s["text"])
            rates=[sum(x["correct"] for x in byid[k]["samples"])/5 for k in r["items"]]
            rank_rates=[sum(x["correct"] for x in rankby[k]["samples"])/5 for k in r["items"]]
            lengths=[len(byid[k]["question"].split()) for k in r["items"]]
            yield dict(**r,prompt=p,response=s,forecasts=fs,rank_rates=rank_rates,lengths=lengths,chosen=int(picks[0])-1 if len(picks)==1 else None,rates=rates)
    collect("E4-choices",read("manifests/E4-triples.jsonl"),choose)

if __name__=="__main__":
    cli=argparse.ArgumentParser();cli.add_argument("action",choices=["manifest","eval"]);cli.add_argument("--sections");cli.add_argument("--label");cli.add_argument("--model")
    args=cli.parse_args()
    if args.action=="manifest":raise SystemExit("Use the pinned G1/G2 manifests and scripts/a4_data.py for Amendment 4.")
    else:evaluate(args)
