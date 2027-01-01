"""Reproducible original PDV teaching figures (no external assets)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Polygon, Arc
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"shared-assets"
BG="#132432"; FG="#eff6fa"; MUT="#b9cbd6"; TEAL="#55d1c3"; GOLD="#ffd27e"; BLUE="#80bcef"; RED="#e69b9d"; GRID="#34536a"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":FG,"axes.labelcolor":MUT,"xtick.color":FG,"ytick.color":FG,"axes.edgecolor":GRID})
def frame(title,subtitle,foot):
    f=plt.figure(figsize=(12,7.5),dpi=110,facecolor=BG)
    f.text(.055,.93,title,fontsize=24,weight="bold",va="center")
    f.text(.055,.855,subtitle,fontsize=13.5,color=MUT,va="center")
    f.text(.055,.055,foot,fontsize=11,color=MUT)
    return f
def axes(f):
    a=f.add_axes([.05,.17,.9,.60]); a.set(xlim=(0,10),ylim=(0,6));a.axis("off");return a
def arrow(a,x1,y1,x2,y2,color=TEAL):
    a.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops={"arrowstyle":"-|>","color":color,"lw":2.7,"mutation_scale":18})
def box(a,x,y,w,h,heading,body,co=TEAL):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.06",facecolor="#203b4b",edgecolor=co,linewidth=2))
    a.text(x+w/2,y+h*.72,heading,fontsize=15,color=co,ha="center",va="center",weight="bold")
    a.text(x+w/2,y+h*.35,body,fontsize=13,ha="center",va="center",linespacing=1.25)
def save(f,name):
    f.savefig(OUT/f"frontier-prop-{name}.png",dpi=110,facecolor=BG);plt.close(f)
def bars(name,t,sub,foot,labels,vals,unit,lim=None):
    f=frame(t,sub,foot);a=f.add_axes([.29,.20,.63,.55],facecolor=BG)
    y=np.arange(len(vals));a.barh(y,vals,color=[TEAL,BLUE,GOLD,RED][:len(vals)],height=.55)
    a.set_yticks(y,labels,fontsize=14);a.invert_yaxis();a.set_axisbelow(True);a.grid(axis="x",color=GRID)
    lim=lim or max(vals)*1.26;a.set_xlim(0,lim);a.set_xlabel(unit,fontsize=14,labelpad=10)
    a.tick_params(length=0,pad=8,labelsize=13)
    for s in a.spines.values():s.set_visible(False)
    for i,v in enumerate(vals):a.text(v+lim*.018,i,f"{v:g}",va="center",fontsize=17,weight="bold")
    save(f,name)
f=frame("Thrust without combustion","Stored energy and reaction momentum are separate from electrical control.","Conceptual energy and momentum path, not a hardware layout.")
a=axes(f)
box(a,.05,2.1,2.6,2.4,"Stored gas","Previous work\ncompresses gas")
box(a,3.65,2.1,2.6,2.4,"Controlled release","Gas expands and\nleaves vehicle",BLUE)
box(a,7.25,2.1,2.6,2.4,"Directed jet","Exhaust carries\nmomentum",GOLD)
arrow(a,2.7,3.3,3.55,3.3);arrow(a,6.3,3.3,7.15,3.3)
arrow(a,4.95,5.75,4.95,4.65,RED);a.text(4.95,5.88,"Electronic command",ha="center",color=RED,fontsize=14)
arrow(a,6.1,.8,3.8,.8,GOLD);a.text(4.95,.25,"Opposite vehicle reaction",ha="center",fontsize=15,color=GOLD)
save(f,"cold-path")
f=frame("Equal impulse, different force histories","Fictional force–time pulses; area beneath each pulse is impulse.","F × duration: 0.1 N × 10 s = 0.5 N × 2 s = 1 N·s.")
a=f.add_axes([.11,.19,.81,.57],facecolor=BG)
a.fill_between([0,10],[.1,.1],step="post",color=TEAL,alpha=.40);a.plot([0,0,10,10],[0,.1,.1,0],color=TEAL,lw=3,label="0.1 N for 10 s")
a.fill_between([0,2],[.5,.5],step="post",color=GOLD,alpha=.25);a.plot([0,0,2,2],[0,.5,.5,0],color=GOLD,lw=3,label="0.5 N for 2 s")
a.set(xlim=(0,11),ylim=(0,.62),xlabel="Time (s)",ylabel="Force (N)");a.grid(color=GRID,alpha=.65);a.legend(loc="upper right",facecolor=BG,labelcolor=FG,fontsize=13);a.tick_params(labelsize=13)
save(f,"cold-impulse")
f=frame("The same force can change two kinds of motion","An offset force adds a turning moment about the center of mass.","Rigid-body classroom diagram; no vehicle propulsion configuration implied.")
a=axes(f)
for j,offset in enumerate([0,1.0]):
    x=1+j*5
    a.add_patch(FancyBboxPatch((x,2.0),2.9,2.3,boxstyle="round,pad=.05",facecolor="#203b4b",edgecolor=BLUE,linewidth=2))
    a.plot(x+1.45,3.15,"o",color=FG,ms=9)
    a.text(x+1.45,2.55,"Center of mass",ha="center",fontsize=12)
    y=3.15+offset
    arrow(a,x-.55,y,x+1.0,y,TEAL)
    a.text(x+.2,y+.35,"Force",color=TEAL,fontsize=14,ha="center")
    if j:
        a.add_patch(FancyArrowPatch((x+2.45,4.65),(x+3.25,2.8),connectionstyle="arc3,rad=-.60",arrowstyle="-|>",color=GOLD,lw=3,mutation_scale=18))
    a.text(x+1.45,1.15,["Translation","Translation + rotation"][j],ha="center",fontsize=17,weight="bold")
save(f,"cold-motion")
f=frame("Contact force vanishes when contact is lost","Fictional vertical force balances on a 100 N object.","Steady supported states at left; free-flight example neglects other forces.")
a=axes(f)
for j,(head,support,extra) in enumerate([("Resting",100,0),("Downforce",120,20),("Airborne",0,0)]):
    x=1.5+3.5*j
    a.text(x,5.65,head,ha="center",fontsize=17,weight="bold")
    a.add_patch(FancyBboxPatch((x-.8,2.65),1.6,.85,boxstyle="round,pad=.03",facecolor="#203b4b",edgecolor=BLUE,linewidth=2))
    # weight arrow and label
    arrow(a,x,2.6,x,1.35,GOLD);a.text(x+.18,1.8,"100 N\nweight",fontsize=12,color=GOLD,va="center")
    if support:
        a.plot([x-1.1,x+1.1],[2.55,2.55],color=MUT,lw=3)
        arrow(a,x,3.55,x,4.9,TEAL);a.text(x+.15,4.2,f"{support} N\nsupport",color=TEAL,fontsize=12,va="center")
    if extra:
        arrow(a,x-.7,4.8,x-.7,3.6,RED);a.text(x-.93,4.35,"20 N",color=RED,fontsize=12,ha="right")
    if not support:a.text(x,4.3,"No road support",ha="center",fontsize=13,color=MUT)
    a.text(x,.55,["Net vertical: 0","Net vertical: 0","Net: 100 N downward"][j],ha="center",fontsize=13)
save(f,"cold-contact")
f=frame("Flame propagation versus detonation","Two conceptual moving disturbances; not measured speeds or dimensions.","Disturbance speed is relative to the fresh, unreacted gas.")
a=axes(f)
for j,(name,co,desc) in enumerate([("Deflagration",TEAL,"Subsonic flame front"),("Detonation",GOLD,"Supersonic shock + reaction")]):
    y=3.9-j*2.65
    a.text(.2,y+.88,name,weight="bold",fontsize=17,color=co,va="center")
    a.add_patch(FancyBboxPatch((3.1,y+.12),6.4,1.4,boxstyle="round,pad=.03",edgecolor=BLUE,facecolor="#233b4b",linewidth=1.5))
    a.add_patch(Polygon([[3.13,y+.15],[5.9,y+.15],[5.9,y+1.49],[3.13,y+1.49]],closed=True,color=co,alpha=.22))
    xx=5.8
    a.plot([xx,xx],[y+.15,y+1.49],color=co,lw=4)
    if j:a.plot([xx+.24,xx+.24],[y+.15,y+1.49],color=RED,lw=3)
    a.text(4.4,y+.82,"Products",fontsize=13,ha="center")
    a.text(8.0,y+.82,"Fresh gas",fontsize=13,ha="center")
    arrow(a,xx+.5,y+1.82,xx+2.0,y+1.82,co)
    a.text(6.8,y-.28,desc,fontsize=13,ha="center",color=co)
save(f,"rd-wave")
f=frame("The disturbance rotates, not the hardware","Conceptual annulus viewed from the end; axial discharge is out of this plane.","Only qualitative flow directions are shown; no dimensions or operating conditions.")
a=f.add_axes([.10,.14,.46,.65],facecolor=BG);a.set_xlim(-2,2);a.set_ylim(-2,2);a.set_aspect("equal");a.axis("off")
a.add_patch(Circle((0,0),1.55,facecolor="#294958",edgecolor=BLUE,lw=2.5))
a.add_patch(Circle((0,0),.77,facecolor=BG,edgecolor=BLUE,lw=2.5))
th=np.deg2rad(45);a.plot([.78*np.cos(th),1.55*np.cos(th)],[.78*np.sin(th),1.55*np.sin(th)],color=GOLD,lw=7)
a.add_patch(FancyArrowPatch((.85*np.cos(th),.85*np.sin(th)),(-.3,1.23),connectionstyle="arc3,rad=.30",arrowstyle="-|>",lw=3.5,color=GOLD,mutation_scale=20))
a.text(0,0,"⊙\nAxial exhaust\n(out of page)",ha="center",va="center",fontsize=13,color=TEAL)
f.text(.60,.62,"Wave front",fontsize=18,weight="bold",color=GOLD)
f.text(.60,.52,"Moves around the annulus",fontsize=14,color=MUT)
f.text(.60,.39,"Stationary walls",fontsize=18,weight="bold",color=BLUE)
f.text(.60,.29,"Gas reaction propagates;\nno mechanical rotor required.",fontsize=14,color=MUT)
save(f,"rd-ring")
f=frame("Ground tests: longer sustained operation","NASA-reported milestones from different test campaigns.","Sources: NASA Marshall (2023) and NASA InRoDES timeline (December 2025).")
a=axes(f)
for i,(year,force,duration) in enumerate([("2022",">4,000 lbf","Nearly 1 minute"),("2023",">5,800 lbf","251 seconds"),("Dec. 2025","Not specified here",">340 seconds")]):
    x=.2+i*3.4
    box(a,x,2,2.8,2.8,year,force+"\n"+duration,[TEAL,BLUE,GOLD][i])
    if i<2:arrow(a,x+2.86,3.4,x+3.32,3.4,MUT)
a.text(5,.8,"Not a matched efficiency comparison or a flight qualification.",ha="center",fontsize=15,color=MUT)
save(f,"rd-tests")
bars("rd-fraction","Small impulse-efficiency gains affect mass","Hypothetical 1,000 m/s ideal velocity change; no losses.","Rocket equation, g₀ = 9.80665 m/s². Illustrative inputs, not RDRE test data.",["300 s specific impulse","330 s specific impulse"],[28.8,26.6],"Initial mass consumed as propellant (%)",40)
f=frame("Fixed nozzle, three pressure environments","Qualitative sketches of plume adjustment downstream of an exit.","Cross sections are illustrative, with no dimensions or operating pressure values.")
a=axes(f)
for j,(name,co,diff) in enumerate([("Overexpanded",GOLD,-.55),("Matched",TEAL,0),("Underexpanded",BLUE,.65)]):
    x=.3+j*3.25
    a.text(x+1.5,5.2,name,ha="center",weight="bold",color=co,fontsize=16)
    # nozzle boundary (left to right)
    a.plot([x,x+.6,x+1.4],[3.75,3.35,4.15],lw=3,color=MUT)
    a.plot([x,x+.6,x+1.4],[2.75,3.15,2.35],lw=3,color=MUT)
    a.plot([x+1.4,x+1.4],[2.32,4.17],ls="--",lw=1,color=FG)
    px=[x+1.4,x+2.1,x+2.95]
    top=[4.15,4.15+diff*.7,4.15+diff];bot=[2.35,2.35-diff*.7,2.35-diff]
    a.fill_between(px,bot,top,color=co,alpha=.28)
    a.plot(px,top,color=co,lw=2);a.plot(px,bot,color=co,lw=2)
    a.text(x+1.5,1.3,["Exit pressure\nbelow surroundings","Exit pressure\nmatches surroundings","Exit pressure\nabove surroundings"][j],ha="center",fontsize=13)
save(f,"spike-mismatch")
f=frame("A free plume boundary adjusts with atmosphere","Conceptual external-expansion ramp, shown at two ambient pressures.","The exposed flow responds to surroundings; no geometry or performance data shown.")
a=axes(f)
for j,(name,diff,co) in enumerate([("Higher ambient pressure",.30,GOLD),("Lower ambient pressure",.90,TEAL)]):
    x=.4+5*j
    a.text(x+2.05,5.5,name,ha="center",weight="bold",fontsize=16,color=co)
    nx=np.array([x,x+1,x+2,x+3.1,x+4.2]);ramp=np.array([2.8,2.75,2.5,1.95,1.6])
    outer=np.array([3.05,3.4,3.45+diff*.25,3.45+diff*.55,3.45+diff])
    a.fill_between(nx,ramp,outer,color=co,alpha=.3)
    a.plot(nx,ramp,color=MUT,lw=5);a.plot(nx,outer,color=co,lw=3)
    arrow(a,x+1.4,3.1,x+2.75,3.1,co)
    a.text(x+2.45,3.7+diff*.5,"Free gas boundary",fontsize=12,color=co,ha="center")
    a.text(x+2.5,1.33,"Solid ramp",ha="center",fontsize=13,color=MUT)
a.text(5,.25,"With weaker external restraint, the effective expansion can increase.",ha="center",fontsize=15)
save(f,"spike-plumes")
f=frame("Aerospike evidence, not a flight-service claim","Selected LASRE and X-33 program milestones.","Sources: NASA LASRE test reports, 2001 XRS-2200 report and NASA X-33 history.")
a=axes(f)
for i,(year,desc) in enumerate([("1997","LASRE first\ncarrier flight"),("1998","LASRE flight\noperations end"),("1999–2001","XRS-2200\nground testing"),("2001","X-33 program\ncancelled")]):
    x=.1+i*2.5
    box(a,x,2.25,2.15,2.5,year,desc,[TEAL,BLUE,GOLD,RED][i])
    if i<3:arrow(a,x+2.17,3.48,x+2.46,3.48,MUT)
a.text(5,.85,"X-33 did not complete its intended flight demonstration.",ha="center",fontsize=16,color=MUT)
save(f,"spike-history")
bars("spike-specs","One engine, two specified environments","XRS-2200 published design specifications (2001).","NASA 2001 XRS-2200 sea-level plume radiation report, Table I; not flight measurements.",["Sea level","Vacuum"],[339,436.5],"Specific impulse (s)",550)
f=frame("Two ways to generate an ion beam","Functional stages, not actual thruster layouts or electrical schematics.","Both use an electron source to support charge balance in the exhaust.")
a=axes(f)
for j,(name,stage,co) in enumerate([("Gridded ion","Electric field\nacross grids",TEAL),("Hall thruster","Crossed fields\nsupport discharge",BLUE)]):
    y=3.45-j*2.85
    a.text(.15,y+1.0,name,color=co,weight="bold",fontsize=16,va="center")
    for i,(h,b) in enumerate([("Ionization","Neutral gas\nbecomes ions"),("Acceleration",stage),("Exhaust","Directed ions +\nelectrons")]):
        x=2.45+i*2.53
        box(a,x,y,2.15,1.95,h,b,co if i<2 else GOLD)
        if i<2:arrow(a,x+2.18,y+1,x+2.49,y+1,MUT)
save(f,"ion-paths")
f=frame("More exhaust speed, less force at fixed power","Ideal directed beam power = 1 kW; fictional, no device losses.","Thrust = 2 × directed beam power / exhaust speed.")
a=f.add_axes([.13,.19,.77,.57],facecolor=BG);v=np.linspace(10,60,300)
a.plot(v,2/v,color=TEAL,lw=3)
for xx in [20,40]:
    yy=2/xx;a.plot(xx,yy,"o",color=GOLD,ms=8);a.annotate(f"{yy:.2f} N",(xx,yy),xytext=(12,12),textcoords="offset points",fontsize=14,color=GOLD)
a.set(xlim=(10,60),ylim=(0,.22),xlabel="Effective beam speed (km/s)",ylabel="Ideal thrust (N)");a.grid(color=GRID);a.tick_params(labelsize=14)
save(f,"ion-power")
f=frame("Dawn reached two extraterrestrial orbits","Selected mission events, not a time-scaled axis.","NASA Dawn quick facts; scientific mission concluded in 2018.")
a=axes(f)
for i,(year,desc) in enumerate([("2007","Launch"),("2011","Vesta\narrival"),("2012","Vesta\ndeparture"),("2015","Ceres\narrival"),("2018","Mission\nend")]):
    x=.05+i*2.0
    box(a,x,2.25,1.73,2.45,year,desc,[TEAL,BLUE,GOLD,TEAL,RED][i])
    if i<4:arrow(a,x+1.78,3.47,x+1.96,3.47,MUT)
a.text(5,.85,"Gridded-ion propulsion supported years of cumulative velocity change.",ha="center",fontsize=14,color=MUT)
save(f,"ion-dawn")
bars("ion-compare","Published single-thruster force ratings","NASA spacecraft descriptions: not matched engine tests.","Dawn and Psyche operate one main thruster at a time; Psyche prelaunch description used.",["Dawn gridded ion","Psyche Hall"],[91,240],"Maximum stated thrust (mN)",300)
f=frame("Three architectures turn energy into thrust","Chemical, nuclear thermal and nuclear electric propulsion.","Conceptual system boundaries, not reactor or engine layouts.")
a=axes(f)
for j,(name,stages,co) in enumerate([("Chemical",["Reaction releases\nchemical energy","Hot products\nexpand","Exhaust momentum"],TEAL),("Nuclear thermal",["Reactor produces\nheat","Separate gas\nreceives heat","Exhaust momentum"],GOLD),("Nuclear electric",["Reactor produces\nheat","Power generation +\nelectric thruster","Exhaust momentum"],BLUE)]):
    y=4.2-j*1.95
    a.text(.02,y+.65,name,fontsize=15,color=co,weight="bold",va="center")
    for i,st in enumerate(stages):
        x=2.6+i*2.45
        a.add_patch(FancyBboxPatch((x,y),2.1,1.32,boxstyle="round,pad=.04",facecolor="#203b4b",edgecolor=co,linewidth=2))
        a.text(x+1.05,y+.66,st,fontsize=12,ha="center",va="center")
        if i<2:arrow(a,x+2.13,y+.66,x+2.42,y+.66,MUT)
save(f,"ntp-paths")
bars("ntp-fraction","Higher exhaust effectiveness can save propellant","Hypothetical 3,000 m/s ideal velocity change; no trajectory losses.","Rocket equation, g₀ = 9.80665 m/s²; hypothetical engine comparison, not flight data.",["450 s specific impulse","900 s specific impulse"],[49.3,28.8],"Initial mass consumed as propellant (%)",62)
f=frame("Nuclear thermal propulsion: decades of work","Selected US milestones, not a continuous active program.","Source: NASA space nuclear propulsion history and 2025 budget request.")
a=axes(f)
for i,(year,desc) in enumerate([("1955","Rover begins"),("1961","NERVA begins"),("1972–73","Ground-test era\nand NERVA end"),("2023","DRACO\nannounced"),("2025","Cancellation\ndisclosed")]):
    x=.04+i*2.0
    box(a,x,2.3,1.73,2.5,year,desc,[TEAL,BLUE,GOLD,TEAL,RED][i])
    if i<4:arrow(a,x+1.77,3.55,x+1.96,3.55,MUT)
a.text(5,.8,"Historical ground tests did not constitute an operational spaceflight.",ha="center",fontsize=14,color=MUT)
save(f,"ntp-history")
f=frame("Technology readiness is an evidence ladder","For the Rover/NERVA and DRACO program histories discussed here.","The steps are editorial distinctions, not formally assigned numerical readiness levels.")
a=axes(f)
for i,(label,body,co) in enumerate([("Physical principle","Controlled reactor heating",TEAL),("Ground test","Substantial historical evidence",TEAL),("Integrated qualification","Required for intended flight",BLUE),("In-space demo","DRACO objective, not achieved",GOLD),("Operational service","Not established by these programs",MUT)]):
    x=.35+i*.45;y=4.85-i*.97
    a.add_patch(FancyBboxPatch((x,y),7.65,.74,boxstyle="round,pad=.035",facecolor="#203b4b",edgecolor=co,linewidth=2))
    a.text(x+.24,y+.37,label,fontsize=14,weight="bold",color=co,va="center")
    a.text(x+3.08,y+.37,body,fontsize=13,va="center")
save(f,"ntp-readiness")
