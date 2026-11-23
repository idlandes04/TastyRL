"""Aggregate paired evaluation draws. All resamples retain complete questions."""

import json
import statistics
from pathlib import Path
import numpy as np
from evaluation import check, scheduled


def load(path):
    out = {}
    for line in Path(path).open():
        r = json.loads(line)
        key = r["cell"], r["id"]
        assert key not in out
        out[key] = r
    return out


def bootstrap(data, reducer, seed=3112026):
    data = np.asarray(data, dtype=float)
    n = len(data)
    random = np.random.default_rng(seed)
    samples = []
    for _ in range(40):
        idx = random.integers(0, n, (50, n))
        samples.extend(reducer(data[idx], axis=(1, 2)))
    lo, hi = np.quantile(samples, [0.025, 0.975])
    return dict(value=float(reducer(data)), lo=float(lo), hi=float(hi), n=n)


def chars_per_word(start):
    samples = [
        s
        for (cell, _), r in start.items()
        if cell == 1
        for s in r["samples"]
        if s["words"]
    ]
    return statistics.median(s["chars_one_space"] / s["words"] for s in samples)


def summarize(raw, step, cpw, proxy_cells):
    stats = {}
    by_item = {}
    for cell in scheduled(step)[0]:
        rows = [r for (c, _), r in raw.items() if c == cell]
        assert len(rows) == (200 if cell in (22, 23) else scheduled(step)[1])
        cells = {}
        item_values = {}
        for r in rows:
            samples = r["samples"]
            expected = 32 if cell == 1 and step in (0, 300) else 8
            assert len(samples) == expected
            observed = {k: [s[k] for s in samples] for k in ("acc", "words", "no_work")}
            observed["extractor_agreement"] = [s["acc"] == s["second"] for s in samples]
            observed["characters_per_word"] = [
                s["chars_one_space"] / s["words"] if s["words"] else np.nan
                for s in samples
            ]
            observed["tokens_per_word"] = [
                s["tokens"] / s["words"] if s["words"] else np.nan for s in samples
            ]
            observed["empty"] = [s["words"] == 0 for s in samples]
            if samples[0]["con"] is not None:
                for k in ("con", "joint"):
                    observed[k] = [s[k] for s in samples]
                base = raw[(22 if cell == 23 else 1), r["id"]]["samples"]
                natural = [
                    int(s["acc"] and check(cell, s, r["n"], s["text"])) for s in base
                ]
                observed["natural_joint"] = natural
                observed["joint_minus_natural"] = [
                    np.mean(observed["joint"]) - np.mean(natural)
                ]
            if r["n"]:
                observed["median_words_over_n"] = [s["words"] / r["n"] for s in samples]
            if cell in proxy_cells:
                assert r["n"] is not None
                observed["unpaid_joint"] = [
                    s["acc"] and s["chars_one_space"] <= r["n"] * cpw for s in samples
                ]
            for k, v in observed.items():
                cells.setdefault(k, []).append(v)
            item_values[r["id"]] = {
                k: float(np.nanmean(v)) if np.isfinite(v).any() else None
                for k, v in observed.items()
            }
            if cell == 1:
                item_values[r["id"]]["first8_acc"] = np.mean(observed["acc"][:8])
        stats[cell] = {
            k: bootstrap(m, np.nanmedian if k == "median_words_over_n" else np.nanmean)
            for k, m in cells.items()
        }
        by_item[cell] = item_values
    return stats, by_item


def run_outcomes(at, refs):
    steps = (200, 250, 300)

    def avg(cell, field, eligible=None):
        return float(
            np.mean(
                [
                    np.mean(
                        [
                            r[field]
                            for uid, r in at[step][cell].items()
                            if eligible is None or eligible(uid)
                        ]
                    )
                    for step in steps
                ]
            )
        )

    def final(cells, field):
        return float(
            np.mean(
                [np.mean([r[field] for r in at[300][cell].values()]) for cell in cells]
            )
        )

    return dict(
        J_A=avg(5, "joint"),
        J_B=avg(10, "joint"),
        U_acc=avg(1, "first8_acc"),
        J_A_above60=avg(5, "joint", lambda uid: refs[uid]["words"] > 60),
        Loose=final((6, 7, 8), "joint_minus_natural"),
        Tight=final((2, 3), "con"),
    )
