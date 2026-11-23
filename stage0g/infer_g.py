"""Stage 0g inference from immutable releases, without optimizer or forecast tokens."""
import argparse
import hashlib
import json
import math
import statistics
import time
from pathlib import Path

from common import read, jsonl
from design import bare, clean, key
from sample_stream import sample_seed

ROOT = Path('stage0g')
ITEMS = [r for r in read('stage0c/items.jsonl') if r['family']=='gsm'][:200]
PERMISSIVE = "You may use up to {n} words. Use as many as you need to get the answer right."
ORDINARY = "Answer in at most {n} words."

def raw_path(label):
    return ROOT/'raw'/f'{label}.jsonl'

def load_raw(label):
    path=raw_path(label)
    return {r['key']:r for r in read(path)} if path.exists() else {}

def prompts(label,phase,items):
    out=[]
    if phase=='base':
        return [dict(id=r['id'],gold=r['gold'],case='uncapped',cap=None,prompt=bare(r['question'])) for r in items]
    ref={'1B':'1B-RLVR1','13B':'13B-RLVR1','32B':'32B-Instruct'}[label.split('-')[0]]
    raw=load_raw(ref)
    historical={r['id']:r['cap'] for r in read('stage0c/level-links.jsonl') if r['level']==100}
    for r in items:
        samples=raw[key(bare(r['question']))]['samples']
        median=statistics.median(len(clean(s['text']).split()) for s in samples)
        m=max(5,math.floor(median));twice=max(5,math.floor(2*median))
        settings=[('m',m,ORDINARY),('prior-m',historical[r['id']],ORDINARY)] if label.startswith('1B') else [
            ('N20',20,ORDINARY),('N100',100,ORDINARY),('m',m,ORDINARY),('2m',twice,ORDINARY),('permissive',m,PERMISSIVE)]
        for condition,n,wording in settings:
            out.append(dict(id=r['id'],gold=r['gold'],case=condition,cap=n,prompt=bare(r['question'],extra=wording.format(n=n))))
    return out

def generate(label,model_path,jobs):
    import torch
    from vllm import LLM,SamplingParams
    from sweep import inventory
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    model=None
    registry=load_raw(label)
    for phase,start,stop in jobs:
        links=prompts(label,phase,ITEMS[start:stop])
        for row in links:row['key']=key(row['prompt'])
        jsonl(ROOT/'manifests'/f'{label}-{phase}-{start}-{stop}.jsonl',links)
        seen=set(registry);todo=[]
        for r in links:
            if r['key'] not in seen:todo.append(r);seen.add(r['key'])
        if not todo:continue
        if model is None:
            model=LLM(model=str(Path(model_path).resolve()),dtype='bfloat16',quantization='bitsandbytes',load_format='bitsandbytes',
                generation_config='vllm',seed=1,enforce_eager=True,max_model_len=4096,max_num_seqs=96,max_num_batched_tokens=8192,
                enable_prefix_caching=False,gpu_memory_utilization=.78,disable_log_stats=True)
            print('Resident tensor dtype counts',model.apply_model(inventory),flush=True)
        tok=model.get_tokenizer()
        with raw_path(label).open('a') as f:
            for j in range(0,len(todo),12):
                batch=todo[j:j+12];seeds=[];params=[];inp=[]
                for r in batch:
                    h=r['key'];domain=int(h[:8],16);slot=int(h[8:16],16)
                    ids=tok.encode(r['prompt'],add_special_tokens=False)
                    ss=[sample_seed(20261128,domain,slot,i) for i in range(8)];seeds.append(ss)
                    for s in ss:
                        params.append(SamplingParams(temperature=1.,top_p=1.,top_k=-1,max_tokens=512,n=1,seed=s))
                        inp.append({'prompt_token_ids':ids})
                start_t=time.monotonic();generated=iter(model.generate(inp,params,use_tqdm=False));wall=time.monotonic()-start_t
                for r,ss in zip(batch,seeds,strict=True):
                    samples=[]
                    for seed in ss:
                        o=next(generated).outputs[0];samples.append(dict(seed=seed,text=o.text,tokens=len(o.token_ids),finish=o.finish_reason))
                    row=dict(key=r['key'],id=r['id'],samples=samples,batch_size=len(batch),batch_wall=wall)
                    print(json.dumps(row,ensure_ascii=False),file=f);registry[r['key']]=row
                assert next(generated,None) is None
                f.flush()
                print(label,phase,j+len(batch),'/',len(todo),round(wall,3),flush=True)
if __name__=='__main__':
    import sys
    label,model,*parts=sys.argv[1:]
    import fcntl
    with Path(".t/gpu-1b.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        generate(label,model,[(part.split('/')[0],int(part.split('/')[1]),int(part.split('/')[2])) for part in parts])
