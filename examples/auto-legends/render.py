"""Original teaching graphics for PDV motorsports and engine case studies."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle, Polygon
import numpy as np
R=Path(__file__).resolve().parents[2]; O=R/'shared-assets'
BG='#132330'; FG='#f0f7fa'; MUT='#b8cbd3'; GRID='#355165'; COLORS=['#58c9bc','#81b8ed','#ffce80','#d8a5c4']
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':FG,'text.parse_math':False})
def frame(title,sub,foot):
 f=plt.figure(figsize=(12,7.5),dpi=110,facecolor=BG)
 f.text(.055,.93,title,color=FG,fontsize=25,weight='bold',va='center')
 f.text(.055,.855,sub,color=MUT,fontsize=14,va='center')
 f.text(.055,.055,foot,color=MUT,fontsize=11)
 return f
def save(f,n):
 f.savefig(O/f'auto-legend-{n}.png',facecolor=BG,dpi=110);plt.close(f)
def bars(n,t,sub,foot,labels,vals,unit,lim=None):
 f=frame(t,sub,foot);ax=f.add_axes([.31,.20,.59,.56],facecolor=BG);ax.set_axisbelow(True);ax.grid(axis='x',color=GRID)
 for s in ax.spines.values():s.set_visible(False)
 y=np.arange(len(vals));ax.barh(y,vals,color=COLORS[:len(vals)],height=.52);ax.set_yticks(y,labels);ax.invert_yaxis()
 lim=lim or max(vals)*1.26;ax.set_xlim(0,lim);ax.tick_params(colors=FG,labelsize=14,length=0,pad=9);ax.set_xlabel(unit,color=MUT,fontsize=14,labelpad=12)
 for i,v in enumerate(vals):ax.text(v+lim*.015,i,f'{v:g}',va='center',fontsize=16,weight='bold')
 save(f,n)
def cards(n,t,sub,foot,items,remark='',arrow=True):
 f=frame(t,sub,foot);ax=f.add_axes([.05,.19,.90,.56]);ax.axis('off');N=len(items)
 for i,(h,b) in enumerate(items):
  x=(i+.5)/N-.43/N;w=.86/N;y=.21;hh=.66
  ax.add_patch(FancyBboxPatch((x,y),w,hh,boxstyle='round,pad=.01,rounding_size=.025',fc='#1d3444',ec=COLORS[i%4],lw=2,transform=ax.transAxes))
  ax.text(x+w/2,y+hh*.77,h,color=COLORS[i%4],ha='center',va='center',fontsize=16,weight='bold',transform=ax.transAxes)
  ax.text(x+w/2,y+hh*.38,b,ha='center',va='center',fontsize=13.5,linespacing=1.2,transform=ax.transAxes)
  if arrow and i<N-1:ax.add_patch(FancyArrowPatch((x+w+.006,y+hh/2),(x+1/N-.006,y+hh/2),arrowstyle='-|>',mutation_scale=15,color=MUT,lw=1.5,transform=ax.transAxes))
 f.text(.055,.12,remark,color=FG,fontsize=13);save(f,n)
def lines(n,t,sub,foot,x,ys,labels,xunit,yunit):
 f=frame(t,sub,foot);ax=f.add_axes([.13,.2,.79,.56],facecolor=BG);ax.grid(color=GRID);ax.set_axisbelow(True)
 for s in ax.spines.values():s.set_visible(False)
 for i,y in enumerate(ys):ax.plot(x,y,marker='o',lw=3,color=COLORS[i],label=labels[i])
 ax.tick_params(colors=FG,labelsize=13,length=0);ax.set_xlabel(xunit,color=MUT,fontsize=14);ax.set_ylabel(yunit,color=MUT,fontsize=14);ax.legend(facecolor=BG,edgecolor=BG,labelcolor=FG,loc='best',fontsize=12);save(f,n)
def engine(n,t,sub,foot,rows,remark):
 f=frame(t,sub,foot);ax=f.add_axes([.07,.19,.86,.57]);ax.axis('off');nr=len(rows)
 for j,(name,num,style) in enumerate(rows):
  y=.78-j*.50 if nr==2 else .50
  ax.text(.01,y,name,ha='left',va='center',fontsize=17,color=COLORS[j],weight='bold',transform=ax.transAxes)
  for i in range(num):
   cx=.40+(i+.5)*.54/num
   if style=='rotor':
    ax.add_patch(Circle((cx,y),.085,fill=False,ec=COLORS[j],lw=2,transform=ax.transAxes))
    ang=np.pi/2+np.arange(3)*2*np.pi/3;ax.add_patch(Polygon(np.c_[cx+.067*np.cos(ang),y+.067*np.sin(ang)],closed=True,fc=COLORS[j],alpha=.8,transform=ax.transAxes))
   else:ax.add_patch(FancyBboxPatch((cx-.026,y-.10),.052,.20,boxstyle='round,pad=.005',fc='#294a59',ec=COLORS[j],lw=2,transform=ax.transAxes))
  if style!='rotor': ax.plot([.40,.94],[y-.14,y-.14],lw=3,color=MUT,transform=ax.transAxes)
 f.text(.055,.12,remark,color=FG,fontsize=13);save(f,n)
# Values and graphic descriptions follow corresponding lessons; no OEM artwork.
cards('drag-clock','Elapsed time is not finish time','Hypothetical heads-up result; seconds since start signal.','Original illustration; no timing-system or vehicle settings.', [('Car A','Reaction: 0.15\nET: 10.00\nTotal: 10.15'),('Car B','Reaction: 0.05\nET: 10.06\nTotal: 10.11')],'Car B reaches the finish 0.04 s earlier.',False)
bars('drag-mass','Same net force, different mass','Illustrative net force of 6,000 N; no vehicle-specific data.','Newton’s second law: acceleration = net force / mass.',['1,500 kg','1,800 kg'],[4,3.33],'m/s²',5)
lines('drag-force','Two limits on available drive force','Hypothetical 180 kW wheel-power ceiling and 6,000 N tire-force ceiling.','Original model; neglects losses, gear changes, variable traction.',[10,20,30,40,50],[[18000,9000,6000,4500,3600],[6000]*5,[6000,6000,6000,4500,3600]],['Power ceiling','Tire ceiling','Limiting force'],'speed (m/s)','force (N)')
bars('drag-kinetic','Speed changes energy quadratically','Illustrative 1,500 kg mass.','Kinetic energy = ½ × mass × speed².',['20 m/s','40 m/s'],[300,1200],'kJ',1500)
bars('circuit-radius','More speed demands more lateral acceleration','Theoretical 50 m circular path, not a track recommendation.','a = speed² / radius.',['15 m/s','20 m/s'],[4.5,8],'m/s²',10)
f=frame('Two forces share a finite tire budget','Conceptual friction circle; real tire behavior is not circular.','Original normalized model; not measured grip or driving guidance.')
ax=f.add_axes([.31,.16,.42,.63],facecolor=BG);ax.set_aspect('equal');ax.add_patch(Circle((0,0),1,fc='#294a59',ec=COLORS[0],lw=3));ax.axhline(0,color=MUT);ax.axvline(0,color=MUT);ax.set_xlim(-1.2,1.2);ax.set_ylim(-1.2,1.2);ax.set_xlabel('longitudinal force (normalized)',color=MUT,fontsize=12);ax.set_ylabel('lateral force (normalized)',color=MUT,fontsize=12);ax.tick_params(colors=FG,labelsize=12,length=0);ax.arrow(0,0,.6,.8,head_width=.07,color=COLORS[2],length_includes_head=True);ax.text(.56,.83,'combined',color=FG,fontsize=11);save(f,'circuit-circle')
bars('circuit-brakes','Speed reduction releases kinetic energy','Illustrative 1,500 kg car; 900 kJ energy reduction.','Not all energy goes to brakes; aerodynamic and other losses matter.',['40 m/s','20 m/s'],[1200,300],'kinetic energy (kJ)',1500)
cards('circuit-stint','The fastest lap is not the fastest event','30 fictional laps; combined time includes stationary service.','Illustrative model; excludes other time equally.', [('Car A','3,000 s laps\n80 s service\n3,080 s total'),('Car B','3,030 s laps\n35 s service\n3,065 s total')],'B finishes 15 seconds ahead.',False)
engine('2jz-six','The longitudinal straight-six layout','Six cylinders in one row, schematic plan view.','Original schematic; not a Toyota component drawing.',[('Inline six',6,'piston')],'A single long bank simplifies balance but creates packaging constraints.')
bars('2jz-power','Two US-market A80 engine variants','Toyota US heritage rated output, not measured wheel horsepower.','Source: Toyota USA 2024 GR Supra 45th Anniversary announcement (2023).',['2JZ-GE','2JZ-GTE'],[220,320],'mechanical horsepower',400)
cards('2jz-sequential','Sequential turbo operation','Simplified distinction between flow regimes, not exact hardware.','Source: Toyota 1993 UK A80 technical press pack.',[('Lower flow','One turbo\npredominant'),('Greater flow','Both provide\nflow capacity')],'Sequential operation does not mean compressor pressures multiply.',False)
bars('2jz-density','Pressure and temperature affect charge density','Fictional pressure ratio 2.0; temperature ratios 1.0 and 1.25.','Ideal-gas ratio for unchanged composition; not Supra data.',['No temperature rise','Temperature ×1.25'],[2,1.6],'density ratio',2.5)
bars('rb-points','Peak torque and peak power are distinct','1989 Nissan road-car rating; former power calculated from torque.','Source: Nissan Heritage 1989 R32, 353 N·m at 4,400 rpm.',['4,400 rpm','6,800 rpm'],[162.7,206],'kW',250)
cards('rb-drivetrain','The R32 is more than an engine','Conceptual driveline and electronically controlled torque distribution.','Source: Nissan Heritage 1989 R32; non-physical system abstraction.',[('Engine','RB26DETT\ncrank torque'),('Gearbox','Ratio and\nshaft speed'),('Torque split','Controlled\ndistribution'),('Road','Front and rear\ntire forces')],'Drive distribution changes tire utilization, not engine output.')
bars('rb-specific','Two separate RB26 applications','Manufacturer engine output divided by the listed vehicle mass.','Source: Nissan Heritage, 1989 R32 road and 1991 Spa competition car.',['Road R32','Spa competition'],[144,324],'kW / tonne',400)
cards('rb-history','Three Skyline GT-R generations','Selected factory road-car milestones; not time-scaled.','Source: Nissan Heritage Collection and UK R34 specification.',[('1989 R32','RB26DETT\n5-speed manual'),('1997 R33','V-Spec\n368 N·m rating'),('1999 R34','RB26DETT\n6-speed manual')],'Common engine family, distinct complete vehicles.')
bars('honda-events','Higher speed means more working cycles','Fictional four-cylinder four-stroke; all cylinders operating.','Potential combustion events per minute = cylinders × rpm / 2.',['3,000 rpm','6,000 rpm'],[6000,12000],'events / minute',15000)
x=np.linspace(0,180,7);lines('honda-vtec','Different cam profiles change valve motion','Conceptual normalized profiles, not Honda measured values.','Illustration: valve lift and duration vary; no switch settings.',x,[[0,0,.6,.7,.6,0,0],[0,.5,.9,1,.9,.5,0]],['Profile A','Profile B'],'illustrative crank angle (degrees)','normalized lift')
bars('honda-k-output','Two 2.0-litre RSX variants','US 2002 Acura SAE net maximum power.','Source: Acura 2002 RSX specification, September 2001.',['RSX','RSX Type-S'],[160,200],'hp',250)
x=np.arange(0,241,40);lines('honda-phase','Phasing moves an otherwise identical profile','Conceptual normalized valve lift, no Honda measurements.','VTC changes angular phase; lobe selection changes profile shape.',x,[[0,.5,1,.5,0,0,0],[0,0,.5,1,.5,0,0]],['Earlier profile','Later profile'],'illustrative crank angle (degrees)','normalized lift')
engine('mazda-shape','Two different volume-changing machines','Conceptual topological diagram; not an accurate housing profile.','Original artwork, simplified for comparison.',[('Piston row',4,'piston'),('Two rotors',2,'rotor')],'The Wankel’s three rotor faces develop changing chambers.')
bars('mazda-events','Different geometries, same event count here','Idealized event counts per output-shaft revolution under steady operation.','Four-stroke: one event per cylinder per two revolutions; Wankel: one per rotor per shaft revolution.',['Two rotors','Four cylinders'],[2,2],'working events / revolution',2.6)
cards('mazda-sequential','Why twin sequential turbos were used','Conceptual 13B-REW induction regimes; not plumbing or control settings.','Source: Mazda USA RX-7 history.',[('Lower airflow','One unit\nprimarily active'),('Higher airflow','Two units\ncontribute')],'The trade-off includes response, flow capacity and coordination.',False)
bars('mazda-specific','Power per nominal litre is not efficiency','Historical 255 hp RX-7 vs hypothetical 255 hp piston engine.','Source: Mazda USA RX-7 history; R26B development archive (13B displacement).',['13B 1.308 L','Model 2.6 L'],[195,98],'mechanical hp / nominal L',245)
cards('ls-valvetrain','A cam-in-block mechanical force path','Conceptual pushrod valve actuation; no scale or component dimensions.','Original diagram; Chevrolet small-block architectural context.',[('Cam','Rotating\nlobe'),('Lifter','Transfers\nmotion'),('Pushrod','Transmits\nmovement'),('Rocker + valve','Changes\nvalve lift')],'Overhead valves and overhead camshafts are different concepts.')
bars('ls-power','Two different Corvette small-blocks','Factory rated output; LS7 naturally aspirated, LS9 supercharged.','Source: Chevrolet small-block timeline, LS7 and 2009 LS9.',['7.0 L LS7','6.2 L LS9'],[505,638],'hp',800)
cards('lt-injection','Fuel enters two different locations','Port versus direct injection schematic, not service information.','Source: Chevrolet 2015 Performance Parts catalog, Gen V LT1.',[('Port injection','Injector upstream\nof inlet valve'),('Direct injection','Injector sprays\nin chamber')],'The location changes mixture preparation and hardware needs.',False)
bars('lt-torque','Fixed torque yields more power at speed','Fictional constant 400 N·m model; not an LT measurement.','P = torque × angular speed.',['3,000 rpm','6,000 rpm'],[126,251],'kW',320)
cards('ford-cams','Four cams in a DOHC V8','Conceptual dual cam control over two cylinder banks.','Original diagram; Ford Coyote technical reference.',[('Left intake','Intake valves'),('Left exhaust','Exhaust valves'),('Right intake','Intake valves'),('Right exhaust','Exhaust valves')],'Independent cam phasing alters the angular relationship to the crankshaft.',False)
bars('ford-flow','Geometric swept intake volume per minute','Hypothetical 5 L four-stroke at two shaft speeds.','Displacement × rpm / 2; not measured airflow.',['3,000 rpm','6,000 rpm'],[7500,15000],'L / min',18500)
bars('ford-history','Two Ford Mustang GT factory ratings','Selected model years, not a controlled one-part comparison.','Source: Ford Mustang milestones and 2018 specifications.',['2011','2018'],[412,460],'hp',580)
cards('ford-injection','Two injection paths in the revised Coyote','Conceptual distinction, no flow proportions or operating settings.','Source: Ford Performance 2011–2019 Coyote technical reference.',[('Port path','Fuel enters\nintake port'),('Direct path','Fuel enters\ncombustion chamber'),('Cylinder','Charge and\ncombustion')],'The two delivery methods contribute to a common combustion process.',False)
cards('hell-power-path','A supercharger is a power transaction','Mechanical compressor power comes from the engine.','Source: Stellantis 2015 Hellcat description; original causal schematic.',[('Engine shaft','Mechanical\nwork'),('Compressor','Pressure and\nheat rise'),('Cylinder','More charge\nenergy possible'),('Net output','Subtract drive\nand other losses')],'The useful gain is net, not gross.')
bars('hell-net','Gross improvement versus net improvement','Fictional extra developed output of 150 kW and compressor cost 50 kW.','Illustrative accounting; not a Hellcat test.',['Before compressor','After compressor'],[150,100],'additional power (kW)',185)
cards('hell-thermal','Two thermal jobs within one vehicle','Conceptual charge-air and engine cooling; not factory plumbing.','Source: Stellantis November 2015 powertrain description.',[('Charge cooling','Remove heat\nfrom compressed air'),('Engine cooling','Remove heat from\nblock and head'),('Environment','Reject heat to\nsurroundings')],'Separate thermal requirements; both ultimately need heat rejection.',False)
bars('hell-heat','Cooling transfers energy at a rate','Fictional air flow 0.30 kg/s; heat capacity 1 kJ/(kg·K).','Q = mass flow × specific heat × temperature change; not Hellcat measurements.',['20 K cooling','40 K cooling'],[6,12],'heat transfer rate (kW)',15)
cards('bmw-architecture','A modern integrated air path','Conceptual functions, not exact BMW plumbing.','Source: BMW 2015 US 340i release and Canadian B58 specification.',[('Exhaust','Gas energy\nfrom cylinders'),('Turbo','Turbine drives\ncompressor'),('Charge cooler','Rejects heat\nfrom intake air'),('Cylinder','Receives\ncooled charge')],'Integrated packaging changes the air path; it does not eliminate losses.')
bars('bmw-volume','Volume affects stored gas inventory','Fictional added air-path volumes at equal density change.','Mass change = volume × density change; not a transient prediction.',['2 L','4 L'],[2,4],'volume (litres)',5)
bars('bmw-power','Two historical BMW inline-six applications','Factory US horsepower for 2016 340i and 2021 M3 Competition.','Source: BMW US vehicle releases, B58 340i and S58 M3 Competition.',['B58 340i','S58 M3 Competition'],[320,503],'hp',630)
bars('bmw-plateau','Power grows through a torque plateau','Three points from 479 lb-ft plateau and published peak power.','Source: BMW 2021 M3 Competition release; not a measured curve.',['2,750 rpm','5,500 rpm','6,250 rpm'],[251,502,503],'implied / rated hp',630)
