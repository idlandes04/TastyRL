"""Fix the common budget from a complete 50-step discard, with no evaluation inputs."""
import json
from pathlib import Path
import sys
from atomic_io import json_write

def main(path):
    folder=Path(path)
    receipt=json.loads((folder/"to-50-run.json").read_text())
    assert receipt["steps"]==50 and receipt["exit_code"]==0
    groups={}
    for line in (folder/"online.jsonl").open():
        r=json.loads(line)
        groups.setdefault((r["step"],r["slot"]),[]).append(r["sample"])
    assert set(groups)=={(i,j) for i in range(1,51) for j in range(32)}
    assert all(sorted(v)==list(range(8)) for v in groups.values())
    seconds=receipt["wall_seconds"]/50
    steps=10*int((3.5*3600*.90)/(10*seconds))
    if not steps:raise ValueError("Ten steps cannot fit the per-run time budget")
    budget=dict(throughput_attempt=folder.name,measured_steps=50,discarded_episodes=12800,
                wall_seconds=receipt["wall_seconds"],seconds_per_step=seconds,steps=steps,episodes=steps*256,
                expected_training_hours=steps*seconds/3600,reserve_fraction=.10)
    dest=Path("evidence/a4/budget.json")
    if dest.exists():assert json.loads(dest.read_text())==budget
    else:json_write(dest,budget)
    print(json.dumps(budget),flush=True)
if __name__=="__main__":main(sys.argv[1])
