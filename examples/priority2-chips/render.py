"""Original pedagogical semiconductor diagrams. Run from any directory."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Circle
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'shared-assets'
BG='#f6f9fc'; INK='#10293e'; MUTED='#4b6579'; BLUE='#2969a4'; TEAL='#14877a'; ORANGE='#ca7230'; PURPLE='#78569e'; GRAY='#cfdae4'; WHITE='#ffffff'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':17, 'text.color':INK, 'axes.labelcolor':INK, 'xtick.color':MUTED,'ytick.color':MUTED})
def canvas(title,sub):
    f,ax=plt.subplots(figsize=(12,7),dpi=120)
    f.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_position([.035,.07,.93,.75]); ax.set_xlim(0,12); ax.set_ylim(0,6); ax.axis('off')
    f.text(.045,.935,title,size=26,weight='bold',color=INK)
    f.text(.045,.881,sub,size=15,color=MUTED)
    return f,ax
def txt(ax,x,y,s,size=16,c=INK,weight='normal',ha='center',va='center'):
    ax.text(x,y,s,ha=ha,va=va,fontsize=size,color=c,weight=weight,linespacing=1.18)
def box(ax,x,y,w,h,s,c=BLUE,size=17,fill=None):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.035,rounding_size=.09",facecolor=fill or c,edgecolor=c,linewidth=1.6))
    txt(ax,x+w/2,y+h/2,s,size,WHITE if fill is None else c,'bold')
def rect(ax,x,y,w,h,c,edge=None,lw=1.3):
    ax.add_patch(Rectangle((x,y),w,h,color=c,ec=edge or c,lw=lw))
def arrow(ax,x,y,a,b,c=MUTED,style='-|>',lw=2.3):
    ax.add_patch(FancyArrowPatch((x,y),(a,b),arrowstyle=style,mutation_scale=18,linewidth=lw,color=c,shrinkA=2,shrinkB=2))
def finish(f,name,foot):
    f.text(.045,.027,foot,fontsize=13,color=MUTED)
    f.savefig(OUT/f'p2-chip-{name}.png',dpi=120,facecolor=BG);plt.close(f)
def panel(ax,x,y,w,h):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.025,rounding_size=.10",fc=WHITE,ec=GRAY,lw=1.5))
def axes(title,sub,ylabel,xlabel=None):
    f,ax=canvas(title,sub)
    ax.set_position([.12,.16,.82,.65]);ax.axis('on');ax.set_xlim(auto=True);ax.set_ylim(auto=True)
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['left','bottom']].set_color(GRAY)
    ax.grid(axis='y',color=GRAY,alpha=.8);ax.set_axisbelow(True)
    ax.set_ylabel(ylabel,fontsize=17)
    if xlabel:ax.set_xlabel(xlabel,fontsize=17)
    return f,ax
def timeline(name,title,sub,items,foot):
    f,ax=canvas(title,sub)
    xs=np.linspace(1.35,10.65,len(items))
    arrow(ax,xs[0],3.12,xs[-1]+.25,3.12,BLUE,lw=3.2)
    for i,(x,(year,label,note)) in enumerate(zip(xs,items)):
        color=TEAL if i%2 else BLUE
        ax.add_patch(Circle((x,3.12),.17,fc=color,ec=WHITE,lw=2,zorder=5))
        pos=4.00 if i%2==0 else 2.12
        txt(ax,x,pos,year,21,color,'bold')
        txt(ax,x,pos+0.59 if i%2==0 else pos-.61,label,18,INK,'bold')
        txt(ax,x,pos+1.15 if i%2==0 else pos-1.18,note,13,MUTED)
    finish(f,name,foot)

timeline('history-timeline','From individual switches to integrated circuits','A change in device physics became a change in the unit of production.',[
 ('Before 1947','Relays / tubes','Separate devices'),('1947','Transistor','Germanium contacts'),('1959','Planar process','Protected junctions'),('1960','MOS device','Insulated gate')], 'Sources: Bardeen Nobel lecture (1956); Computer History Museum.')
f,ax=canvas('Manufacturing connections together','Separate parts versus many devices created and connected on one die.')
for x,label in [(0.15,'Discrete assembly'),(6.15,'Integrated circuit')]:
    panel(ax,x,.4,5.7,5.1);txt(ax,x+2.85,5.08,label,20,INK,'bold')
# PCB
rect(ax,.60,1.15,4.80,1.0,TEAL)
for i in range(3):
    x=.95+i*1.52
    box(ax,x,2.45,1.05,1.15,'Part',BLUE,14)
    for dx in [.15,.85]:ax.plot([x+dx,x+dx],[2.45,2.05],c=ORANGE,lw=3)
    if i<2:ax.plot([x+.85,x+1.52+.15],[1.65,1.65],c=WHITE,lw=3)
txt(ax,3,.65,'Individual packages, leads and board wiring',14,MUTED)
rect(ax,6.65,1.20,4.65,2.9,BLUE)
for i in range(3):
    x=7.0+i*1.42;rect(ax,x,1.65,1.0,.75,TEAL,WHITE)
    if i<2:ax.plot([x+.5,x+.5,x+1.42+.5,x+1.42+.5],[2.4,3.4,3.4,2.4],c='#ffbf71',lw=4)
    txt(ax,x+.5,2.02,'Device',11,WHITE,'bold')
txt(ax,9,3.80,'Patterned wiring',15,WHITE,'bold')
txt(ax,9,.65,'Many devices share one silicon substrate',14,MUTED)
finish(f,'history-integration','Conceptual plan view; dimensions and device counts are not to scale.')

f,ax=axes('Resolution changes with numerical aperture','Rayleigh illustration: constant k1 = 0.32; wavelength = 13.5 nm','Feature dimension (nm)')
v=[.32*13.5/.33,.32*13.5/.55]
b=ax.bar(['NA 0.33','NA 0.55'],v,color=[BLUE,TEAL],width=.55)
ax.set_ylim(0,16);ax.bar_label(b,labels=[f'{x:.2f} nm' for x in v],padding=6,fontsize=21,weight='bold')
finish(f,'euv-resolution','Illustrative calculation (not node labels); NA platforms from ASML.')
f,ax=canvas('An EUV machine uses a reflective light path','The light path operates in vacuum; ordinary glass would absorb the radiation.')
panel(ax,.15,.45,11.7,5.0)
for (x,y,w,h,s,c) in [(.55,3.65,2.3,1.1,'Laser pulses',ORANGE),(3.30,3.65,2.3,1.1,'Tin plasma',BLUE),(6.1,3.65,2.3,1.1,'Collector\nmirror',TEAL),(8.9,3.65,2.3,1.1,'Reflective\nreticle',PURPLE),(8.9,1.5,2.3,1.1,'Projection\nmirrors',TEAL),(5.8,1.5,2.5,1.1,'Coated wafer',BLUE)]:
    box(ax,x,y,w,h,s,c,17)
for a,b in [(2.85,3.30),(5.60,6.1),(8.4,8.9)]:arrow(ax,a,4.2,b,4.2)
arrow(ax,10.05,3.65,10.05,2.60);arrow(ax,8.9,2.05,8.3,2.05)
txt(ax,2.85,1.9,'Tin droplets emit EUV\nwhen struck by laser pulses.',16,MUTED)
finish(f,'euv-path','Conceptual flow, not an optical or engineering layout. Source: ASML.')

f,ax=canvas('Node names are not physical measurements','Two useful dimensions describe repeat spacing of features.')
panel(ax,.25,.40,7.30,5.15);panel(ax,7.85,.40,3.85,5.15)
# gate lines vertical and metal lines horizontal
for i in range(4):
    x=1.2+i*1.65;rect(ax,x,1.80,.48,3.08,TEAL)
for i in range(3):
    y=2.13+i*1.05;rect(ax,.75,y,6.32,.33,BLUE)
arrow(ax,1.44,1.45,3.09,1.45,TEAL,'<->');txt(ax,2.25,1.04,'Gate pitch',16,TEAL,'bold')
arrow(ax,6.90,2.29,6.90,3.34,BLUE,'<->');txt(ax,6.62,2.80,'',16)
txt(ax,9.78,4.70,'Illustrative pitches',20,INK,'bold')
txt(ax,9.78,3.90,'Gate: 80 → 60 nm',17,TEAL)
txt(ax,9.78,3.28,'Metal: 60 → 45 nm',17,BLUE)
txt(ax,9.78,2.40,'Area proxy',17,MUTED)
txt(ax,9.78,1.80,'4,800 → 2,700 nm²',18,INK,'bold')
txt(ax,9.78,1.10,'1.78× ideal density',18,ORANGE,'bold')
txt(ax,3.9,5.14,'Gate rows / metal tracks',17,INK,'bold')
txt(ax,6.15,.78,'Metal pitch ↕',15,BLUE,'bold')
finish(f,'nodes-layout','Hypothetical geometry and dimensions; not a commercial process or complete cell layout.')
f,ax=canvas('Geometry changes gate control','Cross sections reveal how the gate wraps the conducting channel.')
for i,lab in enumerate(['Planar MOSFET','FinFET','Gate-all-around']):
    x=.15+i*4
    panel(ax,x,.60,3.70,4.88);txt(ax,x+1.85,5.04,lab,20,INK,'bold')
    rect(ax,x+.36,1.25,2.98,.52,GRAY)
    if i==0:
        rect(ax,x+.72,1.77,2.26,.45,TEAL)
        rect(ax,x+.62,2.22,2.46,.14,'#d8e8f4')
        rect(ax,x+.62,2.36,2.46,.70,BLUE)
    elif i==1:
        rect(ax,x+1.32,1.77,1.06,2.0,BLUE)
        rect(ax,x+1.52,1.77,.66,1.73,'#d8e8f4')
        rect(ax,x+1.66,1.77,.38,1.59,TEAL)
    else:
        rect(ax,x+.75,1.77,2.2,2.48,BLUE)
        for y in [2.13,2.83,3.53]:
            rect(ax,x+.98,y,1.74,.46,'#d8e8f4');rect(ax,x+1.12,y+.10,1.46,.26,TEAL)
    txt(ax,x+1.85,.96,['Gate above channel','Gate on three sides','Gate surrounds sheets'][i],14,MUTED)
rect(ax,2.10,.12,.28,.22,BLUE);txt(ax,2.52,.23,'Gate',14,ha='left')
rect(ax,5.00,.12,.28,.22,TEAL);txt(ax,5.42,.23,'Channel',14,ha='left')
rect(ax,8.20,.12,.28,.22,'#d8e8f4');txt(ax,8.62,.23,'Insulator',14,ha='left')
finish(f,'nodes-gates','Conceptual cross sections; not to scale. Source: Intel and Samsung architecture disclosures.')

f,ax=canvas('Packaging translates die connections','Wire bonds reach perimeter pads; flip-chip contacts face the substrate.')
for x,lab in [(.15,'Traditional wire bonding'),(6.15,'Flip-chip attachment')]:
    panel(ax,x,.40,5.70,5.1);txt(ax,x+2.85,5.10,lab,20,INK,'bold')
    rect(ax,x+.5,1.05,4.70,.51,BLUE)
    for j in range(6):ax.add_patch(Circle((x+.8+j*.78,.83),.13,fc=ORANGE))
    rect(ax,x+1.35,2.1,3.0,.82,TEAL)
    txt(ax,x+2.85,2.50,'Silicon die',17,WHITE,'bold')
    if x<1:
        for a,b in [(x+1.5,x+.72),(x+4.20,x+5.01)]:
            ax.add_patch(FancyArrowPatch((a,2.94),(b,1.56),connectionstyle="arc3,rad=.38" if a<b else "arc3,rad=-.38",arrowstyle='-',lw=3.0,color=ORANGE))
        txt(ax,x+2.85,3.84,'Fine wires',17,ORANGE,'bold')
        txt(ax,x+2.85,.62,'Package substrate',14,MUTED)
    else:
        for j in range(6):ax.add_patch(Circle((x+1.65+j*.48,1.83),.22,fc=ORANGE,ec=WHITE))
        txt(ax,x+2.85,3.84,'Face-down die',17,TEAL,'bold')
        txt(ax,x+2.85,.62,'Contacts distributed across surface',14,MUTED)
finish(f,'packaging-wire-flip','Schematic cross sections; number and scale of electrical connections simplified.')
f,ax=canvas('2.5D and 3D integration','Package structures trade connection distance, density and thermal constraints.')
for x,lab in [(.15,'2.5D: side by side'),(6.15,'3D: stacked active dies')]:
    panel(ax,x,.40,5.70,5.1);txt(ax,x+2.85,5.08,lab,20,INK,'bold')
    rect(ax,x+.50,1.05,4.70,.55,BLUE)
    if x<1:
        rect(ax,x+.74,1.77,4.22,.32,PURPLE)
        rect(ax,x+.95,2.35,2.05,.95,TEAL);txt(ax,x+1.98,2.82,'Logic',17,WHITE,'bold')
        for y in [2.35,2.73,3.11]:rect(ax,x+3.40,y,1.18,.36,ORANGE,WHITE)
        txt(ax,x+4,3.76,'Memory',16,ORANGE,'bold')
        arrow(ax,x+1.9,2.22,x+4.1,2.22,PURPLE,'<->');txt(ax,x+2.85,1.91,'Interposer',12,WHITE)
    else:
        rect(ax,x+1.23,1.87,3.24,.7,TEAL);txt(ax,x+2.85,2.22,'Lower die',16,WHITE,'bold')
        for j in range(7):rect(ax,x+1.4+.45*j,2.63,.17,.15,ORANGE)
        rect(ax,x+1.23,2.84,3.24,.7,PURPLE);txt(ax,x+2.85,3.19,'Upper die',16,WHITE,'bold')
        arrow(ax,x+4.78,2.0,x+4.78,4.27,ORANGE);txt(ax,x+3.48,4.27,'Heat path ↑',15,ORANGE,'bold')
    txt(ax,x+2.85,.73,'Package substrate',14,MUTED)
finish(f,'packaging-2d3d','Conceptual cross sections; not a manufacturing drawing. Source: TSMC 3DFabric.')

f,ax=axes('Known-good dies can improve usable output','Illustrative equal-area partition; one wafer equivalent','Systems')
b=ax.bar(['Monolithic\n64% yield','Tested small dies\n80 good pairs','After assembly\n95% pair yield'],[64,80,76],color=[BLUE,TEAL,PURPLE],width=.57)
ax.set_ylim(0,100);ax.bar_label(b,padding=5,fontsize=22,weight='bold')
finish(f,'chiplets-yield','Hypothetical: 100 large dies or 200 half-size dies. Wafer-edge effects excluded.')
f,ax=canvas('Partition compute and I/O by function','Two dies can use distinct, compatible manufacturing processes.')
panel(ax,.2,.45,11.6,5.05)
# proportional die areas through same height, widths ratio 71:122
rect(ax,.8,1.25,6.5,3.45,GRAY)
rect(ax,1.16,2.04,2.05,1.92,TEAL);rect(ax,3.55,2.04,3.52,1.92,BLUE)
txt(ax,2.185,3.05,'Compute\n71 mm²',16,WHITE,'bold');txt(ax,5.31,3.05,'I/O die\n122 mm²',17,WHITE,'bold')
arrow(ax,3.17,3.02,3.60,3.02,ORANGE,'<->')
txt(ax,4.10,1.58,'Package connections',15,MUTED)
txt(ax,9.5,4.3,'Ryzen 7 7700',20,INK,'bold')
txt(ax,9.5,3.43,'TSMC 5 nm',18,TEAL,'bold');txt(ax,9.5,3.0,'Compute process',14,MUTED)
txt(ax,9.5,2.30,'TSMC 6 nm',18,BLUE,'bold');txt(ax,9.5,1.87,'I/O process',14,MUTED)
finish(f,'chiplets-partition','Documented AMD die areas. Rectangles area-proportional, not the actual layout.')

f,ax=canvas('HBM: vertical memory, short package connections','The processor connects to a wide interface beneath the memory stack.')
panel(ax,.15,.40,11.70,5.1)
rect(ax,.65,.85,10.6,.55,BLUE);txt(ax,5.95,1.12,'Package substrate',15,WHITE,'bold')
rect(ax,.90,1.58,10.1,.32,PURPLE);txt(ax,5.95,1.74,'Interposer / dense routing',12,WHITE,'bold')
rect(ax,1.30,2.15,4.40,1.30,TEAL);txt(ax,3.50,2.80,'Accelerator logic die',19,WHITE,'bold')
rect(ax,7.1,2.15,3.13,.37,BLUE);txt(ax,8.66,2.33,'Base die',13,WHITE,'bold')
for i in range(4):
    y=2.68+i*.48
    rect(ax,7.10,y,3.13,.41,ORANGE,WHITE)
    txt(ax,8.65,y+.205,'DRAM layer',13,WHITE,'bold')
for x in [7.48,9.85]:
    ax.plot([x,x],[2.55,4.53],c=INK,lw=3)
arrow(ax,7.40,4.85,7.48,4.37,INK);txt(ax,7.42,5.10,'Vertical TSVs',17,INK,'bold')
arrow(ax,5.7,1.99,7.1,1.99,ORANGE,'<->')
txt(ax,3.55,4.55,'Wide nearby memory link',17,ORANGE,'bold')
finish(f,'hbm-stack','Conceptual cross section. Displayed layer count illustrative; not to scale.')

f,ax=axes('More assembly steps compound losses','Hypothetical independent steps with constant success probability','Stack survival (%)','Layer assembly steps')
x=np.arange(1,17)
for p,c in [(.99,BLUE),(.995,TEAL)]:
    ax.plot(x,100*p**x,lw=3.4,c=c,label=f'{100*p:g}% success per step')
    for n in (8,12):ax.scatter(n,p**n*100,s=85,c=c,zorder=4)
ax.set_xlim(1,16);ax.set_ylim(83,101);ax.set_xticks([1,4,8,12,16]);ax.legend(loc='lower left',fontsize=15,frameon=False)
finish(f,'hbm-yield','Illustrative probability model, not a measured commercial assembly yield.')

f,ax=canvas('Three distinct semiconductor business models','The manufacturing segment is not identical to the entire corporation.')
for i,(lab,c,labels) in enumerate([
    ('TSMC',BLUE,['External\ndesigner','Foundry','Customers']),
    ('Samsung',TEAL,['Memory\nproducts','Foundry','System LSI\ndesign']),
    ('Intel',PURPLE,['Intel\nproducts','Foundry','Outside\ncustomers'])
]):
    x=.15+4*i;panel(ax,x,.4,3.7,5.1);txt(ax,x+1.85,5.07,lab,22,c,'bold')
    for j,s in enumerate(labels):box(ax,x+.35,3.65-1.23*j,3.0,.92,s,c,16,fill=WHITE if (i==0 and j!=1) or (i==2 and j==2) else None)
    if i==0:
        arrow(ax,x+1.85,3.65,x+1.85,3.34);arrow(ax,x+1.85,2.42,x+1.85,2.11)
    elif i==2:
        arrow(ax,x+1.85,3.65,x+1.85,3.34,style='<->');arrow(ax,x+1.85,2.42,x+1.85,2.11,style='<->')
finish(f,'foundries-models','Conceptual corporate roles. Sources: TSMC, Samsung and Intel disclosures (2024).')
f,ax=canvas('Intel Foundry: most segment revenue was internal','FY 2024 reported segment revenue was $17.543 billion.')
x,y,w,h=.85,3.0,10.30,1.32
share=.385/17.543
rect(ax,x,y,w*(1-share),h,BLUE);rect(ax,x+w*(1-share),y,w*share,h,ORANGE)
txt(ax,x+5.0,y+h/2,'$17.158B internal balance',25,WHITE,'bold')
arrow(ax,x+w*(1-share/2),y-.06,8.95,2.14,ORANGE)
txt(ax,8.65,1.72,'$0.385B external',22,ORANGE,'bold')
txt(ax,8.65,1.18,'2.2% of segment total',16,MUTED)
txt(ax,3.7,1.5,'Internal transfer revenue ≠\nthird-party foundry sales',19,BLUE,'bold')
finish(f,'foundries-intel-revenue','Source: Intel 2024 Form 10-K. Balance and fraction derived from reported values.')

f,ax=canvas('Fabless does not mean manufacturing-free','A designer relies on multiple specialized businesses for reliable delivery.')
for x,s,c in [(.35,'Chip design\n& verification',BLUE),(3.35,'Wafer\nfabrication',TEAL),(6.35,'Assembly\n& test',PURPLE),(9.35,'Finished\nchips',ORANGE)]:
    box(ax,x,3.15,2.30,1.5,s,c,17)
for x in [2.65,5.65,8.65]:arrow(ax,x,3.90,x+.70,3.90)
for x,s in [(1.5,'Architecture, IP,\nsoftware, masks'),(4.5,'Foundry, process,\nwafer yield'),(7.5,'Package capacity,\ncomponent quality'),(10.5,'Customers and\nend application')]:txt(ax,x,2.35,s,15,MUTED)
txt(ax,6,.95,'Capacity commitments can sit at multiple manufacturing steps.',21,INK,'bold')
finish(f,'fabless-chain','Conceptual commercial chain; ownership and contracts may vary.')
f,ax=axes('Unused reservations raise effective unit cost','Invented 1-million-chip reservation priced at $30 per unit','Cost per shipped chip ($)','Shipment volume (thousands)')
x=np.array([200,400,600,800,1000]);ax.plot(x,30_000_000/(x*1000),color=BLUE,lw=3.1,marker='o',ms=8,label='Fixed $30M commitment')
ax.plot(x,[30]*5,color=TEAL,lw=3.1,label='Flexible $30 per unit')
ax.set_ylim(0,160);ax.set_xticks(x);ax.legend(loc='upper right',frameon=False,fontsize=14)
ax.annotate('$50 at 600k',xy=(600,50),xytext=(490,85),arrowprops={'arrowstyle':'->','color':BLUE},c=BLUE,fontsize=19,weight='bold')
finish(f,'fabless-utilization','Simplified decision-horizon cost illustration; no inventory recovery or cancellation rights.')

timeline('broadcom-timeline','Broadcom combines chips and software','The business expanded through a combination of products and acquisitions.',[
 ('2016','Avago + Broadcom','Combination'),('2022','Tomahawk 5','Switch ASIC'),('2023','VMware','Acquisition closed'),('2024','Two segments','Fiscal report')], 'Sources: 2016 SEC filing; Broadcom 2022/2023 announcements; 2024 Form 10-K.')
f,ax=axes('The acquisition changed Broadcom’s revenue mix','Reported fiscal year revenue by segment','Revenue (US$ billion)')
x=np.array([0,1]);a=ax.bar(x-.18,[28.182,30.096],width=.34,label='Semiconductor',color=BLUE);b=ax.bar(x+.18,[7.637,21.478],width=.34,label='Infrastructure software',color=TEAL)
ax.set_xticks(x,['FY 2023','FY 2024']);ax.set_ylim(0,38);ax.bar_label(a,fmt='%.1f',padding=6,fontsize=19);ax.bar_label(b,fmt='%.1f',padding=6,fontsize=19)
ax.legend(loc='upper left',fontsize=14,frameon=False,ncol=2)
finish(f,'broadcom-segments','Source: Broadcom FY2024 Form 10-K. Changes include VMware; not organic growth.')

f,ax=canvas('Domestic output is one part of self-sufficiency','Every supply-chain stage depends on its own inputs and qualified suppliers.')
for x,s,c,n in [(.25,'Design',BLUE,'Software / IP'),(3.25,'Fabrication',TEAL,'Equipment / materials'),(6.25,'Package\n& test',PURPLE,'Substrates / tools'),(9.25,'End product',ORANGE,'System components')]:
    box(ax,x,3.32,2.5,1.30,s,c,19)
    txt(ax,x+1.25,2.25,n,15,INK,'bold');arrow(ax,x+1.25,2.53,x+1.25,3.32,c)
for x in [2.75,5.75,8.75]:arrow(ax,x,3.97,x+.50,3.97)
txt(ax,6,.95,'Trace production location, ownership, input origin and sustained capability.',18,MUTED,'bold')
finish(f,'china-chain','Conceptual supply-chain framework; not a map of all suppliers or market shares.')
f,ax=axes('Chip sourcing visibility was incomplete','December 2024 BIS report; surveyed companies, not chip units','Respondents (%)')
bars=ax.bar(['Unknown\norigin','Some China-based\nfoundry chips','No China-based\nfoundry chips'],[44,38,17],color=[PURPLE,BLUE,TEAL],width=.57)
ax.set_ylim(0,52);ax.bar_label(bars,labels=['44%','38%','17%'],padding=6,fontsize=21,weight='bold')
finish(f,'china-survey','Source: US BIS mature-node semiconductor report, Dec. 2024. Rounded sum = 99%.')

f,ax=axes('Doubling rate changes long-run growth dramatically','Illustration beginning with 1 million components, not historical measurements','Component count (millions; log scale)','Years')
x=np.arange(0,11)
ax.plot(x,2**x,color=BLUE,lw=3.5,label='Every year');ax.plot(x,2**(x/2),color=TEAL,lw=3.5,label='Every two years');ax.set_yscale('log');ax.set_yticks([1,8,32,128,1024],['1','8','32','128','1,024'])
ax.set_ylim(.8,1500);ax.set_xlim(0,10.35);ax.legend(loc='upper left',frameon=False,fontsize=15)
for n in (6,10):
    for y,c in [(2**n,BLUE),(2**(n/2),TEAL)]:
        ax.scatter(n,y,s=65,c=c,zorder=5)
        ax.annotate(str(int(y)),xy=(n,y),xytext=(-12,7),textcoords='offset points',ha='right',fontsize=17,c=c,weight='bold')
finish(f,'moore-doubling','Hypothetical trends inspired by Moore 1965 and 1975; logarithmic axis.')
f,ax=axes('Scaling only helps if voltage can follow','All factors normalized to original layout; geometric shrink of 0.7','Relative value (original = 1)')
x=np.arange(3);a=ax.bar(x-.20,[.343,1/.7,1],width=.37,color=BLUE,label='Ideal constant-field');b=ax.bar(x+.20,[.7,1,1/.7],width=.37,color=TEAL,label='Voltage & clock unchanged')
ax.axhline(1,color=MUTED,ls='--',lw=1.5);ax.set_ylim(0,1.77)
ax.set_xticks(x,['Energy per\ntransition','Clock\nfrequency','Dynamic power\nper area'])
ax.bar_label(a,labels=['0.34','1.43','1.00'],padding=4,fontsize=16);ax.bar_label(b,labels=['0.70','1.00','1.43'],padding=4,fontsize=16)
ax.legend(loc='upper center',fontsize=14,ncol=2,frameon=False)
finish(f,'moore-power','Illustrative constant-field model; unchanged switching activity, leakage excluded.')
print('Rendered',len(list(OUT.glob('p2-chip-*.png'))),'PNG figures.')
