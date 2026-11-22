"""Fetch the exact public sources used for the Amendment 4 manifests."""
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

sources=[
    ("arkilpatel/SVAMP","78e727689e1c1bebfc4be39c446898e8e10b0518","SVAMP.json","svamp.json"),
    *[("microsoft/ToRA","213c1c995038c73fab10343814df7a42f990f026","src/data/mawps/"+p,n)
      for p,n in (("test.jsonl","mawps.jsonl"),("multiarith.jsonl","multiarith.jsonl"))],
    *[("chaochun/nlu-asdiv-dataset","883f90a9a65bf00304ba8f37423910fe743abc47",p,n)
      for p,n in ([("dataset/ASDiv.xml","ASDiv.xml")]+
       [(f"dataset/nfolds/asdiv-{side}/fold{i}.txt",f"fold{i}.txt" if side=="w" else f"asdiv-a-{i}.txt")
        for side in ("a","w") for i in range(5)])],
]
if __name__=="__main__":
    ledger=[]
    folder=Path("data/a4");folder.mkdir(exist_ok=True)
    for repo,commit,path,name in sources:
        url=f"https://raw.githubusercontent.com/{repo}/{commit}/{path}"
        local=folder/name
        raw=urlopen(url).read()
        if local.exists():assert local.read_bytes()==raw,local
        else:local.write_bytes(raw)
        ledger.append(dict(repo=repo,commit=commit,source=url,file=str(local),sha256=hashlib.sha256(raw).hexdigest()))
    Path("evidence/a4/source-hashes.json").write_text(json.dumps(ledger,indent=2)+"\n")
