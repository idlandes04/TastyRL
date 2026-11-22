from pathlib import Path
import json
import re
import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

from archived import NUM,read
root=Path("stage0b")
def main():
    split=json.loads((root/"probe-split.json").read_text())
    keys=split["train"]+split["test"]
    rows={r["uid"]:r for fam in ("gsm","asdiv") for r in read(root/f"scored-{fam}.jsonl")}
    held={r["question"].casefold().strip() for r in (rows[k] for k in split["test"])}
    assert all(rows[k]["question"].casefold().strip() not in held for k in split["train"])
    a=np.array([[len(rows[k]["question"]),len(NUM.findall(rows[k]["question"]))] for k in keys])
    y=np.array([rows[k]["n_correct"]>=4 for k in keys]);h=np.load(root/"probe-residuals.npy")
    assert len(split["train"])==2000 and len(split["test"])==500 and h.shape==(2500,2048)
    scores={}
    for name,x in (("residual",h),("surface",a)):
        clf=make_pipeline(StandardScaler(),LogisticRegression(C=1.,solver="lbfgs",max_iter=3000))
        clf.fit(x[:2000],y[:2000]); scores[name]=clf.predict_proba(x[2000:])[:,1]
    test=y[2000:]; rng=np.random.default_rng(11212026)
    stats={k:[] for k in scores}
    for _ in range(2000):
        ix=rng.integers(0,500,500)
        for k,v in scores.items():stats[k].append(roc_auc_score(test[ix],v[ix]))
    out={k:dict(auc=roc_auc_score(test,v),ci=np.quantile(stats[k],[.025,.975]).tolist()) for k,v in scores.items()}
    out["difference"]=dict(value=out["residual"]["auc"]-out["surface"]["auc"],ci=np.quantile(np.array(stats["residual"])-stats["surface"],[.025,.975]).tolist())
    out.update(train_positive=int(y[:2000].sum()),test_positive=int(test.sum()),train_n=2000,test_n=500)
    (root/"probe-summary.json").write_text(json.dumps(out,indent=2)+"\n")
    with (root/"probe-test-predictions.jsonl").open("w") as f:
        for i,k in enumerate(split["test"]):
            print(json.dumps(dict(uid=k,target=int(test[i]),**{name:float(v[i]) for name,v in scores.items()})),file=f)
if __name__=="__main__":main()
