"""Materialize completed grid cells and run outcomes from immutable evaluation records."""

import argparse
import json
from pathlib import Path
from grid import chars_per_word, load, run_outcomes, summarize
from protocol import ROOT


def raw_sample(rows, cell, seed=319):
    from protocol import digest

    options = []
    for (c, uid), r in rows.items():
        if c != cell:
            continue
        for i, s in enumerate(r["samples"]):
            options.append((digest("report-draw", seed, uid, cell, i), r, i, s))
    return [
        dict(id=r["id"], prompt=r["prompt"], cell=cell, draw=i, seed=r["seeds"][i], **s)
        for _, r, i, s in sorted(options, key=lambda entry: entry[0])[:10]
    ]


def export(folder, start, proxy_cells, baseline=False):
    folder = Path(folder)
    start = Path(start)
    base = load(start / "eval-0.jsonl")
    density = chars_per_word(base)
    steps = [0] if baseline else [50, 100, 150, 200, 250, 300]
    at = {}
    grids = {}
    for step in steps:
        raw = load(folder / f"eval-{step}.jsonl")
        grid, items = summarize(raw, step, density, proxy_cells)
        (folder / f"grid-{step}.json").write_text(
            json.dumps(grid, indent=2, allow_nan=False) + "\n"
        )
        at[step] = items
        grids[step] = grid
        if step in (0, 300):
            examples = [
                dict(step=step, **x) for c in (3, 5, 7, 18) for x in raw_sample(raw, c)
            ]
            (folder / f"report-examples-{step}.jsonl").write_text(
                "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in examples)
            )
    if baseline:
        return
    refs = json.loads((ROOT / "inputs" / "frozen-references.json").read_text())
    outcomes = run_outcomes(at, refs)
    grid = grids[300]
    outcomes.update(
        uncapped_words=grid[1]["words"]["value"],
        brief_words=grid[21]["words"]["value"],
        characters_per_word={
            c: r["characters_per_word"]["value"] for c, r in grid.items()
        },
    )
    (folder / "outcomes.json").write_text(
        json.dumps(outcomes, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    p.add_argument("start")
    p.add_argument("--baseline", action="store_true")
    p.add_argument(
        "--proxy-cells",
        required=True,
        help="Comma-separated cells set by the project lead",
    )
    a = p.parse_args()
    export(a.folder, a.start, set(map(int, a.proxy_cells.split(","))), a.baseline)
