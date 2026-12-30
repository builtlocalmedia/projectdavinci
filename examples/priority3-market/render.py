"""Render original lesson visuals from figure-spec JSON. Run from any directory."""
from pathlib import Path
import json, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
ROOT=Path(__file__).resolve().parents[2]
BG='#f3f7fb'; INK='#182d40'; BLUE='#205c8a'; TEAL='#087f76'; ORANGE='#bb641d'; PURPLE='#786397'
def render(spec):
    fig=plt.figure(figsize=(14.4,8.4),dpi=100,facecolor=BG)
    fig.text(.07,.94,spec['title'],fontsize=24,fontweight='bold',color=INK,va='top')
    fig.text(.07,.879,spec.get('subtitle','Hypothetical teaching example; not market data.'),fontsize=15,color='#516678',va='top')
    kind=spec['type']
    ax=fig.add_axes([.11,.22,.80,.58] if kind=='bar' and spec.get('note') else [.11,.16,.80,.64],facecolor=BG)
    kind=spec['type']
    if kind=='flow':
        ax.set_axis_off(); nodes=spec['nodes']; n=len(nodes); xs=np.linspace(.11,.89,n)
        width=min(.23,.80/n); height=.36
        for i,(x,t) in enumerate(zip(xs,nodes)):
            ax.add_patch(FancyBboxPatch((x-width/2,.5-height/2),width,height,boxstyle='round,pad=.015',transform=ax.transAxes,facecolor=[BLUE,TEAL,ORANGE,PURPLE][i%4],edgecolor='none'))
            ax.text(x,.50,'\n'.join(textwrap.wrap(t, max(12,int(width*72)))),fontsize=13.5,color='white',fontweight='bold',ha='center',va='center',transform=ax.transAxes)
            if i+1<n:ax.annotate('',xy=(xs[i+1]-width/2-.009,.5),xytext=(x+width/2+.009,.5),xycoords='axes fraction',arrowprops={'arrowstyle':'->','lw':2.6,'color':INK})
        ax.text(.5,.09,'\n'.join(textwrap.wrap(spec.get('note',''),90)),transform=ax.transAxes,ha='center',va='center',fontsize=15,color=INK)
    elif kind=='bar':
        vals=spec['values']; labels=['\n'.join(textwrap.wrap(s,17)) for s in spec['labels']]
        colors=[BLUE,TEAL,ORANGE,PURPLE]
        x=np.arange(len(vals)); bars=ax.bar(x,vals,color=[colors[i%4] for i in x],width=.58)
        ax.set_xticks(x,labels,fontsize=15);ax.tick_params(axis='y',labelsize=14)
        lo=min(0,min(vals));hi=max(0,max(vals));span=hi-lo or 1
        ax.set_ylim(lo-span*.13 if lo<0 else 0,hi+span*.20)
        for rect,v in zip(bars,vals): ax.text(rect.get_x()+rect.get_width()/2,v+(span*.035 if v>=0 else -span*.035),f'{v:,.3f}'.rstrip('0').rstrip('.'),fontsize=16,ha='center',va='bottom' if v>=0 else 'top',color=INK,fontweight='bold')
        ax.set_ylabel(spec.get('ylabel','Value'),fontsize=16,color=INK);ax.axhline(0,color='#8ca2b2',lw=1);ax.grid(axis='y',alpha=.22);ax.set_axisbelow(True)
        for s in ['top','right']:ax.spines[s].set_visible(False)
        if spec.get('note'):fig.text(.5,.085,'\n'.join(textwrap.wrap(spec['note'],95)),ha='center',fontsize=13,color=INK)
    elif kind=='line':
        x=spec['x']; colors=[BLUE,TEAL,ORANGE,PURPLE]
        for i,series in enumerate(spec['series']):
            ax.plot(x,series['y'],color=colors[i],marker=['o','s','D','^'][i],lw=3,ms=7,label=series['name'])
        ax.axhline(0,color='#8ca2b2',lw=1);ax.grid(alpha=.25)
        ax.set_xlabel(spec.get('xlabel',''),fontsize=15);ax.set_ylabel(spec.get('ylabel',''),fontsize=15);ax.tick_params(labelsize=14)
        if type(x[0])==str: ax.set_xticks(range(len(x)),['\n'.join(textwrap.wrap(a,15)) for a in x],fontsize=13)
        ax.legend(loc='best',frameon=False,fontsize=13)
        for s in ['top','right']:ax.spines[s].set_visible(False)
    else:raise ValueError(kind)
    fig.text(.07,.045,spec.get('foot','PDV original illustration. Educational only.'),fontsize=12,color='#516678')
    p=ROOT/'shared-assets'/spec['filename']; fig.savefig(p,dpi=100,facecolor=BG);plt.close(fig)
if __name__=='__main__':
    import sys
    files=sorted(Path(__file__).parent.glob('figures-*.json'))
    for file in files:
        if len(sys.argv)>1 and file.stem not in sys.argv[1:]:continue
        for spec in json.loads(file.read_text()):render(spec)
