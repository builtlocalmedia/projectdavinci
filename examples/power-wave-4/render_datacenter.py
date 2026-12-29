"""Original fictional data center teaching graphics, no proprietary artwork."""
from pathlib import Path
from math import isclose
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "shared-assets"
BG = "#f5f8fc"
INK = "#172f44"
MUTED = "#486174"
BLUE = "#12669a"
TEAL = "#14765d"
ORANGE = "#9c461a"
EDGE = "#d4dfe5"
WHITE = "#ffffff"
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"axes.unicode_minus":False,"text.parse_math":False})

def canvas(title, sub, height=7.0):
    f = plt.figure(figsize=(10,height),facecolor=BG)
    f.text(.06,.95,title,ha="left",va="top",fontweight="bold",fontsize=25,color=INK)
    f.text(.06,.895,sub,ha="left",va="top",fontsize=15.2,color=MUTED)
    a=f.add_axes([.06,.12,.88,.68]); a.set_xlim(0,100);a.set_ylim(0,100);a.axis("off")
    return f,a

def box(a,x,y,w,h,head,body="",color=BLUE,fill=WHITE):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.65,rounding_size=2.0",ec=color,fc=fill,lw=1.8))
    a.text(x+w/2,y+h*(.67 if body else .5),head,ha="center",va="center",color=color,fontweight="bold",fontsize=17.2)
    if body:
        a.text(x+w/2,y+h*.27,body,ha="center",va="center",color=INK,fontsize=14.0,linespacing=1.1)

def arrow(a,start,end,color=MUTED):
    a.add_patch(FancyArrowPatch(start,end,arrowstyle="-|>",color=color,lw=2.0,mutation_scale=16))

def save(f,name,footer):
    f.text(.06,.045,footer,ha="left",va="bottom",fontsize=12.4,color=MUTED)
    f.savefig(OUT / f"wave4-datacenter-{name}.png",dpi=140,facecolor=BG)
    plt.close(f)

# 1. Block-level functions, not equipment locations or wiring detail.
f,a=canvas("The journey from grid to silicon","Electricity is transformed, conditioned and distributed",8.0)
boxes=[
    (6,79,53,15,"Supply","Utility electrical energy",BLUE),
    (6,58,53,15,"Condition and protect","Voltage conversion • continuity",BLUE),
    (6,37,53,15,"Distribute","Facility and rack power",BLUE),
    (6,16,53,15,"Compute","DC electronics",TEAL)
]
for x,y,w,h,t,d,c in boxes: box(a,x,y,w,h,t,d,c)
for i in range(len(boxes)-1):
    x,y,w,h,*_=boxes[i]; x2,y2,w2,h2,*_=boxes[i+1]
    arrow(a,(x+w/2,y-.8),(x2+w2/2,y2+h2+.8))
box(a,68,43,27,29,"Heat","Losses plus IT\nheat production",ORANGE)
for y in [65.5,44.5,23.5]:
    arrow(a,(60,y),(67,57.5),ORANGE)
a.text(81.5,34,"Removed by cooling",ha="center",va="center",color=ORANGE,fontsize=14.2,fontweight="bold")
arrow(a,(81.5,42),(81.5,37),ORANGE)
save(f,"chain","Conceptual functional blocks only • not a physical site plan")

# 2. Capacity versus energy: one stored reserve, different loads.
E=1.0; eta=.90; loads=[6,7.2]; times=[60*E*eta/p for p in loads]
assert isclose(times[0],9) and isclose(times[1],7.5)
f,a=canvas("Same energy, different ride-through","Fictional example • 1 MWh usable stored DC energy",7.0)
box(a,4,72,42,20,"1.0 MWh","Usable energy",BLUE)
box(a,54,72,42,20,"0.9 MWh","Delivered at 90% efficiency",TEAL)
arrow(a,(47,82),(53,82))
for y,p,t,col in zip([47,19],loads,times,[BLUE,TEAL]):
    a.text(4,y+12,f"{p:g} MW protected load",ha="left",va="bottom",color=INK,fontweight="bold",fontsize=16.5)
    a.add_patch(Rectangle((4,y),88,10,color="#e1e9ef"))
    a.add_patch(Rectangle((4,y),88*t/10,10,color=col))
    a.text(4+88*t/10-2,y+5,f"{t:g} min",ha="right",va="center",color=WHITE,fontweight="bold",fontsize=17)
for i in range(0,11,2):
    x=4+88*i/10
    a.text(x,12,str(i),ha="center",va="top",fontsize=13,color=MUTED)
a.text(48,3.5,"Minutes of idealized output",ha="center",va="center",fontsize=14,color=MUTED)
save(f,"runtime","Illustrative constant load • actual battery runtime varies")

# 3. Redundancy at a defined boundary. Capacity blocks, not wiring.
f,a=canvas("Capacity redundancy at one boundary","3 MW required • each module represents 1 MW",7.0)
def module(x,y,color,txt="1"):
    a.add_patch(FancyBboxPatch((x,y),8.5,13,boxstyle="round,pad=.3,rounding_size=1.15",ec=color,fc=color,lw=1.2))
    a.text(x+4.25,y+6.5,txt,ha="center",va="center",fontweight="bold",color=WHITE,fontsize=16.8)
for y,label,count,total,notes in [(74,"N",3,"3 MW","Required capacity"),(45,"N+1",4,"4 MW","One extra module"),(16,"2N",6,"6 MW","Two full groups")]:
    a.text(2,y+10,label,ha="left",va="center",color=INK,fontweight="bold",fontsize=22)
    for i in range(count):
        x=19+9.6*i+(3 if count==6 and i>=3 else 0)
        col=TEAL if (count==6 and i>=3) or (count==4 and i==3) else BLUE
        module(x,y,col)
    a.text(97,y+6.5,total,ha="right",va="center",fontweight="bold",color=INK,fontsize=17)
    a.text(19,y-2,notes,ha="left",va="top",fontsize=14,color=MUTED)
save(f,"redundancy","Abstract installed capacity only • ratings do not establish availability")

# 4. Annual energy boundary, density comparison in one visual.
it=1.2; site=1.5; overhead=site-it; hours=8760
assert isclose(site/it,1.25) and isclose(it*hours,10512) and isclose(site*hours,13140)
assert isclose(overhead*hours,2628) and 60*20==15*80==1200
f,a=canvas("A site energy budget","Fictional example • equal IT load, different rack density",9.0)
a.text(4,96,"Average power at the site boundary",ha="left",va="center",fontweight="bold",fontsize=16.5,color=INK)
x,y,w,h=4,70,92,18
a.add_patch(Rectangle((x,y),w*it/site,h,fc=BLUE))
a.add_patch(Rectangle((x+w*it/site,y),w*overhead/site,h,fc=ORANGE))
a.text(x+w*it/site/2,y+h/2,"1.2 MW IT",color=WHITE,fontweight="bold",fontsize=19,va="center",ha="center")
a.text(x+w*(it/site+overhead/site/2),y+h/2,"0.3 MW",ha="center",va="center",color=WHITE,fontsize=15.4,fontweight="bold")
a.text(4,64,"IT: 10,512 MWh/year",ha="left",va="center",fontsize=15,color=BLUE,fontweight="bold")
a.text(96,64,"Overhead: 2,628 MWh/year",ha="right",va="center",fontsize=15,color=ORANGE,fontweight="bold")
a.text(4,56,"Site: 13,140 MWh/year",color=INK,ha="left",va="center",fontsize=15.4,fontweight="bold")
a.text(96,56,"PUE = 1.25",color=TEAL,ha="right",va="center",fontsize=18,fontweight="bold")
a.plot([4,96],[48,48],color=EDGE,lw=1.6)
a.text(4,42,"Two ways to concentrate 1.2 MW of IT power",color=INK,fontsize=16.5,ha="left",va="center",fontweight="bold")
# One compact size comparison, constant baseline.
for y,p,n,col in [(24,20,60,BLUE),(7,80,15,TEAL)]:
    a.text(4,y+5.5,f"{n} racks",ha="left",va="center",color=INK,fontsize=16,fontweight="bold")
    a.add_patch(Rectangle((28,y),66,11,color="#e1e9ef"))
    a.add_patch(Rectangle((28,y),66*p/80,11,color=col))
    if p==20:
        a.text(47,y+5.5,"20 kW/rack",ha="left",va="center",color=BLUE,fontsize=15.5,fontweight="bold")
    else:
        a.text(92,y+5.5,"80 kW/rack",ha="right",va="center",color=WHITE,fontsize=15.5,fontweight="bold")
save(f,"energy","Annual energy assumes constant averages for 8,760 hours • PUE = site / IT")
print("Four original visuals rendered; teaching-case arithmetic verified.")
