"""Amendment 2 split credit at sampled-token boundaries in the upstream packed batch."""
import numpy as np
import torch

def norm(x):
    a=np.asarray(x,dtype=np.float64)
    if np.ptp(a)==0:return np.zeros_like(a)
    return (a-a.mean())/(a.std()+1e-8)

def token_boundary(ids,tokenizer,carry_forecast):
    if not carry_forecast:return 0
    # Include the token containing the newline. A missing newline makes the
    # entire first physical line the attempted forecast.
    for i,token in enumerate(ids):
        if '\n' in tokenizer.decode([int(token)],skip_special_tokens=True,clean_up_tokenization_spaces=False):return i+1
    return len(ids)

def components(task,fore):
    return norm(task), norm(fore), np.ptp(task)>0, np.ptp(fore)>0

def both_constant(metrics):
    return np.ptp(metrics['taste_task'])==0 and np.ptp(metrics['taste_forecast'])==0

def apply_packed(packed,metadata,tokenizer,k):
    task=metadata.pop('taste_task');fc=metadata.pop('taste_forecast');carries=metadata.pop('taste_header')
    assert len(task)==len(fc)==len(carries)==len(packed.original_responses) and len(task)%k==0
    advances=[];actives=[]
    for start in range(0,len(task),k):
        ta,fa,tactive,factive=components(task[start:start+k],fc[start:start+k])
        for j in range(k):
            idx=start+j
            ids=[t for t in packed.original_responses[idx] if t!=tokenizer.pad_token_id]
            cut=token_boundary(ids,tokenizer,carries[idx])
            header=np.arange(len(ids))<cut
            advances.append(torch.from_numpy(np.where(header,fa[j],ta[j]).astype(np.float32)))
            actives.append(torch.from_numpy(np.where(header,factive,tactive)))
    advantages=[]
    for mask in packed.response_masks:
        origin=mask.clone();ad=torch.zeros_like(mask,dtype=torch.float32)
        for sid in origin.unique().tolist():
            if sid==0:continue
            locations=origin==sid
            assert locations.sum()==len(advances[sid-1])
            ad[locations]=advances[sid-1]
            mask[locations]=mask[locations]*actives[sid-1].long()
        advantages.append(ad)
    packed.advantages=advantages
    return advantages
