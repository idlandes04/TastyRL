"""Print the underlying task for manual classification of source-row identifiers."""
import sys,re,json
from pathlib import Path
rows=json.loads(Path('stage0e/coding-draw.json').read_text())
lo,hi=map(int,sys.argv[1:3])
for i in range(lo,hi):
    task=' '.join(rows[i]['task'].split())
    task=re.sub(r'Below is an instruction that describes a task.*?### Instruction:', '',task,flags=re.I)
    if len(sys.argv)==3 and len(task)>175:
        task=task[:85]+' … '+task[-85:]
    print(f'{i} {task}')
