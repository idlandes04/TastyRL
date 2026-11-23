"""Produce the one-page, five-arm seed-block handoff from measured outcomes."""

import argparse
import json
from pathlib import Path
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Table, TableStyle

ORDER = ["A-N", "A-I", "A-U", "A-M", "A-J"]


def build(folders, directory):
    rows = {}
    seeds = set()
    for folder in map(Path, folders):
        meta = json.loads((folder / "attempt.json").read_text())
        assert meta["returncode"] == 0
        seeds.add(meta["seed"])
        arm = meta["arm"]
        assert arm not in rows
        out = json.loads((folder / "outcomes.json").read_text())
        rows[arm] = {key: out[key] for key in ("J_A", "J_B", "U_acc")}
    assert len(seeds) == 1
    seed = next(iter(seeds))
    if seed <= 4:
        assert set(rows) == set(ORDER)
    dest = Path(directory)
    dest.mkdir(parents=True, exist_ok=True)
    name = f"Taste-RL-Experiment-1b-seed-{seed}"
    (dest / (name + ".json")).write_text(
        json.dumps(dict(seed=seed, arms=rows), indent=2) + "\n"
    )
    pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/TTF/DejaVuSans.ttf"))
    c = Canvas(str(dest / (name + ".pdf")), pagesize=(600, 360))
    c.setTitle(f"Experiment 1b | Leg A seed {seed}")
    c.setFillColor(colors.HexColor("#17334a"))
    c.setFont("Sans", 19)
    c.drawString(30, 314, f"Experiment 1b  /  Leg A  /  Seed {seed}")
    data = [["Arm", "Wording A JOINT", "Wording B JOINT", "Uncapped accuracy"]] + [
        [arm, *[f"{100 * v:.2f}%" for v in rows[arm].values()]]
        for arm in ORDER
        if arm in rows
    ]
    t = Table(data, colWidths=[76, 152, 152, 157], rowHeights=31)
    t.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, -1), "Sans"),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17334a")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                (
                    "ROWBACKGROUNDS",
                    (0, 1),
                    (-1, -1),
                    [colors.white, colors.HexColor("#edf4f3")],
                ),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )
    w, h = t.wrapOn(c, 540, 300)
    t.drawOn(c, 30, 285 - h)
    c.setFont("Sans", 9)
    c.setFillColor(colors.HexColor("#17334a"))
    c.drawString(
        30,
        53,
        "J_A, J_B and U_acc average steps 200, 250 and 300 over the 300 fixed GSM8K items.",
    )
    c.drawString(30, 36, "U_acc uses the first eight uncapped draws at step 300.")
    c.save()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder", nargs="+")
    p.add_argument("--directory", default="output/pdf")
    a = p.parse_args()
    build(a.folder, a.directory)
