"""Reproduce original Priority 5 city and opportunity graphics; no third-party art."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['text.parse_math']=False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, RegularPolygon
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
 f.savefig(R/'shared-assets'/f'p5-city-{k}.png',dpi=105,facecolor=BG);plt.close(f)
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
 v=np.array([s[1] for s in series]);ax.set_ylim(*(ylim or [min(0,float(v.min())-float(v.max())*.14),max(0,float(v.max())*1.23)]))
 ax.axhline(0,color=GRID)
 if len(series)>1:ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.13),ncol=len(series),labelcolor=FG,fontsize=12)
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
def blank(t,s,foot='PDV original conceptual diagram • simplified, not to scale'):
 f,ax=page(t,s,foot);ax.set_position([.06,.21,.88,.56]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off');return f,ax
def box(ax,x,y,w,h,l,c,fs=16):
 ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.010,rounding_size=.018',fc='#173b50',ec=c,lw=2,zorder=4));ax.text(x,y,l,color=FG,fontsize=fs,ha='center',va='center',linespacing=1.3,zorder=5)
def arrow(ax,x1,y1,x2,y2,c=SUB,style='->',lw=2):
 ax.annotate('',(x2,y2),(x1,y1),arrowprops={'arrowstyle':style,'color':c,'lw':lw})
def stack(k,t,sub,labels,series,y,foot=None):
 f,ax=page(t,sub,foot or 'PDV original teaching model • hypothetical values, not observed data');axes(ax,y)
 x=np.arange(len(labels));bottom=np.zeros(len(labels))
 for i,(name,v) in enumerate(series):
  ax.bar(x,v,bottom=bottom,width=.55,color=C[i],label=name)
  for j,val in enumerate(v):
   if val>max(np.sum([a[1] for a in series],axis=0))*.035:ax.text(x[j],bottom[j]+val/2,f'{val:,.1f}'.rstrip('0').rstrip('.'),ha='center',va='center',fontsize=14,weight='bold',color=BG)
  bottom+=v
 for xx,tot in zip(x,bottom):ax.annotate(f'{tot:,.2f}'.rstrip('0').rstrip('.'),(xx,tot),xytext=(0,7),textcoords='offset points',ha='center',color=FG,fontsize=13)
 ax.set_xticks(x,labels);ax.set_ylim(0,max(bottom)*1.23);ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.12),ncol=len(series),labelcolor=FG,fontsize=13);save(f,k)
bars('distance','Distance and travel time are different measures','Travel time = distance ÷ average speed.','12 km at 18 km/h|20 km at 60 km/h'.split('|'),[['Minutes',[40,20]]],'minutes')
stack('site-cost','The higher-rent site can have a lower total cost','5,000 shipments/year; A costs $18 per shipment, B $8.',['Isolated site A','Market-adjacent site B'],[['Annual rent',[60,100]],['Shipment cost',[90,40]]],'$ thousands per year')
# Three independent mechanisms, not a causal sequence.
f,ax=blank('Three mechanisms of agglomeration','Sharing, matching and learning can each make proximity valuable.')
for i,(l,ex) in enumerate([('SHARING','Several firms support\none specialist lab'),('MATCHING','Many employers and\na larger skill pool'),('LEARNING','Interactions transfer\nexperience and ideas')]):
 x=(i+.5)/3;box(ax,x,.56,.27,.40,l+'\n\n'+ex,C[i],17)
 ax.text(x,.19,['Lower shared costs','Better job and supplier fit','Faster knowledge exchange'][i],color=SUB,ha='center',fontsize=13)
save(f,'agglomeration')
bars('lab-cost','More customers spread a laboratory’s fixed cost','Fixed $400k/year plus $100/test; 400 tests per factory.',['1 factory\n400 tests','2 factories\n800 tests','4 factories\n1,600 tests'],[['Average cost',[1100,600,350]]],'$ per test')
flow('port-chain','A port is a transfer node, not an isolated asset','Conceptual port–city–hinterland connections.',['Maritime\nservices','Port terminal\n& yard','Rail, road &\nwarehousing','Manufacturers\n& markets'],'Local services and jobs complement the physical transfer.')
f,ax=page('Longer dwell consumes yard capacity','2,000 units/day × average dwell time; stable-flow model.');axes(ax,'average units in yard')
xx=[0,1];ax.bar(xx,[6000,10000],color=[C[0],C[1]],width=.53);ax.axhline(8000,color=C[2],lw=2.5,ls='--');ax.text(.50,8360,'8,000 positions',ha='center',color=C[2],fontsize=13);ax.set_xticks(xx,['3 days','5 days']);ax.set_ylim(0,12200)
for x,y in zip(xx,[6000,10000]):ax.text(x,y+250,f'{y:,}',color=FG,ha='center',fontsize=15)
save(f,'port-dwell')
f,ax=blank('Airport access influences a wider regional economy','Schematic hub, connecting corridors and complementary services.')
box(ax,.5,.53,.22,.24,'Air cargo hub\n& passenger airport',C[0],16)
for x,y,l,c in [(.16,.72,'Time-sensitive\ndistribution',C[1]),(.84,.72,'Regional service\n& visitor market',C[2]),(.16,.28,'Surface freight\ncorridor',C[3]),(.84,.28,'Industrial suppliers\n& workforce',C[1])]:
 box(ax,x,y,.23,.23,l,c,15);arrow(ax,x+(.125 if x<.5 else -.125),y,.385 if x<.5 else .615,.53,c,'<->')
save(f,'airport-network')
f,ax=page('Time-sensitive demand determines the rent premium','Each qualifying order avoids an illustrative $250 in costs; annual premium $40,000.');axes(ax,'$ thousands per year')
x=np.arange(0,221,20);ax.plot(x,x*.25,color=C[0],lw=3,label='Avoided cost');ax.axhline(40,ls='--',color=C[2],lw=2,label='Location premium');ax.scatter([160],[40],s=90,c=C[1],zorder=5);ax.annotate('Break-even: 160 orders',(160,40),xytext=(85,47),ha='left',color=FG,fontsize=14,arrowprops=dict(arrowstyle='->',color=FG));ax.set_xlabel('qualifying orders/year',color=SUB,fontsize=13);ax.set_ylim(0,65);ax.legend(frameon=False,labelcolor=FG,loc='upper left',fontsize=13);save(f,'airport-cost')
# two alternative road patterns in separate panels
f,ax=blank('An interchange redistributes roadside access','Old through-road versus limited-access bypass; not an actual geography.')
for yy,lab in [(.72,'Older through-town route'),(.23,'New bypass and interchange')]:
 ax.text(.025,yy+.16,lab,fontsize=16,weight='bold',color=FG)
 ax.plot([.08,.92],[yy,yy],color=C[1],lw=6,solid_capstyle='round')
 if yy>.5:
  for x,l in [(.25,'Fuel'),(.5,'Shops'),(.75,'Lodging')]:
   ax.plot([x,x],[yy,yy-.09],color=SUB,lw=2);box(ax,x,yy-.16,.16,.1,l,C[0],13)
 else:
  ax.plot([.49,.49],[yy,yy-.12],color=C[2],lw=5)
  box(ax,.49,yy-.13,.22,.10,'Interchange',C[2],13)
  box(ax,.78,yy-.13,.24,.10,'New service sites',C[0],13)
  arrow(ax,.61,yy-.13,.65,yy-.13,C[0])
save(f,'highway-map')
bars('highway-time','Network improvement cuts travel time','Illustrative one-way trip; loading and unloading excluded.',['300 mi at 40 mph','290 mi at 55 mph'],[['Travel hours',[7.5,290/55]]],'hours')
f,ax=blank('Railway nodes give passing traffic local functions','Illustrative junction; not a real track layout or operating plan.')
ax.plot([.08,.92],[.54,.54],c=C[1],lw=5);ax.plot([.40,.58],[.54,.85],c=C[1],lw=4);ax.plot([.4,.62],[.54,.24],c=C[1],lw=4)
for x,y,l,c in [(.18,.72,'Through service',C[1]),(.48,.54,'Junction',C[0]),(.76,.78,'Freight exchange',C[2]),(.74,.21,'Workshop &\nlocal industry',C[3])]:box(ax,x,y,.22,.15,l,c,14)
arrow(ax,.58,.57,.67,.69,C[2]);arrow(ax,.62,.24,.63,.21,C[3])
ax.text(.1,.08,'Access requires a service arrangement, not simply a track nearby.',color=SUB,fontsize=13)
save(f,'rail-node')
stack('rail-jobs','A workshop loss can affect the wider town','Hypothetical employment; indirect case is not an estimated multiplier.',['Before','Direct loss only','With wider spillover'],[['Workshop jobs',[1000,600,600]],['Other jobs',[600,600,500]]],'jobs')
bars('detroit','Detroit city population across three censuses','Decennial counts for the city, not the metropolitan region.',['1950 Census','2010 Census','2020 Census'],[['Population',[1849568,713777,639111]]],'residents','Source: U.S. Census Bureau, 2010 historical city table and QuickFacts.')
bars('decay-cost','Fewer accounts increase fixed cost per account','Annual fixed network cost $20 million; variable cost excluded.',['50,000 accounts','40,000 accounts','30,000 accounts'],[['Fixed cost/account',[400,500,20e6/30000]]],'$ per account per year')
f,ax=blank('A hierarchy of service catchments','High-threshold specialist facilities serve a wider area than everyday shops.')
ax.add_patch(Circle((.5,.50),.42,fc='#284660',ec=C[1],lw=2,alpha=.45))
ax.add_patch(Circle((.5,.50),.17,fc='#173b50',ec=C[2],lw=2))
for x,y in [(.28,.6),(.71,.66),(.29,.27),(.76,.34)]:
 ax.add_patch(Circle((x,y),.09,fc='#173b50',ec=C[0],lw=2));ax.text(x,y,'Local\nshop',color=FG,ha='center',va='center',fontsize=12)
ax.text(.5,.5,'Regional\nspecialist',color=FG,ha='center',va='center',fontsize=16)
ax.text(.5,.94,'Wider regional catchment',color=C[1],ha='center',fontsize=14);ax.text(.04,-.02,'Simplified areas represent travel and demand, not actual geometry.',color=SUB,fontsize=13)
save(f,'central-map')
bars('central-threshold','Different services require different kinds of demand','Annual fixed cost ÷ contribution per transaction.',['Local shop\n$120k ÷ $30','Specialist tests\n$400k ÷ $200'],[['Break-even transactions',[4000,2000]]],'annual transactions')
# Supplemental figures for already-original course; preserve existing figures and prose.
bars('opportunity-population','The same population headline can hide different causes','Natural change, domestic migration, international migration and residual.',['Monroe','Henry','Bibb'],[['Births − deaths',[-100,929,126]],['Net domestic',[904,2889,-129]],['Net international',[21,607,376]],['Residual',[-4,-44,7]]],'people, 2023–24','Source: U.S. Census Bureau, Vintage 2024 county estimates and components.')
stack('opportunity-housing','Housing can grow faster than occupied units','Illustrative stock: 10,000 → 10,480 housing units.',['Initial','After construction &\noccupancy changes'],[['Occupied',[9500,9860]],['Vacant',[500,620]]],'housing units')
bars('opportunity-lq','Specialization ratios depend on denominator and benchmark','All cases hold manufacturing employment at 2,400 jobs.',['Initial vs\n10% reference','After other jobs fall\nvs 10% reference','Initial vs\n25% region'],[['Location quotient',[2,2.4,.8]]],'location quotient')
bars('opportunity-energy','Peak capacity and annual energy are different','Both examples peak at 50 MW; average load differs.',['50 MW\nsteady load','30 MW\naverage load'],[['Annual energy',[438000,262800]]],'MWh/year')
stack('opportunity-visitors','Personal and business spending reconcile the visitor total','Hawaiʻi calendar 2024 nominal spending: $20,578m personal + $141.7m business.',['Total visitor spending'],[['Personal expenditures',[20578]],['Supplemental business',[141.7]]],'$ million','Source: Hawaiʻi DBEDT 2024 Annual Visitor Research Report, Table 1.')
# cost bridge, explicit arithmetic
bars('opportunity-hotel','Operating surplus does not guarantee debt coverage','Fictional 8-room hotel, 60% occupancy, $180 room rate.',['Room revenue','Variable costs','Fixed & reserve','Before debt','After $50k debt'],[['Annual values',[315.36,78.84,190,46.52,-3.48]]],'$ thousands/year')
