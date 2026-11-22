"""Attach stage-specific data provenance from official cards and the primary paper."""
from pathlib import Path
import json
root=Path('stage0f')
rows=json.loads((root/'larger-checkpoints.json').read_text())
notes={}
for r in rows:
    repo=r['repo'];s=repo.lower();preview='preview' in s;before=s.split('-preview')[0]
    if before.endswith('-sft'):
        stage='SFT';n=1;dataset='— (supervised examples)'
    elif before.endswith('-dpo'):
        stage='DPO';n=2;dataset='— (preference pairs)'
    elif '-instruct' not in s:
        stage='Base';n=0;dataset='— (pretraining and midtraining)'
    elif '13b' in s and not preview:
        if s.endswith('rlvr1'):stage='RLVR 1';n=3;dataset='GSM8K + MATH + instruction constraints'
        elif s.endswith('rlvr2'):stage='RLVR 2';n=4;dataset='RLVR-GSM (GSM8K)'
        else:stage='RLVR 3';n=5;dataset='RLVR-MATH in paper and card metadata. Card prose links RLVR-GSM.'
    elif '32b' in s:
        stage='RLVR';n=3;dataset='RLVR-GSM-MATH-IF-Mixed-Constraints'
    elif preview:
        stage='RLVR';n=3;dataset='RLVR-GSM-MATH-IF-Mixed-Constraints (card)' if '13b' in s else 'RLVR-GSM (card)'
    else:
        stage='RLVR';n=3;dataset='Card names RLVR-GSM. Paper describes GSM8K + MATH + instruction constraints.'
    notes[repo]=dict(stage=stage,order=n,preview=preview,dataset=dataset)
(root/'larger-sources.json').write_text(json.dumps(notes,indent=2)+'\n')
paper='https://arxiv.org/html/2501.00656v3'
evidence=[
dict(finding='Ai2 describes three successive 13B RLVR stages. Figure 13 assigns the initial mixture, GSM8K, and MATH to rounds one, two, and three, respectively. The final 13B card’s prose links the prior GSM stage, while its metadata names MATH.',title='AI2 technical report, Section 5 and Figure 13',url=paper+'#S5'),
dict(finding='For 7B, the paper describes a mixed PPO stage. The final 7B card explicitly names RLVR-GSM. Both attributions are retained. A public card alone does not resolve which records were actually used.',title='7B official model card',url=next(r['card'] for r in rows if r['repo'].endswith('7B-Instruct'))),
dict(finding='The 32B report and the card’s reproduction command identify a single mixed GRPO stage on GSM8K, MATH, and instruction following.',title='32B official model card and training command',url=next(r['card'] for r in rows if r['repo'].endswith('32B-Instruct'))),
dict(finding='The 7B and 13B preview repositories preserve earlier tokenizer versions. The published release describes repeating post-training after a pre-tokenization discrepancy. Reward-model repositories furnished PPO value initializations for 7B and 13B. They are auxiliary models outside the generative policy chain.',title='Ai2 release and tokenizer correction',url=next(r['card'] for r in rows if r['repo'].endswith('13B-Instruct')))]
(root/'larger-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
