import json
from pathlib import Path
root=Path("stage0g")
path=Path("results.json")
records=[r for r in json.loads(path.read_text()) if r["method_id"]!="0g-release"]
for p in sorted(root.glob("*-summary.json")):
    model=p.name.removesuffix("-summary.json")
    for case,cells in json.loads(p.read_text()).items():
        for metric,c in cells.items():
            records.append(dict(checkpoint=model,table="1b/0g-release",family_or_dataset="GSM8K train",condition=case,metric=metric,
                                value=c["value"],ci_low=c["lo"],ci_high=c["hi"],n=c["n"],method_id="0g-release"))
temp=Path(".t/releases-index.tmp")
temp.write_text(json.dumps(records,indent=2)+"\n")
temp.replace(path)
