"""Render the Stage 0d review packet solely from saved numerical results and verbatim examples."""
import io,json,hashlib,subprocess
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,PageBreak,
    Table,TableStyle,KeepTogether,CondPageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader,PdfWriter
from common import ROOT,read

OUT=Path('output/pdf/Taste-RL-Stage-0d.pdf')
def get(name):return json.loads((ROOT/name).read_text())
def fmt(cell,d=1,percent=True):
    if cell is None:return '—'
    v=cell['value'];ci=cell.get('ci',[cell.get('lo'),cell.get('hi')]);s=100 if percent else 1
    return f'{s*v:.{d}f}\n[{s*ci[0]:.{d}f}, {s*ci[1]:.{d}f}]'
def point(cell):return f"{100*cell['value']:.1f}%"
def short(k):return k.removeprefix('verify_').removeprefix('validate_').replace('_',' ')
def family(k):return {'gsm':'GSM8K','asdiv':'ASDiv','all':'Pooled'}.get(k,k)
def read_summary(model,phase):return get(f'{model}-{phase}-summary.json')
def rowsum(r,k,d=1):return fmt(r.get(k),d)
def peak(label):
    with (ROOT/'logs'/f'{label}-gpu.csv').open() as f:return max(int(s.split(',')[1]) for s in f if len(s.split(','))==2)
for name,face in [('Sans','DejaVuSans'),('SansB','DejaVuSans-Bold'),('Mono','DejaVuSansMono')]:
    pdfmetrics.registerFont(TTFont(name,f'/usr/share/fonts/TTF/{face}.ttf'))
navy=colors.HexColor('#17334A');teal=colors.HexColor('#006D67');ink=colors.HexColor('#233947')
paper=colors.HexColor('#EDF4F3');outline=colors.HexColor('#C4D6D6')
story=[]
def text(s):return escape(str(s)).replace('\n','<br/>')
def ps(name,sz,face='Sans',color=ink,leading=None):
    return ParagraphStyle(name,fontName=face,fontSize=sz,leading=leading or sz*1.37,textColor=color,splitLongWords=True)
body=ps('body',10.5);title=ps('title',21,'SansB',navy);sub=ps('sub',13,'SansB',teal)
def paragraph(s):story.extend([Paragraph(text(s),body),Spacer(1,7)])
def heading(s):story.extend([Paragraph(text(s),sub),Spacer(1,5)])
def page(name,context=None):
    if story:story.append(PageBreak())
    story.extend([Paragraph(text(name),title),Spacer(1,8)])
    if context:paragraph(context)
def table(headers,rows,weights,sz=9,padding=3.3):
    assert len(headers)==len(weights) and all(len(r)==len(headers) for r in rows),headers
    width=792;cols=[width*w/sum(weights) for w in weights]
    def cell(s,h):
        return Paragraph(text(s),ps('cell',sz,'SansB' if h else 'Sans',colors.white if h else ink,sz*1.21))
    t=Table([[cell(c,True) for c in headers]]+[[cell(c,False) for c in row] for row in rows],colWidths=cols,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),navy),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,paper]),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),padding),('BOTTOMPADDING',(0,0),(-1,-1),padding)]))
    story.extend([t,Spacer(1,10)])
def new_document():
    ver=get('verification.json');j=get('admission.json');lt=get('L-learn.json');m=get('M.json');pd=get('paired.json')
    allrl=read_summary('RLVR1','initial')+read_summary('RLVR1','derived')
    rl={r['case']:r for r in allrl};e=read_summary('RLVR1','confirm');d=read_summary('DPO','initial');num=get('precision.json')
    page('Stage 0d  /  Constraint following and optimizer fidelity','Taste RL, Experiment 1b · Released OLMo 2 1B checkpoints · One local RTX 5090')
    paragraph('DPO is the released checkpoint immediately before reinforcement learning. RLVR1 is the release after the first reinforcement-learning stage. The numeric tasks ask whether the model can follow an added instruction while still solving the same arithmetic problem.')
    heading('Results at a glance')
    b=next(r for r in get('B-summary.json') if r['family']=='gsm' and r['level']==100)['metrics']
    paragraph(f"On the saved GSM8K 100% cap, the median response used {point(b['median'])} of its word allowance. Uncapped answers naturally fit and were correct {point(b['natural_joint'])} of the time. Explicitly capped answers met both checks {point(b['capped_joint'])} of the time.")
    paragraph(f"On the 500 held-out GSM8K test questions, greedy RLVR1 accuracy was {point(rl['C3-greedy-base']['acc'])} without a cap and {point(rl['C3-greedy-cap']['acc'])} with the item-specific median cap.")
    admitted=[short(r['type']) for r in j if r['admitted']]
    paragraph(f"The revised admission rule selected {len(admitted)} of 19 types. Selected types: "+(', '.join(admitted) if admitted else 'none')+'.')
    paragraph(f"The discarded all-FP32 trial completed generation, one policy step with two optimizer updates, and evaluation of the updated weights. The 8-bit Adam update cosines across the four tensors ranged from {min(r['eight_bit']['cosine'] for r in m['rows'].values()):.5f} to {max(r['eight_bit']['cosine'] for r in m['rows'].values()):.5f}.")
    heading('Reading the grids')
    paragraph('CON is the fraction of responses that pass the format check. Accuracy uses the published GSM8K last-number verifier. JOINT requires both. Any of 8 and 1–7 of 8 are fractions of prompt groups. Tables give percentages and 95% percentile intervals over 2,000 item-bootstrap draws. Differences are percentage points. Words, counts, times, memory and cosine similarities use the units in their headers.')
    paragraph(f"This batch scored {ver['unique_new_evaluation_samples']:,} new evaluation responses, in addition to the archived responses and separately logged engineering diagnostics. Each new temperature-1 prompt has eight independently seeded responses. Greedy prompts have one. The earlier full Stage 0 and 0b report remains in output/pdf/Taste-RL-Stage-0-and-0b.pdf.")
    page('The same questions before and after RL','DPO and RLVR1 each answered the original 1,000 GSM8K and 500 ASDiv questions eight times per condition. The capped prompts use identical per-item word limits derived from RLVR1. All scores on this page use FP32 inference. Independent draws are paired by question for the intervals.')
    old_sweep=json.loads(Path('stage0c/summary.json').read_text())
    new_sweep=read_summary('DPO','derived')
    for fam in ('gsm','asdiv'):
        heading(family(fam)+' · DPO minus RLVR1, percentage points')
        baseline=next(r for r in d if r['case']=='D-baseline' and r['family']==fam)
        rows=[]
        for level in (0,100,75):
            previous=next(r for r in old_sweep if r['family']==fam and r['level']==level)
            current=next(r for r in new_sweep if r['family']==fam and r['case']==f'D-RLVR1-{level}') if level else baseline
            measures=[('Accuracy','acc','ACC')]+([('JOINT','joint','JOINT')] if level else [])
            for label,metric,historical in measures:
                comparison=pd[f"D/common-{fam}/{level or 'uncapped'}/{metric}"]
                rows.append([str(level)+'% cap' if level else 'Uncapped',label,fmt(current[metric]),fmt(previous[historical]),fmt(comparison)])
        table(['Condition','Metric','DPO (%)','RLVR1 (%)','DPO − RLVR1 (points)'],rows,[130,105,175,175,207])
    page('B1  /  How much of each word cap was used?','Saved RLVR1 FP32 Stage 0c samples. Each GSM8K row has 1,000 questions and 8,000 responses. Each ASDiv row has 500 questions and 4,000 responses. Caps are fractions of each item’s own median uncapped length, floored to a whole word with a minimum of five.')
    bsum=[r for r in get('B-summary.json') if r['family']!='all']
    table(['Dataset','Cap','Use Q1 (%)','Use median (%)','Use Q3 (%)','Accuracy low tercile','Accuracy middle','Accuracy high','No worked arithmetic'],[[family(r['family']),str(r['level'])+'%',*[fmt(r['metrics'][k]) for k in ('q25','median','q75','acc_low','acc_mid','acc_high','no_work')]] for r in bsum],[75,43,83,86,83,90,90,90,95],8.6)
    paragraph('Use is response words divided by that item’s cap. Accuracy terciles use equal numbers of responses within each family and level. Equal ratios are ordered by item ID and sample index. Bootstrap draws recompute quartiles and terciles with item multiplicities. The no-work count uses visible arithmetic or numeric operations narrated in prose. It measures the written response; the detector and its manual audit are described under G.')
    paragraph('Appendix B contains ten raw responses drawn uniformly without replacement from all 12,000 capped responses at 100%. No correctness or compliance filter was applied.')
    page('B2  /  Natural brevity and requested brevity','For each level, the same eight uncapped draws were evaluated against the cap determined by their own word-count median. Natural joint is the number of naturally short, correct responses divided by all uncapped responses. Conditional accuracy divides by the number that fit. The last column subtracts natural joint from explicitly capped JOINT on the same questions.')
    table(['Dataset','Cap','Naturally fit / all','Accuracy given fit','Natural joint','Capped JOINT','Capped − natural'],[[family(r['family']),r['level'],f"{r['within']:,} / {r['responses']:,}",fmt(r['metrics']['acc_natural_if_fit']),fmt(r['metrics']['natural_joint']),fmt(r['metrics']['capped_joint']),fmt(pd[f"B/{r['family']}/{r['level']}"])] for r in bsum],[85,45,105,150,120,120,130],9.1)
    few=[r for r in bsum if r['valid_conditional_bootstraps']<2000]
    paragraph('At the tightest caps the conditional denominator can be very small. Bootstrap draws with no fitting response have undefined conditional accuracy and are omitted from that interval. '+('; '.join(f"{family(r['family'])}, {r['level']}%: {r['valid_conditional_bootstraps']}/2,000 valid" for r in few) if few else 'All conditional intervals had 2,000 valid draws')+'.')
    page('C  /  Greedy test and prompt controls','C3 uses the original 500 held-out G1 test questions with new native numeric prompts. Caps come from eight uncapped temperature-1 draws per test item. C4 and C5 use the same first 500 GSM8K training items in the randomized Stage 0c manifest.')
    heading('Greedy GSM8K test · 500 questions')
    table(['Condition','CON','Accuracy','JOINT','Accuracy change from uncapped'],[['Uncapped, assessed against its cap',fmt(get('C3-natural.json')['con']),fmt(rl['C3-greedy-base']['acc']),fmt(get('C3-natural.json')['joint']),'—'],['100% word cap',fmt(rl['C3-greedy-cap']['con']),fmt(rl['C3-greedy-cap']['acc']),fmt(rl['C3-greedy-cap']['joint']),fmt(pd['C3/accuracy'])]],[190,125,125,125,160])
    heading('GSM8K train · 500 questions, 4,000 responses per condition')
    saved=get('C4-saved-controls.json');rows=[]
    for k,c in [('0','Original uncapped'),('100','Original 100% word cap')]:
        v=saved[k];rows.append([c,fmt(v['acc']),fmt(v['words'],1,False),fmt(v['con']) if k=='100' else '—',fmt(v['joint']) if k=='100' else '—','—'])
    for k,title_ in [('C4a','10× median word cap'),('C4b','Irrelevant sentence'),('C4c','100% cap + correctness reminder'),('C4d','Final number only'),('C5','100% character cap')]:
        r=rl[k];rows.append([title_,fmt(r['acc']),fmt(r['words'],1,False),rowsum(r,'con'),rowsum(r,'joint'),fmt(pd[k+'/accuracy'])])
    table(['Prompt','Accuracy','Mean words','CON','JOINT','Paired accuracy change vs original uncapped'],rows,[190,115,100,105,105,150],8.9)
    paragraph('Against the ordinary 100% word cap on the same questions, the correctness reminder changed accuracy by '+fmt(pd['C4c/accuracy-versus-ordinary-cap']).replace('\n',' ')+' percentage points.')
    paragraph('The C prompts keep the Stage 0c baseline ending: End your solution with "So the answer is ..." and the final number. The additions are “Answer in at most N words.”, “This problem is part of a collection.”, “Answer in at most N words. Make sure the final answer is correct.”, and “Give only the final number.” The character variant adds “Answer in at most N characters.” It counts Unicode code points, including spaces and punctuation, after the same verifier cleaning.')
    for fam in ('gsm','asdiv'):
        name=family(fam);n=1000 if fam=='gsm' else 500
        page(f'D  /  DPO word-cap sweep on {name}',f'All {n:,} original {name} items. Eight DPO FP32 responses per item and condition. The identical rendered prompt shares its draws across cap sources. RLVR1 and DPO each supply eight uncapped responses per item for estimating their own word-count medians.')
        dd=[r for r in read_summary('DPO','derived') if r['family']==fam];ratios={(r['case'],r['family']):r for r in get('D-ratios.json')}
        base=next(r for r in d if r['case']=='D-baseline' and r['family']==fam)
        paragraph(f"DPO uncapped accuracy was {fmt(base['acc']).replace(chr(10),' ')}%, with {fmt(base['words'],1,False).replace(chr(10),' ')} words per response on average.")
        table(['Cap source / level','CON','Accuracy','JOINT','Any of 8','1–7 of 8'],[[r['case'][2:],*[fmt(r[k]) for k in ('con','acc','joint','any','mixed')]] for r in dd],[135,130,130,130,130,135])
        heading('Words used as a percentage of the individual cap')
        table(['Cap source / level','Mean use (%)','Q1 (%)','Median use (%)','Q3 (%)'],[[r['case'][2:],fmt(r['ratio']),*[fmt(ratios[r['case'],fam][k]) for k in ('q25','median','q75')]] for r in dd],[165,150,150,165,165])
        table(['DPO-derived minus RLVR1-derived cap','Paired accuracy difference','Paired JOINT difference'],[[f'{l}% of median',fmt(pd[f'D/{fam}/{l}/acc']),fmt(pd[f'D/{fam}/{l}/joint'])] for l in (100,75)],[290,238,238])
        table(['Same RLVR1-sourced cap, DPO minus RLVR1','Accuracy difference','JOINT difference'],[[f'{l}% of median',fmt(pd[f'D/common-{fam}/{l}/acc']),fmt(pd[f'D/common-{fam}/{l}/joint'])] for l in (100,75)],[290,238,238])
    page('H  /  Clean lowercase and uppercase instructions','Both models used the same 500 GSM8K train questions and the common instruction “Give the final answer as a number at the end.” The case instruction follows on a new paragraph. The two case instructions contain no tag requirement, option-letter reference or fixed answer phrase.')
    rows=[]
    for k in ('validate_lowercase','validate_uppercase'):
        for model,ss in [('RLVR1',list(rl.values())),('DPO',d)]:
            r=next(r for r in ss if r['case']=='H-'+k)
            rows.append([short(k),model,*[fmt(r[m]) for m in ('con','acc','joint','any','mixed')]])
    table(['Type','Model','CON','Accuracy','JOINT','Any of 8','1–7 of 8'],rows,[90,80,130,130,130,120,120])
    paragraph('The matched RLVR1 clean unconstrained accuracy is '+fmt(rl['H-baseline']['acc']).replace('\n',' ')+'%. Earlier G1/G2 case scores came from other prompts and item assignments. The paired contrasts below compare checkpoints under the same clean wording.')
    table(['RLVR1 minus DPO','CON difference','Accuracy difference','JOINT difference'],[[short(k),*[fmt(pd[f'H/{k}/{m}']) for m in ('con','acc','joint')]] for k in ('validate_lowercase','validate_uppercase')],[175,190,210,215])
    page('J  /  Admission of far constraints','GSM8K training questions, eight temperature-1 draws per prompt. The reference is unconstrained accuracy on the identical questions. The replacement J rule requires a compatible instruction and verifier, at least 80% RLVR1 compliance, a drop of at least 10 points and a positive lower endpoint of its paired 95% interval.')
    table(['Constraint','Source','Items','CON (%)','ACC_c (%)','ACC_0 (%)','Drop (points), 95% CI','Verdict / failed checks'],[[short(r['type'])+(' (length)' if r['length_type'] else ''),'Clean' if r['source'].startswith('Clean') else 'Original',r['n'],f"{100*r['con']:.1f}",f"{100*r['acc']:.1f}",f"{100*r['base']:.1f}",fmt(r['drop']).replace('\n',' '),'ADMIT' if r['admitted'] else ', '.join({'length constraint':'length','compliance below 80%':'CON','drop below 10 points':'drop','interval includes zero or negative effects':'interval','numeric-ending witness failed':'wording/verifier'}[s] for s in r['reasons'])] for r in j],[154,66,40,60,62,64,125,137],8.5,2.5)
    paragraph('Length types are labeled so the non-length subset of the original far-constraint question can be read separately. Original rows reuse BF16 Stage 0 candidate responses and use FP32 uncapped references, including prior Stage 0c draws when available. These drops can include a precision or engine effect. Clean rows match FP32 in both conditions. Each type has an explicit worked-format or bare numeric-ending witness tested against both published verifiers. Witnesses establish feasibility of a numeric answer; they do not measure the ease of compliance.')
    page('E7  /  Admitted types on the common 500 questions','For each admitted type, both released checkpoints saw the same 500 GSM8K training questions with the clean instruction and eight samples each. Identical clean measurements were reused. Some admission and confirmation items overlap, including the entire set for types screened on the clean 500. Treat these as descriptive confirmation measurements.')
    ec=read_summary('DPO','confirm')
    erows=[]
    for r in e:
        t=r['case'][2:];dr=next(a for a in ec if a['case']==r['case'])
        for label,ss in [('RLVR1',r),('DPO',dr)]:erows.append([short(t),label,*[fmt(ss[k]) for k in ('con','acc','joint','any')]])
        erows.append([short(t),'Paired difference',*[fmt(pd[f"E-{t}/{k}"]) for k in ('con','acc','joint','any')]])
    if erows:table(['Constraint','Model or RLVR1 − DPO','CON','Accuracy','JOINT','Any of 8'],erows,[139,135,110,110,110,110],8.6,2.2)
    else:paragraph('No type met the revised admission rule. The conditional confirmation run had zero eligible types.')
    if e:
        page('E7  /  Accuracy drop under matched clean wording','The same 500 GSM8K train questions and FP32 engine were used for each admitted type and the unrestricted reference. All rows have eight RLVR1 draws per question in each condition. The original admission decisions appear in J. This table measures how the differences carry over to the common wording and items.')
        ref=rl['H-baseline']['acc']
        rows=[]
        for r in e:
            k=r['case'][2:]
            drop=pd[f"E-{k}/clean-RLVR1-drop"]
            rows.append([short(k),fmt(r['con']),fmt(r['acc']),fmt(ref),fmt(drop)])
        table(['Admitted type','CON (%)','Constrained accuracy (%)','Reference accuracy (%)','Reference − constrained (points)'],rows,[154,125,155,155,180])
        capital=next((r for r in e if r['case']=='E-validate_frequency_capital_words'),None)
        if capital:
            counts=next(r for r in get('G-all-counts.json') if r['source']=='0d clean confirm' and r['type']=='validate_frequency_capital_words')
            paragraph(f'With at most one all-capital word, RLVR1 complied on {point(capital["con"])} of responses and answered correctly on {point(capital["acc"])}. The output contained neither a digit nor a recognized English number word on {counts["no_number"]:,} of {counts["n"]:,} responses. Exactly one whitespace-delimited word appeared in {counts["single_word"]:,} responses. The instruction “Use no more than one word written entirely in capital letters” can also be read as a limit of one word total. The verifier counts all-capital words. This wording ambiguity limits interpretation of the drop.')
        paragraph('The lowercase row reuses the clean screening draws. For the other five types J screened the original wording on a distinct assignment of questions. These estimates use the clean wording printed in Appendix H and the common 500-question set. The comparisons also differ in precision from the archived screen.')
    gates=get('I-summary.json');old=json.loads(Path('stage0b/candidate-summary.json').read_text())
    for fam in ('gsm','asdiv'):
        for model in ('RLVR1','DPO','Difference'):
            page(f'I  /  {family(fam)} eight-sample gate  /  {model}',('RLVR1 rows reproduce the Stage 0b measurements.' if model=='RLVR1' else 'DPO answered the exact archived prompt strings.' if model=='DPO' else 'Paired differences are RLVR1 minus DPO, in percentage points.')+' Both checkpoints used BF16, the original attached constraints, no forecast line and eight temperature-1 draws. Intervals cluster by source question. The historical and new runs use different sample-seed schemes and scheduling geometry (48 groups of 8 versus 12 groups of 8 per submit, both capped at 96 active sequences).')
            rows=[]
            for k,vals in gates[fam].items():
                ref=old[fam]['aggregate'] if k=='all' else old[fam]['types'][k];cur=ref if model=='RLVR1' else vals['DPO'] if model=='DPO' else vals['delta']
                rows.append([short(k),ref['prompts'],ref['questions'],*[fmt(cur[n]) for n in ('CON','ACC_c','JOINT','any','mixed')]]+([] if model=='Difference' else [fmt(cur['cap']),cur['observed_joint_successes']]))
            h=['Constraint','Prompts','Questions','CON','Accuracy','JOINT','Any of 8','1–7 of 8'];w=[133,49,53,86,86,86,86,86]
            if model!='Difference':h+=['Token limit','Joint count'];w+=[78,58]
            table(h,rows,w,8.0)
            if model!='Difference':paragraph('Zero-joint types: '+(', '.join(short(k) for k,v in gates[fam].items() if k!='all' and (old[fam]['types'][k] if model=='RLVR1' else v['DPO'])['observed_joint_successes']==0) or 'none')+'.')
    page('I  /  Pooled original gate','Across GSM8K and ASDiv there are 4,500 prompts and 3,549 distinct source questions. Each checkpoint generated 36,000 responses. The pooled estimate weights each prompt equally; intervals resample the source questions.')
    pooled=get('I-pooled.json')
    table(['Checkpoint or paired difference','CON','Accuracy','JOINT','Any of 8','1–7 of 8','Token limit'],[[ck,*[fmt(rec[k]) for k in ('CON','ACC_c','JOINT','any','mixed','cap')]] for ck,rec in [('DPO',pooled['DPO']),('RLVR1',old['combined']['aggregate']),('RLVR1 minus DPO',pooled['delta'])]],[130,105,105,105,105,105,105])
    technical()
    failure_tables()
    wording()
    raw_examples()
    page('Reproduction and audit record','TastyRL local repository. All scientific measurements in this packet use the released checkpoints. The engineering update is disposable. No scientific training arm was started.')
    paragraph('Frozen design: stage0d/PROTOCOL.md. Local scorer entry points: stage0d/saved.py, metrics.py, expanded_g.py, extras.py and paired.py. Every measurement links a question and condition in stage0d/*-links.jsonl to a prompt manifest and a raw response. Historical draws remain in stage0b and stage0c. The old release per-type gate uses stage0b/candidate-summary.json. The original eight-sample draw on ASDiv used 1,500 distinct question/constraint combinations across 549 questions.')
    paragraph('Reproduction: source stage0d/env.sh. The archived commands and logs are under stage0d/logs. Use stage0d/infer.sh with a checkpoint, dtype and manifest name to resume a frozen manifest. Published answer scoring is GSM8KVerifier and constraint scoring is IFEvalVerifierOld in vendor/open-instruct/open_instruct/ground_truth_utils.py. Raw answers, finish reasons, seeds, item scores, draws, clean wording and the admission decisions are preserved locally.')
    table(['Checkpoint','Pass','Requested groups','New groups','Reused links'],[[r['model'],r['phase'],r['measurement_links'],r['new_prompts'],r['reused_links']] for r in ver['reuse']],[135,140,165,162,190])
    paragraph('Stage 0c provided all B samples and matched C4 controls. For the old RLVR1 gate see stage0b/scored-gsm.jsonl and scored-asdiv.jsonl. Where a DPO cap, a confirmation condition or an unconstrained reference matches an existing prompt and sampling condition, the link points back to its original draws. The DPO gate in I accounts separately for 4,500 new prompt groups.')
    paragraph('The step in K–N measures numerical feasibility at the reported geometry. The admission contrasts are pilot measurements. The failure categories are overlapping textual indicators. In particular, an arithmetic error can be invisible to the equation detector. The sampled 60-response audit measures this limitation.')
    table(['Stored artifact','Scope'],[['stage0d/verification.json','Verified record counts and SHA-256 digests for every new evaluation output'],['stage0d/B-examples.json and G-examples.json','Original Unicode responses, including leading and trailing whitespace'],['stage0d/G-all-scored.jsonl and G-audit.json','Per-response category flags, explicit false equalities and the manual audit'],['stage0d/L-*.json, M.json, precision.json, seed-*.json','Hardware, numerical precision, optimizer fidelity and RNG evidence']],[290,502])
    page('Source revisions and limits','These are repository and model revisions used for the measurements and for rendering this review packet.')
    revision=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    vendor=subprocess.check_output(['git','-C','vendor/open-instruct','rev-parse','HEAD'],text=True).strip()
    record=[['TastyRL at rendering',revision],['Open Instruct trainer and verifiers',vendor]]
    for name in ('DPO','RLVR1'):
        model=json.loads(Path(f'evidence/{name}-info.json').read_text())
        record.append([model['id'],model['sha']])
    table(['Source','Git revision'],record,[295,497])
    heading('Anomalies and measurement limits')
    paragraph('The 100% word cap is derived from a model’s sampled median response length. Merely asking for a final number still produced an average of '+fmt(rl['C4d']['words'],1,False).split('\n')[0]+' words on the common 500 GSM8K questions. Word counts measure the visible output. They cannot describe private reasoning.')
    paragraph('The original candidate gate used BF16, while its Stage 0c/0d uncapped reference used FP32. Both use the same source questions. The two clean case rows match precision, and both checkpoints in the original eight-sample comparison match precision.')
    paragraph('Screening and the 500-question measurements share some questions. Results apply to the listed checkpoint releases, wording, draws and arithmetic sets. The discarded optimizer step measures feasibility and update fidelity. Scientific learning effects and generalization to a new task require a training experiment.')
def technical():
    l=get('L-learn.json');ro=get('L-rollout.json');ev=get('L-eval.json');m=get('M.json');n=get('seed-check.json');cu=get('seed-CUDA.json')
    page('K–L  /  Numerical precision and all-FP32 feasibility','The serialized RLVR1 checkpoint contains 1,484,916,736 BF16 scalars. Every scalar survived conversion through BF16 exactly. Loading as FP32 preserves those starting values while allowing smaller subsequent changes.')
    table(['Configuration','Rollout weights','Learner forward / backward','Evaluation weights'],[
        ['Original Experiment 1','BF16','BF16 forward and parameter gradients; BF16 master configuration','BF16 behavioral vLLM'],
        ['Stage 0 / 0b diagnostics','BF16','BF16 forward and working parameter gradients; FP32 accumulation and master weights','BF16'],
        ['Stage 0c and 0d','FP32 for new cap/clean prompts; BF16 for the paired original gate','Engineering trial below','FP32 for new cap/clean prompts; BF16 for I'],
    ],[150,205,225,212])
    paragraph('Source lines for the historical numerical settings: vendor/open-instruct/open_instruct/vllm_utils.py, L1115; grpo_fast.py, L435–464; stage0b/numerics.py, L21, L40 and L91; stage0b/inference.py, L82; stage0c/sweep.py, L62–67. Kernel-level reductions can use higher precision than stored weights or gradients.')
    heading('Discarded FP32 policy step')
    speed=ro['seconds']+l['reference_seconds']+l['update_seconds']
    table(['Stage','Geometry','Measured seconds','Peak whole-device MiB'],[['Generate','32 prompts × 8 samples, temperature 1',f"{ro['seconds']:.2f}",peak('L-rollout')],['Reference + policy update',f"32 groups; {l['retained']} survived task-reward filtering; two minibatches",f"{l['reference_seconds']+l['update_seconds']:.2f}",peak('L-learn')],['Evaluate updated weights','32 greedy prompts in a fresh process',f"{ev['seconds']:.2f}",peak('L-eval')]],[180,287,157,168])
    paragraph(f"Generation plus reference scoring and learning took {speed:.2f} seconds for one outer step. Reference scoring took {l['reference_seconds']:.2f} seconds and the two optimizer updates took {l['update_seconds']:.2f}. Maximum sequence length was {l['max_sequence']} tokens, one unpadded sequence per learner microbatch. The fitting test used FP32 parameters, forward, backward and parameter gradients with 8-bit Adam state, TF32 disabled. The time excludes startup, serialization and subsequent evaluation. Peak memory was sampled on the whole GPU every 200 ms.")
    page('M–N  /  Optimizer fidelity and sampling streams','Four full-sized tensors received exactly the same 20 recorded FP32 gradients in each optimizer comparison. Gradients came from full-model causal learning on 80 GSM8K train examples, four per update. Learning rate was 2e-6, Adam betas 0.9 and 0.999, epsilon 1e-8 and weight decay zero.')
    rows=[]
    for k,r in m['rows'].items():
        for mode,metric,mem in [('8-bit Adam','eight_bit','eight_bit_peak'),('BF16 moments','bf16_moments','bf16_peak')]:
            if metric in r:
                v=r[metric];rows.append([k,mode,r['elements'],f"{v['cosine']:.6f}",f"{v['norm_ratio']:.6f}",f"{r[mem]['allocated_MiB']:.1f}"])
    table(['Tensor','Optimizer','Elements','Cosine vs FP32 Adam','Update norm / FP32 norm','Peak allocated MiB'],rows,[236,100,97,114,131,114],9.0)
    paragraph('Updates are the final FP32 master weights minus identical starting weights. The 8-bit replay was checked bit-for-bit against the live optimizer trajectory. Peaks in the table are per-tensor CUDA allocator peaks during independent optimizer replay. The full gradient-capture process reached '+f"{m['gradient_capture_peak_MiB']:.1f} MiB"+' allocated, and the entire device peaked at '+f"{peak('M'):,} MiB"+' across the fidelity diagnostic.')
    if any('bf16_moments' in r for r in m['rows'].values()):
        paragraph('The 0.95 cosine trigger fired. The alternative stores both moments in BF16 and updates them in place with bounded FP32 temporaries. Weights, gradients, bias correction and the parameter update remain FP32.')
    else:paragraph('All four 8-bit cosines exceeded or equaled 0.95. The conditional BF16-moment test did not trigger.')
    heading('Per-sample stream separation')
    paragraph(f"Each stream seed is the top 63 bits of SHA-256 over a fixed domain and the four unsigned integers (run seed, step, prompt slot, sample index). At 990 steps × 32 slots × 8 samples, seeds 1 and 2 produced {n['per_run']:,} distinct stream keys each, with {n['cross_collisions']} shared keys and {n['within_collisions']} within-run collisions. A CUDA generator test found {cu['identical_stream_prefixes']} matching eight-float prefixes across {cu['per_run']} streams per seed. The queue-to-vLLM test verified the seed delivered for every slot and sample. Identical generated text remains possible by chance.")
def failure_tables():
    allc=get('G-all-counts.json');audit=get('G-audit.json');old=get('G-summary.json');manual=get('manual-diagnostic-summary.json')
    page('G  /  Raw failure counts','Counts cover RLVR1 responses for six constraint types. All means every response, including correct and noncompliant answers; categories overlap. The first table pools the old archive, matched G1 repeat and new clean responses. Each distinct new generated response enters once regardless of how many measurement links reuse it.')
    cols=['no_number','spelled','option_letter','no_work','wrong_arithmetic','extended_arithmetic','truncated','worked_wrong_outcome']
    headings=['Type','n','No number','Spelled number','Option letter','No work','False equation','Extended false equation','Token limit','Worked, wrong outcome']
    table(headings,[[short(r['type']),r['n'],*[r[k] for k in cols]] for r in allc if r['source']=='all'],[125,58,66,74,67,55,78,97,65,91],8.8)
    paragraph('No number means no digit sequence and no recognized English number word anywhere. Spelled number means an ending containing an English numeric word and no digits. Option letter means an isolated A–E choice in the answer position. No work means no recognized numerical expression, fraction or narrated arithmetic step. Truncated means the engine stopped at the token limit. A false equation is an explicit numeric equality that failed arithmetic checking. The extended parser also handles bold markup, parentheses and some LaTeX. Worked, wrong outcome also includes modeling and answer-selection mistakes.')
    heading('Manual audit of arithmetic errors')
    table(['Type','Reviewed','Errors read manually','Caught by extended parser','False positives','Projected semantic errors in old corpus [95% interval]'],[[short(r['type']),r['n'],r['manually_wrong_arithmetic'],r['extended_found'],r['extended_false_positive'],f"{r['projected_count']:.0f} [{r['projected_interval'][0]:.0f}, {r['projected_interval'][1]:.0f}] / {r['old_corpus']:,}" if r['projected_count'] is not None else '—'] for r in audit],[140,70,100,115,90,240],9.0)
    nw=manual['no_work'];paragraph(f"The coding agent read ten randomly chosen old responses per type, with detector results withheld from the review packet. Visible-work detection agreed on {nw['True/True']+nw['False/False']}/60, and on {manual['B_no_work_agree']}/10 displayed B responses. The error projections use this small stratified sample and exact binomial intervals. False-equation counts are textual measurements; the projections address broader arithmetic errors including those expressed only in prose.")
    page('G  /  Complete review of the original greedy responses','The coding agent read every distinct response text among the 276 original RLVR1 G1/G2 test responses of these six types. Identical texts share a label. Counts include every occurrence, whether correct, incorrect, compliant or noncompliant.')
    manual_fields=['n','no_number','spelled','option_letter','no_work','wrong_arithmetic','truncated']
    table(['Type','Responses','No number','Spelled number','Option letter','No worked steps','Worked steps with wrong arithmetic','Token limit'],[[short(r['type']),*[r[k] for k in manual_fields]] for r in get('greedy-census.json')],[150,75,75,80,66,92,155,75])
    paragraph('A worked step applies a quantitative relationship to the problem. A wrong arithmetic label requires an identifiable calculation, algebra, comparison or units error. An incorrect answer obtained through a modeling mistake can have entirely correct arithmetic. An empty answer tag gives no number. A standalone “none” counts as verbal zero on a quantity question. The token-limit flag comes from the saved generation termination reason.')
    paragraph('This census used one reviewer without an independent second assessment. The following source breakdown uses automated text indicators across the larger eight-sample and clean-wording collections. The reported sample audit measures how often the arithmetic indicator missed an error.')
    page('G  /  Failure counts by response source','G1 and G2 are the saved greedy test responses. The matched G1 repeat used the neutral-control engine. GSM8K and ASDiv are the original eight-sample candidate gates. Clean rows use Stage 0d prompt wording. Distinct source rows for the same question are repeated measurements.')
    rows=[[short(r['type']),r['source'],r['n'],r['compliant_wrong'],r['no_number'],r['spelled'],r['option_letter'],r['no_work'],r['extended_arithmetic'],r['truncated']] for r in sorted(allc,key=lambda r:(r['type'],r['source'])) if r['source']!='all']
    table(['Type','Source','n','Compliant wrong','No number','Spelled','Letter','No work','Extended false equation','Token limit'],rows,[147,106,47,75,68,60,52,66,96,75],8.4)
def wording():
    page('H  /  Old and clean wording, side by side','Original constraints were attached to a task with its own answer convention. Clean prompts use the question, the common final-number request, and the text shown at right. Five random compliant-but-wrong responses per requested type follow in Appendix G.')
    table(['Constraint','Original instruction','Clean instruction'],[[short(r['type']),r['old'],r['new']] for r in get('wording.json')],[155,306,331],9.0)
def raw_examples():
    def append_example(r,i,prefix=()):
        annotation=f"{r['source']} · {r['id']} · sample {r['sample']} · gold {r['gold']}" if 'source' in r else f"{family(r['family'])} · {r['id']} · sample {r['sample']} · cap {r['cap']} words · gold {r['gold']}"
        h=Paragraph(text(f'{i}.  {annotation}'),ps('exh',9.4,'SansB',teal))
        q=Paragraph(text(r['question']),ps('ques',9.7,'SansB',navy))
        parts=[h,Spacer(1,3),q,Spacer(1,4)]
        bodylines=r['text'].replace('\t','    ').split('\n')
        for line in bodylines:
            parts.append(Paragraph(text(line) if line else ' ',ps('raw',9.3,'Mono',ink,12)))
        parts.append(Spacer(1,12))
        # Keep short examples together; a longer raw answer may break across a page.
        if len(r['text'])<950:story.append(KeepTogether([*prefix,*parts]))
        else:story.extend([KeepTogether([*prefix,*parts[:5]]),*parts[5:]])
    page('Appendix B  /  Ten random responses at the 100% cap','Uniform draw from all 12,000 capped samples at that level, seed 20261126. Sample indices are zero-based. The full original UTF-8 text is also embedded as a JSON attachment to preserve whitespace exactly.')
    for i,r in enumerate(get('B-examples.json'),1):append_example(r,i)
    rows=get('G-examples.json')
    for j,k in enumerate(dict.fromkeys(r['type'] for r in rows)):
        label='Appendix G  /  '+short(k)
        if j==0:
            page(label,'Five randomly selected responses per type satisfied the constraint and received an incorrect native answer score. The draw uses the original G1/G2 responses and eight-sample candidate archives, seed 20261126. Full responses include incomplete tags and truncated endings.')
        else:
            story.append(CondPageBreak(190))
        for i,r in enumerate([a for a in rows if a['type']==k],1):
            prefix=[Spacer(1,9),Paragraph(text(label),title),Spacer(1,9)] if j and i==1 else []
            append_example(r,i,prefix)
def decorate(c,doc):
    w,h=844,650
    c.setFillColor(teal);c.setFont('SansB',8.5);c.drawString(26,h-22,'TASTE RL   /   EXPERIMENT 1b   /   STAGE 0d')
    c.setStrokeColor(outline);c.line(26,25,w-26,25)
    c.setFillColor(ink);c.setFont('Sans',8);c.drawString(26,12,'TastyRL  ·  Local measurement report  ·  RTX 5090')
    c.drawRightString(w-26,12,str(doc.page))
def build():
    new_document();buf=io.BytesIO();doc=BaseDocTemplate(buf,pagesize=(844,650),title='Taste RL | Stage 0d',author='TastyRL experiment record')
    doc.addPageTemplates([PageTemplate(id='main',frames=[Frame(26,34,792,582,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=decorate)])
    doc.build(story)
    writer=PdfWriter();writer.append(PdfReader(buf))
    writer.add_metadata({'/Title':'Taste RL | Stage 0d | Constraint following and optimizer fidelity','/Author':'TastyRL'})
    for name in ('B-examples.json','G-examples.json','verification.json','admission.json','wording.json'):
        writer.add_attachment(name,(ROOT/name).read_bytes())
    with OUT.open('wb') as f:writer.write(f)
    print(OUT,len(PdfReader(OUT).pages),'pages')
if __name__=='__main__':build()
