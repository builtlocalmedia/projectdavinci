"""Reproduce the original frontier vehicle teaching figures. No external artwork."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon
from matplotlib.lines import Line2D

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#0c1723'; PANEL='#172b3a'; INK='#edf6fc'; MUTED='#a5bcca'; BLUE='#65b9ed'; GREEN='#6ce1c1'; AMBER='#ffc57e'; PURPLE='#c9afff'; RED='#ff9686'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':INK,'axes.labelcolor':INK,'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':MUTED,'axes.titlecolor':INK,'font.size':14,'savefig.facecolor':BG})
def canvas(name,title,sub,foot):
    f=plt.figure(figsize=(12,7.5),dpi=110,facecolor=BG)
    f.text(.05,.952,title,size=27,weight='bold',va='top')
    f.text(.05,.879,sub,size=15,color=MUTED,va='top')
    f.text(.05,.045,foot,size=12,color=MUTED,va='bottom')
    return f
def schematic(f):
    a=f.add_axes([.05,.125,.90,.685]);a.set_xlim(0,10);a.set_ylim(0,6);a.axis('off');return a
def graph(f):
    a=f.add_axes([.12,.2,.81,.57],facecolor=BG);a.grid(color='#2a4356',alpha=.8);a.set_axisbelow(True)
    for s in ('top','right'):a.spines[s].set_visible(False)
    return a
def label(a,x,y,s,color=INK,size=16,ha='center',weight='normal'):
    a.text(x,y,s,color=color,fontsize=size,ha=ha,va='center',weight=weight,linespacing=1.3)
def panel(a,x,y,w,h,s,color=BLUE,fontsize=16):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.03,rounding_size=.16',fc=PANEL,ec=color,lw=2))
    label(a,x+w/2,y+h/2,s,color,size=fontsize,weight='bold')
def arrow(a,x1,y1,x2,y2,color=GREEN,lw=2.5,style='-|>',rad=0):
    a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=18,lw=lw,color=color,connectionstyle=f'arc3,rad={rad}'))
def line(a,x,y,col=MUTED,lw=2,ls='-'):
    a.plot(x,y,color=col,lw=lw,ls=ls)
def save(f,name):
    f.savefig(OUT/f'frontier-vehicle-{name}.png',dpi=110,facecolor=BG);plt.close(f)

f=canvas('fan-pressure','How a fan changes the vertical load','Conceptual side section, not a vehicle blueprint','Net pressure force points toward the region of lower pressure. Not to scale.')
a=schematic(f)
a.add_patch(Polygon([[1.5,2.1],[2.0,3.6],[4,4.15],[7,4.1],[8.3,3.35],[8.6,2.1]],fc=PANEL,ec=BLUE,lw=2.5))
a.add_patch(Rectangle((2.5,1.25),5,0.85,color='#27475a',alpha=.9))
label(a,5,1.7,'LOWER PRESSURE',GREEN,17,weight='bold')
for x in [2.1,7.9]:a.add_patch(Circle((x,1.68),.56,fc=BG,ec=MUTED,lw=3))
line(a,[.6,9.4],[1.1,1.1],MUTED,4);label(a,5,.57,'Road / rig surface',MUTED,13)
for x in [3.3,5,6.7]:arrow(a,x,5.38,x,4.27,AMBER,3)
label(a,5,5.65,'Ambient pressure',AMBER,16,weight='bold')
for x in [2.75,7.25]:line(a,[x,x],[2.05,1.22],GREEN,3)
arrow(a,.75,1.46,2.7,1.46,BLUE);arrow(a,9.25,1.46,7.3,1.46,BLUE)
label(a,1.05,2.8,'Leakage',BLUE,13);label(a,9.1,2.8,'Leakage',BLUE,13)
panel(a,4.2,2.45,1.6,.7,'Fan',GREEN,15);arrow(a,5,2,5,2.42,GREEN);arrow(a,5.8,2.8,8.9,4.1,GREEN)
label(a,8.8,4.6,'Exhaust flow',GREEN,13)
save(f,'fan-pressure')

f=canvas('fan-speed','Static suction changes the speed relationship','Illustrative force components at constant density and geometry','Normalized force; fan curve assumed constant only for comparison. Not measured performance.')
a=graph(f);v=np.linspace(0,100,201);a.plot(v,(v/100)**2,color=BLUE,lw=4,label='Passive aerodynamic force');a.plot(v,np.full_like(v,.55),color=GREEN,lw=4,label='Maintained fan-related force');a.set(xlabel='Speed (normalized units)',ylabel='Force (normalized units)',ylim=(0,1.08),xlim=(0,100));a.legend(loc='upper left',facecolor=PANEL,labelcolor=INK,fontsize=14);save(f,'fan-speed')

f=canvas('fan-history','Same physical principle, different evidence','Selected historical stages, not a maturity score','Sources: Formula 1 historical account; McMurtry April 2025 and 2026 company reports.')
a=schematic(f)
for x,d,h,txt,col in [(0.1,'1978','Competition','Brabham BT46B\nwins Swedish GP\nthen withdrawn',BLUE),(3.53,'APR 2025','Proof of concept','Spéirling held\nagainst inverted\nprepared rig',GREEN),(6.96,'2026','Product report','McMurtry reports\nlimited-production\nPURE underway',AMBER)]:
    panel(a,x,1.35,2.94,3.65,'',col);label(a,x+1.47,4.44,d,col,17,weight='bold');label(a,x+1.47,3.63,h,INK,16,weight='bold');label(a,x+1.47,2.55,txt,INK,14)
arrow(a,3.06,3.2,3.5,3.2,MUTED);arrow(a,6.49,3.2,6.93,3.2,MUTED);save(f,'fan-history')

f=canvas('fan-power','Leakage consumes energy even at rest','Fictional fixed pressure difference: 3 kPa, assumed efficiency: 60%','Flow power = pressure difference × flow. Electrical input = useful power / efficiency.')
a=graph(f);x=np.arange(2);a.bar(x-.17,[3,6],.32,color=BLUE,label='Useful flow power');a.bar(x+.17,[5,10],.32,color=AMBER,label='Electrical demand')
for xpos,val in [(x[0]-.17,3),(x[0]+.17,5),(x[1]-.17,6),(x[1]+.17,10)]:a.text(xpos,val+.22,f'{val} kW',ha='center',fontsize=15)
a.set_xticks(x,['1 m³/s','2 m³/s']);a.set(xlabel='Leak flow',ylabel='Power (kW)',ylim=(0,12));a.legend(loc='upper left',facecolor=PANEL,labelcolor=INK,fontsize=14);save(f,'fan-power')

f=canvas('susp-quarter','A suspension is two coupled moving masses','Single-corner model, simplified mechanical connections','The active force acts between the masses; tire stiffness couples the wheel and road.')
a=schematic(f);panel(a,2.1,4.6,5.8,.87,'Sprung mass: body / occupants',BLUE,16);panel(a,2.1,1.55,5.8,.75,'Unsprung mass: wheel assembly',BLUE,16)
for xc,nm,c in [(3,'Spring',AMBER),(5,'Damper',MUTED),(7,'Linear actuator',GREEN)]:
    line(a,[xc,xc],[4.6,4.2],c);line(a,[xc,xc],[2.3,2.75],c)
    if nm=='Spring':
        yy=np.linspace(2.75,4.2,10);xx=np.array([0,.24,-.24,.24,-.24,.24,-.24,.24,-.24,0])+xc;line(a,xx,yy,c,3)
    elif nm=='Damper':
        a.add_patch(Rectangle((xc-.25,2.9),.5,1.05,fill=False,ec=c,lw=2.5));line(a,[xc,xc],[3.4,4.2],c,3);line(a,[xc-.19,xc+.19],[3.4,3.4],c,3)
    else:
        panel(a,xc-.3,2.89,.6,1.08,'',c);arrow(a,xc,3.0,xc,3.85,c,2,style='<|-|>')
    label(a,xc,4.36,nm,c,12)
line(a,[5,5],[1.55,1.23],MUTED);line(a,[5,4.8,5.2,4.8,5.2,5],[1.23,1.1,.95,.8,.65,.53],AMBER,3);line(a,[1.6,8.4],[.47,.47],MUTED,4);label(a,6.25,1.0,'Tire stiffness',AMBER,13);label(a,5,.16,'Road',MUTED,12);save(f,'susp-quarter')

f=canvas('susp-feedback','Force becomes a closed-loop variable','Conceptual active suspension information and energy paths','The controller observes the result and updates the force request; not a wiring schematic.')
a=schematic(f)
panel(a,.15,3.6,2.6,1.36,'Motion\nsensors',BLUE)
panel(a,3.2,3.6,3.05,1.36,'Control logic\nforce request',PURPLE)
panel(a,7,3.6,2.8,1.36,'Power electronics\ncurrent control',AMBER,14)
panel(a,7,1.1,2.8,1.36,'Linear motor\nforce',GREEN)
panel(a,.15,1.1,2.6,1.36,'Body + wheel\nresponse',BLUE)
arrow(a,2.75,4.28,3.2,4.28,BLUE);arrow(a,6.25,4.28,7,4.28,PURPLE);arrow(a,8.4,3.6,8.4,2.46,AMBER);arrow(a,7,1.78,2.75,1.78,GREEN);arrow(a,1.45,2.46,1.45,3.6,BLUE);label(a,4.73,2.22,'Mechanical path',GREEN,13)
save(f,'susp-feedback')

f=canvas('susp-quadrants','Mechanical work can reverse direction','Sign convention: positive force and velocity both extend the actuator','Power = signed force × signed relative velocity. Negative power does not guarantee recovery.')
a=graph(f);a.set(xlim=(-1,1),ylim=(-1,1),xlabel='Relative velocity (signed)',ylabel='Actuator force (signed)');a.set_xticks([-.75,0,.75],['−','0','+']);a.set_yticks([-.75,0,.75],['−','0','+']);a.axvline(0,color=MUTED);a.axhline(0,color=MUTED);a.fill_between([0,1],0,1,color=AMBER,alpha=.18);a.fill_between([-1,0],-1,0,color=AMBER,alpha=.18);a.fill_between([0,1],-1,0,color=GREEN,alpha=.18);a.fill_between([-1,0],0,1,color=GREEN,alpha=.18)
for xx,yy,ss,cc in [(0.5,.5,'Assists\nP > 0',AMBER),(-.5,-.5,'Assists\nP > 0',AMBER),(-.5,.5,'Absorbs\nP < 0',GREEN),(.5,-.5,'Absorbs\nP < 0',GREEN)]:label(a,xx,yy,ss,cc,17,weight='bold')
save(f,'susp-quadrants')

f=canvas('susp-energy','Recovery reduces, not eliminates, net draw','One fictional event: 100 J delivered mechanically; 60 J absorbed mechanically','Assumed 80% output efficiency and 60% recovery efficiency; excludes auxiliary electrical use.')
a=graph(f);a.bar([0,1,2],[125,36,89],color=[AMBER,GREEN,BLUE],width=.56)
for i,v in enumerate([125,36,89]):a.text(i,v+3,f'{v} J',ha='center',fontsize=17)
a.set_xticks([0,1,2],['Electrical draw','Recovered','Net draw']);a.set(ylabel='Energy (J)',ylim=(0,145));save(f,'susp-energy')

f=canvas('wheel-layouts','Independent drive is not necessarily in-wheel','Simplified top views of three electric drive architectures','Dashed blue: electrical distribution; solid amber: mechanical power links. M = motor; D = differential.')
a=schematic(f)
for j,(title,col) in enumerate([('Central motor',BLUE),('Near-wheel motors',GREEN),('Hub motors',PURPLE)]):
    x=.12+j*3.33
    a.add_patch(FancyBboxPatch((x,.52),3.1,4.88,boxstyle='round,pad=.03,rounding_size=.15',fc=PANEL,ec=col,lw=2))
    label(a,x+1.55,5.08,title,col,14,weight='bold')
    for dx in [.42,2.68]:
        for y in [1.3,3.75]:a.add_patch(Rectangle((x+dx-.18,y-.28),.36,.56,fc=BG,ec=INK,lw=2))
    panel(a,x+.89,2.63,1.32,.55,'Battery',BLUE,12)
    if j==0:
        panel(a,x+1.15,1.87,.8,.48,'M',GREEN,11);panel(a,x+1.15,1.05,.8,.5,'D',AMBER,11);line(a,[x+1.55,x+1.55],[2.63,2.35],BLUE,2,'--');line(a,[x+1.55,x+1.55],[1.87,1.55],AMBER,2);line(a,[x+.61,x+1.15],[1.3,1.3],AMBER,3);line(a,[x+1.95,x+2.49],[1.3,1.3],AMBER,3)
    else:
        for dx in ([.93,2.17] if j==1 else [.42,2.68]):
            for y in [1.3,3.75]:
                panel(a,x+dx-.23,y-.21,.46,.42,'M',GREEN,10);line(a,[x+1.55,x+dx],[3.18 if y>2.9 else 2.63,y],BLUE,1.4,'--')
                if j==1:line(a,[x+dx+(.23 if dx>1.5 else -.23),x+(2.49 if dx>1.5 else .61)],[y,y],AMBER,2.5)
save(f,'wheel-layouts')

f=canvas('wheel-gearing','Gearing trades speed for torque','Fictional 5:1 ideal reduction at one steady operating point','Illustrative only: neglects mechanical losses and inertia. Power = torque × angular velocity.')
a=schematic(f)
panel(a,.25,1.68,3.15,3.3,'',BLUE);label(a,1.825,4.48,'Motor shaft',BLUE,19,weight='bold');label(a,1.825,3.58,'150 N·m',INK,23,weight='bold');label(a,1.825,2.88,'400 rad/s',INK,19);label(a,1.825,2.15,'60 kW',GREEN,22,weight='bold')
panel(a,6.6,1.68,3.15,3.3,'',AMBER);label(a,8.175,4.48,'Wheel shaft',AMBER,19,weight='bold');label(a,8.175,3.58,'750 N·m',INK,23,weight='bold');label(a,8.175,2.88,'80 rad/s',INK,19);label(a,8.175,2.15,'60 kW',GREEN,22,weight='bold')
arrow(a,3.4,3.35,6.6,3.35,GREEN,4);label(a,5,4,'5:1 reduction',GREEN,17,weight='bold');label(a,5,.85,'Torque ×5, speed ÷5',MUTED,17)
save(f,'wheel-gearing')

f=canvas('wheel-frequency','Unsprung mass shifts a dynamic frequency','Hypothetical tire-only oscillator at 200,000 N/m fixed stiffness','Natural frequency = √(stiffness/mass)/(2π). Suspension and damping omitted; not real vehicle data.')
a=graph(f);m=np.linspace(25,85,200);a.plot(m,np.sqrt(200000/m)/(2*np.pi),color=BLUE,lw=4);a.scatter([40,60],[np.sqrt(5000)/(2*np.pi),np.sqrt(200000/60)/(2*np.pi)],s=100,color=AMBER,zorder=4);a.annotate('40 kg → 11.25 Hz',(40,np.sqrt(5000)/(2*np.pi)),xytext=(45,13.2),arrowprops=dict(arrowstyle='->',color=AMBER),color=INK,fontsize=14);a.annotate('60 kg → 9.19 Hz',(60,np.sqrt(200000/60)/(2*np.pi)),xytext=(43,7.5),arrowprops=dict(arrowstyle='->',color=AMBER),color=INK,fontsize=14);a.set(xlabel='Illustrative wheel-side mass (kg)',ylabel='Natural frequency (Hz)',xlim=(25,85),ylim=(6,15));save(f,'wheel-frequency')

f=canvas('wheel-boundary','The hub motor changes the system boundary','Conceptual cross-section and interfaces, not a hardware plan','Mechanical output, electric supply and heat rejection must all cross a wheel-side boundary.')
a=schematic(f)
a.add_patch(Circle((5,3),2.3,fc=PANEL,ec=MUTED,lw=4));a.add_patch(Circle((5,3),1.7,fc=BG,ec=BLUE,lw=2.5));a.add_patch(Circle((5,3),1.14,fc=PANEL,ec=GREEN,lw=3));label(a,5,3.15,'Motor',GREEN,19,weight='bold');label(a,5,2.64,'Wheel-side',MUTED,12)
panel(a,.15,4.38,2.55,.85,'Electric feed',BLUE,14);arrow(a,2.7,4.8,3.65,4.16,BLUE,3)
arrow(a,6.1,3.05,9.48,3.05,AMBER,3);label(a,8.42,3.55,'Wheel torque',AMBER,14)
arrow(a,6.35,4.38,8.85,5.15,RED,3);label(a,8.5,5.55,'Heat out',RED,14)
arrow(a,1.25,1.0,3.18,1.4,MUTED,3);label(a,1.45,.62,'Road exposure',MUTED,13)
save(f,'wheel-boundary')

f=canvas('vector-yaw','Same forward force, different yaw moment','Illustrative top views, forward is upward on the page','Track width 1.6 m. Additional yaw moment = 0.8 m × side-force difference; ignores other forces.')
a=schematic(f)
for j,(name,forces,caption,col) in enumerate([('Equal force',[1000,1000],'Yaw contribution: 0 N·m',BLUE),('Unequal force',[800,1200],'Yaw contribution: 320 N·m left',GREEN)]):
    x=2.4+j*5.2
    a.add_patch(FancyBboxPatch((x-1.3,1.4),2.6,3.0,boxstyle='round,pad=.02,rounding_size=.3',fc=PANEL,ec=col,lw=2))
    label(a,x,5.46,name,col,18,weight='bold');label(a,x,.54,caption,col,13,weight='bold')
    for side,force in zip([-1,1],forces):
        xx=x+side*1.0;a.add_patch(Rectangle((xx-.19,1.52),.38,.67,fc=BG,ec=INK,lw=2));a.add_patch(Rectangle((xx-.19,3.59),.38,.67,fc=BG,ec=INK,lw=2));arrow(a,xx,2.1,xx,2.1+force/750,AMBER,4);label(a,xx,4.65,f'{force:,} N',AMBER,13)
    if j:arrow(a,x+.65,2.4,x-.65,3.4,GREEN,3,rad=.45)
    else:label(a,x,2.92,'No net\nforce moment',MUTED,10)
save(f,'vector-yaw')

f=canvas('vector-circle','One tire has a combined force budget','Idealized circular limit of 2,000 N; real tires vary with conditions','At lateral force 1,600 N, ideal remaining longitudinal capacity is 1,200 N. Not measured grip.')
a=graph(f);a.set_aspect('equal');t=np.linspace(0,2*np.pi,400);a.plot(2000*np.cos(t),2000*np.sin(t),color=BLUE,lw=3);a.fill(2000*np.cos(t),2000*np.sin(t),color=BLUE,alpha=.09);a.axhline(0,color=MUTED);a.axvline(0,color=MUTED);a.plot([0,1200,1200],[1600,1600,0],ls='--',lw=2.5,color=GREEN);a.scatter([1200],[1600],s=105,color=AMBER,zorder=3);a.text(1270,1680,'1,200 N, 1,600 N',color=AMBER,fontsize=13);a.set(xlim=(-2300,2700),ylim=(-2200,2200),xlabel='Longitudinal force (N)',ylabel='Lateral force (N)');save(f,'vector-circle')

f=canvas('vector-feedback','Independent motors need coordinated control','High-level vehicle architecture; signal requests are not force measurements','Motor torque, battery power, tire grip and fail-safe constraints limit allocation.')
a=schematic(f)
panel(a,.12,4.08,2.2,1.2,'Sensors +\nestimation',BLUE,15);panel(a,2.73,4.08,2.65,1.2,'Motion\ncontroller',PURPLE,15);panel(a,5.78,4.08,2.6,1.2,'Constrained\nallocation',AMBER,15)
arrow(a,2.32,4.68,2.73,4.68,BLUE);arrow(a,5.38,4.68,5.78,4.68,PURPLE)
for i,txt in enumerate(['Front L','Front R','Rear L','Rear R']):
    xx=.15+i*2.45;panel(a,xx,2.05,2.2,.88,txt+' motor',GREEN,13);arrow(a,7.08,4.08,xx+1.1,2.93,AMBER,1.8)
panel(a,2.9,.35,4.2,.8,'Vehicle / tire response',BLUE,15)
for i in range(4):arrow(a,.15+i*2.45+1.1,2.05,4.98,1.15,GREEN,1.6)
arrow(a,2.9,.75,.12,4.4,BLUE,2.3,rad=-.25)
save(f,'vector-feedback')

f=canvas('vector-bound','Torque requests face hard physical bounds','Fictional four-contact feasibility example; no yaw objective included','Total possible force = 3,700 N; requested 4,000 N exceeds the illustrative bound by 300 N.')
a=graph(f)
vals=[1000,1000,1000,700]
bottom=0
for v,col,nm in zip(vals,[BLUE,GREEN,AMBER,PURPLE],['Contact A','Contact B','Contact C','Contact D']):
    a.bar(0,v,bottom=bottom,width=.55,color=col);a.text(0,bottom+v/2,f'{nm}: {v:,} N',ha='center',va='center',color=BG,fontsize=14,weight='bold');bottom+=v
a.bar(1,4000,width=.55,color=PANEL,edgecolor=AMBER,linewidth=2);a.text(1,2050,'4,000 N',color=AMBER,ha='center',fontsize=18,weight='bold')
a.text(0,3790,'3,700 N',ha='center',color=INK,fontsize=15);a.set_xticks([0,1],['Available total','Requested total']);a.set(ylabel='Force (N)',ylim=(0,4400));save(f,'vector-bound')

f=canvas('maglev-ems','Attractive suspension needs active gap control','Conceptual cross section; not rail geometry to scale','Electromagnets on the vehicle attract the guideway upward; the gap is measured and controlled.')
a=schematic(f)
a.add_patch(Rectangle((1.1,4.12),7.75,.7,fc='#4a6071',ec=INK,lw=2));label(a,4.98,4.47,'Ferromagnetic guideway',INK,19,weight='bold')
panel(a,2.03,2.42,5.89,1.06,'Vehicle electromagnets',BLUE,18)
arrow(a,3.2,3.48,3.2,4.12,GREEN,3);arrow(a,6.8,3.48,6.8,4.12,GREEN,3);label(a,4.99,3.81,'Upward attraction',GREEN,14)
line(a,[2.45,1.74,1.74],[2.42,1.17,.77],BLUE,3);line(a,[7.5,8.21,8.21],[2.42,1.17,.77],BLUE,3)
panel(a,2.03,.73,5.89,1.0,'Vehicle structure',BLUE,18);arrow(a,5,.72,5,.12,AMBER,4);label(a,6.25,.34,'Weight',AMBER,14)
arrow(a,9.1,3.48,9.1,4.12,PURPLE,2,style='<|-|>');label(a,9.37,3.81,'Gap',PURPLE,13)
label(a,1.22,3.78,'Sensor /\nfeedback',PURPLE,12)
save(f,'maglev-ems')

f=canvas('maglev-eds','Separate propulsion, levitation and guidance','Simplified superconducting maglev concept: cross section and longitudinal motion','Coils on guideway interact with onboard superconducting magnets. Not a physical blueprint.')
a=schematic(f)
a.add_patch(FancyBboxPatch((2.8,2.05),4.4,2.78,boxstyle='round,pad=.02,rounding_size=.45',fc=PANEL,ec=BLUE,lw=2.5))
label(a,5,4.23,'Vehicle',BLUE,21,weight='bold')
panel(a,3.0,2.45,1.0,.8,'Magnet',GREEN,11);panel(a,6,2.45,1.0,.8,'Magnet',GREEN,11)
for x in [1.15,8.05]:
    a.add_patch(Rectangle((x,1.66),.8,3.55,fc='#364958',ec=MUTED,lw=2))
    for y in [2.12,3.0,3.88]:a.add_patch(Rectangle((x+.13,y),.54,.55,fill=False,ec=AMBER,lw=2))
label(a,.66,5.45,'Guideway',MUTED,12);label(a,9.3,5.45,'Guideway',MUTED,12)
arrow(a,1.95,3.05,2.8,3.05,AMBER,3);arrow(a,8.05,3.05,7.2,3.05,AMBER,3);label(a,5,3.5,'Centering forces',AMBER,14)
for x in [3.4,6.6]:arrow(a,x,1.3,x,2.05,GREEN,3)
label(a,5,1.2,'Lift',GREEN,15,weight='bold');label(a,5,.52,'Separate powered coils provide forward thrust',PURPLE,15)
save(f,'maglev-eds')

f=canvas('maglev-drag','Speed multiplies aerodynamic demand','Same hypothetical train, still air, constant density and drag coefficient','Normalize at 300 km/h. Drag ∝ speed²; drag power ∝ speed³. Not total energy use.')
a=graph(f);x=np.arange(2);a.bar(x-.18,[1,2.25],.34,color=BLUE,label='Drag force');a.bar(x+.18,[1,3.375],.34,color=AMBER,label='Drag power')
for xx,v,txt in [(-.18,1,'1×'),(.18,1,'1×'),(.82,2.25,'2.25×'),(1.18,3.375,'3.375×')]:a.text(xx,v+.10,txt,ha='center',fontsize=15)
a.set_xticks(x,['300 km/h','450 km/h']);a.set(ylabel='Multiple of baseline',ylim=(0,4.1));a.legend(loc='upper left',facecolor=PANEL,labelcolor=INK,fontsize=14);save(f,'maglev-drag')

f=canvas('maglev-speeds','Speed claims belong to different service metrics','Reported operating data, demonstrated test milestone and planned target','Linimo operator distance/time and maximum; JR Central integrated report 2025. Not efficiency rankings.')
a=f.add_axes([.30,.20,.62,.57],facecolor=BG);a.set_axisbelow(True);a.grid(axis='x',color='#2a4356')
for s in ('top','right','left'):a.spines[s].set_visible(False)
names=['Linimo route average','Linimo maximum','Chuo planned operation','JR Central 2015 test']
vs=[31.4,100,500,603];cols=[GREEN,BLUE,PURPLE,AMBER]
for i,(v,col) in enumerate(zip(vs,cols)):
    a.barh(i,v,color=col,height=.62);a.text(v+12,i,f'{v:g}',color=INK,va='center',fontsize=16)
a.set_yticks(range(4),names,fontsize=13);a.invert_yaxis();a.set(xlabel='Speed (km/h)',xlim=(0,690));save(f,'maglev-speeds')

f=canvas('evtol-disk','Larger effective disk lowers ideal hover power','Equal total thrust and air density; two hypothetical disk areas','Momentum-theory limit: ideal induced power ∝ 1/√area. Actual rotor losses omitted.')
a=schematic(f)
for x,w,desc,pow,col in [(2.3,2.2,'Baseline area','100%',BLUE),(7.7,3.1,'Double area','70.7%',GREEN)]:
    label(a,x,5.46,desc,col,19,weight='bold')
    a.add_patch(Rectangle((x-w/2,3.49),w,.28,fc=col,ec=INK))
    arrow(a,x,4.05,x,4.8,AMBER,3);label(a,x,4.99,'Equal thrust',AMBER,13)
    if x<5:
        for xx in np.linspace(x-w*.32,x+w*.32,3):arrow(a,xx,3.43,xx,1.54,col,3)
    else:
        for xx in np.linspace(x-w*.4,x+w*.4,5):arrow(a,xx,3.43,xx,2.05,col,2.5)
    label(a,x,1.05,pow,col,25,weight='bold');label(a,x,.58,'Ideal induced power',MUTED,13)
save(f,'evtol-disk')

f=canvas('evtol-architectures','Three ways to combine vertical and forward flight','Conceptual side views of eVTOL families; not actual designs','Vertical green arrows = rotor lift; amber = forward thrust. Wing lift appears with sufficient speed.')
a=schematic(f)
for j,(title,des) in enumerate([('Multirotor','Vertical thrust supports\nwingless aircraft'),('Lift + cruise','Separate vertical and\nforward propulsors'),('Tilting propulsor','Propulsor orientation\nchanges across modes')]):
    x=.05+j*3.35
    panel(a,x,.65,3.18,4.7,'',BLUE)
    label(a,x+1.59,4.95,title,BLUE,16,weight='bold')
    a.add_patch(FancyBboxPatch((x+.58,2.35),2.02,.62,boxstyle='round,pad=.04,rounding_size=.25',fc='#42617a',ec=INK,lw=2))
    if j>0:line(a,[x+.47,x+2.73],[2.97,2.97],MUTED,5)
    if j<2:
        for xx in [x+.8,x+2.38]:
            line(a,[xx-.45,xx+.45],[3.46,3.46],GREEN,4);arrow(a,xx,3.48,xx,4.3,GREEN,3)
    else:
        for xx in [x+.85,x+2.35]:
            line(a,[xx-.24,xx+.24],[3.15,3.8],GREEN,4);arrow(a,xx,3.59,xx+.48,4.36,GREEN,3)
    if j==1:arrow(a,x+2.35,2.66,x+3,2.66,AMBER,3)
    label(a,x+1.59,1.48,des,MUTED,13)
save(f,'evtol-architectures')

f=canvas('evtol-ledger','A mission budget includes unspent energy','Fictional unitless bookkeeping; NOT an aircraft or flight plan','Scheduled stages use 60 units; assumed unspent allocation adds 20 to the 80-unit budget.')
a=schematic(f);x=.43
for v,c,s in [(12,BLUE,'Initial\n12'),(38,AMBER,'Travel\n38'),(10,PURPLE,'Final\n10'),(20,GREEN,'Unspent\n20')]:
    w=v/80*9.14;a.add_patch(Rectangle((x,2.65),w,1.6,fc=c,ec=BG,lw=2));label(a,x+w/2,3.45,s,BG,15,weight='bold');x+=w
line(a,[.43,.43+9.14*60/80],[2.3,2.3],MUTED,2);label(a,.43+9.14*30/80,1.94,'60 units scheduled',MUTED,16)
line(a,[.43,.43+9.14],[1.22,1.22],INK,2);label(a,5,.85,'80 units total assumed',INK,18,weight='bold');save(f,'evtol-ledger')

f=canvas('evtol-evidence','One demonstration is not the entire service','Distinct evidence gates for a frontier aviation program','Approvals depend on design, jurisdiction and intended operation; not a fixed regulatory timeline.')
a=schematic(f)
for i,(title,desc,col) in enumerate([('Testing','Component /\nflight evidence',BLUE),('Aircraft','Applicable design,\nproduction and\nairworthiness\napprovals',PURPLE),('Operator','Operational\nreadiness and\napproval',AMBER),('Service','Repeatable\ntransport with\npassengers',GREEN)]):
    x=.04+i*2.5;panel(a,x,1.6,2.25,3.5,'',col);label(a,x+1.125,4.55,title,col,17,weight='bold');label(a,x+1.125,3.19,desc,INK,13)
    if i<3:arrow(a,x+2.25,3.32,x+2.49,3.32,MUTED,2)
label(a,5,.92,'Each answers a different question.',MUTED,17);save(f,'evtol-evidence')
