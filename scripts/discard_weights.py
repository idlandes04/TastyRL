"""Count bitwise weight changes on CPU before discarding Phase 1 weights."""
import sys
from pathlib import Path
import torch
from safetensors.torch import load_file
from atomic_io import json_write

def load(folder):
    tensors={}
    files=sorted(folder.glob("*.safetensors")) or sorted(folder.glob("pytorch_model*.bin"))
    for file in files:
        part=load_file(str(file)) if file.suffix==".safetensors" else torch.load(file,weights_only=True,map_location="cpu",mmap=True)
        if tensors.keys() & part.keys():raise ValueError("Duplicate checkpoint key")
        tensors.update(part)
    if not tensors:raise ValueError(f"No model tensors in {folder}")
    return tensors

def main(folder):
    dirs=[p.parent for p in (folder/"weights").glob("*/config.json")]
    if len(dirs)!=1:raise ValueError(f"Expected a single discarded checkpoint, got {dirs}")
    initial=load(Path("models/DPO"));trained=load(dirs[0])
    if initial.keys()!=trained.keys():raise ValueError("Discarded model parameter names differ from DPO")
    torch.set_num_threads(4)
    output={}
    for name,param in initial.items():
        other=trained[name]
        if param.shape!=other.shape:raise ValueError(name)
        changed=0
        for x,y in zip(param.reshape(-1).split(4_194_304),other.reshape(-1).split(4_194_304),strict=True):
            changed+=torch.count_nonzero(x.to(y.dtype)!=y).item()
        output[name]={"elements":param.numel(),"changed":changed,"saved_dtype":str(other.dtype),"start_dtype":str(param.dtype)}
    json_write(folder/"full-weight-check.json",dict(elements=sum(x["elements"] for x in output.values()),
               changed=sum(x["changed"] for x in output.values()),tensor_count=len(output),tensors=output))

if __name__=="__main__":main(Path(sys.argv[1]))
