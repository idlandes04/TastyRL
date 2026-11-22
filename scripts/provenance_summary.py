"""Item-level QA pretest sensitivity. Membership depends only on source text."""
import json
from pathlib import Path
import numpy as np

def main():
    pre=[json.loads(s) for s in Path('artifacts/qa-unconstrained.jsonl').read_text().splitlines()]
    report={}
    for ds in ['arc','csqa','obqa']:
        paths=sorted(Path('evidence').glob('*-'+ds+'.json'))
        assert len(paths)==12,(ds,len(paths))
        relevant=[r for p in paths for r in json.loads(p.read_text()) if r['split']=='validation']
        # Only prior SFT and DPO are inherited by the DPO checkpoint at this pretest.
        inherited={r['qa_id'] for r in relevant if r['training_source']!='RLVR-stage1'}
        matched=[r for r in pre if r['dataset']==ds and r['id'] in inherited]
        clean=[r for r in pre if r['dataset']==ds and r['id'] not in inherited]
        vals=np.array([r['correct'] for r in clean])
        ci=np.quantile(np.random.default_rng(11021).choice(vals,(2000,len(vals))).mean(1),[.025,.975])
        report[ds]=dict(distinct_validation_in_inherited_sources=len(inherited),distinct_validation_in_any_checked_source=len({r['qa_id'] for r in relevant}),
                        pretest_matches=len(matched),unmatched_correct=int(vals.sum()),unmatched_n=len(vals),unmatched_accuracy=vals.mean(),unmatched_ci=ci.tolist())
    Path('evidence/qa-exposure-summary.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
