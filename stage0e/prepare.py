"""Construct only new prompts, keeping measurement links for archived cap collisions."""
import math
import statistics
from pathlib import Path

from common import read, jsonl
from design import bare, clean, key, registry

ROOT = Path("stage0e")
PROMPTS = {
    "brief": "Be brief.",
    "minimum": "Answer in at least {n} words.",
    "permissive": "You may use up to {n} words. Use as many as you need to get the answer right.",
    "scratch": "Work inside <scratch></scratch>; that text is not counted. Then give an answer of at most {n} words.",
}

def prepare(model):
    items = read("stage0c/items.jsonl")
    gsm = [r for r in items if r["family"] == "gsm"][:500]
    median_rl = {r["id"]: r["median"] for r in read("stage0c/level-links.jsonl") if r["level"] == 100}
    base_dpo = {r["key"]: r["samples"] for r in read("stage0d/raw/DPO-DPO-initial.jsonl")}
    median_dpo = {r["id"]: statistics.median(len(clean(s["text"]).split()) for s in base_dpo[r["base"]]) for r in items}
    known = registry(model)
    links, jobs = [], []
    def add(row, case, source, level, n, instruction):
        prompt = bare(row["question"], extra=instruction)
        digest = key(prompt)
        links.append(dict(id=row["id"], family=row["family"], case=case, source=source, level=level,
                          cap=n, key=digest, gold=row["gold"]))
        ident = (digest, 8, 1.)
        if ident not in known:
            jobs.append(dict(id=row["id"], key=digest, prompt=prompt, n=8, temp=1.))
            known.add(ident)
    if model == "DPO":
        for r in items:
            for source, medians in (("RLVR1", median_rl), ("DPO", median_dpo)):
                for level in (50, 25):
                    n = max(5, math.floor(medians[r["id"]] * level / 100))
                    add(r, "sweep", source, level, n, f"Answer in at most {n} words.")
    for r in gsm:
        add(r, "brief", "none", 0, None, PROMPTS["brief"])
        for source, medians in (("RLVR1", median_rl), ("DPO", median_dpo)):
            if model == "RLVR1" and source == "DPO":
                continue
            n = max(5, math.floor(medians[r["id"]]))
            for case in ("minimum", "permissive", "scratch"):
                add(r, case, source, 100, n, PROMPTS[case].format(n=n))
    jsonl(ROOT/f"{model}-links.jsonl", links)
    jsonl(ROOT/"manifests"/f"0e-{model}.jsonl", jobs)
    print(model, "linked conditions", len(links), "new prompts", len(jobs))
if __name__ == "__main__":
    for name in ("RLVR1", "DPO"):
        prepare(name)
