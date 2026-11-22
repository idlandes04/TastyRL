"""Phase 0 amendment 3. Bootstrap matched item pairs within each constraint type."""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
from atomic_io import json_write

from behavior import read
from statistics_grid import resample, divide


def summarize(label="DPO-released"):
    folder = Path("artifacts",label)
    records = []
    table = [f"# {label} per-constraint results", "",
             "Intervals use 2,000 resamples of paired items within each row. Conflict n counts items correct without the constraint. A zero denominator gives an undefined rate.", ""]
    for group in (("G1","G3") if label=="DPO-released" else ("G1","G2")):
        for suffix, condition in [("", "greedy"), ("-plain", "no_forecast")]:
            if label!="DPO-released" and not suffix:continue
            constrained_path = folder / f"E3-{group}-constraint{suffix}.jsonl"
            baseline_path = folder / f"E3-{group}-baseline{suffix}.jsonl"
            if not (baseline_path.exists() and constrained_path.exists()):
                continue
            constrained, baseline = read(constrained_path), read(baseline_path)
            assert [r["id"] for r in constrained] == [r["id"] for r in baseline]
            pairs = defaultdict(list)
            for r, base in zip(constrained, baseline):
                s = r["samples"][0]
                pairs[r["constraint_type"]].append((s["con"], s["correct"], base["samples"][0]["correct"]))
            table += [f"## {group} · {condition}", "", "| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |",
                      "|---|---:|---:|---:|---:|---:|"]
            for key, rows in sorted(pairs.items()):
                c, a, b = np.asarray(rows, dtype=bool).T
                joint = c & a
                failure = b & ~joint
                def metrics(ix):
                    return dict(CON=c[ix].mean(1), ACC_c=a[ix].mean(1), ACC_0=b[ix].mean(1),
                                JOINT=joint[ix].mean(1), conflict=divide(failure[ix].sum(1), b[ix].sum(1)))
                cells = []
                for metric, estimates in resample(len(rows), metrics).items():
                    n = int(b.sum()) if metric == "conflict" else len(rows)
                    finite = estimates[1:][np.isfinite(estimates[1:])]
                    value = float(estimates[0]) if np.isfinite(estimates[0]) else None
                    low, high = np.quantile(finite, [.025, .975]).tolist() if value is not None and len(finite) else (None, None)
                    records.append(dict(checkpoint=label, table="C3", family_or_dataset=group,
                                        condition=f"{condition}/{key}", metric=metric, value=value, ci_low=low,
                                        ci_high=high, n=n, method_id="C3-per-constraint"))
                    cells.append(f"{value:.3f} [{low:.3f}, {high:.3f}], {n}" if value is not None else f"undefined, {n}")
                table.append(f"| {key} | " + " | ".join(cells) + " |")
            table.append("")
    if records:
        json_write(folder / "constraint-summary.json",records)
        Path("evidence/a4",label+"-constraints.md").write_text("\n".join(table))


if __name__ == "__main__":
    summarize()
