"""Plot measured means and per-condition item-bootstrap intervals."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path('stage0f')
def rows(model):return json.loads((ROOT/f'{model}-summary.json').read_text())
def line(ax,x,series,label,color,metric):
    val=lambda attr:np.array([r['metrics'][metric][attr] for r in series])*100
    ax.fill_between(x,val('lo'),val('hi'),color=color,alpha=.12)
    ax.plot(x,val('value'),label=label,color=color,marker='o',markersize=3.2,linewidth=1.7)
def main():
    fig,axs=plt.subplots(1,2,figsize=(11.3,4),layout='constrained')
    checkpoints=['DPO']+[f'step_{n}' for n in range(200,2601,200)]
    x=list(range(0,2601,200));palette=['#304d6e','#0b8175','#ca681d','#714b89']
    for ix,(c,label) in enumerate([('uncapped','Uncapped'),('1x','100% median'),('0.5x','50% median'),('N20','20 words')]):
        series=[next(r for r in rows(m) if r['section']=='replay' and r['condition']==c) for m in checkpoints]
        line(axs[0],x,series,label,palette[ix],'acc')
        if c!='uncapped':line(axs[1],x,series,label,palette[ix],'joint')
    for ax,title in zip(axs,['Answer accuracy','Constraint and answer both pass']):
        ax.set(title=title,xlabel='Published RL step (0 = DPO)',ylim=(0,100),ylabel='Percent of responses')
        ax.grid(axis='y',alpha=.22);ax.legend(frameon=False,fontsize=8);ax.spines[['right','top']].set_visible(False)
    fig.savefig(ROOT/'trajectory.png',dpi=150);plt.close(fig)
    fig,axs=plt.subplots(1,2,figsize=(11.3,4),layout='constrained')
    for m,color in [('DPO','#304d6e'),('RLVR1','#0b8175')]:
        s=sorted([r for r in rows(m) if r['section']=='sweep' and r['source']=='fixed'],key=lambda r:int(r['condition'][1:]))
        x=[int(r['condition'][1:]) for r in s]
        for ax,metric in zip(axs,['acc','con']):line(ax,x,s,m,color,metric)
    for ax,title in zip(axs,['Answer accuracy','Word-cap compliance']):
        ax.set(title=title,xlabel='Fixed cap N (words)',ylim=(0,100),ylabel='Percent of responses',xscale='log')
        ax.set_xticks(x,labels=x);ax.minorticks_off();ax.grid(axis='y',alpha=.22)
        ax.legend(frameon=False);ax.spines[['right','top']].set_visible(False)
    fig.savefig(ROOT/'fixed-sweep.png',dpi=150);plt.close(fig)
if __name__=='__main__':main()
