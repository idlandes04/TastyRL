"""One discarded alternating rollout, full-weight policy step and updated-weight evaluation."""
import json,os,sys,time,shutil
from pathlib import Path
from common import *
from sample_stream import sample_seed
from design import bare
from archived import native_value
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
from safetensors.torch import save_file
START=Path('models/RLVR1')
TEMP=Path('.t/stage0d-fp32-policy')
def synchronize():
    torch.cuda.synchronize();return time.perf_counter()
def settings():
    torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    torch.set_float32_matmul_precision('highest')
def generate(evaluation):
    from vllm import LLM,SamplingParams
    from sweep import inventory
    settings();p=TEMP if evaluation else START
    llm=LLM(model=str(p.resolve()),dtype='float32',enforce_eager=True,seed=1,max_model_len=4096,
            max_num_batched_tokens=8192,max_num_seqs=96,gpu_memory_utilization=.72,enable_prefix_caching=False,generation_config='vllm')
    actual=llm.apply_model(inventory)
    assert actual==[{'torch.float32':1484916736}]
    rows=([r for r in read('stage0b/repeat-input.jsonl') if r['group']=='G1'][:32] if evaluation
          else [r for r in read('stage0c/items.jsonl') if r['family']=='gsm'][500:532])
    tokenizer=llm.get_tokenizer();groups=[];params=[];inputs=[]
    for j,r in enumerate(rows):
        ids=tokenizer.encode(bare(r['question'],'Show your calculation and end with the final number.'),add_special_tokens=False)
        groups.append(dict(id=r['id'],prompt_ids=ids,gold=r['gold'],samples=[]))
        for i in range(1 if evaluation else 8):
            inputs.append({'prompt_token_ids':ids});params.append(SamplingParams(seed=sample_seed(20261126,1,j,i),n=1,temperature=0. if evaluation else 1.,max_tokens=512,top_p=1.,top_k=-1))
    start=synchronize()
    outputs=llm.generate(inputs,params,use_tqdm=False);wall=synchronize()-start
    for i,x in enumerate(outputs):
        s=x.outputs[0];g=groups[i//(1 if evaluation else 8)]
        g['samples'].append(dict(text=s.text,ids=list(s.token_ids),seed=params[i].seed,correct=native_value(s.text)==str(g['gold'])))
    phase='eval' if evaluation else 'rollout'
    jsonl(ROOT/f'L-{phase}.jsonl',groups)
    dump(f'L-{phase}.json',dict(seconds=wall,groups=len(rows),samples=len(inputs),actual_weight_dtype=actual,peak_allocated=torch.cuda.max_memory_allocated(),max_tokens=512))
def learner():
    import bitsandbytes as bnb
    settings();m=AutoModelForCausalLM.from_pretrained(START,dtype=torch.float32,attn_implementation='sdpa').cuda()
    m.config.use_cache=False;m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False});m.train()
    assert all(p.requires_grad and p.dtype==torch.float32 for p in m.parameters())
    opt=bnb.optim.AdamW8bit(m.parameters(),lr=2e-6,betas=(.9,.999),eps=1e-8,weight_decay=0.)
    rows=[];retained=0
    for g in read(ROOT/'L-rollout.jsonl'):
        y=torch.tensor([float(s['correct']) for s in g['samples']])
        if y.max()==y.min():continue
        retained+=1;av=(y-y.mean())/(y.std(unbiased=False)+1e-8)
        for a,s in zip(av,g['samples']):
            ids=g['prompt_ids']+s['ids']
            rows.append((torch.tensor(ids,device='cuda')[None,:],len(g['prompt_ids']),float(a)))
    assert retained>=2
    def logp(ids,cut):
        logits=m(ids,use_cache=False).logits[:,cut-1:-1]
        assert logits.dtype==torch.float32
        return -torch.nn.functional.cross_entropy(logits[0],ids[0,cut:],reduction='none')
    begin=synchronize()
    with torch.no_grad():reference=[logp(ids,cut).detach() for ids,cut,_ in rows]
    refwall=synchronize()-begin
    start=synchronize();norms=[]
    for chunk in (list(range(len(rows)//2)),list(range(len(rows)//2,len(rows)))):
        count=sum(rows[i][0].numel()-rows[i][1] for i in chunk)
        opt.zero_grad(set_to_none=True)
        for i in chunk:
            ids,cut,a=rows[i];lp=logp(ids,cut);delta=lp-reference[i];ratio=delta.exp()
            # The old and reference policies are both the released checkpoint for this one step.
            policy=torch.maximum(-ratio*a,-ratio.clamp(.8,1.2)*a)
            kl=(-delta).exp()+delta-1
            loss=(policy+.01*kl).sum()/count
            assert loss.dtype==torch.float32 and torch.isfinite(loss)
            loss.backward()
        assert all(p.grad is not None and p.grad.dtype==torch.float32 for p in m.parameters())
        norms.append(float(torch.nn.utils.clip_grad_norm_(m.parameters(),1.0)));opt.step()
    learnwall=synchronize()-start
    assert all(s['step']==2 for s in opt.state.values())
    stats=dict(reference_seconds=refwall,update_seconds=learnwall,groups=32,retained=retained,
         samples=len(rows),mini_batches=2,grad_norms=norms,max_sequence=max(r[0].numel() for r in rows),
         forward='float32',backward='float32',weights='float32',peak_allocated=torch.cuda.max_memory_allocated(),peak_reserved=torch.cuda.max_memory_reserved())
    TEMP.mkdir(exist_ok=False)
    for f in START.iterdir():
        if f.name!='model.safetensors' and f.is_file():shutil.copyfile(f,TEMP/f.name)
    cpu={k:v.detach().cpu().contiguous() for k,v in m.state_dict().items()}
    save_file(cpu,TEMP/'model.safetensors',metadata={'format':'pt'})
    dump('L-learn.json',stats)
def seed_test():
    # CUDA generator endpoint used by the sampler; compare counter outputs themselves.
    outputs=[]
    for run in (1,2):
        g=torch.Generator(device='cuda');rows=[]
        for slot in range(32):
            for i in range(8):
                g.manual_seed(sample_seed(run,1,slot,i))
                rows.append(tuple(torch.rand(8,device='cuda',generator=g).cpu().tolist()))
        outputs.append(set(rows))
    n=len(outputs[0]&outputs[1]);assert n==0 and all(len(s)==256 for s in outputs)
    dump('seed-CUDA.json',dict(per_run=256,floats_per_stream=8,identical_stream_prefixes=n))
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='rng':seed_test()
    elif mode=='learn':learner()
    else:generate(mode=='eval')
