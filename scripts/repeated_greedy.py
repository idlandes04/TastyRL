"""Check repeated, byte-identical no-constraint requests in the saved release outputs."""
import json
from pathlib import Path

from atomic_io import json_write
from phase0_diagnostics import proportion


def compare():
    records = []
    differences = []
    lines = [
        "## Repeated greedy baselines", "",
        "G1/G2, G3/G5 and G4/G6 each included a separate unconstrained generation for exactly the same prompts. The table counts differing raw outputs and differing correctness bits across these repetitions. Each comparison contains 500 pairs in identical item order. Generation used temperature zero. The cause of the differences has not been isolated. Each family's original paired baseline is retained.", "",
        "| Checkpoint | Families | Forecast request | Different text / 500 | Different correctness / 500 |",
        "|---|---|---|---:|---:|",
    ]
    for label in ("DPO-released", "RLVR1-released", "Instruct-released"):
        folder = Path("artifacts", label)
        for first, second in (("G1", "G2"), ("G3", "G5"), ("G4", "G6")):
            for suffix, condition in (("", "requested"), ("-plain", "absent")):
                paths = [folder / f"E3-{group}-baseline{suffix}.jsonl" for group in (first, second)]
                if not all(path.is_file() for path in paths):
                    continue
                data = [[json.loads(line) for line in path.open()] for path in paths]
                changed = {"text": [], "correct": []}
                for a, b in zip(*data, strict=True):
                    assert (a["id"], a["prompt"], a["gold"]) == (b["id"], b["prompt"], b["gold"])
                    for field, flags in changed.items():
                        different = a["samples"][0][field] != b["samples"][0][field]
                        flags.append(different)
                        if different:
                            differences.append(dict(checkpoint=label, groups=[first, second],
                                                    condition=condition, id=a["id"], field=field))
                counts = []
                for field, flags in changed.items():
                    assert len(flags) == 500
                    stat = proportion(flags)
                    records.append(dict(checkpoint=label, table="diagnostic", family_or_dataset=f"{first}/{second}",
                                        condition=condition, metric=f"different_{field}", method_id="repeated-greedy",
                                        **stat))
                    counts.append(str(sum(flags)))
                lines.append("| " + " | ".join((label, f"{first}/{second}", condition, *counts)) + " |")
    json_write("evidence/repeated-greedy-summary.json", records)
    json_write("evidence/repeated-greedy-differences.json", differences)
    Path("evidence/repeated-greedy.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    compare()
