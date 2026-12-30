"""Original PDV shipping teaching graphics; run from repository root."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon
OUT=Path(__file__).resolve().parents[2]/'shared-assets'
BG='#102438'; FG='#EDF6FD'; MUT='#B5C9D6'; G='#395569'; C=['#37CFBB','#68B6EF','#FFC66B','#D9A0F0']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':14})
def shell(title,subtitle,footer):
 f=plt.figure(figsize=(14.4,8.4),dpi=100,facecolor=BG)
 f.text(.065,.91,title,fontsize=28,weight='bold',color=FG)
 f.text(.065,.855,subtitle,fontsize=15,color=MUT)
 f.text(.065,.055,footer,fontsize=12,color=MUT)
 return f
def area(f):
 ax=f.add_axes([.065,.15,.87,.62],facecolor=BG);ax.set_xlim(0,12);ax.set_ylim(0,7);ax.axis('off');return ax
def box(ax,x,y,w,h,t,c=C[0],fs=17,face='#1B3A50'):
 ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.025,rounding_size=.14',linewidth=2,edgecolor=c,facecolor=face))
 ax.text(x,y,t,ha='center',va='center',color=FG,fontsize=fs,linespacing=1.2,weight='medium')
def arrow(ax,x1,y1,x2,y2,c=MUT):
 ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=18,color=c,linewidth=2.2,shrinkA=1,shrinkB=1))
def save(f,name):
 f.savefig(OUT/f'p4-ship-{name}.png',dpi=100,facecolor=BG);plt.close(f)
def bars(name,title,subtitle,labels,series,ylabel,footer,fmt=lambda x:str(x),ylim=None):
 f=shell(title,subtitle,footer);ax=f.add_axes([.125,.21,.79,.53],facecolor=BG);x=np.arange(len(labels));n=len(series);w=.64/n
 for i,(lab,vals) in enumerate(series):
  pos=x+(i-(n-1)/2)*w
  ax.bar(pos,vals,w*.9,label=lab,color=C[i])
  for j,v in enumerate(vals):
   ax.annotate(fmt(v),(pos[j],v),xytext=(0,8),textcoords='offset points',ha='center',color=FG,fontsize=15,weight='medium')
 ax.set_xticks(x,labels,color=FG);ax.tick_params(colors=FG,length=0,pad=8,labelsize=14);ax.set_ylabel(ylabel,color=MUT,fontsize=15)
 for s in ax.spines.values():s.set_visible(False)
 ax.grid(axis='y',color=G,alpha=.7);ax.set_axisbelow(True)
 if len(series)>1:ax.legend(loc='upper center',bbox_to_anchor=(.5,1.15),ncol=len(series),frameon=False,labelcolor=FG,fontsize=13)
 if ylim:ax.set_ylim(*ylim)
 else:ax.set_ylim(0,max(max(v) for _,v in series)*1.26)
 save(f,name)
def flow(name,title,subtitle,labels,footer,subline=''):
 f=shell(title,subtitle,footer);ax=area(f)
 n=len(labels);xs=np.linspace(1.45,10.55,n);w=min(2.65,9.9/n);h=2.5
 for i,(x,t) in enumerate(zip(xs,labels)):
  box(ax,x,3.8,w,h,t,C[i%4],fs=17 if n<=4 else 15)
  if i<n-1:arrow(ax,x+w/2+.04,3.8,xs[i+1]-w/2-.06,3.8)
 if subline:ax.text(6,1.45,subline,ha='center',fontsize=16,color=MUT)
 save(f,name)
f=shell('Two commercial models for ocean transport','The vessel is a shared schedule or a contracted carrying asset.','Conceptual diagram • illustrative roles; individual contracts vary.')
ax=area(f)
ax.text(.2,6.45,'LINER SERVICE',color=C[0],fontsize=18,weight='bold');ax.text(.2,2.95,'CHARTERED BULK VOYAGE',color=C[1],fontsize=18,weight='bold')
for i,t in enumerate(['Shipper A','Shipper B','Shipper C']):
 box(ax,1.15,5.5-i*.75,2.25,.62,t,C[0],12);arrow(ax,2.3,5.5-i*.75,4.3,4.75)
box(ax,6,4.75,3.35,1.58,'Scheduled liner\nMany bookings',C[0],18);arrow(ax,7.75,4.75,9.25,4.75);box(ax,10.45,4.75,2.3,1.4,'Service\nnetwork',C[0],16)
box(ax,2.0,1.65,3.5,1.5,'Cargo owner\nCharter contract',C[1],17);arrow(ax,3.8,1.65,5.2,1.65);box(ax,7.1,1.65,3.6,1.5,'Contracted\ncarrying capacity',C[1],17);arrow(ax,9,1.65,10.05,1.65);box(ax,10.9,1.65,1.7,1.5,'Delivery',C[1],15)
save(f,'global-models')
bars('global-tonmiles','More cargo is not the whole story','Global maritime year-over-year growth in 2023',['Physical tonnage','Distance-adjusted\ntransport work'],[('Growth',[2.4,4.2])],'Percent growth (%)','Source: UNCTAD Review of Maritime Transport 2024, overview and Figure I.1.',lambda x:f'{x:.1f}%')
# Container transfer: draw the common box atop each transport platform, with mode illustrations.
f=shell('The same box, three transport modes','A standardized corner interface lets the load travel without unpacking.','Conceptual illustration • vehicles and box proportions are simplified.')
ax=area(f)
for x,t,c in [(2,'Truck',C[0]),(6,'Rail',C[1]),(10,'Ship',C[2])]:
 ax.add_patch(Rectangle((x-1.2,3.4),2.4,1.5,facecolor='#215367',edgecolor=C[0],linewidth=2))
 for v in np.linspace(x-1.0,x+1.0,9):ax.plot([v,v],[3.5,4.8],color='#48869A',lw=1)
 for v in (x-1.2,x+1.05):
  for y in (3.4,4.73):ax.add_patch(Rectangle((v,y),.15,.17,facecolor=C[2]))
 ax.text(x,5.4,'SEALED CONTAINER',ha='center',color=MUT,fontsize=13)
 ax.text(x,1.2,t,ha='center',color=c,fontsize=21,weight='bold')
 if t=='Truck':
  ax.add_patch(Rectangle((x-1.5,2.9),2.9,.42,color=c));ax.add_patch(FancyBboxPatch((x-1.8,2.9),.75,.9,boxstyle='round,pad=.01',facecolor=c))
  for v in (x-1.35,x+.85):ax.add_patch(Circle((v,2.7),.29,facecolor=BG,edgecolor=FG,lw=2))
 elif t=='Rail':
  ax.add_patch(Rectangle((x-1.5,2.92),3,.36,color=c))
  for v in (x-1,x+1):ax.add_patch(Circle((v,2.7),.27,facecolor=BG,edgecolor=FG,lw=2))
  ax.plot([x-1.7,x+1.7],[2.35,2.35],color=MUT,lw=3)
 else:
  ax.add_patch(Polygon([(x-1.65,3.28),(x+1.7,3.28),(x+1.25,2.45),(x-1.05,2.45)],closed=True,facecolor=c))
  ax.plot([x-1.8,x+1.8],[2.2,2.2],color=C[1],lw=2)
for x in [3.45,7.45]:arrow(ax,x,4.15,x+1.05,4.15)
save(f,'container-chain')
f=shell('TEU measures slots, not physical boxes','A nominal 40-foot container occupies two 20-foot equivalents.','Illustrative standard box lengths • width and height are not shown.')
ax=area(f)
for x,w,t in [(2.3,2.6,'20 ft = 1 TEU'),(8.4,5.2,'40 ft = 2 TEU')]:
 ax.add_patch(Rectangle((x-w/2,4.3),w,1.25,facecolor='#1C5663',edgecolor=C[0],lw=2))
 for v in np.linspace(x-w/2+.15,x+w/2-.15,int(w*3)):ax.plot([v,v],[4.4,5.45],color='#4F91A0',lw=1)
 ax.text(x,6.0,t,ha='center',color=FG,fontsize=20,weight='bold')
 if w>3:ax.plot([x,x],[4.3,5.55],ls='--',lw=2,color=C[2])
box(ax,3,2.1,4.6,1.45,'300 × 20-foot + 350 × 40-foot\n650 PHYSICAL BOXES',C[1],15)
arrow(ax,5.4,2.1,6.4,2.1)
box(ax,9.1,2.1,5,1.45,'300 × 1 + 350 × 2\n1,000 TEU',C[0],18)
save(f,'container-teu')
f=shell('The cost of empty capacity','Fixed $1 million voyage cost and 1,000 available TEU slots.','Hypothetical example • excludes incremental cargo handling and other variable costs.')
ax=f.add_axes([.13,.22,.78,.52],facecolor=BG);x=np.linspace(40,100,121);y=1e6/(1000*x/100)
ax.plot(x,y,lw=4,color=C[0])
for a in [60,80,100]:
 b=1e6/(1000*a/100);ax.scatter(a,b,s=95,color=C[2],zorder=3);ax.annotate(f'${b:,.0f}',(a,b),xytext=(0,12),textcoords='offset points',ha='center',color=FG,fontsize=17,weight='bold')
ax.set_xlim(38,104);ax.set_ylim(0,2800);ax.set_xlabel('Loaded share of available slots (%)',color=MUT);ax.set_ylabel('Cost per loaded TEU (USD)',color=MUT);ax.tick_params(colors=FG,length=0);ax.grid(color=G,alpha=.65)
for s in ax.spines.values():s.set_visible(False)
save(f,'economics-load')
bars('economics-fleet','Longer cycles absorb more vessels','A weekly departure schedule needs one ship for every seven days of cycle time.',['42-day round trip','56-day round trip'],[('Ships required',[6,8])],'Number of vessels','Illustrative schedule: 42 ÷ 7 = 6; 56 ÷ 7 = 8; evenly spaced departures.',lambda x:str(x))
f=shell('A shipping hub aggregates smaller markets','Regional feeders connect to hubs; trunk vessels carry consolidated cargo.','Conceptual network topology • not a geographic or navigational map.')
ax=area(f)
for y,t in [(5.7,'A'),(3.55,'B'),(1.4,'C')]:
 box(ax,1.2,y,1.95,1.15,'Feeder '+t,C[1],14);arrow(ax,2.25,y,3.9,3.55,C[1])
for y,t in [(5.7,'D'),(3.55,'E'),(1.4,'F')]:
 box(ax,10.8,y,1.95,1.15,'Feeder '+t,C[1],14);arrow(ax,8.1,3.55,9.75,y,C[1])
box(ax,4.75,3.55,1.8,1.6,'Hub 1',C[0]);box(ax,7.25,3.55,1.8,1.6,'Hub 2',C[0]);arrow(ax,5.7,3.55,6.3,3.55,C[2])
ax.text(6,4.65,'TRUNK',ha='center',color=C[2],fontsize=13,weight='bold')
save(f,'lanes-network')
f=shell('A missed connection can add a week','A small feeder delay crosses the weekly trunk-service cutoff.','Illustrative timing • assumes the next weekly sailing has capacity; not a real schedule.')
ax=area(f);t=[('Mon',1.9),('Tue',3.5),('Next Tue',10.1)]
for label,x in t:ax.text(x,6.35,label,ha='center',color=FG,fontsize=17,weight='bold');ax.plot([x,x],[1.05,6.05],ls='--',color=G)
ax.text(.15,5.2,'ON TIME',color=C[0],weight='bold',fontsize=16);ax.text(.15,2.8,'LATE',color=C[2],weight='bold',fontsize=16)
for y in [4.7,2.35]:ax.plot([.95,10.7],[y,y],color=G,lw=3)
ax.scatter([1.9,3.5],[4.7,4.7],s=170,color=C[0]);arrow(ax,2.03,4.7,3.35,4.7,C[0]);ax.text(1.9,4.27,'Feeder arrives',ha='center',color=MUT,fontsize=13);ax.text(3.5,5.08,'Departs',color=MUT,ha='center',fontsize=14)
ax.scatter([3.5,4.05,10.1],[2.35]*3,s=[160,110,170],color=[C[3],C[2],C[0]]);ax.text(3.5,1.75,'Missed',ha='center',color=C[3],fontsize=13);ax.text(4.05,2.8,'Feeder arrives',ha='left',color=C[2],fontsize=14)
arrow(ax,4.15,2.35,9.94,2.35,C[2]);ax.text(7.2,1.75,'WAIT FOR NEXT SAILING',ha='center',color=C[2],fontsize=15,weight='bold');ax.text(10.1,2.82,'Departs',ha='center',color=C[0],fontsize=14)
save(f,'lanes-timeline')
flow('ports-flow','A terminal is a connected chain','Container flows must be balanced across maritime and inland interfaces.',['Ship & berth','Quay crane','Storage yard','Truck gate\nor rail','Inland\nreceiver'],'Conceptual process • the bottleneck may shift as capacity changes.','Accumulating yard inventory can slow even an efficient quay.')
bars('ports-dwell','The yard fills when containers stay longer','2,000 physical boxes arrive daily; stable long-run arrival and departure rates.',['3-day dwell','5-day dwell'],[('Average stored boxes',[6000,10000])],'Physical boxes','Little’s Law: average stock = arrival rate × average residence time. Hypothetical example.',lambda v:f'{v:,}')
f=shell('One vessel, several independent roles','Registration is one institutional relationship, not a complete ownership map.','Conceptual roles • ownership, commercial contracts and jurisdictions vary in practice.')
ax=area(f)
box(ax,6,3.45,3.2,1.5,'Merchant vessel',C[2],20)
for x,y,t,c in [(2,5.5,'Flag state\nRegistration',C[0]),(6,6,'Registered owner\nLegal title',C[1]),(10,5.5,'Beneficial owner\nEconomic control',C[1]),(2,1.4,'Manager\nShip operations',C[3]),(6,.95,'Charterer\nCapacity agreement',C[3]),(10,1.4,'Cargo interest\nGoods moved',C[3])]:
 box(ax,x,y,3.25,1.2,t,c,15)
 v=np.array([6-x,3.45-y]);v=v/np.linalg.norm(v);a=np.array([x,y])+v*1.0;b=np.array([6,3.45])-v*1.1
 arrow(ax,*a,*b,c)
save(f,'flags-roles')
f=shell('Two complementary layers of oversight','Flag-state implementation remains central; visiting foreign ships may be inspected.','Conceptual illustration • applicable international instruments and national laws determine obligations.')
ax=area(f)
box(ax,2.3,5.6,4,1.25,'Flag-state administration',C[0],17);box(ax,9.7,5.6,4,1.25,'Port-state authority',C[1],17)
box(ax,2.3,3.2,4,1.35,'Statutory surveys\nand certification',C[0],16);arrow(ax,2.3,4.94,2.3,3.9,C[0])
box(ax,9.7,3.2,4,1.35,'Inspection of a\nvisiting foreign ship',C[1],16);arrow(ax,9.7,4.94,9.7,3.9,C[1])
box(ax,6,1,4.45,1.3,'Seaworthiness, safety,\nenvironment and labor',C[2],17)
arrow(ax,3.35,2.49,4.85,1.71,C[0]);arrow(ax,8.65,2.49,7.15,1.71,C[1])
save(f,'flags-control')
# Stylized geographic schematics; shapes are hand-authored to convey regional
# relationships rather than reproducible coordinate locations/navigation.
LAND='#355669'; WATER='#16435E'
def land(ax,pts):
 ax.add_patch(Polygon(pts,closed=True,facecolor=LAND,edgecolor='#7796A6',lw=1.7))
def lab(ax,x,y,t,c=FG,fs=17,ha='center'):
 ax.text(x,y,t,color=c,fontsize=fs,ha=ha,va='center',weight='medium',linespacing=1.3)
def maparea(f):
 ax=area(f);ax.add_patch(FancyBboxPatch((0,.05),12,6.9,boxstyle='round,pad=0,rounding_size=.15',facecolor=WATER,edgecolor=G,lw=1));return ax
f=shell('Malacca links two ocean regions','Water between Sumatra and the Malay Peninsula continues toward East Asian markets.','Original simplified geographical schematic • not to scale or for navigation.')
ax=maparea(f)
# Southeast Asian mainland and Malay Peninsula, stylized north at top
land(ax,[(5.3,6.95),(9.35,6.95),(8.3,5.85),(7.9,5.3),(7,4.9),(6.6,4.25),(6.6,3.7),(7.55,2.75),(7.25,2.4),(6.7,2.6),(6.2,3.2),(5.8,4.15),(5.65,5.25)])
# Sumatra to southwest; island of Borneo indicated east/southeast
land(ax,[(2.65,4.85),(3.25,4.75),(4.1,4.25),(4.7,3.75),(5.2,3.3),(6.5,2),(6.1,1.55),(5.45,1.6),(4.65,2.2),(3.65,3.35),(2.9,4)])
land(ax,[(9.7,2.8),(10.8,3.2),(11.35,2.65),(11.7,1.4),(10.7,.55),(10.05,.9),(9.5,1.65)])
lab(ax,6.75,5.8,'Mainland\nSoutheast Asia',fs=16);lab(ax,6.4,4.25,'Malay\nPeninsula',fs=14);lab(ax,4.1,3.4,'Sumatra',fs=14);lab(ax,10.6,1.85,'Borneo',fs=14)
lab(ax,1.75,2.0,'Indian\nOcean',C[1],22);lab(ax,10.25,5.2,'South China Sea\n/ Pacific region',C[1],17)
ax.plot([4.1,5.05,5.75,6.55,7.55,8.65],[5.3,4.45,3.75,3.1,2.15,3.4],color=C[2],lw=3,ls='--')
lab(ax,3.0,5.8,'Strait of Malacca',C[2],16);arrow(ax,3.9,5.5,4.5,5.02,C[2])
lab(ax,8.7,1.55,'Singapore region',C[2],15);arrow(ax,8.25,1.79,7.65,2.17,C[2])
save(f,'malacca-map')
bars('malacca-oil','Oil flows vary with market conditions','EIA estimates: crude oil, condensate and petroleum products.',['2020','2021','2022','2023','2024'],[('Oil flow',[22.8,22.1,23.0,24.0,22.5])],'Million barrels per day','Source: EIA World Oil Transit Chokepoints, February 2026 analysis, Table 2.',lambda v:f'{v:.1f}',ylim=(0,30))
f=shell('A shorter connection between ocean basins','Suez links the Mediterranean and Red Sea; longer sea routes go around Africa.','Original simplified regional schematic • not to scale; does not depict navigational routes.')
ax=maparea(f)
land(ax,[(1.7,5.65),(3.3,5.95),(4.6,5.8),(5.9,5.9),(6.55,5.9),(6.7,5.2),(7.1,4.7),(7.65,4.1),(7.1,3.4),(6.2,3.45),(5.6,2.25),(4.55,.55),(3.75,.9),(3.15,2.3),(2.6,3.35),(1.8,3.9),(1.25,4.8)])
land(ax,[(.4,6.95),(5.9,6.95),(5.2,6.5),(3.6,6.45),(2.2,6.55),(1.3,6.65)])
land(ax,[(6.95,6.95),(12,6.95),(12,3.72),(10.25,3.6),(9.15,4.1),(8.15,4.55),(7.5,5.2),(6.95,5.95)])
land(ax,[(7.05,5.82),(7.92,5.55),(8.8,4.85),(9.4,4.0),(8.5,3.45),(7.6,4.0),(7.2,4.75)])
lab(ax,4.15,3.5,'AFRICA',fs=22);lab(ax,10,5.7,'ASIA',fs=20);lab(ax,3.85,6.72,'EUROPE',fs=15);lab(ax,4.35,6.18,'Mediterranean',C[1],13)
lab(ax,8.35,3.1,'Red Sea',C[1],14);lab(ax,9.65,1.5,'Indian Ocean',C[1],20);lab(ax,.8,2.6,'Atlantic',C[1],15)
# canal markers and broad conceptual alternative
ax.scatter([6.75],[5.87],color=C[2],s=120,zorder=6);lab(ax,7.3,6.35,'Suez',C[2],17);arrow(ax,7.05,6.18,6.8,5.99,C[2])
lab(ax,8.2,.38,'Around southern Africa',C[3],14);ax.plot([1.3,.65,1.2,2.8,4.6,6.7,8.55],[5.95,4.2,2.25,.95,.27,.65,1.4],color=C[3],lw=2.7,ls='--')
save(f,'suez-map')
bars('suez-cost','The shortcut is worth the ship-days saved','Ten extra sailing days under two hypothetical daily cost assumptions.',['Canal-related\ncharge','10 days ×\n$45,000','10 days ×\n$70,000'],[('Incremental cost',[400,450,700])],'Thousands of US dollars','Illustrative comparison • excludes other differences in delay, fuel profiles, insurance and cargo costs.',lambda v:f'${v:,}k')
f=shell('A lock canal uses elevated inland water','A ship floats as water levels change in isolated chambers.','Conceptual hydraulic profile • not to scale; lock count and elevation are simplified.')
ax=area(f)
ground=[(0,.45),(1.2,.45),(1.2,1.3),(2.2,1.3),(2.2,2.25),(3.3,2.25),(3.3,3.2),(8.7,3.2),(8.7,2.25),(9.8,2.25),(9.8,1.3),(10.8,1.3),(10.8,.45),(12,.45),(12,.07),(0,.07)]
land(ax,ground)
# fill individual water areas from each bottom step
for x1,x2,base,top in [(0,1.2,.45,1.4),(1.2,2.2,1.3,2.2),(2.2,3.3,2.25,3.2),(3.3,8.7,3.2,4.45),(8.7,9.8,2.25,3.2),(9.8,10.8,1.3,2.2),(10.8,12,.45,1.4)]:
 ax.add_patch(Rectangle((x1,base),x2-x1,top-base,facecolor='#448FB6',edgecolor='#7DC5F0',lw=1.3))
for x,y1,y2 in [(1.2,.45,2.45),(2.2,1.3,3.45),(3.3,2.25,4.7),(8.7,2.25,4.7),(9.8,1.3,3.45),(10.8,.45,2.45)]:ax.plot([x,x],[y1,y2],color=C[2],lw=3)
# generic ship on lake
ax.add_patch(Polygon([(5.25,4.7),(6.8,4.7),(6.55,4.3),(5.5,4.3)],facecolor=FG))
ax.add_patch(Rectangle((5.7,4.7),.25,.33,facecolor=FG))
lab(ax,6,5.7,'Elevated freshwater reach\nGatun Lake',C[1],20)
lab(ax,.8,5.1,'Atlantic',C[1],17);lab(ax,11.2,5.1,'Pacific',C[1],17)
lab(ax,2.15,4.65,'Raise',C[2],16);arrow(ax,1.5,3.2,2.65,4.05,C[2])
lab(ax,9.85,4.65,'Lower',C[2],16);arrow(ax,9.35,4.05,10.5,3.2,C[2])
save(f,'panama-profile')
bars('panama-rain','The canal watershed received less rain','Fiscal 2024 rainfall compared with the Authority’s historical reference average.',['Historical\naverage','Fiscal year\n2024'],[('Rainfall',[2660,2118])],'Millimeters of rainfall','Source: Panama Canal Authority FY2024 Annual Report, rainfall section. Rounded deficit ≈20%.',lambda v:f'{v:,} mm')
f=shell('Two passages operate in sequence','Black Sea trade reaches the Aegean through the Sea of Marmara.','Original simplified geographic relationship diagram • not to scale or for navigation.')
ax=maparea(f)
# stylized west/east coastline shapes separating distinct bodies of water
land(ax,[(0,6.95),(4.1,6.95),(4.2,6.1),(4.7,5.5),(4.7,4.35),(3.65,3.8),(3.8,3.0),(2.75,2.6),(2.2,1.1),(0,0.05)])
land(ax,[(8.7,6.95),(12,6.95),(12,.05),(5.9,.05),(5.3,1.2),(4.6,2.05),(4.6,2.8),(5.5,3.25),(5.85,4.4),(5.3,5.1),(5.3,5.65),(6.6,6.2)])
lab(ax,6.8,6.45,'Black Sea',C[1],20);lab(ax,2.1,4.8,'EUROPE',fs=18);lab(ax,9.1,4.8,'ASIA',fs=18);lab(ax,7.35,3.6,'Sea of Marmara',C[1],16);arrow(ax,6.15,3.6,5.05,3.55,C[1]);lab(ax,2.0,.55,'Aegean Sea',C[1],19)
ax.plot([6.2,5,5,4.5,4.2,3.65,2.95],[6.1,5.8,4.65,3.4,2.75,2.25,1.2],color=C[2],lw=3,ls='--')
lab(ax,2.75,5.7,'Bosporus',C[2],16);arrow(ax,3.65,5.55,4.85,5.15,C[2])
lab(ax,7.6,2.0,'Dardanelles',C[2],16);arrow(ax,6.65,2.02,4.3,2.56,C[2])
save(f,'turkish-map')
bars('turkish-flow','Do not add the overlapping flows','EIA 2024 petroleum flow estimates, each measured at a different strait.',['Bosporus','Dardanelles'],[('Oil flow',[3.3,3.6])],'Million barrels per day','Source: EIA World Oil Transit Chokepoints, February 2026 analysis, Table 6. Overlapping cargoes.',lambda v:f'{v:.1f}',ylim=(0,4.5))
f=shell('One connection south, another north','Red Sea shipping between the Indian Ocean and the Mediterranean often uses both waterways.','Original simplified regional schematic • not to scale or for navigation.')
ax=maparea(f)
land(ax,[(0,6.95),(4.05,6.95),(4.4,5.75),(4.6,5),(4.85,4.3),(5.2,3.4),(5.8,2.45),(6.3,1.95),(7.3,1.8),(6.75,1.25),(5.9,.9),(5.4,.05),(0,.05)])
land(ax,[(4.55,6.95),(12,6.95),(12,3.45),(10.95,3.15),(9.2,3.1),(8.0,2.65),(7.1,2.55),(6.05,2.6),(5.8,3.35),(5.45,4.35),(5.1,5.45)])
lab(ax,1.9,4.0,'NORTHEAST\nAFRICA',fs=21);lab(ax,8.8,5,'ARABIAN\nPENINSULA',fs=21);lab(ax,3.3,5.1,'Red Sea',C[1],16);arrow(ax,3.9,5.1,4.95,5.03,C[1]);lab(ax,9.5,1.4,'Gulf of Aden /\nIndian Ocean',C[1],19)
ax.plot([4.4,4.8,5.1,5.55,5.9,6.65],[6.85,5.65,4.7,3.6,2.85,2.15],color=C[2],lw=3,ls='--')
lab(ax,2.2,6.52,'Suez / Mediterranean',C[2],16);arrow(ax,3.3,6.48,4.35,6.76,C[2])
lab(ax,8.7,3.65,'Bab el-Mandeb',C[2],17);arrow(ax,7.7,3.41,6.12,2.66,C[2])
save(f,'bab-map')
bars('bab-flow','Red Sea oil flows changed across the network','Estimated crude oil, condensate and petroleum product flows.',['Bab el-Mandeb','Suez + SUMED\npipeline'],[('2023',[9.3,8.8]),('2024',[4.1,4.8])],'Million barrels per day','Source: EIA World Oil Transit Chokepoints, February 2026 analysis, Table 4. Do not add measures.',lambda v:f'{v:.1f}',ylim=(0,12))
