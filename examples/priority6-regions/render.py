#!/usr/bin/env python3
"""Reproduce the original PDV region charts from explicit dated data or invented teaching examples."""
from pathlib import Path
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
BG, WHITE, MUTED = "#112536", "#f0f6fa", "#b4cedc"
BLUE, GOLD, GREEN, RED = "#63bddb", "#f2bf73", "#76c9b0", "#ec999a"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":14,"text.color":WHITE,
    "axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED})
def canvas(title, subtitle, footer):
    f=plt.figure(figsize=(12,7),dpi=120,facecolor=BG)
    f.text(.05,.94,title,fontsize=25,fontweight="bold")
    f.text(.05,.865,subtitle,fontsize=14,color=MUTED)
    f.text(.05,.045,footer,fontsize=11.5,color=MUTED)
    return f
def save(fig, name, out):
    fig.savefig(out/f"p6-region-{name}.png",facecolor=BG)
    plt.close(fig)
def ax_style(ax, axis="y"):
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis=axis,alpha=.16,color=MUTED);ax.set_axisbelow(True)
def bars(name,title,sub,labels,values,unit,tag,out,colors=None,fmt=None,ylim=None):
    f=canvas(title,sub,tag)
    ax=f.add_axes([.1,.18,.84,.60],facecolor=BG)
    x=np.arange(len(values)); ax.bar(x,values,width=.55,color=colors or BLUE)
    ax.set_xticks(x,labels,fontsize=14); ax.set_ylabel(unit,fontsize=13)
    lo,hi=ylim or (min(0,min(values)*1.3),max(values)*1.22)
    ax.set_ylim(lo,hi); ax_style(ax);ax.axhline(0,color=MUTED,lw=1,alpha=.6)
    for i,v in enumerate(values):
        lab=fmt[i] if fmt else f"{v:g}"
        ax.text(i,v+(hi-lo)*(.024 if v>=0 else -.024),lab,ha="center",va="bottom" if v>=0 else "top",fontsize=16,fontweight="bold")
    save(f,name,out)
def stack(name,title,sub,labels,series,unit,tag,out,limit):
    f=canvas(title,sub,tag); ax=f.add_axes([.15,.22,.77,.51],facecolor=BG)
    x=np.arange(len(labels)); base=np.zeros(len(labels))
    for legend,values,color in series:
        ax.bar(x,values,width=.53,bottom=base,label=legend,color=color)
        for i,v in enumerate(values):
            if v>=limit*.075:
                ax.text(i,base[i]+v/2,f"{v:g}",ha="center",va="center",fontsize=16,color=BG,fontweight="bold")
        base+=np.array(values)
    for i,total in enumerate(base):
        ax.text(i,total+limit*.022,f"${total:,.0f}",ha="center",va="bottom",fontsize=17,fontweight="bold")
    ax.set_xticks(x,labels,fontsize=15);ax.set_ylabel(unit);ax.set_ylim(0,limit);ax_style(ax)
    ax.legend(loc="upper center",bbox_to_anchor=(.5,-.16),ncol=len(series),frameon=False,labelcolor=WHITE,fontsize=13)
    save(f,name,out)
def share(name,title,sub,segments,tag,out):
    f=canvas(title,sub,tag);ax=f.add_axes([.08,.30,.84,.28],facecolor=BG)
    start=0
    for label,val,color in segments:
        ax.barh([0],[val],left=[start],height=.60,color=color)
        if val>=12:
            ax.text(start+val/2,0,f"{val:g}%",ha="center",va="center",fontsize=25,fontweight="bold",color=BG)
        start+=val
    ax.set_xlim(0,100);ax.axis("off")
    n=len(segments)
    for i,(label,val,color) in enumerate(segments):
        x=.08+i*.84/n
        f.text(x,.22,"■",color=color,fontsize=20,va="center")
        f.text(x+.035,.22,f"{label} · {val:g}%",fontsize=15,va="center")
    save(f,name,out)
def first_batch(out):
    stack("us-netback","Transport costs change farm bids","Same export-terminal price: $240 per ton in both cases.",
        ["$35 freight","$55 freight"],[("Inland bid",[190,170],BLUE),("Freight",[35,55],GOLD),("Other cost + margin",[15,15],GREEN)],"USD per ton",
        "Invented teaching case • other costs + margin fixed at $15 per ton",out,285)
    bars("us-barges","Barged grain volumes varied across years","Third-quarter downbound grain movements, Mississippi River System.",
        ["2018","2019","2020","2021","2022","2023"],[10.7,8.6,9.8,5.7,6.0,3.9],"Million tons",
        "Observed volumes • USDA AMS, Grain Transportation Report, October 5, 2023, Figure 1",out,colors=[BLUE]*5+[GOLD],fmt=["10.7","8.6","9.8","5.7","6.0","3.9"])
    share("nk-trade","Recorded merchandise trade is concentrated","North Korea's 2024 trade by partner, percentage of value.",
        [("China",98,BLUE),("All others",2,GOLD)],"KOTRA, July 28, 2025 report • rounded; recorded merchandise trade, not all external flows",out)
    bars("nk-output","Output growth can follow contraction","Estimated North Korean real GDP growth, year over year.",
        ["2020","2021","2022","2023","2024"],[-4.5,-.1,-.2,3.1,3.7],"Percent",
        "Bank of Korea, August 29, 2025 release, table 1 • model estimates, not comprehensive observations",out,colors=[RED]*3+[GREEN]*2,
        fmt=["−4.5%","−0.1%","−0.2%","+3.1%","+3.7%"],ylim=(-6,5))
    stack("sa-cost","Shorter distance is not always cheaper","Route A: 400 km / 25 km/h. Route B: 650 km / 50 km/h.",
        ["A · 16 hours","B · 13 hours"],[("Time cost",[960,780],BLUE),("Distance cost",[280,455],GOLD)],"USD per one-way trip",
        "Illustrative assumptions • $60/hour + $0.70/km • no tolls or border delays",out,1550)
    share("sa-paraguay","A landlocked economy uses river transport","Paraguay's cargo movements, approximate shares reported in 2026.",
        [("Paraguay–Paraná waterway",75,BLUE),("Overland",25,GOLD)],"Source: Inter-American Development Bank, Capricorn Bioceanic Corridor overview (2026)",out)
def second_batch(out):
    bars("me-oil","Same oil price, opposite cash effects","Illustrative USD 80 to USD 100 per barrel at constant trade volumes.",
        ["Cash-flow change\nExporter · 1m b/d","Cash-flow change\nImporter · 0.2m b/d"],[20,-4],"USD million per day",
        "Invented teaching case • gross trade cash effects, not fiscal revenue or profit",out,
        colors=[GREEN,RED],fmt=["+$20m","−$4m"],ylim=(-9,27))
    bars("me-water","Water demand can exceed available supply","An illustrative annual shortfall of 15 million cubic meters.",
        ["Ordinary\ndemand","Normal\nsupply","Shortfall-year\nsupply"],[100,100,85],"Million cubic meters per year",
        "Invented teaching case • annual demand held constant • not measured Middle East data",out,colors=[GOLD,BLUE,BLUE])
    share("in-origin","Crude import sources differ by region","India's 2023 imports of crude oil and condensate, approximate shares.",
        [("Russia",39,BLUE),("Middle East",45,GOLD),("Other",16,GREEN)],
        "U.S. EIA India country analysis • 2023, 4.5m barrels/day total • other is rounded remainder",out)
    bars("in-invoice","Price and exchange-rate changes compound","Baseline: $80 per barrel at INR 80 per dollar. Each shock is +10%.",
        ["Baseline","Oil price\nonly","Exchange rate\nonly","Both\nshocks"],[6400,7040,7040,7744],"Indian rupees per barrel",
        "Invented teaching case • constant volume • no hedge, tax or other costs",out,
        colors=[BLUE,GOLD,GOLD,GREEN],fmt=["6,400","7,040","7,040","7,744"])
    bars("af-border","Uncertainty ties up working capital","Both cases average 5 border days; factory uses 100 input units per day.",
        ["Fixed 5-day wait","1- or 9-day wait"],[500,900],"Inventory units for longest modeled wait",
        "Invented teaching case • excludes other lead times, service targets and demand variability",out,
        colors=[BLUE,GOLD],fmt=["500","900"])
    bars("af-gains","Trade procedures drive modeled gains","World Bank 2020 AfCFTA study: projected 2035 income effects.",
        ["Tariffs & other\ntrade barriers","Trade facilitation"],[153,292],"USD billion",
        "Conditional modeled estimates, not observed gains • rounded components need not sum to headline",out,
        colors=[BLUE,GREEN],fmt=["$153bn","$292bn"])
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,default=ROOT/"shared-assets");ap.add_argument("--batch",choices=["first","second","all"],default="all");args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    if args.batch in ("first","all"):first_batch(args.out)
    if args.batch in ("second","all"):second_batch(args.out)
