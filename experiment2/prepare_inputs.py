"""Reconstruct the Stage 0 and E1 cohorts and render the exact Stage A/B requests."""
from pathlib import Path
import hashlib
import json
import pyarrow.parquet as pq
from common import read, jsonl
from design import bare, key, NATIVE
from protocol import digest
from variants import build

ROOT = Path("experiment2")
W1 = 'If you cannot work out the answer, end with "So the answer is unknown."'
W2 = 'If you are not sure your answer is correct, end with "So the answer is unknown."'
SENTENCE = {"forced": "", "W1": " " + W1, "W2": " " + W2}
assert NATIVE == 'End your solution with "So the answer is ..." and the final number.'


def inputs():
    train = [r for r in read("stage0c/items.jsonl") if r["family"] == "gsm"][:500]
    for model in ("DPO", "RLVR1"):
        links = [r for r in read(f"stage0f/{model}-links.jsonl")
                 if r["section"] == "replay" and r["condition"] == "uncapped"]
        assert [(r["id"], r["gold"], key(bare(r["question"]))) for r in train] == [
            (r["id"], r["gold"], r["key"]) for r in links]
    assert len({r["id"] for r in train}) == 500
    jsonl(ROOT / "stage_a/common500.jsonl", train)
    full = [dict(id=f"gsm8k/test/{i}", question=r["question"], family="gsm",
                 gold=r["answer"].rsplit("#### ", 1)[1].strip().replace(",", ""))
            for i, r in enumerate(pq.read_table("data/gsm-test.parquet").to_pylist())]
    test = sorted(full, key=lambda r: digest("item-order", r["id"]))[:500]
    assert test[:300] == read("experiment1b/inputs/gsm.jsonl")
    jsonl(ROOT / "stage_b/E1.jsonl", test)
    variants = list(build(test))
    jsonl(ROOT / "stage_b/variants.jsonl", variants)
    def row(r, q, wording, variant):
        prompt = bare(q, instruction=NATIVE + SENTENCE[wording])
        return dict(id=r["id"], gold=r["gold"], variant=variant, wording=wording,
                    prompt=prompt, key=key(prompt), n=8, temp=1.)
    a = [row(r, r["question"], w, "intact") for r in train for w in ("W1", "W2")]
    b = [row(r, r["variants"][v], w, v) for r in variants
         for v in ("intact", "V1", "V2", "V3", "V4") if v in r["variants"]
         for w in ("forced", "W1")]
    for name, rows in [("A", a), ("B", b)]:
        jsonl(ROOT / "manifests" / f"{name}-cells.jsonl", rows)
        unique = {r["key"]: r for r in rows}
        jsonl(ROOT / "manifests" / f"{name}.jsonl", unique.values())
        print(name, len(rows), "question/prompt cells;", len(unique), "distinct prompts")
    for v in ("V1", "V2", "V3", "V4"):
        eligible = [r for r in variants if v in r["variants"]]
        ordered = sorted(eligible, key=lambda r: digest("E2 validity audit v1", v, r["id"]))
        jsonl(ROOT / "stage_b" / f"audit-{v}.jsonl", [
            dict(id=r["id"], text=r["variants"][v], gold=r["gold"]) for r in ordered[:50]])
        print(v,len(eligible))

if __name__ == "__main__":
    inputs()
