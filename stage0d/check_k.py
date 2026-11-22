from collections import Counter
from safetensors import safe_open
import torch
from common import dump
with safe_open('models/RLVR1/model.safetensors',framework='pt') as f:
    d=Counter();bad=0
    for name in f.keys():
        t=f.get_tensor(name);d[str(t.dtype)]+=t.numel()
        for v in t.view(-1).split(2**20):
            bad+=int((v.float()!=v.to(torch.bfloat16).float()).sum())
dump('precision.json',dict(serialized_dtypes=d,non_bf16_representable=bad,elements=sum(d.values())))
