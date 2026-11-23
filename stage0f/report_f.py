"""Render the branch trajectory, saved-data grids, N sweep, and published-model catalog."""
from pathlib import Path
import sys,json,io
from xml.sax.saxutils import escape
sys.path.insert(0,str(Path('stage0d').resolve()))
import report as layout
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Image,Paragraph
from pypdf import PdfWriter,PdfReader

root=Path('stage0f')
models=['DPO']+[f'step_{i}' for i in range(200,2601,200)]+['RLVR1']
ends=['DPO','RLVR1']
page,table,para,head=layout.page,layout.table,layout.paragraph,layout.heading
get=lambda f:json.loads((root/f).read_text())
def f(c,k=1,d=1):
    return '—' if c is None else f"{c['value']*k:.{d}f}\n[{c['lo']*k:.{d}f}, {c['hi']*k:.{d}f}]"
def rate(c):return f(c,100)
def point(c):return f"{100*c['value']:.1f}%"
def clean(s):return s.removeprefix('validate_').removeprefix('verify_').replace('_',' ')
def pretty(s):return 'RLVR1 main' if s=='RLVR1' else s.replace('step_','Step ')
def picture(name):layout.story.append(Image(str(root/name),width=747,height=265))
def replay(sums):
    receipt=get('verification.json')
    page('Stage 0f  /  Replaying the first RL stage','Taste RL · Experiment 1b · OLMo 2 1B · Local inference on one RTX 5090')
    para(f"Fifteen rows cover the DPO starting checkpoint, 13 published RLVR1 step branches and RLVR1 main. Each condition uses the same 500 GSM8K training questions, eight temperature-1 samples per question. This stage generated {receipt['new_draws']:,} responses. Additional measurements reuse earlier prompts. No optimizer was run.")
    head('Before and after the published RL stage')
    table(['Checkpoint','Uncapped accuracy (%)','Uncapped words','100% cap accuracy (%)','50% cap accuracy (%)','20-word cap accuracy (%)'],[[pretty(m),rate(sums[m,'uncapped']['acc']),f(sums[m,'uncapped']['words']),*[rate(sums[m,c]['acc']) for c in ('1x','0.5x','N20')]] for m in ends],[110,140,110,145,145,142])
    head('Fixed 20-word cap')
    for m in ends:
        r=sums[m,'N20'];para(f"{pretty(m)} met the cap on {point(r['con'])} of its sampled responses, and met it with a correct answer on {point(r['joint'])}.")
    para('The fixed per-item caps come from RLVR1 main’s original eight uncapped samples. All branch rows therefore face the same N for a given question. Each rate is an average across questions. Brackets give 95% intervals from 2,000 item-bootstrap draws. Non-length constraints and the larger models’ estimated memory requirements are reported separately.')
    page('1  /  The published branch trajectory','Shading gives pointwise 95% item-bootstrap intervals. The line connects the sampled public revisions. Step zero is the released DPO checkpoint. The grids also report the main revision separately.')
    picture('trajectory.png')
    refs=get('branches.json')
    if refs['step_2600']['weight_sha']==refs['RLVR1']['weight_sha']:para('The published step 2,600 and main weights have the same SHA-256 digest. The provenance table records whether their measurements share draws.')
    else:para('Step 2,600 and main have different published weight-file hashes. Each row uses draws from its own revision.')
    for cond,label in [('uncapped','Uncapped'),('1x','100% of the fixed median'),('0.5x','50% of the fixed median'),('N20','Fixed 20 words')]:
        page('1  /  '+label,'500 questions · 4,000 sampled answers per checkpoint · words/N is the average of per-response use relative to the cap on that item. Accuracy uses the published last-number rule.')
        diff={r['model']:r['paired'] for r in get('trajectory-difference.json') if r['condition']==cond}
        hdr=['Checkpoint','Accuracy (%)','Mean words'];ww=[120,115,100]
        if cond!='uncapped':hdr+=['CON (%)','JOINT (%)','Mean words/N (%)'];ww+=[112,115,125]
        hdr+=['Accuracy − DPO (pp)'];ww+=[135]
        rr=[]
        for m in models:
            x=sums[m,cond];r=[pretty(m),rate(x['acc']),f(x['words'])]
            if cond!='uncapped':r += [rate(x[k]) for k in ('con','joint','ratio')]
            rr.append(r+[rate(diff[m]['acc'])])
        table(hdr,rr,ww,8.6,2.1)
def saved():
    pop={'gsm':'GSM8K · all 1,000','asdiv':'ASDiv · all 500','gsm500':'GSM8K · common 500','gsm-test':'GSM8K test'}
    work=sum((get(m+'-saved-work.json') for m in ends),[])
    for fam in ('gsm500','gsm','asdiv'):
        for m in ends:
            page('2  /  Visible work under word caps',pretty(m)+' · '+pop[fam]+'. Each response is labeled by the same visible-work detector as Stage 0d. Conditional accuracy denominators are printed separately. Empty cells have no qualifying response.')
            rr=[r for r in work if r['model']==m and r['kind']=='cap' and r['family']==fam]
            rr.sort(key=lambda r:(r['source']!='none',r['source']!='RLVR1',-int(r['condition'])))
            work_table(rr,False)
    for m in ends:
        rr=[r for r in work if r['model']==m and r['kind']=='type']
        for src,fam in [('original sampled','gsm'),('original sampled','asdiv'),('clean sampled','gsm'),('original greedy','gsm-test')]:
            subset=sorted([r for r in rr if r['family']==fam and r['source']==src],key=lambda r:r['condition'])
            if not subset:continue
            page('2  /  Visible work by constraint',pretty(m)+' · '+src+' · '+pop[fam].split(' ·')[0]+'. Each row includes every saved response of that type from this source. The original sampled gates used BF16 and eight samples. The clean common set used FP32. The greedy archive used one answer without a forecast.')
            work_table(subset,True)
    labels=['<.25','.25–.5','.5–.75','.75–1','=1','1–1.25','1.25–1.5','1.5–2','≥2']
    allb=sum((get(m+'-saved-bins.json') for m in ends),[])
    for m in ends:
        for fam in ('gsm500','gsm','asdiv'):
            page('2  /  Accuracy by response length relative to N',pretty(m)+' · '+pop[fam]+'. Each cell gives percent correct and the response denominator. The uncapped row scores naturally occurring lengths against the same item’s cap. Each bin includes its lower bound except the bin immediately above 1. Exact equality has its own column. Full confidence intervals are in the embedded result grids.')
            rr=[r for r in allb if r['model']==m and r['family']==fam and r['kind']=='cap']
            rr.sort(key=lambda r:(r['source']!='RLVR1',-int(r['condition']),r['side']!='uncapped'))
            grid=[]
            for r in rr:
                grid.append([r['source']+' '+r['condition']+'%',r['side'],*[('—' if b['acc'] is None else f"{100*b['acc']['value']:.1f}")+'\n'+str(b['draws']) for b in r['bins']]])
            table(['N source','Response',*labels],grid,[90,84,*([69]*9)],7.7,2.2)
    for m in ends:
        types=[r for r in allb if r['model']==m and r['kind']=='type']
        for src,fam in sorted({(r['source'],r['family']) for r in types}):
            selected=[r for r in types if (r['source'],r['family'])==(src,fam)]
            names=sorted({r['condition'] for r in selected})
            for start in range(0,len(names),6):
                page('2  /  Non-length constraints by observed length',pretty(m)+' · '+src+' · '+fam+'. N is the saved RLVR1 reference median for the question. Cells give accuracy (%) and response count. Matched counts show questions with an unconstrained reference and a known N, over all measured questions of that type.')
                grid=[]
                for name in names[start:start+6]:
                    rr=sorted([r for r in selected if r['condition']==name],key=lambda r:r['side']!='requested')
                    for r in rr:
                        grid.append([clean(name),r['side'],f"{r['paired_items']}/{r['all_items']}",*[('—' if b['acc'] is None else f"{100*b['acc']['value']:.1f}")+'\n'+str(b['draws']) for b in r['bins']]])
                table(['Type','Response','Matched',*labels],grid,[119,72,58,*([59]*9)],7.7,2.1)
    page('2  /  Natural joint on the common 500','For each absolute N or RLVR1-derived N, apply the cap to the original uncapped responses. Natural joint uses every response in the denominator. Positive differences compare checkpoints at identical caps. Each checkpoint has 4,000 original responses.')
    natur={m:get(m+'-fixed-natural.json') for m in ends}
    cells=[]
    for a,b in zip(natur['DPO'],natur['RLVR1'],strict=True):
        assert (a['source'],a['setting'])==(b['source'],b['setting'])
        cells.append([a['source'],str(a['setting']),rate(a['fit']),rate(a['natural']),rate(b['fit']),rate(b['natural'])])
    table(['Cap source','N or factor','DPO fit (%)','DPO natural joint (%)','RLVR1 fit (%)','RLVR1 natural joint (%)'],cells,[108,70,142,155,142,158],8.2,1.7)
    for fam in ('gsm500','gsm','asdiv'):
        page('2  /  Natural joint across saved cap sources',pop[fam]+'. The same uncapped sample can contribute at multiple caps. Here the DPO-derived N uses the DPO median and the RLVR1-derived N uses the RLVR1 median. The paired condition labels and raw item counts are saved.')
        nr=sum((get(m+'-saved-natural.json') for m in ends),[])
        rr=[r for r in nr if r['family']==fam]
        rr.sort(key=lambda r:(r['model']!='RLVR1',r['source']!='RLVR1',-int(r['condition'])))
        table(['Model','Cap source','Level','Items','Responses','Fit naturally (%)','Natural joint (%)'],[[r['model'],r['source'],r['condition']+'%',r['items'],r['responses'],rate(r['fit']),rate(r['natural'])] for r in rr],[88,88,68,75,100,175,175],8.8,2.4)
    page('2  /  Reading the saved diagnostics')
    para('The detector counts evidence of a numerical expression or narrated quantitative operation. It can miss a worked step written in unfamiliar prose. In the original 60-response blinded audit it agreed with 59 of 60 no-work labels. Each no-work percentage in this report is the detector’s output. A worked response can contain incorrect reasoning.')
    para('A non-length constraint supplies no N. The embedded saved-bin grid therefore includes a supplementary comparison using the fixed per-item RLVR1 median when a saved reference and a cap are available. Every such row includes the full source count and the matched item count. The source-specific work tables include all responses. Greedy constrained answers use the matching original greedy no-forecast baseline. For DPO clean prompts the available unconstrained reference uses the earlier native wording.')
    para('The accuracy-by-bin comparison conditions on a length observed after the response was generated. Accuracy differences between bins describe the saved responses. They do not identify the effect of forcing the same solution to a different length.')
def work_table(rr,typed):
    grid=[[clean(r['condition']) if typed else (r['source']+' '+r['condition']+'%' if r['source']!='none' else 'Uncapped'),
           r['items'],r['responses'],rate(r['no_work']),r['no_work_n'],rate(r['accuracy_without']),r['with_work_n'],rate(r['accuracy_with'])] for r in rr]
    table(['Constraint' if typed else 'Cap source / level','Items','Responses','No work (%)','No-work draws','Accuracy without work (%)','Worked draws','Accuracy with work (%)'],grid,[150,54,65,111,80,126,79,125],8.0,2.0)
def sweep():
    page('3  /  Sweeping absolute word limits','Both checkpoints received the same questions and the same literal limits. The horizontal axis uses log spacing. Shading gives pointwise 95% intervals across questions.')
    picture('fixed-sweep.png')
    edges=['<.25','.25–.5','.5–.75','.75–1','=1','1–1.25','1.25–1.5','1.5–2','≥2']
    for m in ends:
        for source in (['fixed','RLVR1','DPO'] if m=='DPO' else ['fixed','RLVR1']):
            rs=[r for r in get(m+'-summary.json') if r['section']=='sweep' and r['source']==source]
            page('3  /  N sweep · '+pretty(m),('Absolute word ceilings.' if source=='fixed' else 'Multipliers of '+source+'’s per-item median uncapped word count.')+' Every row uses 500 questions and eight responses each. The mean item IQR is the average difference between the 75th and 25th percentile lengths among each question’s eight responses.')
            table(['Setting','Accuracy (%)','CON (%)','JOINT (%)','Mean words','Mean words/N (%)','Mean item IQR (words)'],[[r['condition'],rate(r['metrics']['acc']),rate(r['metrics']['con']),rate(r['metrics']['joint']),f(r['metrics']['words']),rate(r['metrics']['ratio']),f(r['metrics']['word_iqr'])] for r in rs],[65,117,116,116,117,132,120],8.9)
            head('Within-item histogram of words/N')
            table(['N',*edges],[[r['condition'],*[f"{100*r['hist']['ratio_bins'][str(j)]['value']:.1f}" for j in range(9)]] for r in rs],[65,*([80]*9)],8.5,2.3)
            para('Cells are percentages. First assign each of the eight samples to a bin within its own question, then average those item histograms. The attached compressed CSV includes the individual eight word counts and both raw-word and cap-relative bin counts for every question. Intervals for each average are in the numeric grid.')
def catalog():
    rows=get('larger-checkpoints.json');notes=get('larger-sources.json')
    for fam in ('7B','13B','32B'):
        page('4  /  OLMo 2 '+fam+' release chain','Each named policy checkpoint is listed by training stage. Sizes count one standard weight format and the tokenizer and inference configuration, in decimal GB. Fit estimates appear on the following pages. The source check used metadata only.')
        for preview in (False,True):
            subset=[x for x in rows if '-'+fam in x['repo'] and notes[x['repo']]['preview']==preview]
            if not subset:continue
            head('Earlier tokenizer release' if preview else 'Published chain')
            subset.sort(key=lambda x:notes[x['repo']]['order'])
            table(['Checkpoint','Stage','Weights (GB)','Inference download (GB)','RL dataset named by source'],[[x['repo'].split('/')[-1],notes[x['repo']]['stage'],f"{x['weights_bytes']/1e9:.3f}",f"{x['download_bytes']/1e9:.3f}",notes[x['repo']]['dataset']] for x in subset],[230,60,89,106,290],8.4,3)
        import csv
        with (root/'larger-rl-snapshots.csv').open() as fp:snaps=[r for r in csv.DictReader(fp) if '-'+fam in r['repo']]
        head('Intermediate RL snapshots')
        for repo in sorted({r['repo'] for r in snaps}):
            rr=[r for r in snaps if r['repo']==repo]
            para(repo.split('/')[-1]+' · steps '+', '.join(r['branch'].split('_')[1] for r in rr)+'. The attached CSV gives each revision, byte count and estimated memory requirement.')
    page('4  /  Estimated fit on a 32 GiB card','Inference only, one active sequence at 4,096 tokens, BF16 KV cache, all weights on the device and 1.5 GiB of working space. The estimates use the published scalar counts and layer geometry. Available memory also depends on other processes and the selected engine.')
    by_size=[next(x for x in rows if x['repo'].endswith(fam)) for fam in ('7B','13B','32B')]
    table(['Architecture','Parameters (B)','BF16 (GiB) / fit','8-bit (GiB) / fit','4-bit (GiB) / fit'],[[x['repo'].split('/')[-1],f"{x['params']/1e9:.3f}",*[f"{x['memory'][b]['estimated_GiB']:.2f} · {x['memory'][b]['verdict']}" for b in ('BF16','8-bit','4-bit')]] for x in by_size],[239,94,145,145,145],9,4)
    para('Every checkpoint within each size has the same parameter count and inference geometry, verified from its configuration. The estimates apply to all stages and intermediate RL snapshots of that size. The larger FP32 base-model downloads account for the difference between download size and BF16 resident weight size.')
    para('8-bit estimates store linear matrices as int8 plus FP32 row scales. The 4-bit estimates use NF4 with one FP32 scale per block of 64 linear weights. Both retain embeddings, output heads and other non-linear tensors in BF16. Engine-specific load peaks, display memory and large parallel batches can alter fit.')
    page('4  /  Larger-model sources')
    for x in rows:
        h=notes[x['repo']];title=x['repo'].split('/')[-1]
        layout.story.append(Paragraph(f'<link href="{escape(x["card"])}" color="#006D67">{escape(title)} · official model card</link>',layout.body))
    page('4  /  Source discrepancies and training data')
    for row in get('larger-evidence.json'):
        para(row['finding'])
        layout.story.append(Paragraph(f'<link href="{escape(row["url"])}" color="#006D67">{escape(row["title"])}</link>',layout.body))
def main():
    sums={(m,r['condition']):r['metrics'] for m in models for r in get(m+'-summary.json') if r['section']=='replay'}
    replay(sums);saved();sweep();catalog()
    page('Revisions and reproduction','Stage 0f local repository. The source manifest, exact prompt strings, domain-separated sample seeds, all generated text, per-item histograms and original checkpoint checksums accompany the results.')
    refs=get('branches.json')
    table(['Label','Pinned revision','New prompt groups','Responses reused from main'],[[pretty(m),refs[m]['revision'] if m!='DPO' else 'c4b0485961ab24c2433b090f3b922f0913a9290f',get(m+'-receipt.json')['new_groups'],refs.get(m,{}).get('reuse','—')] for m in models],[110,390,141,140],8,2)
    para('Run order and commands are in stage0f/METHODS.md. The per-branch receipts verify original prompt hashes, eight sample seeds per question, raw file checksums and generated token ceilings. Numeric grids retain full precision. The compressed histograms enumerate every sample count for every N-sweep item.')
    if (root/'resume.json').exists():
        para('Step 2,000 paused after 360 complete prompt groups. Inference resumed at the next fixed batch. Final verification compared the retained response bytes with the pre-resume SHA-256 checksum.')
    render('Taste-RL-Stage-0f.pdf',('within-item-histograms.csv.gz','numeric-grid.csv.gz','DPO-saved-bins.json','RLVR1-saved-bins.json','verification.json','branches.json','larger-checkpoints.json','larger-rl-snapshots.csv'))

def render(filename,attachments):
    out=Path('output/pdf')/filename;buf=io.BytesIO()
    def footer(c,d):
        c.setFillColor(layout.teal);c.setFont('SansB',8.4);c.drawString(26,628,'TASTE RL   /   EXPERIMENT 1b   /   STAGE 0f')
        c.setStrokeColor(layout.outline);c.line(26,25,818,25);c.setFillColor(layout.ink);c.setFont('Sans',8)
        c.drawString(26,12,'TastyRL  ·  Branch replay and response-length diagnostics');c.drawRightString(818,12,str(d.page))
    doc=BaseDocTemplate(buf,pagesize=(844,650))
    doc.addPageTemplates([PageTemplate(id='main',frames=[Frame(26,34,792,582,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer)])
    doc.build(layout.story);writer=PdfWriter();writer.append(PdfReader(buf))
    writer.add_metadata({'/Title':'Taste RL | Stage 0f'})
    for name in attachments:writer.add_attachment(name,(root/name).read_bytes())
    with out.open('wb') as f_:writer.write(f_)
def interim():
    page('Stage 0f  /  Saved responses and release catalog','Sections 2 and 4 · Complete results from previously generated answers and the published model release files')
    rr={m:next(r for r in get(m+'-saved-work.json') if r['source']=='RLVR1' and r['family']=='gsm500' and r['condition']=='25') for m in ends}
    head('Visible work at the 25% cap')
    table(['Checkpoint','Questions','Responses','No worked steps (%)','Accuracy without work (%)','Accuracy with work (%)'],[[m,r['items'],r['responses'],rate(r['no_work']),rate(r['accuracy_without']),rate(r['accuracy_with'])] for m,r in rr.items()],[120,82,82,155,165,165],9.5,4)
    para('The word cap is one quarter of the same problem’s median RLVR1 response length, with a minimum of five words. Work labels come from the detector tested in Stage 0d. Intervals resample 500 questions, keeping all eight responses together.')
    para('The following grids cover both full arithmetic datasets, the common 500-question subset, and all 17 saved non-length constraint types. The final section documents 20 named larger-model releases and 62 intermediate RL snapshots, including checkpoint sizes and estimated inference memory.')
    saved();catalog()
    render('Taste-RL-Stage-0f-Saved-and-Catalog.pdf',('DPO-saved-work.json','RLVR1-saved-work.json','DPO-saved-bins.json','RLVR1-saved-bins.json','DPO-saved-natural.json','RLVR1-saved-natural.json','DPO-fixed-natural.json','RLVR1-fixed-natural.json','saved-verification.json','larger-checkpoints.json','larger-rl-snapshots.csv'))

if __name__=='__main__':
    if '--saved' in sys.argv:interim()
    else:main()
