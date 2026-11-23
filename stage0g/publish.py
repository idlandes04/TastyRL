"""Refresh the report from each completed release and render the final packet."""
import json
from pathlib import Path
import subprocess
import sys
import time

root=Path("stage0g")
dist=Path("output/pdf")
tools_python=Path("/home/isaac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python")

def call(*args):
    subprocess.run(list(map(str,args)),check=True)
def main():
    seen={"1B-DPO","1B-RLVR1"}
    while True:
        completed={p.name.removesuffix("-summary.json") for p in root.glob("*-summary.json")}
        if completed!=seen:
            call(sys.executable,"stage0g/index_releases.py")
            call(tools_python,"stage0g/release_report.py")
            call(tools_python,".t/stage-pdf-inspect.py",dist/"Taste-RL-Stage-0g-Release-results.pdf",".t/0g-release-pages")
            for name in sorted(completed-seen):
                data=json.loads((root/f"{name}-summary.json").read_text())
                with Path("RESULTS.md").open("a") as f:
                    f.write(f"\n### Stage 0g • {name}\n\n")
                    f.write("| Condition | Items | ACC | CON | JOINT | Mean words | No work | Natural JOINT |\n")
                    f.write("|---|---:|---:|---:|---:|---:|---:|---:|\n")
                    for k,r in data.items():
                        cols=[k,str(r["acc"]["n"])]+[f"{r[c]['value']:.5f}" if c in r else "—" for c in ("acc","con","joint","words","no_work","natural")]
                        f.write("| "+" | ".join(cols)+" |\n")
            seen=completed
        if (root/"32B-disposition.json").is_file() and "13B-Instruct" in completed:
            call(tools_python,"stage0g/final_packet.py")
            call(tools_python,".t/stage-pdf-inspect.py",dist/"Taste-RL-Stage-0g.pdf",".t/0g-final")
            print("Final Stage 0g packet rendered",flush=True)
            return
        time.sleep(45)
if __name__=="__main__":main()
