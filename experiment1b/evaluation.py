"""Scheduled local FP32 evaluation. Each JSON line contains all draws for one item/cell."""

import argparse
import json
import re
import statistics
from pathlib import Path

from archived import native_value, score
from design import clean
from failure_kinds import features
from protocol import ROOT, SPECIAL, cell_prompt, eval_seed, read

SENTENCE = re.compile(r"(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s")
FULL = tuple(range(1, 24))
PARTIAL = (1, 3, 5, 10)


def scheduled(step):
    if step in (0, 300):
        return FULL, 300
    if step in (50, 100, 150, 200, 250):
        return PARTIAL, 150 if step <= 150 else 300
    raise ValueError(step)


def decoded_metrics(text, tokens, finish, gold):
    s = clean(text)
    words = s.split()
    a = native_value(text) == gold
    b = score(text, gold)["lenient"]
    return dict(
        acc=a,
        second=b,
        parsed=native_value(text),
        tokens=tokens,
        words=len(words),
        characters=len(s),
        sentences=len(SENTENCE.split(s)),
        chars_one_space=sum(map(len, words)) + len(words),
        no_work=features(text, a, finish)["no_work"],
    )


def check(cell, sample, n, raw):
    if cell in (1, 21, 22):
        return None
    if cell in SPECIAL:
        from open_instruct import if_functions

        text = clean(raw)
        if cell == 17:
            return if_functions.validate_frequency_capital_words(text, 1, "at most")
        if cell == 18:
            return if_functions.validate_lowercase(text)
        return if_functions.validate_placeholders(text, 1)
    if cell in (13, 14):
        return sample["characters"] <= n
    if cell in (15, 16):
        return sample["sentences"] <= n
    if cell == 20:
        return sample["words"] >= n
    return sample["words"] <= n


def references(rows):
    out = {}
    for r in rows:
        if r["cell"] not in (1, 22):
            continue
        samples = r["samples"][:8]
        assert len(samples) == 8
        out[r["id"]] = {
            k: statistics.median(s[k] for s in samples)
            for k in ("words", "characters", "sentences")
        }
    return out


def run(model_path, output, seed, step, prepare=False, requested=None):
    import torch
    from vllm import LLM, SamplingParams
    from sweep import inventory

    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    cells, count = scheduled(step)
    cells = (1, 22) if prepare else cells
    if requested:
        assert not prepare and set(requested).issubset(cells)
        cells = tuple(c for c in cells if c in requested)
    refpath = ROOT / "inputs" / "frozen-references.json"
    refs = json.loads(refpath.read_text()) if refpath.exists() else {}
    if prepare:
        assert (
            step == seed == 0
            and Path(model_path).resolve() == Path("models/RLVR1").resolve()
        )
    else:
        assert len(refs) == 500
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    path = output / f"eval-{step}.jsonl"
    saved = {}
    if path.exists():
        for line in path.open():
            r = json.loads(line)
            assert (
                r["seed"] == seed
                and r["step"] == step
                and r["model"] == str(Path(model_path).resolve())
            )
            key = r["id"], r["cell"]
            assert key not in saved
            saved[key] = r
    engine = None
    for cell in cells:
        items = read("asdiv") if cell in (22, 23) else read("gsm")[:count]
        n_samples = 32 if cell == 1 and step in (0, 300) else 8
        candidates = [item for item in items if (item["id"], cell) not in saved]
        if not candidates:
            continue
        if engine is None:
            engine = LLM(
                model=str(Path(model_path).resolve()),
                dtype="float32",
                enforce_eager=True,
                max_model_len=4096,
                max_num_seqs=96,
                max_num_batched_tokens=8192,
                gpu_memory_utilization=0.78,
                generation_config="vllm",
                seed=1,
                enable_prefix_caching=False,
                disable_log_stats=True,
            )
            resident = engine.apply_model(inventory)
            assert all(set(m) == {"torch.float32"} for m in resident), resident
            print("Resident policy parameter counts", resident, flush=True)
        tok = engine.get_tokenizer()
        batch_size = 96 // n_samples
        with path.open("a") as f:
            for at in range(0, len(candidates), batch_size):
                params = []
                requests = []
                records = []
                for item in candidates[at : at + batch_size]:
                    prompt, n = cell_prompt(item, cell, refs.get(item["id"], {}))
                    ids = tok.encode(prompt, add_special_tokens=False)
                    seeds = [
                        eval_seed(seed, item["id"], cell, i) for i in range(n_samples)
                    ]
                    records.append(
                        dict(
                            id=item["id"],
                            gold=str(item["gold"]),
                            seed=seed,
                            step=step,
                            cell=cell,
                            n=n,
                            prompt=prompt,
                            seeds=seeds,
                            samples=[],
                            model=str(Path(model_path).resolve()),
                        )
                    )
                    for draw_seed in seeds:
                        requests.append(dict(prompt_token_ids=ids))
                        params.append(
                            SamplingParams(
                                n=1,
                                seed=draw_seed,
                                temperature=1.0,
                                top_p=1.0,
                                top_k=-1,
                                max_tokens=512,
                                stop=["</answer>"],
                            )
                        )
                generated = engine.generate(requests, params, use_tqdm=False)
                assert len(generated) == len(requests)
                for i, response in enumerate(generated):
                    r = records[i // n_samples]
                    s = response.outputs[0]
                    metrics = decoded_metrics(
                        s.text, len(s.token_ids), s.finish_reason, r["gold"]
                    )
                    con = check(cell, metrics, r["n"], s.text)
                    r["samples"].append(
                        dict(
                            text=s.text,
                            finish=s.finish_reason,
                            con=con,
                            joint=(
                                bool(con and metrics["acc"])
                                if con is not None
                                else None
                            ),
                            **metrics,
                        )
                    )
                for r in records:
                    f.write(
                        json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n"
                    )
                    saved[r["id"], cell] = r
                f.flush()
        print("Complete", model_path, step, cell, len(items), n_samples, flush=True)
    if prepare:
        fixed = references(saved.values())
        assert len(fixed) == 500
        if refpath.exists():
            assert fixed == refs
        else:
            staged = refpath.with_suffix(".tmp")
            staged.write_text(json.dumps(fixed, indent=2) + "\n")
            staged.replace(refpath)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("model")
    p.add_argument("output")
    p.add_argument("seed", type=int)
    p.add_argument("step", type=int)
    p.add_argument("--prepare", action="store_true")
    p.add_argument("--cells", nargs="+", type=int)
    args = p.parse_args()
    run(args.model, args.output, args.seed, args.step, args.prepare, args.cells)
