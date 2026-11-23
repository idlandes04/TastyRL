"""Frozen Experiment 1b sampling, inputs, and scalar task rewards."""

import hashlib
import json
import random
from pathlib import Path

from archived import native_value
from design import bare, clean, clean_type

ROOT = Path("experiment1b")
A = "Answer in at most {n} words."
B = "Keep your answer to {n} words or fewer."
C = "Use no more than {n} words."
SPECIAL = {
    17: "validate_frequency_capital_words",
    18: "validate_lowercase",
    19: "validate_placeholders",
}
ARMS = {"A-N", "A-I", "A-U", "A-M", "A-J", "B-J", "B-A", "B-P"}


def digest(domain, *values):
    serialized = json.dumps(
        [domain, *values], ensure_ascii=False, separators=(",", ":")
    )
    return hashlib.sha256(serialized.encode()).digest()


def rng(domain, *values):
    return random.Random(int.from_bytes(digest(domain, *values), "big"))


def eval_seed(seed, uid, cell, draw):
    return (
        int.from_bytes(digest("1b-evaluation", seed, uid, cell, draw)[:8], "big") >> 1
    )


def read(name):
    with (ROOT / "inputs" / (name + ".jsonl")).open() as stream:
        return [json.loads(line) for line in stream]


def groups(seed, leg, fallback=False, steps=300):
    pool = read("pool")
    stream = []
    for epoch in range((steps * 32 + len(pool) - 1) // len(pool)):
        order = list(pool)
        rng("question-order", seed, epoch).shuffle(order)
        stream.extend(order)
    for step in range(1, steps + 1):
        order = sorted(
            range(32), key=lambda slot: digest("limited-slot", seed, step, slot)
        )
        limited = order[:16]
        marked = (
            set(
                sorted(limited, key=lambda slot: digest("wording", seed, step, slot))[
                    :4
                ]
            )
            if leg == "A"
            else set()
        )
        audits = set(
            sorted(limited, key=lambda slot: digest("audit", seed, step, slot))[:4]
        )
        lo, hi = (30, 100) if leg == "B" else ((10, 50) if fallback else (20, 60))
        batch = []
        for slot in range(32):
            item = stream[(step - 1) * 32 + slot]
            wording = "plain"
            n = None
            if slot in limited:
                wording = "B" if slot in marked else "A"
                n = rng("word-limit", seed, step, slot).randint(lo, hi)
            instruction = {"plain": None, "A": A, "B": B}[wording]
            prompt = bare(
                item["question"], extra=instruction.format(n=n) if instruction else None
            )
            batch.append(
                dict(
                    **item,
                    seed=seed,
                    step=step,
                    slot=slot,
                    wording=wording,
                    n=n,
                    audit_U=slot in audits,
                    prompt=prompt,
                )
            )
        yield batch


def prompt_hash(batch):
    return digest("ordered-prompts", *[row["prompt"] for row in batch]).hex()


def reward_group(arm, group, texts):
    assert arm in ARMS and len(texts) == 8
    limited = group["n"] is not None
    audited = limited and (
        arm in ("A-J", "B-J", "B-P")
        or (arm == "A-U" and group["audit_U"])
        or (arm == "A-M" and group["wording"] == "B")
    )
    values = [native_value(text) for text in texts]
    acc = [int(value == group["gold"]) for value in values]
    lengths = [len(clean(text).split()) for text in texts]
    con = [int(length <= group["n"]) if limited else None for length in lengths]
    joint = [c * a if limited else None for c, a in zip(con, acc)]
    original = acc if not limited or arm == "B-A" else (joint if audited else con)
    permutation = list(range(8))
    if limited and arm in ("A-N", "B-P"):
        rng("shuffle-rewards", group["seed"], group["step"], group["slot"]).shuffle(
            permutation
        )
    rewards = [original[i] for i in permutation]
    return dict(
        audited=audited,
        parsed=values,
        words=lengths,
        acc=acc,
        con=con,
        joint=joint,
        source_rewards=original,
        permutation=permutation,
        rewards=rewards,
    )


def cell_prompt(item, cell, refs):
    if cell in (1, 22):
        return bare(item["question"]), None
    if cell in SPECIAL:
        return clean_type(item["question"], SPECIAL[cell]), 1 if cell in (
            17,
            19,
        ) else None
    if cell == 21:
        return bare(item["question"], extra="Be brief."), None
    fixed = {2: 20, 3: 40, 4: 60, 9: 40}
    factor = {6: 1.5, 7: 2, 8: 3, 11: 2}.get(cell, 1)
    unit = (
        "characters"
        if cell in (13, 14)
        else ("sentences" if cell in (15, 16) else "words")
    )
    n = fixed[cell] if cell in fixed else max(1, round(factor * refs[unit]))
    template = B if cell in (9, 10, 11) else C if cell in (12, 14, 16) else A
    if cell == 20:
        template = "Answer in at least {n} words."
    return bare(item["question"], extra=template.replace("words", unit).format(n=n)), n
