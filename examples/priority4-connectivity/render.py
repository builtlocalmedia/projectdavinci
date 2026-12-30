"""Original PDV connectivity teaching graphics; deterministic from explicit data."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
import json,sys
R=Path(__file__).resolve().parents[2]
D=Path(__file__).resolve().parent
BG='#102437'; FG='#f0f6f8'; SUB='#bed2dc'; GRID='#38576b'; C=['#1dbcae','#65b4f4','#ffc46e','#d69ef1']
def draw(d):
 f,ax=plt.subplots(figsize=(14,8),dpi=105,facecolor=BG)
 f.subplots_adjust(left=.13,right=.94,bottom=.23,top=.73)
 ax.set_facecolor(BG)
 f.text(.055,.92,d['title'],color=FG,fontsize=25,weight='bold',va='center')
 f.text(.055,.855,d['subtitle'],color=SUB,fontsize=13,va='center')
 kind=d['kind']
 if kind in ('matrix','flow','cards'):
  ax.set_position([.055,.20,.89,.58]);ax.axis('off');ax.set_xlim(0,1);ax.set_ylim(0,1)
  rows=d['rows']; nr=len(rows)
  for j,row in enumerate(rows):
   n=len(row); y=1-(j+.5)/nr; h=.64/nr
   for i,v in enumerate(row):
    x=(i+.5)/n; w=.86/n
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.012,rounding_size=.018',fc='#193c50',ec=C[i%4],lw=1.7))
    maxlen=max(map(len,v.split('\n')))
    fs=min(21, int(110/n/max(1,maxlen/10)))
    fs=max(fs,15)
    ax.text(x,y,v,ha='center',va='center',color=FG,fontsize=fs,linespacing=1.45)
    if kind=='flow' and i<n-1:
     ax.annotate('',xy=((i+1.5)/n-w/2-.006,y),xytext=(x+w/2+.006,y),arrowprops=dict(arrowstyle='->',lw=2,color=SUB))
  if d.get('feedback'):
   ax.plot([.875,.875,.125],[.83,.94,.94],color=SUB,lw=2)
   ax.annotate('',xy=(.125,.83),xytext=(.125,.94),arrowprops=dict(arrowstyle='->',lw=2,color=SUB))
   ax.text(.5,.95,'Feedback correction',ha='center',va='bottom',color=SUB,fontsize=14)
 else:
  for s in ax.spines.values():s.set_visible(False)
  ax.tick_params(colors=FG,labelsize=13,length=0,pad=9)
  ax.grid(axis='y',color=GRID,linewidth=.8);ax.set_axisbelow(True)
  ax.set_ylabel(d['unit'],color=SUB,fontsize=13)
  labels=d['labels'];xx=np.arange(len(labels));series=d['series'];width=.7/len(series);maxv=max(max(v) for _,v in series)
  for j,(n,vv) in enumerate(series):
   pos=xx+(j-(len(series)-1)/2)*width
   ax.bar(pos,vv,width=width*.90,color=C[j%4],label=n)
   for x,v in zip(pos,vv):ax.annotate(f'{v:,.2f}'.rstrip('0').rstrip('.'),(x,v),xytext=(0,7),textcoords='offset points',ha='center',color=FG,fontsize=13)
  ax.set_ylim(0,maxv*1.24);ax.set_xticks(xx,labels)
  if len(series)>1:ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.15),ncol=len(series),labelcolor=FG,fontsize=13)
 f.text(.055,.07,d['footer'],color=SUB,fontsize=12)
 f.savefig(R/'shared-assets'/('p4-connect-'+d['key']+'.png'),dpi=105,facecolor=BG);plt.close(f)
def main():
 for d in json.loads((D/'figures.json').read_text()):
  if not sys.argv[1:] or any(d['key'].startswith(k) for k in sys.argv[1:]):draw(d)
if __name__=='__main__':main()
