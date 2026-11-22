"""Summarize overlap as unique target items, with separate source denominators."""
import json
from collections import defaultdict
from pathlib import Path
import pyarrow.parquet as pq
import numpy as np

def summarize():
    sets = defaultdict(lambda: defaultdict(set))
    candidates = defaultdict(int)
    for p in Path("evidence/exposure").glob("*.jsonl"):
        source = "RLVR" if p.stem == "rlvr" else "SFT" if "sft" in p.stem else "DPO"
        for line in p.open():
            row = json.loads(line)
            k = row["dataset"].split("/")[0]
            sets[k][source].add((row["dataset"],row["index"]))
    for p in Path("data").glob("*.parquet"):
        candidates[p.stem] = pq.ParquetFile(p).metadata.num_rows
    for p in Path("data/e1").glob("*/*/*/test*.parquet"):
        name = {"hendrycks_math":"math","bbh":"bbh","mmlu":"mmlu"}[p.parent.parent.name]
        candidates[name] += pq.ParquetFile(p).metadata.num_rows
    candidates["ifeval"] = len(Path("data/ifeval.jsonl").read_text().splitlines())
    records = []
    def add(name, value, n, metric):
        records.append(dict(checkpoint="exposure-audit",table="exposure",family_or_dataset=name,condition="full-corpus",
                            metric=metric,value=value,ci_low=None,ci_high=None,n=n,method_id="exact-exposure-census"))
    lines = ["# Exposure exclusions", "", "Counts are unique target items. SFT and DPO columns can overlap. The last column also excludes matches in the published RLVR training source. Counts are a census of the pinned files.", "",
             "| Set | Original n | SFT | DPO | SFT ∪ DPO | RLVR | Excluded union | Remaining |","|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k in ["gsm-test","asdiv-validation","obqa-test","csqa-validation","arc-validation","obqa-validation","ifeval","math","mmlu","bbh","arc-test"]:
        a,b,c = (sets[k][src] for src in ("SFT","DPO","RLVR"))
        n = candidates[k]
        vals = [n,len(a),len(b),len(a|b),len(c),len(a|b|c),n-len(a|b|c)]
        lines.append("| " + " | ".join(map(str,[k]+vals)) + " |")
        for metric,value in zip(("total","sft","dpo","upstream_union","rlvr","excluded_union","eligible"),vals):
            add(k,value,n,metric)
    rows=[json.loads(l) for l in Path("artifacts/qa-unconstrained.jsonl").read_text().splitlines()]
    lines+=["","## QA pretest after exclusions","","| Candidate | Original n | Excluded | Correct / remaining | Accuracy [95% interval] |","|---|---:|---:|---:|---|"]
    for ds in ("arc","obqa","csqa"):
        key=ds+"-validation"
        blocked=set.union(*sets[key].values())
        original=[r for r in rows if r["dataset"]==ds]
        clean=[r for r in original if (key,r["row"]) not in blocked]
        ys=np.array([r["response"]==r["gold"] for r in clean])
        rng=np.random.default_rng(11021)
        ci=np.quantile(ys[rng.integers(len(ys),size=(2000,len(ys)))].mean(1),[.025,.975])
        lines.append(f"| {ds} | {len(original)} | {len(original)-len(clean)} | {ys.sum()} / {len(ys)} | {ys.mean():.4f} [{ci[0]:.4f}, {ci[1]:.4f}] |")
        records.append(dict(checkpoint="DPO-released",table="pretest",family_or_dataset=ds,condition="decontaminated",metric="accuracy",value=ys.mean(),ci_low=ci[0],ci_high=ci[1],n=len(ys),method_id="QA-pretest-clean"))
    pretest_ids={r["row"] for r in rows if r["dataset"]=="csqa"}
    selected=[json.loads(l)["id"] for l in Path("manifests/E2-zs.jsonl").open()]
    n_pretest=sum(int(k.rsplit(":",1)[1]) in pretest_ids for k in selected)
    from behavior import asdiv_pool
    lines+=["",f"The final manifests contain 500 items per E2 dataset and 500 per E3 family. E4 uses 900 eligible GSM8K items, KL uses 200. Of the 551 eligible CommonsenseQA validation items, {n_pretest} of the selected 500 were also used for the separate frozen DPO QA-selection pretest. The selected ASDiv pool requires a scalar gold answer, leaving {len(asdiv_pool()):,} eligible items before its draw of 500. G4 and G6 are not in our RL stage; family seen upstream.",
            "", "Before training, remove 297 matching rows from RLVR and 22 from OpenBookQA train. The latter include training copies of 14 OpenBookQA test questions and eight validation questions. Per-row evidence is in evidence/pilot-matches.jsonl."]
    Path("EXPOSURE.md").write_text("\n".join(lines)+"\n")
    Path("evidence/exposure-summary.json").write_text(json.dumps(records,indent=2)+"\n")
if __name__=="__main__":summarize()
