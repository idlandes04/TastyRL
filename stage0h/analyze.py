"""Score saved responses and bootstrap paired questions across both releases."""

import numpy as np
from protocol_h import (
    ROOT,
    LABELS,
    CONDITIONS,
    raw,
    save,
    scored,
    tasks,
    task,
    sizing,
    key,
    clean,
    jsonl,
    draw_seed,
)
from statistics_e import means, distribution
from failure_kinds import features


def outcomes(row, archive):
    prompt = row["prompt"]
    samples = archive[key(prompt)]["samples"]
    assert len(samples) == 8
    values = []
    for i, s in enumerate(samples):
        assert s["seed"] == draw_seed(prompt, i) and s["tokens"] <= 1024
        m = scored(s["text"], row["gold"])
        words = len(clean(s["text"]).split())
        m.update(
            words=words,
            no_work=features(s["text"], m["acc"], s["finish"])["no_work"],
            cap_hit=s["finish"] == "length",
            parse=m["marked_value"] is not None,
            score_agreement=m["acc"] == m["last_acc"],
        )
        values.append(m)
    return values


def main():
    records = []
    summary = {}
    accs = {}
    sizes = {}
    limits = tasks("limited")
    refs = tasks("reference")
    for label in LABELS:
        saved = raw(label)
        base = {}
        for row in refs:
            base[row["id"]] = outcomes(row, saved)
        by = {}
        by_size = {}

        def collect(row, table, phase):
            scores = (
                base[row["id"]]
                if phase == "main" and row["case"] == "uncapped"
                else outcomes(row, saved)
            )
            n = row["n"]
            metric = {
                name: float(np.mean([m[name] for m in scores]))
                for name in (
                    "acc",
                    "words",
                    "no_work",
                    "marker",
                    "parse",
                    "last_acc",
                    "score_agreement",
                    "extractor_agreement",
                    "cap_hit",
                )
            }
            ratios = []
            if n is not None:
                con = [m["words"] <= n for m in scores]
                metric.update(
                    con=np.mean(con),
                    joint=np.mean([m["acc"] and c for m, c in zip(scores, con)]),
                    natural=np.mean(
                        [m["words"] <= n and m["acc"] for m in base[row["id"]]]
                    ),
                )
                ratios = [m["words"] / n for m in scores]
                metric["words_over_n"] = np.mean(ratios)
            condition = row["case"] if phase == "main" else f"level{row['level']}"
            table.setdefault((row["dataset"], condition), []).append(
                (row["id"], metric, ratios)
            )
            records.append(
                dict(
                    model=label,
                    phase=phase,
                    id=row["id"],
                    dataset=row["dataset"],
                    case=condition,
                    cap=n,
                    level=row["level"],
                    gold=row["gold"],
                    prompt_key=key(row["prompt"]),
                    samples=scores,
                )
            )

        for item in sizing():
            collect(task(item, "uncapped"), by_size, "sizing")
        for row in refs + limits:
            collect(row, by, "main")
        for table, dest, phase in ((by, summary, "main"), (by_size, sizes, "sizing")):
            dest[label] = {}
            for (family, cond), group in table.items():
                ids = [r[0] for r in group]
                assert len(ids) == len(set(ids))
                vals = {k: np.array([r[1][k] for r in group]) for k in group[0][1]}
                cells = means(vals)
                if group[0][2]:
                    cells["median_words_over_n"] = distribution([r[2] for r in group])[
                        "median"
                    ]
                dest[label].setdefault(family, {})[cond] = cells
                if phase == "main":
                    accs[label, family, cond] = (ids, vals["acc"])
    comparisons = {}
    for family, cases in CONDITIONS.items():
        for case in cases[1:]:
            vectors = {}
            for label in LABELS:
                ids, a = accs[label, family, case]
                refids, b = accs[label, family, "uncapped"]
                assert ids == refids == accs[LABELS[0], family, case][0]
                vectors[label] = a - b
            vectors["Instruct_minus_DPO"] = vectors[LABELS[1]] - vectors[LABELS[0]]
            comparisons.setdefault(family, {})[case] = means(vectors)
    jsonl(ROOT / "per-item.jsonl", records)
    save(ROOT / "results.json", dict(sizing=sizes, main=summary, paired=comparisons))
    print("Complete", len(records), "model/item/condition records", flush=True)


if __name__ == "__main__":
    main()
