"""Generate the Stage 0g packet from the saved item statistics."""
import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path("stage0d").resolve()))
from report import BaseDocTemplate, Frame, PageTemplate, page, story, table
from reportlab.lib.colors import HexColor

ROOT = Path("stage0g")
OUT = Path("output/pdf/Taste-RL-Stage-0g-CPU.pdf")
def get(name):
    return json.loads((ROOT / name).read_text())

def number(cell, scale=100):
    return f"{cell['value']*scale:.1f}\n[{cell['lo']*scale:.1f}, {cell['hi']*scale:.1f}]"

def footer(canvas, doc, label="Saved-response analysis"):
    canvas.setFillColor(HexColor("#233947"))
    canvas.setFont("Sans", 8)
    canvas.drawString(26, 18, "Taste RL  /  Stage 0g  /  "+label)
    canvas.drawRightString(816, 18, str(doc.page))

def build():
    page("Stage 0g  /  Saved-response results")
    table(["Scope", "As measured"], [
        ["Truncation census", "Each row compares four checks on the same DPO responses. The two checkpoints' mean lengths and no-work rates use their corresponding untruncated answers."],
        ["Checker", "Ai2 IFEvalVerifierOld at 65fc1b9998337bd158c88d75ab3354885f0d78c4. The full-response verdicts for the original sampled DPO gate reproduced the saved Stage 0d results."],
        ["Text selection", "Full text, the prefix ending at the last complete word of the first half or quarter, and the final sentence from Ai2's sentence splitter. Prefix lengths round down."],
        ["Denominator", "Each question contributes its own mean across samples. Brackets give 95% percentile intervals across 2,000 question-bootstrap resamples. No-work uses the frozen Stage 0d classifier."],
        ["Source", "Original sampled = Stage 0d inference gate. Greedy = archived evaluation. Clean sampled = prompts with revised wording. Each source has its own question count."],
        ["Coverage", "Stage 0g items a and b. Inference measurements for the precision check and larger releases are reported separately."],
    ], [1,4], 10)
    rows=get("mixed.json")
    table(["Ordinary word limit", "Questions × samples", "Mixed on compliance", "Share (%)", "Mixed on JOINT", "Share (%)"],
          [[r["N"],"500 × 8",r["within_mixed"],number(r["metrics"]["within"]),r["joint_mixed"],number(r["metrics"]["joint"])] for r in rows],[1.2,1.6,1.4,1.5,1.4,1.5])
    records=get("truncation.json")
    for (source,family), group in itertools.groupby(sorted(records,key=lambda r:(r["source"],r["family"],r["type"])),key=lambda r:(r["source"],r["family"])):
        rr=list(group)
        for start in range(0,len(rr),10):
            page(f"Truncation census  /  {source}  /  {family.upper()}")
            keys=["full","half","quarter","last","DPO_words","RLVR1_words","DPO_no_work","RLVR1_no_work"]
            table(["Constraint","Items / draws","Full %","Half %","Quarter %","Final sentence %","DPO words","RLVR1 words","DPO no work %","RLVR1 no work %"],
                  [[r["type"].removeprefix("validate_").removeprefix("verify_").replace("_"," "),f"{r['questions']} / {r['samples']}"]+
                   [number(r["metrics"][k],1 if k.endswith("words") else 100) for k in keys] for r in rr[start:start+10]], [1.7,1.05,1,1,1,1.08,1,1,1.1,1.1],8.3)
    doc=BaseDocTemplate(str(OUT),pagesize=(844,650),title="Taste RL | Stage 0g | Saved-response results")
    doc.addPageTemplates([PageTemplate(id="main",frames=[Frame(26,34,792,582,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer)])
    doc.build(story)
if __name__=="__main__":
    build()
