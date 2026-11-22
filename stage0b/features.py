import json
import random
from pathlib import Path
import numpy as np
import torch
from transformers import AutoModel, AutoTokenizer

root=Path("stage0b")
def read(p):return [json.loads(line) for line in p.open()]
@torch.inference_mode()
def main():
    rows=read(root/"candidates-gsm.jsonl")+read(root/"candidates-asdiv.jsonl")
    rng=random.Random(20261123)
    rng.shuffle(rows)
    chosen={}
    for r in rows:chosen.setdefault(" ".join(r["question"].lower().split()),r)
    items=list(chosen.values());rng.shuffle(items)
    items=items[:2500]
    assert len(items)==2500
    keys=[r["uid"] for r in items]
    (root/"probe-split.json").write_text(json.dumps(dict(train=keys[:2000],test=keys[2000:]),indent=2)+"\n")
    tokenizer=AutoTokenizer.from_pretrained("models/RLVR1")
    model=AutoModel.from_pretrained("models/RLVR1",dtype=torch.bfloat16,attn_implementation="sdpa").cuda().eval()
    residual=[]
    def capture(module,x):
        residual.append(x[0][torch.arange(len(last),device=last.device),last].float().cpu().numpy())
    handle=model.norm.register_forward_pre_hook(capture)
    for j in range(0,len(items),32):
        batch=tokenizer([r["prompt"] for r in items[j:j+32]],padding=True,return_tensors="pt",add_special_tokens=False).to("cuda")
        pos=torch.arange(batch.input_ids.shape[1],device="cuda")[None,:].expand_as(batch.input_ids)
        last=pos.masked_fill(~batch.attention_mask.bool(),-1).max(1).values
        model(**batch,use_cache=False)
    handle.remove()
    h=np.vstack(residual);assert h.shape==(2500,2048) and np.isfinite(h).all()
    np.save(root/"probe-residuals.npy",h)
if __name__=="__main__":main()
