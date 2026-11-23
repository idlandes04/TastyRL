"""Assemble the interim evidence packet before the first scientific training step."""
import io
import json
import os
import sys
import zipfile
from pathlib import Path
import numpy as np
from pypdf import PdfWriter,PdfReader

sys.path.insert(0,str(Path("stage0g").resolve()))
from report_g import page,table,story,BaseDocTemplate,Frame,PageTemplate,footer
sys.path.insert(0,str(Path("stage0e").resolve()))
from statistics_e import means

out=Path("output/pdf");prefix="Taste-RL-Stage-0g-and-1b-interim"
def build():
    page("Experiment 1b v3.1  /  Before the pilot")
    table(["1. Deviations and decisions","Status and effect on the measurements"],[
        ["Checkpoint storage","The project volume had 8.2 GiB available. Each FP32 1B snapshot is 5.53 GiB before metadata. The six distinct scheduled snapshots require about 33.2 GiB per run. An additional project-specific checkpoint location is awaiting authorization."],
        ["Unpaid character check","Section 5 uses N multiplied by the start model's characters per word. The interpretation for non-word units and prompts without a numeric word limit is awaiting a decision. Raw generation can proceed independently."],
    ],[1,3.7],9)
    table(["2. Methods","As run or verified before training"],[
        ["Step 0 inference","Released RLVR1 at 12cb33498d26b411c38ac3ca9df27180a1d291b8; all 1,484,916,736 resident parameters FP32. Fixed 300 GSM8K test / 200 Stage 0 ASDiv questions; temperature 1; 512 new tokens. All raw prompts, seeds and completions are in the accompanying archive."],
        ["Frozen references","For each item, the first eight RLVR1 uncapped draws determine its median word, character and sentence counts. The same item references apply to all arms and both legs."],
        ["Pilot inputs","GSM8K train contains 7,473 distinct problems. The 1,000 Stage 0 questions were matched exactly and removed. Seed 0 produced 300 prompt hashes, 32 prompts per step, maximum 217 prompt tokens."],
        ["Trainer settings parsed","Pinned commit 65fc1b9998337bd158c88d75ab3354885f0d78c4. One epoch, two minibatches, use_vllm_logprobs false, constant LR, zero warmup, active sampling off, zero-variance filtering on. Optimizer execution has yet to be measured in this pilot."],
        ["Ordinary limit","Answer in at most N words."],
        ["Marked limit","Keep your answer to N words or fewer."],
        ["3–5. Training and tests","Zero Experiment 1b training steps. Run outcomes, per-step training tables, pilot decisions and confirmatory tests are pending."],
    ],[1,3.7],9)
    page("6. Step-zero grid  /  Completed uncapped cells")
    path=Path("experiment1b/baselines/RLVR1/eval-0.jsonl")
    rows=[json.loads(line) for line in path.open()]
    values=[]
    for cell,family in [(1,"GSM8K test"),(22,"ASDiv")]:
        rr=[r for r in rows if r["cell"]==cell]
        rate=means({"accuracy":np.array([np.mean([s["acc"] for s in r["samples"]]) for r in rr])})["accuracy"]
        n=sum(len(r["samples"]) for r in rr);y=sum(s["acc"] for r in rr for s in r["samples"])
        values.append([cell,family,len(rr),n,y,f"{rate['value']*100:.2f}%",f"{100*rate['lo']:.2f}–{100*rate['hi']:.2f}%"])
    table(["Cell","Dataset","Items","Draws","Correct","Accuracy","95% item interval"],values,[.5,1.6,.8,.9,.9,1,1.2],10)
    table(["7. Raw responses","Availability"],[
        ["Uncapped step zero","The raw archive contains the complete prompt, sample seed, response and scored fields for all 11,200 draws."],
        ["Scheduled examples","Cells 3, 5, 7 and 18 enter the pilot packet after evaluation. The attached Stage 0g grids use their own sampling procedure."],
        ["Stage 0g attachments","The following pages contain the completed CPU items a and b, both 1B precision runs, and the 13B-RLVR1 uncapped cohort. Remaining 13B conditions and releases continue."],
    ],[1,3],9)
    buf=io.BytesIO()
    doc=BaseDocTemplate(buf,pagesize=(844,650),title="Taste RL interim")
    doc.addPageTemplates([PageTemplate(id="main",frames=[Frame(26,34,792,582,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=lambda c,d:footer(c,d,"Experiment 1b status"))]);doc.build(story)
    writer=PdfWriter();writer.append(PdfReader(buf))
    for name in ("Taste-RL-Stage-0g-CPU.pdf","Taste-RL-Stage-0g-Release-results.pdf"):
        writer.append(str(out/name))
    with (out/(prefix+".pdf")).open("wb") as f:writer.write(f)
    with zipfile.ZipFile(out/(prefix+"-raw.zip"),"w",zipfile.ZIP_DEFLATED) as full:
        for part in ("Taste-RL-Stage-0g-CPU-raw.zip","Taste-RL-Stage-0g-Release-raw.zip"):
            with zipfile.ZipFile(out/part) as source:
                for filename in source.namelist():
                    full.writestr(filename,source.read(filename))
        for p in (path,Path("experiment1b/inputs/frozen-references.json"),Path("experiment1b/logs/parsed-options.log"),Path("experiment1b/inputs/expected-prompt-hashes-s0.json"),Path("taste-rl-experiment-1b-spec.md")):
            full.write(p)
if __name__=="__main__":build()
