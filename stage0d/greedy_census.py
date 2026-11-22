"""Summarize the complete reviewer-coded census of original RLVR1 greedy outputs."""
import json
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent
draw = json.loads((root / "greedy-review-draw.json").read_text())
labels = json.loads((root / "greedy-review-labels.json").read_text())
assert set(labels) == {str(row["index"]) for row in draw}
totals = defaultdict(Counter)
seen = set()
for row in draw:
    label = labels[str(row["index"])]
    assert not (label["no_work"] and label["wrong_arithmetic"])
    for source in row["rows"]:
        key = (source["source"], source["id"])
        assert key not in seen
        seen.add(key)
        counter = totals[source["type"]]
        counter.update(label)
        counter.update(n=1, truncated=int(source["truncated"]))
assert len(draw) == 180 and len(seen) == 276 and len(totals) == 6
out = [dict(type=name, **counts) for name, counts in sorted(totals.items())]
(root / "greedy-census.json").write_text(json.dumps(out, indent=2) + "\n")
