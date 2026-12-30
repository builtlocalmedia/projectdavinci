"""Reproduce original Priority 4 interdisciplinary graphics; no third-party art."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
R=Path(__file__).resolve().parents[2]
BG='#102638'; FG='#f0f6f9'; SUB='#b0c6d4'; GRID='#355063'
C=['#29ceb2','#6db9f5','#ffbc64','#c795e6']
def page(title,subtitle,foot='PDV original teaching model • hypothetical values, not observed data'):
 f,ax=plt.subplots(figsize=(13.6,7.8),dpi=105,facecolor=BG);ax.set_facecolor(BG)
 f.subplots_adjust(left=.14,right=.93,bottom=.23,top=.75)
 f.text(.06,.93,title,fontsize=24,weight='bold',color=FG,va='center')
 f.text(.06,.855,subtitle,fontsize=13,color=SUB,va='center')
 f.text(.06,.065,foot,fontsize=11,color=SUB)
 return f,ax
def save(f,k):
 f.savefig(R/'shared-assets'/f'p4-external-{k}.png',dpi=105,facecolor=BG);plt.close(f)
def axes(ax,y):
 for sp in ax.spines.values():sp.set_visible(False)
 ax.tick_params(colors=FG,labelsize=13,length=0,pad=9);ax.set_ylabel(y,color=SUB,fontsize=13)
 ax.grid(axis='y',color=GRID,alpha=.7);ax.set_axisbelow(True)
def bars(k,t,sub,labels,series,y,foot=None,ylim=None):
 f,ax=page(t,sub,foot or 'PDV original teaching model • hypothetical values, not observed data');axes(ax,y)
 xx=np.arange(len(labels));w=.72/len(series)
 for i,(name,v) in enumerate(series):
  x=xx+(i-(len(series)-1)/2)*w
  ax.bar(x,v,width=w*.91,color=C[i],label=name)
  for a,b in zip(x,v):ax.annotate(f'{b:,.2f}'.rstrip('0').rstrip('.'),(a,b),xytext=(0,8 if b>=0 else -19),textcoords='offset points',ha='center',fontsize=13,color=FG)
 ax.set_xticks(xx,labels)
 v=np.array([s[1] for s in series]);ax.set_ylim(*(ylim or [min(0,float(v.min())*1.35),max(0,float(v.max())*1.23)]))
 ax.axhline(0,color=GRID)
 if len(series)>1:ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.12),ncol=len(series),labelcolor=FG,fontsize=13)
 save(f,k)
def line(k,t,sub,x,series,y,xt=None,foot=None,ylim=None):
 f,ax=page(t,sub,foot or 'PDV original teaching model • hypothetical values, not observed data');axes(ax,y)
 for i,(name,v) in enumerate(series):ax.plot(x,v,marker='o' if 'demand' not in name else None,linestyle='--' if 'demand' in name else '-',color=C[i],lw=2 if 'demand' in name else 3,ms=7,label=name)
 if xt:ax.set_xticks(x,xt)
 else:ax.set_xticks(x)
 if ylim:ax.set_ylim(*ylim)
 if len(series)>1:ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.13),ncol=len(series),labelcolor=FG,fontsize=13)
 save(f,k)
def flow(k,t,sub,labels,note,arrows=True):
 f,ax=page(t,sub,'PDV original conceptual diagram • simplified');ax.set_position([.06,.23,.88,.52]);ax.axis('off');ax.set_xlim(0,1);ax.set_ylim(0,1)
 n=len(labels);w=.84/n
 for i,label in enumerate(labels):
  x=(i+.5)/n
  ax.add_patch(FancyBboxPatch((x-w/2,.33),w,.34,boxstyle='round,pad=.01,rounding_size=.02',fc='#173b50',ec=C[i%4],lw=1.8))
  ax.text(x,.5,label,ha='center',va='center',color=FG,fontsize=16,linespacing=1.45)
  if arrows and i<n-1:ax.annotate('',((i+1.5)/n-w/2-.01,.5),(x+w/2+.01,.5),arrowprops=dict(arrowstyle='->',lw=1.8,color=SUB))
 ax.text(.5,.13,note,ha='center',color=SUB,fontsize=13);save(f,k)
# Geography: two alternative routes are parallel, not sequential.
f,ax=page('Transport alternatives change bargaining power','Conceptual routes from a landlocked producer to two coastal outlets.','PDV original schematic • no geographic scale or actual route');ax.set_position([.06,.20,.88,.57]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
def box(ax,x,y,w,h,l,c):
 ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.012,rounding_size=.02',fc='#173b50',ec=c,lw=2));ax.text(x,y,l,color=FG,fontsize=17,ha='center',va='center')
box(ax,.14,.5,.22,.25,'Landlocked\nproducer',C[0]);box(ax,.78,.75,.28,.24,'Outlet A\n100,000 t capacity',C[1]);box(ax,.78,.25,.28,.24,'Outlet B\n20,000 t capacity',C[2])
for y,c,l in [(.75,C[1], '$25/t initially'),(.25,C[2],'$34/t initially')]:
 ax.annotate('',(.63,y),(.26,.5),arrowprops=dict(arrowstyle='->',lw=3,color=c));ax.text(.43,(y+.5)/2+(.05 if y>.5 else -.075),l,ha='center',fontsize=14,color=FG)
save(f,'geography-corridors')
bars('geography-cost','Alternative capacity constrains the logistics bill','100,000 tons per year; illustrative route prices and available capacity.',['A only, $25/t','A $37, B $34\nB limited','B has full\ncapacity'],[['Annual cost',[2.5,3.64,3.4]]],'$ million per year')
bars('mexico-trade','U.S.–Mexico merchandise trade in 2024','Calendar year, nominal dollars; excludes services.',['U.S. exports\nto Mexico','U.S. imports\nfrom Mexico'],[['Goods trade',[334.49,503.11]]],'$ billion','Source: U.S. Census Bureau, historical goods trade balance table, 2024.')
flow('mexico-crossings','Repeated border waits compound lead time','Illustrative production sequence; each border wait adds four hours.',['Casting','Crossing 1\n+4 h','Machining\nCrossing 2: +4 h','Assembly\nCrossing 3: +4 h'],'Total additional travel time: 12 hours • 500 extra units in transit at 1,000/day.')
flow('sea-system','Maritime capability is a system','Each complementary capability supports reliable commercial service.',['Vessels &\ncrews','Port & inland\nconnections','Finance &\ninsurance','Legal access &\nsafety'],'Reliable navigation and service require these functions together.',False)
bars('sea-cost','A disruption increases the cost of a voyage','Illustrative full-voyage costs, 2,000 equivalent revenue units.',['Normal voyage','Extra insurance','Extra schedule\ncost','Disrupted voyage'],[['Cost',[400,80,120,600]]],'$ thousands')
flow('ukraine-chain','Agriculture requires a connected value chain','Conceptual production stages, not a specific export route.',['Cultivation &\nharvest','Conditioning &\nstorage','Processing or\ntrading','Domestic or\nexport buyers'],'Storage separates the harvest season from sales throughout the year.')
bars('ukraine-price','Higher logistics costs shrink the origin residual','Destination price held at $260 per metric ton.',['Before cost rise','After cost rise'],[['Delivered price',[260,260]],['Logistics',[50,100]],['Origin residual',[210,160]]],'$ per metric ton')
line('water-season','Equal annual precipitation, different seasonality','Two constructed regions each receive 600 mm per year.',list(range(1,13)),[['Region A',[50]*12],['Region B',[150]*3+[150/9]*9],['Simplified crop demand',[50]*12]],'mm per month',['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],ylim=(0,170))
bars('water-recharge','Pumping above recharge reduces storage','Isolated annual accounting, excluding other aquifer interactions.',['Lower extraction','Higher extraction'],[['Recharge',[80,80]],['Withdrawal',[70,110]],['Net storage change',[10,-30]]],'million cubic meters per year')
line('network-pairs','Potential pairs increase faster than user count','For n compatible participants: n(n − 1)/2.',list(range(2,12)),[['Possible pairs',[n*(n-1)//2 for n in range(2,12)]]],'undirected possible pairs',ylim=(0,60))
bars('network-interoperation','Interoperation unlocks cross-network connections','Seven users in A and four in B; all potential pairs, not measured use.',['A only','B only','Separate total','Cross-service','Connected total'],[['Pairs',[21,6,27,28,55]]],'possible undirected pairs')
bars('commons-incentive','Private benefits and social costs diverge','One extra animal on a shared pasture with ten users.',['Private gain','Owner share\nof damage','Total damage','Group net'],[['Illustrative value',[100,15,150,-50]]],'currency units')
line('commons-stock','Extraction above replenishment shrinks a resource','Initial stock 100; fixed regeneration 12 per period (not a biological model).',list(range(6)),[['Harvest 12',[100]*6],['Harvest 18',[100-6*t for t in range(6)]]],'stock units',ylim=(0,115))
f,ax=page('What a short historical record can miss','Conceptual outcome range, not a fitted distribution or measured probability.','PDV original conceptual illustration • no real probability estimates')
axes(ax,'Relative model frequency');x=np.linspace(-3,5,300);ax.plot(x,np.exp(-x*x/2),color=C[1],lw=3);ax.axvspan(-2,2,alpha=.18,color=C[0]);ax.axvspan(2,5,alpha=.17,color=C[2]);ax.text(0,.48,'Typical historical\nobservations',ha='center',fontsize=17,color=FG);ax.text(3.5,.43,'Beyond familiar\nexperience',ha='center',fontsize=17,color=FG);ax.set_xticks([-2,0,2,5],['Low','Typical','High','Extreme']);ax.set_yticks([]);ax.set_ylim(0,1.08);save(f,'swan-range')
bars('swan-runway','Runway depends on net cash burn','Illustrative $600,000 liquid funds; no estimate of disruption probability.',['$100k monthly\ncosts','Costs rise\nto $150k','$40k receipts;\n$100k costs'],[['Months',[6,4,10]]],'months')
flow('path-feedback','Existing adoption shapes future choices','Conceptual path dependence; not proof of inefficient lock-in.',['Early adoption','Complementary\nassets & skills','Compatibility\nbenefits','Lower cost\nto continue'],'Feedback: continuing adoption strengthens the existing ecosystem.')
line('path-cost','One-time conversion changes the cost comparison','Old: $35k/year. New: $30k upfront plus $25k/year. No discounting.',list(range(6)),[['Continue',[35*t for t in range(6)]],['Migrate',[30+25*t for t in range(6)]]],'cumulative $ thousands',ylim=(0,200))
