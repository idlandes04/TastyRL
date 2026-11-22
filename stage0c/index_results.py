"""Publish completed diagnostic grids alongside the original experiment records."""
import json
from pathlib import Path


def load(path):
    return json.loads(Path(path).read_text())


def main():
    target = Path("results.json")
    records = [r for r in load(target) if not r["table"].startswith("1b/")]
    def add(checkpoint, table, family, condition, metric, cell, n, method):
        lo, hi = cell.get("ci", [cell.get("lo"), cell.get("hi")])
        records.append(dict(checkpoint=checkpoint + "-released", table="1b/" + table,
                            family_or_dataset=family, condition=condition, metric=metric,
                            value=cell["value"], ci_low=lo, ci_high=hi, n=n, method_id=method))

    for row in load("stage0b/saved-summary.json"):
        for metric, cell in row.items():
            if isinstance(cell, dict) and "value" in cell:
                add(row["checkpoint"], "archived", row["group"],
                    "/".join([row["setting"], row["category"], row["subset"]]), metric, cell,
                    row["n"], "1b-saved-scores")
    for checkpoint, modes in load("stage0b/repeatability.json").items():
        for mode, groups in modes.items():
            for group, metrics in groups.items():
                for metric, cell in metrics.items():
                    add(checkpoint, "repeatability", group, mode, metric, cell, cell["n"], "1b-repeat")
    for checkpoint, conditions in load("stage0b/neutral-summary.json").items():
        for condition, metrics in conditions.items():
            for metric, cell in metrics.items():
                add(checkpoint, "neutral", "G1", condition, metric, cell, cell["n"], "1b-neutral")
    for family, data in load("stage0b/candidate-summary.json").items():
        for constraint, row in [("all", data["aggregate"]), *data.get("types", {}).items()]:
            for metric, cell in row.items():
                if isinstance(cell, dict):
                    add("RLVR1", "candidate", family, constraint, metric, cell, row["questions"], "1b-candidate")
        agreement = data["agreement"]
        add("RLVR1", "agreement", family, "all", "AUROC", agreement, agreement["n"], "1b-agreement")
    probe = load("stage0b/probe-summary.json")
    for name in ("residual", "surface", "difference"):
        cell = probe[name]
        add("RLVR1", "probe", "GSM8K+ASDiv", "last-prompt-token", name,
            dict(value=cell.get("auc", cell.get("value")), ci=cell["ci"]), probe["test_n"], "1b-probe")
    for row in load("stage0c/summary.json"):
        for metric, cell in row.items():
            if isinstance(cell, dict):
                add("RLVR1", "word-caps", row["family"], str(row["level"]), metric,
                    cell, row["n"], "1b-word-caps")
    for split, row in load("stage0c/manual-validation.json")["summary"].items():
        add("RLVR1", "validation", "GSM8K+ASDiv", split, "correctness-agreement",
            dict(value=row["rate"], ci=row["ci"]), row["n"], "1b-blind-scoring")
        add("RLVR1", "validation", "GSM8K+ASDiv", split, "numeric-extraction-agreement",
            dict(value=row["extracted_agree"] / row["n"], ci=row["extracted_ci"]),
            row["n"], "1b-blind-scoring")
    temporary = target.with_suffix(".new")
    temporary.write_text(json.dumps(records, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    temporary.replace(target)


if __name__ == "__main__":
    main()
