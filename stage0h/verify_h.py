"""Verify complete item membership, sample streams, metrics, paired intervals and archive bytes."""

import json
from collections import defaultdict
import numpy as np
from protocol_h import (
    ROOT,
    LABELS,
    CONDITIONS,
    load,
    raw,
    save,
    scored,
    tasks,
    task,
    sizing,
    key,
    clean,
    draw_seed,
)
from statistics_e import means, distribution
from failure_kinds import features


def compare(a, b):
    assert a.keys() == b.keys()
    for k in a:
        for field in ("value", "lo", "hi", "n"):
            assert abs(a[k][field] - b[k][field]) < 1e-9, (k, field, a[k], b[k])


def verify():
    data = json.loads((ROOT / "results.json").read_text())
    index = load(ROOT / "per-item.jsonl")
    indexed = {
        (r["model"], r["phase"], r["dataset"], r["case"], r["id"]): r for r in index
    }
    assert len(index) == len(indexed)
    expected = set()
    acc = {}
    unique = {}
    for label in LABELS:
        archive = raw(label)
        used = set()
        base = {}
        groups = defaultdict(dict)
        for phase, rows in (
            ("sizing", [task(r, "uncapped") for r in sizing()]),
            ("main", tasks("reference") + tasks("limited")),
        ):
            for r in rows:
                c = r["case"] if phase == "main" else f"level{r['level']}"
                f = r["dataset"]
                uid = r["id"]
                n = r["n"]
                p = r["prompt"]
                identity = (label, phase, f, c, uid)
                expected.add(identity)
                result = indexed[identity]
                digest = key(p)
                used.add(digest)
                assert (
                    result["prompt_key"] == digest
                    and result["cap"] == n
                    and result["gold"] == r["gold"]
                )
                ss = archive[digest]["samples"]
                assert len(ss) == len(result["samples"]) == 8
                metrics = []
                for i, s in enumerate(ss):
                    assert s["seed"] == draw_seed(p, i) and s["tokens"] <= 1024
                    a = scored(s["text"], r["gold"])
                    w = len(clean(s["text"]).split())
                    entry = dict(
                        **a,
                        words=w,
                        no_work=features(s["text"], a["acc"], s["finish"])["no_work"],
                        cap_hit=s["finish"] == "length",
                        parse=a["marked_value"] is not None,
                        score_agreement=a["acc"] == a["last_acc"],
                    )
                    assert entry == result["samples"][i]
                    metrics.append(entry)
                if phase == "main" and n is None:
                    base[uid] = metrics
                v = {
                    k: float(np.mean([s[k] for s in metrics]))
                    for k in (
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
                ratio = None
                if n is not None:
                    a = np.array([s["acc"] for s in metrics])
                    words = np.array([s["words"] for s in metrics])
                    fit = words <= n
                    v.update(
                        con=fit.mean(),
                        joint=(a * fit).mean(),
                        natural=np.mean(
                            [s["acc"] and s["words"] <= n for s in base[uid]]
                        ),
                    )
                    ratio = words / n
                    v["words_over_n"] = ratio.mean()
                groups[phase, f, c][uid] = (v, ratio)
        assert used == set(archive)
        unique[label] = len(used)
        for (phase, f, c), g in groups.items():
            cols = next(iter(g.values()))[0]
            vv = means({m: np.array([v[m] for v, r in g.values()]) for m in cols})
            if "words_over_n" in cols:
                vv["median_words_over_n"] = distribution([r for v, r in g.values()])[
                    "median"
                ]
            compare(data[phase][label][f][c], vv)
            if phase == "main":
                acc[label, f, c] = {uid: v["acc"] for uid, (v, _) in g.items()}
    assert expected == set(indexed)
    for f, cs in CONDITIONS.items():
        for c in cs[1:]:
            vals = {}
            for label in LABELS:
                ids = list(acc[LABELS[0], f, "uncapped"])
                assert (
                    set(ids) == set(acc[label, f, c]) == set(acc[label, f, "uncapped"])
                )
                vals[label] = np.array(
                    [acc[label, f, c][u] - acc[label, f, "uncapped"][u] for u in ids]
                )
            vals["Instruct_minus_DPO"] = vals[LABELS[1]] - vals[LABELS[0]]
            compare(data["paired"][f][c], means(vals))
    return dict(
        scored_records=len(indexed),
        unique_prompts=unique,
        bootstrap_repetitions=2000,
        checks=[
            "raw bytes and prompt seeds",
            "primary and comparator scores",
            "all reported point estimates and question intervals",
            "paired differences of changes",
        ],
    )


if __name__ == "__main__":
    save(ROOT / "verification.json", verify())
