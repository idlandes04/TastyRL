"""Generate eight independent completions per unique rendered prompt at NF4/BF16."""

import fcntl
import json
import os
import sys
import time
from pathlib import Path
from protocol_h import ROOT, draw_seed, jsonl, key, raw, save, tasks
from choose import choose


def run(label, folder, phase):
    import torch
    from vllm import LLM, SamplingParams
    from sweep import inventory

    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    links = tasks(phase)
    for row in links:
        row["key"] = key(row["prompt"])
    jsonl(ROOT / "manifests" / f"{label}-{phase}.jsonl", links)
    archive = ROOT / "raw" / (label + ".jsonl")
    # A killed write may leave an incomplete final line. Preserve the fragment before removing it.
    if archive.exists():
        with archive.open("rb+") as f:
            f.seek(0, 2)
            end = f.tell()
            if end:
                f.seek(-1, 2)
                if f.read(1) != b"\n":
                    pos = end
                    while pos:
                        pos -= 1
                        f.seek(pos)
                        if f.read(1) == b"\n":
                            pos += 1
                            break
                    f.seek(pos)
                    fragment = f.read()
                    frag = archive.with_suffix(f".{time.time_ns()}.incomplete")
                    frag.write_bytes(fragment)
                    f.truncate(pos)
    known = raw(label)
    seen = set(known)
    todo = []
    for row in links:
        if row["key"] not in seen:
            todo.append(row)
            seen.add(row["key"])
    started = time.monotonic()
    if todo:
        model = LLM(
            model=str(Path(folder).resolve()),
            dtype="bfloat16",
            quantization="bitsandbytes",
            load_format="bitsandbytes",
            generation_config="vllm",
            seed=1,
            enforce_eager=True,
            max_model_len=4096,
            max_num_seqs=96,
            max_num_batched_tokens=8192,
            enable_prefix_caching=False,
            gpu_memory_utilization=0.78,
            disable_log_stats=True,
        )
        print("Resident parameter counts", model.apply_model(inventory), flush=True)
        tok = model.get_tokenizer()
        with archive.open("a") as f:
            for j in range(0, len(todo), 12):
                batch = todo[j : j + 12]
                params = []
                inputs = []
                for row in batch:
                    ids = tok.encode(row["prompt"], add_special_tokens=False)
                    assert len(ids) + 1024 <= 4096, row["id"]
                    for i in range(8):
                        inputs.append({"prompt_token_ids": ids})
                        params.append(
                            SamplingParams(
                                temperature=1.0,
                                top_p=1.0,
                                top_k=-1,
                                max_tokens=1024,
                                n=1,
                                seed=draw_seed(row["prompt"], i),
                            )
                        )
                t = time.monotonic()
                generations = model.generate(inputs, params, use_tqdm=False)
                elapsed = time.monotonic() - t
                assert len(generations) == 8 * len(batch)
                for num, row in enumerate(batch):
                    samples = []
                    for i, result in enumerate(generations[num * 8 : num * 8 + 8]):
                        output = result.outputs[0]
                        samples.append(
                            dict(
                                seed=draw_seed(row["prompt"], i),
                                text=output.text,
                                tokens=len(output.token_ids),
                                finish=output.finish_reason,
                            )
                        )
                    entry = dict(
                        key=row["key"],
                        id=row["id"],
                        phase=phase,
                        samples=samples,
                        batch_size=len(batch),
                        batch_wall=elapsed,
                    )
                    print(json.dumps(entry, ensure_ascii=False), file=f)
                f.flush()
                os.fsync(f.fileno())
                print(
                    label,
                    phase,
                    min(j + 12, len(todo)),
                    "/",
                    len(todo),
                    round(elapsed, 2),
                    flush=True,
                )
    done = raw(label)
    for row in links:
        ss = done[row["key"]]["samples"]
        assert len(ss) == 8 and [s["seed"] for s in ss] == [
            draw_seed(row["prompt"], i) for i in range(8)
        ]
        assert all(0 <= s["tokens"] <= 1024 for s in ss)
    if phase == "sizing" and label == "32B-Instruct":
        print(choose(), flush=True)
    save(
        ROOT / f"{label}-{phase}.done",
        dict(
            groups=len(links),
            unique=len(set(r["key"] for r in links)),
            newly_generated=len(todo),
            wall_seconds=time.monotonic() - started,
            new_token_ceiling=1024,
        ),
    )


if __name__ == "__main__":
    with Path(".t/gpu-1b.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        run(*sys.argv[1:])
