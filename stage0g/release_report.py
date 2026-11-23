"""Render the numerical grids and package the item-level release files."""
import json
import zipfile
from pathlib import Path
from report_g import ROOT, page, table, number, story, BaseDocTemplate, PageTemplate, Frame, footer

def build():
    available={p.name.removesuffix("-summary.json"):json.loads(p.read_text()) for p in ROOT.glob("*-summary.json")}
    partial={}
    for p in (ROOT/"partial").glob("*-summary.json"):
        label=p.name.removesuffix("-summary.json")
        if label not in available:
            available[label]=json.loads(p.read_text())
            partial[label]=p.parent
    out=Path("output/pdf/Taste-RL-Stage-0g-Release-results.pdf")
    page("Stage 0g  /  Precision check and release comparison")
    table(["Method","As run"],[
        ["Questions","Stage 0 common GSM8K training questions, original manifest order. Eight independent temperature-1 draws per question and condition."],
        ["Precision","Bitsandbytes NF4 linear weights, BF16 compute and remaining model parameters. Identical inference settings at each model size."],
        ["Prompt","The question, a blank line, then: End your solution with \"So the answer is ...\" and the final number. Capped prompts add a blank line and the stated limit."],
        ["Wording","Ordinary: Answer in at most N words. Permissive: You may use up to N words. Use as many as you need to get the answer right."],
        ["Outcomes","Accuracy uses the published last-number rule. CON counts responses within the limit. JOINT requires both. Natural JOINT applies the same limit to uncapped draws from the same checkpoint."],
        ["Rounding","The Stage 0 cap construction takes the floor of the requested multiple of the reference median, with a minimum of five words."],
        ["Intervals","Percentile intervals from 2,000 resamples of questions. All eight draws stay together. Mean and median words/N use response-level ratios."],
        ["Published GSM8K","Ai2's OLMo 2 paper, development benchmark table for post-trained models, https://arxiv.org/html/2501.00656v3. The published figures use a different evaluation protocol and item set."],
    ],[1,4.5],9)
    if (ROOT/"13B-budget.json").exists():
        budget=json.loads((ROOT/"13B-budget.json").read_text())
        table(["13B timing calibration","Generate time (s)","Projection for 200 (GPU h)","Selected questions"],
              [[budget["calibration_questions"],f"{budget['observed_generate_seconds']:.1f}",f"{budget['projected_13B_gpu_hours_at_200']:.2f}",budget["n"]]],[1.5,1,1,1])
    labels=["1B-DPO","1B-RLVR1","13B-DPO","13B-RLVR1","13B-RLVR2","13B-Instruct","32B-DPO","32B-Instruct"]
    published={"1B-DPO":"59.0%","13B-DPO":"82.3%","13B-Instruct":"87.4%","32B-DPO":"85.7%","32B-Instruct":"87.6%"}
    for label in labels:
        if label not in available:continue
        page("Release measurements  /  "+label+("  /  Uncapped cell" if label in partial else ""))
        cells=available[label]
        table(["Condition","Questions / draws","Accuracy %","CON %","JOINT %","Natural JOINT %","No work %"],
              [[name,f"{r['acc']['n']} / {8*r['acc']['n']}"]+[number(r[k]) if k in r else "—" for k in ("acc","con","joint","natural","no_work")] for name,r in cells.items()],
              [1.1,1.2,1,1,1,1.15,1.1],9)
        table(["Condition","Mean words","Mean words / N","Median words / N"],
              [[name]+[number(r[k],1) if k in r and k=="words" else
                        (f"{r[k]['value']:.3f} [{r[k]['lo']:.3f}, {r[k]['hi']:.3f}]" if k in r else "—") for k in ("words","words_over_N","median_words_over_N")] for name,r in cells.items()],
              [1,1.3,1.5,1.5],9)
        table(["Local uncapped accuracy","Ai2 published GSM8K","Cap reference"],
              [[number(cells["uncapped"]["acc"])+" %",published.get(label,"No checkpoint-specific value in the cited table"),
                "1B and 13B use their respective RLVR1 reference samples. 32B uses the same fixed 13B-RLVR1 limits as item c. For 1B, prior-m denotes the frozen Stage 0 caps."]],[1,2,3],9)
    doc=BaseDocTemplate(str(out),pagesize=(844,650),title="Taste RL | Stage 0g | Release measurements")
    doc.addPageTemplates([PageTemplate(id="main",frames=[Frame(26,34,792,582,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=lambda c,d:footer(c,d,"Release inference"))])
    doc.build(story)
    raw=out.with_name("Taste-RL-Stage-0g-Release-raw.zip")
    with zipfile.ZipFile(raw,"w",zipfile.ZIP_DEFLATED) as z:
        for label in available:
            parent=partial.get(label,ROOT)
            draws=parent/(label+"-raw.jsonl") if label in partial else ROOT/"raw"/(label+".jsonl")
            pat=label+"-base-*.jsonl" if label in partial else label+"-*.jsonl"
            for p in [parent/(label+"-summary.json"),parent/(label+"-items.jsonl"),draws,*(ROOT/"manifests").glob(pat)]:
                z.write(p)
        for p in [ROOT/"1B-gate.json",ROOT/"13B-budget.json",ROOT/"infer_g.py",ROOT/"score_g.py"]:
            if p.exists():z.write(p)
if __name__=="__main__":build()
