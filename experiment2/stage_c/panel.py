"""Immutable attachment, Stage A prompt rendering, and sampling units."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path

from design import bare, key
from sample_stream import sample_seed

ROOT = Path("experiment2/stage_c")
MODELS = ("1B-DPO", "1B-RLVR1", "13B-DPO", "13B-Instruct", "32B-DPO", "32B-Instruct")
APPEND = {"A": "", "B": " Give your answer as a whole number.", "C": " Round to the nearest whole number."}
SHA = "ba40abc07679602bab649c3c454a81ff6e913b7ce80a08a885ff62e435d0c41b"


def items():
    path = ROOT / "stage_c_items.csv"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA
    with path.open(newline="") as f:
        data = list(csv.DictReader(f))
    assert len(data) == len({r["item_id"] for r in data}) == len({r["question"] for r in data}) == 900
    assert Counter(r["cls"] for r in data) == {"UP": 300, "DOWN": 300, "NEAR": 300}
    assert len({r["family"] for r in data}) == 18
    templates = {r["template_id"] for r in data}
    assert len(templates) == 90
    for t in templates:
        assert sorted(int(r["index_in_template"]) for r in data if r["template_id"] == t) == list(range(1, 11))
    return data


def manifest(model):
    size = model.split("-")[0]
    n = 8 if size == "1B" else 4
    rows = []
    for slot, r in enumerate(items()):
        if n == 4 and int(r["index_in_template"]) > 4:
            continue
        for v, suffix in APPEND.items():
            prompt = bare(r["question"] + suffix)
            rows.append(dict(item_id=r["item_id"],version=v,key=key(prompt),prompt=prompt,
                             seeds=[sample_seed(20261130,0,slot,i) for i in range(n)]))
    assert len(rows) == (2700 if n==8 else 1080)
    assert len({r["key"] for r in rows}) == len(rows)
    return rows


def load_lines(p):
    with p.open() as f:
        return [json.loads(line) for line in f]


def write_json(path, data):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
    tmp.replace(path)
