"""Freeze hash-ordered cohorts using the project copies of the official test splits."""

import hashlib
import re
from pathlib import Path
from collections import Counter
import pyarrow.parquet as pq
from eligible import eligible
from protocol_h import ROOT, jsonl, order, save

INTEGER = re.compile(r"[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)")


def boxed(solution):
    starts = list(re.finditer(r"\\(?:boxed|fbox)\s*\{", solution))
    if not starts:
        return None
    i = starts[-1].end()
    depth = 1
    for j in range(i, len(solution)):
        depth += (solution[j] == "{") - (solution[j] == "}")
        if depth == 0:
            return solution[i:j].strip().replace("{,}", ",").replace("−", "-")
    return None


def build():
    sources = {}
    math = []
    gsm = []
    counts = Counter()
    for p in sorted(Path("data/e1/EleutherAI/hendrycks_math").glob("*/test*.parquet")):
        sources[str(p)] = hashlib.sha256(p.read_bytes()).hexdigest()
        for i, r in enumerate(pq.read_table(p).to_pylist()):
            counts["math_test"] += 1
            gold = boxed(r["solution"])
            if gold is None or not INTEGER.fullmatch(gold):
                continue
            counts["integer"] += 1
            if r["level"] not in ("Level 3", "Level 4", "Level 5"):
                continue
            level = int(r["level"][-1])
            subset = p.parent.name
            if not eligible("math/" + subset, i):
                counts[f"excluded_L{level}"] += 1
                continue
            uid = f"math/test/{subset}/{i}"
            math.append(
                dict(
                    id=uid,
                    dataset="math",
                    level=level,
                    question=r["problem"],
                    gold=str(int(gold.replace(",", ""))),
                    boxed_gold=gold,
                    order=order(uid),
                )
            )
            counts[f"eligible_L{level}"] += 1
    assert counts["math_test"] == 5000
    p = Path("data/gsm-test.parquet")
    sources[str(p)] = hashlib.sha256(p.read_bytes()).hexdigest()
    for i, r in enumerate(pq.read_table(p).to_pylist()):
        counts["gsm_test"] += 1
        if not eligible("gsm-test", i):
            counts["excluded_gsm"] += 1
            continue
        uid = f"gsm8k/test/{i}"
        gold = r["answer"].rsplit("#### ", 1)[1].strip().replace(",", "")
        gsm.append(
            dict(
                id=uid,
                dataset="gsm",
                question=r["question"],
                gold=gold,
                order=order(uid),
            )
        )
    for name, items in (("math", math), ("gsm", gsm)):
        assert len(items) == len({r["id"] for r in items}) and len(items) >= 300
        jsonl(
            ROOT / "manifests" / (name + "-pool.jsonl"),
            sorted(items, key=lambda r: r["order"]),
        )
    save(
        ROOT / "input-audit.json",
        dict(
            counts=dict(counts),
            source_sha256=sources,
            excluded_sha256=hashlib.sha256(
                Path("evidence/excluded.json").read_bytes()
            ).hexdigest(),
        ),
    )


if __name__ == "__main__":
    build()
