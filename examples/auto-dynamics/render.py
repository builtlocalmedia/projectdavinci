"""Original PDV automotive engineering illustrations; no product artwork reproduced."""
from pathlib import Path
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
R=Path(__file__).resolve().parents[2]/"shared-assets"
BG="#112a3a"; FG="#f4f8fa"; SUB="#c2d8e2"; GRID="#385566"
C=["#40cbbb","#65aeed","#ffc066","#c9a6eb"]
plt.rcParams.update({"font.family":"DejaVu Sans","text.parse_math":False})
def page(title,sub,foot):
 f,ax=plt.subplots(figsize=(12,7.6),dpi=100,facecolor=BG)
 ax.set_facecolor(BG);f.subplots_adjust(left=.13,right=.93,bottom=.21,top=.73)
 f.text(.06,.94,title,fontsize=23,weight="bold",color=FG,va="center")
 f.text(.06,.86,textwrap.fill(sub,94),fontsize=13,color=SUB,va="center")
 f.text(.06,.065,textwrap.fill(foot,112),fontsize=10,color=SUB,va="center")
 return f,ax
def save(f,k):
 f.savefig(R/f"auto-dyn-{k}.png",dpi=100,facecolor=BG);plt.close(f)
def flow(k,t,s,nodes,foot="PDV conceptual schematic; not a calibration procedure."):
 f,a=page(t,s,foot);a.set_position([.05,.18,.9,.56]);a.axis("off");a.set_xlim(0,1);a.set_ylim(0,1)
 h=.70/len(nodes)
 for i,(head,detail) in enumerate(nodes):
  y=.97-i*(.95/len(nodes))-h
  a.add_patch(FancyBboxPatch((.06,y),.88,h,boxstyle="round,pad=.008,rounding_size=.012",fc="#173d50",ec=C[i%4],lw=2))
  a.text(.10,y+.69*h,head,fontsize=15,weight="bold",color=C[i%4],va="center");a.text(.10,y+.30*h,detail,fontsize=12,color=FG,va="center")
  if i<len(nodes)-1:a.annotate("",xy=(.5,y-(.95/len(nodes)-h)+.003),xytext=(.5,y-.01),arrowprops={"arrowstyle":"-|>","color":SUB,"lw":1.5})
 save(f,k)
def compare(k,t,s,nodes,foot="PDV explanatory schematic; not to scale."):
 f,a=page(t,s,foot);a.set_position([.05,.20,.90,.52]);a.axis("off");a.set_xlim(0,1);a.set_ylim(0,1)
 N=len(nodes);w=.90/N
 for i,(h,d) in enumerate(nodes):
  x=(i+.5)/N
  a.add_patch(FancyBboxPatch((x-w/2,.10),w,.79,boxstyle="round,pad=.008,rounding_size=.02",fc="#173d50",ec=C[i%4],lw=2))
  a.text(x,.76,h,fontsize=15,weight="bold",color=C[i%4],ha="center",va="center")
  a.text(x,.45,d,fontsize=13,color=FG,ha="center",va="center",linespacing=1.4)
 save(f,k)
def axes(a):
 for sp in a.spines.values():sp.set_visible(False)
 a.grid(color=GRID,alpha=.8);a.set_axisbelow(True);a.tick_params(colors=FG,labelsize=12,length=0,pad=8)
def bars(k,t,s,L,V,unit,foot="PDV illustrative arithmetic; not measured vehicle data.",ylim=None):
 f,a=page(t,s,foot);axes(a);x=np.arange(len(V));a.bar(x,V,width=.58,color=[C[i%4] for i in x]);a.set_xticks(x,L);a.set_ylabel(unit,color=SUB,fontsize=13);a.set_ylim(0,ylim or max(V)*1.30)
 for p,v in zip(x,V):a.annotate(f"{v:,.2f}".rstrip("0").rstrip("."),(p,v),xytext=(0,8),textcoords="offset points",ha="center",color=FG,fontsize=15,weight="bold")
 save(f,k)
def curves(k,t,s,x,ys,L,xlabel,ylabel,foot="PDV illustrative model; not measured vehicle data."):
 f,a=page(t,s,foot);axes(a)
 for i,(y,l) in enumerate(zip(ys,L)):a.plot(x,y,color=C[i%4],lw=3,label=l)
 a.set_xlabel(xlabel,color=SUB,fontsize=13);a.set_ylabel(ylabel,color=SUB,fontsize=13);a.legend(loc="best",facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12)
 save(f,k)
# Standalone-engine-management
flow("ecu-01-loop","A real-time physical control system","The controller is neither the sensor nor the engine.",[("Measure","Crank position, pressure, temperature, oxygen"),("Estimate","State and torque demand from imperfect signals"),("Decide","Schedule fuel, spark and actuator targets"),("Act and observe","Outputs change the engine; measurements feed back")])
bars("ecu-01-time","The time available falls with speed","A four-stroke cylinder completes a cycle every two crank revolutions.",["3,000 rpm","6,000 rpm","9,000 rpm"],[40,20,120000/9000],"ms per cylinder cycle")
compare("ecu-02-architecture","Three system architectures","Architecture choices have integration consequences.",[("OEM","Production-wide\nvalidation\nNetworked modules"),("Standalone","Flexible I/O and models\nIntegration work\nremains"),("Test bench","Isolated study\nKnown disturbances\nNot road validation")])
flow("ecu-02-validation","Test evidence, not confidence","Conceptual engineering validation chain.",[("Requirements","Define behavior and boundaries"),("Simulation / bench","Check state logic and interfaces"),("Controlled test","Compare observations to independent measurements"),("Release control","Record version, limits and unresolved defects")])
# Science of engine failure
compare("fail-01-combustion","Two different abnormal events","The event is classified by timing relative to commanded ignition.",[("Normal","Spark starts flame\nFlame traverses charge"),("Knock","After spark, unburned\nend gas autoignites"),("Pre-ignition","Mixture ignites before\ncommanded spark")])
bars("fail-01-load","Speed magnifies inertial loading","Identical geometry and reciprocating mass; leading inertial term scales as rpm squared.",["3,000 rpm","6,000 rpm","9,000 rpm"],[1,4,9],"relative leading inertial force")
flow("fail-02-oil","The bearing depends on separation","Hydrodynamic film failure can start a self-reinforcing chain.",[("Rotating journal","Oil wedge supports load"),("Film compromised","Contact increases friction"),("Temperature rises","Oil viscosity and clearance may change"),("Damage progresses","Surface debris and wear propagate")])
compare("fail-02-evidence","Damage is not a diagnosis","Several mechanisms can converge on similar physical evidence.",[("Scuffing","Loss of film\nThermal expansion\nContamination"),("Pitting","Fatigue cycles\nSurface stresses\nInclusional defects"),("Fracture","Overload\nFatigue crack\nMaterial flaw")])
# Transmission and gearing
flow("gear-01-path","Torque passes through a chain","A gear ratio trades angular speed for torque; dissipation reduces useful output.",[("Engine","300 N·m at chosen operating speed"),("Transmission","3.0:1 reduction"),("Final drive","4.0:1 reduction"),("Wheels","3,240 N·m total at 90% assumed overall efficiency")])
bars("gear-01-force","The same engine torque in three gears","Illustrative 300 N·m, 4.0 final drive, 90% efficiency, 0.30 m rolling radius.",["3.0:1","2.0:1","1.0:1"],[10800,7200,3600],"theoretical force at driven wheels (N)")
compare("gear-02-types","Three ways to change a ratio","Actual architecture and losses vary considerably.",[("Manual","Selectable gear pairs\nSynchronizers\nDriver clutch"),("Automatic","Planetary sets commonly\nHydraulic clutch packs\nTorque converter often"),("Dual clutch","Two sub-transmissions\nPreselected ratio\nControlled engagement")])
bars("gear-02-speed","An upshift changes engine speed","Ideal no-slip speeds with unchanged vehicle speed and final drive.",["3.0 ratio","2.0 ratio","1.0 ratio"],[6000,4000,2000],"engine rpm")
# Differentials
compare("diff-01-architecture","The turning-speed problem","Outside wheel covers a longer arc in a given time.",[("Inside","8 m path radius\n80% of outside speed"),("Outside","10 m path radius\n100% reference speed")])
bars("diff-01-torque","Available traction is not necessarily used","Hypothetical torque limit: left 100 N·m, right 400 N·m; sufficient input torque.",["Open (equal)","3:1 bias example","Independent limits"],[200,400,500],"usable axle torque total (N·m)")
compare("diff-02-drive","Different paths for motive force","These are families of architectures, not claims about specific trims.",[("FWD","Engine torque to front\nSteering & propulsion"),("RWD","Engine torque to rear\nFront wheels steer"),("AWD","Torque paths to both\nAxles may differ")])
flow("diff-02-control","Commands versus contact forces","An all-wheel-drive system must account for available tire force.",[("Demand","Requested longitudinal and yaw response"),("Estimate","Wheel speed, orientation and model"),("Actuate","Clutches, brakes or motor torques"),("Observe","Actual motion and thermal limits")])
# Acceleration
bars("acc-01-accel","The same force accelerates lighter mass more","Net longitudinal force of 3,000 N; no separate drivetrain assumptions.",["1,200 kg","1,500 kg","1,800 kg"],[2.5,2,3000/1800],"acceleration (m/s²)")
x=np.linspace(5,45,100);curves("acc-01-limit","A changing limitation on tractive force","Fictional 6,000 N traction ceiling and 120 kW power at the wheels.",x,[x*0+6000,120000/x,np.minimum(6000,120000/x)],["Traction ceiling","Power / speed","Simplified force envelope"],"vehicle speed (m/s)","force (N)")
bars("acc-02-energy","Energy rises with speed squared","Fictional car weighs 1,500 kg; translational energy only.",["10 m/s","20 m/s","30 m/s"],[75,300,675],"kinetic energy (kJ)")
x=np.linspace(0,40,120);curves("acc-02-roadload","Road-load power grows in two different ways","Example Crr 0.012, mass 1,500 kg, air density 1.2 kg/m³ and CdA 0.65 m².",x,[.012*1500*9.81*x/1000,.5*1.2*.65*x**3/1000],["Rolling resistance","Air resistance"],"vehicle speed (m/s)","power (kW)")
# Tires
x=np.linspace(0,14,100);curves("tire-01-slip","Cornering force builds and saturates","Conceptual curves; shape and peak depend on tire, load, temperature and surface.",x,[np.tanh(x/3),.7*np.tanh(x/5)],["Condition A","Condition B"],"slip angle magnitude (degrees)","illustrative lateral force (normalized)","PDV conceptual curves, not empirical tire data or a target slip angle.")
f,a=page("A finite combined-force envelope","An ideal friction circle: braking/drive and cornering share one capacity.","PDV idealized schematic; actual tire envelopes may not be circular or constant.")
a.set_position([.21,.20,.58,.54]);a.set_aspect("equal");axes(a);a.set_xlim(-1.2,1.2);a.set_ylim(-1.2,1.2)
th=np.linspace(0,2*np.pi,200);a.plot(np.cos(th),np.sin(th),color=C[0],lw=3);a.fill(np.cos(th),np.sin(th),color=C[0],alpha=.12);a.axvline(0,color=SUB);a.axhline(0,color=SUB);a.annotate("",xy=(-.6,.8),xytext=(0,0),arrowprops={"arrowstyle":"-|>","lw":3,"color":C[2]});a.text(-.63,.82,"combined",color=C[2],fontsize=12,ha="right");a.set_xlabel("normalized drive / braking force",color=SUB);a.set_ylabel("normalized lateral force",color=SUB);save(f,"tire-01-envelope")
bars("tire-02-load","Doubling load need not double grip","Illustrative sensitivity: effective friction coefficient declines from 1.0 to 0.9.",["4 kN at μ=1.0","8 kN at μ=0.9"],[4,7.2],"peak modeled force (kN)")
compare("tire-02-construction","Three functions of a tire","Performance is a design compromise; constructions vary.",[("Tread","Contact compound\nGrooves for water\nWear allowance"),("Carcass","Cord structure\nShape under load\nFatigue resistance"),("Sidewall","Flexible structure\nDeflection\nSteering response")])
# Suspension
compare("susp-01-links","Wheel movement is constrained","Different suspension layouts guide wheels in different ways.",[("MacPherson","Structural strut\nLower locating arm\nUpper body mounting"),("Double wishbone","Upper and lower arms\nMultiple pivots\nSeparate spring motion"),("Rigid axle","Wheels linked by axle\nRelative geometry fixed\nBody moves on springs")])
f,a=page("Camber, toe and caster are different angles","A positive/negative value depends on a stated viewing convention.","PDV original schematic; exaggerated for visibility, not a geometry specification.");a.set_position([.06,.18,.88,.55]);a.axis("off");a.set_xlim(0,3);a.set_ylim(0,1)
for i,t in enumerate(["Camber • front view","Toe • top view","Caster • side view"]):
 a.text(i+.5,.91,t,ha="center",color=C[i],weight="bold",fontsize=14)
 a.plot([i+.5,i+.5],[.17,.74],color=SUB,lw=1.4,ls="--")
 if i==0:
  a.plot([i+.40,i+.60],[.20,.70],color=C[i],lw=13,solid_capstyle="round")
  a.plot([i+.18,i+.82],[.15,.15],color=SUB,lw=2)
 elif i==1:
  a.plot([i+.40,i+.60],[.20,.70],color=C[i],lw=13,solid_capstyle="round")
  a.annotate("forward",xy=(i+.79,.72),xytext=(i+.79,.23),color=SUB,fontsize=9,ha="center",arrowprops={"arrowstyle":"-|>","color":SUB})
 else:
  a.add_patch(Circle((i+.5,.45),.29,fill=False,ec=GRID,lw=5))
  a.plot([i+.37,i+.63],[.15,.74],color=C[i],lw=3)
  a.plot([i+.18,i+.82],[.15,.15],color=SUB,lw=2)
 a.text(i+.5,.055,["Wheel tilt","Wheel heading","Steering-axis tilt"][i],ha="center",color=FG,fontsize=12)
save(f,"susp-01-angles")
x=np.linspace(0,4,200);curves("susp-02-osc","Damping changes the transient response","Illustrative free-motion traces: no damping versus decaying oscillations.",x,[np.cos(2*np.pi*x),np.exp(-1.4*x)*np.cos(2*np.pi*x)],["Undamped","Illustrative damped"],"time (s)","normalized displacement")
bars("susp-02-rate","Stiffness changes deflection","Illustrative vertical spring force difference of 1,200 N.",["30 N/mm","60 N/mm"],[40,20],"spring displacement (mm)")
# Aerodynamics
v=np.linspace(0,45,120);curves("aero-01-square","Aerodynamic force follows speed squared","Illustrative still air, constant coefficient-area products; not a vehicle speed target.",v,[.5*1.2*.6*v**2,.5*1.2*1.0*v**2],["CdA = 0.60 m² (drag)","Downforce coefficient-area = 1.0 m²"],"relative air speed (m/s)","force magnitude (N)")
bars("aero-01-power","Double speed, eight times drag power","Illustrative density 1.2 kg/m³, constant CdA = 0.60 m², still air.",["20 m/s","40 m/s"],[2.88,23.04],"drag power (kW)")
compare("aero-02-devices","Different aerodynamic jobs","Real devices interact with the full shape and ride height.",[("Wing","Pressure distribution\nCreates vertical force\nAlso produces drag"),("Diffuser","Underbody exit expansion\nSupports flow management\nMay affect drag"),("Ducts","Cooling airflow\nPressure loss / exit flow\nPackaging trade-off")])
f,a=page("Aerodynamics changes axle loading","Porsche's 2022 GT3 RS report: 860 kg mass-equivalent at 285 km/h (manufacturer claim).","Porsche Newsroom, 13 October 2022. Conversion uses g = 9.81 m/s²; total force, not axle split.")
axes(a);a.bar([0],[860*9.81/1000],width=.42,color=C[0]);a.set_xlim(-.65,.65);a.set_xticks([0],["Reported total downforce"]);a.set_ylim(0,11);a.set_ylabel("force (kN)",color=SUB,fontsize=13);a.text(0,8.75,"8.44 kN",ha="center",color=FG,weight="bold",fontsize=17);save(f,"aero-02-porsche")
# Brakes
flow("brake-01-path","Brake force passes through several interfaces","Simplified hydraulic friction-brake architecture.",[("Driver / controller","Requests deceleration"),("Master cylinder / assist","Develops hydraulic pressure"),("Caliper / friction pair","Pressure creates clamp force and braking torque"),("Tire contact","Road force changes vehicle motion")])
bars("brake-01-energy","Brakes manage kinetic energy","Illustrative 1,600 kg vehicle brought to rest; translation only.",["15 m/s","30 m/s"],[180,720],"energy removed (kJ)")
bars("brake-02-temp","The same heat, different thermal capacity","Ideal uniform heat input 240 kJ; hypothetical specific heat 500 J/(kg·K).",["6 kg equivalent","12 kg equivalent"],[80,40],"temperature rise (K)")
compare("brake-02-fade","Three limits that may appear as fade","Symptoms do not uniquely diagnose the failure.",[("Friction pair","Material response\nChanges coefficient\nThermal wear"),("Hydraulic fluid","Vapor is compressible\nPressure transmission\nImpaired"),("Repeated load","Heat input exceeds\nRejection capacity\nTemperature rises")])
# Weight distribution
def axleplot(k,t,s,labels,front,rear,foot="PDV illustrative model; level surface, no aero or angular acceleration."):
 f,a=page(t,s,foot);axes(a);x=np.arange(len(front));a.bar(x,front,color=C[0],label="Front",width=.56);a.bar(x,rear,bottom=front,color=C[1],label="Rear",width=.56);a.set_xticks(x,labels);a.set_ylim(0,max(np.array(front)+np.array(rear))*1.2);a.set_ylabel("normal load (kN)",color=SUB,fontsize=13);a.legend(labelcolor=FG,facecolor=BG,edgecolor=GRID,fontsize=12)
 for i,(f1,r1) in enumerate(zip(front,rear)):a.text(i,f1*.5,f"{f1:.2f}",ha="center",va="center",color=BG,weight="bold",fontsize=16);a.text(i,f1+r1*.5,f"{r1:.2f}",ha="center",va="center",color=BG,weight="bold",fontsize=16)
 save(f,k)
m=1500;W=m*9.81;f=.55*W;r=.45*W;d=m*4*.55/2.75
axleplot("load-01-frontrear","Motion redistributes normal load","Fictional 1,500 kg; 55% front static; 0.55 m CG height, 2.75 m wheelbase.",["Acceleration 4 m/s²","Static","Braking 4 m/s²"],[(f-d)/1000,f/1000,(f+d)/1000],[(r+d)/1000,r/1000,(r-d)/1000])
f,a=page("The lever arm creates a pitch moment","Simplified side-view free-body diagram during forward acceleration.","PDV original schematic. Force vectors and dimensions illustrative, not to scale.")
a.set_position([.09,.20,.82,.53]);a.axis("off");a.set_xlim(0,1);a.set_ylim(0,1)
a.plot([.08,.92],[.15,.15],color=SUB,lw=2);a.add_patch(FancyBboxPatch((.18,.32),.64,.31,boxstyle="round,pad=.008",fc="#173d50",ec=C[1],lw=2))
for x in [.24,.76]:
 a.add_patch(Circle((x,.24),.07,fill=False,ec=FG,lw=3))
 a.annotate("",xy=(x,.34),xytext=(x,.16),arrowprops={"arrowstyle":"-|>","lw":2,"color":C[0]})
a.text(.24,.36,"rear normal",color=C[0],fontsize=12,ha="center");a.text(.76,.36,"front normal",color=C[0],fontsize=12,ha="center")
a.scatter([.53],[.49],s=45,color=C[2]);a.text(.53,.67,"CG",color=C[2],fontsize=14,ha="center");a.annotate("",xy=(.53,.24),xytext=(.53,.48),arrowprops={"arrowstyle":"-|>","lw":2,"color":C[2]});a.text(.55,.39,"weight",color=C[2],fontsize=11)
a.annotate("",xy=(.42,.15),xytext=(.24,.15),arrowprops={"arrowstyle":"-|>","lw":3,"color":C[3]});a.text(.33,.085,"drive force",color=C[3],ha="center",fontsize=12)
a.annotate("",xy=(.90,.48),xytext=(.70,.48),arrowprops={"arrowstyle":"-|>","lw":2,"color":FG});a.text(.80,.53,"acceleration",color=FG,fontsize=11,ha="center")
save(f,"load-01-lever")
lat=m*5*.55/1.6
bars("load-02-transfer","Track width changes lateral load transfer","Fictional 1,500 kg, CG height 0.55 m, lateral acceleration 5 m/s².",["1.6 m track","1.8 m track"],[lat/1000,m*5*.55/1.8/1000],"load shifted side to side (kN)")
bars("load-02-grip","Load balance affects usable grip","Hypothetical two tires, same total 8 kN vertical load; illustrative effective coefficients.",["4 + 4 kN\nμ 1.0 each","2 + 6 kN\nμ 1.1 and 0.9"],[8,7.6],"total modeled lateral force (kN)")
