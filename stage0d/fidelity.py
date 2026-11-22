"""Hold gradients fixed while comparing actual optimizer trajectories."""
import gc,json,time,math
from collections import defaultdict
from pathlib import Path
import torch
import bitsandbytes as bnb
from transformers import AutoModelForCausalLM,AutoTokenizer
from safetensors import safe_open
from common import *
from fp32 import START,settings,synchronize
TENSORS=['model.embed_tokens.weight','lm_head.weight','model.layers.0.self_attn.q_proj.weight','model.layers.15.mlp.down_proj.weight']
def compare(a,b,start):
    dot=aa=bb=0.
    for x,y,z in zip(a.view(-1).split(2**20),b.view(-1).split(2**20),start.view(-1).split(2**20),strict=True):
        x=x.to(torch.float64)-z.double();y=y.to(torch.float64)-z.double()
        dot+=float(x.dot(y));aa+=float(x.dot(x));bb+=float(y.dot(y))
    assert aa>0 and bb>0
    return dict(cosine=dot/math.sqrt(aa*bb),norm_ratio=math.sqrt(bb/aa),reference_norm=math.sqrt(aa),candidate_norm=math.sqrt(bb))
@torch.no_grad()
def alt(p,g,m,v,step):
    # Persist BF16 moments and update FP32 policy in bounded chunks.
    for x,t,a,b in zip(*(z.view(-1).split(2**20) for z in (p,g,m,v)),strict=True):
        a.copy_(a.float().mul_(.9).add_(t,alpha=.1))
        b.copy_(b.float().mul_(.999).addcmul_(t,t,value=.001))
        den=b.float().sqrt_().div_(math.sqrt(1-.999**step)).add_(1e-8)
        x.addcdiv_(a.float(),den,value=-2e-6/(1-.9**step))
def main():
    import pyarrow.parquet as pq
    import random
    settings();torch.manual_seed(20261126)
    data=pq.read_table('data/gsm-train.parquet').to_pylist()
    idx=random.Random(20261126).sample(range(len(data)),80)
    tok=AutoTokenizer.from_pretrained(START)
    m=AutoModelForCausalLM.from_pretrained(START,dtype=torch.float32,attn_implementation='sdpa').cuda()
    m.train();m.config.use_cache=False;m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False})
    params=dict(m.named_parameters());opt=bnb.optim.AdamW8bit(m.parameters(),lr=2e-6,weight_decay=0.)
    grads=defaultdict(list);timings=[]
    for step in range(20):
        start=synchronize();opt.zero_grad(set_to_none=True)
        for j in idx[step*4:step*4+4]:
            row=data[j];ctx=tok.encode(row['question']+'\n',add_special_tokens=False);ans=tok.encode(row['answer'],add_special_tokens=False)
            seq=torch.tensor((ctx+ans)[:512],device='cuda')[None];label=seq.clone();label[:,:len(ctx)]=-100
            loss=m(seq,labels=label,use_cache=False).loss/4
            assert torch.isfinite(loss);loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.0)
        for name in TENSORS:grads[name].append(params[name].grad.detach().cpu())
        opt.step();timings.append(synchronize()-start)
        print('identical-gradient capture',step+1,flush=True)
    original8={k:params[k].detach().cpu() for k in TENSORS}
    capture_peak=torch.cuda.max_memory_allocated();del opt,params,m,loss;gc.collect();torch.cuda.empty_cache()
    rows={};refcpu={}
    def simulate(name,mode):
        torch.cuda.empty_cache();torch.cuda.reset_peak_memory_stats()
        with safe_open(str(START/'model.safetensors'),framework='pt',device='cpu') as f:s=f.get_tensor(name).float()
        p=torch.nn.Parameter(s.cuda());base=torch.cuda.memory_allocated()
        if mode=='bf16':
            m1=torch.zeros_like(p,dtype=torch.bfloat16);m2=torch.zeros_like(m1)
        else:
            optimizer=(torch.optim.AdamW([p],lr=2e-6,weight_decay=0.,foreach=False,fused=False) if mode=='fp32' else bnb.optim.AdamW8bit([p],lr=2e-6,weight_decay=0.))
        for step,g in enumerate(grads[name],1):
            p.grad=g.cuda()
            if mode=='bf16':alt(p,p.grad,m1,m2,step)
            else:optimizer.step()
            p.grad=None
        result=p.detach().cpu();peak=torch.cuda.max_memory_allocated()
        return s,result,dict(allocated_MiB=peak/2**20,increment_above_parameter_MiB=(peak-base)/2**20)
    for name in TENSORS:
        s,ref,p1=simulate(name,'fp32');_,test,p8=simulate(name,'8bit')
        assert torch.equal(test,original8[name]),name
        refcpu[name]=ref
        rows[name]=dict(shape=list(s.shape),elements=s.numel(),eight_bit=compare(ref,test,s),fp32_peak=p1,eight_bit_peak=p8)
        print(name,rows[name],flush=True)
    if any(row['eight_bit']['cosine']<.95 for row in rows.values()):
        for name in TENSORS:
            s,test,peak=simulate(name,'bf16');rows[name]['bf16_moments']=compare(refcpu[name],test,s);rows[name]['bf16_peak']=peak
    dump('M.json',dict(updates=20,source_indices=idx,examples_per_update=4,lr=2e-6,wd=0,gradient_capture_peak_MiB=capture_peak/2**20,
        trajectory_seconds=timings,rows=rows))
if __name__=='__main__':main()
