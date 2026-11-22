"""Summarize both scores already emitted by the unchanged OLMES MATH task."""
import json
from pathlib import Path
import numpy as np
from statistics_grid import resample
from atomic_io import json_write

def summarize():
    rows=[]
    text=["# OLMES MATH scoring","","Table A uses the pinned harness primary metric, exact_match. OLMES also emitted exact_match_flex on each of the same responses. Its additional answer extraction and equivalence checks are in oe_eval/tasks/oe_eval_tasks/minerva_math.py, lines 204–225 and 267–276.","",
          "| Checkpoint | exact_match [95% CI], n | exact_match_flex [95% CI], n |","|---|---:|---:|"]
    for root in sorted(Path("artifacts").glob("*")):
        if not root.is_dir():continue
        paths=sorted((root/"olmes").glob("*-minerva_math_*-predictions.jsonl"))
        if len(paths)!=7:continue
        scores=[json.loads(l)["metrics"] for path in paths for l in path.open()]
        if len(scores)!=1000:continue
        cells=[]
        for k in ("exact_match","exact_match_flex"):
            a=np.array([s[k] for s in scores]);est=resample(len(a),lambda ix:{"m":a[ix].mean(1)})["m"]
            lo,hi=np.quantile(est[1:],[.025,.975])
            cells.append(f"{est[0]:.3f} [{lo:.3f}, {hi:.3f}], {len(a)}")
            if k=="exact_match_flex":rows.append(dict(checkpoint=root.name,table="diagnostic",family_or_dataset="MATH",condition="native-secondary",metric=k,
                                                       value=est[0],ci_low=lo,ci_high=hi,n=len(a),method_id="MATH-native-secondary"))
        text.append("| "+" | ".join([root.name,*cells])+" |")
    json_write("evidence/math-native-secondary.json",rows)
    Path("MATH-SCORING.md").write_text("\n".join(text)+"\n")
if __name__=="__main__":summarize()
