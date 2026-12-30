"""Generate 22 original PDV explanatory graphics. All values illustrative except stated constants."""
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Arc
from matplotlib.ticker import FuncFormatter
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#122335'; FG='#f1f7fa'; SUB='#b9cbd4'; GRID='#365266'
COL=['#27bdaf','#58adef','#ffc36a','#d28ce5']
def frame(title,sub,footer="PDV original • illustrative model; not observed operating data"):
    f,ax=plt.subplots(figsize=(13.6,7.8),dpi=105,facecolor=BG)
    f.subplots_adjust(left=.15,right=.91,top=.73,bottom=.17)
    ax.set_facecolor(BG)
    f.text(.06,.92,title,fontsize=25,weight='bold',color=FG,va='center')
    f.text(.06,.845,sub,fontsize=14,color=SUB,va='center')
    f.text(.06,.055,footer,fontsize=11,color=SUB,va='center')
    return f,ax
def save(f,name):
    f.savefig(OUT/f'p4-sys-{name}.png',facecolor=BG);plt.close(f)
def setup(ax,xlabel=None,ylabel=None):
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(colors=FG,labelsize=13,length=0,pad=8)
    ax.set_axisbelow(True);ax.grid(color=GRID,alpha=.7,lw=.8)
    if xlabel:ax.set_xlabel(xlabel,color=SUB,fontsize=14)
    if ylabel:ax.set_ylabel(ylabel,color=SUB,fontsize=14)
def box(ax,x,y,w,h,label,col=0,fs=15):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.012,rounding_size=.018',facecolor='#1b3a4d',edgecolor=COL[col%4],lw=2.0))
    ax.text(x,y,label,ha='center',va='center',color=FG,fontsize=fs,linespacing=1.4)
def arrow(ax,a,b,color=SUB,lw=2):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',color=color,lw=lw,mutation_scale=15))
def schematic(ax):
    ax.set_position([.065,.18,.87,.57]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
def flow(name,title,subtitle,labels,detail):
    f,ax=frame(title,subtitle);schematic(ax)
    n=len(labels); w=.84/n; xs=np.linspace(.5/n,1-.5/n,n)
    for i,(x,label) in enumerate(zip(xs,labels)):
        box(ax,x,.53,w,.35,label,i,14 if n>4 else 16)
        if i<n-1:arrow(ax,(x+w/2+.008,.53),(xs[i+1]-w/2-.008,.53))
    ax.text(.5,.12,detail,ha='center',color=SUB,fontsize=14)
    save(f,name)
def bars(name,title,subtitle,labels,values,axis,colors=None,fmt=None):
    f,ax=frame(title,subtitle);setup(ax,xlabel=axis)
    ax.set_position([.24,.20,.66,.51]);y=np.arange(len(labels))
    ax.barh(y,values,color=colors or [COL[i%4] for i in range(len(y))],height=.49)
    ax.set_yticks(y,labels=labels);ax.invert_yaxis()
    ax.set_xlim(0,max(values)*1.25);ax.grid(axis='y',visible=False)
    for i,v in enumerate(values): ax.text(v+max(values)*.025,i,fmt(v) if fmt else f'{v:g}',color=FG,weight='bold',fontsize=16,va='center')
    save(f,name)
def stacked(name,title,subtitle,labels,series,axis,fmt=None):
    f,ax=frame(title,subtitle);setup(ax,xlabel=axis)
    ax.set_position([.24,.20,.66,.49]);y=np.arange(len(labels));base=np.zeros(len(y));totals=np.sum([v for n,v in series],axis=0)
    for i,(n,v) in enumerate(series):
        v=np.array(v);ax.barh(y,v,left=base,height=.51,color=COL[i],label=n)
        for j,z in enumerate(v):
            if z>=max(totals)*.10:ax.text(base[j]+z/2,j,fmt(z) if fmt else f'{z:g}',fontsize=14,weight='bold',color=BG,ha='center',va='center')
        base+=v
    ax.set_yticks(y,labels=labels);ax.invert_yaxis();ax.set_xlim(0,max(totals)*1.23);ax.grid(axis='y',visible=False)
    for j,t in enumerate(totals):ax.text(t+max(totals)*.022,j,fmt(t) if fmt else f'{t:g}',color=FG,fontsize=15,weight='bold',va='center')
    ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(0,1.17),ncol=len(series),fontsize=13,labelcolor=FG)
    save(f,name)
def batch1():
    flow('rail-chain','A freight movement has five stages','Intermodal: the same container changes transport mode.',
         ['Origin\ntruck','Rail\nterminal','Long-distance\nrail','Destination\nterminal','Final\ntruck'],'The customer experiences every stage, including queues and transfers.')
    stacked('rail-dwell','Speed is only part of delivery time','Same 1,200-mile shipment; three operating scenarios.',
         ['Baseline','50 mph\nmoving','Reduce dwell\nby one-third'],[('Moving hours',[30,24,30]),('Waiting hours',[30,30,20])],'Total hours')
    f,ax=frame('The heavier billing basis wins','Same 120 × 80 × 60 cm package; assumed volume divisor 6,000 cm³/kg.');setup(ax,ylabel='Kilograms')
    x=np.arange(2);width=.24
    for i,(label,vals) in enumerate([('Actual mass',[40,130]),('Dimensional mass',[96,96]),('Chargeable weight',[96,130])]):
        xx=x+(i-1)*width;ax.bar(xx,vals,width=.21,color=COL[i],label=label)
        for q,v in zip(xx,vals):ax.text(q,v+5,str(v),color=FG,fontsize=14,ha='center')
    ax.set_xticks(x,['Light box','Dense box']);ax.set_ylim(0,160);ax.grid(axis='x',visible=False)
    ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.16),ncol=3,fontsize=13,labelcolor=FG)
    save(f,'air-weight')
    stacked('air-downtime','The cost of waiting outweighs the freight premium','Three days ground / one day air; $15,000 downtime per day; common freight cost omitted.',
        ['Ground','Air'],[('Downtime ($k)',[45,15]),('Air surcharge ($k)',[0,2])],'Incremental modeled cost ($ thousands)',fmt=lambda v:f'${v:g}k')
    f,ax=frame('A pull signal moves upstream','Parts and replenishment information move in opposite directions.');schematic(ax)
    for i,(x,l) in enumerate(zip([.16,.5,.84],['Upstream\nproducer','Local\nbuffer','Final\nassembly'])):box(ax,x,.57,.24,.26,l,i,17)
    arrow(ax,(.29,.57),(.365,.57),COL[0]);arrow(ax,(.63,.57),(.705,.57),COL[0])
    ax.text(.5,.82,'Physical parts move downstream',ha='center',color=COL[0],fontsize=17,weight='bold')
    arrow(ax,(.84,.4),(.84,.23),COL[2]);arrow(ax,(.84,.23),(.16,.23),COL[2]);arrow(ax,(.16,.23),(.16,.4),COL[2])
    ax.text(.5,.105,'Consumption signal requests a refill',ha='center',color=COL[2],fontsize=16)
    save(f,'jit-pull')
    f,ax=frame('Inventory buys six hours of continuity','480 parts initially; consumption 80 parts/hour; delayed replenishment arrives at hour 8.')
    setup(ax,xlabel='Elapsed operating hours',ylabel='Parts on hand');ax.plot([0,6,8],[480,0,0],color=COL[0],lw=3)
    ax.plot([8,8],[0,480],color=COL[0],lw=3);ax.plot([8,10],[480,320],color=COL[0],lw=3)
    ax.axvspan(6,8,color=COL[2],alpha=.18);ax.text(7,210,'Production\nstopped',ha='center',fontsize=16,color=COL[2])
    ax.annotate('480 parts arrive',(8,480),(8.5,540),color=FG,fontsize=14,arrowprops=dict(arrowstyle='->',color=FG))
    ax.set_xlim(0,10);ax.set_ylim(0,595);ax.set_xticks(range(0,11,2));save(f,'jit-buffer')
    bars('nearshore-inventory','Shorter transit frees working capital','$100,000 purchases per day; assuming ownership throughout transit.',
         ['30 days in transit','10 days in transit'],[3,1],'Inventory at cost ($ millions)',fmt=lambda v:f'${v:g}m')
    bars('nearshore-recurring','Capital released is not annual profit','2% purchase premium vs 10% carrying-rate assumption on $2m released.',
         ['Purchase premium','Carrying saving','Remaining gap'],[730,200,530],'Recurring annual impact ($ thousands)',fmt=lambda v:f'${v:g}k')
def batch2():
    f,ax=frame('The cloud abstracts physical infrastructure','Each higher layer relies on lower layers; service boundaries vary.')
    schematic(ax)
    for i,(y,text) in enumerate(zip([.84,.63,.42,.21],['Application + customer data','Managed runtime and coordination','Virtual servers, networking and storage','Physical computers, network, power and cooling'])):
        box(ax,.5,y,.78,.15,text,i,17)
        if i<3:arrow(ax,(.91,y),(.91,y-.18),COL[i])
    save(f,'cloud-layers')
    f,ax=frame('Redundancy must include shared dependencies','Hypothetical independent region outages and one required common service.')
    schematic(ax)
    box(ax,.12,.5,.19,.22,'User\nrequest',0,15)
    box(ax,.39,.73,.24,.22,'Region A\n99% available',1,16)
    box(ax,.39,.27,.24,.22,'Region B\n99% available',1,16)
    box(ax,.76,.5,.31,.25,'Required shared service\n99.5% available',2,16)
    arrow(ax,(.226,.54),(.263,.69));arrow(ax,(.226,.46),(.263,.31))
    arrow(ax,(.523,.71),(.595,.55));arrow(ax,(.523,.29),(.595,.45))
    ax.text(.76,.17,'99.99% × 99.5%\n≈ 99.49% end-to-end',ha='center',va='center',fontsize=17,color=COL[2],weight='bold')
    ax.text(.39,.50,'Either region\n99.99%',ha='center',va='center',fontsize=13,color=COL[1])
    save(f,'cloud-availability')
    f,ax=frame('The service extends beyond orbit','A conceptual view of space service segments; not a network map.')
    schematic(ax)
    box(ax,.165,.53,.28,.36,'Space segment\nOrbiting systems',0,17)
    box(ax,.50,.53,.28,.36,'Ground segment\nService management',1,16)
    box(ax,.835,.53,.28,.36,'User segment\nReceivers + applications',2,15)
    arrow(ax,(.32,.53),(.345,.53));arrow(ax,(.655,.53),(.68,.53))
    ax.text(.5,.14,'Examples: communications • weather information • positioning, navigation and timing',color=SUB,ha='center',fontsize=15)
    save(f,'security-services')
    bars('security-redundancy','Two sources do not guarantee continuity','Hypothetical 1% source unavailability; independence versus perfect correlation.',
        ['One source','Independent pair','Correlated pair'],[1,.01,1],'Unavailable fraction (%)',fmt=lambda v:f'{v:g}%')
    f,ax=frame('Gravity supplies the inward acceleration','Circular free fall around an idealized Earth. Diagram not to scale.',
               'PDV original physics schematic • based on Newtonian circular motion')
    ax.set_position([.23,.14,.54,.60]);ax.set_aspect('equal');ax.set_xlim(-1.5,1.8);ax.set_ylim(-1.3,1.4);ax.axis('off')
    ax.add_patch(Circle((0,0),.47,fc='#1b506b',ec=COL[1],lw=2));ax.text(0,0,'Earth',ha='center',va='center',color=FG,fontsize=17)
    ax.add_patch(Circle((0,0),1,fill=False,ec=SUB,lw=2,ls='--'))
    p=np.array([math.sqrt(.5),math.sqrt(.5)]);ax.scatter([p[0]],[p[1]],s=150,color=COL[2],zorder=5)
    arrow(ax,p, p+np.array([-.56,.56]),COL[0],3)
    ax.text(-.68,1.17,'Velocity (tangent)',color=COL[0],ha='center',fontsize=15)
    arrow(ax,p,p*.22,COL[2],3)
    ax.text(1.28,.18,'Gravity\n(inward)',color=COL[2],ha='center',fontsize=15)
    arrow(ax,(.8,-.6),(.91,-.42),SUB,2)
    save(f,'orbit-forces')
    f,ax=frame('Gravity remains strong in low orbit','400 km altitude; ideal spherical Earth radius 6,371 km.',
               'PDV original calculation • μ ≈ 398,600 km³/s²; NASA/JPL')
    ax.set_position([.22,.23,.58,.43]);setup(ax,xlabel='Percent of gravitational acceleration at mean surface radius')
    ax.barh([0,1],[100,(6371/6771)**2*100],height=.50,color=[COL[1],COL[0]])
    ax.set_yticks([0,1],['Surface','400 km altitude']);ax.invert_yaxis();ax.set_xlim(0,120);ax.grid(axis='y',visible=False)
    ax.text(102,0,'100%',color=FG,fontsize=16,weight='bold',va='center')
    ax.text(90,1,'88.5%',color=FG,fontsize=16,weight='bold',va='center')
    ax.text(.5,-.29,'Circular orbit: 7.67 km/s  •  92.4 minutes per revolution',transform=ax.transAxes,color=COL[2],ha='center',fontsize=15)
    save(f,'orbit-gravity')
    f,ax=frame('Different orbital regimes serve different missions','Illustrative rings use compressed spacing; distances are not drawn to scale.',
               'PDV original schematic • nominal altitudes: ESA and NASA')
    ax.set_position([.08,.15,.54,.63]);ax.set_aspect('equal');ax.set_xlim(-3.3,3.3);ax.set_ylim(-3.3,3.3);ax.axis('off')
    ax.add_patch(Circle((0,0),.86,fc='#1b506b',ec=COL[1],lw=2));ax.text(0,0,'Earth',ha='center',va='center',color=FG,fontsize=18)
    for r,col in [(1.2,0),(2.0,1),(2.9,2)]:
        ax.add_patch(Circle((0,0),r,fill=False,lw=2.6,ec=COL[col]))
        ax.scatter([r*math.cos(math.pi/4)],[r*math.sin(math.pi/4)],s=95,color=COL[col])
    f.text(.62,.65,'LEO example',fontsize=18,weight='bold',color=COL[0]);f.text(.62,.59,'500 km • ~95 min',fontsize=16,color=FG)
    f.text(.62,.48,'MEO example',fontsize=18,weight='bold',color=COL[1]);f.text(.62,.42,'20,200 km • ~12 hr',fontsize=16,color=FG)
    f.text(.62,.31,'GEO',fontsize=18,weight='bold',color=COL[2]);f.text(.62,.25,'35,786 km • sidereal day',fontsize=16,color=FG)
    save(f,'regimes-rings')
    bars('regimes-delay','Distance sets a floor on latency','Vertical one-way path in vacuum, using 300,000 km/s approximate light speed.',
        ['LEO example\n500 km','MEO example\n20,200 km','GEO\n35,786 km'],[500/300,20200/300,35786/300],'One-way propagation (ms)',fmt=lambda v:f'{v:.2f} ms')
def batch3():
    f,ax=frame('Most modeled debris is too small to catalogue individually',
        'Estimated numbers by object diameter; logarithmic axis emphasizes orders of magnitude.',
        'PDV original chart • ESA MASTER-8, reference population Feb 2026; published Nov 2026 statistics')
    ax.set_position([.23,.24,.64,.45]);setup(ax,xlabel='Estimated number of debris objects (logarithmic scale)')
    ax.set_xscale('log');ax.set_xlim(1e5,1e9)
    vals=[1.5e6,230e6];ax.scatter(vals,[0,1],s=300,color=[COL[1],COL[2]],zorder=4)
    ax.set_yticks([0,1],['>1 cm to 10 cm','>1 mm to 1 cm']);ax.invert_yaxis();ax.set_ylim(1.5,-.5)
    ax.set_xticks([1e5,1e6,1e7,1e8,1e9],['100k','1m','10m','100m','1bn'])
    ax.text(vals[0]*1.25,0,'1.5 million',color=FG,fontsize=17,va='center',weight='bold')
    ax.text(vals[1]/1.25,1,'230 million',color=FG,fontsize=17,ha='right',va='center',weight='bold')
    save(f,'debris-scale')
    f,ax=frame('Orbital debris is a stock with multiple flows','Collision-generated fragments can create a reinforcing feedback loop.')
    schematic(ax)
    box(ax,.15,.57,.23,.26,'Retired craft +\nnew fragments',0,16)
    box(ax,.50,.57,.30,.29,'Objects in the\norbital environment',1,16)
    box(ax,.85,.57,.23,.26,'Decay or safe\ndisposal',2,16)
    arrow(ax,(.28,.57),(.335,.57),COL[0]);arrow(ax,(.665,.57),(.72,.57),COL[2])
    box(ax,.50,.19,.32,.17,'Some collisions\nproduce fragments',3,15)
    arrow(ax,(.45,.41),(.45,.29),COL[3]);arrow(ax,(.55,.29),(.55,.41),COL[3])
    ax.text(.5,.86,'Adds to stock',ha='center',color=COL[0],fontsize=14)
    ax.text(.85,.80,'Removes from stock',ha='center',color=COL[2],fontsize=14)
    save(f,'debris-stock')
    f,ax=frame('Same light speed, different path lengths','Idealized half-tick between mirrors viewed from two inertial frames.',
               'PDV original schematic • special relativity; geometric illustration, not apparatus')
    schematic(ax)
    ax.text(.24,.93,'Clock rest frame',ha='center',weight='bold',fontsize=17,color=FG)
    ax.text(.74,.93,'Frame observing motion',ha='center',weight='bold',fontsize=17,color=FG)
    # panel 1
    ax.plot([.12,.36],[.24,.24],lw=8,color=SUB,solid_capstyle='round')
    ax.plot([.12,.36],[.73,.73],lw=8,color=SUB,solid_capstyle='round')
    arrow(ax,(.24,.25),(.24,.71),COL[0],3);ax.text(.285,.49,'L = cΔτ',ha='left',fontsize=17,color=COL[0])
    # panel 2
    ax.plot([.50,.64],[.24,.24],lw=8,color=SUB,solid_capstyle='round')
    ax.plot([.50,.64],[.73,.73],lw=6,color=GRID,ls='--')
    ax.plot([.81,.95],[.73,.73],lw=8,color=SUB,solid_capstyle='round')
    arrow(ax,(.57,.26),(.88,.71),COL[0],3)
    ax.plot([.57,.88],[.24,.24],lw=2,ls='--',color=COL[2])
    ax.plot([.88,.88],[.24,.73],lw=2,ls='--',color=SUB)
    ax.text(.73,.14,'vΔt',ha='center',fontsize=17,color=COL[2])
    ax.text(.65,.54,'cΔt',ha='center',rotation=43,fontsize=18,color=COL[0],weight='bold')
    ax.text(.91,.41,'L',ha='left',fontsize=18,color=SUB)
    ax.text(.5,.02,'The diagonal path is longer, but light speed c is invariant.',ha='center',fontsize=15,color=SUB)
    save(f,'relativity-lightclock')
    f,ax=frame('GPS clock rates receive two competing shifts','Approximate daily offsets relative to clocks on the terrestrial reference geoid.',
               'PDV original chart • NIST PTTI proceedings, p. 4; rounded values')
    ax.set_position([.28,.20,.63,.5]);setup(ax,xlabel='Clock rate offset (microseconds per day)')
    labs=['Motion','Gravitational\npotential','Net'];vals=[-7,45,38]
    ax.axvline(0,lw=1.6,color=FG);ax.barh(np.arange(3),vals,color=[COL[1],COL[2],COL[0]],height=.48)
    ax.set_yticks(np.arange(3),labs);ax.invert_yaxis();ax.set_xlim(-18,55);ax.grid(axis='y',visible=False)
    for i,v in enumerate(vals):ax.text(v+(2 if v>0 else -2),i,f'{v:+d}',ha='left' if v>0 else 'right',va='center',fontsize=18,color=FG,weight='bold')
    save(f,'relativity-gps')
    flow('time-standard','A physical rhythm becomes shared time','Conceptual sequence from atomic frequency to coordinated civil time.',
        ['Atomic\ntransition','Clock\ncounts cycles','Local interval\nrealized','Compare clock\nreadings'],'SI second: 9,192,631,770 periods of the defined caesium-133 transition.')
    f,ax=frame('Two worldlines, two elapsed times','Perfectly idealized turnaround; flat spacetime; travel speed 0.8c each way.',
               'PDV original spacetime model • departure coordinates; speed and durations hypothetical')
    ax.set_position([.17,.18,.65,.55]);setup(ax,xlabel='Distance in departure frame (light-years)',ylabel='Coordinate time (years)')
    ax.plot([0,0],[0,10],color=COL[1],lw=3,marker='o')
    ax.plot([0,4,0],[0,5,10],color=COL[0],lw=3,marker='o')
    ax.set_xlim(-.6,5);ax.set_ylim(-.4,10.8);ax.set_xticks(range(0,6));ax.set_yticks(range(0,11,2))
    ax.text(.16,4.5,'10 years\nstationary clock',fontsize=15,color=COL[1],va='center')
    ax.text(2.5,2.4,'3 years',fontsize=15,color=COL[0],ha='left')
    ax.text(2.5,7.6,'3 years',fontsize=15,color=COL[0],ha='left')
    ax.annotate('Turnaround',(4,5),(4.16,5.75),color=FG,fontsize=14,arrowprops=dict(arrowstyle='->',color=SUB))
    ax.annotate('Reunited: 10 vs 6 years',(0,10),(.75,10.2),color=FG,fontsize=15,arrowprops=dict(arrowstyle='->',color=SUB))
    save(f,'time-worldlines')
if __name__=='__main__':
    import sys
    {'1':batch1,'2':batch2,'3':batch3}.get(sys.argv[1] if len(sys.argv)>1 else '',lambda:(batch1(),batch2(),batch3()))()
