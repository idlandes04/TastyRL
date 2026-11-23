"""Build a section-9 PDF and machine-readable packet from completed report tables."""

import json
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    LongTable,
    PageBreak,
    Spacer,
    TableStyle,
)

SECTIONS = [
    "Deviations",
    "Methods as run",
    "Evaluation by run",
    "Training by step",
    "Paired comparisons",
    "Step-zero grids",
    "Random raw responses",
]


def build(name, tables, dest, raw_paths):
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    pdf = dest / (name + ".pdf")
    story = []
    headings = ParagraphStyle(
        "h",
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=22,
        textColor=HexColor("#17334a"),
        spaceAfter=12,
    )
    label = ParagraphStyle(
        "label",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=14,
        textColor=HexColor("#006d67"),
        spaceAfter=7,
    )
    normal = ParagraphStyle(
        "cell", fontName="Helvetica", fontSize=8, leading=10, splitLongWords=True
    )
    header = ParagraphStyle(
        "head", parent=normal, fontName="Helvetica-Bold", textColor=white
    )

    def p(t, style):
        return Paragraph(escape(str(t)).replace("\n", "<br/>"), style)

    assert [t["section"] for t in tables] == SECTIONS
    for section in tables:
        if story:
            story.append(PageBreak())
        story.append(p(section["section"], headings))
        for t in section["tables"]:
            story.append(p(t["title"], label))
            w = t["widths"]
            widths = [780 * v / sum(w) for v in w]
            tbl = LongTable(
                [[p(x, header) for x in t["columns"]]]
                + [[p(x, normal) for x in row] for row in t["rows"]],
                colWidths=widths,
                repeatRows=1,
                splitInRow=1,
            )
            tbl.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#17334A")),
                        (
                            "ROWBACKGROUNDS",
                            (0, 1),
                            (-1, -1),
                            [white, HexColor("#edf4f3")],
                        ),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 4),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                        ("TOPPADDING", (0, 0), (-1, -1), 3),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                    ]
                )
            )
            story.extend([tbl, Spacer(1, 8)])

    def footer(canvas, doc):
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(HexColor("#305363"))
        canvas.drawString(30, 18, name)
        canvas.drawRightString(810, 18, str(doc.page))

    doc = SimpleDocTemplate(
        str(pdf),
        pagesize=(840, 640),
        rightMargin=24,
        leftMargin=24,
        topMargin=25,
        bottomMargin=35,
        title=name,
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    with zipfile.ZipFile(
        dest / (name + "-raw.zip"), "w", zipfile.ZIP_DEFLATED
    ) as bundle:
        bundle.writestr(
            "report-tables.json", json.dumps(tables, ensure_ascii=False, indent=2)
        )
        for path in sorted(set(map(Path, raw_paths))):
            assert path.is_file() and not path.is_absolute()
            bundle.write(path)
    return pdf
