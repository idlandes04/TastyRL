"""Assemble the final Stage 0g packet once every required release has scored."""
import json
import subprocess
import sys
import zipfile
from pathlib import Path
from pypdf import PdfReader,PdfWriter

root=Path("stage0g")
out=Path("output/pdf")
def main():
    for label in ["1B-DPO","1B-RLVR1","13B-DPO","13B-RLVR1","13B-RLVR2","13B-Instruct"]:
        assert (root/(label+"-summary.json")).is_file()
    assert (root/"32B-disposition.json").is_file()
    subprocess.run([sys.executable,"stage0g/release_report.py"],check=True)
    from report_g import ROOT,page,table,story,BaseDocTemplate,PageTemplate,Frame,footer
    packet=out/"Taste-RL-Stage-0g.pdf"
    page("Stage 0g  /  Completion record")
    d=json.loads((root/"32B-disposition.json").read_text())
    table(["Requested analysis","Disposition"],[
        ["Truncation census", "Completed on saved DPO responses. The paired RLVR1 and DPO means use the complete original answers."],
        ["Mixed-group shares", "Completed at each of the three fixed word limits."],
        ["1B precision check","Completed on 200 common questions before 13B inference."],
        ["13B chain","Completed at each of the four released revisions."],
        ["32B pair",d["status"]+" — "+d["reason"]],
    ],[1,4],10)
    doc=BaseDocTemplate(str(root/"completion.pdf"),pagesize=(844,650),title="Stage 0g")
    doc.addPageTemplates([PageTemplate(id="main",frames=[Frame(26,34,792,582,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer)])
    doc.build(story)
    writer=PdfWriter()
    writer.append(str(root/"completion.pdf"))
    writer.append(str(out/"Taste-RL-Stage-0g-Release-results.pdf"))
    for p in PdfReader(out/"Taste-RL-Stage-0g-CPU.pdf").pages:
        writer.add_page(p)
    with packet.open("wb") as f:writer.write(f)
    with zipfile.ZipFile(out/"Taste-RL-Stage-0g-raw.zip","w",zipfile.ZIP_DEFLATED) as full:
        for part in ["Taste-RL-Stage-0g-CPU-raw.zip","Taste-RL-Stage-0g-Release-raw.zip"]:
            with zipfile.ZipFile(out/part) as src:
                for file in src.namelist():full.writestr(file,src.read(file))
        full.write(root/"32B-disposition.json")
if __name__=="__main__":main()
