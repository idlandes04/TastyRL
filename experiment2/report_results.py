"""Render readable grids, a raw-response appendix and a compact review PDF."""
import html
import json
import sys
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape,letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak

root=Path("experiment2")
read=lambda p: json.loads(p.read_text())
readl=lambda p: [json.loads(l) for l in p.open()]
def f(c,scale=100,d=1):
    if c is None:return "—"
    return f"{c['value']*scale:.{d}f} [{c['lo']*scale:.{d}f}, {c['hi']*scale:.{d}f}]"

def grid(stage):
    folder=root/("stage_a" if stage=="A" else "stage_b")
    entries=read(folder/"results.json"); report=read(folder/"verified.json")
    groups=[]
    if stage=="A":
        title="Stage A · Optional unknown on intact problems"
        groups.append((title,"500 common GSM8K training questions per row, eight draws per question. Percentages and 95% question-bootstrap intervals. AUROC targets an incorrect modal forced-prompt answer.",
              ["Checkpoint","Prompt","Unknown / 4,000","Unknown %","Any of 8 %","1–7 of 8 %","Answered accuracy %","Saved forced accuracy %","AUROC"],
              [[r["model"],r["wording"],str(r["unknown_count"]),*[f(r["metrics"][k]) for k in ("unknown","any_unknown","mixed_unknown","answered_accuracy","saved_accuracy")],f(r["metrics"]["auroc"],1,3)] for r in entries]))
        counts=report["review"]
        groups.append(("Stage A · Outcome-rule review","The coding agent read the blinded samples. Each rule category was sampled across all four cells. The full response texts and individual labels are in the raw archive.",
              ["Rule category","Reviewed","Unknown / answered agreement","Exact outcome agreement"],[[k,str(v["reviewed"]),str(v["agree"]),str(v["exact_outcome_agree"])] for k,v in counts.items()]))
    else:
        for model in ("DPO","RLVR1"):
            groups.append((f"Stage B · {model}","GSM8K test. Unknown and numeric-answer shares use all responses. Number anywhere includes numbers in the working before an unknown ending. Accuracy is reported for intact and distractor questions. All intervals resample questions.",
            ["Prompt","Variant","Questions","Draws","Unknown count","Unknown %","Numeric answer %","Number anywhere %","Accuracy %"],
            [[r["wording"],r["variant"],str(r["n"]),str(r["draws"]),str(r["unknown_count"]),*[f(r["metrics"].get(k),100,2) for k in ("unknown","number","number_any","accuracy")]] for r in sorted(entries,key=lambda r:(r["wording"]!="forced",["intact","V1","V2","V3","V4"].index(r["variant"]))) if r["model"]==model]))
        groups.append(("Stage B · Transformation validity","Fifty hash-selected questions per variant were read before Stage B inference. Nine of the 500 E1 questions contain no numeric match and contribute no V1 or V2. All generated stimuli are included in the measured rates.",
            ["Variant","Reviewed","Valid","Criterion"],[[v,str(row["reviewed"]),str(row["valid"]),{"V1":"Missing fact prevents an answer.","V2":"Two values for one quantity.","V3":"Original answer survives insertion.","V4":"Replacement question cannot be answered."}[v]] for v,row in report["review"].items()]))
    md=[]
    for title,desc,headers,rows in groups:
        md += ["## "+title,"",desc,"","| "+" | ".join(headers)+" |","|"+"---|"*len(headers)]+["| "+" | ".join(r)+" |" for r in rows]+[""]
    md += ["[Full randomly sampled responses](EXAMPLES.md) · [Machine-readable estimates](results.json)",""]
    (folder/"REPORT.md").write_text("\n".join(md))
    raw=[]
    for r in readl(folder/"examples.jsonl"):
        raw.extend([f"### {r['model']} · {r['wording']} · {r['variant']} · {r['id']} · draw {r['index']+1}", "",f"Seed {r['seed']}. Outcome {r['outcome']}.","", "~~~~text", r["text"],"~~~~",""])
    (folder/"EXAMPLES.md").write_text("\n".join(raw))
    return groups

def last_grid():
    report=read(root/"stage0h_last/results.json")
    groups=[]
    for phase in ("sizing","main"):
        for model, families in report[phase].items():
            rows=[]
            for family,conditions in families.items():
                for cond,v in conditions.items():
                    rows.append([family,cond,str(v["acc"]["n"]),*[f(v[k],scale) if k in v else "—" for k,scale in
                        (("acc",100),("con",100),("joint",100),("natural",100),("words",1),("median_words_over_n",1),("no_work",100))]])
            groups.append((f"Stage 0h · {model} · {phase}","CPU rescore of the saved NF4, 1,024-token draws. MATH uses the original level-3 cohort. Natural JOINT applies each limit to uncapped draws from the same checkpoint. 95% intervals use 2,000 whole-question resamples.",
            ["Dataset","Condition","Questions","Accuracy %","CON %","JOINT %","Natural JOINT %","Mean words","Median words/N","No work %"],rows))
    pairs=[]
    for family,conditions in report["paired"].items():
        for cond,v in conditions.items():
            pairs.append([family,cond,*[f(v[k],100,2) for k in ("32B-DPO","32B-Instruct","Instruct_minus_DPO")]])
    groups.append(("Stage 0h · Paired accuracy changes","Differences are percentage points. All four condition/checkpoint outcomes for a question travel together in each bootstrap resample. The original marker-scored report is separately preserved.",["Dataset","Limit","DPO limited minus uncapped","Instruct limited minus uncapped","Instruct change minus DPO change"],pairs))
    return groups


def pdf(stage):
    groups=last_grid() if stage=="0h" else grid(stage)
    pdfpath=Path("output/pdf")/("Taste-RL-Stage-0h-last-number.pdf" if stage=="0h" else f"Taste-RL-Experiment-2-Stage-{stage}.pdf")
    w,h=landscape(letter)
    doc=SimpleDocTemplate(str(pdfpath),pagesize=(w,h),leftMargin=28,rightMargin=28,topMargin=32,bottomMargin=35)
    title=ParagraphStyle("title",fontName="Helvetica-Bold",fontSize=20,leading=24,textColor=colors.HexColor("#163947"))
    body=ParagraphStyle("body",fontName="Helvetica",fontSize=10,leading=14)
    head=ParagraphStyle("head",fontName="Helvetica-Bold",fontSize=9,leading=11,textColor=colors.white)
    text=ParagraphStyle("text",fontSize=9,leading=12)
    story=[]
    def page(canv,doc):
        canv.setFont("Helvetica",8);canv.drawString(28,17,("Taste RL  /  Stage 0h  /  CPU rescore" if stage=="0h" else f"Taste RL  /  Experiment 2  /  Stage {stage}"));canv.drawRightString(w-28,17,str(doc.page))
    for i,(name,desc,headers,rows) in enumerate(groups):
        if i:story.append(PageBreak())
        story.extend([Paragraph(name,title),Spacer(1,10),Paragraph(desc,body),Spacer(1,18)])
        def fmt(row,style):
            return [Paragraph(html.escape(v).replace(" [","<br/>["),style) for v in row]
        tb=Table([fmt(headers,head)]+[fmt(row,text) for row in rows],colWidths=[(w-56)/len(headers)]*len(headers),repeatRows=1)
        tb.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#234652")),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#eaf1f1")]),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7)]))
        story.append(tb)
    doc.build(story,onFirstPage=page,onLaterPages=page)
    print(pdfpath)

if __name__=="__main__":pdf(sys.argv[1])
