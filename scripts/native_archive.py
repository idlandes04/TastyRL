"""Losslessly store duplicate B-checkpoint model bytes in their existing final model."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

from atomic_io import json_write
from discard_weights import load

BLOCK=8*1024*1024

def transfer(source,count,put):
    while count:
        data=source.read(min(count,BLOCK))
        if not data:raise EOFError("Truncated checkpoint")
        put(data)
        count-=len(data)

def tensors(path):
    import torch
    from torch._subclasses.fake_tensor import FakeTensorMode
    with FakeTensorMode():
        state=torch.load(path,weights_only=False,map_location="cpu",mmap=True)
    locations=[]
    for name,t in state["module"].items():
        if t.is_contiguous() and t.numel():
            start=t.untyped_storage()._checkpoint_offset+t.storage_offset()*t.element_size()
            locations.append((start,t.numel()*t.element_size(),name))
    return sorted(locations)

def reference(tensor):
    import torch
    return memoryview(tensor.reshape(-1).view(torch.uint8).numpy())

def reconstruct(manifest,put):
    saved=json.loads(manifest.read_text())
    model=load(Path(saved["model"]))
    cur=0;h=hashlib.sha256()
    def output(data):
        h.update(data)
        if put is not None:put(data)
    with gzip.open(manifest.with_suffix(".gaps.gz"),"rb") as gaps:
        for start,size,name in saved["ranges"]:
            transfer(gaps,start-cur,output)
            value=reference(model[name])
            if len(value)!=size:raise ValueError(name)
            output(value);cur=start+size
        transfer(gaps,saved["size"]-cur,output)
        if gaps.read(1):raise ValueError("Unexpected extra archive bytes")
    if h.hexdigest()!=saved["sha256"]:raise ValueError("Native checkpoint reconstruction hash mismatch")

def compact(path,model):
    manifest=path.with_name(path.name+".reconstruct.json")
    if manifest.exists() and not path.exists():return
    values=load(model)
    size=path.stat().st_size;cur=0;ranges=[];h=hashlib.sha256()
    gaps=manifest.with_suffix(".gaps.gz")
    with path.open("rb") as stream,gzip.open(gaps,"wb",compresslevel=1) as other:
        def keep(data):
            h.update(data);other.write(data)
        for start,n,name in tensors(path):
            if start<cur or name not in values:continue
            transfer(stream,start-cur,keep);cur=start
            expected=reference(values[name])
            same=len(expected)==n
            pos=0
            while same and pos<n:
                block=stream.read(min(BLOCK,n-pos))
                if not block:raise EOFError("Truncated native checkpoint")
                same=block==expected[pos:pos+len(block)]
                pos+=len(block)
            if same:
                h.update(expected);cur+=n;ranges.append([start,n,name])
            else:stream.seek(start)
        transfer(stream,size-cur,keep)
    json_write(manifest,dict(model=str(model.resolve()),size=size,sha256=h.hexdigest(),ranges=ranges))
    reconstruct(manifest,None)
    if gaps.stat().st_size+manifest.stat().st_size < size//2:
        path.unlink()
        print(f"Verified lossless native archive {manifest}",flush=True)
    else:
        gaps.unlink();manifest.unlink()

def restore(manifest):
    path=Path(str(manifest).removesuffix(".reconstruct.json"))
    if path.exists():raise FileExistsError(path)
    tmp=path.with_suffix(".restoring")
    with tmp.open("xb") as out:reconstruct(manifest,out.write)
    tmp.replace(path)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    sub=cli.add_subparsers(dest="action",required=True)
    c=sub.add_parser("compact");c.add_argument("native",type=Path);c.add_argument("model",type=Path)
    c=sub.add_parser("restore");c.add_argument("manifest",type=Path)
    args=cli.parse_args()
    if args.action=="compact":compact(args.native,args.model)
    else:restore(args.manifest)
