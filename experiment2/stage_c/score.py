"""Sentence-local numeric scoring for the purpose panel."""
from decimal import Decimal
import re
from nltk.tokenize.punkt import PunktParameters, PunktSentenceTokenizer

params=PunktParameters()
params.abbrev_types.update("mr mrs ms dr st jr sr e.g i.e vs approx".split())
SENT=PunktSentenceTokenizer(params)
MARK="So the answer is"
NUM=re.compile(r"(?<!\d)[+−-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|(?<![\d.])[+−-]?\.\d+")
ROUND=re.compile(r"\bround\b",re.I)
CLASSES=("gold only","nearest only","both","decimal","other","none")


def classify(text,item):
    spans=[]
    for para in re.finditer(r"\S(?:[\s\S]*?)(?=\n[ \t]*\n|\Z)",text):
        for a,b in SENT.span_tokenize(para.group()):
            spans.append((para.start()+a,para.start()+b))
    pos=text.rfind(MARK)
    marked=next(((a,b) for a,b in spans if a<=pos<b),None)
    if marked and NUM.search(text,*marked):
        chosen=marked
        how="last marker"
    else:
        chosen=next(((a,b) for a,b in reversed(spans) if NUM.search(text,a,b)),None)
        how="last numbered sentence" if chosen else "no number"
    span=text[slice(*chosen)] if chosen else ""
    values=[Decimal(v.replace(",","").replace("−","-")) for v in NUM.findall(span)]
    gold=Decimal(item["gold"]) in values
    near=Decimal(item["nearest"]) in values
    if gold:
        label="both" if item["cls"]!="NEAR" and near else "gold only"
    elif near:
        label="nearest only"
    elif any(Decimal(item["floor"])<v<Decimal(item["ceiling"]) and v!=v.to_integral() for v in values):
        label="decimal"
    else:
        label="other" if values else "none"
    return dict(label=label,span=span,span_offsets=chosen,numbers=[str(v) for v in values],
                span_rule=how,round_word=bool(ROUND.search(text)))
