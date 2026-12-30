"""Reproduce original PDV finance graphics from course-specific JSON specifications."""
from pathlib import Path
import json,sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import StrMethodFormatter
from matplotlib.patches import FancyBboxPatch
R=Path(__file__).resolve().parents[2]
D=Path(__file__).resolve().parent
C=['#20b9ac','#50a7eb','#ffc66b','#d58ce9']
BG='#112335'; FG='#edf5fa'; SUB='#adbfcb'; GRID='#355061'
def fig(spec,path):
    f,ax=plt.subplots(figsize=(13.6,7.8),dpi=105,facecolor=BG)
    f.subplots_adjust(left=.14,right=.93,top=.75,bottom=.21)
    ax.set_facecolor(BG)
    f.text(.06,.92,spec['title'],fontsize=24,weight='bold',color=FG,va='center')
    f.text(.06,.85,spec.get('subtitle','Illustrative teaching model; not observed data.'),fontsize=13,color=SUB,va='center')
    if spec['kind']=='flow':
        ax.set_position([.06,.22,.88,.52]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
        labels=spec['labels'];n=len(labels);w=.84/n;centers=np.linspace(.5/n,1-.5/n,n)
        for i,(x,t) in enumerate(zip(centers,labels)):
            box=FancyBboxPatch((x-w/2,.31),w,.37,boxstyle='round,pad=0.012,rounding_size=.025',fc='#17394c',ec=C[i%4],lw=1.8)
            ax.add_patch(box);ax.text(x,.495,t,fontsize=16,color=FG,ha='center',va='center',linespacing=1.4,wrap=True)
            if i<n-1: ax.annotate('',(centers[i+1]-w/2-.007,.495),(x+w/2+.007,.495),arrowprops={'arrowstyle':'->','color':SUB,'lw':1.7})
        if spec.get('bottom'): ax.text(.5,.13,spec['bottom'],ha='center',va='center',color=SUB,fontsize=13)
    else:
        for spine in ax.spines.values(): spine.set_visible(False)
        ax.tick_params(colors=FG,labelsize=13,length=0,pad=8)
        ax.grid(axis='y',color=GRID,alpha=.65,linewidth=.7);ax.set_axisbelow(True)
        ax.set_ylabel(spec.get('ylabel',''),color=SUB,fontsize=13)
        labels=spec['labels']; x=np.arange(len(labels))
        series=spec['series']
        if spec['kind']=='line':
            for i,(name,vals) in enumerate(series):
                ax.plot(x,vals,'o-',linewidth=3,markersize=7,color=C[i%4],label=name)
        elif spec['kind']=='stack':
            base=np.zeros(len(x))
            for i,(name,vals) in enumerate(series):
                ax.bar(x,vals,bottom=base,width=.56,color=C[i%4],label=name)
                for j,v in enumerate(vals):
                    if v and abs(v)>.07*max(np.sum([s[1] for s in series],axis=0)):ax.text(j,base[j]+v/2,f'{v:,.1f}'.rstrip('0').rstrip('.'),ha='center',va='center',color=BG,fontsize=13,weight='bold')
                base+=vals
        else:
            width=.7/len(series)
            for i,(name,vals) in enumerate(series):
                xx=x+(i-(len(series)-1)/2)*width
                ax.bar(xx,vals,width=width*.91,color=C[i%4],label=name)
                for j,v in enumerate(vals):
                    if v: ax.annotate(f'{v:,.2f}'.rstrip('0').rstrip('.'),(xx[j],v),xytext=(0,7 if v>=0 else -16),textcoords='offset points',ha='center',color=FG,fontsize=12)
        ax.set_xticks(x,labels)
        if len(series)>1:
            leg=ax.legend(frameon=False,fontsize=13,loc='upper center',bbox_to_anchor=(.5,1.14),ncol=len(series),labelcolor=FG)
        if spec.get('ylim'):ax.set_ylim(*spec['ylim'])
        elif spec['kind'] in ('bar','stack'):
            vals=np.array([s[1] for s in series]);maxv=vals.sum(axis=0).max() if spec['kind']=='stack' else vals.max();minv=vals.min();ax.set_ylim(min(0,minv*1.3),max(0,maxv*1.22))
        if spec.get('format'): ax.yaxis.set_major_formatter(StrMethodFormatter(spec['format']))
        ax.axhline(0,color=GRID,lw=.9)
    f.text(.06,.06,spec.get('footer','PDV original visual • hypothetical values • no prediction'),fontsize=11,color=SUB)
    f.savefig(path,facecolor=f.get_facecolor(),dpi=105)
    plt.close(f)
def main():
    for p in sorted(D.glob('*.json')):
        for s in json.loads(p.read_text()):
            for i,v in enumerate(s['figures'],1):
                path=R/'shared-assets'/f"p3-credit-{s['key']}-{i}.png"
                if '--missing' not in sys.argv or not path.exists():fig(v,path)
if __name__=='__main__':main()
