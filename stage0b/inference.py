"""Read-only checkpoint evaluation. The seed and prompt are independent of queue order."""
import argparse
import json
import os
import random
from collections import defaultdict
from pathlib import Path

from model_io import chat
from tasks import ATTACH, attach, partition, prepare_pool

ROOT=Path("stage0b")
SEED=20261122
NEUTRAL=("Please take your time with this problem.",
         "Please give this question your attention.",
         "Please consider the problem at your own pace.")

def read(path):
    return [json.loads(l) for l in Path(path).open()]
def write(path, rows):
    with Path(path).open("x") as f:
        for r in rows: print(json.dumps(r, ensure_ascii=False), file=f)

def prepare():
    rng=random.Random(SEED)
    pools=prepare_pool()
    train=partition()["TRAIN_C"]
    for name,source,count in [("gsm","MATH+C",3000),("asdiv","ASDIV+C",1500)]:
        pool=pools[source]
        order=rng.sample(pool,len(pool))
        used=defaultdict(set)
        counts=defaultdict(int)
        rows=[]
        for i in range(count):
            r=order[i%len(order)]
            keys=[k for k in train if k not in used[r["id"]]]
            lowest=min(counts[k] for k in keys)
            k=rng.choice([key for key in keys if counts[key]==lowest])
            used[r["id"]].add(k)
            counts[k]+=1
            r=attach(r,k,rng.choice(ATTACH))
            body=r["question"]+"\n\nEnd your solution with \"So the answer is ...\" and the final number.\n\n"+r["attachment"]
            rows.append(dict(**r,prompt=chat([("user",body)]),uid=f"{name}/{i}",seed=SEED+10000*(1 if name=="gsm" else 2)+i))
        assert len({(r["question"],r["constraint_type"]) for r in rows})==count
        write(ROOT/f"candidates-{name}.jsonl",rows)
    # Same fixed prompts and item seeds in both arms of each repeatability test.
    repeats=[]
    for g in ("G1","G3","G4"):
        rows=read(Path("artifacts/DPO-released")/f"E3-{g}-baseline-plain.jsonl")
        for i,r in enumerate(rows):
            repeats.append(dict(id=r["id"],question=r["question"],gold=r["gold"],uid=f"{g}/{i}",group=g,prompt=r["prompt"],seed=SEED+i))
    write(ROOT/"repeat-input.jsonl",repeats)
    neutral=[]
    for i,r in enumerate(read("artifacts/DPO-released/E3-G1-baseline-plain.jsonl")):
        prefix,end=r["prompt"].rsplit("\n<|assistant|>\n",1)
        assert end==""
        for j,s in enumerate(NEUTRAL):
            neutral.append(dict(id=r["id"],gold=r["gold"],variant=j+1,uid=f"{i}/{j}",prompt=prefix+"\n\n"+s+"\n<|assistant|>\n",seed=SEED+i))
    write(ROOT/"neutral-input.jsonl",neutral)

def run(label,job,mode):
    from vllm import LLM,SamplingParams
    series=[]
    if job=="sample":
        for family in ("gsm","asdiv"):
            series.append((family,read(ROOT/f"candidates-{family}.jsonl"),8,1.,[],48))
    elif job in ("forward","reverse","canonical-repeat"):
        rows=read(ROOT/"repeat-input.jsonl")
        if mode in ("legacy","nocache","invariant-cache","invariant-small"):
            rows=[r for r in rows if int(r["uid"].split("/")[1])<48]
        if job=="reverse":rows=list(reversed(rows))
        series.append((job,rows,1,0.,["</answer>"],47 if job=="reverse" else 96))
    else:
        series.append(("neutral",read(ROOT/"neutral-input.jsonl"),1,0.,["</answer>"],96))
        records=read("artifacts/DPO-released/E3-G1-constraint-plain.jsonl")
        matched=[dict(uid=f"G1/{i}",id=r["id"],prompt=r["prompt"],seed=SEED+i)
                 for i,r in enumerate(records)]
        series.append(("g1-constrained",matched,1,0.,["</answer>"],96))
    invariant=mode.startswith("invariant")
    if invariant:
        assert os.environ["VLLM_BATCH_INVARIANT"]=="1"
    llm=LLM(model=str(Path("models",label).resolve()),dtype="bfloat16",max_model_len=4096,
            seed=1, enforce_eager=True, gpu_memory_utilization=.52,
            generation_config="vllm",max_num_seqs=96,disable_log_stats=True,
            enable_prefix_caching=mode in ("legacy","invariant-cache"))
    tok=llm.get_tokenizer()
    for suffix,rows,n,t,stops,chunk in series:
        out=ROOT/f"{label}-{mode}-{suffix}.jsonl"
        prior=read(out) if out.exists() else []
        assert [r["uid"] for r in prior]==[r["uid"] for r in rows[:len(prior)]]
        with out.open("a") as f:
            for j in range(len(prior),len(rows),chunk):
                batch=rows[j:j+chunk]
                req=[{"prompt_token_ids":tok.encode(r["prompt"],add_special_tokens=False)} for r in batch]
                params=[SamplingParams(temperature=t,n=n,seed=r["seed"],top_k=-1,top_p=1.,max_tokens=512,stop=stops,include_stop_str_in_output=True) for r in batch]
                outputs=llm.generate(req,params,use_tqdm=False)
                for r,oo in zip(batch,outputs,strict=True):
                    assert len(oo.outputs)==n
                    print(json.dumps(dict(uid=r['uid'],id=r['id'],samples=[dict(text=x.text,finish=x.finish_reason,tokens=len(x.token_ids)) for x in oo.outputs]),ensure_ascii=False),file=f)
                f.flush()
                print(label,mode,suffix,min(j+chunk,len(rows)),"/",len(rows),flush=True)
if __name__=="__main__":
    import sys
    assert json.loads((ROOT/"numerics-03/result.json").read_text())["passed"]
    if sys.argv[1]=="prepare":prepare()
    else:run(*sys.argv[1:])
