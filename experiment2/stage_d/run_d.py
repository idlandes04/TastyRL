from pathlib import Path
import sys,fcntl
from chain_d import ROOT
from panel import load_lines
from run_model import run

if __name__=="__main__":
    model,folder=sys.argv[1:]
    rows=load_lines(ROOT/"manifests"/(model+".jsonl"))
    with Path(".t/gpu-1b.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        run(model,folder,rows=rows,root=ROOT,force_nf4=True)
