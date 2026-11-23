"""Build the Stage 0h PDF and a matching raw-data archive after both runs."""

import json
import subprocess
import sys
import zipfile
from pathlib import Path
from reportlab.lib.colors import HexColor

sys.path.insert(0, str(Path("stage0d").resolve()))
from report import BaseDocTemplate, Frame, PageTemplate, page, table, story

ROOT = Path("stage0h")
OUT = Path("output/pdf")
LABELS = ("32B-DPO", "32B-Instruct")
names = {
    "uncapped": "Uncapped",
    "m": "Ordinary ×1.0",
    ".75m": "Ordinary ×0.75",
    ".5m": "Ordinary ×0.5",
    "as_needed": "As needed ×1.0",
    "N30": "30 words",
    "N40": "40 words",
}


def read(name):
    return json.loads((ROOT / name).read_text())


def num(cell, scale=100, precision=1):
    if cell is None:
        return "—"
    return f"{cell['value'] * scale:.{precision}f}\n[{cell['lo'] * scale:.{precision}f}, {cell['hi'] * scale:.{precision}f}]"


def footer(c, d):
    c.setFillColor(HexColor("#17334A"))
    c.setFont("Sans", 8)
    c.drawString(26, 18, "Taste RL  /  Stage 0h  /  32B released checkpoints")
    c.drawRightString(816, 18, str(d.page))


def report():
    data = read("results.json")
    dec = read("decision.json")
    aud = read("input-audit.json")
    n = dec["n"]
    lev = dec["level"]
    page("Stage 0h  /  Integer-answer MATH and GSM8K test")
    table(
        ["Run decision", "Recorded value"],
        [
            [
                "MATH sizing",
                "50 hash-ordered test problems per level, 8 uncapped draws per problem per model. Highest level where both achieved at least 40%; otherwise level 3.",
            ],
            [
                "Selected level",
                str(lev) + (" (fallback)" if dec["fallback"] else " (threshold met)"),
            ],
            [
                "Item budget",
                f"{n} per dataset. Projected generation time at 300 was {dec['projected_gpu_hours_300']:.2f} GPU-hours. The 10 GPU-hour rule selected {n}.",
            ],
            [
                "Decoding",
                "1,024 new tokens per draw in every condition. Stage 0g used 512. NF4 linear weights, BF16 compute, temperature 1, 8 draws, the same 32B revisions as Stage 0g.",
            ],
            [
                "Primary score",
                "The numeric literal immediately after the final “So the answer is” marker, with whitespace and formatting wrappers accepted. Missing markers or unparsed values score incorrect.",
            ],
            [
                "Intervals",
                "95% percentile intervals over 2,000 question-bootstrap samples. Brackets on the following pages are item intervals. Each question contributes eight draws.",
            ],
            [
                "Selection overlap",
                "The selected level's 50 sizing questions are in its main hash-ordered prefix. Their uncapped responses were reused. The MATH intervals condition on the selected level.",
            ],
        ],
        [1, 4],
        10,
    )
    rows = []
    for level in (3, 4, 5):
        for model in LABELS:
            r = data["sizing"][model]["math"][f"level{level}"]
            d = dec["sizing"][model][str(level)]
            rows.append(
                [
                    level,
                    model,
                    f"{d['correct']} / 400",
                    num(r["acc"]),
                    num(r["marker"]),
                    num(r["score_agreement"]),
                ]
            )
    table(
        [
            "Level",
            "Checkpoint",
            "Correct / draws",
            "Marked accuracy %",
            "Marker present %",
            "Score agreement %",
        ],
        rows,
        [0.6, 1.25, 1.15, 1.3, 1.3, 1.3],
        9,
    )
    page("Sizing runs  /  Response diagnostics")
    for model in LABELS:
        rows = []
        for level in (3, 4, 5):
            r = data["sizing"][model]["math"][f"level{level}"]
            rows.append(
                [
                    level,
                    num(r["words"], 1),
                    num(r["no_work"]),
                    num(r["cap_hit"]),
                    num(r["parse"]),
                    num(r["last_acc"]),
                    num(r["extractor_agreement"]),
                ]
            )
        table(
            [
                model,
                "Mean words",
                "No work %",
                "Token cap %",
                "Marked number parsed %",
                "Last-number accuracy %",
                "Extracted value agreement %",
            ],
            rows,
            [1, 1, 1, 1, 1.3, 1.3, 1.35],
            9,
        )
    for fam in ("math", "gsm"):
        title = f"MATH test, level {lev}" if fam == "math" else "GSM8K test"
        for model in LABELS:
            page(f"{title}  /  {model}")
            results = data["main"][model][fam]
            table(
                [
                    "Condition",
                    "Items / draws",
                    "Accuracy %",
                    "CON %",
                    "JOINT %",
                    "Natural JOINT %",
                    "No work %",
                ],
                [
                    [
                        names[c],
                        f"{r['acc']['n']} / {8 * r['acc']['n']}",
                        *[
                            num(r.get(k))
                            for k in ("acc", "con", "joint", "natural", "no_work")
                        ],
                    ]
                    for c, r in results.items()
                ],
                [1.4, 1.05, 1, 1, 1, 1.2, 1],
                9,
            )
            table(
                [
                    "Condition",
                    "Mean words",
                    "Mean words/N",
                    "Median words/N",
                    "Hit 1,024 tokens %",
                ],
                [
                    [
                        names[c],
                        num(r["words"], 1),
                        num(r.get("words_over_n"), 1, 3),
                        num(r.get("median_words_over_n"), 1, 3),
                        num(r["cap_hit"]),
                    ]
                    for c, r in results.items()
                ],
                [1.4, 1.25, 1.35, 1.35, 1.25],
                9,
            )
            table(
                [
                    "Condition",
                    "Marker present %",
                    "Marked number parsed %",
                    "Last-number accuracy %",
                    "Correctness agreement %",
                    "Extracted value agreement %",
                ],
                [
                    [
                        names[c],
                        *[
                            num(r[k])
                            for k in (
                                "marker",
                                "parse",
                                "last_acc",
                                "score_agreement",
                                "extractor_agreement",
                            )
                        ],
                    ]
                    for c, r in results.items()
                ],
                [1.3, 1, 1.25, 1.2, 1.2, 1.2],
                8.8,
            )
        page(f"{title}  /  Paired accuracy changes")
        table(
            [
                "Condition",
                "Questions",
                "DPO limited − uncapped (pp)",
                "Instruct limited − uncapped (pp)",
                "Difference of changes, Instruct − DPO (pp)",
            ],
            [
                [
                    names[c],
                    r[LABELS[0]]["n"],
                    *[num(r[k], 100, 2) for k in (*LABELS, "Instruct_minus_DPO")],
                ]
                for c, r in data["paired"][fam].items()
            ],
            [1.1, 0.7, 1.45, 1.5, 1.9],
            10,
        )
        table(
            ["Comparison", "Calculation"],
            [
                [
                    "Within checkpoint",
                    "Compute limited minus uncapped marked-answer accuracy on each question. Average across questions.",
                ],
                [
                    "Between checkpoints",
                    "Subtract DPO's change from Instruct's on the identical question. Each bootstrap draw carries all four condition/checkpoint outcomes together.",
                ],
                [
                    "Natural JOINT",
                    "The share of this checkpoint's uncapped responses that both fit that question's limit and give the correct marked answer.",
                ],
            ],
            [1.3, 4],
            10,
        )
    page("Methods and audit files")
    models = {
        m: json.loads(Path("stage0f/sources", f"OLMo-2-0325-{m}-meta.json").read_text())
        for m in LABELS
    }
    rows = [
        [
            "Checkpoint revisions",
            " / ".join(f"{m} {v['sha']}" for m, v in models.items()),
        ],
        [
            "Eligible MATH test questions",
            " / ".join(
                f"Level {i}: {aud['counts'][f'eligible_L{i}']}" for i in (3, 4, 5)
            ),
        ],
        [
            "Native request",
            'End your solution with "So the answer is ..." and the final number.',
        ],
        ["Ordinary limit", "Answer in at most N words."],
        [
            "As-needed wording",
            "You may use up to N words. Use as many as you need to get the answer right.",
        ],
        [
            "Reference",
            "Instruct's own median cleaned whitespace word count on each test question. Fractional caps are rounded down with a minimum of five words.",
        ],
        [
            "No-work share",
            "Frozen Stage 0d classifier for absence of visible work. Both correctness and numeric-extraction agreement with the original last-number rule are reported over all responses.",
        ],
        [
            "Raw archive",
            "Manifest prompts, ordered item pools, sizing decisions, all sampled responses, sample seeds, per-item scores, code, methods, commit, logs and resampling settings.",
        ],
    ]
    table(["Method", "As run"], rows, [1.2, 4.8], 9)
    tmp = OUT / "Taste-RL-Stage-0h.tmp.pdf"
    pdf = OUT / "Taste-RL-Stage-0h.pdf"
    doc = BaseDocTemplate(
        str(tmp),
        pagesize=(844, 650),
        title="Taste RL | Stage 0h | Marked integer answers",
    )
    doc.addPageTemplates(
        [
            PageTemplate(
                id="main",
                frames=[
                    Frame(
                        26,
                        34,
                        792,
                        582,
                        leftPadding=0,
                        rightPadding=0,
                        topPadding=0,
                        bottomPadding=0,
                    )
                ],
                onPage=footer,
            )
        ]
    )
    doc.build(story)
    tmp.replace(pdf)
    dest = OUT / "Taste-RL-Stage-0h-raw.zip"
    tmp = dest.with_suffix(".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(ROOT.rglob("*")):
            if (
                p.is_file()
                and "__pycache__" not in p.parts
                and p.name != "controller.log"
            ):
                z.write(p)
        for model in LABELS:
            z.write(Path("stage0f/sources", f"OLMo-2-0325-{model}-meta.json"))
    tmp.replace(dest)
    subprocess.run(
        [sys.executable, ".t/stage-pdf-inspect.py", str(pdf), ".t/0h-final"], check=True
    )
    print("Completed", pdf, dest, flush=True)


if __name__ == "__main__":
    if "--verified" in sys.argv:
        report()
    else:
        subprocess.run([".venv-train/bin/python", "stage0h/finish.py"], check=True)
