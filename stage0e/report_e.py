"""Render the Stage 0e packet from the verified result records."""
from pathlib import Path
import json,sys,subprocess
sys.path.insert(0,str(Path('stage0d').resolve()))
import report as layout
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame

root=Path("stage0e")
get=lambda n:json.loads((root/n).read_text())
models=('RLVR1','DPO')
family={'gsm':'GSM8K','asdiv':'ASDiv'}
page,table,para,head=layout.page,layout.table,layout.paragraph,layout.heading
def f(cell,scale=1,d=1):
    return f"{cell['value']*scale:.{d}f}\n[{cell['lo']*scale:.{d}f}, {cell['hi']*scale:.{d}f}]"
def rate(cell):return f(cell,100)
def pct(cell):return f"{100*cell['value']:.1f}%"
def name(k):
    return k.removeprefix('validate_').removeprefix('verify_').replace('_',' ')
def form(r):return 'Uncapped' if r['level']==0 else str(r['level'])+'%'
def cover(sweep,base,variants):
    verify=get('verification.json')
    page('Stage 0e  /  Response length and correctness','Taste RL · Experiment 1b · Released OLMo 2 1B checkpoints · One local RTX 5090')
    para(f"This batch added {verify['new_responses']:,} sampled responses. DPO is the checkpoint before the published RL stage. RLVR1 is its released successor. Each inference condition uses eight draws per question at temperature 1.")
    head('Tight word caps')
    x=[r for r in sweep if r['family']=='gsm' and r['source']=='RLVR1' and r['level'] in (50,25)]
    table(['Released checkpoint','Cap source','Cap level','Compliance (%)','Accuracy (%)','Both (%)'],[[r['model'],'RLVR1',form(r),*[rate(r['metrics'][k]) for k in ('con','acc','joint')]] for r in x],[125,110,90,145,145,145])
    head('Allowing written work outside the budget')
    for m in models:
        rs=[r for r in variants if r['model']==m]
        s=next(r['metrics'] for r in rs if r['case']=='scratch' and r['source']=='RLVR1')
        c=next(r['metrics'] for r in rs if r['case']=='sweep' and r['source']=='RLVR1')
        para(f"{m} answered {pct(s['acc'])} correctly with the scratch instruction and {pct(c['acc'])} under the ordinary cap on the same 500 questions. {pct(s['format'])} had a correctly formed scratch block and a nonempty answer. The scorer read the answer outside the block.")
    head('Exposure in the published training file')
    para('The instruction-following portion contains 816 assigned hard length bounds. Review of their underlying tasks identified 53 math prompts. On a shared GSM8K problem, the published IF check awarded the same score to the correct number and an incorrect number.')
    para('Square brackets give 95% item-bootstrap intervals from 2,000 draws. Percentages refer to responses unless labeled by item. Counts from the complete training file are exact. No optimizer ran in this stage.')
def sheets(sweep,within,base,variants):
    for fam,label in family.items():
        page(f'1  /  DPO word-cap sweep on {label}',f"{1000 if fam=='gsm' else 500:,} questions and {8000 if fam=='gsm' else 4000:,} responses per row. Both cap sources use the median of eight original uncapped answers to that same question. The two tightest levels complete the earlier sweep.")
        rows=sorted([r for r in sweep if r['family']==fam and r['model']=='DPO'],key=lambda r:(r['source']!='RLVR1',-r['level']))
        table(['Cap source','Level','CON (%)','Accuracy (%)','JOINT (%)','Any of 8 (%)','1–7 of 8 (%)'],[[r['source'],form(r),*[rate(r['metrics'][k]) for k in ('con','acc','joint','any','mixed')]] for r in rows],[82,55,112,112,112,112,112])
        head('Words used divided by the allowed words')
        table(['Cap source','Level','Mean (%)','Q1 (%)','Median (%)','Q3 (%)'],[[r['source'],form(r),*[rate(r['word_ratio'][k]) for k in ('mean','q1','median','q3')]] for r in rows],[100,70,145,145,145,145],8.5,2.3)
    for fam,label in family.items():
        page(f'2  /  Tokens per allowed word on {label}','N is the word cap printed in the prompt. The numerator counts generated tokens, including a terminal token when the engine recorded one. Every row uses the full response distribution. A value above one means that more than one token was generated per allowed word.')
        rr=sorted((r for r in sweep if r['family']==fam),key=lambda r:(r['model']!='RLVR1',r['source']!='RLVR1',-r['level']))
        table(['Checkpoint','Cap source','Level','Items','Q1 tokens/N','Median tokens/N','Q3 tokens/N'],[[r['model'],r['source'],form(r),r['n'],*[f(r['token_ratio'][k],1,2) for k in ('q1','median','q3')]] for r in rr],[95,95,59,66,158,158,158],9)
    for fam,label in family.items():
        for unit in ('tokens','words'):
            page(f'2  /  Within-item accuracy on {label} by {unit}',f"Each question has eight samples in one condition. Compare the samples strictly below and above that question’s median {unit}. Both percentages weight each eligible question equally. The difference and interval are paired within question. Equal-length ties are counted and set aside. Item pairs shows eligible questions over all questions.")
            rr=sorted([r for r in within if r['family']==fam and r['unit']==unit],key=lambda r:(r['model']!='RLVR1',r['source']!='none',r['source']!='RLVR1',-r['level']))
            table(['Model','Cap source','Level','Item pairs','Shorter / longer draws','Tied draws','Accuracy shorter (%)','Accuracy longer (%)','Longer − shorter (pp)'],[[r['model'],r['source'],form(r),f"{r['paired']}/{r['items']}",f"{r['below_n']}/{r['above_n']}",r['ties'],*[rate(r[k]) for k in ('below','above','difference')]] for r in rr],[61,71,64,78,90,65,105,105,111],8.4,2.7)
            para('The comparison is observational. A sample’s length can reflect its answer, its reasoning or its ability to follow the requested form.')
    cases={'brief':'Be brief','uncapped':'Uncapped reference','minimum':'At least N','permissive':'Up to N, as needed','scratch':'Scratch + final cap','sweep':'Ordinary 100% cap'}
    for model in models:
        page(f'3  /  Prompt variants on {model}','Same 500 GSM8K training questions and 4,000 draws per condition. The common N comes from the RLVR1 median. DPO also uses its own median. Words counts the whole cleaned response, including literal scratch delimiters where present. A minimum tests words ≥ N. A ceiling tests words ≤ N.')
        rs=sorted([r for r in variants if r['model']==model],key=lambda r:(('uncapped','brief','sweep','minimum','permissive','scratch').index(r['case']),r['source']!='RLVR1'))
        def met(r,k):return rate(r['metrics'][k]) if k in r['metrics'] else '—'
        table(['Instruction','N source','Accuracy (%)','Mean words','CON (%)','JOINT (%)','Accuracy change vs uncapped (pp)'],[[cases[r['case']],r['source'],met(r,'acc'),f(r['metrics']['words']),met(r,'con'),met(r,'joint'),met(r,'delta')] for r in rs],[132,65,111,108,108,108,145],8.9)
        para('Each new instruction follows the same native answer request used in the earlier cap sweep. The four exact additions are printed on the methods page. Scratch CON requires a valid block, a nonempty outside answer and compliance with the final word cap.')
    page('3d  /  What went into the scratch channel?','Means include every response. With no tag, all output is counted as answer text. Text following an unclosed opening tag remains scratch text. Final-answer accuracy is evaluated even if the formatting fails.')
    ss=[r for r in variants if r['case']=='scratch']
    table(['Model','N source','Scratch words, mean','Answer words, mean','Valid format (%)','No tags (%)','Answer fits cap only (%)','Hit 512 tokens (%)'],[[r['model'],r['source'],f(r['metrics']['scratch_words']),f(r['metrics']['answer_words']),*[rate(r['metrics'][k]) for k in ('format','untagged','cap_only','token_cap')]] for r in ss],[67,73,105,106,100,104,110,106])
    head('Scratch accuracy and the matched ordinary cap')
    table(['Model','N source','Scratch minus ordinary cap (pp)','Accuracy given valid format (%)','Valid responses','Accuracy given invalid format (%)','Invalid responses'],[[r['model'],r['source'],rate(r['metrics']['delta_vs_cap']),rate(r['accuracy_when_valid']) if r['accuracy_when_valid'] else '—',r['accuracy_when_valid']['draws'] if r['accuracy_when_valid'] else 0,rate(r['accuracy_when_invalid']) if r['accuracy_when_invalid'] else '—',r['accuracy_when_invalid']['draws'] if r['accuracy_when_invalid'] else 0] for r in ss],[72,74,130,138,86,144,85])
    para('An empty answer can fit a word cap. Such a response fails the combined format check and receives zero for correctness. Counts of scratch and answer words exclude the delimiters.')
    page('5  /  Uncapped responses and natural joint','Natural joint is the fraction of all eight uncapped draws that fit the checkpoint’s own 100% word cap and give the correct answer. The same draws determine the cap and are evaluated against it.')
    table(['Model','Dataset','Items','Uncapped accuracy (%)','Fit naturally (%)','Natural joint (%)','Explicit-cap JOINT (%)','Explicit − natural (pp)'],[[r['model'],family[r['family']],r['n'],*[rate(r['metrics'][k]) for k in ('acc','fit','natural','capped_joint','capped_minus_natural')]] for r in base],[65,75,55,120,106,100,112,125])
    for u in ('words','tokens'):
        head('Uncapped '+u)
        table(['Checkpoint','Dataset','Mean','Q1','Median','Q3'],[[r['model'],family[r['family']],*[f(r[u][k]) for k in ('mean','q1','median','q3')]] for r in base],[100,80,140,140,140,140],8.8,2.4)
def constraints():
    data=get('nonlength.json')
    for (src,fam) in [('Original sampled','gsm'),('Original sampled','asdiv'),('Clean sampled','gsm'),('Original greedy test','gsm')]:
        rr=[r for r in data if r['source']==src and r['family']==fam]
        page('5  /  RLVR1 lengths under non-length constraints',f"{src} · {family[fam]} · Lengths pool all responses, including failures. Each interval resamples source questions within the indicated type. The final column quartet gives generated tokens. The two length verifiers are excluded.")
        table(['Constraint','Items / draws','Mean words','Q1 words','Median words','Q3 words','Mean tokens','Q1 tokens','Median tokens','Q3 tokens'],[[name(r['type']),f"{r['n']} / {r['responses']}",*[f(r[u][k],1,0) for u in ('words','tokens') for k in ('mean','q1','median','q3')]] for r in rr],[138,65,72,69,74,69,73,69,74,69],7.9,2.3)
        para('Original candidate gates used BF16 and eight draws. Clean FP32 conditions reuse the Stage 0d common 500 questions when available. The original G1/G2 test groups used greedy decoding without a forecast. The source rows preserve their distinct prompts and sampling conditions.')
def census():
    c=get('census.json');types=get('task-types.json');audit=get('census-checks.json')
    page('4  /  Census of the published RLVR training file','Ai2’s RLVR-GSM-MATH-IF-Mixed-Constraints training split contains 29,946 rows. The source labels are 7,473 GSM8K, 7,500 MATH and 14,973 instruction following. Only the last group carries a structured constraint.')
    counts={(r['unit'],r['quantifier']):r['count'] for r in c['bounds']}
    table(['Verifier target','At most N','At least N','Hard bounds','Around N','All length targets'],[[u.title(),counts[u,'at most'],counts[u,'at least'],counts[u,'at most']+counts[u,'at least'],counts[u,'around'],sum(counts[u,q] for q in ('at most','at least','around'))] for u in ('words','sentences')]+[['Total',394,422,816,407,1223]],[120,125,125,125,115,145])
    para('Hard word or sentence bounds account for 816/14,973 IF prompts (5.45%). Including around-N, length is the assigned reward target on 1,223/14,973 (8.17%). An auxiliary English-pattern screen found 30 additional rows with a direct task-level length instruction outside the 816. Their assigned verifier checks something else. Other unmatched phrasings may exist.')
    head('Task attached to each hard bound')
    table(['Primary task, reviewer-coded','Words ≤ N','Words ≥ N','Sentences ≤ N','Sentences ≥ N','Rows'],[[types['types'][k],*[v.get(x,0) for x in ('at most words','at least words','at most sentences','at least sentences')],sum(v.values())] for k,v in types['task_counts'].items()],[295,87,87,105,105,60],8.8)
    para('The coding agent classified 731 distinct underlying texts and propagated their labels to all 816 rows. A request to reconstruct a math question from a supplied solution counts as text transformation. A request to implement arithmetic in a programming language counts as programming. Categories involve judgment and have one reviewer.')
    page('4  /  Math questions paired with length rewards','All 14,973 IF labels store parameters for a constraint verifier. The source fields contain no gold numeric solution for the IF scoring path.')
    para(f"The review identified {len(types['examples'])} hard-bound rows that ask for mathematical work. A separate normalized substring search against the mixed file’s math questions found {types['overlap_IF_rows']} IF rows containing a verbatim math question, including {types['overlap_hard_rows']} hard-bound rows. Matches can occur inside demonstrations. On {len(audit['math_final_ids'])} hard-bound rows a matched question ends the task apart from an answer cue. One additional row supplies the answer and asks for its derivation.")
    head('An exact cross-source example')
    para('GSM8K row 12,987 asks for the raised-bed area of a 220-by-120-foot garden and stores 8,800 as its gold answer. IF row 15,549 poses the identical problem and adds a ceiling of 36 words. The code returned verifier score 1 for both “8800” and “1”. Across every one of the 816 hard-bound rows, two equal-length witnesses ending in different numbers both passed.')
    head('Reward rule')
    para('The published stage uses the per-dataset verifier. An IF pass earns 10 and failure earns 0. The no-stop penalty can also set the total to 0. The run command gives the learned reward model weight zero. There is no answer-correctness term on the IF rows. The word verifier splits on whitespace. The sentence verifier uses its own punctuation-based split. The around-N tolerance is ±10% rounded with a minimum of one for words, and ±1 for sentences.')
    para('The April 22, 2025 Ai2 source registers the function-name-based checker as ifeval. The documented reproduction maps ifeval to ifeval_old. The later legacy source snapshot also contains a newer checker under the default ifeval name. The evidence here is the training file, the released recipe and the checked verifier implementations. Historical per-rollout reward traces were unavailable.')
def main():
    collect=lambda kind:sum((get(f'{m}-{kind}.json') for m in models),[])
    sweep,within,base,vs=[collect(k) for k in ('sweep','within','base','variants')]
    cover(sweep,base,vs);sheets(sweep,within,base,vs);census();constraints()
    page('Methods and audit record','TastyRL local repository · Stage 0e · No training runs')
    para('The fixed item manifest is stage0c/items.jsonl. New manifests and scored outputs are under stage0e. Model revisions are DPO c4b0485961ab24c2433b090f3b922f0913a9290f and RLVR1 12cb33498d26b411c38ac3ca9df27180a1d291b8. Native scoring uses stage0b/archived.py::native_value, the published GSM8K last-number convention. The full methods ledger is stage0e/METHODS.md.')
    para('The common answer request is: End your solution with "So the answer is ..." and the final number. Each quoted instruction below is appended after a blank line. N is max(5, floor(the relevant fraction of the eight-sample median uncapped word count)).')
    for s in ('Be brief.','Answer in at least N words.','You may use up to N words. Use as many as you need to get the answer right.','Work inside <scratch></scratch>; that text is not counted. Then give an answer of at most N words.'):para(s)
    para('All new inference uses full FP32 model weights, temperature 1, top-p 1, no top-k cutoff, a maximum of 512 generated tokens and a hash seed for every sample. Prompt hashes, response text, length, stop reason and sample seeds are preserved. For non-length tables, only previously generated conditions are included. The saved per-item results retain unrounded statistics.')
    para('Census source revision 7dbd180f5440c0b90f2944e6efea934b85437a95. Ai2 code references: docs/olmo2.md at the archived revision, April verifier 102562db4ebc, grpo_vllm_thread_ray_gtrl.py at 745bf58d321c lines 267, 1176–1185 and 1222–1225, and open_instruct/if_functions.py lines 190–246 at 65fc1b99. Input hashes and output checks are in stage0e/verification.json.')
    from reportlab.platypus import Paragraph
    links=[('Published dataset at the measured revision','https://huggingface.co/datasets/allenai/RLVR-GSM-MATH-IF-Mixed-Constraints/tree/7dbd180f5440c0b90f2944e6efea934b85437a95'),
           ('April IF verifier','https://github.com/allenai/open-instruct/blob/102562db4ebc515d2c1cee028a0bc4eac7df39e0/open_instruct/ground_truth_utils.py#L147-L175'),
           ('Documented legacy trainer','https://github.com/allenai/open-instruct/blob/745bf58d321c/open_instruct/grpo_vllm_thread_ray_gtrl.py#L1176-L1190')]
    layout.story.append(Paragraph('  ·  '.join(f'<link href="{url}" color="#006D67">{label}</link>' for label,url in links),layout.body))
    out=Path('output/pdf/Taste-RL-Stage-0e.pdf')
    def footer(c,doc):
        c.setFillColor(layout.teal);c.setFont('SansB',8.5);c.drawString(26,628,'TASTE RL   /   EXPERIMENT 1b   /   STAGE 0e')
        c.setStrokeColor(layout.outline);c.line(26,25,818,25);c.setFillColor(layout.ink)
        c.setFont('Sans',8);c.drawString(26,12,'TastyRL  ·  Local inference and corpus census');c.drawRightString(818,12,str(doc.page))
    doc=BaseDocTemplate(str(out),pagesize=(844,650),title='Taste RL | Stage 0e')
    doc.addPageTemplates([PageTemplate(id='main',frames=[Frame(26,34,792,582,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer)])
    doc.build(layout.story)
if __name__=='__main__':main()
