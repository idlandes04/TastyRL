"""Complete the 32B pair if the local host can stage it after the required 13B grid."""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from large import child,ROOT
from stage_release import staged

def available_memory():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1])*1024
    raise RuntimeError("MemAvailable missing")

def main():
    while not (ROOT/"13B-Instruct-summary.json").exists():
        time.sleep(45)
    n=json.loads((ROOT/"13B-budget.json").read_text())["n"]
    disposition=ROOT/"32B-disposition.json"
    for label in ("32B-DPO","32B-Instruct"):
        if (ROOT/(label+"-summary.json")).exists():
            continue
        stage=label.split("-")[1]
        meta=json.loads(Path("stage0f/sources",f"OLMo-2-0325-32B-{stage}-meta.json").read_text())
        weights=[r for r in meta["siblings"] if r["rfilename"].endswith((".bin",".safetensors"))]
        needed=sum(r["size"] for r in weights)
        observed=available_memory()
        if observed<needed:
            disposition.write_text(json.dumps(dict(status="Skipped remaining optional 32B inference",
                reason=f"Source weights require {needed} bytes; measured available host RAM {observed} bytes and project disk {shutil.disk_usage('.').free} bytes."),indent=2)+"\n")
            return
        with staged(label) as folder:
            child(label,folder,f"base/0/{n}",f"caps/0/{n}")
        subprocess.run([sys.executable,"stage0g/score_g.py",label,str(n)],check=True)
    disposition.write_text(json.dumps(dict(status="Complete",reason=f"Both 4-bit releases were staged one at a time in verified anonymous RAM and evaluated on the same {n} questions and same 13B-RLVR1 limits."),indent=2)+"\n")
if __name__=="__main__":main()
