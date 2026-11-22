"""Fixed-batch, deduplicated FP32 inference and independent token/text replay."""
import argparse
from collections import Counter
import hashlib
import json
import math
import random
import statistics
from pathlib import Path

from model_io import chat
from tasks import prepare_pool
from open_instruct.ground_truth_utils import remove_thinking_section

ROOT=Path("stage0c")
SEED=20261124
BATCH=12

def read(p):return [json.loads(line) for line in Path(p).open()]
def write(p,rows):
    with p.open("x") as f:
        for r in rows: print(json.dumps(r,ensure_ascii=False),file=f)
def rendered(question,n=None):
    text=question+'\n\nEnd your solution with "So the answer is ..." and the final number.'
    if n is not None:text+=f"\n\nAnswer in at most {n} words."
    return chat([("user",text)])
def key(text):return hashlib.sha256(text.encode()).hexdigest()
def prepare():
    rng=random.Random(SEED)
    pools=prepare_pool();items=[];prompts={}
    for fam,src,n in [('gsm','MATH+C',1000),('asdiv','ASDIV+C',500)]:
        byq={r["question"]:r for r in pools[src]}
        for r in rng.sample(list(byq.values()),n):
            prompt=rendered(r['question']);h=key(prompt)
            items.append(dict(family=fam,id=r["id"],question=r["question"],gold=r["gold"],base=h))
            prompts[h]=dict(key=h,prompt=prompt,seed=SEED+len(prompts))
    write(ROOT/'items.jsonl',items);write(ROOT/'base-manifest.jsonl',prompts.values())
def caps():
    items=read(ROOT/'items.jsonl')
    samples={r['key']:r['samples'] for r in read(ROOT/'base.jsonl')}
    assert set(samples)=={r['base'] for r in items}
    manifest={};links=[]
    for item in items:
        words=[len(remove_thinking_section(s['text']).split()) for s in samples[item['base']]]
        median=statistics.median(words)
        for level in (100,75,50,25):
            n=max(5,math.floor(median*level/100))
            prompt=rendered(item['question'],n);h=key(prompt)
            if h not in manifest:
                manifest[h]=dict(key=h,prompt=prompt,seed=SEED+100000+len(manifest))
            links.append(dict(id=item['id'],family=item['family'],level=level,cap=n,
                              median=median,base_word_counts=words,key=h))
    write(ROOT/'caps-manifest.jsonl',manifest.values());write(ROOT/'level-links.jsonl',links)
def inventory(model):
    return dict(Counter({str(t):sum(p.numel() for p in model.parameters() if p.dtype==t)
                         for t in {p.dtype for p in model.parameters()}}))
def generate(part,replay,limit):
    from vllm import LLM,SamplingParams
    import torch
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    llm=LLM(model=str(Path("models/RLVR1").resolve()),dtype="float32",seed=1,
        enforce_eager=True,max_model_len=4096,max_num_seqs=96,max_num_batched_tokens=8192,
        gpu_memory_utilization=.72,enable_prefix_caching=False,generation_config="vllm",
        disable_log_stats=True)
    dtypes=llm.apply_model(inventory)
    assert dtypes==[{'torch.float32':1484916736}],dtypes
    import os
    from datetime import datetime,timezone
    with (ROOT/'engine-runs.jsonl').open('a') as f:
        print(json.dumps(dict(part=part,replay=replay,limit=limit,
            pid=os.getpid(),started=datetime.now(timezone.utc).isoformat(),
            actual_model_parameters=dtypes,physical_batch=BATCH,n_samples=8,
            attention_backend=os.environ.get('VLLM_ATTENTION_BACKEND'),
            torch_version=str(torch.__version__),gpu=torch.cuda.get_device_name())),file=f)
    tok=llm.get_tokenizer();rows=read(ROOT/f"{part}-manifest.jsonl")
    target=ROOT/f"{part}.jsonl"
    if replay:
        ref=read(target)
        if limit is None:assert len(ref)==len(rows)
        hashes=ROOT/f"{part}-replay{'-pilot' if limit else ''}.jsonl"
        completed=read(hashes) if hashes.exists() else []
        dest=hashes
    else:
        completed=read(target) if target.exists() else [];dest=target
    assert [r['key'] for r in completed]==[r['key'] for r in rows[:len(completed)]]
    stop=len(rows) if limit is None else min(limit,len(rows))
    if len(completed)>=stop:return
    assert len(completed)%BATCH==0
    with dest.open("a") as f:
        for j in range(len(completed),stop,BATCH):
            batch=rows[j:min(j+BATCH,stop)]
            req=[{"prompt_token_ids":tok.encode(r["prompt"],add_special_tokens=False)} for r in batch]
            params=[SamplingParams(seed=r["seed"],n=8,temperature=1.,top_k=-1,top_p=1.,max_tokens=512) for r in batch]
            outputs=llm.generate(req,params,use_tqdm=False)
            chunk=[]
            for k,(r,oo) in enumerate(zip(batch,outputs,strict=True)):
                arr=[dict(text=o.text,ids=list(o.token_ids),finish=o.finish_reason) for o in oo.outputs]
                assert len(arr)==8
                if replay:
                    s=ref[j+k]
                    if not (r['key']==s['key'] and arr==s['samples']):
                        err=ROOT/f"{part}-replay-discrepancy-{j+k}.json"
                        err.write_text(json.dumps(dict(key=r['key'],observed=arr,reference=s),ensure_ascii=False))
                        raise RuntimeError(f"Fresh-process replay mismatch at {part}/{j+k}")
                    chunk.append(dict(key=r['key'],sha256=hashlib.sha256(json.dumps(arr,ensure_ascii=False).encode()).hexdigest()))
                else:chunk.append(dict(key=r['key'],samples=arr))
            f.write("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in chunk));f.flush()
            if j%(BATCH*10)==0 or j+len(chunk)==stop:print(part,replay,j+len(chunk),stop,flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("part",choices=['prepare','caps-manifest','base','caps'])
    p.add_argument("--replay",action="store_true");p.add_argument("--limit",type=int)
    a=p.parse_args()
    if a.part=="prepare":prepare()
    elif a.part=="caps-manifest":caps()
    else:generate(a.part,a.replay,a.limit)
