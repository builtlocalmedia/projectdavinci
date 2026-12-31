"""Original explanatory graphics for PDV automotive controls track.
All quantitative illustrations are conceptual examples, not measurements or settings.
Run from anywhere: python examples/auto-controls/render.py [nitrous intercooling advanced ecu fuel ignition boost sensors dyno logs]
"""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#102437'; FG='#edf6f8'; MUTED='#abc6d1'; GRID='#3a5364'; C=['#54d6cf','#e6ab58','#72a8ee','#e393a4']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'axes.facecolor':BG,'figure.facecolor':BG,'text.color':FG,'axes.labelcolor':FG,'xtick.color':MUTED,'ytick.color':MUTED})
def fig(title,sub,foot):
    f=plt.figure(figsize=(12,7.6),dpi=105,facecolor=BG)
    f.text(.055,.94,title,fontsize=24,weight='bold',va='top')
    f.text(.055,.865,sub,fontsize=14,color=MUTED,va='top')
    f.text(.055,.04,foot,fontsize=11,color=MUTED,va='bottom')
    return f
def save(f,name):
    f.savefig(OUT/f'auto-control-{name}.png',dpi=105,facecolor=BG)
    plt.close(f)
def boxes(name,title,sub,labels,foot):
    f=fig(title,sub,foot)
    a=f.add_axes([.055,.17,.89,.58]);a.axis('off')
    n=len(labels);w=.86/n;gap=.14/max(n-1,1)
    for i,(h,b) in enumerate(labels):
        x=i*(w+gap);y=.25
        a.add_patch(FancyBboxPatch((x,y),w,.50,boxstyle='round,pad=0.012',edgecolor=C[i%4],facecolor='#19334a',linewidth=2,transform=a.transAxes))
        a.text(x+w/2,.62,h,ha='center',va='center',fontsize=15,weight='bold',color=C[i%4],transform=a.transAxes)
        a.text(x+w/2,.43,b,ha='center',va='center',fontsize=13,transform=a.transAxes)
        if i<n-1:a.add_patch(FancyArrowPatch((x+w+.006,.50),(x+w+gap-.003,.50),arrowstyle='-|>',mutation_scale=14,color=MUTED,transform=a.transAxes))
    save(f,name)
def panels(name,title,sub,labels,foot):
    f=fig(title,sub,foot);a=f.add_axes([.055,.15,.89,.62]);a.axis('off')
    n=len(labels)
    for i,(h,b) in enumerate(labels):
        x=(i%2)*.51;y=.53-(i//2)*.51
        a.add_patch(FancyBboxPatch((x,y),.48,.46,boxstyle='round,pad=0.006',edgecolor=C[i%4],facecolor='#19334a',linewidth=2,transform=a.transAxes))
        a.text(x+.24,y+.32,h,ha='center',va='center',fontsize=16,weight='bold',color=C[i%4],transform=a.transAxes)
        a.text(x+.24,y+.16,b,ha='center',va='center',fontsize=12.5,transform=a.transAxes)
    save(f,name)
def chart(name,title,sub,labels,values,xlabel,foot,limit=None,valuefmt='{:.1f}',colors=None):
    f=fig(title,sub,foot);a=f.add_axes([.28,.19,.60,.57])
    y=np.arange(len(labels));a.barh(y,values,color=colors or [C[i%4] for i in y],height=.48)
    a.set_yticks(y,labels);a.invert_yaxis();a.set_xlabel(xlabel)
    xmax=limit or max(values)*1.25;a.set_xlim(0,xmax);a.grid(axis='x',color=GRID);a.set_axisbelow(True)
    for s in a.spines.values():s.set_visible(False)
    for yi,v in zip(y,values):a.text(v+.015*xmax,yi,valuefmt.format(v),va='center',weight='bold',fontsize=15)
    save(f,name)
def lines(name,title,sub,x,ys,xlabel,ylabel,foot,limits=None):
    f=fig(title,sub,foot);a=f.add_axes([.12,.20,.80,.55])
    for i,(lab,y) in enumerate(ys):a.plot(x,y,label=lab,color=C[i%4],lw=3,marker='o' if len(x)<14 else None)
    a.set_xlabel(xlabel);a.set_ylabel(ylabel);a.grid(color=GRID);a.set_axisbelow(True)
    if limits:a.set_ylim(*limits)
    for s in a.spines.values():s.set_visible(False)
    a.legend(loc='best',facecolor=BG,edgecolor=GRID,labelcolor=FG,fontsize=12)
    save(f,name)
def nitrous():
    panels('nitrous-01-chemistry','Oxidizer versus fuel','Nitrous oxide supplies chemically bound oxygen; fuel supplies usable chemical energy.', [('Nitrous oxide','N₂O\nTwo nitrogen atoms, one oxygen'),('Dry air','Mostly N₂ and O₂\nOxygen about 23% by mass'),('Fuel','Hydrocarbon or alcohol\nReacts with available oxygen'),('Hot combustion','N₂O can release oxygen\nN₂ also remains in products')],'NIST Chemistry WebBook; NIOSH Pocket Guide. Conceptual chemistry, not a handling guide.')
    chart('nitrous-01-fraction','Oxygen fraction by mass','Pure N₂O versus a simplified dry-air mixture; not fuel flow or power.', ['Nitrous oxide','Dry air'],[36.35,23.2],'Mass percent oxygen','N₂O: 15.999 / 44.0128 × 100; dry air approximate, ordinary conditions.',45,'{:.1f}%')
    panels('nitrous-02-system','Two ways to account for fuel','System categories, not plumbing or installation.', [('Wet system','Supplementary oxidizer\nAND supplementary fuel'),('Dry system','Supplementary oxidizer;\nengine fuel system accounts for fuel'),('Common constraint','Fuel supply and combustion\nmust remain compatible'),('Common risk','Uneven distribution, excess load,\nor loss of fuel delivery')],'Source: Holley NOS product-class description and NIOSH. No hardware instructions.')
    boxes('nitrous-02-chain','A power increase propagates','A change in one chemical input affects the whole powertrain.', [('Oxygen','More oxidizer\nmay be available'),('Combustion','More fuel can react;\nheat release changes'),('Mechanical','Cylinder forces\nand heat load rise'),('Powertrain','Cooling, bearings,\nand traction respond')],'Conceptual causal chain: not a calibration map or power estimate.')
def intercooling():
    chart('intercool-01-temp','Compression heats the charge','Illustrative ideal-gas model: same inlet state and pressure ratio.', ['Inlet','Ideal compression','Real example'],[298,298*2**(.4/1.4),298+(298*2**(.4/1.4)-298)/.72],'Absolute temperature (K)','NASA compressor thermodynamics. PR = 2, γ = 1.4, η = 0.72; classroom illustration.',450,'{:.0f} K')
    chart('intercool-01-density','Temperature and pressure both change density','Relative to a simplified upstream state. Absolute pressure must be used.', ['Uncooled charge','Cooled charge'],[200000/(287*389.0),190000/(287*330)],'Air density (kg/m³)','Illustrative states: 200 kPa, 389 K versus 190 kPa, 330 K. Ideal dry air.',2.4,'{:.2f}')
    panels('intercool-02-layout','Two heat rejection pathways','Heat must eventually reach ambient surroundings.', [('Air-to-air','Hot charge → metal core\n→ outside airflow'),('Air-to-liquid','Hot charge → liquid loop\n→ separate heat exchanger'),('Packaging','Frontal airflow, ducting,\nmass and available space'),('Repeated heat load','Core and loop store heat;\nrejection must keep pace')],'Conceptual comparison from Garrett charge-air cooler principles; no dimensions.')
    lines('intercool-02-soak','A thermal system has memory','Schematic charge outlet temperature index during repeated heat input.', np.arange(0,8),[('Capacity/rejection adequate',[1,1.05,1.14,1.09,1.18,1.12,1.18,1.10]),('Heat accumulation',[1,1.14,1.26,1.30,1.43,1.47,1.58,1.6])],'Successive observation windows','Temperature index','Invented trend to illustrate thermal inertia, not measured vehicle data.')
def advanced():
    panels('advanced-01-types','Two compressors, different topologies','Parallel divides flow; series divides pressure ratio.', [('Parallel','Branch A + Branch B\nfeed common destination'),('Series','Stage A then Stage B\ncompresses the same stream'),('Sequential actuation','Compressor participation\nchanges with demand'),('Not interchangeable','Topology alone does not\ndetermine response or output')],'Schematic comparison, BorgWarner boosting technology. No dimensions or design settings.')
    chart('advanced-01-ratio','Pressure ratios multiply in series','Dimensionless total-to-inlet pressure ratio; simplified example.', ['Stage A','Stage B','Ideal combined'],[1.5,1.4,2.1],'Pressure ratio','1.5 × 1.4 = 2.1; excludes interstage pressure losses.',2.6,'{:.1f}')
    boxes('advanced-02-twincharge','Two energy sources for compression','Twincharging joins different compression technologies.', [('Mechanical','Uses shaft work\nfrom engine'),('Intake air','Compressed air\nhas greater density'),('Engine','Combustion\nproduces exhaust'),('Turbo turbine','Extracts some\nexhaust energy')],'Conceptual energy links, not topology or hardware layout. Source: Volvo Drive-E T6 release.')
    panels('advanced-02-cost','Why complexity is not automatically better','Qualitative engineering trade-offs; no performance ranking.', [('Packaging','Additional units, ducts,\ncontrols and heat loads'),('Response','Different flow capabilities\nacross operating range'),('Losses','Shaft work, pressure drop,\nbackpressure and friction'),('Validation','Transitions and protection\nmust work as one system')],'Original conceptual comparison; BorgWarner and Volvo OEM examples.')
GROUPS={'nitrous':nitrous,'intercooling':intercooling,'advanced':advanced}
def ecu():
    boxes('ecu-01-flow','Engine management is a control loop','The controller estimates, commands, measures and revises.', [('Sensors','Pressure, flow,\nspeed and more'),('Controller','Models, limits,\ncalibration data'),('Actuators','Fuel, ignition,\nair controls'),('Engine','Combustion, work,\nnew measurements')],'Conceptual signal path; feedback re-enters through sensors. Bosch engine-control architecture.')
    panels('ecu-01-priority','Why requested torque is not engine command','Multiple requirements can change the response to accelerator input.', [('Driver request','Pedal position contributes\nto desired torque'),('Other systems','Transmission and stability\nrequests may intervene'),('Protection','Temperature and component\nlimits constrain command'),('Execution','Air, fuel and ignition\ncoordinate delivery')],'Based on Bosch ECU description. Not a specific production software implementation.')
    panels('ecu-02-structure','Inside a controller','Maps, state and computed quantities perform different jobs.', [('Map','Calibrated relation\nLook up or interpolate'),('Model','Estimate an unmeasured\nphysical quantity'),('State','Track conditions, modes\nand prior information'),('Diagnostic','Check plausibility and\nmonitor system response')],'Original conceptual categories. Bosch ECU modular and model-based architecture.')
    lines('ecu-02-time','A controller works at several time scales','Illustrative deadlines and slowly changing state; normalized, no actual settings.',np.arange(0,8),[('Fast-changing event index',[.1,.9,.1,.9,.1,.9,.1,.9]),('Slow thermal state index',[.1,.15,.25,.32,.4,.49,.55,.65])],'Successive observation windows','Normalized value','Invented signals, not ECU loop rates or physical target values.',(0,1.1))
def fuel():
    chart('fuel-01-stoich','Stoichiometric air mass depends on fuel','Approximate air mass needed per unit fuel mass for ideal complete reaction.', ['Gasoline','Ethanol','E85 example'],[14.7,9.0,10.0],'kg air / kg fuel','DOE ethanol handbook Table 2; blended fuel values vary. Chemical reference, not engine targets.',18,'{:.1f}')
    panels('fuel-01-lambda','Lambda is a normalized chemical ratio','Interpret the ratio before comparing displays.', [('Chemical reference','Stoichiometric AFR\nfor the actual fuel'),('Actual mass ratio','Air mass / fuel mass\nin a specified charge'),('Lambda','Actual AFR ÷ reference AFR\nunitless'),('Displayed AFR','May be lambda × a fixed\nassumed fuel reference')],'Conceptual definitions. Fuel blend composition must be known; not a tuning recommendation.')
    boxes('fuel-02-loop','Feedback closes the fueling loop','A measurement corrects model error within controller authority.', [('Estimate','Air and fuel\nstate models'),('Command','Fuel delivery\nrequest'),('Combustion','Engine reacts;\nexhaust forms'),('Feedback','Exhaust sensor\nreports residual')],'Conceptual cycle; feedback returns to estimate. Bosch wideband sensor and Haltech trim description.')
    lines('fuel-02-trim','Short and long time scales','Conceptual correction tendencies after a persistent disturbance.',np.arange(0,8),[('Transient correction index',[0,.8,.7,.6,.45,.3,.2,.1]),('Stored adaptation index',[0,0,.1,.2,.35,.5,.6,.7])],'Observation windows','Normalized index','Invented curves; no percentages, gains, or calibration targets.',(0,1))
def ignition():
    x=np.linspace(-1,1,121)
    lines('ignition-01-torque','Combustion phasing affects usable work','Qualitative response at a fixed hypothetical operating state.',x,[('Relative brake torque',1-.26*x*x-.05*x)],'Relative timing index (later ← → earlier)','Normalized torque','Conceptual response only; no crank-angle values or engine calibration targets.',(0.6,1.04))
    panels('ignition-01-states','Why timing has an optimum','The same energy release can do different amounts of useful work.', [('Too late','Heat arrives far into\nexpansion stroke'),('Useful phasing','Combustion and piston\nmotion cooperate'),('Too early','Compression work and\nheat loss can increase'),('Abnormal combustion','Knock can constrain\nacceptable phasing')],'MIT 2.61 lecture 9, conceptual explanation; no spark-angle guidance.')
    panels('ignition-02-phenomena','Normal flame, knock and pre-ignition','Different events can occur in a spark-ignition engine.', [('Ordinary combustion','Spark starts flame;\nflame consumes mixture'),('Knock','Unburned end gas\nautoignites after spark'),('Pre-ignition','Mixture ignites before\nthe commanded spark'),('Controller limits','Detection is indirect;\nphysical limits remain')],'MIT 2.61 SI combustion. Original comparison, not a diagnostic or tuning recipe.')
    lines('ignition-02-signals','Pressure oscillations and detection','Illustrative sensor-like disturbance; not a measured knock trace.',np.linspace(0,1,151),[('Broad background',.25*np.sin(np.linspace(0,1,151)*np.pi)),('Oscillatory event',.25*np.sin(np.linspace(0,1,151)*np.pi)+.22*np.sin(np.linspace(0,1,151)*130)*np.exp(-((np.linspace(0,1,151)-.56)/.12)**2))],'Normalized time','Signal index','Original synthetic signals. Actual vibration depends on structure and sensor response.')
GROUPS.update(ecu=ecu,fuel=fuel,ignition=ignition)
def boost():
    panels('boost-01-actuators','Boost actuators control different flows','Exhaust control and intake relief are not the same function.', [('Wastegate','Bypasses some exhaust\naround the turbine'),('Variable geometry','Changes turbine inlet\nflow characteristics'),('Intake relief','Reduces compressor\ntransient instability risk'),('Throttle','Changes engine airflow\nand demand')],'Garrett turbo technology; conceptual functions, not plumbing or wiring.')
    panels('boost-01-energy','Energy balance at the turbocharger','The rotating group changes speed as the energy balance changes.', [('Exhaust','Flow energy\narrives at turbine'),('Turbine','Some becomes\nshaft work'),('Compressor','Consumes work\nto pressurize air'),('Loss & storage','Friction, heat,\nrotational inertia')],'Conceptual energy accounting, with changes in stored shaft energy; Garrett and NASA.')
    lines('boost-02-response','Feedback must deal with delays','Normalized illustrative pressure response to a change in demand.',np.linspace(0,6,13),[('Demand index',[.25,.25,.75,.75,.75,.75,.75,.75,.75,.75,.75,.75,.75]),('Slow response',[.25,.25,.25,.35,.48,.58,.65,.70,.73,.75,.75,.75,.75]),('Oscillation example',[.25,.25,.25,.4,.8,.91,.69,.65,.79,.76,.72,.76,.75])],'Arbitrary observation time','Normalized response','Invented trajectories; no real boost targets, gains, duty cycles or time constants.',(0,1))
    panels('boost-02-envelope','Pressure alone is not the operating envelope','Other measured or modeled limits constrain the response.', [('Compressor limits','Flow, speed, pressure ratio\nand efficiency'),('Engine limits','Temperature, mixture, knock\nand mechanical load'),('Actuator limits','Travel, available energy\nand response delay'),('Vehicle requirements','Torque coordination, diagnostics\nand emissions')],'Original conceptual summary based on Garrett, Haltech and Bosch.')
def sensors():
    panels('sensors-01-instruments','Sensors observe different physical quantities','No single intake sensor measures every property.', [('MAF','Mass airflow rate\nEstimated from convective cooling'),('MAP','Manifold absolute pressure\nDeformation of a diaphragm'),('IAT','Intake-air temperature\nTemperature-dependent resistor'),('Crank / cam','Rotational position\nMagnetic target detection')],'Bosch Mobility powertrain sensor documentation. Technology examples, not universal designs.')
    chart('sensors-01-density','Same pressure, different gas density','Illustrative ideal dry-air states at 100 kPa absolute.', ['Cooler air','Warmer air'],[100000/(287*290),100000/(287*330)],'Air density (kg/m³)','Ideal-gas calculation at 290 K and 330 K, not a measured vehicle test.',1.5,'{:.2f}')
    boxes('sensors-02-signal','From a physical event to a displayed value','Each stage can add delay, uncertainty or a fault.', [('Transducer','Physics becomes\nelectrical signal'),('Conditioning','Amplifies, filters\nor converts'),('Conversion','Samples and\nencodes quantity'),('Controller','Applies scale,\nplausibility checks')],'Conceptual information path; Analog Devices AN-282 and Bosch sensors.')
    panels('sensors-02-diagnostics','One symptom, several possible causes','A plausible number can still be misleading.', [('Actual condition','The physical quantity\nchanged'),('Sensor fault','Element, environment\nor ageing changes response'),('Signal fault','Wiring, supply or\ncommunication problem'),('Interpretation fault','Scaling, units, location\nor delay misread')],'Original diagnostic reasoning diagram, no repair or bypass instructions.')
def dyno():
    x=np.array([2000,3000,4000,5000,6000]);t=np.array([200,260,280,260,210]);p=t*2*np.pi*x/60/1000
    f=fig('Torque and power peak at different speeds','Fictional engine output on a dynamometer; no specific vehicle.','P (kW) = torque (N·m) × angular speed (rad/s) / 1,000.')
    a=f.add_axes([.12,.20,.75,.54]);b=a.twinx();a.plot(x,t,color=C[0],lw=3,marker='o',label='Torque');b.plot(x,p,color=C[1],lw=3,marker='s',label='Power')
    a.set_ylim(0,340);b.set_ylim(0,180);a.set_xlabel('Engine speed (rpm)');a.set_ylabel('Torque (N·m)',color=C[0]);b.set_ylabel('Power (kW)',color=C[1]);a.tick_params(axis='y',colors=C[0]);b.tick_params(axis='y',colors=C[1]);a.grid(color=GRID);a.legend(loc='upper left',facecolor=BG,edgecolor=GRID,labelcolor=FG);b.legend(loc='lower right',facecolor=BG,edgecolor=GRID,labelcolor=FG);save(f,'dyno-01-curves')
    panels('dyno-01-method','Four dynamometer concepts','Measurement boundary and test method must be identified.', [('Engine dyno','Absorber at engine\noutput shaft'),('Chassis dyno','Measures through driven\nwheels or wheel hubs'),('Inertial method','Acceleration of known\nrotational inertia'),('Load control','Controllable retarding torque\nsets test conditions')],'Dynojet Theory of Power; SAE J1349 and J2264 scopes.')
    chart('dyno-02-boundaries','A measurement boundary changes the reading','Invented comparable condition, not an assumed drivetrain loss percentage.', ['Engine output','Wheel output'],[200,170],'Power (kW)','Hypothetical same-condition engine 200 kW, wheels 170 kW; not a universal correction.',250,'{:.0f}')
    lines('dyno-02-repeat','Repeatability before interpretation','Fictional same-instrument observations; compare trends and uncertainty.',[2000,3000,4000,5000,6000],[('Run A',[44,70,100,127,135]),('Run B',[43,69,102,125,133])],'Speed (rpm)','Measured power (kW)','Synthetic data, not a vehicle test, calibration instruction or correction standard.',(0,160))
def logs():
    t=np.linspace(0,1,201);sig=np.sin(2*np.pi*7*t)
    f=fig('Sampling can create a false slow signal','A 7 Hz sine wave sampled 10 times per second appears as a 3 Hz alias.','Illustrative signal-processing example, not an automotive logging recommendation.')
    a=f.add_axes([.12,.20,.8,.56]);ts=np.arange(0,1.01,.1)
    a.plot(t,sig,color=C[0],lw=2,label='Actual 7 Hz waveform')
    a.plot(t,-np.sin(2*np.pi*3*t),color=C[1],ls='--',lw=2,label='False 3 Hz waveform')
    a.scatter(ts,np.sin(2*np.pi*7*ts),color=FG,zorder=8,s=38,label='10 Hz samples')
    a.grid(color=GRID);a.set_xlabel('Time (s)');a.set_ylabel('Normalized signal');a.legend(facecolor=BG,edgecolor=GRID,labelcolor=FG,fontsize=11,loc='upper right');save(f,'logs-01-alias')
    panels('logs-01-metadata','A data channel is more than a number','Interpret a reading only with its identity and provenance.', [('Quantity + units','Pressure, volts, degrees,\nabsolute versus gauge'),('Time basis','Sample time, timestamps,\nclock and latency'),('Source','Direct sensor, message,\nor computed estimate'),('Conditions','Vehicle state, environment,\nrun and measurement limits')],'MoTeC C127 User Manual, logging rates and channel update.')
    lines('logs-02-lag','A delayed channel can shift apparent causality','Synthetic demand and observed response with later sensor reporting.',np.arange(0,9),[('Demand index',[.2,.2,.8,.8,.8,.8,.8,.8,.8]),('Physical response',[.2,.2,.2,.4,.65,.75,.8,.8,.8]),('Reported response',[.2,.2,.2,.2,.4,.65,.75,.8,.8])],'Observation windows','Normalized index','Original example; no actual ECU parameters or time constants.',(0,1))
    panels('logs-02-causal','Correlation is a clue, not a diagnosis','When two channels change together, consider competing explanations.', [('Direct effect','A change may cause\nthe observed response'),('Common cause','Another condition may\nchange both values'),('Measurement artifact','Delay, filtering or scaling\ncan create apparent changes'),('Independent checks','Compare boundaries, repeatability\nand other evidence')],'Original analytical reasoning diagram; no road test or calibration procedure.')
GROUPS.update(boost=boost,sensors=sensors,dyno=dyno,logs=logs)
if __name__=='__main__':
    for name in sys.argv[1:] or GROUPS:GROUPS[name]()
