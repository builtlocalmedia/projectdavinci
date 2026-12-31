"""Original educational diagrams for automotive fundamentals. Run at any working directory."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, FancyArrowPatch, Polygon, Arc
from matplotlib.lines import Line2D
R=Path(__file__).resolve().parents[2]
OUT=R/'shared-assets'
BG='#102235'; PANEL='#17374a'; C='#63dfcc'; Y='#ffc76b'; B='#86b8ef'; W='#f4f8fa'; M='#b6c9d5'; RED='#f29588'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':W,'axes.labelcolor':W,'axes.edgecolor':M,'xtick.color':M,'ytick.color':M,'font.size':12})
def frame(title,sub=''):
 f=plt.figure(figsize=(12,7),dpi=120,facecolor=BG)
 f.text(.05,.93,title,fontsize=23,fontweight='bold',color=W)
 if sub:f.text(.05,.875,sub,fontsize=13,color=M)
 a=f.add_axes([.06,.15,.88,.65]);a.set_facecolor(BG)
 return f,a
def save(f,name,note='Original PDV diagram • conceptual, not to scale'):
 f.text(.05,.045,note,color=M,fontsize=10)
 f.savefig(OUT/f'auto-found-{name}.png',facecolor=BG,dpi=120)
 plt.close(f)
def canvas(a,w=12,h=6):
 a.set(xlim=(0,w),ylim=(0,h));a.axis('off')
def txt(a,x,y,t,**kw):
 a.text(x,y,t,ha=kw.pop('ha','center'),va=kw.pop('va','center'),color=kw.pop('color',W),fontsize=kw.pop('fontsize',13),**kw)
def line(a,x,y,xx,yy,c=M,lw=2,arrow=False):
 if arrow:a.add_patch(FancyArrowPatch((x,y),(xx,yy),arrowstyle='-|>',mutation_scale=16,linewidth=lw,color=c))
 else:a.plot([x,xx],[y,yy],color=c,lw=lw)
def box(a,x,y,w,h,s,c=C):
 a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.08',edgecolor=c,facecolor=PANEL,lw=2));txt(a,x+w/2,y+h/2,s)
def grid(a):
 a.grid(axis='y',color=M,alpha=.16);a.spines[['top','right']].set_visible(False)
def bars(name,title,sub,labels,values,ylabel,colors=None,fmt='.1f',note='Illustrative calculation, not measured data'):
 f,a=frame(title,sub); a.bar(labels,values,color=colors or [C,B,Y,RED][:len(values)],width=.55);a.set_ylabel(ylabel);grid(a);a.set_ylim(0,max(values)*1.25)
 for i,v in enumerate(values):txt(a,i,v+max(values)*.045,format(v,fmt),fontsize=14,fontweight='bold')
 save(f,name,note)
def flow(name,title,sub,items,note='Original PDV schematic • conceptual, not to scale'):
 f,a=frame(title,sub);canvas(a); n=len(items);w=10.8/n-.28
 for i,(t,d) in enumerate(items):
  x=.62+i*(10.8/n);box(a,x,2.35,w,1.45,t,[C,B,Y,RED][i%4]);txt(a,x+w/2,1.65,d,fontsize=12,color=M)
  if i<n-1:line(a,x+w,3.08,x+10.8/n-.04,3.08,arrow=True)
 save(f,name,note)
def cylinder(a,x,y,w=2,h=3,p=.5,stage=None):
 a.add_patch(Rectangle((x,y),w,h,facecolor=PANEL,edgecolor=M,lw=2))
 py=y+.35+p*(h-.8)
 a.add_patch(Rectangle((x+.06,py),w-.12,.34,facecolor=B,edgecolor=W,lw=1.5))
 line(a,x+w/2,py,x+w/2,y-.25,lw=3)
 # intake, exhaust valves in closed/open conceptual positions
 for side,c,openv in [(x+w*.24,C,stage=='intake'),(x+w*.76,RED,stage=='exhaust')]:
  yy=y+h-.32 if openv else y+h
  line(a,side,y+h+.45,side,yy,c,3)
  line(a,side-.2,yy,side+.2,yy,c,3)
 if stage=='intake':line(a,x-.22,y+h+.45,x+w*.22,y+h-.62,C,2,True)
 if stage=='exhaust':line(a,x+w*.75,y+h-.62,x+w+.22,y+h+.45,RED,2,True)
 if stage in ['intake','expansion']:line(a,x+w*.8,py+.75,x+w*.8,py+.27,Y,2,True)
 if stage in ['compression','exhaust']:line(a,x+w*.8,py-.4,x+w*.8,py+.35,Y,2,True)
 if stage=='expansion':txt(a,x+w/2,y+h-.65,'hot gas',color=Y,fontsize=10)
 return py
def cycle():
 f,a=frame('One cycle, two crankshaft turns','Idealized four-stroke sequence • arrows show movement and gas exchange');canvas(a)
 for i,(label,p,st) in enumerate([('Intake',.25,'intake'),('Compression',.7,'compression'),('Expansion',.25,'expansion'),('Exhaust',.7,'exhaust')]):
  x=.3+i*3; cylinder(a,x,1.8,2.3,2.65,p,st);txt(a,x+1.15,.9,label,fontsize=16,fontweight='bold');txt(a,x+1.15,.4,f'{180*i}–{180*(i+1)}°',fontsize=11,color=M)
 save(f,'cycle')
def crank():
 f,a=frame('The crank converts a linear force into torque','The crank throw gives the connecting rod a moment arm');canvas(a)
 a.add_patch(Rectangle((2,3),3,2.5,fill=False,lw=2,edgecolor=M));a.add_patch(Rectangle((2.1,3.6),2.8,.42,facecolor=B,edgecolor=W))
 line(a,3.5,5.2,3.5,4.12,Y,3,True);txt(a,6.8,4.85,'Pressure force on piston',ha='left',color=Y)
 line(a,3.5,3.65,4.5,1.55,C,6);txt(a,6.8,3.4,'Connecting rod',ha='left',color=C);line(a,4.5,1.55,3.5,.8,Y,5)
 a.add_patch(Circle((3.5,.8),.23,facecolor=B));a.add_patch(Circle((4.5,1.55),.18,facecolor=W));txt(a,6.8,2.25,'Offset crank throw',ha='left',color=Y);txt(a,6.8,.8,'Rotating shaft center',ha='left')
 a.add_patch(Arc((3.5,.8),1.1,1.1,theta1=18,theta2=130,color=W,lw=2)); save(f,'crank')
def pv():
 f,a=frame('A pressure-volume loop encloses net work','Air-standard Otto diagram, schematic axes • not a measured engine')
 v=np.linspace(1,4,200);comp=4**1.4/v**1.4;exp=2.2*comp
 a.plot(v,comp,color=B,lw=3);a.plot(v,exp,color=Y,lw=3);a.plot([1,1],[comp[0],exp[0]],color=C,lw=3);a.plot([4,4],[exp[-1],comp[-1]],color=RED,lw=3)
 a.fill_between(v,comp,exp,alpha=.15,color=C);a.set_xlabel('Relative chamber volume');a.set_ylabel('Relative gas pressure');a.set_xticks([1,4],['Minimum','Maximum']);a.set_yticks([]);grid(a)
 txt(a,1.12,12.5,'Heat addition',ha='left',color=C);txt(a,2,7.5,'Expansion',color=Y);txt(a,2.1,2,'Compression',color=B);txt(a,3.7,.55,'Heat rejection',color=RED);save(f,'pv')
def lever():
 f,a=frame('Torque is force times perpendicular moment arm','100 N × 0.40 m = 40 N·m');canvas(a)
 a.add_patch(Circle((2.0,2.0),.36,facecolor=B));line(a,2,2,8,2,C,9);line(a,8,4.7,8,2.25,Y,3,True);txt(a,8,5.1,'100 N',color=Y,fontweight='bold');txt(a,5,1.45,'0.40 m',color=C);txt(a,2,.9,'Pivot');a.add_patch(Arc((2,2),2,2,theta1=220,theta2=340,color=W,lw=3));save(f,'lever')
def powercurve():
 f,a=frame('Torque and power peak at different speeds','Four fictional operating points; separate scales')
 a.remove(); aa=f.subplots(1,2); f.subplots_adjust(left=.09,right=.94,bottom=.17,top=.77,wspace=.4)
 speed=np.array([3000,4500,6000,7000]);t=np.array([280,320,300,240]);p=t*speed*2*math.pi/60000
 for a,y,lab,col in [(aa[0],t,'Torque (N·m)',C),(aa[1],p,'Power (kW)',Y)]:
  a.set_facecolor(BG);a.plot(speed,y,'o-',color=col,lw=3);a.set(xlabel='Engine speed (rpm)',ylabel=lab,ylim=(0,max(y)*1.25));grid(a)
  for x,z in zip(speed,y):txt(a,x,z+max(y)*.045,f'{z:.0f}',fontsize=11)
 save(f,'powercurve','Calculated using P = torque × rpm × 2π / 60 • illustrative only')
if __name__=='__main__':
 import sys
 only=sys.argv[1] if len(sys.argv)>1 else 'all'
 if only in ('all','first'):
  cycle();crank();pv();bars('compression','Ideal compression ratio and thermal efficiency','Constant γ = 1.4 • air-standard Otto model only',['8:1','10:1','12:1'],[(1-x**(-.4))*100 for x in [8,10,12]],'Ideal efficiency (%)',fmt='.1f');lever();powercurve()
  bars('bmep','Equal torque, different work per displacement','300 N·m average brake torque • four-stroke model',['2.0 L','3.0 L'],[4*math.pi*300/.002/1e5,4*math.pi*300/.003/1e5],'BMEP (bar)',fmt='.2f')
  flow('gear','Gears trade shaft speed for torque','Perfectly lossless 3:1 reduction preserves 94.25 kW',[('Input shaft','300 N·m\n3000 rpm'),('Gear reduction','3:1'),('Output shaft','900 N·m\n1000 rpm')])
def geometry():
 f,a=frame('Bore and stroke define swept volume','A displacement measurement does not include the clearance volume');canvas(a)
 for x,w,h in [(1,3,4.2),(7,3.7,3.2)]:
  a.add_patch(Rectangle((x,1),w,h,fill=False,edgecolor=M,lw=2))
  a.add_patch(Rectangle((x+.06,1.18),w-.12,.3,color=B));a.add_patch(Rectangle((x+.06,1+h-.7),w-.12,.3,color=B,alpha=.45))
  line(a,x+.02,1+h+.27,x+w-.02,1+h+.27,C,2);txt(a,x+w/2,1+h+.55,'Bore',color=C)
  line(a,x+w*.8,1.48,x+w*.8,1+h-.35,Y,2);txt(a,x+w*.72,1+h/2,'Stroke',ha='right',color=Y)
  txt(a,x+w/2,.4,'Longer stroke' if x<2 else 'Wider bore')
 save(f,'geometry')
def layouts():
 f,a=frame('Cylinder positioning is a packaging decision','End view (upper) and cylinder positions in plan view (lower)');canvas(a)
 for j,(n,name,style) in enumerate([(4,'Inline four','in'),(6,'Inline six','in'),(6,'V6','v'),(8,'V8','v'),(4,'Flat four','flat')]):
  x=.2+j*2.38; cx=x+1.1;txt(a,cx,.4,name,fontsize=15,fontweight='bold')
  if style=='in':
   for i in range(n):a.add_patch(Circle((cx,1.05+i*.43),.18,facecolor=C,edgecolor=W))
   line(a,cx-.37,.85,cx-.37,1.25+(n-1)*.43,lw=2)
   line(a,cx,4.5,cx,5.45,C,8);a.add_patch(Circle((cx,4.35),.14,facecolor=Y))
  else:
   for i in range(n//2):
    for side,c in [(-1,C),(1,B)]:
     a.add_patch(Circle((cx+side*.40,1.05+i*.55),.21,facecolor=c,edgecolor=W))
   line(a,cx,.85,cx,1.25+(n//2-1)*.55,lw=2)
   for side,c in [(-1,C),(1,B)]:
    yc=5.45 if style=='v' else 4.55
    line(a,cx,4.55,cx+side*.73,yc,c,8)
   a.add_patch(Circle((cx,4.55),.14,facecolor=Y))
  if j<4:line(a,x+2.24,.65,x+2.24,5.7,PANEL,1)
 save(f,'layouts')
def boxer():
 f,a=frame('A boxer pair moves in mirrored directions','Two opposed pistons • generic simplified end view');canvas(a)
 for x in [1,7.2]:
  a.add_patch(Rectangle((x,1.8),3.8,2.3,edgecolor=M,fill=False,lw=2))
 for x in [2,9.55]:a.add_patch(Rectangle((x,1.88),.35,2.14,facecolor=B,edgecolor=W))
 line(a,2.36,3,5.7,2.65,C,4);line(a,9.55,3,6.3,3.3,C,4)
 a.add_patch(Circle((6,3),.34,facecolor=Y));line(a,2,4.48,.9,4.48,Y,2,True);line(a,9.95,4.48,11.05,4.48,Y,2,True)
 txt(a,6,.8,'Common crankshaft with separate opposed throws',fontsize=14)
 save(f,'boxer')
def crankplanes():
 f,a=frame('Crank throw directions distinguish V8 crank types','Conceptual end-on views • not an actual firing order or CAD drawing');canvas(a)
 for cx,name,angles in [(3,'Flat-plane',[0,180]),(9,'Cross-plane',[0,90,180,270])]:
  a.add_patch(Circle((cx,3),1.6,fill=False,edgecolor=M,lw=2));a.add_patch(Circle((cx,3),.23,facecolor=B))
  for d in angles:
   x=cx+1.3*math.cos(math.radians(d));y=3+1.3*math.sin(math.radians(d));line(a,cx,3,x,y,Y,4);a.add_patch(Circle((x,y),.16,color=C))
  txt(a,cx,.8,name,fontsize=16,fontweight='bold')
 save(f,'crankplanes')
def batch2():
 geometry();layouts();boxer();crankplanes()
 bars('density','Temperature changes how much mass fits','Ideal dry air at 100 kPa, R = 287 J/(kg·K)',['300 K','330 K'],[1e5/(287*300),1e5/(287*330)],'Density (kg/m³)',fmt='.2f')
 flow('volumetric','Calculate air mass from displacement and VE','A fictional 2-liter four-stroke at 6000 rpm',[('Swept volume','0.002 m³'),('Cycle rate','3000/min'),('Volume rate','6 m³/min'),('Fresh mass','6 × 0.90 × 1.16\n= 6.26 kg/min')])
 bars('waves','Longer paths delay returning pressure waves','Simplified two-way sound travel at fixed 350 m/s',['0.5 m runner','0.8 m runner'],[2*.5/350*1000,2*.8/350*1000],'Round-trip time (ms)',fmt='.2f')
 flow('exchange','Gas exchange involves two pulsating paths','The runner and exhaust interact with valve timing',[('Intake plenum','Shared volume'),('Intake runner','Pressure waves'),('Cylinder','Moving valves'),('Exhaust runner','Blowdown pulses'),('Collector','Pulse interaction')])
if __name__=='__main__' and only in ('all','second'):batch2()
def cam():
 f,a=frame('A cam lobe prescribes valve movement','A simplified spring-return poppet valve and rotating cam');canvas(a)
 # lobe centered at (3.4,4.9) with extended nose facing downward
 th=np.linspace(0,2*np.pi,240);rad=.54+.52*np.clip(-np.sin(th),0,1)**3
 a.fill(3.4+rad*np.cos(th),5.05+rad*np.sin(th),color=Y);a.add_patch(Circle((3.4,5.05),.16,color=BG))
 a.add_patch(Rectangle((2.9,3.72),1,.27,color=B))
 line(a,3.4,3.72,3.4,1.42,C,4)
 zigx=[3.4+.44*(-1)**i for i in range(11)];zigy=np.linspace(3.4,1.9,11);a.plot(zigx,zigy,color=M,lw=2)
 line(a,2.82,1.42,3.98,1.42,C,6);line(a,2.35,1.2,2.86,1.2,M,4);line(a,3.94,1.2,4.45,1.2,M,4)
 for y,t,c in [(5.05,'Rotating cam profile',Y),(3.86,'Follower',B),(2.8,'Return spring',M),(1.43,'Valve head and seat',C)]:
  line(a,4.18,y,6.15,y,c,1.3);txt(a,6.35,y,t,ha='left',color=c,fontweight='bold')
 save(f,'cam')
def normcurve(x,center,width,height=1):
 u=(x-center)/(width/2);return np.where(abs(u)<=1,height*np.cos(u*np.pi/2)**2,0)
def curves(name,title,sub,series):
 f,a=frame(title,sub);x=np.linspace(-1,1,401)
 for center,width,h,label,col in series:a.plot(x,normcurve(x,center,width,h),lw=3,label=label,color=col)
 a.set(xlabel='Normalized event phase (not crank degrees)',ylabel='Relative valve lift',ylim=(0,1.3));a.set_xticks([]);a.set_yticks([]);a.legend(loc='upper right',facecolor=PANEL,edgecolor=M,labelcolor=W);grid(a)
 save(f,name,'Conceptual relative curves • no engine specifications or calibration targets')
def overlap():
 f,a=frame('Overlap means two valves are open together','Conceptual exhaust-to-intake transition')
 x=np.linspace(-1,1,401);e=normcurve(x,-.42,1.42);i=normcurve(x,.42,1.42)
 a.plot(x,e,color=RED,lw=3,label='Exhaust lift');a.plot(x,i,color=C,lw=3,label='Intake lift');a.fill_between(x,0,np.minimum(e,i),color=Y,alpha=.9,label='Overlap interval');a.axvline(0,color=M,ls='--');a.set(xlabel='Exhaust-to-intake transition phase',ylabel='Relative valve lift',ylim=(0,1.3));a.set_xticks([]);a.set_yticks([]);a.legend(loc='upper right',facecolor=PANEL,edgecolor=M,labelcolor=W);grid(a);save(f,'overlap','Conceptual lift curves • not real crank-angle timing')
def phasing():
 f,a=frame('Phase shifts and profile changes are different','Normalized valve curves • no physical lift or angle values')
 a.remove();aa=f.subplots(1,2);f.subplots_adjust(left=.085,right=.95,bottom=.17,top=.76,wspace=.3);x=np.linspace(-1,1,401)
 for a,ss,t in [(aa[0],[(-.22,1.12,1,C),(.22,1.12,1,B)],'Timing shifted'),(aa[1],[(0,.95,.6,C),(0,1.5,1,Y)],'Lift and duration changed')]:
  a.set_facecolor(BG)
  for ce,w,h,c in ss:a.plot(x,normcurve(x,ce,w,h),color=c,lw=3)
  a.set(xlabel='Event phase',ylim=(0,1.3));a.set_xticks([]);a.set_yticks([]);a.set_title(t,color=W,fontsize=16);grid(a)
 save(f,'phasing','Original PDV schematic • comparative shapes only')
def knock():
 f,a=frame('Normal flame propagation vs. end-gas autoignition','Conceptual combustion chamber views • not an engine calibration guide');canvas(a)
 for x,lab in [(1.4,'Normal spark-initiated flame'),(7.1,'End gas autoignites')]:
  a.add_patch(FancyBboxPatch((x,1.7),3.6,3.5,boxstyle='round,pad=.06',facecolor=PANEL,edgecolor=M,lw=2))
  a.add_patch(Polygon([(x+1.65,5.6),(x+1.78,5.2),(x+1.95,5.55),(x+1.86,5.0)],closed=False,edgecolor=B,lw=2,fill=False))
  a.add_patch(Circle((x+1.8,4.75),.65,facecolor=Y,alpha=.78));line(a,x+1.8,4.2,x+1.8,3.5,Y,2,True)
  if x>5:
   for dx,dy in [(.6,.6),(2.9,.82)]:
    angles=np.linspace(0,2*np.pi,17);r=np.array([.42 if i%2==0 else .16 for i in range(17)]);a.fill(x+dx+r*np.cos(angles),1.7+dy+r*np.sin(angles),color=RED)
   txt(a,x+1.8,2.95,'Independent\nautoignition',color=RED)
  else:txt(a,x+1.8,2.4,'Unburned mixture',color=M)
  txt(a,x+1.8,.8,lab,fontsize=15,fontweight='bold')
 save(f,'knock')
def octane():
 f,a=frame('The US pump label averages two tests','Fictional results • not a specific fuel rating');canvas(a)
 box(a,.65,3.9,4.1,1.15,'Research octane: 98',C);box(a,.65,1.7,4.1,1.15,'Motor octane: 88',B)
 box(a,7.2,2.65,4.1,1.45,'AKI = (98 + 88) / 2\n= 93',Y)
 line(a,4.75,4.48,7.15,3.7,C,2,True);line(a,4.75,2.27,7.15,3.0,B,2,True)
 save(f,'octane')
def batch3():
 cam();curves('lift','Lift and duration affect the gas-flow opening','Conceptual low/wide-lift profiles',[ (0,.95,.62,'Lower, narrower profile',C),(0,1.55,1,'Higher, broader profile',Y)]);overlap();phasing();knock()
 octane()
 bars('stoich','Different fuel molecules need different air mass','Approximate stoichiometric AFR • chemical reference, not operational settings',['Gasoline','Ethanol'],[14.7,9],'Air mass per fuel mass (kg/kg)',fmt='.1f',note='Source: DOE ethanol handbook, Table 2 • blend properties vary')
 bars('fuelenergy','Alcohol and gasoline differ in energy per gallon','Approximate lower heating value, unblended fuel comparison',['Gasoline','Ethanol'],[116900,76300],'Lower heating value (BTU/US gal)',fmt=',.0f',note='Source: DOE ethanol handbook, Table 2 • representative fuel properties')
if __name__=='__main__' and only in ('all','third'):batch3()
def thermalpaths():
 f,a=frame('A heat engine distributes fuel energy','Qualitative pathways only • there are no measured energy percentages');canvas(a)
 box(a,.3,2.45,2.45,1.2,'Fuel energy',Y);box(a,4,2.45,2.45,1.2,'Engine system',C);line(a,2.75,3.05,3.95,3.05,Y,2,True)
 for y,t,c in [(4.7,'Shaft work',C),(3.05,'Hot exhaust',Y),(1.4,'Heat and losses',RED)]:
  box(a,8.6,y-.55,2.9,1.1,t,c);line(a,6.45,3.05,8.55,y,c,2,True)
 txt(a,10.05,.42,'Walls, oil, coolant, surroundings',fontsize=10,color=M)
 save(f,'thermalpaths')
def coolant():
 f,a=frame('Cooling transports heat to a large surface','Simplified liquid-cooled engine loop • controls and bypasses vary');canvas(a)
 box(a,.6,3.7,3.1,1.2,'Engine heat source',RED);box(a,8.3,3.7,3.1,1.2,'Radiator',C);box(a,8.3,1,3.1,1.2,'Return path',B);box(a,.6,1,3.1,1.2,'Coolant pump',C)
 line(a,3.7,4.3,8.25,4.3,Y,2,True);txt(a,6,4.73,'Thermostat / regulation',color=Y,fontsize=11);line(a,9.85,3.7,9.85,2.25,B,2,True);line(a,8.3,1.6,3.75,1.6,B,2,True);line(a,2.15,2.2,2.15,3.65,B,2,True)
 line(a,10.4,4.95,10.4,5.55,Y,2,True);txt(a,9.25,5.65,'Heat to air',color=Y,fontsize=11)
 save(f,'coolant')
def bearing():
 f,a=frame('A rotating journal can ride on an oil film','Exaggerated radial clearance • not a bearing design');canvas(a);a.set_aspect('equal',adjustable='box')
 a.add_patch(Circle((3,3),2.15,color=M));a.add_patch(Circle((3,3),1.87,color=C));a.add_patch(Circle((3,2.64),1.45,color=PANEL,ec=W,lw=2))
 txt(a,3,2.64,'Rotating\njournal',fontsize=15);a.add_patch(Arc((3,2.64),2.4,2.4,theta1=30,theta2=140,color=Y,lw=2));line(a,2.17,3.5,2.08,3.63,Y,2,True)
 for y,t,c,x0 in [(4.75,'Bearing shell',M,4.08),(4.0,'Oil film',C,4.42),(2.0,'Loaded journal',W,4.30),(1.17,'Narrow film region',Y,3.0)]:
  line(a,x0,y,6.2,y,c,1.5);txt(a,6.4,y,t,ha='left',color=c)
 save(f,'bearing')
def oilloop():
 f,a=frame('Oil circulates and returns to the sump','Conceptual wet-sump circuit • component order varies');canvas(a)
 for x,w,t,c,d in [(.3,2.5,'Sump',B,'Collects oil'),(3.15,2.5,'Pickup / pump',C,'Produces flow'),(6,2.5,'Filtered galleries',Y,'Distribute oil'),(8.85,2.85,'Engine interfaces',RED,'Bearings, jets, etc.')]:
  box(a,x,3.35,w,1.2,t,c);txt(a,x+w/2,2.9,d,color=M,fontsize=11)
  if x<8.8:line(a,x+w,3.95,x+w+.3,3.95,c,2,True)
 line(a,10.25,3.35,10.25,1.65,M,2);line(a,10.25,1.65,1.55,1.65,M,2);line(a,1.55,1.65,1.55,3.3,M,2,True);txt(a,5.8,1.15,'Gravity return',color=M)
 save(f,'oilloop')
def clearance():
 f,a=frame('Clearance volume changes geometric compression ratio','Same 500 cm³ swept volume • fictional chambers, not engine dimensions')
 canvas(a)
 for x,vol,ratio,c in [(1.1,55,(500+55)/55,C),(7.1,45,(500+45)/45,B)]:
  w=3.8; h=3.4; y=1.55; a.add_patch(Rectangle((x,y),w,h,edgecolor=M,fill=False,lw=2))
  clear=h*vol/(500+vol); a.add_patch(Rectangle((x,y+h-clear),w,clear,facecolor=Y,alpha=.9));a.add_patch(Rectangle((x,y),w,h-clear,facecolor=c,alpha=.5))
  txt(a,x+w/2,y+1.6,'Swept: 500 cm³',fontsize=15,fontweight='bold');txt(a,x+w/2,y+h+.4,f'Clearance: {vol} cm³',color=Y);txt(a,x+w/2,.75,f'{ratio:.2f}:1',fontsize=18,fontweight='bold')
 save(f,'clearance')
def batch4():
 thermalpaths();coolant();bearing();oilloop()
 flow('loadpath','Combustion forces travel through an assembly','Simplified structure and load path • inertia changes the net load',[('Gas pressure','Acting on crown'),('Piston / pin','Transfers force'),('Connecting rod','Alternating loads'),('Crank journal','Rotating moment'),('Block structure','Bearing reaction')])
 bars('inertia','Inertial loading grows with speed squared','Fixed mass and geometry • normalized hypothetical speed',['1× speed','1.5× speed','2× speed'],[1,2.25,4],'Relative inertial load',fmt='.2f')
 clearance()
 flow('thermalexp','Thermal growth: a small change can matter','Free uniformly heated sample • not an engine clearance',[('Initial length','100 mm'),('Expansion coefficient','20 μm/(m·K)'),('Temperature rise','100 K'),('Length change','0.20 mm')])
if __name__=='__main__' and only in ('all','fourth'):batch4()
def turbo():
 f,a=frame('Exhaust gas drives the intake air compressor','The turbine and compressor share a rotating shaft, not a gas passage');canvas(a)
 box(a,.65,3.75,2.65,1.15,'Fresh intake air',C);box(a,4.68,3.75,2.65,1.15,'Compressor',C);box(a,8.7,3.75,2.65,1.15,'Engine intake',C)
 line(a,3.3,4.32,4.63,4.32,C,2.5,True);line(a,7.33,4.32,8.65,4.32,C,2.5,True)
 box(a,8.7,1.05,2.65,1.15,'Engine exhaust',RED);box(a,4.68,1.05,2.65,1.15,'Turbine',RED);box(a,.65,1.05,2.65,1.15,'Exhaust outlet',RED)
 line(a,8.7,1.62,7.38,1.62,RED,2.5,True);line(a,4.68,1.62,3.35,1.62,RED,2.5,True)
 line(a,10.03,3.75,10.03,2.25,Y,2,True);line(a,6.0,2.2,6.0,3.7,Y,3,True);txt(a,5.68,2.98,'Shaft\npower',ha='right',color=Y)
 save(f,'turbo')
def mapplot():
 f,a=frame('A compressor map has a usable operating region','Original schematic • axes are directions, not actual values')
 a.set(xlim=(0,10),ylim=(0,7),xlabel='Corrected mass flow increases →',ylabel='Absolute pressure ratio increases →');a.set_xticks([]);a.set_yticks([])
 l=np.array([[2.5,.9],[2,1.6],[1.8,2.8],[2.3,4.2],[3.35,5.8],[4.8,6.15]])
 r=np.array([[8,1],[8.5,1.9],[8.7,3.2],[8.45,4.55],[7.5,5.8],[4.8,6.15]])
 xy=np.vstack((l,r[::-1]));a.add_patch(Polygon(xy,closed=True,color=PANEL,alpha=.9))
 a.plot(l[:,0],l[:,1],lw=2.5,color=RED);a.plot(r[:,0],r[:,1],lw=2.5,color=Y)
 for w,h,c in [(5,4.3,M),(3.7,3.0,B),(2.3,1.8,C),(.95,.8,C)]:
  t=np.linspace(0,2*np.pi,160);a.plot(5.2+w/2*np.cos(t),3.25+h/2*np.sin(t),color=c,lw=1.8)
 txt(a,5.2,3.25,'Higher\nefficiency',color=C,fontsize=11);txt(a,1.6,5.05,'Surge\nside',color=RED,fontsize=13);txt(a,8.7,5.8,'High-flow\nlimit',color=Y,fontsize=13)
 txt(a,5.2,.52,'Outside characterized region',color=M,fontsize=11)
 save(f,'map','Conceptual illustration of boundaries and efficiency contours • not real turbocharger data')
def blowers():
 f,a=frame('Two positive-displacement compression mechanisms','Abstract gas-pocket transport • not mechanical drawings');canvas(a)
 # Roots: pocket sizes constant along route
 txt(a,3.05,5.15,'Roots-type blower',fontweight='bold',fontsize=16);a.add_patch(FancyBboxPatch((1.1,1.65),3.9,2.7,boxstyle='round,pad=.05',fill=False,edgecolor=M,lw=2))
 for cx,col in [(2.2,C),(3.8,B)]:
  t=np.linspace(0,2*np.pi,160);rad=.48+.15*np.cos(3*t)
  a.fill(cx+rad*np.cos(t),3.05+rad*np.sin(t),color=col)
 for x in [2,3.1,4.2]:a.add_patch(FancyBboxPatch((x-.27,3.82),.54,.35,boxstyle='round,pad=.02',facecolor=Y,edgecolor='none'))
 line(a,.3,3.05,1.05,3.05,Y,2,True);line(a,5.05,3.05,5.65,3.05,Y,2,True)
 txt(a,3.05,1.0,'Pockets carried around casing',fontsize=12,color=M)
 # screw compression conceptual gas cavities along length
 txt(a,9.1,5.15,'Twin-screw compressor',fontweight='bold',fontsize=16)
 a.add_patch(FancyBboxPatch((6.8,1.65),4.75,2.7,boxstyle='round,pad=.05',fill=False,edgecolor=M,lw=2))
 for i,h in enumerate([1.4,1.06,.76,.46]):
  x=7.05+i*1.13;a.add_patch(FancyBboxPatch((x,3.0-h/2),.88,h,boxstyle='round,pad=.03',facecolor=Y,alpha=.87,edgecolor='none'))
  if i<3:line(a,x+.9,3.0,x+1.1,3.0,C,1,True)
 txt(a,9.1,1.0,'Gas pocket reduces in volume',fontsize=12,color=M)
 save(f,'blowers')
def centrifugal():
 f,a=frame('A centrifugal compressor adds gas momentum','Conceptual plan view • inlet enters axially at center');canvas(a)
 cx,cy=3.4,3.0
 a.add_patch(Circle((cx,cy),2.0,fill=False,edgecolor=M,lw=2));a.add_patch(Circle((cx,cy),1.3,fill=False,edgecolor=C,lw=2))
 for t in np.linspace(0,2*np.pi,9,endpoint=False):
  theta=np.linspace(t,t+.62,20);r=np.linspace(.34,1.28,20);a.plot(cx+r*np.cos(theta),cy+r*np.sin(theta),lw=4,color=B)
  line(a,cx+1.4*np.cos(t),cy+1.4*np.sin(t),cx+1.83*np.cos(t),cy+1.83*np.sin(t),Y,1.5,True)
 a.add_patch(Circle((cx,cy),.3,facecolor=Y));line(a,cx,cy,6.25,4.8,Y,1.2);txt(a,6.4,4.8,'Air inlet (axial)',ha='left',color=Y)
 txt(a,6.4,3.4,'Driven impeller adds velocity',ha='left',color=B);line(a,cx+1,cy+.5,6.25,3.4,B,1.2)
 txt(a,6.4,1.8,'Diffuser recovers static pressure',ha='left',color=M);line(a,cx+1.9,cy,6.25,1.8,M,1.2)
 save(f,'centrifugal')
def superenergy():
 f,a=frame('A mechanical supercharger draws crankshaft power','Energy-path schematic; increased air mass is not energy by itself');canvas(a)
 box(a,.6,3.55,3.2,1.3,'Combustion engine',RED);box(a,4.6,3.55,2.8,1.3,'Crankshaft',Y);box(a,8.2,3.55,3.2,1.3,'Useful shaft output',C)
 line(a,3.8,4.2,4.55,4.2,Y,2,True);line(a,7.4,4.2,8.15,4.2,C,2,True)
 box(a,4.6,1.0,2.8,1.3,'Compressor',B);line(a,6,3.55,6,2.35,Y,2,True);txt(a,6.2,2.95,'Drive power',ha='left',color=Y)
 line(a,4.6,1.65,2.2,1.65,B,2);line(a,2.2,1.65,2.2,3.5,B,2,True);txt(a,3.35,1.17,'Compressed intake air',fontsize=11,color=B)
 txt(a,9.8,2.65,'Other losses omitted',color=M,fontsize=11)
 save(f,'superenergy')
def batch5():
 turbo()
 bars('pressure','Pressure ratio compares absolute pressures','Example with 100 kPa atmosphere • 150 / 100 = 1.50',['Inlet','Outlet'],[100,150],'Absolute pressure (kPa)',fmt='.0f')
 mapplot()
 ideal=300*1.5**((1.4-1)/1.4);actual=300+(ideal-300)/.7
 bars('compressheat','Compression heats air','Imaginary air compressor • pressure ratio 1.5 and γ = 1.4',['Inlet','Ideal discharge','70% efficient'],[300,ideal,actual],'Temperature (K)',fmt='.0f')
 blowers();centrifugal();superenergy()
 bars('supernet','Gross increase is not the net increase','Fictional shaft-energy bookkeeping • compressor demand = 20 kW',['Baseline','Before drive cost','Net boosted'],[180,240,220],'Power (kW)',fmt='.0f')
if __name__=='__main__' and only in ('all','fifth'):batch5()
