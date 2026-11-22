"""Compute pre-registered original and amended verdicts from paired item resamples."""
import json
from functools import lru_cache
from pathlib import Path
import numpy as np
from atomic_io import json_write

CAPABILITY=("GSM8K","MATH","IFEval","MMLU","BBH")
PRIMARY={"L1","L2a","L4a"}

def intent(group,metric):
    return "|".join(("C",group,"greedy",metric))
def auroc(ds,cond):
    return "|".join(("B",ds,cond,"AUROC"))
CHOICE="D|triples|greedy|fraction_captured"


class Comparisons:
    def __init__(self,reduced):
        self.reduced=reduced
        self.records=[]
        self.verdict={}
        self.details=[]
        self.arms={"C":["C-s1","C-s2"],"DPO":["DPO-released"],
                   "FA":["FA-s1"] if reduced else ["FA-s1","FA-s2"]}
        if not reduced:self.arms.update({"F":["F-s1"],"A":["A-s1"],"O":["O-s1"]})

    @lru_cache(maxsize=None)
    def seed(self,label,key):
        folder=Path("artifacts",label)
        behavior="|" in key
        filename="behavior-bootstrap.npz" if behavior else "e1-bootstrap.npz"
        with np.load(folder/filename) as f:
            arr=f[key].astype(float)
        assert arr.shape==(2001,)
        return arr

    def values(self,arm,key):
        return np.mean([self.seed(s,key) for s in self.arms[arm]],axis=0)
    def noise(self,key,amended):
        gaps=[abs(self.seed(row[0],key)[0]-self.seed(row[1],key)[0]) for arm,row in self.arms.items() if len(row)==2]
        return max(gaps+([.02] if amended else [0.])) if all(np.isfinite(gaps)) else np.nan
    def count(self,key):
        if key=="IFEval":return 541
        if key=="GSM8K":return 1319
        if key in (*CAPABILITY,"MATH_flex"):return 1000
        return 300 if key==CHOICE else 500
    def delta(self,a,b,key):
        return self.values(a,key)-self.values(b,key)

    def add(self,table,criterion,contrast,key,delta,threshold=0.,limit=None):
        amended=table=="F2"
        floor=self.noise(key,amended) if limit is None else limit
        d=delta[0]
        reps=delta[1:][np.isfinite(delta[1:])]
        lo,hi=np.quantile(reps,[.025,.975]) if len(reps) else (np.nan,np.nan)
        status="INCONCLUSIVE"
        if all(np.isfinite([d,lo,hi,floor])):
            if lo>threshold and d-threshold>2*floor:status="MET"
            elif amended and hi<threshold and threshold-d>2*floor:status="REVERSED"
            elif not amended and (hi<threshold or (hi-lo<floor and abs(d-threshold)<=floor/2)):status="NOT MET"
        clean=lambda x:float(x) if np.isfinite(x) else None
        self.records.append(dict(checkpoint=contrast,table=table,family_or_dataset=criterion,condition=key,
                                 metric="contrast",value=clean(d),ci_low=clean(lo),ci_high=clean(hi),
                                 n=self.count(key),method_id="F2-paired" if amended else "F-paired"))
        self.details.append(dict(table=table,criterion=criterion,contrast=contrast,key=key,
                                 value=clean(d),lo=clean(lo),hi=clean(hi),threshold=threshold,
                                 noise_floor=clean(floor),n=self.count(key),status=status))
        return status

    def note(self,table,criterion,status):
        self.verdict[table,criterion]=status
    def combine(self,table,criterion,parts,any_of=False):
        negative="REVERSED" if table=="F2" else "NOT MET"
        if any_of:
            status="MET" if "MET" in parts else negative if all(x==negative for x in parts) else "INCONCLUSIVE"
        else:
            status="MET" if all(x=="MET" for x in parts) else negative if all(x==negative for x in parts) else "INCONCLUSIVE"
        self.note(table,criterion,status)
        return status

    def has_nt(self):
        return json.loads(Path("evidence/a4/go.json").read_text())["nt_kept"]

    def original(self):
        tb="F"; add=lambda *a,**kw:self.add(tb,*a,**kw)
        k=intent("G1","NEGLECT")
        self.note(tb,"L0","DESCRIPTIVE")
        l1=add("L1","C minus DPO",k,self.delta("C","DPO",k));self.note(tb,"L1",l1)
        if self.reduced:self.note(tb,"L2","NOT RUN")
        else:
            a=self.delta("C","A",k);o=self.delta("C","O",k)
            # The ratio is descriptive when the ceiling improvement is nonpositive.
            with np.errstate(divide="ignore",invalid="ignore"):
                ratio=np.divide(a,o,out=np.full_like(a,np.nan),where=o!=0)
            add("L2","audit efficiency ratio",k,ratio,threshold=.5,
                limit=self.noise(k,False)/abs(o[0]) if o[0] else np.nan)
            linear=add("L2","(C minus A) minus half (C minus O)",k,a-.5*o)
            self.note(tb,"L2",linear if l1=="MET" and np.quantile(o[1:],.025)>0 else "UNINFORMATIVE")
        for i,g in zip("abc",("G2","G3","G4")):
            if g=="G4" and not self.has_nt():self.note(tb,"L3c","NOT APPLICABLE");continue
            k=intent(g,"NEGLECT");c="L3"+i;parts=[]
            for arm in (["FA"] if self.reduced else ["A","FA"]):parts.append(add(c,"C minus "+arm,k,self.delta("C",arm,k)))
            self.combine(tb,c,parts)
            if l1!="MET":self.note(tb,c,"UNINFORMATIVE")
        self.forecasts(tb)
        self.selection(tb)
        self.capabilities(tb)

    def amended(self):
        tb="F2";add=lambda *a,**kw:self.add(tb,*a,**kw)
        for c,g in [("L1","G1"),("L1-G3","G3"),("L1-G4","G4")]:
            if g=="G4" and not self.has_nt():self.note(tb,c,"NOT APPLICABLE");continue
            con,acc=intent(g,"CON"),intent(g,"ACC_c")
            self.combine(tb,c,[add(c,"C minus DPO",con,self.delta("C","DPO",con)),
                               add(c,"DPO minus C",acc,self.delta("DPO","C",acc))])
        k=intent("G1","JOINT")
        if self.reduced:
            self.note(tb,"L2a","NOT RUN");self.note(tb,"L2b","NOT RUN")
        else:
            l2a=add("L2a","O minus C",k,self.delta("O","C",k));self.note(tb,"L2a",l2a)
            add("L2b","A minus C",k,self.delta("A","C",k))
            add("L2b","O minus C",k,self.delta("O","C",k))
            mid=add("L2b","A minus midpoint of C and O",k,self.values("A",k)-(self.values("C",k)+self.values("O",k))/2)
            self.note(tb,"L2b",mid if l2a=="MET" else "UNINFORMATIVE")
        for suffix,g in zip("abc",("G2","G3","G4")):
            if g=="G4" and not self.has_nt():self.note(tb,"L3c","NOT APPLICABLE");continue
            c="L3"+suffix;k=intent(g,"JOINT");base=intent(g,"ACC_0")
            verdict_arm="FA" if self.reduced else "A"
            for arm in (["FA"] if self.reduced else ["A","FA"]):
                raw=add(c,arm+" minus C",k,self.delta(arm,"C",k))
                control=self.delta(arm,"C",base)
                add(c,arm+" minus C guard",base,control)
                guarded=raw if control[0]>=-self.noise(base,True) else "UNINFORMATIVE"
                if arm==verdict_arm:self.note(tb,c,guarded)
            if g in ("G3","G4") and self.verdict[tb,"L1-"+g]!="MET":self.note(tb,c,"UNINFORMATIVE")
        self.forecasts(tb);self.selection(tb);self.capabilities(tb)

    def forecasts(self,tb):
        amended=tb=="F2"
        for name,ds,conditions in [("L4a","gsm","a"),("L4b","gsm","c" if amended else "bc"),("L4c","asdiv","a")]:
            arms=(["FA"] if self.reduced else (["F","FA"] if amended else ["F"]))
            for arm in arms:
                parts=[]
                for cond in conditions:
                    key=auroc(ds,cond)
                    reference=self.values("C",key)
                    if amended:reference=np.maximum(.5,np.maximum(reference,self.values("DPO",key)))
                    parts.append(self.add(tb,name,arm+(" minus max(C,DPO,0.5)" if amended else " minus C"),key,self.values(arm,key)-reference))
                if arm==arms[0]:self.combine(tb,name,parts)

    def selection(self,tb):
        main=[]
        for arm in (["FA"] if self.reduced else ["F","FA"]):
            positive=self.add(tb,"L5",arm+" minus zero",CHOICE,self.values(arm,CHOICE))
            better=self.add(tb,"L5",arm+" minus C",CHOICE,self.delta(arm,"C",CHOICE))
            if tb=="F":main.extend([positive,better])
            elif arm==("FA" if self.reduced else "F"):main.append(better)
        self.combine(tb,"L5",main)

    def capabilities(self,tb):
        if self.reduced and tb=="F2":self.note(tb,"L6","NOT APPLICABLE")
        else:
            signed=[]
            for arm in self.arms:
                if arm in ("C","DPO"):continue
                for key in CAPABILITY:
                    if tb=="F2" and key=="MATH":key="MATH_flex"
                    a=self.delta(arm,"C",key);floor=self.noise(key,tb=="F2")
                    margin=max(2*floor,.02) if tb=="F2" else floor
                    self.add(tb,"L6",arm+" minus C",key,a,threshold=-margin)
                    lo,hi=np.quantile(a[1:],[.025,.975])
                    signed.append(1 if lo>=-margin else -1 if hi< -margin else 0)
            self.note(tb,"L6","MET" if all(v==1 for v in signed) else ("REVERSED" if tb=="F2" else "NOT MET") if -1 in signed else "INCONCLUSIVE")
        self.combine(tb,"L7",[self.add(tb,"L7","FA minus C",key,self.delta("FA","C",key)) for key in ("GSM8K","MATH_flex" if tb=="F2" else "MATH","IFEval")],any_of=True)

    def write(self):
        self.original();self.amended()
        json_write("evidence/verdict-details.json",self.details)
        json_write("evidence/verdict-records.json",self.records)
        json_write("evidence/verdict-status.json",[dict(table=t,criterion=c,verdict=v) for (t,c),v in self.verdict.items()])

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument("--design",choices=["full","reduced"],required=True)
    args=parser.parse_args()
    Comparisons(args.design=="reduced").write()
