"""Recreate all eighteen original Wave 3 hedging teaching graphics.
Run from any directory; requires matplotlib, numpy. All numerical data are
hypothetical unless the figure explicitly identifies FERC's source record.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parents[2] / "shared-assets"
NAVY, BLUE, TEAL, GOLD, RED, SLATE, WHITE = "#16314c", "#3268a0", "#197c75", "#bd711c", "#a83d43", "#51657a", "#f9fbfc"
plt.rcParams.update({"text.parse_math": False, "font.family": "DejaVu Sans", "font.size": 13, "text.color": NAVY,
                     "axes.labelcolor": NAVY, "axes.edgecolor": "#9eb0c2",
                     "xtick.color": NAVY, "ytick.color": NAVY, "figure.facecolor": WHITE,
                     "axes.facecolor": WHITE, "axes.spines.top": False, "axes.spines.right": False})

def setup(title, subtitle="", height=5.3):
    fig, ax = plt.subplots(figsize=(10, height), dpi=150)
    fig.subplots_adjust(left=.12, right=.94, top=.76, bottom=.19)
    fig.text(.07,.95,title,fontsize=23,weight="bold",va="top")
    if subtitle:
        fig.text(.07,.86,subtitle,fontsize=13,va="top",color=SLATE)
    return fig,ax

def save(fig, name, note="Illustrative — fictional prices, terms and scenarios; not market data."):
    fig.text(.07,.036,note,color=SLATE,fontsize=11)
    fig.savefig(OUT / ("wave3-hedge-"+name+".png"), facecolor=WHITE)
    plt.close(fig)

def grid(ax,axis="y"):
    ax.set_axisbelow(True)
    ax.grid(axis=axis,color="#dfE6ec",lw=1)

def bars(ax, labels, vals, colors=None, prefix="$", ylim=None, ylabel=""):
    x=np.arange(len(labels))
    r=ax.bar(x, vals,color=colors or [BLUE]*len(vals),width=.56)
    ax.set_xticks(x,labels)
    ax.axhline(0,color=NAVY,lw=1)
    if ylim: ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel)
    grid(ax)
    for b,v in zip(r,vals):
        ax.annotate(("-" if v<0 else "")+prefix+f"{abs(v):,.0f}",(b.get_x()+b.get_width()/2,v),
                    xytext=(0,7 if v>=0 else -7),textcoords="offset points",
                    ha="center",va="bottom" if v>=0 else "top",weight="bold")

def box(ax,x,y,w,h,label,color=BLUE):
    p=FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=.025",
                     facecolor=color,edgecolor="none")
    ax.add_patch(p); ax.text(x+w/2,y+h/2,label,color="white",va="center",ha="center",fontsize=15,weight="bold")

def arrow(ax,a,b,label="", tx=None, ty=None):
    ax.annotate("",xy=b,xytext=a,arrowprops={"arrowstyle":"-|>","lw":2.6,"color":NAVY,"shrinkA":1,"shrinkB":1})
    if label: ax.text(tx if tx is not None else (a[0]+b[0])/2,ty if ty is not None else (a[1]+b[1])/2+.045,label,ha="center",va="center",fontsize=13)

def diagram(ax):
    ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")

fig,ax=setup("Where each $65 of revenue goes","Per MWh; fuel price $3.50/MMBtu × heat rate 7 MMBtu/MWh")
vals=[24.5,4,36.5]; left=0
for v,c,t in zip(vals,[GOLD,SLATE,TEAL],["Fuel","Other","Operating contribution"]):
    ax.barh([0],[v],left=left,color=c,height=.42)
    if v>10: ax.text(left+v/2,0,t+"\n$"+f"{v:.2f}",ha="center",va="center",c="white",weight="bold",fontsize=15)
    else: ax.annotate("Other $4",(left+v/2,.21),xytext=(left+v/2,.51),ha="center",weight="bold",arrowprops={"arrowstyle":"-","color":NAVY})
    left+=v
ax.set_xlim(0,65);ax.set_ylim(-.45,.72);ax.set_yticks([]);ax.set_xlabel("Electrical revenue ($/MWh)"); grid(ax,"x")
save(fig,"01-margin","Illustrative — excludes fixed costs, startup and other unmodeled expenses.")

fig,ax=setup("Efficiency changes break-even fuel cost","Electricity $65/MWh; other variable cost $4/MWh")
g=np.linspace(0,11,80)
for heat,c,dy in [(7,TEAL,8),(10,RED,13)]:
    ax.plot(g,61-heat*g,lw=4,color=c,label=f"Heat rate {heat} MMBtu/MWh")
    cross=61/heat;ax.scatter(cross,0,color=c,zorder=3,s=65);ax.annotate(f"${cross:.2f}/MMBtu",(cross,0),xytext=(4,dy),textcoords="offset points",color=c,weight="bold")
ax.axhline(0,color=NAVY,ls="--",lw=1);ax.set_xlabel("Delivered gas ($/MMBtu)");ax.set_ylabel("Contribution ($/MWh)");grid(ax);ax.legend(loc="upper right",frameon=False)
save(fig,"01-efficiency")

fig,ax=setup("Separate physical and financial ledgers","500 MWh and $65/MWh hub and node; strike $50/MWh",6)
diagram(ax)
box(ax,.02,.61,.25,.19,"Generator G",TEAL);box(ax,.375,.61,.25,.19,"Power market",SLATE);box(ax,.73,.61,.25,.19,"Retailer R",BLUE)
arrow(ax,(.375,.65),(.27,.65),"$32,500",.32,.57)
arrow(ax,(.73,.65),(.625,.65),"$32,500",.68,.57)
ax.text(.5,.92,"Physical energy settlement",ha="center",weight="bold",fontsize=15)
box(ax,.02,.13,.25,.18,"Generator G",TEAL);box(ax,.73,.13,.25,.18,"Retailer R",BLUE)
arrow(ax,(.27,.22),(.73,.22),"+$7,500 to R",.5,.29)
ax.text(.5,.42,"Separate bilateral financial payment",ha="center",weight="bold",fontsize=15)
save(fig,"02-ledgers")

fig,ax=setup("Same net cost at either matched price","500 MWh; financial receipt reduces R's expense")
x=np.arange(2); qty=[17500,32500]; net=[25000,25000]
ax.bar(x-.18,qty,.36,color=BLUE,label="Physical expense")
ax.bar(x+.18,net,.36,color=TEAL,label="Net expense")
for j,(a,b) in enumerate(zip(qty,net)):
    ax.text(j-.18,a+800,f"${a:,}",ha="center",weight="bold")
    ax.text(j+.18,b+800,f"${b:,}",ha="center",weight="bold")
    ax.text(j,5000,["Pays $7,500","Receives $7,500"][j],ha="center",color="white",weight="bold")
ax.set_xticks(x,["H = N = $35/MWh","H = N = $65/MWh"]);ax.set_ylim(0,43000);ax.set_ylabel("Retailer dollars");grid(ax);ax.legend(frameon=False,loc="upper left")
save(fig,"02-settlement")

fig,ax=setup("Curve is not a forecast","Three separate future blocks; quoted together on one observation date")
x=[0,1,2]
ax.plot(x,[40,50,60],"o-",color=BLUE,lw=3,ms=9,label="Forward quotes")
ax.plot(x,[55,35,70],"s--",color=GOLD,lw=2.5,ms=9,label="Example realized prices later")
ax.set_xticks(x,["January","February","March"]);ax.set_ylabel("Price ($/MWh)");ax.set_ylim(0,83);grid(ax)
ax.legend(frameon=False,loc="upper left")
save(fig,"03-curve")

fig,ax=setup("One delivery contract changes value","February block: 500 MWh; quote changes from $50 to $60")
bars(ax,["R: long\nreceives floating","G: short\npays floating"],[5000,-5000],[TEAL,RED],ylim=(-7000,7000),ylabel="Change in value ($)")
save(fig,"03-mtm","Approximate mark-to-market; excludes discounting, credit and transaction costs.")

fig,ax=setup("A swap nets two opposing legs","500 MWh, fixed strike $50/MWh")
x=np.arange(2)
ax.bar(x-.17,[17500,32500],.34,color=BLUE,label="Floating leg")
ax.bar(x+.17,[25000,25000],.34,color=SLATE,label="Fixed leg")
for i,a in enumerate([17500,32500]):
    ax.text(i-.17,a+700,f"${a:,}",ha="center",weight="bold")
    ax.text(i+.17,25700,"$25,000",ha="center",weight="bold")
ax.text(0,5500,"R pays $7,500",ha="center",color="white",weight="bold")
ax.text(1,5500,"R receives $7,500",ha="center",color="white",weight="bold")
ax.set_xticks(x,["Hub $35/MWh","Hub $65/MWh"]);ax.set_ylabel("Contract leg ($)");ax.set_ylim(0,42000);grid(ax);ax.legend(loc="upper left",frameon=False)
save(fig,"04-legs")

fig,ax=setup("Why the net bill exceeds the strike","650 MWh at node $75; hub $65; hedge 500 MWh at $50")
v=[25000,5000,11250]; loc=0
for val,c,t in zip(v,[TEAL,BLUE,GOLD],["Matched $25,000","Basis\n$5,000","Additional load\n$11,250"]):
    ax.barh(0,val,left=loc,height=.45,color=c);ax.text(loc+val/2,0,t,ha="center",va="center",c="white",weight="bold",fontsize=13)
    loc+=val
ax.set_xlim(0,44000);ax.set_yticks([]);ax.set_ylim(-.55,.55);ax.set_xlabel("Net procurement expense ($)");ax.annotate("Total $41,250",(41250,.23),xytext=(41000,.41),ha="right",weight="bold",arrowprops={"arrowstyle":"-","color":NAVY});grid(ax,"x")
save(fig,"04-residual")

fig,ax=setup("Cooling degree days accumulate","Base temperature 65°F; reference 40 CDD, observed 60 CDD")
d=np.arange(1,6); x=[10,14,12,13,11]
ax.bar(d,x,.6,color=TEAL,label="Observed daily CDD")
ax.axhline(8,color=GOLD,ls="--",lw=3,label="Reference: 8 CDD/day")
for i,v in zip(d,x):ax.text(i,v+.35,str(v),ha="center",weight="bold")
ax.set_xticks(d,[f"Day {j}" for j in d]);ax.set_ylim(0,20);ax.set_ylabel("Daily CDD (°F-days)");grid(ax);ax.legend(frameon=False,loc="upper center",ncol=2)
save(fig,"05-cdd")

fig,ax=setup("An indexed payment offsets some added load","Additional 150 MWh × $75/MWh; CDD above strike: 20 × $400")
bars(ax,["Incremental\nenergy cost","Weather\nreceipt","Residual\nincremental cost"],[11250,8000,3250],[GOLD,TEAL,BLUE],ylim=(0,14500),ylabel="Dollars")
save(fig,"05-offset")

fig,ax=setup("90% VaR marks a loss threshold","Twenty equally weighted hypothetical one-day losses")
vals=[-4000,-3000,-2500,-2000,-1500,-1000,-500,0,500,1000,1500,2000,3000,4000,5000,6000,7500,10000,15000,35000]
ax.bar(np.arange(1,21),np.array(vals)/1000,color=[BLUE]*17+[TEAL]+[RED]*2)
ax.axhline(10,color=TEAL,ls="--",lw=2);ax.annotate("VaR $10,000",(18,10),xytext=(10,16),weight="bold",arrowprops={"arrowstyle":"->","color":TEAL},color=TEAL)
ax.set_xticks([1,5,10,15,18,20]);ax.set_xlabel("Scenario rank (smallest to largest loss)");ax.set_ylabel("Loss ($ thousands)");ax.set_ylim(-6,39);grid(ax)
save(fig,"06-var")

fig,ax=setup("Identical VaR; different tail severity","Same first 18 scenarios; expected shortfall averages the final two")
x=np.arange(2);ax.bar(x-.22,[10000,10000],.44,color=TEAL,label="90% VaR")
ax.bar(x+.22,[25000,11500],.44,color=RED,label="90% expected shortfall")
for i,v in enumerate([25000,11500]):
    ax.text(i-.22,10300,"$10,000",ha="center",weight="bold");ax.text(i+.22,v+500,f"${v:,}",ha="center",weight="bold")
ax.set_xticks(x,["Original tail\n$15k, $35k","Alternative tail\n$11k, $12k"]);ax.set_ylim(0,32000);ax.set_ylabel("Model loss ($)");grid(ax);ax.legend(frameon=False,loc="upper right")
save(fig,"06-tail")

fig,ax=setup("Collateral may lag exposure","Same 500 MWh swap; $50 strike; $5,000 posted collateral")
x=np.arange(2);ax.bar(x,[5000,5000],.5,color=SLATE,label="Eligible collateral")
ax.bar(x,[2500,7500],.5,bottom=[5000,5000],color=RED,label="Unsecured exposure")
for i,ex in enumerate([2500,7500]):
    ax.text(i,2500,"$5,000",ha="center",color="white",weight="bold")
    ax.text(i,5000+ex/2,f"${ex:,}",ha="center",color="white",weight="bold")
    ax.text(i,5000+ex+400,f"${5000+ex:,}",ha="center",weight="bold")
ax.set_xticks(x,["Replacement price $65","Replacement price $75"]);ax.set_ylim(0,16500);ax.set_ylabel("Positive replacement value ($)");grid(ax);ax.legend(frameon=False,loc="upper left")
save(fig,"07-exposure")

fig,ax=setup("Enforceable netting changes exposure","Same two parties; contracts assumed in a single enforceable netting set")
bars(ax,["Positive\ncontract","Net after\n−$2,000","After $5,000\ncollateral"],[7500,5500,500],[BLUE,GOLD,TEAL],ylim=(0,9000),ylabel="Positive exposure ($)")
save(fig,"07-netting","Assumes netting and full collateral credit can be enforced; excludes future exposure.")

fig,ax=setup("Market integrity is shared infrastructure","Reliable market information supports physical and financial obligations",6.4)
diagram(ax)
box(ax,.04,.7,.41,.17,"Accurate market\ninformation",BLUE);box(ax,.55,.7,.41,.17,"Price discovery",TEAL)
arrow(ax,(.45,.785),(.55,.785))
box(ax,.55,.37,.41,.17,"Independent\nsettlement",BLUE);box(ax,.04,.37,.41,.17,"Oversight and\nrecord review",SLATE)
arrow(ax,(.755,.7),(.755,.54))
arrow(ax,(.55,.455),(.45,.455))
arrow(ax,(.245,.54),(.245,.7))
ax.text(.5,.12,"Commercial price exposure does not determine legal intent.",ha="center",weight="bold",fontsize=14)
save(fig,"08-integrity","Conceptual diagram; specific oversight responsibilities depend on jurisdiction and market.")

fig,ax=setup("Barclays: a documented enforcement sequence","FERC proceedings and the November 7, 2017 consent order",6.1)
diagram(ax)
ys=[.86,.64,.42,.20]; ax.plot([.07,.07],[.2,.86],color=SLATE,lw=3)
for y,date,body in zip(ys,["Oct 2012","Jul 2013","Nov 2017","Dec 2017"],["Show-cause order: allegations","Commission order: findings","Consent settlement: $70m penalty, $35m disgorgement","Civil action dismissed with prejudice"]):
    ax.scatter(.07,y,color=BLUE,s=110,zorder=3);ax.text(.11,y,date,weight="bold",va="center",fontsize=15);ax.text(.30,y,body,va="center",fontsize=13)
ax.text(.30,.32,"No admission or denial of Commission findings",fontsize=12,color=SLATE)
save(fig,"08-timeline","Historical; FERC orders to show cause proceedings and Nov 7, 2017 consent order.")

fig,ax=setup("Final loss masks peak cash demand","G shorts 500 MWh at $50; futures-style cash settlement")
d=np.arange(1,4);ax.bar(d,[-5000,-2500,5000],.45,color=[RED,RED,TEAL],alpha=.87,label="Daily settlement")
ax.plot(d,[-5000,-7500,-2500],"o-",color=NAVY,lw=3,label="Cumulative settlement")
ax.axhline(0,color=SLATE,lw=1);ax.annotate("Day 2 cumulative loss $7,500",(2,-7500),xytext=(1.4,-9400),weight="bold",arrowprops={"arrowstyle":"->","color":NAVY},ha="center")
ax.set_ylim(-10500,8200);ax.set_xticks(d,["Day 1: $60","Day 2: $65","Final: $55"]);ax.set_ylabel("Cash flow ($)");grid(ax);ax.legend(frameon=False,loc="upper left")
save(fig,"09-cash","Illustrative; add $3,000 initial margin for $10,500 peak funding in the lesson.")

fig,ax=setup("Haircuts reduce collateral credit","$10,000 eligible security and 10% haircut; requirement $11,000")
bars(ax,["Security\nmarket value","After 10%\nhaircut","Required\ncredit"],[10000,9000,11000],[SLATE,TEAL,BLUE],ylim=(0,14000),ylabel="Dollars")
ax.text(1.5,12500,"$2,000 additional credit needed",ha="center",weight="bold",color=RED)
save(fig,"09-haircut","Illustrative — assumes cash receives full credit and security remains eligible.")
