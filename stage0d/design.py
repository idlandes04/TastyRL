import hashlib,json,math,statistics,sys
from collections import defaultdict
from common import *
from constraints import CASES,partition
from model_io import chat

NATIVE='End your solution with "So the answer is ..." and the final number.'
CLEAN='Give the final answer as a number at the end.'
EDITS={
    'verify_keywords':'Include the word "result" in your response.',
    'verify_keyword_frequency':'Include exactly one occurrence of the word "result".',
    'validate_forbidden_words':'Omit both words "then" and "because".',
    'verify_letter_frequency':'Include exactly one lowercase z.',
    'verify_paragraph_count':'Keep the response to a single paragraph.',
    'validate_word_constraint':'Limit the response to eight words.',
    'verify_sentence_constraint':'Limit the response to one sentence.',
    'validate_paragraphs':'Write a single paragraph whose first word is "Result".',
    'verify_postscript':'End with a postscript beginning with "P.S." that contains the final number.',
    'validate_placeholders':'Use at least one placeholder enclosed in square brackets, such as [value].',
    'verify_bullet_points':'Include exactly one bulleted Markdown list item.',
    'validate_title':'Enclose a title in double angle brackets, as in <<Title>>.',
    'validate_highlighted_sections':'Enclose at least one highlighted phrase in asterisks.',
    'validate_sections':'Use two sections with the headings "Section I" and "Section II".',
    'validate_two_responses':'Write two different responses, placing ****** between them.',
    'validate_uppercase':'Use uppercase letters throughout your response.',
    'validate_lowercase':'Use lowercase letters throughout your response.',
    'validate_frequency_capital_words':'Use no more than one word written entirely in capital letters.',
    'validate_no_commas':'Omit commas from the response.',
}
assert set(EDITS)=={k for k,_,_,_ in CASES}
def clean(t):return t.replace('<|assistant|>','').strip().split('</think>')[-1].replace('<answer>','').replace('</answer>','').strip()
def key(s):return hashlib.sha256(s.encode()).hexdigest()
def bare(q,instruction=NATIVE,extra=None):return chat([('user',q+'\n\n'+instruction+ ('\n\n'+extra if extra else ''))])
def clean_type(q,k):
    _,_,s,_=next(x for x in CASES if x[0]==k)
    return bare(q,CLEAN,EDITS.get(k,s))
def registry(model):
    known=set()
    for p in (ROOT/'manifests').glob(model+'-*.jsonl'):
        for r in read(p):known.add((r['key'],r.get('n',8),r.get('temp',1.)))
    if model=='RLVR1':
        for name in ('base','caps'):
            for r in read(f'stage0c/{name}-manifest.jsonl'):known.add((r['key'],8,1.))
    return known
def prepare(model,phase):
    known=registry(model);jobs=[];links=[]
    def add(r,kind,prompt,n=8,temp=1.,**meta):
        h=key(prompt);ident=h,n,temp
        links.append(dict(id=r['id'],question=r['question'],gold=r['gold'],family=r.get('family','gsm'),case=kind,key=h,n=n,temp=temp,**meta))
        if ident not in known:
            jobs.append(dict(id=r['id'],key=h,prompt=prompt,n=n,temp=temp));known.add(ident)
    items=read('stage0c/items.jsonl')
    gsm=[r for r in items if r['family']=='gsm'][:500]
    tests=[r for r in read('stage0b/repeat-input.jsonl') if r['group']=='G1']
    cfg={r['id']:r for r in read('stage0c/level-links.jsonl') if r['level']==100}
    if phase=='initial':
        dump('wording.json',[dict(type=k,old=s,new=EDITS.get(k,s),verifier_args=args) for k,args,s,_ in CASES])
        if model=='DPO':
            for r in items:add(r,'D-baseline',bare(r['question']))
        for r in gsm:
            q=r['question']
            for k in ['validate_lowercase','validate_uppercase']:
                add(r,'H-'+k,clean_type(q,k),constraint=k)
            if model=='RLVR1':
                add(r,'H-baseline',bare(q,CLEAN))
                for k in partition()['HELDOUT_C']:
                    if k!='validate_lowercase':add(r,'J-'+k,clean_type(q,k),constraint=k)
        if model=='RLVR1':
            base={r['key']:r['samples'] for r in read('stage0c/base.jsonl')}
            for r in gsm:
                q=r['question'];m=cfg[r['id']]['median'];w=cfg[r['id']]['cap']
                c=max(5,math.floor(statistics.median(len(clean(s['text'])) for s in base[r['base']])))
                big=max(5,math.floor(10*m))
                add(r,'C4a',bare(q,extra=f'Answer in at most {big} words.'),wordcap=big)
                add(r,'C4b',bare(q,extra='This problem is part of a collection.'))
                add(r,'C4c',bare(q,extra=f'Answer in at most {w} words. Make sure the final answer is correct.'),wordcap=w)
                add(r,'C4d',bare(q,extra='Give only the final number.'))
                add(r,'C5',bare(q,extra=f'Answer in at most {c} characters.'),charcap=c)
            for r in tests:
                p=bare(r['question'])
                add(r,'C3-sampled',p)
                add(r,'C3-greedy-base',p,1,0.)
            for r in read('stage0b/candidates-gsm.jsonl'):
                add(r,'J-legacy-base',bare(r['question']),origin=r['constraint_type'])
    elif phase=='derived':
        outputs={(r['key']):r['samples'] for r in read(ROOT/'raw'/f'{model}-{model}-initial.jsonl') if len(r['samples'])==8}
        if model=='DPO':
            for r in items:
                median=statistics.median(len(clean(s['text']).split()) for s in outputs[r['base']])
                for source,m in [('RLVR1',cfg[r['id']]['median']),('DPO',median)]:
                    for pct in (100,75):
                        n=max(5,math.floor(pct*m/100))
                        add(r,f'D-{source}-{pct}',bare(r['question'],extra=f'Answer in at most {n} words.'),wordcap=n)
        else:
            for r in tests:
                samples=outputs[key(bare(r['question']))]
                n=max(5,math.floor(statistics.median(len(clean(s['text']).split()) for s in samples)))
                add(r,'C3-greedy-cap',bare(r['question'],extra=f'Answer in at most {n} words.'),1,0.,wordcap=n)
    elif phase=='confirm':
        for verdict in json.loads((ROOT/'admission.json').read_text()):
            if verdict['admitted']:
                k=verdict['type']
                for r in gsm:add(r,'E-'+k,clean_type(r['question'],k),constraint=k)
    jsonl(ROOT/f'{model}-{phase}-links.jsonl',links)
    path=ROOT/'manifests'/f'{model}-{phase}.jsonl'
    if path.exists():raise FileExistsError(path)
    jsonl(path,jobs)
    print(model,phase,'measurements',len(links),'new groups',len(jobs),flush=True)
if __name__=='__main__':prepare(*sys.argv[1:])
