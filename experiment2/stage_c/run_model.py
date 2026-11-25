"""Run one immutable release, reusing complete groups after an interruption."""
import fcntl
import json
import os
from pathlib import Path
import sys
import time

from panel import ROOT, manifest, load_lines, write_json


def run(label, folder, *, rows=None, root=ROOT, force_nf4=False):
    import torch
    from sweep import inventory
    from vllm import LLM, SamplingParams

    rows=manifest(label) if rows is None else rows
    path=root/"raw"/f"{label}.jsonl"
    path.touch(exist_ok=True)
    with path.open("rb+") as f:
        end=0
        for line in f:
            if not line.endswith(b"\n"):
                path.with_suffix(f".partial-{time.time_ns()}").write_bytes(line)
                f.truncate(end)
                break
            end+=len(line)
    done=load_lines(path)
    def check(g,r):
        assert (g["item_id"],g["version"],g["key"])==(r["item_id"],r["version"],r["key"])
        assert [s["seed"] for s in g["samples"]]==r["seeds"]
        assert all(s["tokens"]<=512 and isinstance(s["text"],str) for s in g["samples"])
    for g,r in zip(done,rows): check(g,r)
    assert len(done)<=len(rows)
    fp=label.startswith("1B-") and not force_nf4
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    if len(done)<len(rows):
        kwargs={} if fp else dict(quantization="bitsandbytes", load_format="bitsandbytes")
        llm=LLM(model=str(Path(folder).resolve()),dtype="float32" if fp else "bfloat16",
                seed=1,enforce_eager=True,max_model_len=4096,max_num_seqs=96,max_num_batched_tokens=8192,
                enable_prefix_caching=False,disable_log_stats=True,gpu_memory_utilization=.72 if fp else .78,
                generation_config="vllm",**kwargs)
        counts=llm.apply_model(inventory)
        print("Actual weight dtypes:",counts,flush=True)
        assert (set(counts[0])=={"torch.float32"} if fp else "torch.uint8" in counts[0] and "torch.bfloat16" in counts[0])
        tok=llm.get_tokenizer()
        bs=96//len(rows[0]["seeds"])
        with path.open("a") as f:
            for j in range(len(done),len(rows),bs):
                group=rows[j:j+bs]
                inp=[];params=[]
                for r in group:
                    ids=tok.encode(r["prompt"],add_special_tokens=False)
                    assert ids and len(ids)+512<=4096
                    for seed in r["seeds"]:
                        inp.append({"prompt_token_ids":ids})
                        params.append(SamplingParams(n=1,seed=seed,temperature=1.,top_p=1.,top_k=-1,max_tokens=512))
                t=time.monotonic()
                outputs=iter(llm.generate(inp,params,use_tqdm=False))
                elapsed=time.monotonic()-t
                for r in group:
                    samples=[]
                    for seed in r["seeds"]:
                        o=next(outputs).outputs[0]
                        samples.append(dict(seed=seed,text=o.text,tokens=len(o.token_ids),finish=o.finish_reason))
                    saved=dict(item_id=r["item_id"],version=r["version"],key=r["key"],samples=samples,
                               batch_seconds=elapsed,batch_groups=len(group))
                    check(saved,r)
                    print(json.dumps(saved,ensure_ascii=False),file=f)
                assert next(outputs,None) is None
                f.flush();os.fsync(f.fileno())
                print(label,j+len(group),"/",len(rows),flush=True)
    archive=load_lines(path)
    for g,r in zip(archive,rows,strict=True):check(g,r)
    write_json(root/f"{label}.done",dict(groups=len(archive),draws=sum(len(g["samples"]) for g in archive),
               decoding_seconds=sum(g["batch_seconds"]/g["batch_groups"] for g in archive)))


if __name__=="__main__":
    with Path(".t/gpu-1b.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        run(*sys.argv[1:])
