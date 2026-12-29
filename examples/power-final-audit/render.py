"""Original teaching illustrations for the final Power Grids integration audit.
All data are illustrative unless explicitly labelled historical.
Run from any directory with matplotlib and numpy installed.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#102033'; FG='#f2f6fa'; MUT='#bacbdc'; GRID='#3a5269'; BLUE='#70b8f4'; TEAL='#4bd1b7'; AMBER='#ffd180'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':16,'text.parse_math':False,'text.color':FG,'axes.labelcolor':FG,'xtick.color':FG,'ytick.color':FG,'axes.edgecolor':GRID,'axes.facecolor':BG,'figure.facecolor':BG,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
def fig(title,sub,h=6.6):
    f=plt.figure(figsize=(10,h),dpi=120)
    f.text(.055,.94,title,fontsize=24,fontweight='bold',va='top')
    f.text(.055,.865,sub,fontsize=14,color=MUT,va='top')
    return f
def finish(f,name,foot='Illustrative teaching example · not equipment specifications'):
    f.text(.055,.035,foot,fontsize=12,color=MUT,va='bottom')
    f.savefig(OUT/f'audit-{name}.png',dpi=120,facecolor=BG)
    plt.close(f)
def bars(name,title,sub,labels,vals,unit,fmt=lambda x:f'{x:g}',foot=None,colors=None):
    f=fig(title,sub); ax=f.add_axes([.27,.20,.64,.56])
    y=np.arange(len(vals))
    ax.barh(y,vals,color=colors or [BLUE,TEAL,AMBER,BLUE,TEAL][:len(vals)],height=.54)
    ax.set_yticks(y,labels);ax.invert_yaxis()
    ax.set_xlim(0,max(vals)*1.32);ax.set_xlabel(unit,labelpad=12)
    ax.xaxis.grid(True,color=GRID,alpha=.5);ax.set_axisbelow(True);ax.tick_params(length=0)
    for j,v in enumerate(vals):ax.text(v+max(vals)*.025,j,fmt(v),va='center',fontsize=17,fontweight='bold')
    finish(f,name,foot or 'Illustrative teaching example · calculated from lesson assumptions')
def flow(name,title,sub,nodes,foot='Conceptual system · simplified, not a construction or operating drawing'):
    f=fig(title,sub,h=8.0); ax=f.add_axes([.055,.10,.89,.68]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
    n=len(nodes);step=.95/n;h=min(.145,step*.78);xx=.05;ww=.90
    for i,(head,body) in enumerate(nodes):
        y=.975-(i+.5)*step
        rect=FancyBboxPatch((xx,y-h/2),ww,h,boxstyle='round,pad=.01,rounding_size=.018',facecolor='#203c55',edgecolor=TEAL if i==n-1 else GRID,linewidth=1.7)
        ax.add_patch(rect);ax.text(.075,y+.021,head,fontsize=16,fontweight='bold',va='center');ax.text(.075,y-.027,body,fontsize=15,color=MUT,va='center')
        if i<n-1:ax.annotate('',xy=(.5,y-step+h/2+.008),xytext=(.5,y-h/2-.008),arrowprops=dict(arrowstyle='-|>',color=TEAL,lw=2))
    finish(f,name,foot)
# Flux and voltage: phase relationship, arbitrary sign with indicated orientation.
f=fig('Flux is not voltage','Normalized signals from an ideal rotating loop')
ax=f.add_axes([.12,.22,.80,.51]);x=np.linspace(0,360,361);rad=np.deg2rad(x)
ax.plot(x,np.cos(rad),lw=3,color=BLUE,label='Flux');ax.plot(x,np.sin(rad),lw=3,color=TEAL,label='Induced voltage')
ax.axhline(0,lw=1,color=GRID);ax.set_xticks([0,90,180,270,360]);ax.set_yticks([-1,0,1]);ax.set_xlabel('Rotation (degrees)');ax.grid(color=GRID,alpha=.4)
ax.legend(loc='upper center',bbox_to_anchor=(.5,1.20),ncol=2,frameon=False,labelcolor=FG,fontsize=15)
finish(f,'em-flux','Ideal uniform field and fixed rotation speed · normalized amplitudes')
flow('em-energy','Where the generator energy comes from','The field couples mechanical and electrical systems',[
 ('Mechanical driver','Turbine supplies shaft work'),('Rotating magnetic linkage','Changing flux induces an emf'),('Loaded circuit','Current transfers electrical energy to load'),('Opposing torque and losses','Driver must supply the load and losses')])
bars('copper-area','Same resistance, different area','100 m conductors · equal temperature',['Copper','Aluminum'],[100,100*2.65/1.72],'Cross-sectional area (mm²)',lambda x:f'{x:.0f}')
bars('copper-mass','Equal resistance, different mass','100 m conductors · conductor metal only',['Copper','Aluminum'],[89.6,(100*2.65/1.72)*1e-6*100*2760],'Mass (kg)',lambda x:f'{x:.1f}')
bars('renewable-cost','Spread the same cost over output','100 MW each · $12m/year fixed cost',['Solar · 25% CF','Wind · 40% CF'],[12e6/(100*8760*.25),12e6/(100*8760*.40)],'Simplified average cost ($/MWh)',lambda x:f'${x:.2f}')
bars('renewable-value','Timing changes the revenue','100 MWh each · two equal-duration intervals',['80 low / 20 high','20 low / 80 high'],[3600,8400],'Total energy revenue ($)',lambda x:f'${x:,.0f}',foot='Fictional energy prices: $20/MWh low interval, $100/MWh high interval')
bars('battery-duration','Power and runtime are separate','228 MWh delivered above the reserve floor',['100 MW','50 MW','25 MW'],[2.28,4.56,9.12],'Hours at constant output',lambda x:f'{x:.2f} h')
flow('battery-cycle','Storage trades time for energy loss','90% round-trip efficiency · fictional prices',[
 ('Charge','100 MWh × $30 = $3,000'),('Round trip','10 MWh lost over the complete cycle'),('Discharge','90 MWh × $60 = $5,400'),('Gross energy margin','$2,400 before other costs')])
f=fig('Fuel and electricity interact','Conceptual supply paths, not a map',h=8); ax=f.add_axes([.05,.10,.90,.68]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
def node(x,y,w,h,title,sub):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.01',facecolor='#203c55',edgecolor=GRID,linewidth=1.5));ax.text(x+.025,y+h*.66,title,fontsize=16,fontweight='bold');ax.text(x+.025,y+h*.25,sub,fontsize=14,color=MUT)
def arrow(x1,y1,x2,y2):
 ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color=TEAL,lw=2))
node(.05,.81,.90,.15,'Gas imports','Pipeline deliveries and LNG terminals')
node(.05,.57,.90,.15,'Gas network and storage','Flows, inventory and withdrawal limits')
node(.05,.30,.42,.16,'Direct gas use','Buildings and industry')
node(.53,.30,.42,.16,'Gas generation','Fuel becomes electricity')
node(.53,.04,.42,.16,'Power network','Electricity exchanges')
arrow(.5,.81,.5,.72);arrow(.5,.57,.26,.46);arrow(.5,.57,.74,.46);arrow(.74,.30,.74,.20)
finish(f,'europe-flow','Conceptual energy paths · networks have different physical limits')
f=fig('One winter affects the next','Same 100-unit storage capacity and 90-unit target');ax=f.add_axes([.25,.20,.66,.49])
start=[20,45];fill=[70,45];ax.barh([0,1],start,color=BLUE,label='End of winter');ax.barh([0,1],fill,left=start,color=TEAL,label='Net refill');ax.barh([0,1],[10,10],left=[90,90],color=GRID,label='Unused')
for i,(a,b) in enumerate(zip(start,fill)):
 ax.text(a/2,i,str(a),ha='center',va='center',color=BG,fontweight='bold');ax.text(a+b/2,i,str(b),ha='center',va='center',color=BG,fontweight='bold')
ax.set_yticks([0,1],['Cold winter','Mild winter']);ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('Energy inventory (fictional units)');ax.legend(loc='upper center',bbox_to_anchor=(.5,1.10),ncol=3,frameon=False,labelcolor=FG,fontsize=12);finish(f,'europe-refill')
flow('cooling-loop','Heat follows a complete path','Liquid transports heat; it does not destroy it',[
 ('Chip and heat spreader','Electrical input becomes heat'),('Cold plate and coolant','Fluid absorbs heat and warms'),('Distribution and heat exchanger','Equipment loop transfers heat to facility loop'),('Heat rejection','Dry cooler, tower or chiller rejects heat outdoors')])
bars('cooling-flow','Temperature rise changes required flow','100 kW heat transfer · water near room temperature',['5 °C rise','10 °C rise','20 °C rise'],[100*60/(4.18*5),100*60/(4.18*10),100*60/(4.18*20)],'Approximate water flow (L/min)',lambda x:f'{x:.0f}')
f=fig('Useful compute needs a whole system','Each resource supports the intended workload',h=7.2);ax=f.add_axes([.05,.13,.90,.65]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
for i,(x,y,title,sub) in enumerate([(0.04,.72,'Accelerators','Parallel arithmetic'),(.53,.72,'Memory','Local data access'),(.04,.39,'Network fabric','Data exchange'),(.53,.39,'Storage','Data and checkpoints'),(.04,.06,'Power','Energy delivery'),(.53,.06,'Cooling','Heat removal')]):
 ax.add_patch(FancyBboxPatch((x,y),.43,.23,boxstyle='round,pad=.015',facecolor='#203c55',edgecolor=TEAL if i>=4 else GRID))
 ax.text(x+.025,y+.15,title,fontsize=16,fontweight='bold');ax.text(x+.025,y+.065,sub,fontsize=13,color=MUT)
finish(f,'ai-system','Complementary resources · not a facility layout')
bars('ai-bottleneck','The first limit determines capacity','Fictional hall with 120 kW racks',['Electrical','Cooling','Workload fabric'],[100,80,70],'Supported racks',lambda x:f'{x:.0f}',colors=[BLUE,BLUE,TEAL])
f=fig('Efficiency has a break-even volume','Old energy: 10 × 100 = 1,000 units; new intensity = 4')
ax=f.add_axes([.13,.20,.78,.54]);q=np.linspace(0,320,321);ax.plot(q,4*q,color=TEAL,lw=3);ax.axhline(1000,color=AMBER,ls='--',lw=2,label='Original energy');ax.scatter([250],[1000],s=120,color=AMBER,zorder=4);ax.annotate('250 requests',xy=(250,1000),xytext=(150,1200),arrowprops={'arrowstyle':'->','color':FG},color=FG);ax.set_xlabel('Requests');ax.set_ylabel('Energy units');ax.grid(color=GRID,alpha=.35);ax.set_ylim(0,1400);ax.legend(loc='upper left',frameon=False,labelcolor=FG,fontsize=13);finish(f,'jevons-threshold')
bars('jevons-counterfactual','Compare against the right baseline','Fictional energy use with and without an upgrade',['Original','With upgrade','No upgrade*'],[1000,1200,2000],'Energy units',lambda x:f'{x:,.0f}',foot='*Assumed counterfactual, not an observed outcome')
flow('fuel-chain','Civilian nuclear fuel life cycle','Commercial stages — no processing details',[
 ('Material recovery','Recover uranium-bearing material'),('Fuel preparation','Qualified specialist services'),('Fabrication','Qualified civilian reactor fuel'),('Licensed reactor use','Heat for electricity generation'),('Interim storage and disposition','Continuing regulated stewardship')],foot='Conceptual supply chain · different reactor designs have different pathways')
bars('fuel-capacity','Upstream supply is not finished fuel','Abstract equivalent delivery units by the deadline',['Material','Preparation','Fabrication'],[10,8,6],'Equivalent delivery capacity',lambda x:f'{x:.0f}',foot='Fictional accounting units · not physical fuel quantities')
bars('uranium-origin','Where delivered uranium originated','US civilian reactor owners/operators · 2025',['Canada','Kazakhstan','Australia','United States','Other'],[32,28,15,7,18],'Share of deliveries (%)',lambda x:f'{x:.0f}%',foot='EIA 2025 Uranium Marketing Annual Report · rounded shares; other by difference')
f=fig('Contracted material cushions a price shock','80,000 lb fixed at $50; 20,000 lb unpriced');ax=f.add_axes([.25,.20,.66,.53]);ax.barh([0,1],[4,4],color=BLUE,label='Fixed material');ax.barh([0,1],[1,2],left=[4,4],color=TEAL,label='Repriced portion');ax.set_yticks([0,1],['At $50/lb','At $100/lb']);ax.invert_yaxis();ax.set_xlim(0,7);ax.set_xlabel('Material cost ($ millions)')
for j,v in enumerate([5,6]):ax.text(v+.1,j,f'${v}m',va='center',fontweight='bold')
ax.legend(loc='upper center',bbox_to_anchor=(.5,1.18),ncol=2,frameon=False,labelcolor=FG,fontsize=13);finish(f,'uranium-contract')
f=fig('Fixed cost dilution has a limit','One facility · $1m fixed cost and $30 variable per unit');ax=f.add_axes([.15,.20,.74,.55]);q=np.linspace(10000,100000,200);ax.plot(q/1000,1e6/q+30,color=TEAL,lw=3);ax.axhline(30,color=AMBER,ls='--',label='Variable cost');ax.scatter([10,50,100],[130,50,40],color=BLUE,s=80,zorder=3)
for x,y in [(10,130),(50,50),(100,40)]:ax.annotate(f'${y}',(x,y),xytext=(0,9),textcoords='offset points',ha='center',fontsize=14)
ax.set_xlabel('Annual output (thousand units)');ax.set_ylabel('Average cost ($/unit)');ax.set_ylim(0,155);ax.grid(color=GRID,alpha=.35);ax.legend(frameon=False,labelcolor=FG);finish(f,'scale-cost')
f=fig('Adding capacity can raise average cost','Two identical plants · $1m fixed cost each');ax=f.add_axes([.15,.20,.75,.55]);q1=np.linspace(25000,100000,130);q2=np.linspace(100001,200000,130);ax.plot(q1/1000,1e6/q1+30,color=BLUE,lw=3,label='One plant');ax.plot(q2/1000,2e6/q2+30,color=TEAL,lw=3,label='Two plants');ax.plot([100,100],[40,50],color=AMBER,ls='--',lw=2);ax.scatter([100,101,200],[40,2e6/101000+30,40],color=AMBER,s=65,zorder=3);ax.set_ylim(25,75);ax.set_xlabel('Annual output (thousand units)');ax.set_ylabel('Average cost ($/unit)');ax.grid(color=GRID,alpha=.35);ax.legend(frameon=False,labelcolor=FG);finish(f,'scale-step')
