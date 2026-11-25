"""Record independently read categories in the frozen blind order."""
import json,sys
from panel import ROOT,write_json
codes={"G":"gold only","N":"nearest only","B":"both","D":"decimal","O":"other","X":"none"}
model,start,sequence=sys.argv[1:];start=int(start)
target=ROOT/"audit"/(model+"-manual.json")
labels=json.loads(target.read_text()) if target.exists() else {}
plan=json.loads((ROOT/"audit"/(model+"-plan.json")).read_text())["blind"]
for j,c in enumerate(sequence.replace(" ",""),start):
    assert 1<=j<=len(plan)
    label=codes[c]
    if str(j) in labels:assert labels[str(j)]==label
    labels[str(j)]=label
write_json(target,labels)
print(model,len(labels),'/',len(plan))
