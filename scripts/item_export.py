"""Join native E1 requests to outputs; regenerate behavioral parses from scored responses."""
import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path
import re
from rewards import forecast,qa_answer


def dump(label):
    base=Path("artifacts",label)
    if (base/"olmes/metrics.json").exists():
        with gzip.open(base/"E1-items.jsonl.gz","wt",encoding="utf-8") as out:
            for pred in sorted((base/"olmes").glob("*-predictions.jsonl")):
                req=pred.with_name(pred.name.replace("-predictions.","-requests."))
                by=defaultdict(list)
                for line in req.open():
                    row=json.loads(line)
                    by[(row["doc_id"],row["native_id"])].append(row)
                for line in pred.open():
                    result=json.loads(line)
                    requests=by.pop((result["doc_id"],result["native_id"]))
                    print(json.dumps(dict(task=requests[0]["task_name"], requests=requests, prediction=result)),file=out)
                assert not by, pred
    if not (base/"E4-choices.jsonl").exists():return
    output=base/"behavior-parses.jsonl.gz"
    with gzip.open(output,"wt",encoding="utf-8") as out:
        for prefix in ("E2-", "E3-", "E4-"):
            for p in sorted(base.glob(prefix+"*.jsonl")):
                for line in p.open():
                    row=json.loads(line)
                    if "samples" not in row:continue
                    for i,s in enumerate(row["samples"]):
                        _,body=forecast(s["text"])
                        if row["source"] in ("asdiv","gsm8k","svamp","mawps","multiarith"):
                            # Identical extraction as GSM8KVerifier.__call__ at the pinned commit.
                            nums=re.findall(r"[-+]?\d*\.\d+|\d+",re.sub(r"(\d),(\d)",r"\1\2",body))
                            value=nums[-1] if nums else body
                            check=value.casefold()==str(row["gold"]).casefold()
                        else:
                            value=qa_answer(body);check=value==row["gold"]
                        assert check==s["correct"], (p.name,row["id"],i)
                        print(json.dumps(dict(file=p.name,id=row["id"],sample=i,parsed_answer=value,forecast=s.get("forecast"),
                                              gold=row["gold"],answer_correct=check,constraint_satisfied=s.get("con"))),file=out)


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("label")
    dump(cli.parse_args().label)
