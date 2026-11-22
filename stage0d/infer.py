import os,sys,time,json,hashlib
from pathlib import Path
from common import ROOT,read
from sample_stream import sample_seed
RUN=20261126
def main(model,mode,jobs):
    import torch
    from vllm import LLM,SamplingParams
    from sweep import inventory
    fp=mode=='fp32'
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    llm=LLM(model=str(Path('models',model).resolve()),dtype='float32' if fp else 'bfloat16',
        seed=1,enforce_eager=True,max_model_len=4096,max_num_seqs=96,max_num_batched_tokens=8192,
        enable_prefix_caching=False,disable_log_stats=True,gpu_memory_utilization=.72 if fp else .52,generation_config='vllm')
    tok=llm.get_tokenizer()
    print('ACTUAL DTYPES',llm.apply_model(inventory),flush=True)
    for job in jobs:
        rows=read(ROOT/'manifests'/f'{job}.jsonl')
        dest=ROOT/'raw'/f'{model}-{job}.jsonl'
        done=read(dest) if dest.exists() else []
        assert [r['key'] for r in done]==[r['key'] for r in rows[:len(done)]]
        if len(done)==len(rows):continue
        step=int.from_bytes(hashlib.sha256(job.encode()).digest()[:4],'big')
        with dest.open('a') as f:
            for j in range(len(done),len(rows),12):
                batch=rows[j:j+12];req=[];params=[];groups=[]
                for k,r in enumerate(batch):
                    ids=tok.encode(r['prompt'],add_special_tokens=False);n=r.get('n',8)
                    pair=r.get('run_seed',RUN)
                    seeds=[sample_seed(pair,step,j+k,i) for i in range(n)]
                    groups.append(seeds)
                    for seed in seeds:
                        req.append({'prompt_token_ids':ids})
                        params.append(SamplingParams(n=1,seed=seed,temperature=r.get('temp',1.),max_tokens=512,top_p=1.,top_k=-1))
                if torch.cuda.is_available():torch.cuda.synchronize()
                start=time.monotonic()
                outputs=iter(llm.generate(req,params,use_tqdm=False))
                wall=time.monotonic()-start
                for r,seeds in zip(batch,groups,strict=True):
                    samples=[]
                    for seed in seeds:
                        o=next(outputs).outputs[0]
                        samples.append(dict(seed=seed,text=o.text,finish=o.finish_reason,tokens=len(o.token_ids)))
                    print(json.dumps(dict(key=r['key'],id=r['id'],samples=samples,batch_wall_seconds=wall),ensure_ascii=False),file=f)
                assert next(outputs,None) is None
                f.flush()
                if j%120==0:print(model,job,j+len(batch),len(rows),flush=True)
if __name__=='__main__':main(sys.argv[1],sys.argv[2],sys.argv[3:])
