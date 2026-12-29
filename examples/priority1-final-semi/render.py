"""Original Priority 1 cross-discipline semifinal diagrams; conceptual or explicitly illustrative.
Python 3, numpy, matplotlib. No external assets or copied art.
"""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon
OUT=Path(__file__).resolve().parents[2]/'shared-assets'
BG='#102033'; FG='#f2f6fa'; MUT='#bdcfe2'; GRID='#3a5269'
BLUE='#70b8f4'; TEAL='#4bd1b7'; AMBER='#ffd180'; PINK='#ec92b0'; PANEL='#213a51'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':15,'text.color':FG,'axes.labelcolor':FG,'xtick.color':FG,'ytick.color':FG,'axes.facecolor':BG,'figure.facecolor':BG,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
def new(title,sub):
    f=plt.figure(figsize=(11,6.4),dpi=130)
    f.text(.05,.94,title,fontsize=24,fontweight='bold',va='top')
    f.text(.05,.86,sub,fontsize=14,color=MUT,va='top')
    return f
def save(f,name,foot):
    f.text(.05,.045,foot,fontsize=11,color=MUT,va='bottom')
    f.savefig(OUT/f'p1final-semi-{name}.png',dpi=130,facecolor=BG)
    plt.close(f)
def diagram(f,rect=(.05,.13,.90,.65)):
    a=f.add_axes(rect);a.set_xlim(0,1);a.set_ylim(0,1);a.axis('off');return a
def box(ax,x,y,w,h,title,body='',ec=GRID,fill=PANEL,fs=15):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.008,rounding_size=.015',facecolor=fill,edgecolor=ec,linewidth=1.5))
    ax.text(x+w/2,y+h*(.65 if body else .5),title,ha='center',va='center',fontsize=fs,fontweight='bold')
    if body:ax.text(x+w/2,y+h*.28,body,ha='center',va='center',fontsize=12,color=MUT)
def arrow(a,x,y,X,Y,c=TEAL):
    a.annotate('',xy=(X,Y),xytext=(x,y),arrowprops=dict(arrowstyle='-|>',lw=2,color=c,shrinkA=1,shrinkB=1))
def r(a,x,y,w,h,c,edge=None):
    a.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor=edge or c,lw=1))
def line_axis(f,rect=(.11,.19,.81,.56)):
    a=f.add_axes(rect);a.grid(True,axis='y',color=GRID,alpha=.55);a.set_axisbelow(True);a.tick_params(length=0);return a

# Semiconductor energy bands. Metal has available empty/filled states in same band.
f=new('Why carriers can move','Energy bands, not literal layers of a crystal')
a=diagram(f)
for i,(title,low,high) in enumerate([('Metal',.48,.48),('Semiconductor',.39,.60),('Insulator',.26,.74)]):
    x=.09+.30*i;w=.19
    a.text(x+w/2,.97,title,ha='center',va='top',fontweight='bold',fontsize=17)
    if i==0:
        r(a,x,.30,w,.42,GRID)
        r(a,x,.30,w,.21,BLUE)
        a.plot([x,x+w],[.51,.51],ls='--',color=AMBER,lw=2)
        a.text(x+w/2,.59,'available\nstates',ha='center',fontsize=12)
        a.text(x+w/2,.38,'occupied',ha='center',fontsize=12,color=BG)
        a.text(x+w/2,.12,'No forbidden gap\nat occupied edge',ha='center',fontsize=12,color=MUT)
    else:
        r(a,x,.20,w,low-.20,BLUE);r(a,x,high,w,.83-high,GRID)
        a.text(x+w/2,(low+.20)/2,'valence',ha='center',va='center',fontsize=12,color=BG)
        a.text(x+w/2,(high+.83)/2,'conduction',ha='center',va='center',fontsize=12)
        arrow(a,x+w*.48,low+.01,x+w*.48,high-.01,AMBER)
        a.text(x+w*.56,(low+high)/2,'gap',ha='left',va='center',fontsize=12,color=AMBER)
        a.text(x+w/2,.12,'Smaller forbidden gap' if i==1 else 'Larger forbidden gap',ha='center',va='top',fontsize=12,color=MUT)
a.annotate('',xy=(.035,.87),xytext=(.035,.20),arrowprops=dict(arrowstyle='-|>',color=MUT,lw=2));a.text(.015,.55,'Energy',rotation=90,ha='center',va='center',fontsize=12,color=MUT)
save(f,'physics-bands','Conceptual diagrams; band shapes and gaps are not to energy scale.')

f=new('A gate creates a path for current','Simplified enhancement-mode n-channel MOSFET')
a=diagram(f)
for i,on in enumerate([False,True]):
    x=.02+.51*i;w=.45
    a.text(x+w/2,.96,'Gate low: channel absent' if not on else 'Gate high: inversion channel',ha='center',va='top',fontsize=15,fontweight='bold')
    r(a,x,.18,w,.41,'#714b69');r(a,x+.035,.42,.10,.17,BLUE);r(a,x+w-.135,.42,.10,.17,BLUE)
    r(a,x+.135,.59,.18,.037,AMBER);r(a,x+.14,.627,.17,.12,GRID)
    a.text(x+.225,.69,'Gate',ha='center',va='center',fontsize=12)
    a.text(x+.085,.495,'Source',ha='center',fontsize=11,color=BG);a.text(x+w-.085,.495,'Drain',ha='center',fontsize=11,color=BG)
    a.text(x+.225,.27,'p-type body',ha='center',fontsize=14)
    a.text(x+.225,.80,'Insulator',ha='center',fontsize=12,color=AMBER);a.plot([x+.225,x+.225],[.79,.628],color=AMBER,lw=1,ls=':')
    if on:
        r(a,x+.135,.56,.18,.03,TEAL);a.plot([x+.07,x+w-.07],[.57,.57],lw=2,color=TEAL)
        a.text(x+.225,.38,'electrons form channel',ha='center',color=TEAL,fontsize=12)
        for xx in [.18,.225,.27]:arrow(a,x+xx,.625,x+xx,.59,TEAL)
    else:
        a.text(x+.225,.38,'no conducting bridge',ha='center',color=MUT,fontsize=12)
save(f,'physics-gate','Conceptual cross-section; actual device structures and dimensions vary.')

# Wafer production and proportional disks.
f=new('A wafer is a qualified crystal','Primary operations between refined silicon and a finished substrate')
a=diagram(f)
cols=[('Purified polysilicon','Many crystals'),('Single-crystal growth','Seed and controlled melt'),('Slice ingot','Thin circular disks'),('Lap / etch / polish','Geometry and surface'),('Clean / inspect','Qualified wafer')]
for i,(h,b) in enumerate(cols):
    x=.025+(i%3)*.33; y=.64 if i<3 else .22
    if i>=3:x=.025+(4-i)*.33
    box(a,x,y,.28,.24,h,b,TEAL if i==4 else GRID,fs=14)
    if i in (0,1):arrow(a,x+.29,y+.12,x+.326,y+.12)
    elif i==2:
        a.plot([x+.14,x+.14,x-.19],[y,.52,.52],color=TEAL,lw=2)
        arrow(a,x-.19,.52,x-.19,.46)
    elif i==3:arrow(a,x-.005,y+.12,x-.04,y+.12)
save(f,'wafers-flow','Conceptual sequence; specialized processing or alternative crystal-growth routes may be used.')

f=new('Fifty percent wider, 125% more area','Equal-scale disks with illustrative full-die grids')
ax=f.add_axes([.05,.17,.9,.60]);ax.set_aspect('equal');ax.set_xlim(-1.6,6.0);ax.set_ylim(-1.7,1.7);ax.axis('off')
for cx,rad,txt,area in [(0,1,'200 mm','31,416 mm²'),(3.8,1.5,'300 mm','70,686 mm²')]:
    circ=Circle((cx,0),rad,facecolor=PANEL,edgecolor=TEAL,lw=3);ax.add_patch(circ)
    for xx in np.arange(-1.5,1.5,.24):
        for yy in np.arange(-1.5,1.5,.20):
            corners=[(xx+i*.24,yy+j*.20) for i in [0,1] for j in [0,1]]
            if max(math.hypot(*c) for c in corners)<rad-.04:
                ax.add_patch(Rectangle((cx+xx+.008,yy+.008),.224,.184,fc=BLUE,ec=BG,lw=.6))
    ax.text(cx,-rad-.14,txt+' · '+area,ha='center',va='top',fontsize=15,fontweight='bold')
save(f,'wafers-area','Geometric area only; grid does not estimate actual die count, edge exclusion or yield.')

# Fabrication diagrams.
f=new('Patterning changes a material layer','A selected repeated process loop; sequence varies by layer')
a=diagram(f)
for i,(h,b) in enumerate([('Deposit film','Add material'),('Pattern resist','Select locations'),('Remove / modify','Transfer pattern'),('Measure','Check results')]):
    x=.023+.25*i
    box(a,x,.47,.20,.25,h,b,TEAL if i==3 else GRID,fs=14)
    if i<3:arrow(a,x+.205,.59,x+.245,.59)
a.plot([.875,.875,.125],[.46,.22,.22],color=AMBER,lw=2);arrow(a,.125,.22,.125,.46,AMBER)
a.text(.50,.17,'Feedback to process controls and repeat for new layers',ha='center',fontsize=14,color=AMBER)
save(f,'fab-flow','Conceptual transformation and measurement cycle, not a fabrication recipe.')

f=new('A chip is built as a vertical stack','Selected transistor regions, contacts and metal wiring layers')
a=diagram(f)
x=.09;w=.64
r(a,x,.1,w,.26,'#714b69');r(a,x,.36,w,.50,PANEL)
for j,y in enumerate([.47,.64,.79]):
    for p,q in ([(.045,.19),(.30,.26)] if j!=1 else [(.14,.32)]):
        r(a,x+p,y,.18 if j==0 else q,.055,AMBER)
for xx,y,dy in [(x+.13,.31,.16),(x+.39,.31,.16),(x+.18,.525,.115),(x+.40,.525,.115),(x+.29,.695,.095)]:
    r(a,xx,y,.035,dy,AMBER)
for p in [.065,.32,.51]:r(a,x+p,.30,.11,.06,BLUE)
r(a,x+.21,.36,.10,.027,TEAL);r(a,x+.21,.387,.10,.074,GRID)
for y,lab in [( .20,'Silicon / devices'),(.39,'Contact and gate'),(.50,'Metal level'),(.68,'Insulating dielectric'),(.81,'Higher metal level')]:
    a.plot([x+w,.77],[y,y],color=MUT,lw=1);a.text(.80,y,lab,va='center',fontsize=13)
a.text(.41,.91,'Metal interconnections and vertical vias',ha='center',fontsize=14,color=AMBER)
save(f,'fab-stack','Simplified cutaway; actual layers, contact routing, materials and dimensions vary.')

# litho flow and overlay.
f=new('Pattern the resist, then form the feature','A conceptual positive-resist patterning sequence')
a=diagram(f)
for i,head in enumerate(['Expose selected areas','Develop resist','Transfer pattern']):
    x=.03+i*.33; w=.27
    a.text(x+w/2,.95,head,ha='center',va='center',fontsize=14,fontweight='bold')
    r(a,x,.20,w,.14,'#714b69');r(a,x,.34,w,.13,BLUE)
    if i==0:
        r(a,x,.47,w,.12,AMBER)
        for k in [0,1,2]:arrow(a,x+w*.31+k*.036,.90,x+w*.31+k*.036,.60,TEAL)
        a.text(x+w/2,.72,'light',ha='center',color=TEAL,fontsize=12)
    else:
        for p in [0,.65]:r(a,x+w*p,.47,w*.35,.12,AMBER)
        if i==2:r(a,x+w*.35,.34,w*.30,.13,BG)
    if i<2:arrow(a,x+w+.007,.40,x+.32,.40)
a.text(.50,.09,'Silicon substrate',ha='center',fontsize=12,color=PINK)
a.text(.22,.09,'Blue: target film',ha='center',fontsize=12,color=BLUE)
a.text(.80,.09,'Amber: resist',ha='center',fontsize=12,color=AMBER)
save(f,'litho-flow','Simplified materials-transfer schematic; actual sequence and chemistry vary.')

f=new('Overlay can matter as much as sharpness','Hypothetical 20 nm contact and 30 nm landing pad')
ax=f.add_axes([.05,.20,.90,.54]);ax.set_aspect('equal');ax.set_xlim(0,120);ax.set_ylim(0,45);ax.axis('off')
for i,shift in enumerate([0,3,7]):
    x=5+i*40;y=11
    r(ax,x,y,30,30,BLUE)
    r(ax,x+5+shift,y+5,20,20,TEAL if shift<7 else PINK,edge=FG)
    ax.text(x+15,43,f'Shift {shift} nm',ha='center',fontsize=14,fontweight='bold')
    ax.text(x+15,6,['5 nm margin','2 nm margin','2 nm overhang'][i],ha='center',fontsize=13,color=AMBER)
save(f,'litho-overlay','Equal scale in the three examples; blue pad, outlined contact. Illustrative geometry, not a design rule.')

# yield
f=new('Yield changes wafer cost per good die','Illustrative $10,000 processed wafer; 500 candidate sites')
a=line_axis(f); ys=np.arange(.40,.951,.01); a.plot(ys*100,10000/(500*ys),color=TEAL,lw=3)
for Y in [.5,.8]:
    v=10000/(500*Y);a.scatter([Y*100],[v],color=AMBER,s=70,zorder=3);a.annotate(f'{Y:.0%} → ${v:.0f}',(Y*100,v),xytext=(8,8),textcoords='offset points',color=AMBER,fontweight='bold')
a.set(xlabel='Fraction of candidate dies passing (%)',ylabel='Wafer cost per good die ($)',ylim=(0,55),xlim=(40,95))
save(f,'yield-cost','Worked example; excludes design, packaging, testing and other costs.')

f=new('Area magnifies random-defect exposure','Poisson probability of zero fatal defects, exp(−D × A)')
a=line_axis(f); area=np.linspace(0,6,100)
for D,c in [(.10,BLUE),(.20,TEAL),(.40,PINK)]:a.plot(area,np.exp(-D*area)*100,lw=3,color=c,label=f'D = {D:.2f} /cm²')
for xx in [1,4]:
    yy=math.exp(-.2*xx)*100;a.scatter(xx,yy,color=AMBER,s=60,zorder=3)
    a.annotate(f'{yy:.1f}%',(xx,yy),xytext=(5,9),textcoords='offset points',color=AMBER)
a.set(xlabel='Die area (cm²)',ylabel='Zero-fatal-defect probability (%)',xlim=(0,6),ylim=(0,105));a.legend(frameon=False,labelcolor=FG,loc='upper right')
save(f,'yield-poisson','Illustrative independent uniform fatal defects; does not model clustering, systematic defects or repair.')

# Equipment
f=new('Process tools do different jobs','A semiconductor fab is a coordinated equipment system')
a=diagram(f)
for i,(h,b) in enumerate([('Deposition','Add material'),('Lithography','Define locations'),('Etch / CMP','Remove / flatten'),('Implant / heat','Tune properties'),('Clean / handle','Preserve condition'),('Metrology','Measure / inspect')]):
    x=.02+i%3*.33;y=.62-(i//3)*.37
    box(a,x,y,.29,.25,h,b,TEAL if i==5 else GRID,fs=15)
a.text(.50,.07,'Measurements guide process adjustments across tool families',ha='center',color=AMBER,fontsize=14)
save(f,'tools-ecosystem','Conceptual categories, not mutually exclusive and not a process recipe.')

f=new('The bottleneck sets line throughput','Illustrative equivalent completed wafers per hour')
a=line_axis(f);x=np.arange(2);w=.26
a.bar(x-w/2,[40,40],w,color=BLUE,label='Lithography');a.bar(x+w/2,[30,40],w,color=TEAL,label='Etching')
for xs,vals in [(x-w/2,[40,40]),(x+w/2,[30,40])]:
    for p,v in zip(xs,vals):a.text(p,v+1,f'{v}',ha='center',fontweight='bold')
a.set_xticks(x,['Baseline','More etch capacity']);a.set_ylim(0,60);a.set_ylabel('Wafer equivalents/hour');a.legend(frameon=False,labelcolor=FG,loc='upper center',ncol=2)
save(f,'tools-capacity','Assumes 20 lithography and 40 etch passes per wafer, with all other operations unconstrained.')

# controls
f=new('Shipment controls affect different time horizons','High-level causal channels, not a legal classification')
a=diagram(f);box(a,.04,.63,.24,.24,'Finished chips','Current purchases');box(a,.04,.23,.24,.24,'Production inputs','Future additions')
box(a,.39,.63,.24,.24,'Immediate flow','Products received');box(a,.39,.23,.24,.24,'Capacity stock','Sustained capabilities')
box(a,.73,.63,.23,.24,'Current supply','Available products',TEAL)
box(a,.73,.23,.23,.24,'Future supply','Qualified output',TEAL)
for y in [.75,.35]:
    arrow(a,.29,y,.38,y);arrow(a,.64,y,.72,y)
a.text(.5,.08,'Outcomes also depend on demand, lawful substitutes, learning and other constraints.',ha='center',fontsize=13,color=MUT)
save(f,'controls-channels','Conceptual policy mechanism. Does not depict particular regulated items or transaction instructions.')

f=new('A restriction on addition is not instant loss','Hypothetical productive capacity stock, both retire 10 units annually')
a=line_axis(f); t=np.arange(4);a.plot(t,100+10*t,lw=3,color=BLUE,marker='o',label='20 additions/year')
a.plot(t,100-5*t,lw=3,color=TEAL,marker='o',label='5 additions/year')
a.text(3.04,130,'130',va='center',color=BLUE,fontweight='bold');a.text(3.04,85,'85',va='center',color=TEAL,fontweight='bold')
a.set(xlabel='Years since modeled change',ylabel='Capacity (normalized units)',xlim=(-.1,3.35),ylim=(0,150));a.set_xticks(t);a.legend(frameon=False,labelcolor=FG,loc='lower left')
save(f,'controls-stock','Fictional stock-flow comparison; no country or actual manufacturing capacity is represented.')

# fiber waveguide and signal.
f=new('A higher-index core guides light','Ray picture is an intuition; actual fiber supports waveguide modes')
a=diagram(f);r(a,.04,.28,.91,.55,PANEL,GRID);r(a,.04,.44,.91,.21,BLUE)
a.text(.50,.75,'Lower-index cladding',ha='center',fontsize=16)
a.text(.50,.32,'Lower-index cladding',ha='center',fontsize=16)
a.text(.50,.56,'Higher-index core',ha='center',fontsize=15,color=BG,fontweight='bold')
xx=np.linspace(.07,.93,7); yy=np.array([.44,.65,.44,.65,.44,.65,.44])
a.plot(xx,yy,lw=3,color=AMBER);a.plot([xx[1],xx[1]],[.60,.77],ls='--',lw=1,color=MUT)
a.text(xx[1],.86,'Normal',ha='center',fontsize=12,color=MUT)
a.text(.5,.12,'Total internal reflection at the idealized core–cladding interface',ha='center',fontsize=14,color=AMBER)
save(f,'fiber-guide','Conceptual step-index fiber; dimensions and angles are not to physical scale.')

f=new('Signal power and symbol distinction differ','Illustrative pulse shapes; not measured line data')
ax=f.add_axes([.07,.15,.87,.60]);ax.set_xlim(-1.7,3.6);ax.set_ylim(0,3.05);ax.axis('off')
t=np.linspace(-.45,3.45,600);centers=[0,1,2,3]
for base,amp,sig,c,label in [(2.16,.66,.105,TEAL,'Original pulses'),(1.22,.28,.105,BLUE,'Attenuated'),(.28,.54,.34,AMBER,'Dispersed / overlapping')]:
    y=np.zeros_like(t)+base
    for ctr in centers:y+=amp*np.exp(-(t-ctr)**2/(2*sig**2))
    ax.plot(t,y,lw=3,color=c);ax.axhline(base,color=GRID,lw=.7)
    ax.text(-1.62,base+.04,label,ha='left',va='bottom',fontsize=12,color=c)
ax.annotate('',xy=(3.55,.07),xytext=(-.5,.07),arrowprops=dict(arrowstyle='->',lw=1.5,color=MUT));ax.text(1.55,-.05,'Time →',ha='center',fontsize=12,color=MUT)
save(f,'fiber-pulses','Shape example only: pulse amplitude and width are normalized; propagation effects can coexist.')

# submarine systems
f=new('An optical route is more than one cable','Conceptual, non-geographic view of a complete connection')
a=diagram(f);r(a,.02,.07,.96,.36,'#183651')
box(a,.02,.62,.19,.27,'Terrestrial','Network A',fs=13)
box(a,.25,.62,.19,.27,'Landing /','terminal A',fs=13)
box(a,.56,.62,.19,.27,'Landing /','terminal B',fs=13)
box(a,.79,.62,.19,.27,'Terrestrial','Network B',fs=13)
arrow(a,.215,.75,.245,.75);arrow(a,.755,.75,.785,.75)
a.plot([.345,.345,.655,.655],[.62,.30,.30,.62],color=TEAL,lw=3)
for x in [.43,.50,.57]:r(a,x-.014,.275,.028,.05,AMBER)
a.text(.50,.17,'Optical path with amplification',ha='center',fontsize=14,color=AMBER)
a.text(.50,.05,'Undersea section • schematic only',ha='center',fontsize=12,color=MUT)
save(f,'cables-system','Non-geographic schematic; no actual route, location, spacing or power-delivery detail.')

f=new('More equipped capacity, same hypothetical link','Nominal data throughput in one direction')
a=line_axis(f); bars=a.bar([0,1],[4,12],width=.45,color=[BLUE,TEAL])
a.set_xticks([0,1],['40 wavelengths × 100 Gb/s','60 wavelengths × 200 Gb/s']);a.set_ylim(0,14.8);a.set_ylabel('Gross capacity (Tb/s)')
for b,v in zip(bars,[4,12]):a.text(b.get_x()+b.get_width()/2,v+.35,f'{v} Tb/s',ha='center',fontweight='bold')
save(f,'cables-capacity','Illustrative one-way line capacity; upgrade depends on optical compatibility, noise and overhead.')
