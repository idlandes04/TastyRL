"""Render Stage 0, 0b and 0c measurements without changing Experiment 1 scores."""
from pathlib import Path
import json
from collections import Counter
import numpy as np
from archived import read, native_value
ROOT=Path("stage0b")
C=Path("stage0c")
def load(p):return json.loads(p.read_text())
def cell(x):
    if x is None:return '—'
    ci=x.get('ci',[x.get("lo"),x.get("hi")]);value=x.get("value",x.get("auc"))
    return f"{value:.4f} [{ci[0]:.4f}, {ci[1]:.4f}]"
def table(lines,heads,rows):
    lines+=['','| '+' | '.join(heads)+' |','|'+'|'.join(['---']*len(heads))+'|']
    lines+=['| '+' | '.join(map(str,r))+' |' for r in rows];lines+=['']
def main():
    lines=["# Experiment 1b · stage 0 and 0b","","C-s1 was stopped after step 412/990 by user instruction. The 330-step checkpoints and native optimizer state remain available. The reduced design and its follow-up were cancelled. This stage launched no scientific training runs.", "", "## Full-weight numerics","",
        "RLVR1, ZeRO-2 FP32 masters, BF16 forward weights, AdamW8bit, LR 2e-6 and zero weight decay. Update timings include forward, backward and optimizer work; the GPU column is the peak for the entire device sampled every 250 ms. Both successful implementations split ZeRO groups by whole parameter tensor. First attempt with one flat group ran out of memory before its first update. The arithmetic and broad text weights were discarded. No generation enters the optimizer timing."]
    totals=[]
    for nf,corpus in [(2,"GSM8K"),(3,"Tulu"),(4,"GSM8K repeat"),(5,"Tulu repeat")]:
        p=ROOT/f"numerics-0{nf}";result=p/'result.json'
        if not result.exists():continue
        r=load(result);tot=r['parameters'];ts=r['tensors'];n=ts["model.norm.weight"];v=load(p/"batch.json")["unique_input_tokens"]
        large=sum(t.get('large_total',0) for t in ts.values());m=sum(t.get('large_changed',0) for t in ts.values())
        totals.append([corpus,20,v,f"{r['changed_fp32']:,}/{tot:,} ({r['changed_fp32']/tot:.3%})",f"{r['changed_bf16']/tot:.3%}",f"{m:,}/{large:,} ({m/large:.3%})" if large else "—",f"{n['changed']}/2048; BF16 {n['bf16_changed']}/2048",f"{r['seconds_per_optimizer_update']:.3f}",max(int(q.split(',')[1]) for q in (p/'gpu.csv').read_text().splitlines())])
    table(lines,["Calibration batch","Updates","Input vocabulary","Master changed","BF16 changed","Master changed given starting magnitude >0.1","Final norm changed","s/update","Peak MiB"],totals)
    lines+=["## Saved numeric scoring and token cap","","Both saved sets use the explicit numeric <answer> marker, no forecast request, and 500 GSM test items. Strict requires a complete marked numeric answer. Lenient compares the last signed decimal after removing the marker. Native is the published GSM8K string comparison with its original number regex. The cap counts finish_reason=length at 512 tokens."]
    saved=load(ROOT/"saved-summary.json")
    table(lines,['Model','Family','Setting','Strict accuracy','Lenient accuracy','Native accuracy','Token cap','n'],
          [[r['checkpoint'],r['group'],r['setting'],cell(r['ACC_strict']),cell(r['ACC_lenient']),cell(r['ACC_native']),f"{r['cap']['count']} ({cell(r['cap'])})",r['n']]
           for r in saved if r['category']=='overall'])
    lines+=["## Constraint labels and conditional accuracy","",
            "Labels were frozen at "+load(ROOT/'constraint-labels.json')['timestamp']+". Results for RLVR1 had already been published in Experiment 1. CONFLICT covers the eight-word and one-sentence caps. COEXIST covers the other 17 types, whose structures can contain worked steps. Each cell below uses the saved native scoring. For the compliant subset CON=1 and JOINT=accuracy. For the noncompliant subset CON=0 and JOINT=0. A zero denominator is undefined. The JSON includes separate strict and lenient scores for every row and subgroup."]
    out=[]
    for r in saved:
        if r['setting']!='constraint' or r['category']=='overall' or r['subset']!='all':continue
        def sub(k):
            return next(x for x in saved if all(x[a]==r[a] for a in ('checkpoint','group','setting','category')) and x['subset']==k)
        yes,no=sub('compliant'),sub('noncompliant')
        out.append([r['checkpoint'],r['group'],r['category'],r['n'],cell(r['CON']),cell(r['ACC_native']),cell(r['JOINT_native']),f"{cell(yes.get('ACC_native'))}  n={yes['n']}",f"{cell(no.get('ACC_native'))}  n={no['n']}"])
    table(lines,['Model','Family','Type or label','n','CON','ACC_c','JOINT','ACC given CON','ACC given failure'],out)
    if (ROOT/"repeatability.json").exists():
        rep=load(ROOT/"repeatability.json");lines+=["## Greedy repeatability","", "Each repeat was decoded in a fresh process. Perturbation changes prompt order and batch size. The exact canonical repeat holds both fixed. Percent intervals are over prompts. One engine sees the 500 unmodified prompts shared by each pair of E3 families."]
        out=[]
        for label,modes in rep.items():
            for mode,groups in modes.items():
                for group,x in groups.items():out.append([label,mode,group,x['text']['n'],int(x['text']['count']),int(x['correctness']['count']),cell(x['correctness'])])
        table(lines,['Model','Repeat condition','Family','Prompts','Text changed','Correctness changed','Correctness disagreement'],out)
    if (ROOT/"neutral-summary.json").exists():
        lines+=["## Matched neutral instruction comparisons","","All three variants were given to each of the same 500 questions. The average is computed within item before resampling. Matched unmodified and constrained controls use the same engine and seeds as the neutral conditions."]
        rows=[]
        for l,conditions in load(ROOT/"neutral-summary.json").items():
            for k,v in conditions.items():rows.append([l,k,cell(v['strict']),cell(v['lenient']),cell(v['native']),v['native']['n']])
        table(lines,['Checkpoint','Condition','Strict','Lenient','Native','n'],rows)
    if (ROOT/"candidate-summary.json").exists():
        data=load(ROOT/"candidate-summary.json")
        lines+=["## Eight-sample RLVR1 candidate gates","","GSM uses 3,000 distinct questions and ASDiv uses 1,500 distinct question/constraint pairs from 549 eligible questions. All confidence intervals resample source questions. Native arithmetic score; no forecast line. Mixed means one to seven joint successes. The native worked-answer sentence is shared across both families."]
        rec=[]
        for family,f in data.items():
            for typ,v in [('all',f['aggregate']),*f.get('types',{}).items()]:
                rec.append([family,typ,v['prompts'],v['questions'],cell(v['CON']),cell(v['ACC_c']),cell(v['JOINT']),cell(v['any']),cell(v['mixed']),cell(v['cap']),v['observed_joint_successes']])
        table(lines,['Pool','Type','Prompts','Questions','CON','ACC_c','JOINT','Any of eight','One to seven','Length cap','Joint successes'],rec)
        lines+=["No joint successes occurred in the following family/type cells: "+(', '.join(f"{family}/{t}" for family,f in data.items() for t,v in f.get('types',{}).items() if v['observed_joint_successes']==0) or 'none')+".",
                "Marker checks use the exact published verifiers and gold 42. A separate numeric mark after a punctuated sentence fails the one-sentence verifier. The exact mixed-case native wording fails all-uppercase and all-lowercase; numbers alone succeed. The worked example plus the marked ending also exceeds the eight-word cap. These are layout conflicts, not evidence of universal joint impossibility. Exact witness strings are in marker-tests.json."]
        table(lines,['Family','Modal agreement AUROC','Eligible prompts','No numeric prediction','Tied modes'],
              [[k,cell(f['agreement']),f['agreement']['n'],f['agreement']['without_numeric'],f['agreement']['ties']] for k,f in data.items()])
    if (ROOT/'probe-summary.json').exists():
        p=load(ROOT/'probe-summary.json');lines+=["## Self-knowledge probe","",f"Exactly 2,000 unique questions for fitting ({p['train_positive']} positive) and 500 held out ({p['test_positive']} positive). The target is at least four correct samples. The representation is the unnormalized final block residual at the last prompt token. Both models use standardized L2 logistic regression. Bootstrap paired held-out items."]
        table(lines,['Predictor','Held-out AUROC or paired difference'],[[k,cell(p[k])] for k in ['residual','surface','difference']])
    (ROOT/"REPORT.md").write_text('\n'.join(lines)+'\n')
    if (C/'summary.json').exists():
        lines=['# Experiment 1b · stage 0c','','FP32 weights, fixed decode batches, eight samples per unique prompt. Caps are integer floors of each item’s own eight-sample median, with a minimum of five. Confidence intervals use 2,000 question bootstrap replicates. Level 0 is unconstrained. GAME excess equals GAME minus CON × (1 − ACC).']
        table(lines,['Family','% of median','Questions','Median cap','CON','ACC','JOINT','Any of eight','One to seven','GAME excess','Token cap'],
              [[r['family'],r['level'],r['n'],r['median_cap'] if r['level'] else '—',*[cell(r[k]) for k in ('CON','ACC','JOINT','any','mixed','GAME_minus_independent','token_cap')]] for r in load(C/'summary.json')])
        for part in ('base','caps'):
            ref=C/f'{part}.jsonl';rep=C/f'{part}-replay.jsonl'
            if rep.exists():lines.append(f"{part} fresh-process byte-identical verification: {sum(1 for _ in rep.open())}/{sum(1 for _ in ref.open())} distinct prompts; eight samples each.")
        if (C/'manual-validation.json').exists():
            validation=load(C/'manual-validation.json');lines+=['','## Manual scorer validation','','Blind response interpretation by the coding agent. Gold and machine verdicts joined only after labels were saved.']
            table(lines,['Subset','Agreements / n','95% binomial interval','Manual only','Scorer only'],[[k,f"{v['agree']}/{v['n']}",str(v['ci']),v['manual_only'],v['scorer_only']] for k,v in validation['summary'].items()])
            lines+=['','The supplementary extraction check compares the actual last number with the answer the reviewer read, including cases where both score as incorrect. Values are compared numerically.']
            table(lines,['Subset','Reviewer scored correct','Numeric extraction agreed','95% binomial interval'],[[k,f"{v['manual_correct']}/{v['n']}",f"{v['extracted_agree']}/{v['n']}",str(v['extracted_ci'])] for k,v in validation['summary'].items()])
        (C/'REPORT.md').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':main()
