from contextlib import nullcontext
from pathlib import Path
import subprocess
import sys

from panel import ROOT,MODELS,manifest
from common import jsonl
from stage_release import staged

if __name__=="__main__":
    for label in MODELS:
        short=label.startswith("1B-")
        jsonl(ROOT/"manifests"/("all.jsonl" if short else "subset.jsonl"),manifest(label))
        if (ROOT/f"{label}.done").exists():continue
        print("Starting",label,flush=True)
        ctx=nullcontext(Path("models")/label.split("-")[1]) if short else staged(label)
        with ctx as folder, (ROOT/"logs"/f"{label}.log").open("a") as log:
            subprocess.run([sys.executable,"-u",str(ROOT/"run_model.py"),label,str(folder)],stdout=log,stderr=subprocess.STDOUT,check=True)
        print("Completed",label,flush=True)
