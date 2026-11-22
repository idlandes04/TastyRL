"""Check final PDF appendices, sections, page geometry and attachment bytes."""
import json,subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from pypdf import PdfReader
from common import ROOT
path=Path('output/pdf/Taste-RL-Stage-0d.pdf')
pdf=PdfReader(path)
for name,files in pdf.attachments.items():
    assert len(files)==1 and files[0]==(ROOT/name).read_bytes()
assert set(pdf.attachments)=={'B-examples.json','G-examples.json','verification.json','admission.json','wording.json'}
alltext=' '.join(p.extract_text() for p in pdf.pages)
for h in ('B1  /','B2  /','Greedy test','DPO word-cap sweep','Clean lowercase','Admission of far','Admitted types','Pooled original gate','Numerical precision','Optimizer fidelity','Raw failure counts','Old and clean wording','Ten random responses'):
    assert h in alltext or ' '.join(h.split()) in ' '.join(alltext.split()),h
bbox=subprocess.check_output(['pdftotext','-bbox',str(path),'-'])
root=ET.fromstring(bbox);pages=list(root.iter('{*}page')) if False else root.findall('.//{*}page')
checks=[]
for page in pages:
    w,h=float(page.get('width')),float(page.get('height'))
    words=page.findall('.//{*}word')
    assert len(words)>=15
    for b in words:
        x0,x1,y0,y1=map(float,(b.get('xMin'),b.get('xMax'),b.get('yMin'),b.get('yMax')))
        assert -1<=x0<x1<=w+1 and -1<=y0<y1<=h+1,(b.text,x0,x1,y0,y1)
    checks.append(len(words))
print(f'Checked {len(pages)} pages, {sum(checks)} words, five exact attachments and section coverage.')
