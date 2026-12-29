"""Reproduce 16 original PDV engineering/history/logistics illustrations.
Inputs marked illustrative are the fictional examples in their eight canonical lessons.
The NIF comparison alone is a measured 2022 experiment (LLNL annual report).
All diagrams are conceptual, not engineering/operational drawings.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#102033'; FG='#f2f6fa'; MUT='#bacbdc'; GRID='#3a5269'; BLUE='#70b8f4'; TEAL='#4bd1b7'; AMBER='#ffd180'; VIOLET='#b2a0f1'; CARD='#203b53'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':15,'text.parse_math':False,'text.color':FG,'axes.labelcolor':FG,'xtick.color':FG,'ytick.color':FG,'axes.edgecolor':GRID,'axes.facecolor':BG,'figure.facecolor':BG,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
def fig(title,sub,h=6.7):
    f=plt.figure(figsize=(10,h),dpi=120)
    f.text(.055,.94,title,fontsize=23,fontweight='bold',va='top')
    f.text(.055,.868,sub,fontsize=14,color=MUT,va='top')
    return f
def finish(f,name,foot='Illustrative teaching example · not equipment specifications'):
    f.text(.055,.035,foot,fontsize=12,color=MUT,va='bottom')
    f.savefig(OUT/f'p1final-eng-{name}.png',dpi=120,facecolor=BG)
    plt.close(f)
def panel(f,box=[.06,.12,.88,.68]):
    a=f.add_axes(box);a.set_xlim(0,1);a.set_ylim(0,1);a.axis('off');return a
def box(a,x,y,w,h,title,detail='',color=GRID,fs=16):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.012,rounding_size=.022',facecolor=CARD,edgecolor=color,linewidth=1.8))
    a.text(x+w*.5,y+h*(.64 if detail else .5),title,ha='center',va='center',fontweight='bold',fontsize=fs,color=FG)
    if detail:a.text(x+w*.5,y+h*.26,detail,ha='center',va='center',fontsize=12,color=MUT)
def arrow(a,p,q,color=TEAL,rad=0,style='-|>',lw=2.2):
    a.add_patch(FancyArrowPatch(p,q,arrowstyle=style,connectionstyle=f'arc3,rad={rad}',color=color,lw=lw,mutation_scale=16))
def flow(name,title,sub,nodes,foot='Conceptual system · simplified'):
    f=fig(title,sub,8.2);a=panel(f);n=len(nodes);step=.98/n;h=step*.70
    for i,(head,body) in enumerate(nodes):
        y=.99-(i+.5)*step-h*.5
        box(a,.08,y,.84,h,head,body,TEAL if i==n-1 else GRID)
        if i<n-1:arrow(a,(.5,y-.008),(.5,y-step+h+.008))
    finish(f,name,foot)
# 1. Jet: one fan, two airflow paths, turbine work returns to front.
f=fig('A turbofan divides the airflow','The fan and core both contribute to thrust; conceptual')
a=panel(f)
box(a,.02,.39,.18,.23,'Fan','Intake flow',TEAL)
box(a,.32,.72,.35,.17,'Bypass duct','Air passes around core',BLUE)
box(a,.31,.38,.18,.22,'Compressor','Raises pressure',GRID,13)
box(a,.55,.38,.18,.22,'Combustor','Adds energy',AMBER,13)
box(a,.79,.38,.18,.22,'Turbine','Extracts work',TEAL,13)
arrow(a,(.21,.56),(.32,.80),BLUE)
arrow(a,(.21,.45),(.30,.48),BLUE)
arrow(a,(.50,.49),(.54,.49),AMBER)
arrow(a,(.74,.49),(.78,.49),AMBER)
arrow(a,(.68,.80),(.96,.80),BLUE)
a.text(.83,.88,'Bypass thrust',ha='center',fontsize=13,color=BLUE)
arrow(a,(.98,.48),(.999,.48),AMBER)
a.text(.89,.32,'Core thrust →',ha='center',fontsize=13,color=AMBER)
arrow(a,(.88,.37),(.88,.18),TEAL)
arrow(a,(.88,.18),(.40,.18),TEAL)
arrow(a,(.40,.18),(.40,.37),TEAL)
arrow(a,(.39,.18),(.11,.18),TEAL)
arrow(a,(.11,.18),(.11,.38),TEAL)
a.text(.53,.105,'Shaft work drives fan and compressor',ha='center',fontsize=15,color=TEAL)
finish(f,'jet-flow','Conceptual gas turbine relationships · not a construction drawing')

f=fig('The same thrust, different jet power','Hypothetical 10,000 N thrust at 250 m/s')
a=f.add_axes([.22,.24,.68,.48])
a.barh([0,1],[2.5,2.5],height=.55,color=TEAL,label='Useful propulsive power')
a.barh([0,1],[.5,1.0],left=[2.5,2.5],height=.55,color=AMBER,label='Wake power')
a.set_yticks([0,1],['100 kg/s','50 kg/s']);a.invert_yaxis();a.set_xlim(0,4);a.set_xlabel('Power (MW)')
a.xaxis.grid(True,color=GRID,alpha=.55);a.set_axisbelow(True);a.tick_params(length=0)
for i,t in enumerate([3,3.5]):
    a.text(1.25,i,'2.5',ha='center',va='center',color=BG,fontweight='bold')
    a.text((2.5+t)/2,i,f'{t-2.5:g}',ha='center',va='center',color=BG,fontweight='bold')
    a.text(t+.07,i,f'{t:g} MW',ha='left',va='center',fontweight='bold',fontsize=14)
a.legend(loc='lower center',bbox_to_anchor=(.5,-.27),ncol=2,frameon=False,labelcolor=FG,fontsize=12)
finish(f,'jet-power','Ideal momentum model excludes pressure thrust, fuel mass and engine losses')

# 2. Materials
flow('materials-chain','A material is more than its composition','Follow the processing–structure–properties–performance chain',[
('Composition','Elements and bonding set the possibilities'),
('Processing','Cooling, deformation and heat history'),
('Microstructure','Phases, grains, interfaces and defects'),
('Measured properties','Stiffness, strength, toughness, conductivity'),
('Service performance','Actual loads, temperature and environment')])
f=fig('Stiffness, yield and fracture differ','Schematic tensile curves; no measured material data')
a=f.add_axes([.15,.18,.77,.57])
xd=[0,.65,1.3,2,3.4,5.3,6.2,7];yd=[0,1.15,2.3,2.38,2.85,3.04,2.94,2.6]
xb=[0,.3,.6,.88,1.15];yb=[0,.78,1.56,2.29,3]
a.plot(xd,yd,color=TEAL,lw=3,label='Ductile response')
a.plot(xb,yb,color=AMBER,lw=3,label='Brittle response')
a.scatter([1.15,7],[3,2.6],c=[AMBER,TEAL],s=75,zorder=3)
a.set_xlim(0,7.8);a.set_ylim(0,3.6);a.set_xticks([]);a.set_yticks([])
a.set_xlabel('Strain (fractional elongation)');a.set_ylabel('Stress (force / area)')
a.spines['bottom'].set_visible(True);a.spines['left'].set_visible(True)
a.text(1.4,3.14,'Brittle fracture',color=AMBER,fontsize=13)
a.annotate('Yield and plastic\ndeformation',xy=(1.4,2.31),xytext=(2.1,1.35),arrowprops=dict(arrowstyle='->',color=MUT),fontsize=13,color=MUT)
a.annotate('Initial slope\n≈ Young’s modulus',xy=(.45,.8),xytext=(.75,.35),arrowprops=dict(arrowstyle='->',color=MUT),fontsize=12,color=MUT)
a.text(5.15,2.22,'Ductile fracture',color=TEAL,fontsize=13)
a.legend(loc='upper right',frameon=False,labelcolor=FG,fontsize=12)
finish(f,'materials-stress','Conceptual behavior only · fracture toughness is a separate measured property')

# 3. Nuclear
f=fig('Civilian fission: from heat to electricity','Heat transfer and rejected heat remain essential')
a=panel(f)
box(a,.06,.74,.40,.17,'Controlled fission','Nuclear energy becomes heat',AMBER)
box(a,.06,.44,.40,.17,'Steam system','Transfers useful thermal energy',GRID)
box(a,.06,.14,.40,.17,'Turbine','Steam supplies shaft work',TEAL)
box(a,.60,.14,.34,.17,'Generator','Produces electricity',TEAL)
box(a,.60,.44,.34,.17,'Heat rejection','Residual heat to cooler sink',BLUE)
arrow(a,(.26,.73),(.26,.62),AMBER)
arrow(a,(.26,.43),(.26,.32),TEAL)
arrow(a,(.47,.225),(.59,.225),TEAL)
arrow(a,(.47,.51),(.59,.51),BLUE)
finish(f,'nuclear-chain','Conceptual thermal energy accounting · not a reactor operating diagram')
f=fig('Fusion target gain, not grid gain','National Ignition Facility · December 5, 2022')
a=f.add_axes([.28,.24,.63,.49])
a.barh([0,1],[2.05,3.15],height=.53,color=[BLUE,TEAL]);a.invert_yaxis()
a.set_yticks([0,1],['Laser to target','Fusion output']);a.set_xlim(0,4.2);a.set_xlabel('Energy (megajoules)')
a.xaxis.grid(True,color=GRID,alpha=.55);a.set_axisbelow(True);a.tick_params(length=0)
for i,v in enumerate([2.05,3.15]):a.text(v+.06,i,f'{v:.2f} MJ',va='center',fontweight='bold',fontsize=16)
f.text(.28,.14,'Target-level gain = 3.15 / 2.05 ≈ 1.54',color=TEAL,fontsize=16,fontweight='bold')
finish(f,'nuclear-nif','Source: LLNL 2022 annual report · facility electricity excluded')

# 4. Robotics
f=fig('Feedback makes correction possible','A conceptual control loop, not controller-tuning guidance')
a=panel(f)
box(a,.02,.58,.17,.19,'Target','Desired output',GRID,15)
box(a,.25,.58,.19,.19,'Compare','Error',VIOLET,15)
box(a,.50,.58,.20,.19,'Controller','Correction',TEAL,15)
box(a,.76,.58,.22,.19,'Mechanism','Actual motion',GRID,15)
for p,q in [((.20,.67),(.24,.67)),((.45,.67),(.49,.67)),((.71,.67),(.75,.67))]:arrow(a,p,q)
box(a,.48,.17,.32,.19,'Sensor','Measures actual output',BLUE,15)
arrow(a,(.87,.57),(.80,.37),BLUE)
arrow(a,(.47,.26),(.35,.26),BLUE)
arrow(a,(.35,.26),(.35,.57),BLUE)
a.text(.42,.07,'Feedback arrives with finite delay',ha='center',fontsize=15,color=BLUE)
a.text(.87,.89,'Load affects motion',ha='center',fontsize=12,color=AMBER)
arrow(a,(.87,.86),(.87,.78),AMBER)
finish(f,'robot-loop','Conceptual signal flow · independent safety systems are not represented')
f=fig('Faster equipment is not faster output','Fictional two-stage production cell')
a=f.add_axes([.24,.24,.66,.48]); y=np.arange(2)
a.barh(y-.15,[180,120],height=.26,label='Original',color=BLUE)
a.barh(y+.15,[300,120],height=.26,label='After loader upgrade',color=TEAL)
a.axvline(120,color=AMBER,lw=2,ls='--')
a.set_yticks(y,['Robot loading','Inspection']);a.invert_yaxis();a.set_xlim(0,355);a.set_xlabel('Isolated capacity (units/hour)')
a.xaxis.grid(True,color=GRID,alpha=.5);a.set_axisbelow(True);a.tick_params(length=0)
for i,(v,w) in enumerate([(180,300),(120,120)]):
    a.text(v+5,i-.15,str(v),va='center',fontsize=13)
    a.text(w+5,i+.15,str(w),va='center',fontsize=13)
a.legend(loc='lower center',bbox_to_anchor=(.5,-.27),ncol=2,frameon=False,labelcolor=FG,fontsize=12)
f.text(.24,.80,'Line ceiling = 120 units/hour',fontsize=16,color=AMBER,fontweight='bold')
finish(f,'robot-bottleneck','Steady state with adequate buffers; excludes downtime')

# 5. Thermodynamics
f=fig('Every joule must be accounted for','Fictional 40%-efficient cyclic heat engine')
a=panel(f)
box(a,.07,.70,.38,.18,'Hot reservoir','600 MJ enters',AMBER)
box(a,.07,.39,.38,.18,'Working cycle','Energy balance',GRID)
box(a,.61,.39,.32,.18,'Useful work','240 MJ output',TEAL)
box(a,.07,.08,.38,.18,'Cold reservoir','360 MJ rejected',BLUE)
arrow(a,(.26,.69),(.26,.58),AMBER,lw=3)
arrow(a,(.46,.48),(.60,.48),TEAL,lw=3)
arrow(a,(.26,.38),(.26,.27),BLUE,lw=3)
a.text(.60,.17,'600 = 240 + 360 MJ',fontweight='bold',fontsize=15,color=FG)
finish(f,'thermo-flow','Illustrative cyclic balance · excludes changing stored energy')
f=fig('A warmer source raises the ideal ceiling','Cold reservoir remains at 300 K; reversible limit')
a=f.add_axes([.17,.18,.74,.55])
T=np.linspace(300,1100,161);eta=100*(1-300/T)
a.plot(T,eta,color=TEAL,lw=3);a.scatter([600,900],[50,100*2/3],c=[AMBER,AMBER],s=90,zorder=3)
a.annotate('600 K → 50%',xy=(600,50),xytext=(420,66),color=AMBER,fontsize=14,arrowprops=dict(arrowstyle='->',color=AMBER))
a.annotate('900 K → 66.7%',xy=(900,100*2/3),xytext=(710,39),color=AMBER,fontsize=14,arrowprops=dict(arrowstyle='->',color=AMBER))
a.set_xlim(300,1120);a.set_ylim(0,90);a.set_ylabel('Maximum efficiency (%)');a.set_xlabel('Hot reservoir temperature (K)')
a.grid(True,color=GRID,alpha=.5);a.set_axisbelow(True)
finish(f,'thermo-carnot','Carnot maximum = 1 − Tcold/Thot · real engines fall below this bound')

# 6. Industrial Revolution
f=fig('Invention shifts the bottleneck','Fictional textile process capacity')
a=f.add_axes([.25,.21,.65,.52]);y=np.arange(4)
old=[24,8,12,20];new=[24,32,12,20]
a.barh(y-.15,old,height=.25,color=BLUE,label='Before')
a.barh(y+.15,new,height=.25,color=TEAL,label='After spinning upgrade')
a.set_yticks(y,['Preparation','Spinning','Weaving','Finishing']);a.invert_yaxis();a.set_xlim(0,39)
a.set_xlabel('Finished-equivalent kg/day');a.xaxis.grid(True,color=GRID,alpha=.5);a.set_axisbelow(True);a.tick_params(length=0)
for i,(u,v) in enumerate(zip(old,new)):
    a.text(u+.5,i-.15,str(u),va='center',fontsize=12)
    a.text(v+.5,i+.15,str(v),va='center',fontsize=12)
a.legend(loc='lower center',bbox_to_anchor=(.5,-.25),ncol=2,frameon=False,labelcolor=FG,fontsize=12)
f.text(.25,.78,'System capacity: 8 → 12 kg/day (+50%)',fontsize=15,fontweight='bold',color=AMBER)
finish(f,'industry-capacity','Illustrative equivalent output units · not historical production data')
f=fig('Industrial growth reinforced itself','Conceptual interaction; no single factor explains industrialization')
a=panel(f)
box(a,.06,.69,.35,.18,'Coal and iron','Fuel and materials',AMBER)
box(a,.59,.69,.35,.18,'Machinery','Tools and engines',GRID)
box(a,.59,.17,.35,.18,'Production','Mills and transport',TEAL)
box(a,.06,.17,.35,.18,'Markets','Trade and investment',BLUE)
arrow(a,(.42,.78),(.58,.78),AMBER)
arrow(a,(.77,.68),(.77,.36),TEAL)
arrow(a,(.58,.26),(.42,.26),TEAL)
arrow(a,(.23,.36),(.23,.68),BLUE)
a.text(.50,.51,'Demand and\ncapability interact',ha='center',va='center',fontsize=17,fontweight='bold',color=MUT)
finish(f,'industry-system','Conceptual feedback; labor, institutions, coercion and capital also shaped outcomes')

# 7. Supply chain
f=fig('Two suppliers, one shared dependency','Fictional sourcing network with common upstream exposure')
a=panel(f)
box(a,.26,.75,.48,.17,'Shared upstream capability','Essential qualified input',AMBER)
box(a,.05,.42,.37,.18,'Supplier A','Direct contract',BLUE)
box(a,.58,.42,.37,.18,'Supplier B','Direct contract',TEAL)
box(a,.26,.08,.48,.18,'Assembly operation','Both sources use same input',GRID)
arrow(a,(.43,.74),(.24,.61),AMBER)
arrow(a,(.57,.74),(.76,.61),AMBER)
arrow(a,(.24,.41),(.43,.27),BLUE)
arrow(a,(.76,.41),(.57,.27),TEAL)
finish(f,'chain-network','Fictional structure · not a map of an actual supply chain')
f=fig('Inventory buys time, not continuity','Fictional 4,200 units; consumption of 600 units per day')
a=f.add_axes([.17,.24,.73,.47]);d=np.arange(0,11);s=np.maximum(4200-d*600,0)
a.plot(d,s,color=BLUE,lw=3);a.fill_between(d,s,0,color=BLUE,alpha=.21)
a.axvspan(7,10,color=AMBER,alpha=.22)
a.axvline(7,color=AMBER,ls='--');a.axvline(10,color=TEAL,ls='--')
a.text(7.12,2350,'3-day\nshortfall',color=AMBER,fontsize=14,fontweight='bold')
a.plot([7],[0],'o',color=AMBER);a.set_xlim(0,10.5);a.set_ylim(0,4700)
a.set_xticks([0,2,4,6,7,8,10]);a.set_xlabel('Days since interruption');a.set_ylabel('Usable stock (units)')
a.grid(True,color=GRID,alpha=.5);a.set_axisbelow(True)
f.text(.17,.775,'Stock exhausted day 7; replenishment day 10',fontsize=14,color=MUT)
finish(f,'chain-buffer','1,800 units of unmet component demand under assumed steady consumption')

# 8. Marine
f=fig('Cost and risk transfer are distinct','Sea or inland water transport · Incoterms 2020')
a=panel(f)
a.text(.18,.89,'Loading port',ha='center',fontsize=15,fontweight='bold')
a.text(.81,.89,'Destination port',ha='center',fontsize=15,fontweight='bold')
a.axvline(.18,.16,.82,color=GRID,ls='--');a.axvline(.81,.16,.82,color=GRID,ls='--')
a.text(.5,.76,'CFR · cost and freight',ha='center',fontweight='bold',fontsize=16)
arrow(a,(.18,.65),(.81,.65),TEAL,lw=4);a.text(.5,.68,'Seller pays freight',ha='center',fontsize=12,color=TEAL)
arrow(a,(.18,.52),(.81,.52),AMBER,lw=4);a.text(.5,.55,'Buyer bears cargo risk after loading',ha='center',fontsize=12,color=AMBER)
a.text(.5,.40,'CIF · cost, insurance and freight',ha='center',fontweight='bold',fontsize=16)
arrow(a,(.18,.29),(.81,.29),TEAL,lw=4);a.text(.5,.32,'Seller pays freight + obtains insurance',ha='center',fontsize=12,color=TEAL)
arrow(a,(.18,.16),(.81,.16),AMBER,lw=4);a.text(.5,.19,'Buyer bears cargo risk after loading',ha='center',fontsize=12,color=AMBER)
finish(f,'marine-incoterms','Source: ICC Incoterms 2020 · other contract terms not shown')
f=fig('Premium and voyage cost can trade off','Fictional carriage choices; no named route')
a=f.add_axes([.25,.23,.64,.47])
a.barh([0,1],[500,440],height=.48,color=[AMBER,TEAL]);a.invert_yaxis()
a.set_yticks([0,1],['A: more premium','B: more ship time']);a.set_xlim(0,650);a.set_xlabel('Incremental modeled cost (thousand USD)')
a.xaxis.grid(True,color=GRID,alpha=.55);a.set_axisbelow(True);a.tick_params(length=0)
for i,v in enumerate([500,440]):a.text(v+8,i,f'${v:,.0f}k',va='center',fontweight='bold',fontsize=16)
f.text(.25,.77,'Difference: $60,000 before other costs',fontsize=16,color=FG,fontweight='bold')
finish(f,'marine-premium','Illustrative comparison · excludes delay costs and other obligations')
