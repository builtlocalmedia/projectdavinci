#!/usr/bin/env python3
"""Original PDV charts. Run from any location; uses matplotlib only."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"shared-assets"
BG="#111d2b"; PANEL="#1b2b3d"; TEXT="#f1f5f9"; MUTED="#b5c5d5"; BLUE="#65c6df"; GOLD="#f6c56f"; GREEN="#9bd2a5"; RED="#f4a2a0"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":15,"text.color":TEXT,"axes.labelcolor":TEXT,"xtick.color":MUTED,"ytick.color":MUTED,"axes.edgecolor":MUTED})
def canvas(title, sub, tag):
    fig=plt.figure(figsize=(12,7),dpi=120,facecolor=BG)
    fig.text(.05,.94,title,fontsize=26,fontweight="bold")
    fig.text(.05,.875,sub,fontsize=15,color=MUTED)
    fig.text(.05,.045,tag,color=MUTED,fontsize=12)
    return fig
def finish(fig,name):
    fig.savefig(OUT/f"p5-region-{name}.png",facecolor=BG)
    plt.close(fig)
def nodes(name,title,sub,boxes,arrows,tag="Illustrative • not to scale"):
    fig=canvas(title,sub,tag); ax=fig.add_axes([.04,.13,.92,.67]); ax.set_xlim(0,100);ax.set_ylim(0,100);ax.axis("off")
    for x1,y1,x2,y2,c in arrows:
        ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=20,linewidth=2.4,color=c,zorder=1,connectionstyle="arc3,rad=0.0"))
    for x,y,w,h,label,c in boxes:
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.45,rounding_size=2",facecolor=PANEL,edgecolor=c,linewidth=2.0,zorder=2))
        ax.text(x+w/2,y+h/2,label,ha="center",va="center",color=TEXT,fontsize=15,fontweight="medium",zorder=3,linespacing=1.2)
    finish(fig,name)
def bars(name,title,sub,labels,values,units,tag="Illustrative assumptions; not observed outcomes",colors=None,display=None,maxval=None):
    fig=canvas(title,sub,tag); ax=fig.add_axes([.25,.16,.67,.62],facecolor=BG)
    y=np.arange(len(labels)); ax.barh(y,values,height=.56,color=colors or [BLUE]*len(labels))
    ax.set_yticks(y,labels,fontsize=16); ax.invert_yaxis(); ax.set_xlim(0,maxval or max(values)*1.25)
    ax.set_xlabel(units,fontsize=13);ax.xaxis.grid(True,alpha=.18);ax.set_axisbelow(True)
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(axis="both",length=0)
    for i,v in enumerate(values): ax.text(v+(maxval or max(values)*1.25)*.015,i,display[i] if display else f"{v:,.0f}",va="center",fontweight="bold",fontsize=17)
    finish(fig,name)
def double(name,title,sub,series,tag,legacy=False):
    fig=canvas(title,sub,tag)
    for i,(heading,labels,vals,unit,disp,col) in enumerate(series):
        ax=fig.add_axes([.08+i*.47,.18,.38,.58],facecolor=BG)
        ax.set_title(heading,fontweight="bold",fontsize=19,pad=16)
        x=np.arange(len(vals));ax.bar(x,vals,width=.56,color=col)
        ax.set_xticks(x,labels);ax.set_ylabel(unit,fontsize=13);ax.set_ylim(min(0,min(vals)*2.5),max(vals)*1.24);ax.yaxis.grid(True,alpha=.17);ax.set_axisbelow(True)
        for s in ax.spines.values():s.set_visible(False)
        ax.tick_params(length=0);ax.tick_params(axis="x",labelsize=16);ax.tick_params(axis="y",labelsize=12)
        for j,v in enumerate(vals):ax.text(j, max(0,v)+max(vals)*.035,disp[j],ha="center",va="baseline" if legacy else "bottom",fontsize=16,fontweight="bold")
    finish(fig,name)
def batch1():
    nodes("sez-system","An SEZ reduces several kinds of friction","The designation is useful only if services operate together.",[
        (1,58,23,27,"Customs &\ntrade admin",BLUE),(1,12,23,27,"Utilities &\nserviced land",BLUE),
        (38,34,24,28,"Firms in\nthe zone",GOLD),(76,58,23,27,"Suppliers &\nworkforce",GREEN),
        (76,12,23,27,"External\ncustomers",GREEN)],
        [(24,72,38,55,BLUE),(24,25,38,43,BLUE),(76,70,62,55,GREEN),(62,43,76,25,GREEN)])
    double("sez-additionality","Count the jobs caused by the policy","A counterfactual separates gross activity from additional activity.",[
       ("Observed zone jobs",["Relocated","Would\nexist","Additional"],[300,100,600],"Jobs",["300","100","600"],[MUTED,GOLD,GREEN]),
       ("$6m annual public cost",["Per\nobserved","Per\nadditional"],[6000,10000],"USD per job per year",["$6,000","$10,000"],[BLUE,GOLD])],"Illustrative arithmetic only • cost excludes wider benefits",legacy=True)
    nodes("district-network","Independent firms share specialization","Three assemblers can depend on the same industrial services.",[
      (1,66,28,22,"Assembler A",BLUE),(36,66,28,22,"Assembler B",BLUE),(71,66,28,22,"Assembler C",BLUE),
      (1,13,28,24,"Machine\nshop",GREEN),(36,13,28,24,"Heat treatment\n(common provider)",GOLD),(71,13,28,24,"Inspection\nlaboratory",GREEN)],
      [(15,66,15,37,BLUE),(15,66,50,37,GOLD),(50,66,50,37,GOLD),(85,66,50,37,GOLD),(85,66,85,37,BLUE),(50,66,85,37,BLUE)])
    bars("district-cost","Sharing spreads laboratory fixed costs","500 hours for one firm versus 5,000 hours for ten firms.",["Own lab","Shared lab"],[265,61],"USD per test-hour",colors=[GOLD,BLUE],display=["$265","$61"])
    nodes("corridor-network","Industrial corridors connect usable sites","Freight links are valuable only with local access and services.",[
      (1,54,20,26,"Port",BLUE),(27,54,22,26,"Rail / truck\nterminal",BLUE),(56,54,19,26,"Factory A",GOLD),(80,54,19,26,"Factory B",GOLD),
      (26,8,23,24,"Power &\nwater service",GREEN),(55,8,44,24,"Workforce, housing & local roads",GREEN)],
      [(21,68,27,68,BLUE),(49,68,56,68,BLUE),(75,68,80,68,BLUE),(48,28,63,54,GREEN),(38,32,39,54,GREEN),(68,32,66,54,GREEN),(86,32,89,54,GREEN)])
    bars("corridor-cost","Travel time compounds across shipments","25 round trips/day × 250 days × $95 per hour.",["Site A · 40 min","Site B · 100 min"],[395833,989583],"Annual modeled travel cost (USD)",colors=[BLUE,GOLD],display=["$395,833","$989,583"])
def batch2():
    nodes("valley-history","The cluster compounded over decades","Institutions and companies developed in overlapping generations.",[
        (1,35,28,40,"1951\nStanford\nResearch Park",BLUE),(36,35,28,40,"1957\nFairchild\nSemiconductor",GOLD),(71,35,28,40,"1968\nIntel founded by\nFairchild alumni",GREEN)],[(29,55,36,55,BLUE),(64,55,71,55,GOLD)],"Sources: Stanford Research Park; Computer History Museum • selected milestones")
    nodes("valley-network","Knowledge and relationships circulate","Specialization and worker mobility lower the cost of entering a field.",[
        (1,67,27,25,"Research &\ntraining",BLUE),(36,67,28,25,"Specialist investors",BLUE),(72,67,27,25,"Specialist suppliers",BLUE),
        (11,11,30,27,"Established firms",GOLD),(59,11,30,27,"New ventures",GREEN)],
        [(15,67,25,38,BLUE),(47,67,35,38,BLUE),(55,67,65,38,BLUE),(85,67,75,38,BLUE),(41,29,59,29,GREEN),(59,18,41,18,GOLD)])
    double("hawaii-visits","Arrivals and spending can diverge","2023 versus 2024 • separate measures and units.",[
        ("Arrivals by air & cruise",["2023","2024"],[9.657607,9.701499],"Visitors (millions)",["9.66","9.70"],[BLUE,BLUE]),
        ("Total visitor spending",["2023","2024"],[20.87,20.72],"Nominal USD (billions)",["20.87","20.72"],[GOLD,GOLD])],"Source: State of Hawaii, HCDA historical visitor market summary, March 2026")
    bars("hawaii-spending","Follow the first-round receipts","Hypothetical allocation of $1,000 at local establishments.",["Resident wages","Island suppliers","Local taxes","Imported inputs","External profits"],[350,200,50,250,150],"USD",colors=[GREEN,GREEN,GREEN,BLUE,BLUE],display=["$350","$200","$50","$250","$150"],tag="Illustrative only • green = $600 received locally in the first round")
    fig=canvas("Housing supply changes the response","The same demand shock produces different price and quantity changes.","Schematic curves • arbitrary units, not market data")
    for i,(slope,title) in enumerate([(2.1,"Constrained supply"),(.43,"More responsive supply")]):
        ax=fig.add_axes([.08+.47*i,.18,.38,.56],facecolor=BG)
        q=np.linspace(0,10,100)
        supply=5+slope*(q-4); d0=9-q;d1=12-q
        ax.plot(q,supply,color=GREEN,linewidth=2.8,label="Supply");ax.plot(q,d0,color=MUTED,linewidth=2.5,label="Initial demand");ax.plot(q,d1,color=GOLD,linewidth=2.5,label="Demand after shock")
        q1=(7+4*slope)/(slope+1);p1=12-q1
        ax.scatter([4,q1],[5,p1],color=[BLUE,GOLD],s=58,zorder=5)
        ax.plot([4,4],[0,5],linestyle=":",color=BLUE);ax.plot([q1,q1],[0,p1],linestyle=":",color=GOLD)
        ax.plot([0,4],[5,5],linestyle=":",color=BLUE);ax.plot([0,q1],[p1,p1],linestyle=":",color=GOLD)
        ax.set_xlim(0,10);ax.set_ylim(0,12);ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel("Housing quantity");ax.set_ylabel("Price");ax.set_title(title,fontsize=18,fontweight="bold")
        for s in ["top","right"]:ax.spines[s].set_visible(False)
        if i==0:ax.legend(loc="lower right",frameon=True,facecolor=BG,edgecolor=BG,labelcolor=TEXT,fontsize=11)
    finish(fig,"housing-elasticity")
    double("housing-stock","Net additions must meet household formation","Starting housing stock 100,000 units; 5,000 vacant.",[
        ("Annual change in demand & stock",["New\nhomes","Demos","New\nhouseholds"],[1200,-100,2000],"Units / households",["+1,200","−100","+2,000"],[GREEN,RED,GOLD]),
        ("Unused units",["Beginning","Ending"],[5000,4100],"Vacant housing units",["5,000","4,100"],[BLUE,GOLD])],"Illustrative assumptions • net stock +1,100, occupied stock +2,000, vacancies −900")
def batch3():
    bars("sunbelt-growth","The South grew fastest in 2023–24","U.S. Census regions; annual population change, July 1 to July 1.",
        ["South","West","Northeast","Midwest"],[1.4,.9,.8,.6],"Percent change in population",
        colors=[GOLD,BLUE,BLUE,BLUE],display=["1.4%","0.9%","0.8%","0.6%"],maxval=1.7,
        tag="Source: U.S. Census Bureau, Vintage 2024 estimates • not Sun Belt boundaries")
    nodes("sunbelt-feedback","Employment and households reinforce growth","The feedback depends on the ability to add infrastructure and homes.",[
        (2,60,25,26,"Employers &\nindustrial activity",BLUE),(72,60,26,26,"Residents &\nlabor supply",GREEN),
        (36,8,28,26,"Local services &\nconsumer demand",GOLD),(36,64,28,20,"Housing &\ninfrastructure",RED)],
        [(27,79,36,79,BLUE),(64,79,72,79,GREEN),(72,66,64,66,GREEN),(36,66,27,66,BLUE),(80,60,60,34,GREEN),(40,34,15,60,GOLD)])
    nodes("lvc-mechanism","Better access can become land value","The market price reflects the project and other forces.",[
        (1,64,26,25,"Public project",BLUE),(36,64,28,25,"Improved\naccessibility",BLUE),(72,64,27,25,"Observed\nproperty values",GOLD),
        (1,14,26,25,"Public funding\n& debt service",GREEN),(36,14,28,25,"Capture\ninstrument",GREEN),(72,14,27,25,"Other changes\nin the economy",RED)],
        [(27,76,36,76,BLUE),(64,76,72,76,BLUE),(85,39,85,64,RED),(72,67,60,39,GOLD),(36,27,27,27,GREEN),(14,39,14,64,GREEN)])
    double("lvc-counterfactual","Observed increment is not causal gain","Illustrative assessed district values and 1% property-tax rate.",
        [("District assessed value",["Base","No-project\ncase","Observed"],[100,115,130],"USD millions",["$100m","$115m","$130m"],[MUTED,BLUE,GOLD]),
         ("Annual tax increment",["Gross","Caused by\nproject"],[300,150],"USD thousands",["$300k","$150k"],[GOLD,GREEN])],
        "Illustrative assumptions • market appreciation would produce $150k even without the project")
    fig=canvas("Singapore’s container handling increased","Annual throughput, million TEUs, 2020–2024.","Source: Maritime and Port Authority of Singapore, January 2025 press release, annex")
    ax=fig.add_axes([.12,.17,.81,.60],facecolor=BG)
    vals=[36.94,37.57,37.29,39.01,41.12];x=np.arange(5)
    ax.bar(x,vals,color=[BLUE]*4+[GOLD],width=.58); ax.set_xticks(x,["2020","2021","2022","2023","2024"])
    ax.set_ylabel("Million TEUs"); ax.set_ylim(0,48); ax.tick_params(length=0);ax.yaxis.grid(True,alpha=.18);ax.set_axisbelow(True)
    for j,v in enumerate(vals):ax.text(j,v+1,f"{v:.2f}",ha="center",fontweight="bold")
    for s in ax.spines.values():s.set_visible(False)
    finish(fig,"singapore-port")
    double("singapore-trade","Gross trade is not the value added","Illustrative factory: USD 80 intermediate inputs, USD 100 finished output.",[
        ("Cross-border movements",["Imports","Exports"],[80,100],"USD",["$80","$100"],[BLUE,GOLD]),
        ("Two accounting measures",["Gross\ntrade","Factory\nvalue added"],[180,20],"USD",["$180","$20"],[GOLD,GREEN])],
        "Illustrative only • imported inputs assumed to be all intermediate goods and services")
if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument("--batch",type=int,choices=[1,2,3]);args=parser.parse_args()
    for n in ([args.batch] if args.batch else [1,2,3]):globals()[f"batch{n}"]()
