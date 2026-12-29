"""Regenerate the four original Wave 4 transformer-shortage teaching figures.

Requirements: Python, matplotlib, numpy. Run from any directory. Figures
are original schematic artwork and render from disclosed source/teaching data.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "shared-assets"
BG="#f5f7fa"; INK="#182d41"; BLUE="#126eae"; ORANGE="#ad430c"
GREEN="#147450"; MUTED="#4c6071"; GRID="#d1dae2"; WHITE="#ffffff"
plt.rcParams.update({
    "font.family":"DejaVu Sans","font.size":18,"text.color":INK,
    "axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,
    "axes.edgecolor":GRID,"axes.spines.top":False,"axes.spines.right":False,
    "figure.facecolor":BG,"axes.facecolor":BG,"savefig.facecolor":BG,
    "text.parse_math":False
})

def base(title, sub, footer):
    fig=plt.figure(figsize=(8.5,5.4),dpi=160)
    fig.text(.055,.95,title,fontsize=24,weight="bold",va="top")
    fig.text(.055,.855,sub,fontsize=15,color=MUTED,va="top")
    fig.text(.055,.035,footer,fontsize=12,color=MUTED,va="bottom")
    return fig

def save(fig,suffix):
    fig.savefig(OUT/f"wave4-transformer-{suffix}.png",dpi=160,facecolor=BG)
    plt.close(fig)

# Conceptual manufacturing flow. These are broad manufacturing functions, not
# a plant process specification. Paths are diagrammatic rather than a fixed sequence.
fig=base("Why transformers take time to make",
         "A specialized equipment supply chain",
         "Conceptual sequence • DOE, Large Power Transformers (2014)")
ax=fig.add_axes([.045,.13,.91,.64])
ax.set(xlim=(0,10),ylim=(0,6)); ax.axis("off")

def step(x,y,title,detail,color=BLUE):
    w,h=2.85,2
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.05,rounding_size=.1",
                 facecolor=WHITE,edgecolor=color,linewidth=2.1))
    ax.text(x+w/2,y+1.42,title,fontsize=17,ha="center",va="center",weight="bold",color=color)
    ax.text(x+w/2,y+.63,detail,fontsize=14,ha="center",va="center",linespacing=1.2)

def arrow(p,q):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=18,
                 lw=2.5,color=MUTED,shrinkA=0,shrinkB=0))

step(.2,3.7,"1  Design","Electrical needs\nand materials")
step(3.58,3.7,"2  Core","Specialized\nmagnetic steel")
step(6.96,3.7,"3  Windings","Conductors\nand insulation")
step(6.96,.45,"4  Assembly","Enclosure, cooling\nand connections")
step(3.58,.45,"5  Verification","Factory tests\nand approval",GREEN)
step(.2,.45,"6  Delivery","Transport and\ninstallation",GREEN)
arrow((3.1,4.7),(3.52,4.7)); arrow((6.48,4.7),(6.9,4.7))
arrow((8.385,3.62),(8.385,2.55))
arrow((6.9,1.45),(6.48,1.45)); arrow((3.52,1.45),(3.1,1.45))
save(fig,"manufacture")

# DOE reports the endpoints of two historical distribution-transformer
# lead-time ranges. These are not a statistical interval or an average.
fig=base("Distribution-transformer lead times",
         "Historical US ranges reported by DOE; months",
         "Source: DOE Supply Chain and Market Analysis (Oct. 2026 update)")
ax=fig.add_axes([.17,.23,.75,.49]); ax.set_axisbelow(True)
ax.grid(axis="x",color=GRID)
ax.set(xlim=(0,34),ylim=(-.5,1.5),yticks=[0,1],yticklabels=["2023","2019"],xticks=[0,6,12,18,24,30])
ax.spines["left"].set_visible(False); ax.tick_params(axis="y",length=0)
for y,lo,hi,c in [(1,3,6,BLUE),(0,12,30,ORANGE)]:
    ax.plot([lo,hi],[y,y],lw=17,solid_capstyle="butt",color=c)
    ax.scatter([lo,hi],[y,y],s=90,c=c,edgecolors=WHITE,zorder=3)
    ax.text((lo+hi)/2,y+.23,f"{lo}–{hi}",ha="center",va="bottom",fontsize=19,weight="bold",color=c)
ax.set_xlabel("Order lead time (months)",fontsize=16,labelpad=8)
save(fig,"lead")

# Invented backlog scenario: end-of-year outstanding orders.
years=np.arange(9)
backlog=np.array([60,90,120,100,80,60,40,20,0])
assert np.all(np.diff(backlog[:3])==30)
assert np.all(np.diff(backlog[2:])==-20)
fig=base("More production does not erase a queue",
         "Illustrative backlog in unfilled orders by year-end",
         "Hypothetical example, not a forecast or observed market data")
ax=fig.add_axes([.13,.18,.80,.55])
ax.set_axisbelow(True);ax.grid(axis="y",color=GRID)
ax.plot(years[:3],backlog[:3],color=ORANGE,lw=3.3,marker="o",markersize=7)
ax.plot(years[2:],backlog[2:],color=GREEN,lw=3.3,marker="o",markersize=7)
ax.axvline(2,lw=1.4,ls="--",color=MUTED)
ax.set(xlim=(-.3,8.3),ylim=(0,155),xticks=years,yticks=[0,30,60,90,120,150])
ax.set_xlabel("Years elapsed",fontsize=16,labelpad=4)
ax.text(.05,150,"Orders 130/yr\nOutput 100/yr",color=ORANGE,fontsize=14,va="top")
ax.text(4.3,141,"Orders 130/yr\nOutput 150/yr",color=GREEN,fontsize=14,va="top")
for x,y,c,dx,dy,ha in [(0,60,ORANGE,.10,-12,"left"),(2,120,ORANGE,.14,5,"left"),(8,0,GREEN,-.10,8,"right")]:
    ax.text(x+dx,y+dy,f"{y}",fontsize=17,weight="bold",color=c,ha=ha)
save(fig,"queue")

# Discrete, selected announcements. Not orders, committed spend or output.
fig=base("Southeastern US manufacturing projects",
         "Selected investment announcements, USD millions",
         "Company announcements, 2024–25 • Capital plans, not production rate")
ax=fig.add_axes([.43,.18,.5,.55]); ax.set_axisbelow(True)
ax.grid(axis="x",color=GRID)
ax.set(xlim=(0,520),ylim=(-.55,2.55),xticks=[0,100,200,300,400,500],
       yticks=[0,1,2],yticklabels=["Hitachi Energy\nSouth Boston, VA • 2025","Eaton\nJonesville, SC • 2025","Siemens Energy\nCharlotte, NC • 2024"])
ax.tick_params(axis="y",length=0,labelsize=14)
ax.tick_params(axis="x",labelsize=14);ax.spines["left"].set_visible(False)
for y,value,c in [(2,150,BLUE),(1,340,BLUE),(0,457,GREEN)]:
    ax.barh(y,value,height=.45,color=c,zorder=2)
    ax.text(value-8,y,"$"+str(value)+"m",va="center",ha="right",fontsize=16,weight="bold",color=WHITE)
ax.set_xlabel("Announced USD millions",fontsize=15,labelpad=7)
save(fig,"invest")
