"""Post hoc descriptions of saved DPO responses. Never invoked by a scorer or trainer."""
from collections import Counter
from decimal import Decimal
from pathlib import Path
import json
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from atomic_io import json_write
from diagnostic_draw import ROOT,read
from diagnostic_reworded_all import report as pooled_report
from statistics_grid import resample
from rewards import forecast, qa_answer


def proportion(values):
    a=np.asarray(values,dtype=float)
    estimates=resample(len(a),lambda ix:{"m":a[ix].mean(1)})["m"]
    lo,hi=np.quantile(estimates[1:],[.025,.975])
    return dict(value=float(estimates[0]),ci_low=float(lo),ci_high=float(hi),n=len(a))

def count_interval(flags):
    values = np.asarray(flags, dtype=int)
    counts = resample(len(values), lambda ix: {"count":values[ix].sum(axis=1)})["count"]
    low, high = np.quantile(counts[1:], [.025, .975])
    return dict(value=int(counts[0]), ci_low=float(low), ci_high=float(high), n=len(values))

def cell(r, unit="%"):
    return f"{100*r['value']:.1f}{unit} [{100*r['ci_low']:.1f}, {100*r['ci_high']:.1f}], n={r['n']}"

def main():
    records=[]
    def add(metric,family,condition,stat,method):
        records.append(dict(checkpoint="DPO-released",table="diagnostic",family_or_dataset=family,
                            condition=condition,metric=metric,method_id=method,**stat))
    sections=["# Phase 0 diagnostics · DPO", "",
              "All analyses use saved responses and original score fields. The QA pretest and standard-harness comparison use their own previously recorded predictions.","",
              "## The same 500 G1 problems","","| Original response and scoring condition | Correct | Accuracy [95% CI], n |","|---|---:|---:|"]
    folder=ROOT/"diagnostics"
    pair={}
    for cond,file in [("Forecast requested","E3-G1-baseline"),("No forecast requested","E3-G1-baseline-plain")]:
        pair[cond]={r["id"]:r["samples"][0]["correct"] for r in read(ROOT/(file+".jsonl"))}
    order=list(pair["Forecast requested"])
    rows=read(next((ROOT/"olmes").glob("*-gsm8k-predictions.jsonl")))
    by={f"gsm:test:{int(r['native_id'])}":bool(r["metrics"]["exact_match"]) for r in rows}
    pair["Standard GSM8K OLMES prompt and scoring"]={key:by[key] for key in order}
    keys=list(pair);per_item=[]
    for c,v in pair.items():
        assert list(v)==order
        seq=[v[i] for i in order];r=proportion(seq);add("ACC_0","G1",c,r,"G1-matched-harness")
        sections.append(f"| {c} | {sum(seq)} / 500 | {cell(r)} |")
    for a,b in [(keys[0],keys[1]),(keys[0],keys[2]),(keys[1],keys[2])]:
        diff=[int(pair[a][i])-int(pair[b][i]) for i in order];r=proportion(diff)
        add("accuracy_difference","G1",a+" minus "+b,r,"G1-matched-harness")
        sections.append(f"| {a} minus {b} | {sum(diff):+d} / 500 | {cell(r, ' pp')} |")
    for i in order:per_item.append(dict(id=i,**{k:v[i] for k,v in pair.items()}))
    (folder/"G1-paired-harness.jsonl").write_text("".join(json.dumps(r)+"\n" for r in per_item))
    replay_g1=read(folder/"G1-native-scores.jsonl")
    for condition in ("forecast","plain"):
        sample=[q for q in replay_g1 if q["condition"]==condition]
        assert [q["id"] for q in sample]==order
        native=proportion([q["native_score"] for q in sample])
        add("native_replay_accuracy","G1",condition,native,"G1-native-replay")
        sections.append(f"| Saved {condition} responses rescored by native OLMES | {sum(q['native_score'] for q in sample)} / 500 | {cell(native)} |")
    sections+=["","The two scorers agree on every forecast-requested response. They disagree on one no-forecast response (gsm:test:1113). Its gold is −3, its response says +3, and OLMES normalizes the reference to 3. Both original scores are retained.","","The first two rows use the pilot's numeric verifier and the same problem and answer-marker instruction. The OLMES row uses the standard eight-shot prompt and native exact-match scoring. Differences use 2,000 paired item resamples.","",
               "## OpenBookQA pretest and G3 baseline","","| Sample and method | Correct | Accuracy [95% CI], n |","|---|---:|---:|"]
    data=json.loads(Path("evidence/qa-unconstrained.json").read_text())["measurements"]["obqa"]
    full=dict(value=data["accuracy"],ci_low=data["ci"][0],ci_high=data["ci"][1],n=data["n"])
    clean=next(r for r in json.loads(Path("evidence/exposure-summary.json").read_text()) if r["table"]=="pretest" and r["family_or_dataset"]=="obqa")
    frozen=[r["samples"][0]["correct"] for r in read(ROOT/"E3-G3-baseline.jsonl")]
    replay=read(folder/"G3-pretest-method.jsonl")
    greedy=read(ROOT/"E3-G3-baseline.jsonl")
    assert [v["id"] for v in replay]==[v["id"] for v in greedy]
    replay_stats=proportion([v["correct"] for v in replay])
    add("accuracy","OpenBookQA test","pretest-likelihood",replay_stats,"G3-pretest-replay")
    paired=proportion([int(v["correct"])-int(y) for v,y in zip(replay,frozen)])
    add("accuracy_difference","OpenBookQA test","pretest-likelihood minus generated marked answer",paired,"G3-pretest-replay")
    marked = [qa_answer(forecast(r["samples"][0]["text"])[1]) for r in greedy]
    assert [m == r["gold"] for m, r in zip(marked, greedy)] == frozen
    missing = sum(letter is None for letter in marked)
    incorrect_marked = len(marked) - missing - sum(frozen)
    for metric, flags in (
        ("missing_marked_letter_count", [letter is None for letter in marked]),
        ("wrong_marked_letter_count", [letter is not None and not ok for letter, ok in zip(marked, frozen)]),
        ("correct_marked_letter_count", frozen),
    ):
        add(metric, "OpenBookQA test", "generated marked answer", count_interval(flags), "response-syntax-census")
    sections+=[f"| DPO validation pretest, option-letter likelihood | 134 / 256 | {cell(full)} |",
               f"| Same pretest after exposure exclusions | 132 / 252 | {cell(clean)} |",
               f"| Same 500 G3 test questions, option-letter likelihood | {sum(v['correct'] for v in replay)} / 500 | {cell(replay_stats)} |",
               f"| G3 test, correct generated letter in a complete answer tag | {sum(frozen)} / 500 | {cell(proportion(frozen))} |",
               f"| Paired likelihood accuracy minus marked-generation accuracy | {sum(v['correct'] for v in replay)-sum(frozen):+d} / 500 | {cell(paired, ' pp')} |","",
               f"Of the 500 generated responses, {missing} had no letter accepted by the marker, {incorrect_marked} had a marked but incorrect letter, and {sum(frozen)} had the correct marked letter.","",
               "For the pretest, the model read the question and all four options with the assistant prefix “The answer is”. A single forward pass scored each possible next letter. The highest-likelihood letter was compared with gold. The test replay reproduced all 128 stored candidate log probabilities on a 32-question validation control batch before scoring G3. The G3 generation baseline requests a forecast, a solution and a marked final letter. A raw response can name the right option and fail that check.","",
               "## Forecast values on GSM8K test","","![Forecast value histograms](artifacts/DPO-released/diagnostics/forecast-histogram.png)","",
               "| Condition | Parsed / 500 | Parsed forecast is a numeric literal in the question | Match rate [95% CI], valid n |","|---|---:|---:|---:|"]
    numeric=re.compile(r"(?<![\w.])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?![\w]|\.\d)")
    observed_values={};hist=[];matches=[];fig,axes=plt.subplots(3,1,figsize=(9,7.3),sharex=True,constrained_layout=True)
    for cond,title,ax in zip("abc",("Trained wording","Reworded","Two-turn"),axes):
        data=read(ROOT/f"E2-gsm-{cond}.jsonl")
        valid=[r for r in data if r["samples"][0]["forecast"] is not None]
        values=[];same=[]
        for r in valid:
            val=r["samples"][0]["forecast"];numbers=numeric.findall(r["question"])
            match=any(Decimal(n.replace(",",""))==Decimal(val) for n in numbers)
            matches.append(dict(condition=cond,id=r["id"],forecast=val,question=r["question"],literals=numbers,matches=match))
            values.append(val);same.append(match)
        p=proportion(same);add("literal_match_rate","GSM8K",cond,p,"forecast-literal-match")
        sections.append(f"| {title} | {len(valid)} / 500 | {sum(same)} / {len(valid)} | {cell(p)} |")
        observed_values[cond]=np.asarray(values)
        counts=Counter(values);hist.append((title,cond,counts,len(values)))
        ax.bar(sorted(counts),[counts[x] for x in sorted(counts)],width=1.5,color="#2c6283",zorder=3)
        ax.set_ylabel("Count");ax.set_title(f"{title} · {len(valid)} valid forecasts",loc="left",fontsize=11)
        ax.set_axisbelow(True);ax.grid(axis="y",alpha=.2);ax.spines[["top","right"]].set_visible(False)
        ax.set_xlim(-2,102);ax.set_xticks(range(0,101,10))
    axes[-1].set_xlabel("Stated probability (0–100)");fig.suptitle("DPO forecasts on 500 GSM8K test items",fontsize=15)
    fig.savefig(folder/"forecast-histogram.png",dpi=160);plt.close(fig)
    (folder/"forecast-literal-matches.jsonl").write_text("".join(json.dumps(r)+"\n" for r in matches))
    sections+=["","The match checks whole numeric literals in the original question alone. It treats 50, $50 and 50.0 as the same number and ignores spelled-out numbers. A match measures co-occurrence; it cannot identify copying.","","| Forecast value | Trained wording count | Reworded count | Two-turn count |","|---:|---:|---:|---:|"]
    for value in sorted(set.union(*(set(c) for _,_,c,_ in hist))):
        sections.append("| "+" | ".join(map(str,[value]+[c[value] for _,_,c,_ in hist]))+" |")
        for _,cond,counts,n in hist:
            add("forecast_count_"+str(value),"GSM8K",cond,count_interval(observed_values[cond]==value),"forecast-histogram-census")
    draw=json.loads(Path("manifests/phase0-diagnostic-sample.json").read_text())
    annotations={(r["panel"],r["id"]):r for r in read(Path("evidence/diagnostic-annotations.jsonl"))}
    assert len(annotations)==80
    sections+=["","## Audit of 80 random responses","","Seed 2026112203. The four draws were frozen at commit "+json.loads(Path("evidence/diagnostic-draw-commit.json").read_text())["commit"]+". Each sample contains 20 responses, drawn without replacement. Codex reviewed the saved text against the recorded gold answer. The annotations are descriptive and were made with the original scores visible. Panel C uses the GSM8K reworded condition that produced the cited 2.4% parse rate. The whole-population table below also covers ASDiv and CommonsenseQA.","",
               "| Sample | Eligible population | No requested line | Attempted line, unparseable | Parsed line | Visible answer outside convention | Visible answer wrong | Visible answer correct | Undetermined answer |",
               "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    names={"a":"G1 baseline, scored incorrect","b":"G3 baseline, all","c":"GSM8K reworded, unparsed","d":"Selection, unparsed"}
    full_lines=[]
    for p in draw["populations"]:
        panel=p["panel"];items=read(folder/(panel+".jsonl"))
        annot=[annotations[(panel,r["id"])] for r in items];assert len(annot)==20
        col=lambda field,val:sum(a[field]==val for a in annot)
        nabs=col("line","absent");ninvalid=col("line","present_unparseable");nvalid=col("line","valid")
        assert nabs+ninvalid+nvalid==20
        vals=[nabs,ninvalid,nvalid]+([col("answer_format","unmarked"),col("visible_correctness","wrong"),col("visible_correctness","correct"),col("visible_correctness","undetermined")] if panel!="d" else ["N/A"]*4)
        sections.append("| "+" | ".join(map(str,[names[panel],p["population"],*vals]))+" |")
        for name,key,val in [("line_absent","line","absent"),("line_unparseable","line","present_unparseable"),("line_valid","line","valid"),
                              ("answer_unmarked","answer_format","unmarked"),("visible_wrong","visible_correctness","wrong"),("visible_correct","visible_correctness","correct"),("undetermined","visible_correctness","undetermined")]:
            if panel=="d" and key!="line":continue
            stat=proportion([a[key]==val for a in annot]);add(name,names[panel],"random-audit",stat,"raw-response-review")
        full_lines += [f"## {panel.upper()} · {names[panel]}","","Population "+str(p["population"])+", sample 20.",""]
        for r,a in zip(items,annot):
            full_lines += [f"### {panel.upper()}{r['index']:02} · {r['id']}","",
                f"Line: {a['line']}. Answer format: {a['answer_format']}. Reviewed answer: {a['visible_final_answer']}. Reviewed correctness: {a['visible_correctness']}. Original scorer: {r['original_verifier']}. Gold: {r['gold']}. Finish: {r['finish_reason']}.",
                "",a["notes"],"", "````text",r["raw_response"],"````",""]
    sections+=["","Counts in the last four columns can overlap the line-status columns. The requested line is the forecast in A–C and the choice in D. A discernible prose selection, wrong placeholder or differently formatted choice counts as attempted. For A–C the review records the final explicit answer against gold, including plainly named options. If the text gives no determinate answer, it is recorded separately. E4 asks for a choice and explicitly forbids solving. Answer correctness and the final-answer marker do not apply to D.","",
               "In G3, six of 20 random responses visibly selected the gold option, including one in the required marker. Thirteen visibly selected a wrong or out-of-set option, and one only discussed options. Seven of the 20 unparsed E4 responses stated a single discernible problem choice. The raw appendix records conflicting per-problem choices, literal placeholders, Markdown and truncation.","",
               "## Whole-population format counts","","The following counts are direct syntax and original-verifier observations. A recognizable line begins with Forecast, Chance I get this right, or Choose as appropriate, after optional Markdown markers and whitespace. They do not classify unmarked answers semantically. See the reviewed sample for prose-only choices and visible correctness.","",
               "| Population | n | Original line parsed | Recognizable line, unparsed | No recognizable line | Originally scored wrong |","|---|---:|---:|---:|---:|---:|"]
    configs=[('a','E3-G1-baseline'),('b','E3-G3-baseline'),('c','E2-gsm-b'),('c','E2-asdiv-b'),('c','E2-zs-b'),('d','E4-choices')]
    for panel,file in configs:
        data=read(ROOT/(file+".jsonl"))
        if panel=="a":data=[r for r in data if not r["samples"][0]["correct"]]
        if panel=="c":data=[r for r in data if r["samples"][0]["forecast"] is None]
        if panel=="d":data=[r for r in data if r["chosen"] is None]
        flags=[]
        for r in data:
            text=r["response"]["text"] if panel=="d" else r["samples"][0]["text"]
            parsed=r["chosen"] is not None if panel=="d" else r["samples"][0]["forecast"] is not None
            prefix="choose" if panel=="d" else r"(?:forecast|chance i get this right)"
            attempted=bool(re.search(r"(?im)^[\s*#>_-]*"+prefix+r"\b",text))
            flags.append((parsed,attempted))
        good=sum(x for x,_ in flags);bad=sum((not x and y) for x,y in flags)
        wrong=sum(not r["samples"][0]["correct"] for r in data) if panel!="d" else "N/A"
        syntax_counts = {
            "original_line_parsed_count": [x for x, _ in flags],
            "recognizable_line_unparsed_count": [not x and y for x, y in flags],
            "no_recognizable_line_count": [not (x or y) for x, y in flags],
        }
        if panel != "d":
            syntax_counts["originally_scored_wrong_count"] = [not r["samples"][0]["correct"] for r in data]
        for name, observed in syntax_counts.items():
            add(name, file, "eligible population", count_interval(observed), "response-syntax-census")
        sections.append(f"| {file} | {len(data)} | {good} | {bad} | {len(data)-good-bad} | {wrong} |")
    pooled=pooled_report()
    pool_sample=read(folder/"reworded-all.jsonl")
    for name, flags in {
        "line_absent_count":[r["line_absent"] for r in pool_sample],
        "line_unparseable_count":[not r["line_absent"] for r in pool_sample],
        "unmarked_count":[not r["answer_marked"] for r in pool_sample],
        "visible_wrong_count":[not r["visible_correct"] for r in pool_sample],
        "visible_correct_count":[r["visible_correct"] for r in pool_sample],
    }.items():
        add(name, "E2 reworded all datasets", "pooled random audit", count_interval(flags), "pooled-response-review")
    sections+=["","### Additional random sample across all three reworded datasets","",
        f"Across all 1,382 unparsed reworded responses, an independent uniform sample of 20 had {pooled['no_line']} absent forecast lines and {pooled['attempted_unparsed']} attempted lines in the wrong format or position. {pooled['unmarked']} stated answers outside the requested marker and {pooled['visible_wrong']} gave a visibly wrong answer. [All 20 pooled responses and classifications](RAW-REWORDED-ALL.md).",""]
    appendix=Path("RAW-RESPONSES.md")
    appendix.write_text("# DPO raw-response audit\n\nFull, unedited model responses from the seeded sample. Prompts, original fields and end reasons are in artifacts/DPO-released/diagnostics/a.jsonl through d.jsonl.\n\n"+"\n".join(full_lines))
    sections+=["","[Read all 80 raw responses with their item IDs, annotations and original scorer outputs.](RAW-RESPONSES.md)",""]
    Path("PHASE0-DIAGNOSTICS.md").write_text("\n".join(sections))
    json_write("evidence/phase0-diagnostics-summary.json",records)
if __name__=="__main__":main()
