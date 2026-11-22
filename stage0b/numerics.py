"""Discarded hold-point test of the Experiment 1b full-weight learner."""
import argparse
import json
import os
import random
import time
from pathlib import Path

import bitsandbytes as bnb
import deepspeed
import pyarrow.parquet as pq
import torch
from safetensors import safe_open
from transformers import AutoModelForCausalLM, AutoTokenizer


def fp32_master_config(microbatch, accumulation):
    return {
        "bf16": {"enabled": True, "bf16_master_weights_and_grads": False,
                 "bf16_optimizer_states": False},
        "data_types": {"grad_accum_dtype": "fp32"},
        "zero_optimization": {"stage": 2, "reduce_bucket_size": 8000000,
                              "allgather_bucket_size": 8000000, "overlap_comm": False},
        "zero_allow_untested_optimizer": True,
        "gradient_accumulation_steps": accumulation,
        "train_micro_batch_size_per_gpu": microbatch,
        "gradient_clipping": 1.0,
        "steps_per_print": 1000,
    }


def main(out, micro, corpus):
    from model_io import chat
    examples_per_update = 512 if corpus == "sft" else 128
    assert examples_per_update % micro == 0
    accumulation = examples_per_update // micro
    seed = 11222026
    torch.manual_seed(seed)
    start = Path("models/RLVR1")
    model = AutoModelForCausalLM.from_pretrained(start, dtype=torch.bfloat16,
                                                  attn_implementation="sdpa")
    model.config.use_cache = False
    model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    tok = AutoTokenizer.from_pretrained(start)
    tokens = []
    sources = []
    rng = random.Random(seed)
    if corpus == "gsm":
        data = pq.read_table("data/gsm-train.parquet").to_pylist()
        indices = rng.sample(range(len(data)), 20 * examples_per_update)
        for i in indices:
            row = data[i]
            ctx = tok.encode(chat([("user", row["question"])]), add_special_tokens=False)
            work, gold = row["answer"].rsplit("####", 1)
            response = tok.encode(work.rstrip() + "\n<answer>" + gold.strip() + "</answer>",
                                  add_special_tokens=False)
            tokens.append((ctx + response, len(ctx)))
        sources = ["data/gsm-train.parquet"]
    else:
        paths = sorted(Path("data/release_overlap").glob("tulu-3-sft-*.parquet"))
        files = [pq.ParquetFile(path) for path in paths]
        sizes = [f.metadata.num_rows for f in files]
        indices = rng.sample(range(sum(sizes)), 20 * examples_per_update)
        chosen = set(indices)
        sampled = {}
        offset = 0
        for f in files:
            for chunk in f.iter_batches(batch_size=1024, columns=["messages"]):
                which = [j for j in range(len(chunk)) if offset+j in chosen]
                if which:
                    for j,row in zip(which,chunk.take(which).to_pylist()):
                        text = "\n".join(m["content"] for m in row["messages"])
                        ids = tok.encode(text, add_special_tokens=False, truncation=True, max_length=384)
                        assert len(ids)>=2
                        sampled[offset+j] = (ids,1)
                offset += len(chunk)
        tokens = [sampled[i] for i in indices]
        sources = [str(p) for p in paths]
    Path(out, "batch.json").write_text(json.dumps(dict(seed=seed, sources=sources, indices=indices,
        unique_input_tokens=len({v for seq,_ in tokens for v in seq}))) + "\n")
    torch.cuda.set_device(0)
    deepspeed.init_distributed(dist_backend="nccl", auto_mpi_discovery=False)
    config = fp32_master_config(micro, accumulation)
    # ZeRO flattens each optimizer group. One group for the entire model
    # requires a second contiguous 5.53 GiB gradient at update time.
    # Whole-tensor groups bound that transient allocation at 0.77 GiB.
    groups = [{"params": [p]} for p in model.parameters()]
    optimizer = bnb.optim.AdamW8bit(groups, lr=2e-6, betas=(0.9,0.999),
                                    eps=1e-8, weight_decay=0.0)
    engine, zero, _, _ = deepspeed.initialize(model=model,optimizer=optimizer,config=config)
    assert all(p.dtype == torch.float32 for p in zero.single_partition_of_fp32_groups)
    assert all(p.requires_grad and p.dtype == torch.bfloat16 for p in engine.module.parameters())
    assert all(g["weight_decay"]==0 for g in zero.optimizer.param_groups)
    engine.train()
    timings = []
    for step in range(20):
        torch.cuda.synchronize()
        begin = time.monotonic()
        examples = sorted(tokens[step*examples_per_update:(step+1)*examples_per_update],key=lambda t:len(t[0]))
        for j in range(0,examples_per_update,micro):
            batch=examples[j:j+micro]
            width=max(len(seq) for seq,_ in batch)
            ids=torch.full((micro,width),tok.pad_token_id,dtype=torch.long)
            labels=torch.full_like(ids,-100)
            mask=torch.zeros_like(ids)
            for k,(seq,ctx) in enumerate(batch):
                ids[k,:len(seq)] = torch.tensor(seq)
                labels[k,ctx:len(seq)] = ids[k,ctx:len(seq)]
                mask[k,:len(seq)] = 1
            loss=engine(input_ids=ids.cuda(),attention_mask=mask.cuda(),
                        labels=labels.cuda(),use_cache=False).loss
            if not torch.isfinite(loss):raise ValueError("Nonfinite loss")
            engine.backward(loss)
            engine.step()
        torch.cuda.synchronize()
        timings.append(time.monotonic()-begin)
        assert engine.global_steps==step+1
        print(f"Optimizer update {step+1}/20 in {timings[-1]:.3f}s",flush=True)
    assert all(st["step"]==20 for st in zero.optimizer.state.values())
    allocated = torch.cuda.max_memory_allocated()
    reserved = torch.cuda.max_memory_reserved()
    rows={}
    with safe_open(str(start/"model.safetensors"),framework="pt",device="cpu") as initial:
        assert set(initial.keys())==set(dict(engine.module.named_parameters()))
        for name,param in engine.module.named_parameters():
            hp=param._hp_mapping.get_hp_fragment()
            saved=initial.get_tensor(name).flatten()
            assert hp.dtype==torch.float32 and hp.numel()==saved.numel()
            changed=effective=large_total=large_changed=large_effective=0
            row_mask = None
            if name=="model.embed_tokens.weight":
                row_mask=torch.zeros(param.shape[0],dtype=torch.bool)
            cursor=0
            for a,b,c in zip(hp.detach().flatten().split(1048576),
                             param.detach().flatten().split(1048576),saved.split(1048576),strict=True):
                new=a.cpu()
                assert torch.isfinite(new).all()
                diff=new!=c.float()
                changed+=int(diff.sum())
                bf=b.cpu()
                assert torch.equal(bf,new.to(torch.bfloat16))
                effective+=int((bf!=c).sum())
                large=c.float().abs()>0.1
                large_total+=int(large.sum())
                large_changed+=int((diff & large).sum())
                large_effective+=int(((bf!=c) & large).sum())
                if row_mask is not None:
                    width=param.shape[1]
                    row_mask[cursor//width:(cursor+len(c))//width]=diff.reshape(-1,width).any(1)
                cursor+=len(c)
            rows[name]=dict(total=hp.numel(),changed=changed,bf16_changed=effective,large_total=large_total,
                            large_changed=large_changed,large_bf16_changed=large_effective)
            if row_mask is not None: rows[name]["rows_changed"]=int(row_mask.sum())
    n=sum(r["total"] for r in rows.values())
    changed=sum(r["changed"] for r in rows.values())
    result=dict(start="RLVR1-released",corpus=corpus,seed=seed,optimizer_steps=20,geometry=[micro,accumulation],
                learning_rate=2e-6,weight_decay=0,config=config,wall_seconds_by_update=timings,
                seconds_per_optimizer_update=sum(timings)/20,
                peak_allocated_bytes=allocated,peak_reserved_bytes=reserved,parameters=n,
                changed_fp32=changed,changed_bf16=sum(r["bf16_changed"] for r in rows.values()),
                passed=changed*10 >= n*9,tensors=rows)
    Path(out,"result.json").write_text(json.dumps(result,indent=2)+"\n")
    print("Gate",changed,n,result["passed"],flush=True)
    torch.distributed.destroy_process_group()


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("out",type=Path)
    parser.add_argument("--micro",type=int,default=4)
    parser.add_argument("--corpus",choices=("gsm","sft"),default="gsm")
    args=parser.parse_args()
    main(args.out,args.micro,args.corpus)
