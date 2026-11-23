"""Construct the requested table sequence for one or more completed runs."""

import json
from pathlib import Path

from packet import SECTIONS
from protocol import A, B, C


def j(path):
    return json.loads(Path(path).read_text())


def lines(path):
    return [json.loads(s) for s in Path(path).read_text().splitlines() if s]


def table(title, columns, widths, rows):
    return dict(title=title, columns=columns, widths=widths, rows=list(rows))


def cell(v):
    if v is None:
        return "—"
    if isinstance(v, dict) and "value" in v:
        return f"{v['value']:.4f} [{v['lo']:.4f}, {v['hi']:.4f}] · {v['n']}"
    return f"{v:.5g}" if isinstance(v, float) else str(v)


def grid_tables(folder, steps):
    out = []
    for step in steps:
        data = j(folder / f"grid-{step}.json")
        for group in [
            (
                "acc",
                "con",
                "joint",
                "natural_joint",
                "joint_minus_natural",
                "unpaid_joint",
            ),
            (
                "words",
                "median_words_over_n",
                "no_work",
                "characters_per_word",
                "tokens_per_word",
                "extractor_agreement",
            ),
        ]:
            rows = [
                [c, *[cell(stats.get(k)) for k in group]] for c, stats in data.items()
            ]
            out.append(
                table(
                    f"{folder.name} • Step {step}",
                    ["Cell", *group],
                    [0.43, 1, 1, 1, 1.1, 1.12, 1.1],
                    rows,
                )
            )
    return out


def build_data(runs, baseline_folders, comparisons, deviations):
    tables = [dict(section=name, tables=[]) for name in SECTIONS]

    def add(idx, t):
        tables[idx]["tables"].append(t)

    add(
        0,
        table(
            "Departures recorded for this report",
            ["Change", "Reason", "Affected numbers"],
            [1, 1.1, 1.5],
            deviations or [["None recorded", "—", "—"]],
        ),
    )
    method_rows = [
        [
            "Trainer",
            "allenai/open-instruct 65fc1b9998337bd158c88d75ab3354885f0d78c4 plus experiment1b/open-instruct.patch",
        ],
        ["Wordings A, B, C", " / ".join((A, B, C))],
        ["Word count", "Whitespace words in the cleaned response."],
        [
            "Scorers",
            "stage0b/archived.py native_value; secondary extractor score(...)[lenient].",
        ],
        [
            "Draws",
            "Training uses scripts/sample_stream.py. Evaluation uses experiment1b/protocol.py eval_seed(seed,item,cell,sample).",
        ],
        [
            "Precision",
            "FP32 policy and reference, forward/backward, rollouts, and evaluation. AdamW uses 8-bit state.",
        ],
        [
            "Task advantages",
            "Pinned within-group normalization on one binary scalar; identical-reward groups filtered; active sampling off.",
        ],
    ]
    for folder in runs:
        m = j(folder / "attempt.json")
        method_rows.extend(
            [
                [
                    folder.name,
                    f"Seed {m['seed']}; LR {m['lr']}; wall time {m['wall_seconds']:.1f} s; project {m['project_commit']}",
                ],
                ["Command", " ".join(m["command"])],
            ]
        )
    add(1, table("Methods", ["Field", "Value"], [1, 4.5], method_rows))
    for label, base in baseline_folders.items():
        model_rev = j(Path("evidence") / (label + "-info.json"))["sha"]
        add(
            1,
            table(
                "Start checkpoint",
                ["Checkpoint", "HF revision"],
                [1, 3],
                [[label, model_rev]],
            ),
        )
        prompts = {}
        for row in lines(base / "eval-0.jsonl"):
            prompts.setdefault(row["cell"], row)
        add(
            1,
            table(
                f"{label} • Verbatim rendered prompt for one fixed item in every cell",
                ["Cell", "Item", "Prompt"],
                [0.4, 1.1, 5],
                [[c, r["id"], r["prompt"]] for c, r in sorted(prompts.items())],
            ),
        )
        tables[5]["tables"].extend(grid_tables(base, [0]))
    for folder in runs:
        tables[2]["tables"].extend(grid_tables(folder, [300, 50, 100, 150, 200, 250]))
        outcomes = j(folder / "outcomes.json")
        add(
            2,
            table(
                folder.name,
                ["Quantity", "Value"],
                [2, 2],
                [
                    [k, cell(outcomes[k])]
                    for k in ["J_A", "J_B", "U_acc", "Loose", "Tight", "J_A_above60"]
                ],
            ),
        )
        stepdata = lines(folder / "steps.jsonl")
        keys = [
            "all_zero",
            "all_one",
            "reward",
            "con",
            "acc",
            "joint",
            "words",
            "words_over_n",
            "unparsed",
        ]
        add(
            3,
            table(
                f"{folder.name} • Pre-filter",
                ["Step", "Stratum", "Groups", *keys],
                [0.6, 2, 0.6, *[0.8] * len(keys)],
                [
                    [
                        r["step"],
                        " / ".join(
                            str(x)
                            for x in (r["grouping"], r["group"], r["stratum"])
                            if x is not None
                        ),
                        r["groups"],
                        *[cell(r[k]) for k in keys],
                    ]
                    for r in sorted(stepdata, key=lambda r: r["step"])
                ],
            ),
        )
        learner = lines(folder / "learner.jsonl")

        def learner_row(r):
            contrib = r["loss_by_type"]
            total = sum(contrib)
            return [
                r["step"],
                cell(r["kl"]),
                cell(r["lr"]),
                ", ".join(map(cell, r["grad_norms"])),
                cell(r["dist_l2"]),
                *[cell(x / total) if total else "undefined" for x in contrib],
            ]

        add(
            3,
            table(
                f"{folder.name} • Learner",
                [
                    "Step",
                    "KL",
                    "LR",
                    "Gradient norms",
                    "L2 from start",
                    "Plain",
                    "A",
                    "A audited",
                    "B",
                    "B audited",
                ],
                [0.6, 0.8, 0.8, 1, 1, 1, 1, 1, 1, 1],
                map(learner_row, learner),
            ),
        )
        start = baseline_folders[
            "DPO" if j(folder / "attempt.json")["arm"][0] == "A" else "RLVR1"
        ]
        for step, p in [(0, start), (300, folder)]:
            examples = lines(p / f"report-examples-{step}.jsonl")
            add(
                6,
                table(
                    f"{folder.name} • Step {step}",
                    ["Cell", "Item / draw", "Complete prompt", "Complete response"],
                    [0.35, 0.95, 2.5, 3.6],
                    [
                        [x["cell"], f"{x['id']} / {x['draw']}", x["prompt"], x["text"]]
                        for x in examples
                    ],
                ),
            )
    if comparisons:
        tables[4]["tables"].extend(comparisons)
    else:
        add(
            4,
            table(
                "Confirmatory tests",
                ["Status"],
                [1],
                [["Pilot seed is excluded. No eligible seed block in this report."]],
            ),
        )
    return tables
