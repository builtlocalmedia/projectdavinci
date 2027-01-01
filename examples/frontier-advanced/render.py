"""Original PDV charts; only historical public measurements or fully illustrative data.
Run from any directory with matplotlib available. No external assets/fonts required.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
R=Path(__file__).resolve().parents[2]
O=R/'shared-assets'
B='#132330'; P='#1f3647'; F='#edf6fa'; M='#b9cdd8'; G='#3e5868'; C=['#62cbbb','#83b8ee','#ffcc80','#dca7c9']
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':F,'text.parse_math':False})
def base(t,s,foot):
    fig=plt.figure(figsize=(12,7.5),dpi=105,facecolor=B)
    fig.text(.05,.935,t,fontsize=24,weight='bold',va='center')
    fig.text(.05,.855,s,fontsize=13,color=M,va='center')
    fig.text(.05,.055,foot,fontsize=11,color=M)
    return fig
def save(f,n):
    f.savefig(O/f'frontier-adv-{n}.png',facecolor=B,dpi=105);plt.close(f)
def bars(n,t,s,foot,lab,val,unit,maxv=None):
    f=base(t,s,foot); ax=f.add_axes([.29,.20,.62,.54],facecolor=B)
    ax.barh(np.arange(len(val)),val,color=C[:len(val)],height=.52)
    ax.set_yticks(np.arange(len(val)),lab);ax.invert_yaxis()
    lim=maxv or max(val)*1.33;ax.set_xlim(0,lim);ax.set_axisbelow(True);ax.grid(axis='x',color=G)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.tick_params(colors=F,labelsize=14,length=0,pad=8)
    ax.set_xlabel(unit,fontsize=14,color=M,labelpad=12)
    for i,v in enumerate(val):ax.text(v+lim*.016,i,format(v,'g'),va='center',weight='bold',fontsize=17)
    save(f,n)
def cards(n,t,s,foot,items,remark='',arrows=True):
    f=base(t,s,foot); ax=f.add_axes([.045,.20,.91,.55]);ax.set_axis_off();N=len(items)
    for i,(h,body) in enumerate(items):
        x=i/N+.035/N;w=.9/N;y=.16;hh=.73
        ax.add_patch(FancyBboxPatch((x,y),w,hh,boxstyle='round,pad=.008,rounding_size=.018',fc=P,ec=C[i%4],lw=2,transform=ax.transAxes))
        ax.text(x+w/2,y+hh*.75,h,ha='center',va='center',color=C[i%4],fontsize=16,weight='bold',transform=ax.transAxes)
        ax.text(x+w/2,y+hh*.36,body,ha='center',va='center',fontsize=14,linespacing=1.25,transform=ax.transAxes)
        if arrows and i<N-1:ax.annotate('',xy=((i+1)/N+.023/N,y+hh/2),xytext=(x+w+.003,y+hh/2),xycoords=ax.transAxes,arrowprops=dict(arrowstyle='-|>',color=M,lw=1.5))
    f.text(.05,.13,remark,fontsize=13,color=F)
    save(f,n)
def line(n,t,s,foot,x,y,xlab,ylab,limits=None):
    f=base(t,s,foot);ax=f.add_axes([.14,.22,.76,.53],facecolor=B)
    xs=np.linspace(x[0],x[-1],200);ax.plot(xs,y[0]/xs**2,lw=3,color=C[0]);ax.scatter(x,y,s=58,color=C[0]);ax.set_axisbelow(True);ax.grid(color=G)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.set_xlabel(xlab,fontsize=14,color=M,labelpad=11);ax.set_ylabel(ylab,fontsize=14,color=M,labelpad=10)
    ax.tick_params(colors=F,labelsize=12,length=0,pad=8)
    if limits:ax.set_ylim(*limits)
    for u,v in zip(x,y):ax.annotate(f'{v:g}',(u,v),xytext=(8,9),textcoords='offset points',color=F,fontsize=13)
    save(f,n)
cards('scramjet-cycles','Where compression and combustion happen','Three air-breathing architectures: conceptual rather than physical layouts.','Source: NASA Beginner’s Guide to Aeronautics; no geometric details.',[('Turbojet','Mechanical\ncompression\nSubsonic flame'),('Ramjet','Flight-induced\ncompression\nSubsonic flame'),('Scramjet','Flight-induced\ncompression\nSupersonic flame')],'All three add energy to flowing air; the combustion flow regime differs.',False)
bars('scramjet-mach','Mach depends on the local speed of sound','Fictional vehicle speed: 300 m/s, two different air states.','M = vehicle speed / local speed of sound; no actual airframe data.',['Sound: 300 m/s','Sound: 340 m/s'],[1,.88],'Mach number (dimensionless)',1.3)
bars('scramjet-flight','Two research flights, one technology family','X-43A public flight milestones; neither demonstrated a complete transport service.','NASA X-43A historical reference; engine operation lasted about ten seconds per successful flight.',['March 2004','November 2004'],[6.8,9.6],'reported flight Mach number',12)
cards('scramjet-evidence','The experiment is not the service','Different tests establish different kinds of evidence.','Conceptual evidence ladder; stages need not occur in this exact order.',[('Wind tunnel','Controlled flow\nmeasurements'),('Flight','Coupled real\natmosphere'),('Repeated use','Reliability, wear\nand maintenance'),('Service','Payload, cost,\nturnaround')],'X-43A established a flight research milestone, not the entire ladder.')
cards('em-energy','Move the energy source off the vehicle','Electromagnetic assistance and onboard propulsion are distinct boundaries.','Conceptual energy transfer; not a track, circuit or launcher design.',[('Grid','Energy generated\nelsewhere'),('Track system','Electrical energy\n→ field → motion'),('Vehicle','Gains kinetic\nenergy'),('Independent flight','Still requires\nits own system')],'Energy is transferred, not created; ground infrastructure assumes new burdens.')
bars('em-energy-square','Speed changes the kinetic energy quadratically','A harmless 10 kg laboratory cart, ideal translation.','E = ½ × mass × speed²; excludes losses and rotating components.',['1 m/s','2 m/s','3 m/s'],[5,20,45],'kinetic energy (J)',60)
bars('em-power','Same energy does not imply same power','Illustrative laboratory energy transfer of 100 J.','P = E / elapsed time, average useful power only.',['10 seconds','1 second'],[10,100],'average useful power (W)',125)
cards('em-readiness','Separate evidence by subsystem','Civil-space launch assistance is not equivalent to a railway.','NASA Magnetic Launch Assist, 2000 proposal; DOE maglev overview.',[('Motors','Traveling fields\nare established'),('Guideway','Support and\nguidance exist'),('Handoff','New independent\nflight boundary'),('Economics','All costs must\nbe included')],'Strong evidence in the first two boxes does not establish the last two.')
bars('sail-pressure','Reflection doubles ideal photon momentum transfer','Near Earth: incident irradiance 1,361 W/m², normally incident.','NASA solar irradiance; 1/c or 2/c ideal momentum transfer; rounded.',['Perfect absorption','Perfect reflection'],[4.54,9.08],'radiation pressure (micropascals)',11.5)
line('sail-distance','Sunlight weakens with distance','Ideal pressure on a perfectly reflecting sail, normal incidence.','Inverse-square relation at fixed optical properties and orientation.',[1,2,3,4],[9.08,2.27,1.01,.568],'distance (Earth–Sun distances)','pressure (micropascals)',(0,11))
bars('sail-mass','Sail acceleration depends on total spacecraft mass','Hypothetical 100 m² perfectly reflecting sail near Earth, normal incidence.','Acceleration = 908 µN / total mass; idealized, no gravity or eclipse included.',['10 kg','20 kg','40 kg'],[90.8,45.4,22.7],'solar acceleration (µm/s²)',115)
cards('sail-history','Solar sailing: distinct milestones','Dates of public demonstrations, not a race to commercial maturity.','Sources: JAXA IKAROS; Planetary Society LightSail 2; NASA ACS3 mission report.',[('2010','IKAROS\nPhoton thrust'),('2019','LightSail 2\nControlled orbit'),('2024','ACS3\nComposite deployment')],'Each mission answers a different engineering question.',False)
cards('combined-modes','One mission, competing propulsion modes','Conceptual atmospheric versus independent propulsion — not a flight plan.','NASA combined-cycle literature; no transition settings or hardware specifics.',[('Atmosphere','Air provides\nworking mass'),('Transition','Continuity of\nforce and control'),('Vacuum','Vehicle carries\nworking mass')],'Combining engines saves some resources but adds hardware and interfaces.')
bars('combined-mass','Saving propellant can still increase mass','Illustrative bookkeeping for an imaginary system, arbitrary mass units.','Not a launch vehicle calculation; excludes changing structural/mission performance.',['Resource savings','New hardware A','New hardware B'],[30,20,35],'mass units',45)
cards('combined-heat','Cooling changes several system budgets','Energy removed from one stream must appear somewhere else.','Generic thermodynamics; no SABRE geometry, operating settings or detailed flows.',[('Warm stream','Heat enters\nwith airflow'),('Heat exchange','Energy crosses\na boundary'),('Other stream','Takes up heat'),('System','Rejects or uses\nenergy elsewhere')],'Mass, pressure losses, heat rejection and fault containment remain.')
cards('combined-evidence','What a successful component test establishes','SABRE precooler ground test reported in 2019.','ESA 2019 public report; development milestone, not certified operation.',[('Component','Heat transfer\nin laboratory'),('Integration','Engine interactions\nand stability'),('Vehicle','Complete flight\nand recovery'),('Service','Reliability and\ncost over time')],'The cited 2019 demonstration concerns the first stage of evidence.',True)
bars('fusion-split','Most D–T fusion energy is carried by neutrons','Approximate reaction energy shares: deuterium + tritium fusion.','ITER educational explanation; charged helium and uncharged neutron.', ['Charged helium','Neutron'],[20,80],'percent of fusion energy',100)
cards('fusion-paths','Fusion energy must become directed momentum','Two concept families; high-level energy boundaries only.','NASA NIAC historical proposals; no engine implementation guidance.',[('Reaction','Energy released\nby nuclear fusion'),('Indirect','Heat/electricity\nthen propulsion'),('Direct','Energy coupled\nto working mass'),('Spacecraft','Momentum and\nheat budgets')],'Both concepts must reject unused heat; paths are alternatives, not stages.',False)
bars('fusion-gain','The target boundary is not the facility boundary','December 2022 NIF ignition experiment (public result).','LLNL FY2022 annual report; neither bar is facility electrical consumption.',['Laser to target','Fusion energy'],[2.05,3.15],'energy (MJ)',4)
bars('fusion-budget','The useful-power boundary changes the result','Fictional 100-unit energy output, two different conversion chains.','Toy bookkeeping only; no device or mission performance inferred.',['Available at source','Useful: model A','Useful: model B'],[100,30,60],'arbitrary energy units',125)
