"""Reproducible original diagrams and illustrative worked-example charts."""
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Ellipse, Polygon, Arc
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#122335'; FG='#f1f7fa'; SUB='#b9cbd4'; GRID='#365266'
COL=['#27bdaf','#58adef','#ffc36a','#d28ce5']
def frame(title,sub,footer="PDV original • schematic or illustrative calculation; not factory operating data"):
    f,ax=plt.subplots(figsize=(13.6,7.8),dpi=105,facecolor=BG)
    f.subplots_adjust(left=.15,right=.91,top=.73,bottom=.18)
    ax.set_facecolor(BG)
    f.text(.06,.92,title,fontsize=25,weight='bold',color=FG,va='center')
    f.text(.06,.845,sub,fontsize=14,color=SUB,va='center')
    f.text(.06,.055,footer,fontsize=11,color=SUB,va='center')
    return f,ax
def save(f,name):
    f.savefig(OUT/f'p5-machine-{name}.png',facecolor=BG);plt.close(f)
def setup(ax,xlabel=None,ylabel=None):
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(colors=FG,labelsize=14,length=0,pad=8);ax.set_axisbelow(True);ax.grid(color=GRID,alpha=.7,lw=.8)
    if xlabel:ax.set_xlabel(xlabel,color=SUB,fontsize=14)
    if ylabel:ax.set_ylabel(ylabel,color=SUB,fontsize=14)
def box(ax,x,y,w,h,label,col=0,fs=16):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.012,rounding_size=.018',facecolor='#1b3a4d',edgecolor=COL[col%4],lw=2))
    ax.text(x,y,label,ha='center',va='center',color=FG,fontsize=fs,linespacing=1.4)
def arrow(ax,a,b,color=SUB,lw=2):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',color=color,lw=lw,mutation_scale=15))
def schematic(ax):
    ax.set_position([.065,.17,.87,.58]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
def bars(name,title,subtitle,labels,values,axis,colors=None,fmt=None):
    f,ax=frame(title,subtitle);setup(ax,xlabel=axis)
    ax.set_position([.26,.21,.64,.5]);y=np.arange(len(labels))
    M=max(values);ax.barh(y,values,color=colors or [COL[i%4] for i in range(len(y))],height=.49)
    ax.set_yticks(y,labels=labels);ax.invert_yaxis(); ax.set_xlim(0,M*1.25);ax.grid(axis='y',visible=False)
    for i,v in enumerate(values):ax.text(v+M*.025,i,fmt(v) if fmt else f'{v:g}',color=FG,weight='bold',fontsize=16,va='center')
    save(f,name)
def batch1():
    f,ax=frame('Inside a power transformer','Conceptual liquid-filled unit; physical arrangement varies by design.')
    schematic(ax)
    ax.add_patch(FancyBboxPatch((.13,.14),.67,.63,boxstyle='round,pad=.012',fc='#203e53',ec=COL[1],lw=2))
    ax.add_patch(Rectangle((.26,.27),.40,.37,fc='none',ec='#8198a6',lw=19,joinstyle='miter'))
    # coil marks over each leg, winding coloring
    for x,c in [(.27,COL[2]),(.65,COL[0])]:
        ax.add_patch(Rectangle((x-.042,.30),.084,.31,fc='#132b3d',ec=FG,lw=1))
        for y in np.linspace(.32,.59,9):ax.plot([x-.044,x+.044],[y,y],lw=3.5,color=c)
        ax.plot([x,x],[.61,.79],color=c,lw=3)
        ax.add_patch(Rectangle((x-.024,.77),.048,.105,fc=BG,ec=c,lw=2))
    ax.text(.27,.94,'Primary',color=COL[2],ha='center',fontsize=16,weight='bold')
    ax.text(.65,.94,'Secondary',color=COL[0],ha='center',fontsize=16,weight='bold')
    ax.text(.46,.47,'Magnetic\ncore',ha='center',va='center',color=FG,fontsize=16,weight='bold')
    ax.text(.46,.19,'Insulating fluid + enclosure',ha='center',color=SUB,fontsize=14)
    ax.text(.26,.025,'Copper/aluminum windings',ha='center',color=COL[2],fontsize=13)
    ax.text(.68,.025,'Insulation between conductors',ha='center',color=COL[0],fontsize=13)
    for y in np.linspace(.29,.60,5):ax.plot([.84,.91],[y,y],color=COL[1],lw=4)
    ax.plot([.8,.84,.84],[.64,.64,.30],color=COL[1],lw=2);ax.plot([.91,.91,.8],[.60,.24,.24],color=COL[1],lw=2)
    ax.text(.87,.76,'Cooling',ha='center',color=COL[1],fontsize=14,weight='bold')
    save(f,'transformer-section')
    bars('transformer-throughput','One bottleneck sets factory output','Assume steady demand, compatible product mix and no rework.',
         ['Core + coils','Final assembly','Test + release'],[8,6,5],'Units per month',colors=[COL[1],COL[1],COL[2]])

    f,ax=frame('A turbofan has two air streams','Conceptual commercial engine; shaft and flow shown schematically, not to scale.')
    schematic(ax)
    ax.add_patch(FancyBboxPatch((.08,.15),.84,.67,boxstyle='round,pad=.012',fc='#183a4c',ec=COL[1],lw=2))
    ax.add_patch(FancyBboxPatch((.25,.34),.60,.29,boxstyle='round,pad=.008',fc=BG,ec=SUB,lw=1.7))
    # fan
    ax.plot([.16,.16],[.24,.75],lw=9,color=COL[1]);ax.text(.16,.91,'Fan',ha='center',color=COL[1],fontsize=17,weight='bold')
    for x,label,w,col in [(.35,'Compressor',.16,0),(.52,'Combustor',.15,2),(.70,'Turbines',.16,3)]:
        box(ax,x,.48,w,.20,label,col,13)
    for a,b in [((.02,.70),(.12,.70)),((.185,.71),(.88,.71)),((.92,.71),(.99,.71)),((.92,.48),(.99,.48))]:
        arrow(ax,a,b,COL[1])
    for a,b in [((.02,.48),(.12,.48)),((.185,.48),(.255,.48)),((.445,.48),(.45,.48)),((.605,.48),(.61,.48)),((.79,.48),(.88,.48))]:arrow(ax,a,b,COL[2])
    ax.text(.53,.77,'Bypass air around core',color=COL[1],ha='center',fontsize=15,weight='bold')
    ax.plot([.70,.70,.16,.16],[.34,.25,.25,.34],color=COL[3],lw=2.5)
    arrow(ax,(.45,.25),(.26,.25),COL[3]);ax.text(.50,.18,'Shaft work drives fan and compressor (schematic)',ha='center',color=COL[3],fontsize=13)
    save(f,'engine-flow')
    bars('engine-yield','Yield compounds across stages','Stage pass fractions: 98% × 95% × 97% = 90.307%.',
         ['Starting items','Material check','Process + check','Final release'],[100,98,93.1,90.307],'Expected surviving items per 100 started',fmt=lambda v:f'{v:.1f}')

    f,ax=frame('Parallel construction meets a shared dock','Conceptual block and outfitting flow; a delayed branch can hold integration.')
    schematic(ax)
    for i,(y,l) in enumerate(zip([.78,.50,.22],['Block A\nPlate + assembly','Block B\nAssembly + outfitting','Block C\nSupplier equipment'])):
        box(ax,.13,y,.23,.19,l,i,15)
        arrow(ax,(.255,y),(.40,.50),COL[i])
    box(ax,.52,.50,.23,.32,'Shared dock\nHull erection',3,17)
    arrow(ax,(.65,.50),(.735,.50))
    box(ax,.85,.50,.21,.32,'System integration\n+ trials',0,14)
    save(f,'ship-blocks')
    f,ax=frame('Dock occupancy determines capacity','Steady repeated compatible ships; no downtime outside the modeled cycle.')
    setup(ax,xlabel='Weeks per dock cycle');ax.set_position([.25,.25,.61,.42])
    ax.barh([0,1],[20,20],height=.47,color=COL[1],label='Planned dock work')
    ax.barh([0,1],[0,4],left=[20,20],height=.47,color=COL[2],label='Additional dock work')
    ax.set_yticks([0,1],['Baseline','Delayed inputs']);ax.invert_yaxis();ax.set_xlim(0,28);ax.grid(axis='y',visible=False)
    for y,x,t in [(0,20,'20 weeks'),(1,24,'24 weeks')]:ax.text(x+.35,y,t,fontsize=14,color=FG,va='center',weight='bold')
    ax.legend(loc='upper center',bbox_to_anchor=(.5,1.22),ncol=2,frameon=False,fontsize=13,labelcolor=FG)
    ax.text(.5,-.25,'52 ÷ 20 = 2.60 cycles/year  •  52 ÷ 24 = 2.17 cycles/year',ha='center',transform=ax.transAxes,color=COL[2],fontsize=15,weight='bold')
    save(f,'ship-dock')
    f,ax=frame('A machine follows a controlled feedback loop','A commanded path is not proof that a physical part meets the drawing.')
    schematic(ax)
    for i,(x,l) in enumerate(zip([.13,.37,.62,.87],['CAD / CAM\nDesign + program','CNC control\nPosition command','Physical process\nTool + workpiece','Independent\nmeasurement'])):
        box(ax,x,.62,.21,.30,l,i,15)
        if i<3:arrow(ax,(x+.118,.62),(x+.132,.62))
    arrow(ax,(.87,.45),(.87,.27),COL[2]);arrow(ax,(.87,.27),(.37,.27),COL[2]);arrow(ax,(.37,.27),(.37,.45),COL[2])
    ax.text(.61,.15,'Measurement informs diagnosis, calibration and process correction',ha='center',color=COL[2],fontsize=15)
    save(f,'tool-feedback')
    bars('tool-thermal','Thermal expansion can exceed a tolerance','Assume 100 mm steel length, 12 μm/(m·°C) and a 10°C increase.',
         ['One-sided tolerance','Free thermal expansion'],[10,12],'Micrometers (μm)',colors=[COL[1],COL[2]],fmt=lambda v:f'{v:g} μm')


def batch2():
    f,ax=frame('Lithography transfers patterns in stages','Conceptual process, not a scanner engineering layout.')
    schematic(ax)
    # Exposure system, projected pattern and downstream sequence.
    box(ax,.18,.77,.22,.19,'Source + reticle\nPatterned light',2,15)
    box(ax,.18,.46,.22,.19,'Projection optics',1,15)
    arrow(ax,(.18,.66),(.18,.572),COL[2])
    arrow(ax,(.18,.35),(.18,.28),COL[1])
    ax.add_patch(Rectangle((.05,.19),.26,.07,fc=COL[0],ec=FG,lw=1.2))
    ax.add_patch(Rectangle((.05,.26),.26,.025,fc=COL[3],ec=FG,lw=1))
    ax.text(.18,.12,'Coated wafer',color=FG,fontsize=16,ha='center',weight='bold')
    arrow(ax,(.32,.23),(.40,.23))
    box(ax,.52,.23,.22,.24,'Develop resist\nPattern remains',3,15)
    arrow(ax,(.64,.23),(.73,.23))
    box(ax,.85,.23,.22,.24,'Transfer pattern\n(e.g., etch)',0,14)
    ax.text(.68,.63,'Measure and align each new layer',color=COL[1],fontsize=18,weight='bold',ha='center')
    ax.text(.68,.48,'Then repeat as required by the circuit design.',color=SUB,fontsize=15,ha='center')
    save(f,'lithography-stack')
    bars('lithography-resolution','Wavelength is only part of resolution','Illustrative CD = 0.35 × wavelength / NA; not commercial product specifications.',
         ['193 nm source\nNA = 1.35','13.5 nm source\nNA = 0.33'],[.35*193/1.35,.35*13.5/.33],'Calculated critical dimension (nm)',colors=[COL[1],COL[0]],fmt=lambda v:f'{v:.1f} nm')
    f,ax=frame('The semiconductor value chain','A manufacturing ecosystem links supporting industries and specialized business models.')
    schematic(ax)
    for i,(x,l) in enumerate(zip([.17,.50,.83],['Design\nCircuit + layout','Wafer fabrication\nPattern + build','Assembly / test\nPackage + verify'])):
        box(ax,x,.65,.27,.29,l,i,17)
        if i<2:arrow(ax,(x+.148,.65),(x+.180,.65))
    for i,(x,l) in enumerate(zip([.17,.50,.83],['EDA software +\nreusable design IP','Materials +\nprecision equipment','Substrates +\nassembly equipment'])):
        box(ax,x,.21,.27,.23,l,i,15)
        arrow(ax,(x,.337),(x,.49),COL[i])
    ax.text(.5,.00,'Supporting inputs come from specialized upstream suppliers',ha='center',color=SUB,fontsize=15)
    save(f,'chip-chain')
    bars('chip-cost','Yield changes cost per accepted chip','500 gross dies; USD 9,000 per wafer; USD 3 per attempted package; 98% final test yield.',
         ['90% wafer yield\n441 accepted','80% wafer yield\n392 accepted'],[(9000+450*3)/441,(9000+400*3)/392],'Modeled direct cost per accepted chip (USD)',colors=[COL[0],COL[2]],fmt=lambda v:f'${v:.2f}')
    f,ax=frame('Domestic production still needs imported inputs','Hypothetical pump industry: 10,000 units sold per year.')
    setup(ax,xlabel='Foreign payments (USD millions)')
    ax.set_position([.32,.24,.55,.46]);labels=['Finished pumps\n(previous annual)','Imported inputs\n(new annual)','Imported machine\n(one-time)'];vals=[1,.4,1.2]
    ax.barh(range(3),vals,color=[COL[1],COL[0],COL[2]],height=.48);ax.set_yticks(range(3),labels);ax.invert_yaxis();ax.set_xlim(0,1.48);ax.grid(axis='y',visible=False)
    for i,v in enumerate(vals):ax.text(v+.025,i,f'${v:.1f}m',color=FG,weight='bold',fontsize=16,va='center')
    save(f,'substitution-inputs')
    f,ax=frame('Foreign-payment savings take time','Hypothetical: USD 1.2m imported machinery, then USD 0.6m annual net import reduction.')
    setup(ax,xlabel='Years after initial investment',ylabel='Cumulative foreign-payment savings (USD m)')
    ax.set_position([.17,.20,.72,.52]);years=np.arange(5);savings=-1.2+.6*years
    ax.axhline(0,color=FG,lw=1.2);ax.plot(years,savings,lw=3,marker='o',ms=8,color=COL[0]);ax.set_xticks(years);ax.set_ylim(-1.55,1.53)
    for x,y in zip(years,savings):ax.text(x,y+.11,f'{y:+.1f}' if abs(y)>1e-6 else '0.0',color=FG,weight='bold',fontsize=15,ha='center')
    ax.text(2,-.40,'Simple parity',ha='center',fontsize=14,color=COL[2],weight='bold')
    save(f,'substitution-cumulative')
    f,ax=frame('Complementary investments must align','Illustrative coordination failure: individually rational delays can block the industrial system.')
    schematic(ax)
    box(ax,.5,.46,.26,.24,'Manufacturer\nCredible demand',1,17)
    for x,y,l,i in [(.17,.73,'Training provider\nSkilled workforce',0),(.83,.73,'Component supplier\nQualified inputs',2),(.5,.12,'Test facility\nVerification capacity',3)]:
        box(ax,x,y,.27,.20,l,i,14)
    # two arrows per diagonal, reverse arrow on offset path
    for a,b in [((.29,.65),(.38,.55)),((.39,.61),(.30,.72)),((.71,.65),(.62,.55)),((.61,.61),(.70,.72)),((.46,.24),(.46,.325)),((.54,.325),(.54,.24))]:arrow(ax,a,b)
    ax.text(.5,.94,'Each participant needs the others to commit',ha='center',fontsize=17,color=SUB,weight='bold')
    save(f,'policy-coordination')
    bars('policy-additionality','Gross jobs are not additional jobs','Hypothetical $60m grant; 1,000 gross jobs; 600 estimated without support.',
         ['Cost per gross job\n1,000 gross','Cost per additional job\n400 additional'],[60e6/1000,60e6/400],'Public grant cost per job (USD)',colors=[COL[1],COL[2]],fmt=lambda v:f'${v:,.0f}')

if __name__=='__main__':
    batch1()
    batch2()
