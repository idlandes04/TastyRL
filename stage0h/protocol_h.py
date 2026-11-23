"""Stage 0h definitions shared by inference, sizing and independent rescoring."""

import hashlib
import json
import math
import re
from decimal import Decimal
from pathlib import Path
from statistics import median

from archived import native_value
from design import bare, clean, key
from sample_stream import sample_seed

ROOT = Path("stage0h")
LABELS = ("32B-DPO", "32B-Instruct")
ORDINARY = "Answer in at most {n} words."
PERMISSIVE = (
    "You may use up to {n} words. Use as many as you need to get the answer right."
)
CONDITIONS = {
    "math": ("uncapped", "m", ".75m", ".5m", "as_needed"),
    "gsm": ("uncapped", "m", ".5m", "N30", "N40"),
}
MARK = re.compile(r"(?i)\bso\s+the\s+answer\s+is\b")
# Allow punctuation, currency and simple math/Markdown wrappers before the stated number.
PREFIX = re.compile(r'(?:\s|[:=$*_\x60"\']|\\\(|\\\[|\\boxed\s*\{|\\fbox\s*\{)*')
NUMBER = re.compile(
    r"[+-]?(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+)(?![\d,]\d)"
)
EXPRESSION = re.compile(
    r"^\s*(?:[/^]|\\(?:times|div|cdot)|[+*=]\s*[+-]?\d|-\s*\d|[eE][+-]?\d)"
)


def load(path):
    with Path(path).open() as f:
        return [json.loads(line) for line in f]


def save(path, obj):
    p = Path(path)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(
        json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    )
    tmp.replace(p)


def jsonl(path, rows):
    p = Path(path)
    tmp = p.with_name(p.name + ".tmp")
    with tmp.open("w") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    tmp.replace(p)


def marked(text):
    marks = list(MARK.finditer(text))
    if not marks:
        return False, None
    tail = text[marks[-1].end() :].replace("−", "-")
    start = PREFIX.match(tail).end()
    m = NUMBER.match(tail, start)
    if m is None or EXPRESSION.match(tail[m.end() :]):
        return True, None
    return True, str(Decimal(m[0].replace(",", "")))


def scored(text, gold):
    present, answer = marked(text)
    last = native_value(text)
    return dict(
        marker=present,
        marked_value=answer,
        last_value=last,
        acc=answer is not None and Decimal(answer) == Decimal(gold),
        last_acc=last == str(gold),
        extractor_agreement=(last is None and answer is None)
        or (
            last is not None and answer is not None and Decimal(last) == Decimal(answer)
        ),
    )


def order(uid):
    return hashlib.sha256(("TastyRL/0h/item/v1\0" + uid).encode()).hexdigest()


def draw_seed(prompt, i):
    h = key(prompt)
    return sample_seed(20261129, int(h[:8], 16), int(h[8:16], 16), i)


def pool(dataset):
    return load(ROOT / "manifests" / (dataset + "-pool.jsonl"))


def sizing():
    return [
        r
        for level in (3, 4, 5)
        for r in [x for x in pool("math") if x["level"] == level][:50]
    ]


def final_items():
    decision = json.loads((ROOT / "decision.json").read_text())
    return [r for r in pool("math") if r["level"] == decision["level"]][
        : decision["n"]
    ] + pool("gsm")[: decision["n"]]


def cap_for(word_counts, condition):
    if condition.startswith("N"):
        return int(condition[1:])
    scale = {"m": 1.0, "as_needed": 1.0, ".75m": 0.75, ".5m": 0.5}[condition]
    return max(5, math.floor(scale * median(word_counts)))


def task(item, case, n=None):
    instr = (
        None
        if case == "uncapped"
        else (PERMISSIVE if case == "as_needed" else ORDINARY).format(n=n)
    )
    return dict(
        id=item["id"],
        dataset=item["dataset"],
        level=item.get("level"),
        gold=item["gold"],
        case=case,
        n=n,
        prompt=bare(item["question"], extra=instr),
    )


def raw(label):
    p = ROOT / "raw" / (label + ".jsonl")
    if not p.exists():
        return {}
    values = load(p)
    d = {r["key"]: r for r in values}
    assert len(d) == len(values)
    return d


def tasks(phase):
    if phase == "sizing":
        return [task(x, "uncapped") for x in sizing()]
    items = final_items()
    if phase == "reference":
        return [task(x, "uncapped") for x in items]
    assert phase == "limited"
    ref = raw("32B-Instruct")
    out = []
    for x in items:
        counts = [
            len(clean(s["text"]).split())
            for s in ref[key(bare(x["question"]))]["samples"]
        ]
        assert len(counts) == 8
        for case in CONDITIONS[x["dataset"]][1:]:
            out.append(task(x, case, cap_for(counts, case)))
    return out
