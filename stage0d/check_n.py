import sys
from common import dump
from sample_stream import sample_seed
def main():
    from collections import Counter
    seeds=[]
    for run in (1,2):
        s={sample_seed(run,step,slot,i) for step in range(1,991) for slot in range(32) for i in range(8)}
        assert len(s)==990*32*8;seeds.append(s)
    assert seeds[0].isdisjoint(seeds[1])
    dump('seed-check.json',dict(run_seeds=[1,2],steps=990,prompt_slots=32,samples=8,per_run=len(seeds[0]),cross_collisions=len(seeds[0]&seeds[1]),within_collisions=0))
if __name__=='__main__':main()
