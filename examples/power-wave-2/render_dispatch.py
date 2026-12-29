"""Original dispatch lesson graphics, using scenario.json and labelled variants.

Run: python examples/power-wave-2/render_dispatch.py
All prices, operating quantities and plant ratings are fictional teaching inputs.
"""
import json
from pathlib import Path
from render_common import *

scenario = json.loads((Path(__file__).parent / "scenario.json").read_text())
periods = scenario["periods"]
fleet = scenario["fleet"]
hours = np.array([p["startHour"] for p in periods])
duration = np.array([p["endHour"]-p["startHour"] for p in periods])
gross = np.array([p["grossMW"] for p in periods])
wind = np.array([p["windMW"] for p in periods])
solar = np.array([p["solarMW"] for p in periods])
net = gross-wind-solar
maxmw = np.array([u["maxMW"] for u in fleet])
hr = np.array([u["heatRateMMBtuPerMWh"] for u in fleet])
fc = np.array([u["fuelDollarsPerMMBtu"] for u in fleet])*hr
nonfuel = np.array([u["variableNonFuelDollarsPerMWh"] for u in fleet])
cost = fc+nonfuel
schedule=np.array([np.clip(net-maxmw[:i].sum(),0,maxmw[i]) for i in range(len(fleet))])
mwh=schedule @ duration
daily=cost @ mwh
assert np.all(schedule.sum(axis=0)==net)
assert np.allclose(cost,[30,45,65])
assert np.allclose(mwh,[3600,1440,160])
assert gross @ duration == 6960 and net @ duration == 5200 and daily == 183200
colors=[BLUE,GREEN,ORANGE]
names=["Coal","Combined\ncycle","Simple\ncycle"]
def out(f, name): save(f,"dispatch-"+name)
def legend_below(f,a,ncol=3,size=14):
    f.subplots_adjust(bottom=.27)
    a.legend(loc="upper center",bbox_to_anchor=(.5,-.32),fontsize=size,ncol=ncol,handlelength=1.5)
def add_step(a,x,y,**kw): return a.stairs(y,np.r_[x,24],baseline=None,**kw)

# 001: turbine heat recovery
f,a=diagram("Where does the exhaust heat go?","Conceptual gas-fired designs")
label(a,.22,5.53,"Simple cycle",ha="left",bold=True,color=BLUE)
box(a,.2,4.12,1.75,.95,"Fuel + air",BLUE,size=15)
box(a,2.31,4.12,2.26,.95,"Gas turbine",BLUE,size=15)
box(a,5.03,4.12,2.03,.95,"Electricity",GREEN,size=15)
arrow(a,(1.95,4.6),(2.29,4.6),BLUE,2)
arrow(a,(4.59,4.6),(5.01,4.6),GREEN,2)
arrow(a,(3.43,4.10),(3.43,3.54),ORANGE,2)
label(a,3.43,3.27,"Hot exhaust rejected",size=15,color=ORANGE,bold=True)
wire(a,[(.15,2.84),(9.85,2.84)],GRID,1.5)
label(a,.22,2.54,"Combined cycle",ha="left",bold=True,color=BLUE)
box(a,.2,1.41,1.75,.79,"Fuel + air",BLUE,size=15)
box(a,2.31,1.41,2.26,.79,"Gas turbine",BLUE,size=15)
box(a,5.03,1.41,2.03,.79,"Electricity",GREEN,size=15)
arrow(a,(1.95,1.8),(2.29,1.8),BLUE,2)
arrow(a,(4.59,1.8),(5.01,1.8),GREEN,2)
wire(a,[(3.43,1.39),(3.43,.70),(5.02,.70)],ORANGE,2)
arrow(a,(4.86,.7),(5.03,.7),ORANGE,2)
box(a,5.03,.32,2.3,.77,"Steam cycle",ORANGE,size=15)
box(a,7.78,.32,2.02,.77,"Electricity",GREEN,size=15)
arrow(a,(7.35,.7),(7.77,.7),GREEN,2)
label(a,2.58,.17,"Exhaust heat recovered",color=ORANGE,size=14,bold=True)
out(f,"cycles")

f,a=diagram("Efficiency and cost are different","Fictional fleet · energy and fuel costs on consistent HHV basis")
label(a,3.93,5.62,"Thermal efficiency",size=17,bold=True)
label(a,7.58,5.62,"Variable cost",size=17,bold=True)
for i,y in enumerate([4.45,2.85,1.25]):
    label(a,.07,y,names[i],ha="left",size=16,bold=True,color=colors[i])
    eta=3.412/hr[i]*100
    a.add_patch(Rectangle((2.32,y-.3),eta/50*2.3,.6,fc=colors[i]))
    label(a,4.84,y,f"{eta:.1f}%",size=15,ha="left",bold=True)
    a.add_patch(Rectangle((6.28,y-.3),cost[i]/65*1.95,.6,fc=colors[i]))
    label(a,8.40,y,f"${cost[i]:.0f}/MWh",size=15,ha="left",bold=True)
label(a,5,.22,"Combined cycle: most efficient, but not lowest cost here",size=16,color=MUTED)
out(f,"heat-cost")

# 002: identical capacity factor
f,a=chart("Same energy, different schedules","Two illustrative 100 MW units · each delivers 1,200 MWh")
a.stairs([50,50],[0,12,24],baseline=None,color=BLUE,lw=3.3,label="Continuous at 50 MW")
a.stairs([100,0],[0,12,24],baseline=None,color=ORANGE,lw=3.3,linestyle="--",label="100 MW for 12 h")
a.set(xlim=(0,24),ylim=(0,115),xticks=[0,6,12,18,24],yticks=[0,50,100],xlabel="Hour",ylabel="Output (MW)")
legend_below(f,a,2,14)
out(f,"same-factor")

f,a=chart("Capacity factor measures utilization","Fictional fleet · one 24-hour day")
cfs=mwh/(maxmw*24)*100
bars=a.bar(np.arange(3),cfs,width=.60,color=colors)
for x,y,e in zip(range(3),cfs,mwh):
    a.text(x,y+3,f"{y:.1f}%\n{e:,} MWh",ha="center",fontsize=17,color=INK,weight="bold")
a.set(ylim=(0,126),xticks=range(3),xticklabels=names,yticks=[0,25,50,75,100],ylabel="Capacity factor (%)")
out(f,"fleet-factor")

# 003: net vs gross
f,a=chart("Gross demand is not net load","Fictional four-hour averages · solar lowers midday net load")
add_step(a,hours,gross,color=BLUE,lw=3.1,label="Gross load")
add_step(a,hours,net,color=ORANGE,lw=3.1,linestyle="--",label="Net load")
a.fill_between(np.r_[hours,24],np.r_[net,net[-1]],np.r_[gross,gross[-1]],step="post",alpha=.15,color=GREEN)
a.text(17.9,395,"380 MW",ha="center",fontsize=15,color=BLUE,weight="bold")
a.text(17.9,306,"340 MW",ha="center",fontsize=15,color=ORANGE,weight="bold")
a.text(11.5,100,"Wind + solar = 1,760 MWh/day",ha="center",fontsize=15,color=GREEN,weight="bold")
a.set(xlim=(0,24),ylim=(0,425),xticks=[0,4,8,12,16,20,24],yticks=[0,100,200,300,400],xlabel="Hour",ylabel="Load (MW)")
legend_below(f,a,2)
out(f,"net-load")

f,a=chart("Headroom is not a ramp rate","Separate operating variant · 90 MW increase in 10 minutes")
t=np.linspace(0,10,100)
a.plot(t,9*t,c=GREEN,lw=3.1,label="9 MW/min")
a.plot(t,3*t,c=ORANGE,lw=3.1,ls="--",label="3 MW/min")
a.scatter([10,10],[90,30],c=[GREEN,ORANGE],s=65,zorder=5)
a.text(9.8,93,"90 MW",color=GREEN,size=16,weight="bold",ha="right")
a.text(9.8,32,"30 MW",color=ORANGE,size=16,weight="bold",ha="right")
a.set(xlim=(0,10),ylim=(0,105),xticks=[0,2,4,6,8,10],yticks=[0,30,60,90],xlabel="Minutes",ylabel="Extra output (MW)")
legend_below(f,a,2)
out(f,"ramp")

# 004: peaker gap, crossover
f,a=diagram("The last 40 MW needs a source","Fictional evening block · 340 MW net load")
total=net[4]
start=.35
for v,col,n in zip(schedule[:,4],colors,["Coal","Combined cycle","Simple cycle"]):
    w=v/400*9.25
    a.add_patch(Rectangle((start,3.40),w,1.15,fc=col))
    label(a,start+w/2,3.98,f"{v} MW",size=14 if v<60 else 16,color="white",bold=True)
    if n=="Simple cycle": label(a,start+w/2,4.90,"Peaker",size=15,color=col,bold=True)
    else: label(a,start+w/2,4.90,n,size=15,color=col,bold=True)
    start+=w
a.add_patch(Rectangle((start,3.40),60/400*9.25,1.15,facecolor="#d1dae2",edgecolor=MUTED,hatch="//"))
label(a,start+60/400*9.25/2,2.96,"60 MW",size=16,bold=True,color=MUTED)
label(a,start+60/400*9.25/2,2.36,"Unused",size=15,color=MUTED)
label(a,4.15,2.65,"340 MW supplied",size=21,bold=True)
label(a,5,.95,"40 MW × 4 h = 160 MWh",size=22,color=ORANGE,bold=True)
label(a,5,.39,r"At \$65/MWh: \$10,400 variable cost",size=17,color=MUTED)
out(f,"peaker-block")

f,a=chart("Fixed cost versus running cost","Invented equal 100 MW candidates · not investment estimates")
h=np.linspace(0,4000,200)
a.plot(h,4+.0065*h,c=ORANGE,lw=3,label="Simple cycle")
a.plot(h,8+.0045*h,c=GREEN,lw=3,ls="--",label="Combined cycle")
a.scatter([2000],[17],s=72,c=BLUE,zorder=5)
a.axvline(2000,c=BLUE,lw=2,ls=":")
a.annotate("2,000 h\n$17 million",(2000,17),(900,22),fontsize=16,color=BLUE,weight="bold",
           arrowprops=dict(arrowstyle="->",color=BLUE,lw=2))
a.set(xlim=(0,4000),ylim=(0,33),xticks=[0,1000,2000,3000,4000],yticks=[0,10,20,30],xlabel="Annual full-output hours",ylabel="Annual cost ($m)")
legend_below(f,a,2)
out(f,"peaker-crossing")

# 005: merit order, dispatch schedule
f,a=chart("The marginal unit serves the next MW","Fictional thermal merit order · step widths show capacity")
for i in range(3):
    start=maxmw[:i].sum(); a.add_patch(Rectangle((start,0),maxmw[i],cost[i],fc=colors[i],alpha=.85))
    a.text(start+maxmw[i]/2,cost[i]/2,f"{names[i]}\n${cost[i]}/MWh",color="white",ha="center",va="center",fontsize=16,weight="bold")
a.plot([340,340],[65,75],c=INK,lw=2.5,ls="--"); a.text(334,71,"340 MW",ha="right",fontsize=17,weight="bold")
a.set(xlim=(0,400),ylim=(0,76),xticks=[0,150,300,400],yticks=[0,30,45,65],xlabel="Cumulative capacity (MW)",ylabel="Variable cost ($/MWh)")
out(f,"stack")

f,a=chart("The simplified 24-hour dispatch","Fictional thermal output after available wind and solar")
bottom=np.zeros(6)
for i in range(3):
    a.bar(hours,schedule[i],width=4,align="edge",bottom=bottom,color=colors[i],edgecolor=BG,lw=.9,label=names[i].replace("\n"," "))
    bottom+=schedule[i]
a.set(xlim=(0,24),ylim=(0,380),xticks=[0,4,8,12,16,20,24],yticks=[0,100,200,300],xlabel="Hour",ylabel="Thermal output (MW)")
legend_below(f,a,3,13)
out(f,"schedule")

# 006: minimum stable output, commitment timing
f,a=chart("Minimum output changes dispatch","Separate variant · 160 MW remaining demand")
for i,(c,cc) in enumerate([(150,10),(120,40)]):
    a.bar(i,c,color=BLUE,width=.58)
    a.bar(i,cc,bottom=c,color=GREEN,width=.58)
    a.text(i,c/2,f"Coal\n{c} MW",color="white",ha="center",va="center",weight="bold",fontsize=17)
    if cc==10:
        a.annotate("10 MW CC",(i,c+cc/2),(i,169),ha="center",va="bottom",color=GREEN,fontsize=14,weight="bold",arrowprops=dict(arrowstyle="-",color=GREEN,lw=1.5))
    else: a.text(i,c+cc/2,f"{cc} MW CC",color="white",ha="center",va="center",weight="bold",fontsize=15)
f.subplots_adjust(bottom=.2)
a.set(xlim=(-.65,1.65),ylim=(0,190),ylabel="Output (MW)",xticks=[0,1],xticklabels=["Unconstrained","40 MW CC minimum"])
a.text(1,176,"CC: combined cycle",ha="center",color=GREEN,weight="bold",fontsize=14)
out(f,"minimum")

f,a=diagram("Minimum up-time changes the schedule","Separate peaker variant · eight-hour minimum operation")
xs=[1.75,4.43,7.11]
for i,t in enumerate(["12–16","16–20","20–24"]): label(a,xs[i]+1.22,5.46,t,size=17,bold=True)
for j, vals in enumerate([[20,40,0],[0,40,20]]):
    y=3.32-j*2.0; label(a,.45,y+.64,"A" if j==0 else "B",color=INK,size=22,bold=True)
    for i,v in enumerate(vals):
        color=ORANGE if v else MUTED; fill="#ffffff" if v else "#e2e8ee"
        box(a,xs[i],y,2.45,1.28,f"{v} MW\n"+("ONLINE" if v else "OFF"),color,fill,size=16)
label(a,5,.43,"Both: +80 MWh peaker output; +$4,600 modeled cost",size=16,color=MUTED,bold=True)
out(f,"commitment")

# 007: layered response, triangular bridge
f,a=diagram("Balancing uses overlapping controls","Illustrative timescales · actual sequence varies")
layers=[("Inherent / fast response","Limits the initial deviation",BLUE),("Primary response","Arrests frequency change",GREEN),
        ("Regulation / AGC","Corrects remaining imbalance",PURPLE),("Dispatch / replacement","Sustains output, restores reserves",ORANGE)]
for i,(name,task,col) in enumerate(layers):
    y=4.95-i*1.27
    box(a,.2,y,4.62,.86,name,col,size=16)
    label(a,5.06,y+.43,task,ha="left",color=MUTED,size=15)
    if i<3: arrow(a,(2.52,y),(2.52,y-.37),MUTED,2)
label(a,5,.27,"Subseconds → seconds → minutes → longer",size=16,bold=True)
out(f,"balancing-layers")

f,a=chart("Fast response bridges a slower ramp","Separate 20 MW step variant · gas adds 3 MW/min")
t=np.linspace(0,10,300)
gas=np.minimum(3*t,20); battery=20-gas
a.plot(t,gas,color=ORANGE,lw=3,label="Extra peaker")
a.plot(t,battery,color=BLUE,lw=3,ls="--",label="Battery")
a.fill_between(t,0,battery,color=BLUE,alpha=.15)
a.axhline(20,color=GREEN,lw=2,ls=":",label="Total response")
a.axvline(20/3,color=MUTED,lw=1.6,ls=":")
a.text(6.78,9,"6.67 min",size=15,color=MUTED,weight="bold")
a.text(.55,9.2,"1.11 MWh",size=15,weight="bold",color=BLUE)
a.set(xlim=(0,10),ylim=(0,24),xticks=[0,2,4,6,8,10],yticks=[0,10,20],xlabel="Minutes",ylabel="Additional output (MW)")
legend_below(f,a,3,13)
out(f,"balance-response")

# 008: reserve response, cost
f,a=chart("Reserve needs speed and endurance","Invented test: 50 MW by minute ten, hold another 30")
t=np.linspace(0,40,300);gas=np.minimum(3*t,30); battery=np.full_like(t,20); total=gas+battery
a.plot(t,gas,color=ORANGE,lw=3,label="Peaker")
a.plot(t,battery,color=BLUE,lw=3,ls="--",label="Battery")
a.plot(t,total,color=GREEN,lw=3,ls="-.",label="Combined")
a.axvline(10,color=MUTED,lw=2,ls=":")
a.text(10.65,51.8,"50 MW by 10 min",size=15,color=GREEN,weight="bold")
a.text(24,9,"Battery: 13.33 MWh",size=15,color=BLUE,weight="bold",ha="center")
a.set(xlim=(0,40),ylim=(0,58),xticks=[0,10,20,30,40],yticks=[0,20,30,50],xlabel="Minutes after call",ylabel="Additional output (MW)")
legend_below(f,a,3)
out(f,"reserve-response")

f,a=diagram("Making room for operating reserve","Separate 200 MW net-load variant · output in MW")
for i,(vals,y,desc) in enumerate([([150,50,0],3.90,"Baseline"),([130,50,20],1.68,"With reserve")]):
    label(a,.02,y+.91,desc,size=16,bold=True,ha="left")
    start=.05
    for j,v in enumerate(vals):
        if not v: continue
        w=v/200*6.65
        a.add_patch(Rectangle((start,y-.20),w,.90,facecolor=colors[j]))
        label(a,start+w/2,y+.25,str(v),size=16,color="white",bold=True)
        start+=w
    label(a,8.36,y+.31,"10 MW" if i==0 else "50 MW",size=21,color=ORANGE if i==0 else GREEN,bold=True)
    label(a,8.36,y-.21,"qualifying\nresponse",size=13,color=MUTED)
label(a,.15,.88,"Coal",ha="left",color=BLUE,bold=True,size=15)
label(a,2.4,.88,"Combined cycle",ha="left",color=GREEN,bold=True,size=15)
label(a,5.4,.88,"Peaker",ha="left",color=ORANGE,bold=True,size=15)
label(a,5,.24,"Extra variable cost: $700/hour",size=19,bold=True)
out(f,"reserve-cost")

# Recompute and validate the numeric anchors used in the chapter text.
assert np.isclose(3.412/7.5*100,45.493333333)
assert np.isclose(4e6/(100*8760*.10),45.6621004566)
assert np.isclose(4e6/(100*8760*.50),9.1324200913)
assert np.isclose(gross @ duration /24/380, .7631578947)
assert np.isclose(net @ duration /24/340, .6372549019)
assert (4e6/(65-45)/100)==2000
assert 4e6+65*2000*100==17e6
assert cost @ schedule[:,4]==13850
assert 30*(65-45)==600
assert np.isclose(daily/(net @ duration),35.23076923)
assert 4*(10+10+30)*(45-30)==3000
assert daily+80*(65-45)+3000==187800
assert np.isclose(.5*20*(20/3)/60,1.1111111111)
assert np.isclose(20*40/60,13.3333333333)
assert 20*(65-30)==700
print("Verified baseline and dispatch-lesson numerical anchors.")
