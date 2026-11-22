"""Verify the named benchmark/test distribution against every field of Google's original."""
import json
from pathlib import Path
import pyarrow.parquet as pq

def verify():
    source=[json.loads(l) for l in Path('data/ifeval.jsonl').read_text().splitlines()]
    test=pq.read_table('data/ifeval-benchmark-test.parquet').to_pylist()
    def normalize(r):
        # Parquet adds null fields for parameters belonging to other instructions.
        return (r['key'],r['prompt'],r['instruction_id_list'],[{k:v for k,v in a.items() if v is not None} for a in r['kwargs']])
    assert len(source)==len(test)==541
    assert sorted(map(normalize,source))==sorted(map(normalize,test))
    return test
if __name__=='__main__':print('Verified',len(verify()),'complete IFEval records against the benchmark/test split.')
