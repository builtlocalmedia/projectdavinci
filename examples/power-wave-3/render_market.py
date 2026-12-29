"""Regenerate original wholesale-power teaching figures.

All numerical inputs are illustrative, not tariffs or operating data. No
external data/artwork is used. Run with Python 3, matplotlib and numpy:
    python examples/power-wave-3/render_market.py
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "power-wave-2"))
from render_common import (chart, diagram, label, wire, arrow, box, BG, INK,
                           BLUE, ORANGE, GREEN, PURPLE, MUTED, GRID, OUT)
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams["text.parse_math"] = False  # dollar signs are currency, not TeX


def save(fig, name):
    fig.savefig(OUT / f"wave3-market-{name}.png", dpi=144)
    plt.close(fig)


def footer(ax, text, y=.22):
    label(ax, 5, y, text, size=13, color=MUTED)


# Primary: marginal offer and simple two-node diagram.
fig, ax = chart("The marginal offer sets price", "Fictional single-node fleet; costs are per MWh")
for left, width, cost, c, name in [(0,150,30,BLUE,"Coal"),(150,150,45,GREEN,"Gas"),(300,100,65,ORANGE,"Peaker")]:
    ax.bar(left+width/2,cost,width=width,align="center",color=c,alpha=.20,edgecolor=c,linewidth=2)
    ax.hlines(cost,left,left+width,colors=c,linewidth=3)
    ax.text(left+width/2,cost/2,name,ha="center",color=c,weight="bold",fontsize=16)
ax.axvline(180,color=INK,ls="--",lw=2)
ax.plot(180,45,"o",color=INK,ms=9)
ax.annotate("180 MW demand\n$45/MWh",(180,45),xytext=(226,52),
            ha="center",fontsize=15,arrowprops=dict(arrowstyle="->",color=INK))
ax.set(xlim=(0,410),ylim=(0,75),xlabel="Available output (MW)",ylabel="Offer ($/MWh)",xticks=[0,150,300,400])
save(fig,"primary-stack")

fig,ax=diagram("One system, two prices","Fictional lossless two-node grid; one hour")
box(ax,.35,3.25,3.1,1.35,"A: coal\n120 MW",BLUE)
box(ax,6.55,3.25,3.1,1.35,"B: gas\n60 MW",GREEN)
arrow(ax,(3.55,3.93),(6.45,3.93),ORANGE)
label(ax,5,4.42,"120 MW limit",size=16,color=ORANGE,bold=True)
label(ax,1.9,2.8,"$30/MWh",size=18,color=BLUE,bold=True)
label(ax,8.1,2.8,"$45/MWh",size=18,color=GREEN,bold=True)
arrow(ax,(8.1,2.45),(8.1,1.65),GREEN)
box(ax,6.55,.55,3.1,1.0,"Load 180 MW",INK,size=15)
save(fig,"primary-network")

# Settlement: timeline plus signed charges.
fig,ax=diagram("Two markets, one delivered hour","Financial schedule followed by a signed deviation")
box(ax,.2,3.75,2.85,1.3,"Day-ahead\n100 MWh",BLUE,size=16)
box(ax,3.58,3.75,2.85,1.3,"Real time\n110 MWh",GREEN,size=16)
box(ax,6.95,3.75,2.85,1.3,"Metered use\n110 MWh",PURPLE,size=15)
for x in [3.1,6.48]: arrow(ax,(x,4.4),(x+.44,4.4),INK)
label(ax,1.63,3.25,"$40/MWh",size=15,color=BLUE)
label(ax,5,3.25,"$100/MWh",size=15,color=GREEN)
box(ax,.45,1.05,4.1,1.2,"100 × $40\n= $4,000",BLUE,size=17)
box(ax,5.45,1.05,4.1,1.2,"(110 − 100) × $100\n= $1,000",GREEN,size=16)
label(ax,5,.55,"Total energy charge = $5,000",size=19,bold=True)
save(fig,"settlement-timeline")

fig,ax=chart("A signed deviation changes cost","Day-ahead commitment: $4,000; RT: $100/MWh")
x=np.arange(3); da=[4000]*3; rt=[1000,0,-1000]; total=[5000,4000,3000]
ax.bar(x-.25,da,.24,color=BLUE,label="Day-ahead")
ax.bar(x,rt,.24,color=ORANGE,label="Real time")
ax.bar(x+.25,total,.24,color=GREEN,label="Net cost")
ax.axhline(0,color=INK,lw=1)
for xx,v in zip(x,total): ax.text(xx+.25,v+140,f"${v:,}",ha="center",size=14,color=GREEN,weight="bold")
for xx,v in zip(x,rt):
    ax.text(xx,v+(90 if v>=0 else -90),f"${v:,}",ha="center",va="bottom" if v>=0 else "top",size=12,color=ORANGE)
ax.set(xticks=x,xticklabels=["110 MWh","100 MWh","90 MWh"],ylim=(-1650,6000),ylabel="Buyer cost ($)")
ax.legend(loc="upper center",bbox_to_anchor=(.5,1.10),ncol=3,fontsize=12)
save(fig,"settlement-ledger")

# Pricing: additive components and demand-charge example.
fig,ax=chart("Location changes energy price","Fictional A reference: marginal loss = $0")
x=np.arange(2)
ax.bar(x,[30,30],.52,color=BLUE,label="Reference energy")
ax.bar(x,[0,15],.52,bottom=[30,30],color=ORANGE,label="Congestion")
for i,v in enumerate([30,45]): ax.text(i,v+1.8,f"${v}/MWh",ha="center",weight="bold",fontsize=17)
ax.text(1,37.5,"+$15",ha="center",color="white",weight="bold",size=17)
ax.set(ylim=(0,56),xticks=x,xticklabels=["Node A","Node B"],ylabel="Price ($/MWh)")
ax.legend(loc="upper left",fontsize=13)
save(fig,"pricing-components")

fig,ax=diagram("Same 5 kWh saved","Illustrative retail tariff: $0.08/kWh and $12/kW")
box(ax,.25,3.44,4.55,1.6,"Cut 20 kW at peak\nfor 15 minutes",BLUE,size=16)
box(ax,5.2,3.44,4.55,1.6,"Cut 20 kW off-peak\nfor 15 minutes",PURPLE,size=16)
for x in [2.53,7.47]: arrow(ax,(x,3.38),(x,2.98),INK)
label(ax,2.53,2.55,"$0.40 energy",size=17)
label(ax,2.53,1.95,"+$240 demand",size=17,color=GREEN,bold=True)
label(ax,7.47,2.55,"$0.40 energy",size=17)
label(ax,7.47,1.95,"+$0 demand",size=17,color=GREEN,bold=True)
label(ax,2.53,1.15,"$240.40 total",size=22,color=BLUE,bold=True)
label(ax,7.47,1.15,"$0.40 total",size=22,color=PURPLE,bold=True)
footer(ax,"Peak is assumed to fall by the full 20 kW.")
save(fig,"pricing-retail")

# Marginal cost: fuel sensitivity and congestion ledger.
fig,ax=chart("Fuel price becomes power cost","Illustrative constant heat rates; net electrical output")
p=np.array([0,5,7,10])
ax.plot(p,7.5*p+7.5,color=GREEN,lw=3,label="Combined cycle")
ax.plot(p,12*p+5,color=ORANGE,lw=3,label="Simple cycle")
for v in [5,7]:
    for cost,c in [(7.5*v+7.5,GREEN),(12*v+5,ORANGE)]:
        ax.plot(v,cost,'o',color=c,ms=7)
        ax.text(v+.14,cost+3,f"${cost:.0f}",fontsize=14,color=c)
ax.set(xlim=(0,10),ylim=(0,135),xlabel="Gas fuel price ($/MMBtu)",ylabel="Cost ($/MWh)")
ax.legend(loc="upper left",fontsize=13)
save(fig,"marginal-heat")

fig,ax=diagram("Congestion settlement ledger","Fictional lossless two-node system; one hour")
box(ax,.6,4.25,8.8,1.02,"Load pays 180 × $45 = $8,100",INK,size=19)
arrow(ax,(5,4.17),(5,3.75),INK)
box(ax,.4,2.35,4.4,1.32,"Generators receive\n$3,600 + $2,700",BLUE,size=17)
box(ax,5.2,2.35,4.4,1.32,"Congestion surplus\n$1,800",ORANGE,size=17)
label(ax,2.6,1.85,"$6,300",size=22,bold=True,color=BLUE)
label(ax,7.4,1.85,"120 × ($45 − $30)",size=16,bold=True,color=ORANGE)
label(ax,5,.9,"Additional production cost from constraint: $450",size=16,bold=True)
footer(ax,"Production cost and congestion surplus are different measures.")
save(fig,"marginal-surplus")

# Ancillary products and opportunity cost.
fig,ax=diagram("Reliability is more than MWh","Distinct services; not an operating response sequence")
rows=[("Energy","Meet present load",BLUE),("Regulation","Adjust small imbalances",GREEN),
      ("Reserves","Standby for larger changes",ORANGE),
      ("Voltage support","Maintain voltage conditions",PURPLE),
      ("Black start","Support restoration",INK)]
for i,(a,b,c) in enumerate(rows):
    y=5.05-i*1.04
    box(ax,.25,y,3.55,.75,a,c,size=15)
    label(ax,4.12,y+.375,b,size=16,ha="left")
save(fig,"ancillary-jobs")

fig,ax=chart("Readiness changes dispatch","Illustrative one-hour demand of 300 MW")
x=np.arange(2); coal=np.array([150,150]); gas=np.array([150,130]); peaker=np.array([0,20])
ax.bar(x,coal,.5,color=BLUE,label="Coal")
ax.bar(x,gas,.5,bottom=coal,color=GREEN,label="Gas")
ax.bar(x,peaker,.5,bottom=coal+gas,color=ORANGE,label="Peaker")
ax.set(ylim=(0,360),xticks=x,xticklabels=["No reserve","20 MW reserve"],ylabel="Energy output (MW)")
for i,(a,b,c) in enumerate(zip(coal,gas,peaker)):
    label(ax,i,a/2,str(a),color="white",size=15,bold=True)
    label(ax,i,a+b/2,str(b),color="white",size=15,bold=True)
    if c: label(ax,i,a+b+c/2,str(c),color="white",size=13,bold=True)
label(ax,0,319,"$11,250",color=INK,size=16,bold=True)
label(ax,1,319,"$11,650",color=INK,size=16,bold=True)
ax.legend(loc="upper center",bbox_to_anchor=(.5,1.10),ncol=3,fontsize=12)
save(fig,"ancillary-opportunity")

# Negative prices: time-dependent decision and stack.
fig,ax=chart("The cost of staying online","Fictional plant: 50 MW, net loss $2,000/hour")
ax.plot([0,1,2,3,4],[0,2000,4000,6000,8000],color=ORANGE,lw=3,marker="o",label="Running loss")
ax.axhline(6000,color=BLUE,lw=2,ls="--",label="Shutdown/start cost")
ax.annotate("Equal at 3 hours",(3,6000),(2.55,7100),ha="center",fontsize=15,
            arrowprops=dict(arrowstyle="->",color=INK))
ax.set(xlim=(0,4.15),ylim=(0,9000),xticks=[0,1,2,3,4],xlabel="Duration of low-price period (h)",ylabel="Avoidable expense ($)")
ax.legend(loc="upper left",fontsize=13)
save(fig,"negative-restart")

fig,ax=chart("The marginal offer can be negative","Fictional $15/MWh production-linked payment")
ax.bar(20,-15,width=40,color=BLUE,alpha=.32,edgecolor=BLUE,linewidth=2)
ax.bar(70,10,width=60,color=GREEN,alpha=.32,edgecolor=GREEN,linewidth=2)
ax.hlines(-15,0,40,color=BLUE,lw=3)
ax.hlines(10,40,100,color=GREEN,lw=3)
ax.axhline(0,color=INK,lw=1)
for x,y,c in [(30,-15,BLUE),(50,10,GREEN)]:
    ax.axvline(x,color=c,ls="--",lw=1.6)
    ax.plot(x,y,'o',color=c,ms=8)
ax.annotate("30 MW: −$15",(30,-15),(11,-7),fontsize=14,color=BLUE,arrowprops=dict(arrowstyle="->",color=BLUE))
ax.annotate("50 MW: +$10",(50,10),(63,15),fontsize=14,color=GREEN,arrowprops=dict(arrowstyle="->",color=GREEN))
ax.set(xlim=(0,100),ylim=(-22,20),xticks=[0,40,100],xlabel="Available output (MW)",ylabel="Offer ($/MWh)")
save(fig,"negative-offers")

# Capacity: period versus actual operation and financial accounting.
fig,ax=diagram("Capacity and energy are different","One possible forward-capacity procurement design")
for x,t,c in [(0.15,"Before\ndelivery",BLUE),(3.58,"Delivery\nperiod",PURPLE),(7,"Production\ninterval",GREEN)]:
    box(ax,x,3.65,2.85,1.32,t,c,size=17)
for x in [3.1,6.53]: arrow(ax,(x,4.3),(x+.4,4.3),INK)
label(ax,1.58,3.1,"Arrange qualified",size=14)
label(ax,1.58,2.65,"future MW",size=15,bold=True,color=BLUE)
label(ax,5,3.1,"Meet commitment",size=14)
label(ax,5,2.65,"when required",size=15,bold=True,color=PURPLE)
label(ax,8.43,3.1,"Generate actual",size=14)
label(ax,8.43,2.65,"MWh",size=15,bold=True,color=GREEN)
box(ax,.4,.72,5.9,1.05,"Capacity payment: qualifying MW",PURPLE,size=15)
box(ax,6.58,.72,3.05,1.05,"Energy payment:\nMWh",GREEN,size=14)
save(fig,"capacity-timeline")

fig,ax=chart("Two revenue streams","Illustrative 30-day ledger; before fixed costs")
x=np.arange(4)
v=[390000,-270000,150000,270000]
ax.bar(x,v,.53,color=[BLUE,ORANGE,PURPLE,GREEN])
ax.axhline(0,color=INK,lw=1)
for i,val in enumerate(v): ax.text(i,val+(13000 if val>=0 else -13000),f"${val/1000:.0f}k",ha="center",va="bottom" if val>=0 else "top",weight="bold",size=15)
ax.set(ylim=(-340000,470000),xticks=x,xticklabels=["Energy\nreceipt","Variable\ncost","Capacity\nreceipt","Net\ncontribution"],ylabel="")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x,p:f"${x/1000:.0f}k"))
save(fig,"capacity-ledger")

# PPA: structural diagram and revenue comparison.
fig,ax=diagram("Physical versus financial PPA","Simplified contract relationships; not actual electricity routing")
label(ax,.25,5.5,"PHYSICAL",size=14,ha="left",bold=True,color=BLUE)
box(ax,.25,4.02,2.7,1.1,"Generator",BLUE,size=16)
box(ax,7.05,4.02,2.7,1.1,"Buyer",BLUE,size=16)
arrow(ax,(3.05,4.58),(6.95,4.58),BLUE)
label(ax,5,4.95,"Contracted delivery",size=14,color=BLUE)
wire(ax,[(.25,3.6),(9.75,3.6)],GRID,lw=1.5)
label(ax,.25,3.17,"FINANCIAL",size=14,ha="left",bold=True,color=PURPLE)
box(ax,.25,1.6,2.7,.95,"Generator",BLUE,size=16)
box(ax,3.65,1.6,2.7,.95,"Grid/market",GREEN,size=16)
box(ax,7.05,1.6,2.7,.95,"Buyer",BLUE,size=16)
arrow(ax,(3,2.07),(3.6,2.07),GREEN)
arrow(ax,(6.4,2.07),(7,2.07),GREEN)
label(ax,5,2.83,"Physical supply and purchase",size=14,color=GREEN)
wire(ax,[(1.6,1.5),(1.6,.8),(8.4,.8),(8.4,1.5)],PURPLE,lw=2.5)
label(ax,5,.47,"Separate difference payment: either direction",size=14,color=PURPLE,bold=True)
save(fig,"ppa-structure")

fig,ax=chart("A strike stabilizes matching sales","100 MWh; fictional $50/MWh strike")
x=np.arange(2); physical=[3500,7000]; settlement=[1500,-2000]; net=[5000,5000]
for offset,amount,c,n in [(-.25,physical,BLUE,"Physical sale"),(0,settlement,ORANGE,"PPA payment"),(.25,net,GREEN,"Net receipt")]:
    ax.bar(x+offset,amount,.24,color=c,label=n)
    for z,v in zip(x+offset,amount):
        ax.text(z,v+(130 if v>=0 else -130),f"${v:,}",ha="center",va="bottom" if v>=0 else "top",color=c,size=12)
ax.axhline(0,color=INK,lw=1)
ax.set(ylim=(-2900,8500),xticks=x,xticklabels=["$35 reference","$70 reference"],ylabel="Generator receipts ($)")
fig.subplots_adjust(left=.19)
ax.legend(loc="upper center",bbox_to_anchor=(.5,1.10),ncol=3,fontsize=12)
save(fig,"ppa-cash")

# Defined delivery blocks and timing-sensitive consumption.
fig,ax=chart("Ten MW, different blocks","Illustrative ordinary 24-hour day; peak 07:00–23:00")
for y,c,n,starts,ends,e in [(2.5,BLUE,"Baseload",[0],[24],"240 MWh"),
                            (1.5,GREEN,"Peak",[7],[23],"160 MWh"),
                            (.5,PURPLE,"Off-peak",[0,23],[7,24],"80 MWh")]:
    for a,b in zip(starts,ends): ax.barh(y,b-a,left=a,height=.52,color=c)
    ax.text(24.3,y,e,size=14,weight="bold",color=c,va="center")
ax.set(xlim=(0,29),ylim=(0,3),yticks=[.5,1.5,2.5],yticklabels=["Off-peak","Peak","Baseload"],xticks=[0,7,12,18,24],xlabel="Hour of day")
ax.tick_params(axis="y",length=0,labelsize=13)
ax.grid(axis="x",color=GRID)
ax.spines["left"].set_visible(False)
fig.subplots_adjust(left=.19,right=.94)
save(fig,"block-timeline")

fig,ax=chart("Same energy, different cost","Illustrative prices: off-peak $30; peak $70 per MWh")
times=[0,7,23,24]
ax.axvspan(7,23,color=ORANGE,alpha=.08)
ax.step(times,[10,10,10,10],where="post",lw=3,color=BLUE,label="Flat: $13,600")
ax.step(times,[0,15,0,0],where="post",lw=3,color=GREEN,label="Peak only: $16,800")
ax.set(xlim=(0,24),ylim=(0,19),xticks=[0,7,12,18,24],xlabel="Hour of day",ylabel="Demand (MW)")
ax.legend(loc="upper center",ncol=2,fontsize=13)
save(fig,"block-demand")

print("Generated 18 original Wave 3 wholesale-power figures.")
