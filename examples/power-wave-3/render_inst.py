"""Render original, non-geographic institutional diagrams and classroom charts.
Run: python examples/power-wave-3/render_inst.py
Requires Python and matplotlib. Numeric examples are fictional unless dated.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DEST = ROOT / "shared-assets"
DEST.mkdir(exist_ok=True)
BG = "#f7fafc"
INK = "#18314b"
MUTED = "#496075"
TEAL = "#007e83"
BLUE = "#315d9d"
ORANGE = "#b35327"
GOLD = "#e0ac47"
LIGHT = "#e3eef4"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":15,"text.parse_math":False,"axes.labelcolor":INK,
                     "xtick.color":INK,"ytick.color":INK,"text.color":INK,
                     "axes.edgecolor":"#bdcad5","figure.facecolor":BG,"axes.facecolor":BG})

def create(title, sub, footer):
    f = plt.figure(figsize=(10,6), facecolor=BG)
    f.text(.055,.94,title,weight="bold",size=24,va="top")
    f.text(.055,.87,sub,color=MUTED,size=14,va="top")
    f.text(.055,.045,footer,color=MUTED,size=11,va="bottom")
    a = f.add_axes([.055,.13,.89,.66])
    return f,a

def diagram(title, sub, footer="Conceptual diagram • not a geographic or operational map."):
    f,a=create(title,sub,footer)
    a.set(xlim=(0,100),ylim=(0,100))
    a.axis("off")
    return f,a

def box(a,x,y,w,h,heading,detail="",color=BLUE):
    p=FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.7,rounding_size=2.3",
                     linewidth=1.8,edgecolor=color,facecolor="white")
    a.add_patch(p)
    if detail:
        a.text(x+w/2,y+h*.70,heading,ha="center",va="center",size=14.5 if len(heading)>19 else 16,weight="bold",color=color)
        a.text(x+w/2,y+h*.31,detail,ha="center",va="center",size=12.5,linespacing=1.35)
    else:
        a.text(x+w/2,y+h*.5,heading,ha="center",va="center",size=14.5 if len(heading)>19 else 16,weight="bold",color=color)

def arrow(a,x1,y1,x2,y2,label="",color=MUTED):
    a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=17,linewidth=1.8,color=color))
    if label:
        a.text((x1+x2)/2,(y1+y2)/2+4,label,ha="center",va="bottom",size=11,color=color,
               bbox=dict(facecolor=BG,edgecolor="none",pad=1))

def save(f,key):
    f.savefig(DEST/f"wave3-inst-{key}.png",dpi=140,facecolor=BG)
    plt.close(f)

def row(a, items, y=37, h=37, gap=6):
    w=(100-gap*(len(items)+1))/len(items)
    for j,(heading,detail,color) in enumerate(items):
        x=gap+j*(w+gap)
        box(a,x,y,w,h,heading,detail,color)
        if j:
            arrow(a,x-gap+.4,y+h*.50,x-.4,y+h*.50)

def bar_chart(key,title,sub,footer,labels,values,axislabel,colors=None, fmt=None):
    f,a=create(title,sub,footer)
    f.subplots_adjust()
    a.set_position([.24,.19,.70,.60])
    y=np.arange(len(labels))
    colors=colors or [BLUE,TEAL,ORANGE,GOLD][:len(labels)]
    a.barh(y,values,color=colors,height=.52)
    a.set_yticks(y,labels)
    a.invert_yaxis()
    a.set_xlabel(axislabel,labelpad=9)
    a.set_xlim(0,max(values)*1.26)
    a.spines[["top","right","left"]].set_visible(False)
    a.tick_params(axis="y",length=0)
    a.grid(axis="x",alpha=.2)
    a.set_axisbelow(True)
    for i,v in enumerate(values):
        a.text(v+max(values)*.025,i,fmt(v) if fmt else f"{v:,g}",va="center",weight="bold",size=16)
    save(f,key)

# 00 interconnections
f,a=diagram("One nation, several electrical systems","Synchronous connection and regional market membership describe different layers.")
for x,label,d,col in [(3,"Western","Western regions\n+ Canada",TEAL),(36,"Eastern","Eastern regions\n+ Canada",BLUE),(69,"ERCOT","Most Texas load",ORANGE)]:
    box(a,x,57,28,26,label,d,col)
a.text(50,93,"THREE PRINCIPAL LOWER-48 SYNCHRONOUS INTERCONNECTIONS",ha="center",size=13,weight="bold",color=MUTED)
box(a,13,12,54,25,"SPP RTO after April 2026","Institutional services in parts of Western and Eastern",TEAL)
arrow(a,31,38,18,56); arrow(a,48,38,50,56)
a.text(84,26,"Electrical networks\nremain distinct.",ha="center",size=15,color=MUTED,weight="bold")
save(f,"00a")
f,a=diagram("Available energy is not deliverable energy","A completely fictional exchange between two asynchronous systems.","Fictional amounts; no real interconnection, operating limit or forecast is represented.")
box(a,3,38,28,42,"System A","500 MW surplus",TEAL)
box(a,36,47,28,24,"Connection","120 MW maximum",BLUE)
box(a,69,38,28,42,"System B","200 MW additional\nneed",ORANGE)
arrow(a,31,59,36,59); arrow(a,64,59,69,59)
a.text(50,23,"200 MW need − 120 MW exchange = 80 MW still needed",ha="center",size=18,weight="bold")
save(f,"00b")

# 01 FERC
f,a=diagram("Which institution handles which question?","Responsibility follows the service and legal jurisdiction, not merely the company.")
box(a,4,55,44,31,"FERC","Covered interstate wholesale sales\nInterstate transmission terms",BLUE)
box(a,52,55,44,31,"State regulators","Generally regulated retail rates\nLocal utility service and plans",TEAL)
box(a,4,12,44,31,"NERC / FERC","Bulk-power standards development,\napproval and enforcement",ORANGE)
box(a,52,12,44,31,"Owners / operators","Operate and maintain assets;\ncoordination under applicable rules",BLUE)
save(f,"01a")
f,a=create("The logic of a regulated revenue requirement","An illustrative annual transmission cost recovery calculation.","Fictional cost components and simple volumetric rate; real tariffs differ.")
a.set_position([.10,.34,.82,.41]); vals=[3,2,4,1]; names=["O&M","Depreciation","Return","Other"]
left=0
for v,n,c in zip(vals,names,[BLUE,TEAL,ORANGE,GOLD]):
    a.barh([0],[v],left=left,color=c,height=.42)
    a.text(left+v/2,0,f"{n}\n${v}m",ha="center",va="center",size=14,weight="bold",color="white" if c!=GOLD else INK)
    left+=v
a.set_xlim(0,10); a.set_yticks([]); a.set_xlabel("Annual revenue requirement ($ millions)")
a.spines[["top","right","left"]].set_visible(False)
f.text(.5,.14,"$10m ÷ 500,000 MWh = $20/MWh",ha="center",weight="bold",size=19)
save(f,"01b")

# 02 NERC
f,a=diagram("Standards and operation are separate functions","The U.S. statutory bulk-power reliability framework.")
box(a,5,70,40,22,"Congress","Section 215 framework",BLUE)
box(a,55,70,40,22,"NERC","Develops standards",TEAL)
box(a,5,37,40,22,"FERC","Approves and oversees",BLUE)
box(a,55,37,40,22,"Regional entities","Monitor and enforce",TEAL)
box(a,25,4,50,22,"Registered entities","Meet applicable obligations; operate assets",ORANGE)
arrow(a,25,70,25,59); arrow(a,55,80,45,51); arrow(a,75,70,75,59)
arrow(a,25,37,38,26); arrow(a,75,37,62,26)
save(f,"02a")
f,a=create("Contracted capability ≠ available capability","A fictional system with an illustrative 100 MW criterion.","Fictional teaching criterion; not a NERC standard or an actual system.")
a.set_position([.16,.22,.77,.54])
a.barh([0,1],[130,90],color=[BLUE,TEAL],height=.55)
a.set_yticks([0,1],["Contracted","Available"])
a.invert_yaxis(); a.set_xlim(0,150); a.axvline(100,c=ORANGE,ls="--",lw=2.5)
a.text(103,-.48,"100 MW criterion",color=ORANGE,weight="bold",size=13)
a.text(133,0,"130",va="center",weight="bold")
a.text(87,1,"90",va="center",ha="right",weight="bold",color="white")
a.text(103,1,"10 MW gap",va="center",color=ORANGE,weight="bold",size=13)
a.set_xlabel("Capability (MW)");a.spines[["top","right","left"]].set_visible(False)
save(f,"02b")

# 03 RTO
f,a=diagram("An RTO coordinates, but usually does not own","A regional market sits among asset owners and retail institutions.")
box(a,28,65,44,28,"Independent RTO","Dispatch, market rules, planning",TEAL)
box(a,2,17,28,28,"Generators","Own production\nassets",BLUE)
box(a,36,17,28,28,"Transmission","Own high-voltage\nnetwork assets",BLUE)
box(a,70,17,28,28,"Load-serving entities","Procure energy\nfor customers",ORANGE)
for xx in (16,50,84): arrow(a,50,65,xx,45)
save(f,"03a")
bar_chart("03b","Sharing low-cost generation can save money","Same fictional 90 MWh requirement; one hour of production.","Fictional resource costs; ignores other system costs and market settlement.",
          ["No sharing","40 MWh shared","25 MWh shared"],[5400,4200,4650],"Variable production cost ($)",fmt=lambda n:f"${n:,.0f}")

# 04 ERCOT
f,a=diagram("ERCOT market and retail delivery are different","Simplified institutional relationships in areas with retail choice.")
box(a,32,67,36,24,"ERCOT","System and wholesale coordination",TEAL)
box(a,3,29,28,25,"Generators","Produce energy",BLUE)
box(a,36,29,28,25,"Delivery utility","Maintains wires",BLUE)
box(a,69,29,28,25,"Retail supplier","Procures and bills",ORANGE)
box(a,31,1,38,16,"Customer",color=INK)
for xx in (17,50,83): arrow(a,50,67,xx,54)
arrow(a,17,29,36,17); arrow(a,50,29,50,17); arrow(a,83,29,64,17)
save(f,"04a")
f,a=diagram("Two settlements, one actual consumption","An invented one-hour energy purchase with a day-ahead position.","Fictional energy settlement; excludes other fees, credits and contract terms.")
box(a,5,40,42,40,"Day-ahead","90 MWh × $45/MWh\n= $4,050",BLUE)
box(a,53,40,42,40,"Real-time difference","10 MWh × $70/MWh\n= $700",TEAL)
a.text(50,22,"100 MWh actual consumption  •  $4,750 total",ha="center",weight="bold",size=19)
save(f,"04b")

# 05 PJM
f,a=diagram("Electricity markets buy three different products","Energy, capacity and ancillary services address different needs.")
box(a,3,39,29,44,"Capacity","Future availability\nCredited MW",BLUE)
box(a,35.5,39,29,44,"Energy","Delivered electricity\nMWh",TEAL)
box(a,68,39,29,44,"Ancillary services","Support capabilities\nProduct-specific units",ORANGE)
a.text(50,20,"A commitment of capability is not yet delivered energy.",ha="center",size=16,weight="bold")
save(f,"05a")
f,a=diagram("One resource, two separate revenue calculations","Fictional gross values across different time periods.","Fictional figures, not PJM settlement rates; costs and other items are excluded.")
box(a,4,32,44,55,"Capacity • one year","50 MW × $100/MW-day\n× 365 days\n\n$1,825,000",BLUE)
box(a,52,32,44,55,"Energy • four hours","50 MW × 4 hours\n× $45/MWh\n\n$9,000",TEAL)
a.text(50,13,"The dollar totals cover different products and periods.",ha="center",weight="bold",size=15)
save(f,"05b")

# 06 MISO
f,a=diagram("Three milestones in MISO's institutional history","Market coordination evolved separately from asset ownership.","Source: MISO history and 2019 audited annual report.")
row(a,[("2001","FERC approves\nRTO status",BLUE),("2005","Organized energy\nmarket begins",TEAL),("2013","Southern\nexpansion",ORANGE)],y=36,h=39)
a.text(50,18,"A broader institution coordinates existing and new resources.",ha="center",weight="bold",size=15)
save(f,"06a")
f,a=create("Combined peak can be lower than summed peaks","A fictional three-interval comparison of two regions.","Fictional load series; no deliverability or reserve requirement is assumed.")
a.set_position([.12,.19,.82,.58]); x=np.arange(3)
n=np.array([120,160,130]); s=np.array([150,130,180])
a.bar(x,n,color=BLUE,width=.48,label="North");a.bar(x,s,bottom=n,color=TEAL,width=.48,label="South")
for i,v in enumerate(n+s): a.text(i,v+7,f"{v}",ha="center",weight="bold")
a.axhline(340,c=ORANGE,ls="--",lw=2)
a.text(2.32,344,"340 MW summed peaks",ha="right",color=ORANGE,size=12,weight="bold")
a.set_ylim(0,380);a.set_ylabel("MW");a.set_xticks(x,["Interval 1","Interval 2","Interval 3"])
a.legend(loc="upper left",bbox_to_anchor=(0,1.10),ncol=2,frameon=False,fontsize=12)
a.spines[["top","right"]].set_visible(False)
save(f,"06b")

# 07 CAISO
f,a=create("Solar changes the shape of remaining demand","A four-point, fictional daily net-load example.","Fictional data; simplified net load is gross demand minus solar output.")
a.set_position([.12,.18,.83,.60]);x=np.arange(4);gross=np.array([200,240,280,260]);solar=np.array([30,150,80,0])
for v,label,c in [(gross,"Gross demand",BLUE),(solar,"Solar",GOLD),(gross-solar,"Net load",TEAL)]:
    a.plot(x,v,marker="o",lw=3.2,label=label,color=c)
a.annotate("+110 MW net",xy=(2,200),xytext=(1.17,113),weight="bold",color=TEAL,arrowprops=dict(arrowstyle="->",color=TEAL))
a.set_ylabel("MW");a.set_ylim(0,320);a.set_xticks(x,["8 a.m.","Noon","4 p.m.","8 p.m."])
a.legend(loc="upper center",bbox_to_anchor=(.5,1.10),ncol=3,frameon=False,fontsize=12)
a.spines[["top","right"]].set_visible(False);a.grid(axis="y",alpha=.2)
save(f,"07a")
f,a=diagram("One market platform, different services","The Western Energy Imbalance Market began operating in 2014.")
box(a,4,19,92,70,"","",TEAL)
a.text(50,80,"Wider WEIM participation",ha="center",size=17,weight="bold",color=TEAL)
box(a,10,28,34,39,"CAISO core footprint","Full regional market and\nsystem coordination",BLUE)
box(a,55,28,34,39,"Other participants","Certain real-time exchanges;\nother roles retained",ORANGE)
arrow(a,44,49,55,49)
a.text(50,6,"Service participation is not common ownership or a uniform legal jurisdiction.",ha="center",size=13,weight="bold")
save(f,"07b")

# 08 NYISO
f,a=diagram("A network constraint changes marginal cost","Simplified lossless two-location model; not a New York grid map.","Fictional numbers and connection, not actual prices or infrastructure.")
box(a,3,33,28,49,"Location A","Cost $30/MWh\n150 MW capability\n120 MW used",TEAL)
box(a,37,45,26,26,"Delivery","120 MW maximum",BLUE)
box(a,69,33,28,49,"Location B","Cost $45/MWh\n180 MW demand\n60 MW local supply",ORANGE)
arrow(a,31,58,37,58);arrow(a,63,58,69,58)
a.text(50,19,"Marginal price at A: $30  •  At B: $45 per MWh",ha="center",size=17,weight="bold")
save(f,"08a")
bar_chart("08b","Delivery restrictions can raise production cost","Identical fictional 180 MWh energy requirement over an hour.",
          "Fictional dispatch calculation; excludes losses and other costs.",
          ["Unrestricted","Restricted"],[5850,6300],"Total production cost ($)",fmt=lambda n:f"${n:,.0f}")

# 09 ISO-NE
f,a=diagram("Electricity is part of a larger energy system","Heating demand and fuel markets can influence generation economics.")
box(a,4,69,41,21,"Weather and activity","Shape heating and power demand",BLUE)
box(a,55,69,41,21,"Heating consumption","Uses upstream energy",TEAL)
box(a,4,37,41,21,"Electric demand","Requires electrical output",BLUE)
box(a,55,37,41,21,"Upstream fuel supply","Fuel availability and price",TEAL)
box(a,27,4,46,21,"Generation and coordination","Match feasible supply and demand",ORANGE)
arrow(a,45,80,55,80);arrow(a,24,69,24,58);arrow(a,75,69,75,58);arrow(a,24,37,39,25);arrow(a,75,37,61,25)
save(f,"09a")
bar_chart("09b","Fuel price affects the cost of producing electricity","Assumed 7 MMBtu of fuel per MWh of output.",
          "Fictional plant heat rate and fuel prices; excludes non-fuel costs.",
          ["$4/MMBtu gas","$10/MMBtu gas"],[28,70],"Fuel cost ($/MWh)",fmt=lambda n:f"${n:.0f}")

# 10 SPP
f,a=diagram("SPP: a timeline of market coordination","The physical network and its institutions have different histories.","Source: SPP institutional history and April 2026 expansion announcement.")
for x,y,yr,label,c in [(4,58,"1941","Power pool",BLUE),(36,58,"2004","RTO status",TEAL),(68,58,"2007","Imbalance market",ORANGE),(20,12,"2014","Integrated market",BLUE),(52,12,"2026","Western expansion",TEAL)]:
    box(a,x,y,28,31,yr,label,c)
arrow(a,32,73,36,73);arrow(a,64,73,68,73);arrow(a,82,58,48,43);arrow(a,48,27,52,27)
save(f,"10a")
f,a=create("Deliverability determines the potential saving","Fictional low-cost supply substitutes for $45/MWh energy at $30/MWh.",
             "Teaching example only; no actual market or physical transfer limits.")
a.set_position([.13,.20,.80,.57]);x=np.array([0,30,60]); y=x*15
a.plot(x,y,marker="o",lw=3.3,color=TEAL,ms=9)
for xx,yy in zip(x,y): a.text(xx,yy+45,f"${yy:,}",ha="center",weight="bold")
a.set_xlim(-5,65);a.set_ylim(0,1100);a.set_xlabel("Fictional one-hour delivered exchange (MWh)");a.set_ylabel("Savings ($)")
a.spines[["top","right"]].set_visible(False);a.grid(alpha=.2)
save(f,"10b")

# 11 Southern / Georgia
f,a=diagram("A traditional regulated utility supply model","Associated utility functions coexist with separately owned wholesale resources.")
box(a,4,57,43,27,"Utility-owned generation","Production under utility planning",BLUE)
box(a,53,57,43,27,"Independent sellers","Bilateral wholesale purchases",TEAL)
box(a,27,29,46,18,"Utility network and delivery",color=BLUE)
box(a,27,2,46,17,"Retail customers",color=ORANGE)
arrow(a,25,57,39,47);arrow(a,75,57,61,47);arrow(a,50,29,50,19)
save(f,"11a")
f,a=create("Georgia Power's 2025 resource-plan decision","New production for 2029–2031 as described in the PSC's dated decision.",
             "Source: Georgia PSC, July 15, 2025. Conditional planning range, not installed or delivered capacity.")
a.set_position([.12,.34,.83,.41])
a.barh([0],[6000],color=BLUE,height=.36)
a.barh([0],[2500],left=6000,color=TEAL,height=.36)
a.text(3000,0,"6,000 MW\nminimum",ha="center",va="center",weight="bold",color="white",size=17)
a.text(7250,0,"2,500 MW\nif need shown",ha="center",va="center",weight="bold",color="white",size=15)
a.set_xlim(0,9000);a.set_yticks([]);a.set_xlabel("New production quantity (MW)");a.spines[["top","right","left"]].set_visible(False)
f.text(.5,.13,"Maximum of 8,500 MW contingent on demonstrated need.",ha="center",weight="bold",size=16)
save(f,"11b")
