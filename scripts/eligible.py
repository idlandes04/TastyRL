import json
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=1)
def excluded():
    return {s:set(rows) for s,rows in json.loads(Path('evidence/excluded.json').read_text()).items()}

def eligible(split,i):return i not in excluded().get(split,set())

def pilot_exclusions():
    """Remove any upstream IF example containing the never-trained family, and all evaluation matches."""
    blocked=set()
    for l in Path('evidence/exposure/rlvr.jsonl').open():
        h=json.loads(l)
        if h['dataset'].startswith('csqa-') or not h['dataset'].endswith('-train'):
            blocked.add(h['source_row'])
    return blocked
