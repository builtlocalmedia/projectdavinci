"""Original PDV interdisciplinary history graphics. No third-party imagery."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "shared-assets"
BG = "#111923"; FG = "#ecf5f8"; MUT = "#a9bdcb"; GRID = "#344756"
BLUE = "#65cfea"; GOLD = "#f6c46e"; GREEN = "#8be0b4"; PINK = "#f6a4ae"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":18,"text.color":FG,"axes.labelcolor":MUT,"xtick.color":MUT,"ytick.color":MUT,"axes.edgecolor":GRID,"text.parse_math":False})

def frame(title, subtitle, source):
    fig=plt.figure(figsize=(12,7), dpi=120, facecolor=BG)
    fig.text(.055,.92,title,fontsize=27,fontweight="bold")
    fig.text(.055,.86,subtitle,color=MUT,fontsize=17)
    fig.text(.055,.045,source,color=MUT,fontsize=13)
    return fig

def save(fig, name):
    fig.savefig(OUT/f"id-{name}.png",dpi=120,facecolor=BG)
    plt.close(fig)

def bars(name,title,subtitle,source,labels,vals,unit,maxval=None,colors=None):
    fig=frame(title,subtitle,source)
    ax=fig.add_axes([.25,.18,.67,.59],facecolor=BG)
    ind=list(range(len(vals)))
    ax.barh(ind, vals, color=colors or [BLUE,GOLD,GREEN,PINK][:len(vals)],height=.48)
    ax.set_yticks(ind,labels)
    ax.invert_yaxis(); ax.set_xlabel(unit, labelpad=10)
    limit=maxval or max(vals)*1.25
    ax.set_xlim(0,limit)
    ax.xaxis.grid(True,color=GRID,alpha=.65)
    ax.set_axisbelow(True)
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.tick_params(length=0)
    for i,v in enumerate(vals):
        ax.text(v+.017*limit,i, f"{v:g}",va="center",fontweight="bold",fontsize=20)
    save(fig,name)

def flow(name,title,subtitle,source,items,foot,loop=False):
    fig=frame(title,subtitle,source)
    ax=fig.add_axes([.04,.19,.92,.57]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    n=len(items); w=.2 if n==4 else .25
    xs=[.02+i*(.96-w)/(n-1) for i in range(n)]
    palette=[BLUE,GOLD,GREEN,PINK]
    for i, ((title_,desc),x) in enumerate(zip(items,xs)):
        ax.add_patch(FancyBboxPatch((x,.28),w,.53,boxstyle="round,pad=.011,rounding_size=.025",facecolor="#1b2a39",edgecolor=palette[i],linewidth=2.3))
        ax.text(x+w/2,.70,title_,fontsize=19,fontweight="bold",va="top",ha="center",color=palette[i],linespacing=1.08)
        ax.text(x+w/2,.49,desc,fontsize=15,va="top",ha="center",linespacing=1.20)
        if i<n-1:
            ax.add_patch(FancyArrowPatch((x+w+.015,.55),(xs[i+1]-.014,.55),arrowstyle="-|>",mutation_scale=18,color=MUT,linewidth=1.8))
    if loop:
        # Explicit feedback along lower edge, separated from labels
        ax.plot([xs[-1]+w/2,xs[-1]+w/2,xs[0]+w/2],[.26,.12,.12],color=MUT,lw=1.8)
        ax.add_patch(FancyArrowPatch((xs[0]+w/2,.12),(xs[0]+w/2,.26),arrowstyle="-|>",mutation_scale=17,color=MUT,lw=1.8))
    fig.text(.055,.12,foot,color=FG,fontsize=15)
    save(fig,name)

def wealth():
    flow("wealth-dutch-ledger","One account transfer settles a trade","Conceptual diagram · 100 agreed bank units","Original PDV illustration · historical institution: Amsterdam exchange bank, 1609",
         [("Buyer","Balance falls\nby 100"),("Bank ledger","Debit buyer\nCredit seller"),("Seller","Balance rises\nby 100")],"No physical coin transfer between these two account holders.")
    bars("wealth-dutch-discount","When nominal money is not equal in value","Illustrative payment for the same invoice: 100 nominal units","Original PDV example · assumes a 5% cash discount; not an historical price",
         ["Coins (5% discount)","Agreed bank units"],[95,100],"Value in agreed units",115)
    bars("wealth-britain-cost","A machine is not always cheaper","Hypothetical costs for identical daily production","Original PDV example · 80 vs 32 labor-hours; machine adds 50 units/day",
         ["High wage: manual","High wage: machine","Low wage: manual","Low wage: machine"],[160,114,40,66],"Daily cost (hypothetical currency units)",185,[BLUE,GOLD,BLUE,GOLD])
    flow("wealth-britain-learning","Adoption can change the next invention","Conceptual feedback loop · industrial learning","Original PDV synthesis · mechanism, not a claim of historical inevitability",
         [("Incentive","Labor or fuel\nprices reward\na design"),("Adoption","Factories buy\nand use\nmachines"),("Experience","Mechanics\nidentify faults\nand costs"),("Redesign","Better tools\nand processes\nwiden markets")],"Wider markets can justify further redesign.",True)
    bars("wealth-japan-recovery","Japan's postwar reconstruction","Historical estimate · real GNP per person, 1934–36 = 100","Source: Kosai, The Postwar Japanese Economy, 1945–1973",
         ["1946","1953"],[55,100],"Real GNP per person (index)",115)
    flow("wealth-japan-learning","Equipment becomes productive capability","Conceptual catch-up cycle","Original PDV synthesis · no quantitative claim",
         [("Investment","Finance buys\nequipment and\ntraining"),("Production","Existing skills\noperate new\nprocesses"),("Improvement","Feedback\nreveals defects\nand solutions"),("Sales","Customer orders\nfund further\nupgrades")],"Investment is productive only if complementary capability develops.",True)
    bars("wealth-korea-employment","From predominantly agricultural employment","Observed historical shares · agriculture, forestry and fishing","Source: OECD, Towards Better Social and Employment Security in Korea (2018)",
         ["1963","2015"],[63,5.2],"Share of total employment (%)",75)
    flow("wealth-korea-discipline","The customer as an external benchmark","Conceptual export-learning cycle","Original PDV synthesis · buyer feedback does not prove subsidy profitability",
         [("Credit","Finance enables\nnew machinery"),("Manufacture","Firm makes\nmore parts"),("Buyer test","Quality and\nprice influence\norders"),("Correction","Improved\nprocess saves\nresources")],"Repeat orders provide evidence of improvement, not certainty of profit.",True)
    flow("wealth-botswana-conversion","Extracted minerals change the asset mix","Conceptual stock-to-flow-to-stock conversion","Original PDV synthesis · no numerical Botswana budget assumptions",
         [("Minerals","Finite stock\nshrinks during\nextraction"),("Receipts","Government\nreceives some\nproceeds"),("Allocation","Public services,\ninfrastructure,\nor savings"),("Future","Value depends\non asset quality\nand upkeep")],"Current income alone does not measure national wealth.")
    bars("wealth-botswana-budget","The same shock, different budget capacity","Illustrative annual budget · revenue falls from 100 to 70","Original PDV example · 60 units mineral revenue falls to 30; other revenue 40",
         ["Original revenue","Revenue after shock","Buffered obligations","Fully committed"],[100,70,70,100],"Annual units",115,[BLUE,BLUE,GREEN,PINK])


def decline():
    bars("decline-rome-tax","Revenue falls faster than obligations","Hypothetical agrarian state · effective collection rate 20%","Original PDV illustration · not a reconstruction of Roman revenues",
         ["Prior revenue","Revenue after loss","Obligations"],[20,13,18],"Annual accounting units",24,[BLUE,GOLD,PINK])
    flow("decline-rome-feedback","Fiscal capacity can reinforce its own decline","Conceptual mechanism · initial causes may differ","Original PDV synthesis · not a reconstruction of one historical sequence",
         [("Tax base","Less taxable\nproduction"),("Revenue","Fewer resources\nfor government"),("Capacity","Reduced ability\nto sustain\nservices"),("Collection","Effective tax\nbase can\nshrink further")],"A reinforcing feedback can amplify an existing disturbance.",True)
    bars("decline-maya-rainfall","How severe were the drought intervals?","Modeled rainfall reduction relative to present-day conditions","Source: Evans et al., Science (2018), Lake Chichancanab isotope analysis",
         ["Lower estimate","Upper estimate","Peak up to"],[41,54,70],"Annual precipitation reduction (%)",82,[BLUE,BLUE,GOLD])
    flow("decline-maya-chain","The climate signal is not the social outcome","Conceptual causal chain · geography and institutions mediate effects","Original PDV synthesis · no city-specific climate reconstruction",
         [("Rainfall","Lower input\nto water\nbalance"),("Farming","Crop stress\nand storage\npressure"),("Households","Food needs,\ninventories,\ntrade"),("Response","Mobility,\nadaptation,\npolitics")],"Similar climate stresses can produce different outcomes.")
    flow("decline-angkor-history","Multiple stresses, not one abrupt collapse","Historical evidence · approximate periods, not to scale","Sources: Buckley et al., PNAS (2010); Penny et al., PNAS (2019)",
         [("Early 1300s","Declining land\nuse indicators"),("1330s–1360s","Prolonged\ndrought"),("Late 1300s","Moat no longer\nmaintained"),("1400s–1420s","Another\ndrought")],"Archaeological and climate evidence describe different variables.")
    flow("decline-angkor-feedback","A network is both physical and social","Conceptual interaction of water redistribution and upkeep","Original PDV synthesis · not a map or actual hydraulic reconstruction",
         [("Water stress","Flooding or\nsediment alters\nconditions"),("Delivery","Flows and\nservice\nchange"),("Upkeep","Repair demands\ncompete for\nresources"),("Capacity","Deterioration\ncan compound\nfuture stress")],"Maintenance capacity can change as occupation changes.",True)
    flow("decline-ottoman-history","Borrowing, default, then revenue control","Historical milestones · not to scale","Sources: Eldem (2005); The British Journal for the History of Science (2021)",
         [("1854","First overseas\nloan"),("1875","Partial payment\nsuspension"),("1876","Full default"),("1881","Public Debt\nAdministration")],"The empire continued for decades after debt restructuring.")
    bars("decline-ottoman-budget","Rigid obligations reduce room for reform","Hypothetical revenue falls from 100 to 85; obligations remain 85","Original PDV illustration · 25 fixed service + 60 other commitments",
         ["Prior total revenue","Revenue after shock","Fixed obligations","Prior free margin"],[100,85,85,15],"Annual accounting units",115,[BLUE,BLUE,PINK,GREEN])
    bars("decline-soviet-returns","More machinery, smaller proportional gain","Illustrative change from 100 to 120 machinery units; output 200 to 216","Original PDV illustration · output per machinery unit falls 2 to 1.8",
         ["Initial machines","Later machines","Initial output","Later output"],[100,120,200,216],"Indexed machinery or output units (different measures)",250,[BLUE,BLUE,GOLD,GOLD])
    flow("decline-soviet-feedback","Recorded output can conceal the real constraint","Conceptual information and incentive problem","Original PDV synthesis · not a description of every Soviet enterprise",
         [("Targets","Plan rewards\nreported\nvolume"),("Reporting","Local faults\nmay remain\nobscured"),("Allocation","More capital\nassigned where\nnot needed"),("Return","True bottleneck\nremains\nunresolved")],"Quality and user needs are necessary feedback, not just volume.")
if __name__ == "__main__":
    if len(sys.argv)==1 or sys.argv[1]=="wealth": wealth()
    if len(sys.argv)==1 or sys.argv[1]=="decline": decline()
