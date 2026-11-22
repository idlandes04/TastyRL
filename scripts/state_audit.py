"""Verify native resume by hashing every master and optimizer-state byte."""
import hashlib
import json
from pathlib import Path

def fingerprint(learner):
    import torch
    native=learner.model.optimizer
    def digest(value):
        if torch.is_tensor(value):
            flat=value.detach().contiguous().reshape(-1)
            h=hashlib.sha256()
            for chunk in flat.split(4_194_304):
                h.update(chunk.cpu().view(torch.uint8).numpy())
            return dict(dtype=str(value.dtype),shape=list(value.shape),sha256=h.hexdigest())
        if isinstance(value,dict):
            return {str(k):digest(v) for k,v in value.items()}
        if isinstance(value,(list,tuple)):
            return [digest(v) for v in value]
        if isinstance(value,(str,int,float,bool)) or value is None:
            return value
        raise TypeError(f"Unrecognized optimizer state type {type(value)}")
    return dict(masters=digest(native.single_partition_of_fp32_groups),
                optimizer=digest(native.optimizer.state_dict()),
                scheduler=digest(learner.scheduler.state_dict()))

def verify(learner, stored, folder, step):
    actual=fingerprint(learner)
    if actual!=stored:
        raise RuntimeError("Restored optimizer, scheduler or master weights differ from the saved fingerprint")
    path=Path(folder).parent/f"resume-verified-{step}.json"
    path.write_text(json.dumps(actual,sort_keys=True,indent=2)+"\n")

def save_reference(model, destination):
    """Share the frozen DPO file only after a bitwise check of all tensors."""
    import os
    import torch
    target=Path(destination)
    src=Path(__file__).resolve().parents[1]/"models/DPO/pytorch_model.bin"
    reference=torch.load(src,weights_only=True,map_location="cpu",mmap=True)
    state=model.state_dict()
    match=state.keys()==reference.keys()
    for name,tensor in state.items():
        if not match:break
        other=reference[name]
        match=(tensor.shape==other.shape and tensor.dtype==other.dtype and
               torch.equal(tensor.detach().cpu().reshape(-1).view(torch.uint8),
                           other.reshape(-1).view(torch.uint8)))
    temp=target.with_name(target.name+".partial")
    if temp.exists():raise FileExistsError(temp)
    if match:os.link(src,temp)
    else:torch.save(state,temp)
    os.replace(temp,target)
