"""Run exactly the Stage 0d FP32 generator for previously unseen prompts."""
import sys
import infer
from prepare import ROOT
if __name__=="__main__":
    label=sys.argv[1];model=label if label in ('DPO','RLVR1') else '0f-'+label
    infer.ROOT=ROOT
    infer.main(model,'fp32',['0f-'+label])
