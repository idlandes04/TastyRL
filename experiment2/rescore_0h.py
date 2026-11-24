"""CPU-only additive rescore of every saved Stage 0h draw and paired contrast."""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
from archived import native_value
from protocol_h import ROOT, LABELS, CONDITIONS, raw, load, save, jsonl
from statistics_e import means, distribution

out = Path("experiment2/stage0h_last")
index = load(ROOT / "per-item.jsonl")
original = json.loads((ROOT / "results.json").read_text())
report = {"sizing": {}, "main": {}, "paired": {}}
rows = []
vectors = {}
for model in LABELS:
    archive = raw(model)
    refs = {}
    groups = defaultdict(list)
    for item in sorted((r for r in index if r["model"] == model),
                       key=lambda r: r["case"] != "uncapped"):
        samples = archive[item["prompt_key"]]["samples"]
        vals = [native_value(s["text"]) for s in samples]
        correct = np.array([x == str(item["gold"]) for x in vals])
        prior = item["samples"]
        assert np.array_equal(correct, [s["last_acc"] for s in prior])
        words = np.array([s["words"] for s in prior])
        avg = lambda field: np.mean([s[field] for s in prior])
        row = dict(acc=correct.mean(), words=words.mean(), no_work=avg("no_work"),
                   marker=avg("marker"), marked_parse=avg("parse"),
                   score_agreement=avg("score_agreement"), extractor_agreement=avg("extractor_agreement"),
                   cap_hit=avg("cap_hit"))
        ratios = []
        if item["case"] == "uncapped":
            refs[item["id"]] = (words, correct)
        if item["cap"] is not None:
            n = item["cap"]
            in_limit = words <= n
            w0, y0 = refs[item["id"]]
            ratios = (words/n).tolist()
            row.update(con=in_limit.mean(), joint=(in_limit & correct).mean(),
                       natural=((w0<=n)&y0).mean(), words_over_n=np.mean(ratios))
        rows.append(dict(model=model, id=item["id"], prompt_key=item["prompt_key"],
                         phase=item["phase"], dataset=item["dataset"], case=item["case"],
                         cap=item["cap"], extracted=vals, correct=correct.tolist(), metrics=row))
        groups[item["phase"],item["dataset"],item["case"]].append((item["id"],row,ratios))
    for (phase,fam,case), g in groups.items():
        vs = {k: np.array([r[k] for _,r,_ in g]) for k in g[0][1]}
        cells = means(vs)
        if g[0][2]:
            cells["median_words_over_n"] = distribution([v for _,_,v in g])["median"]
        assert cells["acc"] == original[phase][model][fam][case]["last_acc"]
        report[phase].setdefault(model,{}).setdefault(fam,{})[case]=cells
        vectors[model,fam,case] = ([i for i,_,_ in g],vs["acc"])
for fam,cases in CONDITIONS.items():
    for case in cases[1:]:
        deltas={}
        for model in LABELS:
            ids,v=vectors[model,fam,case]
            ids0,base=vectors[model,fam,"uncapped"]
            assert ids==ids0==vectors[LABELS[0],fam,"uncapped"][0]
            deltas[model]=v-base
        deltas["Instruct_minus_DPO"]=deltas[LABELS[1]]-deltas[LABELS[0]]
        report["paired"].setdefault(fam,{})[case]=means(deltas)
assert len(rows)==4300
jsonl(out/"items.jsonl",rows)
save(out/"results.json",report)
def fmt(c,scale=100):
    return f"{c['value']*scale:.2f} [{c['lo']*scale:.2f}, {c['hi']*scale:.2f}]"
lines=["# Stage 0h · Last-number rescoring", "",
       "CPU rescore of the original responses. All conditions, caps, cohorts and eight draws are frozen. Accuracy uses the validated last-number extractor. Intervals are paired over questions with 2,000 resamples and seed 20261127. The original MATH sizing decision is retained.", ""]
for phase in ("sizing","main"):
    lines += ["## "+phase.capitalize(),"","| Model | Dataset | Condition | Questions | Accuracy % | CON % | JOINT % | Natural JOINT % | Mean words | Median words/N | No-work % |","|---|---|---|---:|---|---|---|---|---|---|---|"]
    for model,families in report[phase].items():
        for family,cases in families.items():
            for case,c in cases.items():
                lines.append("| "+" | ".join([model,family,case,str(c["acc"]["n"])]+[
                    fmt(c[k],scale) if k in c else "—" for k,scale in [
                        ("acc",100),("con",100),("joint",100),("natural",100),("words",1),("median_words_over_n",1),("no_work",100)]])+" |")
    lines.append("")
lines += ["## Paired accuracy changes", "", "| Dataset | Limit | DPO change, pp | Instruct change, pp | Instruct minus DPO, pp |","|---|---|---|---|---|"]
for fam,cases in report["paired"].items():
    for case,metrics in cases.items():
        lines.append("| "+" | ".join([fam,case,*[fmt(c) for c in metrics.values()]])+" |")
(out/"REPORT.md").write_text("\n".join(lines)+"\n")
