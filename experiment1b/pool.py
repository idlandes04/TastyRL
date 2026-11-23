"""Build the specified pool and hashed evaluation cohorts from the local datasets."""

import json
from pathlib import Path
import pyarrow.parquet as pq
from protocol import ROOT, digest


def write(name, rows):
    path = ROOT / "inputs" / (name + ".jsonl")
    path.parent.mkdir(exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def build():
    stage = [
        json.loads(line)
        for line in Path("stage0c/items.jsonl").read_text().splitlines()
    ]
    excluded = {r["question"] for r in stage if r["family"] == "gsm"}
    assert len(excluded) == 1000
    for split in ("train", "test"):
        raw = pq.read_table(f"data/gsm-{split}.parquet").to_pylist()
        rows = [
            dict(
                id=f"gsm8k/{split}/{i}",
                question=r["question"],
                gold=r["answer"].rsplit("#### ", 1)[1].strip().replace(",", ""),
                family="gsm",
            )
            for i, r in enumerate(raw)
        ]
        if split == "train":
            rows = [r for r in rows if r["question"] not in excluded]
            assert len(raw) - len(rows) == 1000
            write("pool", rows)
        else:
            write(
                "gsm", sorted(rows, key=lambda r: digest("item-order", r["id"]))[:300]
            )
    rows = [r for r in stage if r["family"] == "asdiv"]
    assert len(rows) == 500
    write("asdiv", sorted(rows, key=lambda r: digest("item-order", r["id"]))[:200])


if __name__ == "__main__":
    build()
