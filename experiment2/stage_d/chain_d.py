"""Load and verify one official revision in RAM, then run its manifest."""
from contextlib import nullcontext
from pathlib import Path
import json,subprocess,sys
from stage_release import staged

ROOT=Path("experiment2/stage_d")
MODELS=("32B-DPO","32B-Instruct","13B-RLVR1","13B-RLVR2","7B-DPO","7B-Instruct","1B-DPO","1B-RLVR1","32B-step_80","32B-step_180","32B-step_260")
SRC=Path("stage0f/sources")

def metadata(label):
    size,release=label.split("-")
    if size=="1B":
        rev=json.loads(Path("experiment2/provenance.json").read_text())["model_revisions"][release]
        return dict(id="allenai/OLMo-2-0425-1B-"+release,sha=rev)
    name={"32B":"OLMo-2-0325-32B","13B":"OLMo-2-1124-13B","7B":"OLMo-2-1124-7B"}[size]
    middle=release.startswith("step_")
    suffix="Instruct" if middle else ("Instruct-"+release if release.startswith("RLVR") else release)
    model=name+"-"+suffix
    meta=json.loads((SRC/(model+"-meta.json")).read_text())
    if middle:
        refs=json.loads((SRC/(model+"-refs.json")).read_text())["branches"]
        meta["sha"]=next(x["targetCommit"] for x in refs if x["name"]==release)
        tree=json.loads((SRC/(model+"-"+release+"-tree.json")).read_text())
        meta["siblings"]=[dict(rfilename=x["path"],size=x["size"],blobId=x["oid"],**({"lfs":{"sha256":x["lfs"]["oid"]}} if "lfs" in x else {})) for x in tree if x["type"]=="file"]
    return meta

if __name__=="__main__":
    for model in MODELS:
        if (ROOT/(model+".done")).exists():continue
        meta=metadata(model)
        (ROOT/"revisions"/(model+".json")).write_text(json.dumps(meta,indent=2)+"\n")
        print("Starting",model,meta["sha"],flush=True)
        local=model.startswith("1B-")
        ctx=nullcontext(Path("models")/model.split("-")[1]) if local else staged(model,meta)
        with ctx as folder,(ROOT/"logs"/(model+".log")).open("a") as log:
            subprocess.run([sys.executable,"-u",str(ROOT/"run_d.py"),model,str(folder)],stdout=log,stderr=subprocess.STDOUT,check=True)
        print("Completed",model,flush=True)
