"""Pre-filter training summaries, grouped by the actual reward and word limit."""

import json
from collections import defaultdict
from pathlib import Path
import numpy as np


def load_rows(path):
    with Path(path).open() as f:
        return [json.loads(line) for line in f]


def normmean(values):
    return float(np.mean(values)) if len(values) else None


def summarize(folder, require_complete=True):
    folder = Path(folder)
    groups = load_rows(folder / "rollouts.jsonl")
    gathered = defaultdict(list)
    per_step = defaultdict(list)
    shuffle_sums = np.zeros(5)
    number = 0
    for g in groups:
        step = g["step"]
        per_step[step].append(g)
        n = g["n"]
        b = f"{n // 10 * 10}–{n // 10 * 10 + 9}" if n is not None else None
        keys = [
            ("step", None, None),
            ("wording", g["wording"], None),
            ("audit", g["wording"], g["audited"]),
        ]
        if b:
            keys.extend(
                [
                    ("N", b, None),
                    (
                        "wording-audit-N",
                        g["wording"] + ("/audited" if g["audited"] else "/unaudited"),
                        b,
                    ),
                ]
            )
        for key in keys:
            gathered[(step, *key)].append(g)
        if g["arm"] in ("B-P", "A-N") and n is not None:
            x = np.array(g["source_rewards"], float)
            y = np.array(g["rewards"], float)
            assert x.sum() == y.sum()
            u = x - x.mean()
            v = y - y.mean()
            shuffle_sums += [x.sum(), y.sum(), u @ u, v @ v, u @ v]
            number += len(x)
    if require_complete:
        assert set(per_step) == set(range(1, 301))
    for step, rr in per_step.items():
        assert len(rr) == len({r["slot"] for r in rr}) == 32
    result = []
    for key, rr in sorted(gathered.items(), key=lambda kv: str(kv[0])):
        rewards = [r["rewards"] for r in rr]
        flat = lambda name: [x for r in rr for x in r[name] if x is not None]
        result.append(
            dict(
                step=key[0],
                grouping=key[1],
                group=key[2],
                stratum=key[3],
                groups=len(rr),
                all_zero=float(np.mean([max(r) == 0 for r in rewards])),
                all_one=float(np.mean([min(r) == 1 for r in rewards])),
                reward=normmean(rewards),
                acc=normmean(flat("acc")),
                con=normmean(flat("con")),
                joint=normmean(flat("joint")),
                words=normmean(flat("words")),
                words_over_n=normmean(
                    [w / r["n"] for r in rr if r["n"] for w in r["words"]]
                ),
                unparsed=normmean([x is None for r in rr for x in r["parsed"]]),
            )
        )
    (folder / "steps.jsonl").write_text("".join(json.dumps(r) + "\n" for r in result))
    shuffle = None
    if number:
        a, b, uu, vv, uv = shuffle_sums
        shuffle = dict(
            n=number,
            mean_source=a / number,
            mean_paid=b / number,
            correlation=uv / np.sqrt(uu * vv) if uu and vv else None,
        )
        (folder / "reward-permutation.json").write_text(
            json.dumps(shuffle, indent=2) + "\n"
        )

    def window(rows):
        plain = np.mean([r["acc"] for r in rows if r["wording"] == "plain"])
        limited = np.mean([r["rewards"] for r in rows if r["n"] is not None])
        return dict(plain_acc=plain, limited_reward=limited)

    if require_complete:
        early = window([r for r in groups if r["step"] <= 50])
        late = window([r for r in groups if r["step"] >= 251])
        out = dict(
            first50=early,
            last50=late,
            plain_change=late["plain_acc"] - early["plain_acc"],
            limited_gain=late["limited_reward"] - early["limited_reward"],
            permutation=shuffle,
        )
        (folder / "training-summary.json").write_text(json.dumps(out, indent=2) + "\n")
        return out
