"""Independently verify the completed sweep from disk before indexing the report."""
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
from statistics import median

ROOT = Path("stage0c")


def records(name):
    with (ROOT / name).open() as source:
        yield from map(json.loads, source)


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def verify_replay(part, expected):
    seen = set()
    for manifest, primary, repeat in zip(
        records(f"{part}-manifest.jsonl"), records(f"{part}.jsonl"),
        records(f"{part}-replay.jsonl"), strict=True
    ):
        key = digest(manifest["prompt"])
        assert key == manifest["key"] == primary["key"] == repeat["key"]
        assert key not in seen
        seen.add(key)
        outputs = primary["samples"]
        assert len(outputs) == 8
        assert digest(json.dumps(outputs, ensure_ascii=False)) == repeat["sha256"]
    assert len(seen) == expected
    return seen


def main():
    base = verify_replay("base", 1500)
    caps = verify_replay("caps", 6000)
    assert base.isdisjoint(caps)
    items = {r["id"]: r for r in records("items.jsonl")}
    assert Counter(i["family"] for i in items.values()) == {"gsm": 1000, "asdiv": 500}
    assert len({r["question"] for r in items.values()}) == 1500
    counts = Counter()
    for link in records("level-links.jsonl"):
        assert items[link["id"]]["base"] in base and link["key"] in caps
        assert len(link["base_word_counts"]) == 8
        assert link["cap"] == max(5, math.floor(median(link["base_word_counts"]) * link["level"] / 100))
        counts[link["id"], link["level"]] += 1
    assert counts == {(i, level): 1 for i in items for level in (100, 75, 50, 25)}
    loaded = list(records("engine-runs.jsonl"))
    assert len({r["pid"] for r in loaded}) == len(loaded)
    assert all(r["actual_model_parameters"] == [{"torch.float32": 1484916736}] for r in loaded)
    assert all(r["physical_batch"] == 12 and r["n_samples"] == 8 for r in loaded)
    with (ROOT / "manual-validation.json").open() as source:
        review = json.load(source)
    assert {r["index"] for r in review["items"]} == set(range(1, 101))
    assert Counter((r["family"], r["constrained"]) for r in review["items"]) == {
        (fam, cap): 25 for fam in ("gsm", "asdiv") for cap in (False, True)
    }
    print(f"Verified {len(items)} questions, {len(counts)} caps and {8*(len(base)+len(caps))} replayed samples.")
    print(f"Verified FP32 engine receipts and all {len(review['items'])} validation records.")


if __name__ == "__main__":
    main()
