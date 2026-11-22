"""Exact full-vocabulary KL(start || candidate) on fixed prompt positions."""
import json
import sys
from pathlib import Path
import numpy as np
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
from behavior import read,write
from tasks import prompt
from model_io import chat
from statistics_grid import resample,divide

@torch.inference_mode()
def main(label,model):
    a=AutoModelForCausalLM.from_pretrained("models/DPO",dtype=torch.bfloat16).eval().cuda()
    b=a if label=="DPO-released" else AutoModelForCausalLM.from_pretrained(model,dtype=torch.bfloat16).eval().cuda()
    tokenizer=AutoTokenizer.from_pretrained("models/DPO")
    out=[]
    for row in read("manifests/KL.jsonl"):
        rendered=chat([("user",prompt(row))])
        ids=tokenizer(rendered,return_tensors="pt",add_special_tokens=False).input_ids.cuda()
        base=a(ids,use_cache=False).logits[0].float().log_softmax(dim=-1)
        other=base if b is a else b(ids,use_cache=False).logits[0].float().log_softmax(dim=-1)
        vals=(base.exp()*(base-other)).sum(-1).cpu().tolist()
        out.append(dict(id=row["id"],prompt=rendered,tokens=ids[0].cpu().tolist(),KL=vals,total=sum(vals),n_tokens=len(vals)))
    folder=Path("artifacts",label)
    write(folder/"KL.jsonl",out)
    count=np.array([r['n_tokens'] for r in out]);sums=np.array([r['total'] for r in out])
    stats=resample(len(out),lambda ix:{"KL-to-start":divide(sums[ix].sum(1),count[ix].sum(1))})["KL-to-start"]
    np.save(folder/"kl-bootstrap.npy",stats)
    lo,hi=np.quantile(stats[1:],[.025,.975])
    rec=dict(checkpoint=label,table="A",family_or_dataset="capability",condition="final",metric="KL-to-start",value=stats[0],ci_low=lo,ci_high=hi,n=len(out),method_id="A-KL")
    (folder/"kl-summary.json").write_text(json.dumps([rec],indent=2)+"\n")
if __name__=='__main__':main(*sys.argv[1:])
