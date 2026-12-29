"""Original pedagogical external-origin diagrams. Run from any directory."""
from pathlib import Path
import math, os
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
    target=OUT/f'p2-ext-{name}.png'
    if not (os.getenv('P2_EXT_SKIP_EXISTING') and target.exists()): f.savefig(target,dpi=120,facecolor=BG)
    plt.close(f)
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


# Group fairness: stacked count chart.
f,ax=axes('Equal flag totals can hide unequal error rates','Hypothetical screening; 1,000 applications per group','Flagged applications')
x=np.arange(2);good=[80,40];bad=[20,60]
a=ax.bar(x,good,width=.57,color=TEAL,label='Correct flags');b=ax.bar(x,bad,bottom=good,width=.57,color=ORANGE,label='Mistaken flags')
ax.set_xticks(x,['Group A','Group B']);ax.set_ylim(0,120);ax.legend(loc='upper center',ncol=2,frameon=False,fontsize=15)
ax.bar_label(a,label_type='center',fontsize=22,color=WHITE,weight='bold');ax.bar_label(b,label_type='center',fontsize=22,color=WHITE,weight='bold')
finish(f,'ethics-flags','Illustrative counts, not observations. Each group has 100 people truly needing review.')

f,ax=canvas('Risk management is an ongoing responsibility','Governance surrounds context, measurement, response and learning.')
panel(ax,.30,.35,11.4,5.2)
txt(ax,6,5.08,'GOVERN  —  ownership, policy, escalation',20,BLUE,'bold')
for x,s,c in [(1.0,'MAP\nContext & people',BLUE),(4.65,'MEASURE\nTest outcomes',TEAL),(8.3,'MANAGE\nMitigate & monitor',PURPLE)]:
    box(ax,x,2.55,2.7,1.35,s,c,17)
for x in [3.7,7.35]:arrow(ax,x,3.22,x+.95,3.22)
arrow(ax,9.65,2.30,9.65,1.35,PURPLE);arrow(ax,9.65,1.35,2.35,1.35,PURPLE);arrow(ax,2.35,1.35,2.35,2.30,PURPLE)
txt(ax,6,.85,'Feed observations and corrections back into the next review.',15,MUTED)
finish(f,'ethics-lifecycle','Conceptual interpretation of NIST AI Risk Management Framework 1.0 (2023).')

f,ax=axes('The same labor hours can produce more assemblies','Hypothetical workshop; eight labor-hours in each case','Assemblies per workshop hour')
b=ax.bar(['Before','After handling automation'],[80,120],width=.55,color=[BLUE,TEAL]);ax.set_ylim(0,145)
ax.bar_label(b,padding=6,fontsize=22,weight='bold')
for i,v in enumerate([10,15]):ax.text(i,35,f'{v} assemblies\nper labor-hour',ha='center',color=WHITE,fontsize=18,weight='bold')
finish(f,'labor-productivity','Illustrative; 120 / 8 = 15 versus 80 / 8 = 10, or 50% more physical productivity.')

f,ax=canvas('Automation affects tasks and demand','Substitution and scale effects can operate simultaneously.')
box(ax,4.5,4.65,3,1,'Automation',BLUE,21)
arrow(ax,5.05,4.65,2.65,3.70);arrow(ax,6.95,4.65,9.15,3.70)
box(ax,.6,2.48,4.1,1.15,'Task displacement',ORANGE,20)
box(ax,7.25,2.48,4.1,1.15,'Capacity / quality gain',TEAL,20)
arrow(ax,2.65,2.48,2.65,1.6,ORANGE);arrow(ax,9.3,2.48,9.3,1.6,TEAL)
txt(ax,2.65,.95,'Potentially fewer hours\nfor the original task',17,ORANGE,'bold')
txt(ax,9.3,.95,'Possible demand and\ncomplementary tasks',17,TEAL,'bold')
finish(f,'labor-effects','Conceptual economic channels; net employment effects depend on demand and adjustment.')

f,ax=canvas('Why a positive inspection alert may be wrong','10,000 hypothetical parts; 1% are defective.')
box(ax,4.5,4.7,3,1,'10,000 parts',BLUE,22)
arrow(ax,5.15,4.70,3,3.82);arrow(ax,6.85,4.70,9,3.82)
box(ax,1.45,2.78,3.1,1,'100 defects',ORANGE,20);box(ax,7.45,2.78,3.1,1,'9,900 good',TEAL,20)
arrow(ax,2.45,2.78,1.65,1.65,ORANGE);arrow(ax,3.55,2.78,4.45,1.65)
arrow(ax,8.45,2.78,7.5,1.65,ORANGE);arrow(ax,9.55,2.78,10.45,1.65)
for x,s,c in [(.4,'90 alerts',ORANGE),(3.2,'10 missed',BLUE),(6.25,'495 alerts',ORANGE),(9.2,'9,405 clear',TEAL)]: box(ax,x,.65,2.5,1,s,c,17)
finish(f,'bayes-tree','Hypothetical; 90 of 585 total alerts are true defects (15.4%).')

f,ax=axes('The base rate changes what an alert means','Sensitivity = 90%; false-alert rate = 5%. Hypothetical.','Probability of defect given alert (%)','Underlying defect rate (%)')
p=np.linspace(0,.30,301);z=.9*p/(.9*p+.05*(1-p));ax.plot(100*p,100*z,c=BLUE,lw=3.4)
for a in [.01,.10]:
    b=.9*a/(.9*a+.05*(1-a));ax.scatter([100*a],[100*b],s=100,c=ORANGE,zorder=5)
    ax.annotate(f'{100*a:g}% prior → {100*b:.1f}% posterior',(100*a,100*b),xytext=(14,-27 if a>.02 else 7),textcoords='offset points',color=ORANGE,fontsize=17,weight='bold')
ax.set_xlim(0,30);ax.set_ylim(0,100)
finish(f,'bayes-curve','Bayes’ theorem evaluated at fixed hypothetical inspection characteristics.')

# Logistic sequences
def trajectory(x,r=4,n=35):
    out=[x]
    for _ in range(n):out.append(r*out[-1]*(1-out[-1]))
    return np.array(out)
v=trajectory(.2);w=trajectory(.200001);xn=np.arange(len(v))
f,ax=axes('Two almost identical initial states eventually diverge','Logistic map, r = 4; starting values 0.2 and 0.200001','Normalized state','Iteration')
ax.plot(xn,v,lw=2.6,c=BLUE,label='x₀ = 0.2');ax.plot(xn,w,lw=2.3,ls='--',c=ORANGE,label='x₀ = 0.200001')
ax.set_ylim(0,1.17);ax.legend(loc='upper center',ncol=2,frameon=False,fontsize=15)
finish(f,'butterfly-trajectories','Illustrative deterministic mathematical model; not a population forecast.')
f,ax=axes('Initial uncertainty grows irregularly','Absolute error between the same logistic-map trajectories','Absolute difference (log scale)','Iteration')
d=np.abs(w-v);ax.plot(xn,d,lw=2.8,c=PURPLE);ax.scatter([0],[d[0]],s=75,c=ORANGE,zorder=4);ax.set_yscale('log');ax.set_ylim(5e-7,2)
ax.annotate('Initial difference: 0.000001',(0,d[0]),xytext=(12,12),textcoords='offset points',fontsize=15,c=ORANGE)
finish(f,'butterfly-error','Error magnitudes from the logistic equations; stretching and compression vary by step.')

timeline('china-timeline','A long industrial transformation','Selected institutional milestones, not an exhaustive history.',[
 ('1949','PRC founded','New state'),('From 1978','Reform & opening','Market experiments'),('2001','WTO entry','Trade commitments'),('Subsequent','Upgrading','Rebalancing challenges')], 'Historical milestones; spacing is conceptual rather than proportional to time.')
f,ax=canvas('Gross trade is not domestic contribution','Illustrative $100 export to a distributor; components and assembly span firms.')
x=.55;y=3.10;w=10.9
parts=[(40,ORANGE,'$40\nImported\ninputs'),(15,BLUE,'$15\nDomestic\ninputs'),(20,TEAL,'$20\nAssembly /\noperations'),(25,PURPLE,'$25\nRemaining\ncontribution')]
for n,c,t in parts:
    width=w*n/100;rect(ax,x,y,width,1.70,c,WHITE);txt(ax,x+width/2,y+.85,t,17,WHITE,'bold');x+=width
arrow(ax,.55,2.45,4.91,2.45,ORANGE,style='<->')
txt(ax,2.73,1.90,'Imported share in this example',18,ORANGE,'bold')
txt(ax,8.20,1.70,'Not a national value-added estimate',16,MUTED,'bold')
finish(f,'china-value','Hypothetical cost decomposition; gross export value is $100.')

f,ax=canvas('Feedback can counteract or amplify an initial change','Negative and positive describe direction, not moral value.')
for x,c,title,labels in [(.15,ORANGE,'Negative feedback',['Congestion rises','Route demand falls']), (6.15,TEAL,'Positive feedback',['Platform adoption','More useful apps'])]:
    panel(ax,x,.45,5.7,5);txt(ax,x+2.85,5.0,title,22,c,'bold')
    box(ax,x+.9,3.67,3.9,.9,labels[0],c,20);box(ax,x+.9,1.67,3.9,.9,labels[1],c,20)
    arrow(ax,x+2.85,3.67,x+2.85,2.57,c)
    arrow(ax,x+4.78,2.10,x+5.15,2.10,c);arrow(ax,x+5.15,2.10,x+5.15,4.12,c);arrow(ax,x+5.15,4.12,x+4.78,4.12,c)
    txt(ax,x+2.85,.94,'Counteracts increase' if x<1 else 'Reinforces increase',17,c,'bold')
finish(f,'complex-loops','Conceptual mechanisms. Delays and other interactions can change the outcome.')
f,ax=canvas('Identical normal throughput, different exposure','Three factories need 40 components per day each; no spare capacity or inventory.')
for x,lab in [(.15,'Separate suppliers'),(6.15,'Common supplier')]:
    panel(ax,x,.40,5.70,5.1);txt(ax,x+2.85,5.08,lab,21,INK,'bold')
    if x<1:
        for i in range(3):
            xx=x+.28+i*1.84;box(ax,xx,3.45,1.55,1,'40',TEAL,20);arrow(ax,xx+.77,3.45,xx+.77,2.25,TEAL)
            box(ax,xx,1.32,1.55,.87,'Factory',BLUE,14)
        txt(ax,x+2.85,.86,'Loss of one supplier: 80/day remain',15,ORANGE,'bold')
    else:
        box(ax,x+1.25,3.45,3.2,1,'120',ORANGE,23)
        for i in range(3):
            xx=x+.28+i*1.84;arrow(ax,x+2.85,3.45,xx+.77,2.2,ORANGE);box(ax,xx,1.32,1.55,.87,'Factory',BLUE,14)
        txt(ax,x+2.85,.86,'Loss of source: 0/day remain',15,ORANGE,'bold')
finish(f,'complex-network','Hypothetical flow values. Dedicated streams; identical total output of 120/day normally.')

f,ax=axes('A lower-cost process pressures incumbents','Hypothetical contribution per unit: selling price minus variable expense','Contribution per unit ($)')
b=ax.bar(['Incumbent\nBefore','Incumbent\nAfter','Entrant\nAfter'],[4,1,4],color=[BLUE,ORANGE,TEAL],width=.56);ax.set_ylim(0,5)
ax.bar_label(b,labels=['$4','$1','$4'],padding=5,fontsize=22,weight='bold')
finish(f,'destruction-margin','Illustrative USD prices fall 12 to 9; incumbent cost 8, entrant cost 5.')
f,ax=canvas('New capabilities become platforms for later progress','Creative destruction can alter both products and who produces them.')
for x,y,s,c in [(1.0,3.68,'Experimentation',BLUE),(7.55,3.68,'Adoption &\ncapability',TEAL),(7.55,1.06,'Displacement &\nnew opportunities',ORANGE),(1.0,1.06,'New generation',PURPLE)]:
    box(ax,x,y,3.45,1.25,s,c,18)
arrow(ax,4.45,4.3,7.55,4.3);arrow(ax,9.27,3.68,9.27,2.31);arrow(ax,7.55,1.69,4.45,1.69);arrow(ax,2.72,2.31,2.72,3.68)
txt(ax,6,3.0,'Learning &\ncomplementary investment',17,MUTED,'bold')
finish(f,'destruction-cycle','Conceptual cycle; innovation may fail to gain adoption, and distributional effects vary.')

f,ax=canvas('Data location is not a single location','Illustrative invoice service: storage, processing and access are distinct.')
box(ax,4.45,2.25,3.1,1.3,'Region A\nPrimary data',BLUE,20)
for x,y,s,c in [(.2,4.35,'Region B\nReplicated backup',TEAL),(8.4,4.35,'Region C\nAnalytics & logs',PURPLE),(8.4,.15,'Region D\nSupport access',ORANGE),(.2,.15,'Separate\nKey management',MUTED)]:
    box(ax,x,y,3.4,1.25,s,c,17)
arrow(ax,4.45,3.55,3.50,4.35,TEAL);arrow(ax,7.55,3.55,8.45,4.35,PURPLE)
arrow(ax,8.45,1.40,7.55,2.27,ORANGE,style='<->');arrow(ax,3.60,1.40,4.45,2.27,MUTED,style='<->')
finish(f,'sovereignty-lifecycle','Fictional regions only. Lines represent system relationships, not physical network geography.')
f,ax=axes('Local aggregation can reduce the transfer volume','Hypothetical daily records versus precomputed regional totals','Transfer volume (kB; log scale)')
bars=ax.bar(['100,000 raw records','100 aggregate rows'],[200000,20],color=[BLUE,TEAL],width=.56)
ax.set_yscale('log');ax.set_ylim(1,800000);ax.bar_label(bars,labels=['200 MB','20 kB'],padding=6,fontsize=22,weight='bold')
finish(f,'sovereignty-volume','Decimal units; hypothetical record sizes, headers and compression excluded.')

f,ax=canvas('Human roles differ across control arrangements','Uncrewed does not necessarily mean autonomous; automation is function-specific.')
for i,(lab,c,note,items) in enumerate([('Crewed',BLUE,'Onboard pilot',['Human aboard','Aircraft functions']),('Remote operation',TEAL,'Human away from aircraft',['Remote operator','Aircraft functions']),('Automation',PURPLE,'Defined system functions',['Human oversight','Automated function'])]):
    x=.15+i*4;panel(ax,x,.40,3.7,5.1);txt(ax,x+1.85,5.05,lab,20,c,'bold')
    box(ax,x+.35,3.38,3,1,items[0],c,16);arrow(ax,x+1.85,3.38,x+1.85,2.53,c)
    box(ax,x+.35,1.53,3,1,items[1],c,16,fill=WHITE)
    txt(ax,x+1.85,.87,note,13,MUTED)
finish(f,'drone-control','Broad conceptual comparison only. Actual systems can combine these modes.')
timeline('drone-history','Remote aviation: research, use and oversight','Broad historical progression; no specific attack or operational sequence.',[
 ('Early work','Experiments','Remote flight'),('Research era','Observation','Civil research'),('Later adoption','Wider roles','Civil and military'),('Public debate','Oversight','Law and policy')], 'Illustrative historical stages. Not a chronology of individual military operations.')

f,ax=canvas('Restrictions reach the economy through transactions','Political responses are not mechanically determined by economic outcomes.')
for x,s,c in [(.4,'Finance',BLUE),(4.55,'Goods',TEAL),(8.7,'Services',PURPLE)]:box(ax,x,4.7,2.9,1,s,c,20)
for x in [1.85,6,10.15]:arrow(ax,x,4.7,6,3.60)
box(ax,3.4,2.48,5.2,1.12,'Feasibility & transaction cost',BLUE,20)
arrow(ax,5,2.48,3.35,1.5);arrow(ax,7,2.48,8.65,1.5)
box(ax,1.2,.50,4.3,1,'Economic effects',ORANGE,20);box(ax,6.5,.50,4.3,1,'Political response',PURPLE,20,fill=WHITE)
finish(f,'sanctions-channels','Conceptual mechanisms. Effects depend on restriction design, market conditions and responses.')
f,ax=axes('Lower volume and price both reduce export revenue','Hypothetical gross annual revenue, US$ millions','Revenue ($ million)')
x=np.arange(4);b=ax.bar(x,[100,20,8,72],bottom=[0,80,72,0],color=[BLUE,ORANGE,ORANGE,TEAL],width=.56)
for i,v in enumerate([100,20,8,72]):
    bottom=[0,80,72,0][i];ax.text(i,bottom+v+3,f'{"−" if i in [1,2] else ""}${v}M',ha='center',fontsize=20,weight='bold')
for i,y in enumerate([100,80,72]):ax.plot([i+.28,i+1-.28],[y,y],ls='--',c=MUTED,lw=1.5)
ax.set_xticks(x,['Baseline','Volume effect','Price effect','Remaining']);ax.set_ylim(0,115)
finish(f,'sanctions-revenue','Illustrative (USD millions): 100 − 20 − 8 = 72; gross revenue, not government receipts.')

# Epistemology: alternate readings at counterfactual time.
f,ax=canvas('A true belief can be right by accident','Both clocks happen to display 10:15 at the actual observation time.')
def clock(ax,cx,cy,hour,minu,col):
    rad=.95
    ax.add_patch(Circle((cx,cy),rad,fc=WHITE,ec=col,lw=2.8))
    for k in range(12):
        a=math.pi/2-k*math.pi/6;ax.plot([cx+.81*math.cos(a),cx+.9*math.cos(a)],[cy+.81*math.sin(a),cy+.9*math.sin(a)],c=MUTED,lw=1.5)
    for val,div,length,lw in [(hour+minu/60,12,.48,3.3),(minu,60,.72,2.0)]:
        a=math.pi/2-2*math.pi*val/div
        ax.plot([cx,cx+length*math.cos(a)],[cy,cy+length*math.sin(a)],color=col,lw=lw,solid_capstyle='round')
    ax.add_patch(Circle((cx,cy),.06,fc=col))
for x,lab,col in [(.15,'Working clock',TEAL),(6.15,'Stopped clock',ORANGE)]:
    panel(ax,x,.4,5.7,5.1);txt(ax,x+2.85,5.10,lab,21,col,'bold')
    clock(ax,x+2.85,3.45,10,15,col)
    txt(ax,x+2.85,2.1,'Actual observation: 10:15',17,INK,'bold')
    txt(ax,x+2.85,1.35,'At 9:30 it would show 9:30' if x<1 else 'At 9:30 it still shows 10:15',17,col,'bold')
finish(f,'epistemology-clock','Fictional example. Agreement with truth alone does not guarantee reliable knowledge.')
f,ax=canvas('Three reports may be only one evidence stream','Count independent origins, and state exactly what the evidence supports.')
for x,lab in [(.15,'Copies of one claim'),(6.15,'Independent evidence')]:
    panel(ax,x,.40,5.7,5.1);txt(ax,x+2.85,5.10,lab,20,INK,'bold')
    if x<1:
        box(ax,x+1.1,3.68,3.5,1,'Anonymous source',ORANGE,17)
        for i in range(3):
            xx=x+.28+i*1.84;arrow(ax,x+2.85,3.68,xx+.76,2.6);box(ax,xx,1.61,1.55,1,'Report',BLUE,14)
        txt(ax,x+2.85,.85,'One origin, repeated three times',16,ORANGE,'bold')
    else:
        for i,l in enumerate(['Company','Regulator','Customers']):
            xx=x+.20+i*1.87;box(ax,xx,3.65,1.7,1,l,TEAL,13);arrow(ax,xx+.85,3.65,x+2.85,2.6)
        box(ax,x+.60,1.60,4.5,1,'Limited conclusion',TEAL,17,fill=WHITE)
        txt(ax,x+2.85,.85,'Different sources may clarify different facts',14,TEAL,'bold')
finish(f,'epistemology-evidence','Fictional factory-closure example. Independent evidence still requires reliability assessment.')

# Laser: ideal two energy levels; arrows and photons intentionally schematic.
f,ax=canvas('Three ways radiation interacts with a transition','Energy transfer occurs between two allowed energy levels.')
def wave(ax,x1,y,x2,c=ORANGE,cycles=3):
    t=np.linspace(0,1,140);ax.plot(x1+(x2-x1)*t,y+.07*np.sin(2*np.pi*cycles*t),lw=2.3,c=c);arrow(ax,x2-.17,y,x2+.04,y,c,lw=1.8)
for i,(lab,desc) in enumerate([('Absorption','Incoming photon\nexcites system'),('Spontaneous','Excited system\nemits photon'),('Stimulated','Incident field adds\ncoherent emission')]):
    x=.15+4*i;panel(ax,x,.40,3.7,5.10);txt(ax,x+1.85,5.08,lab,20,INK,'bold')
    for y,l in [(3.90,'Upper level'),(1.75,'Lower level')]:
        ax.plot([x+.55,x+3.15],[y,y],lw=3,c=BLUE);txt(ax,x+1.85,y+.24,l,13,MUTED)
    if i==0:
        arrow(ax,x+1.85,1.80,x+1.85,3.85,TEAL,lw=2.7);wave(ax,x+.28,2.75,x+1.66)
    else:
        arrow(ax,x+1.85,3.85,x+1.85,1.80,TEAL,lw=2.7)
        if i==2:wave(ax,x+.28,2.82,x+1.66,ORANGE)
        wave(ax,x+1.97,2.84,x+3.30,ORANGE)
        if i==2:wave(ax,x+1.97,2.52,x+3.30,ORANGE)
    txt(ax,x+1.85,.90,desc,15,INK)
finish(f,'laser-transitions','Conceptual two-level diagram; spontaneous direction is not set by an incident field.')
f,ax=canvas('Gain and optical feedback form an oscillator','Pump energy enables amplification; the output coupler transmits some light.')
panel(ax,.35,.45,11.30,5.05)
rect(ax,1.3,1.88,.17,2.2,BLUE);rect(ax,9.65,1.88,.17,2.2,PURPLE)
txt(ax,1.38,4.45,'Reflector',18,BLUE,'bold');txt(ax,9.72,4.45,'Output coupler',18,PURPLE,'bold')
box(ax,4.15,2.02,3.4,1.90,'Gain medium',TEAL,21)
box(ax,4.83,4.36,2.04,.76,'Pump',ORANGE,18)
arrow(ax,5.85,4.36,5.85,3.92,ORANGE)
arrow(ax,1.48,2.72,9.63,2.72,ORANGE,lw=3)
arrow(ax,9.63,3.2,1.48,3.2,ORANGE,lw=3)
arrow(ax,9.83,2.72,11.2,2.72,ORANGE,lw=3);txt(ax,10.46,2.28,'Output',15,ORANGE,'bold')
txt(ax,5.85,1.18,'Amplification competes with absorption, scattering and output loss.',16,MUTED)
finish(f,'laser-resonator','Conceptual optical oscillator, not a physical construction drawing.')

f,ax=axes('Productivity is output per labor-hour','Hypothetical bakery makes 1,000 then 1,200 loaves in the same 100 hours','Loaves per labor-hour')
b=ax.bar(['Before reorganization','After reorganization'],[10,12],color=[BLUE,TEAL],width=.55);ax.set_ylim(0,15)
ax.bar_label(b,labels=['10','12'],padding=6,fontsize=23,weight='bold')
ax.text(1,6,'20% gain',ha='center',fontsize=22,color=WHITE,weight='bold')
finish(f,'productivity-loaves','Illustrative physical productivity; excludes changes in product mix and quality.')
f,ax=canvas('Growth accounting attributes changes to inputs','Hypothetical 3% output growth decomposed in percentage points.')
x=.70;y=3.05;w=10.60
for n,c,s in [(1.6,BLUE,'Capital\n1.6 pp'),(.6,TEAL,'Labor\n0.6 pp'),(.8,PURPLE,'Residual\n0.8 pp')]:
    wi=w*n/3;rect(ax,x,y,wi,1.55,c,WHITE);txt(ax,x+wi/2,y+.775,s,20,WHITE,'bold');x+=wi
txt(ax,6,2.10,'1.6 + 0.6 + 0.8 = 3.0 percentage points',21,INK,'bold')
txt(ax,6,1.37,'Residual is model-dependent; it is not a direct measurement of innovation.',16,MUTED)
finish(f,'productivity-growth','Illustrative: capital grows 4%, labor 1%, assumed weights of 0.4 and 0.6.')

f,ax=axes('Photon energy determines single-photon emission','Hypothetical metal work function: 2 eV','Photon energy (eV)')
b=ax.bar(['400 nm photon','800 nm photon'],[3.10,1.55],color=[BLUE,TEAL],width=.55);ax.set_ylim(0,4.05)
ax.axhline(2,c=ORANGE,lw=2.5,ls='--');ax.text(1.30,2.13,'2 eV threshold',ha='right',c=ORANGE,fontsize=17,weight='bold')
ax.bar_label(b,labels=['3.10 eV','1.55 eV'],padding=6,fontsize=22,weight='bold')
ax.text(0,.65,'Can eject',ha='center',color=WHITE,fontsize=18,weight='bold')
ax.text(1,.65,'Cannot eject',ha='center',color=WHITE,fontsize=18,weight='bold')
finish(f,'quantum-photons','E ≈ 1240 / wavelength in nm (eV); illustrative single-photon picture.')
f,ax=canvas('Interference depends on adding amplitudes','Illustrative equal-strength paths; local relative probability density.')
for x,lab in [(.15,'Coherent alternatives'),(6.15,'Distinguishable alternatives')]:
    panel(ax,x,.40,5.7,5.1);txt(ax,x+2.85,5.05,lab,18,INK,'bold')
    if x<1:
        txt(ax,x+1.40,4.1,'Reinforce',17,TEAL,'bold');txt(ax,x+4.2,4.1,'Cancel',17,ORANGE,'bold')
        for a,b in [(x+.55,x+1.30),(x+1.30,x+2.05)]:arrow(ax,a,3.35,b,3.35,TEAL)
        arrow(ax,x+3.45,3.35,x+4.20,3.35,ORANGE);arrow(ax,x+4.20,3.04,x+3.45,3.04,ORANGE)
        txt(ax,x+1.40,2.4,'a + a = 2a',17,INK,'bold');txt(ax,x+4.2,2.4,'a − a = 0',17,INK,'bold')
        txt(ax,x+1.4,1.68,'|2a|² = 4|a|²',17,TEAL,'bold');txt(ax,x+4.2,1.68,'|0|² = 0',17,ORANGE,'bold')
    else:
        box(ax,x+.55,3.60,1.9,1.0,'Path A',BLUE,17);box(ax,x+3.25,3.60,1.9,1.0,'Path B',PURPLE,17)
        arrow(ax,x+1.5,3.60,x+2.85,2.65);arrow(ax,x+4.2,3.60,x+2.85,2.65)
        txt(ax,x+2.85,2.13,'|a|² + |a|²',22,INK,'bold');txt(ax,x+2.85,1.40,'= 2|a|²',20,BLUE,'bold')
finish(f,'quantum-interference','Conceptual equal amplitudes. Probability remains normalized over all possible outcomes.')

# Taiwan: date order, no spatial axis.
f,ax=canvas('Taiwan: political and industrial milestones','Chronological sequence; spacing does not represent elapsed time.')
data=[('1895–1945','Japanese rule'),('1945','ROC administration'),('1949','ROC government\nrelocates'),('1979','US recognizes PRC;\nrelations shift'),('1987','TSMC founded'),('1996','Direct presidential\nelection')]
for i,(yr,lab) in enumerate(data):
    row=i//3;col=i%3 if row==0 else 2-i%3;x=.25+4*col;y=3.4 if row==0 else .65
    panel(ax,x,y,3.5,1.95);txt(ax,x+1.75,y+1.36,yr,22,BLUE if row==0 else TEAL,'bold');txt(ax,x+1.75,y+.60,lab,17,INK)
for x in [3.75,7.75]:arrow(ax,x,4.37,x+.50,4.37,BLUE)
arrow(ax,10,3.4,10,2.60,TEAL)
for x in [8.25,4.25]:arrow(ax,x,1.62,x-.50,1.62,TEAL)
finish(f,'taiwan-timeline','Historical overview. Administration and diplomatic recognition are distinct issues.')
f,ax=axes('Advanced process share of TSMC wafer revenue','TSMC classification: 7 nm and smaller processes','Share of company wafer revenue (%)')
b=ax.bar(['2023','2024'],[58,69],color=[BLUE,TEAL],width=.55);ax.set_ylim(0,100);ax.bar_label(b,labels=['58%','69%'],padding=6,fontsize=23,weight='bold')
finish(f,'taiwan-wafer','Source: TSMC 2024 annual report. Company wafer revenue mix, not global production share.')
if __name__=='__main__': print('External-origin PNGs present:',len(list(OUT.glob('p2-ext-*.png'))))
