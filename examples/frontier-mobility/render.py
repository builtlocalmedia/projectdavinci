"""Original pedagogical figures, no third-party artwork."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle, Polygon, Ellipse
import numpy as np
R=Path(__file__).resolve().parents[2]; O=R/'shared-assets'
BG='#132331'; FG='#f4f8fa'; MUT='#b9ccd6'; GRID='#3a5467'; C=['#65d6c6','#83bdf3','#f9cb79','#d9a5d1']
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':FG})
def frame(title,sub,foot):
 f=plt.figure(figsize=(12,7.5),dpi=110,facecolor=BG)
 f.text(.055,.93,title,color=FG,fontsize=25,weight='bold',va='center')
 f.text(.055,.855,sub,color=MUT,fontsize=14,va='center')
 f.text(.055,.055,foot,color=MUT,fontsize=11)
 return f
def save(f,n):
 f.savefig(O/f'frontier-mobility-{n}.png',facecolor=BG,dpi=110);plt.close(f)
def axes(f,x=.24):
 ax=f.add_axes([x,.19,.94-x,.57],facecolor=BG)
 for s in ax.spines.values():s.set_visible(False)
 ax.tick_params(colors=FG,labelsize=14,length=0,pad=9);ax.set_axisbelow(True);ax.grid(axis='x',color=GRID)
 return ax
def bar(n,t,sub,foot,labels,vals,unit,lim=None,log=False):
 f=frame(t,sub,foot);ax=axes(f,.30)
 y=np.arange(len(vals));ax.set_yticks(y,labels);ax.set_ylim(len(vals)-.5,-.5)
 if log:ax.scatter(vals,y,c=C[:len(vals)],s=200,zorder=4)
 else:ax.barh(y,vals,color=C[:len(vals)],height=.5)
 if log:ax.set_xscale('log');ax.set_xlim(.8,2000)
 else:ax.set_xlim(0,lim or max(vals)*1.22)
 ax.set_xlabel(unit,color=MUT,fontsize=14,labelpad=12)
 for i,v in enumerate(vals):ax.text(v*(1.15 if log else 1)+ (0 if log else (lim or max(vals)*1.22)*.018),i,f'{v:g}',va='center',fontsize=16,weight='bold')
 save(f,n)
def cards(n,t,sub,foot,items,remark='',arrow=True,feedback=False):
 f=frame(t,sub,foot);ax=f.add_axes([.045,.19,.91,.56]);ax.axis('off');N=len(items)
 for i,(h,b) in enumerate(items):
  x=(i+.5)/N-.43/N;w=.86/N;y=.23;hh=.60
  ax.add_patch(FancyBboxPatch((x,y),w,hh,boxstyle='round,pad=.01,rounding_size=.025',fc='#20384a',ec=C[i%4],lw=2,transform=ax.transAxes))
  ax.text(x+w/2,y+hh*.77,h,color=C[i%4],ha='center',va='center',fontsize=15,weight='bold',transform=ax.transAxes)
  ax.text(x+w/2,y+hh*.37,b,ha='center',va='center',fontsize=13.5,linespacing=1.24,transform=ax.transAxes)
  if arrow and i<N-1:ax.add_patch(FancyArrowPatch((x+w+.006,y+hh/2),(x+1/N-.006,y+hh/2),arrowstyle='-|>',mutation_scale=16,color=MUT,lw=1.5,transform=ax.transAxes))
 if feedback:
  ax.plot([.90,.90,.1],[.22,.11,.11],color=MUT,lw=1.6,transform=ax.transAxes)
  ax.add_patch(FancyArrowPatch((.1,.11),(.1,.23),arrowstyle='-|>',color=MUT,mutation_scale=14,transform=ax.transAxes))
  ax.text(.5,.05,'feedback: observe the result',ha='center',color=MUT,fontsize=12,transform=ax.transAxes)
 if remark:f.text(.055,.12,remark,color=FG,fontsize=13)
 save(f,n)
def stacked(n,t,sub,foot,labels,values,items,unit,lim=None):
 f=frame(t,sub,foot);ax=axes(f,.28);y=np.arange(len(labels));left=np.zeros(len(labels))
 for j,(v,item) in enumerate(zip(np.array(values).T,items)):
  ax.barh(y,v,left=left,color=C[j],height=.48,label=item)
  for i,z in enumerate(v):
   if z:ax.text(left[i]+z/2,i,f'{z:g}',ha='center',va='center',color=BG,fontsize=15,weight='bold')
  left+=v
 ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlim(0,lim or max(left)*1.12);ax.set_xlabel(unit,color=MUT,fontsize=14)
 ax.legend(loc='lower center',bbox_to_anchor=(.5,1.00),ncol=len(items),facecolor=BG,edgecolor=BG,labelcolor=FG,fontsize=12)
 save(f,n)
def diagram(n,t,sub,foot,draw):
 f=frame(t,sub,foot);ax=f.add_axes([.06,.15,.88,.65],facecolor=BG);ax.set_xlim(0,12);ax.set_ylim(0,6);ax.axis('off');draw(ax);save(f,n)
def arrow(ax,start,end,label='',color=C[0],off=(0,.15)):
 ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=17,color=color,lw=2))
 if label: ax.text((start[0]+end[0])/2+off[0],(start[1]+end[1])/2+off[1],label,color=color,fontsize=13,ha='center')
def label(ax,x,y,s,color=FG):ax.text(x,y,s,fontsize=16,ha='center',va='center',color=color,weight='bold')
def rect(ax,x,y,w,h,col=C[0],fc='#20384a'):ax.add_patch(Rectangle((x,y),w,h,ec=col,fc=fc,lw=2))

cards('autonomy-loop','A hierarchy of flight decisions','Conceptual civil autonomy architecture; roles may overlap.','Original abstraction, not a certified design.',[('Observe','Sensors and\ntime stamps'),('Estimate','State and\nuncertainty'),('Plan','Permissible\ntrajectory'),('Control','Act and\nmeasure')],feedback=True)
bar('autonomy-latency','A delayed observation becomes stale','Illustrative relative velocity: 20 m/s.','Distance = relative speed × delay; not a separation standard.',['0.25 s','1.00 s'],[5,20],'relative motion (m)',25)
bar('autonomy-commoncause','Independence changes the risk estimate','Fictional dual-channel unavailability, same observation interval.','0.01² vs 0.005 + 0.995 × 0.01²; not actual aviation failure data.',['Independent','Shared failure'],[.01,.51],'unavailability (%)',.65)
def network(a):
 for x,y,h,b in [(1.0,3.7,'Aircraft','Onboard autonomy'),(7.5,3.7,'Airspace','Traffic and weather'),(1.0,1.0,'Oversight','Human supervision'),(7.5,1.0,'Ground','Turnaround and service')]:
  rect(a,x,y,3.5,1.4,C[0]);label(a,x+1.75,y+1.0,h,C[0]);a.text(x+1.75,y+.42,b,ha='center',fontsize=13)
 arrow(a,(4.6,4.4),(7.4,4.4),'information',C[1]);arrow(a,(2.75,3.6),(2.75,2.5),'',C[1]);arrow(a,(4.6,1.7),(7.4,1.7),'coordination',C[1]);arrow(a,(9.25,2.5),(9.25,3.6),'',C[1])
diagram('autonomy-network','A vehicle is one node in a service','Civil operation depends on ground and airspace systems.','Original functional relationships; not a network configuration.',network)
bar('vacuum-density','Density changes aerodynamic power','Fixed speed, area and drag coefficient; normalized example.','Only the aerodynamic term; not total transport energy.',['Original density','Quarter density'],[100,25],'relative aerodynamic power',125)
def blockage(a):
 for x,r,h in [(3,.75,'Lower blockage'),(9,1.45,'Higher blockage')]:
  a.add_patch(Circle((x,3),2,ec=C[1],fc='#20384a',lw=3));a.add_patch(Circle((x,3),r,ec=C[2],fc='#aa7e46',lw=2))
  label(a,x,5.5,h,C[1]);a.text(x,3,'capsule',fontsize=12,ha='center');arrow(a,(x,3+r+.09),(x,4.94),'',C[0]);a.text(x,0.48,'Remaining annulus',fontsize=13,ha='center',color=MUT)
diagram('vacuum-blockage','The tube limits available flow area','Cross-section normal to travel; dimensions are conceptual.','The unoccupied area is the flow passage, not an unlimited atmosphere.',blockage)
cards('vacuum-capacity','Two schedules, equal offered capacity','Hypothetical schedules, one direction.','Capacity = seats per departure × departures per hour.', [('Small capsule','20 × 6\n= 120 seats/h'),('Larger vehicle','60 × 2\n= 120 seats/h')], 'Neither service is validated by this arithmetic.',False)
bar('vacuum-utilization','Utilization changes allocated fixed cost','Fictional 120 million currency units annually.','Divides fixed cost by annual trips; no other costs or pricing.',['1 million trips','4 million trips'],[120,30],'currency units per trip',145)
def foils(a):
 a.fill_between([0,12],0,2.8,color='#24506a',alpha=.65);a.plot([0,12],[2.8,2.8],color=C[1],lw=2)
 for x,y,h in [(1.0,2.25,'Hullborne'),(7,3.85,'Foilborne')]:
  a.add_patch(Polygon([(x,y),(x+3.8,y),(x+4.2,y+.8),(x+.35,y+.8)],closed=True,fc='#365d73',ec=C[1],lw=2))
  rect(a,x+.9,y+.8,2.2,.65,C[1]);label(a,x+2.05,5.65,h,C[1])
  for dx in [1.0,3.0]:
   a.plot([x+dx,x+dx],[y,1.15],lw=5,color=MUT)
   a.add_patch(Ellipse((x+dx,1.15),1.42,.22,fc=C[0],ec=C[0]))
  arrow(a,(x+2.05,1.25),(x+2.05,2.1 if y<3 else 3.45),'',C[2])
  a.text(x+2.05,.5,'Buoyancy' if y<3 else 'Foil lift',ha='center',fontsize=16,color=C[2])
diagram('hydrofoil-phases','The hull rises; the foils remain submerged','Conceptual side views, stationary versus foilborne.','Original schematic; not a particular vessel.',foils)
bar('hydrofoil-density','Water is much denser than air','Representative air and fresh water; logarithmic horizontal scale.','Ratio ≈ 833; equal lift coefficients assumed only in the example.',['Air','Fresh water'],[1.2,1000],'fluid density (kg/m³)',log=True)
cards('hydrofoil-control','Feedback stabilizes the ride','Conceptual control cycle, not implementation guidance.','Automatic stabilization is documented in Boeing Jetfoil (1975).',[('Measure','Height and\norientation'),('Estimate','Ride state'),('Control','Command\nactuators'),('Foil forces','Change craft\nmotion')],feedback=True)
bar('hydrofoil-occupancy','Occupancy changes energy per passenger','Illustrative fixed 60 kWh journey.','Not Candela measurements; actual power varies with conditions.',['20 passengers','5 passengers'],[3,12],'kWh per passenger trip',15)
def ge(a):
 for x,h,tag in [(3,3.5,'Free air'),(9,2.1,'Near surface')]:
  a.add_patch(Ellipse((x,h),4.1,.35,fc=C[1],ec=C[1]))
  label(a,x,5.6,tag,C[1])
  for dx in [-1.5,0,1.5]:
   arrow(a,(x+dx,h-.3),(x+dx+.4,h-1.7 if x==3 else h-.75),'',C[0])
  if x==9:rect(a,6.45,0.9,5.1,.17,C[2],C[2]);a.text(9,.55,'surface',ha='center',color=C[2],fontsize=13)
  else:a.text(x,.55,'No nearby boundary',ha='center',color=MUT,fontsize=13)
diagram('ground-flow','A nearby surface changes the wake','Front-view conceptual finite wing and downwash.','Arrows illustrate a qualitative change; not measured flow.',ge)
bar('ground-ratio','Less total drag, higher lift-to-drag ratio','Same fictional 12,000 N lift; drag 1,500 or 1,000 N.','L / D; not measured wing-in-ground performance.',['Condition A','Condition B'],[8,12],'lift / drag (dimensionless)',15)
cards('ground-regimes','The journey spans different flow regimes','Conceptual wing-in-ground craft mission.','Energy and constraints change as aerodynamic support develops.',[('At rest','Buoyancy'),('Transition','Water and\nair forces'),('Cruise','Aerodynamic\nsupport'),('Arrival','Return to\nwater support')])
stacked('ground-energy','A cruise gain is not a mission gain','Fictional 40% cruise-energy reduction; transitions unchanged.','Total energy falls from 100 to 80 units, a 20% reduction.',['Baseline','Improved'],[[50,50],[50,30]],['Transition / arrival','Cruise'],'relative energy units',112)
def hden(a):
 for i,(t,v,l,lim) in enumerate([('Mass basis',[120,43],'MJ/kg',140),('Volume basis',[8,34],'MJ/L',40)]):
  y=3.7-i*2.5;label(a,2.0,y+.9,t,C[1])
  for j,(name,z) in enumerate(zip(['Liquid H₂','Jet fuel'],v)):
   yy=y+.3-j*.7;a.text(2.1,yy,name,fontsize=13,ha='right',va='center')
   w=7*z/lim;rect(a,2.35,yy-.22,w,.44,C[j],C[j]);a.text(2.5+w,yy,f'{z} {l}',fontsize=14,va='center',weight='bold')
diagram('hydrogen-density','Hydrogen has opposite density advantages','Approximate lower-heating-value figures; fuel only.','Source: US DOE liquid hydrogen presentation (2021); rounded comparison.',hden)
def hpaths(a):
 for y,name,items in [(4.1,'Combustion',['Stored H₂','Heat / turbine','Propulsive force']),(1.6,'Fuel cell',['Stored H₂','Electricity / motor','Propulsive force'])]:
  a.text(.1,y+.8,name,color=C[1],fontsize=16,weight='bold')
  for i,b in enumerate(items):
   x=.25+i*4.05;rect(a,x,y,3.48,.65,C[i]);a.text(x+1.74,y+.325,b,ha='center',va='center',fontsize=14)
   if i<2:arrow(a,(x+3.5,y+.325),(x+4.02,y+.325))
diagram('hydrogen-paths','Two routes from hydrogen to thrust','Combustion versus electrochemical conversion.','Conceptual energy routes, not plumbing or design specifications.',hpaths)
stacked('hydrogen-energy','Energy crosses several boundaries','Fictional 100 units chemical energy, 50% cell and 90% motor conversion.','Shaft output 45 units; propulsor losses not included.',['Onboard energy'],[[45,50,5]],['Shaft output','Fuel-cell losses','Motor losses'],'energy units',112)
cards('hydrogen-readiness','A roadmap is not an aircraft in service','2025 Airbus ZEROe concept is an architecture milestone.','Source: Airbus March 2025 announcement and FY2025 director report.',[('Architecture','Notional\nconfiguration'),('Components','Validate\nindividual systems'),('Integration','Aircraft\ndemonstration'),('Service','Repeated\nqualified operation')], 'Each step requires different evidence.')
def battery(a):
 for x,name,sep in [(.35,'Liquid electrolyte','#3c6683'),(6.5,'Solid electrolyte','#698d92')]:
  label(a,x+2.55,5.45,name,C[1])
  rect(a,x+.55,1.25,1.1,2.7,C[2],'#67573d');rect(a,x+1.65,1.25,1.8,2.7,C[0],sep);rect(a,x+3.45,1.25,1.1,2.7,C[1],'#395c79')
  if x<1:a.plot([x+2.55,x+2.55],[1.25,3.95],color=MUT,ls='--',lw=2)
  arrow(a,(x+1.10,2.55),(x+4.0,2.55),'Li⁺',C[0])
  a.plot([x+1.1,x+1.1,x+4.,x+4.],[3.95,4.65,4.65,3.95],color=C[2],lw=2);arrow(a,(x+2.1,4.65),(x+3.3,4.65),'e⁻',C[2],(0,.19))
  a.text(x+1.1,.85,'negative',ha='center',fontsize=12);a.text(x+4.,.85,'positive',ha='center',fontsize=12)
diagram('battery-paths','Ions inside; electrons outside','Conceptual discharge paths; not actual layer thicknesses.','A solid separator can be combined with other electrolyte types.',battery)
def contact(a):
 for x,t,gap in [(.4,'Continuous contact',False),(6.7,'Partial contact loss',True)]:
  label(a,x+2.4,5.5,t,C[1]);rect(a,x,1.3,2.3,3.4,C[2],'#68583c');rect(a,x+2.3+(0.24 if gap else 0),1.3,2.3,3.4,C[0],'#345d61')
  if gap:
   for y in [1.8,4.2]:rect(a,x+2.25,y,.35,.36,C[2],'#68583c')
  for y in ([1.98,4.38] if gap else [1.8,3,4.2]):arrow(a,(x+1.4,y),(x+3.5,y),'',C[0])
  a.text(x+2.35,.65,'Smaller effective contact' if gap else 'Broad ion-transfer interface',ha='center',fontsize=13,color=MUT)
diagram('battery-contact','Solid interfaces have mechanical constraints','Conceptual loss of contact after shape changes.','Source: ORNL review of solid-state battery mechanics (2023).',contact)
stacked('battery-pack','Cell gains are diluted at pack level','Fictional 60 kWh packs, cell-specific energy 250 and 300 Wh/kg.','Identical 100 kg support is an assumption, not a production bill of materials.',['250 Wh/kg','300 Wh/kg'],[[240,100],[200,100]],['Cells','Other pack mass'],'kg',390)
cards('battery-yield','Yield determines cost of accepted output','Fictional 100 cells processed, fixed input cost 900 units.', 'Excludes rework, overhead and other expenses.',[('90% yield','90 accepted\n900 / 90 = 10'),('60% yield','60 accepted\n900 / 60 = 15')],'Currency units per accepted cell rise by 50%.',False)
