"""Reproducible original illustrations. All numeric figures illustrative, not vendor measurements."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np
OUT=Path(__file__).resolve().parents[2]/"shared-assets"
BG="#102033"; FG="#f3f8ff"; MUT="#c2d2e2"; GRID="#405978"; BLUE="#78baf3"; TEAL="#4bd1b7"; AMBER="#ffd180"; PINK="#e9a1bc"; PANEL="#213950"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":14,"figure.facecolor":BG,"axes.facecolor":BG,"text.color":FG,"axes.labelcolor":FG,"xtick.color":FG,"ytick.color":FG,"axes.spines.top":False,"axes.spines.right":False,"axes.spines.left":False,"axes.spines.bottom":False})
def fig(title,sub):
    f=plt.figure(figsize=(11,6.4),dpi=130)
    f.text(.05,.94,title,fontsize=24,weight="bold",va='top')
    f.text(.05,.861,sub,fontsize=14,color=MUT,va='top')
    return f
def save(f,name,foot="Original PDV teaching illustration; conceptual, not to scale."):
    f.text(.05,.046,foot,fontsize=11,color=MUT,va='bottom')
    f.canvas.draw()
    for t in f.texts:
        width=t.get_window_extent(f.canvas.get_renderer()).width
        if width > f.bbox.width*.90: t.set_fontsize(t.get_fontsize()*f.bbox.width*.90/width)
    f.savefig(OUT/f"p2-infra-{name}.png",dpi=130,facecolor=BG)
    plt.close(f)
def dia(f):
    a=f.add_axes([.05,.13,.9,.64]);a.set_xlim(0,1);a.set_ylim(0,1);a.axis('off');return a
def box(a,x,y,w,h,t,b='',c=GRID):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.006,rounding_size=.015",edgecolor=c,facecolor=PANEL,lw=1.6))
    tt=a.text(x+w/2,y+h*(.65 if b else .5),t,ha="center",va="center",weight="bold",fontsize=15)
    a.figure.canvas.draw()
    available=a.get_window_extent().width*w*.90
    if tt.get_window_extent().width>available: tt.set_fontsize(15*available/tt.get_window_extent().width)
    if b:a.text(x+w/2,y+h*.28,b,ha="center",va="center",fontsize=12,color=MUT)
def arrow(a,x,y,X,Y,c=TEAL):
    a.annotate("",(X,Y),(x,y),arrowprops=dict(arrowstyle="-|>",lw=2,color=c))
def flow(title,sub,name,items,foot="Original PDV teaching illustration; conceptual, not to scale."):
    f=fig(title,sub);a=dia(f);w=(.94-.065*(len(items)-1))/len(items);x=.03
    for i,(t,b) in enumerate(items):
        box(a,x,.27,w,.42,t,b,[BLUE,TEAL,AMBER,PINK][i%4])
        if i<len(items)-1:arrow(a,x+w,.48,x+w+.065,.48)
        x+=w+.065
    save(f,name,foot)
def axis(f,rect=(.14,.18,.78,.55)):
    a=f.add_axes(rect);a.grid(axis="y",color=GRID,alpha=.6);a.set_axisbelow(True);a.tick_params(length=0);return a
def bar(title,sub,name,labels,values,ylabel,foot,colors=None,fmt=None):
    f=fig(title,sub);a=axis(f);x=np.arange(len(labels))
    a.bar(x,values,color=colors or [BLUE,TEAL,AMBER,PINK][:len(labels)],width=.62)
    a.set_xticks(x,labels);a.set_ylabel(ylabel);a.set_ylim(0,max(values)*1.24)
    for i,v in enumerate(values):a.text(i,v+max(values)*.035,fmt(v) if fmt else f"{v:g}",ha="center",weight="bold",fontsize=15)
    save(f,name,foot)
def group_bar(title,sub,name,labels,series,ylabel,foot):
    f=fig(title,sub);a=axis(f);x=np.arange(len(labels));mx=max(max(v) for _,v in series);w=.70/len(series)
    for i,(tag,v) in enumerate(series):
        pos=x+(i-(len(series)-1)/2)*w
        a.bar(pos,v,width=w*.91,label=tag,color=[BLUE,TEAL,AMBER][i])
        for p,q in zip(pos,v):a.text(p,q+mx*.03,f"{q:.2f}".rstrip("0").rstrip("."),ha="center",fontsize=13,weight="bold")
    a.set_xticks(x,labels);a.set_ylabel(ylabel);a.set_ylim(0,mx*1.24);a.legend(loc="lower left",bbox_to_anchor=(0,1.01),frameon=False,labelcolor=FG,fontsize=12,ncol=len(series))
    save(f,name,foot)
ILL="Illustrative assumptions from the accompanying lesson; not measured hardware performance."

# Training costs
bar("Time reduction lowers rental cost","2,000 accelerators at a fictional $3 per device-hour","frontier-model-training-costs-1",["30 days","27 days","24 days"],[4.32,3.888,3.456],"Rental (USD millions)","Illustrative flat rental; no other costs.",fmt=lambda v:f"${v:.3f}m")
f=fig("The same investment, more or fewer useful hours","$60m equipment, 4 years, 2,000 accelerator slots");a=axis(f)
u=np.linspace(.2,1,81);y=15e6/(2000*365*24*u)
a.plot(u*100,y,color=TEAL,lw=3);a.scatter([30,60],[15e6/(2000*365*24*.3),15e6/(2000*365*24*.6)],color=AMBER,s=75)
for p in [30,60]:
 v=15e6/(2000*365*24*p*.01);a.text(p+2,v+.12,f"${v:.2f}",color=AMBER,weight="bold")
a.set(xlabel="Allocated utilization (%)",ylabel="Depreciation per allocated device-hour ($)",ylim=(0,5.0))
save(f,"frontier-model-training-costs-2","Illustrative straight-line accounting; excludes energy, labor, financing and facilities.")

# Inference economics
bar("Fixed hourly cost is spread across output","$8 in equipment rental per service hour","inference-economics-1",["25 tokens/s","50 tokens/s","100 tokens/s"],[8/.09,8/.18,8/.36],"USD per million output tokens","Illustrative average generation; excludes all non-rental costs.",fmt=lambda v:f"${v:.2f}")
group_bar("The cheaper attempt may cost more per success","Detectable independent successes; no review expense","inference-economics-2",["Model A (50%)","Model B (90%)"],[("Per attempt",[2,3]),("Per success",[4,3/.9])],"Cost (US cents)","Illustrative constant independent probabilities; real failures may be correlated.")

# Open weights
f=fig("A model release has multiple independent layers","The availability of weights doesn't establish full openness");a=dia(f)
layers=[("Architecture","structure"),("Weights","learned state"),("Inference code","execute it"),("Training information","how it learned"),("Terms","what is permitted")]
for i,(t,b) in enumerate(layers):
    y=.82-i*.15;box(a,.10,y,.39,.12,t,"",[BLUE,TEAL,AMBER,BLUE,PINK][i]);a.text(.56,y+.06,b,ha="left",va="center",fontsize=15,color=MUT)
save(f,"open-weights-vs-proprietary-ai-1","Conceptual distinctions; actual artifact availability and terms vary by release.")
f=fig("Two hosting patterns shift responsibility","Separate hosting location from model licensing");a=dia(f)
for i,(t,b,detail) in enumerate([("Hosted API","Provider serves the model","Customer integrates and checks output"),("Self-hosted weights","Organization serves the model","Organization also maintains runtime")]):
    x=.03+i*.49
    box(a,x,.59,.45,.29,t,b,BLUE if i==0 else TEAL)
    arrow(a,x+.225,.59,x+.225,.45)
    box(a,x,.13,.45,.30,"Operations",detail,AMBER)
save(f,"open-weights-vs-proprietary-ai-2")

# Sovereign compute
flow("Sovereignty spans an industrial dependency chain","Control over one layer does not ensure control over the others","sovereign-ai-1",[("Physical inputs","power, chips"),("Compute","cluster, software"),("Models","weights, data"),("Applications","people, services")])
bar("Nominal capacity is not effective access","Illustrative 1,000-slot center over 30 days","sovereign-ai-2",["Nominal","95% available","70% assigned"],[720,684,478.8],"Thousand accelerator-hours","Illustrative capacity accounting, not a real national cluster.")

# Work and employment
f=fig("Drafting is only one part of a workweek","Hypothetical original 40-hour job, same output and quality");a=axis(f,[.21,.20,.72,.54])
labs=["Original","Drafting faster","+ quality review"];draft=[12,6,6];other=[28,28,28];review=[0,0,2]
for i in range(3):
 a.barh(i,other[i],color=BLUE);a.barh(i,draft[i],left=other[i],color=TEAL);a.barh(i,review[i],left=other[i]+draft[i],color=AMBER)
 a.text(other[i]+draft[i]+review[i]+.3,i,str(other[i]+draft[i]+review[i])+" h",va="center",fontsize=13)
a.set(yticks=range(3),yticklabels=labs,xlim=(0,45),xlabel="Hours");a.invert_yaxis();a.grid(axis="x",color=GRID)
save(f,"ai-and-employment-1","Illustrative; blue other tasks, teal drafting, amber added review.")
bar("Occupational exposure is not job loss","ILO modeled 2025 shares; highest category is a subset of some exposure","ai-and-employment-2",["Some exposure","Highest exposure"],[25,3.3],"Share of global employment (%)","Source: ILO, Generative AI and Jobs, 2025. Approximate some exposure; not observed job loss.",fmt=lambda v:f"{v:g}%")

# National security
flow("A model is not an authorization","Illustrative accountable decision support; no tactical application","ai-national-security-1",[("Evidence","provenance"),("Model","prediction"),("Review","corroborate"),("Decision","accountable")])
f=fig("A high-accuracy classifier can raise many false alerts","10,000 reports; 100 urgent, 95 correctly flagged");a=dia(f)
for i,(title_,val,where) in enumerate([("True alerts","95","actually urgent"),("False alerts","99","routine reports"),("Missed urgent","5","not flagged"),("Correct routine","9,801","not flagged")]):
 x=.04+(i%2)*.49;y=.48-(i//2)*.41
 box(a,x,y,.43,.34,val,"",TEAL if i in (0,3) else AMBER)
 a.text(x+.215,y+.07,title_+" • "+where,ha="center",fontsize=12,color=MUT)
save(f,"ai-national-security-2","Illustrative confusion counts; overall accuracy 98.96%; alert precision 49.0%.")
# AGI
f=fig("Generality cannot be captured by a single axis","Conceptual dimensions, not evaluated model scores");a=dia(f)
for i,(t,b) in enumerate([("Breadth","variety of tasks"),("Depth","level of performance"),("Autonomy","independent action")]):
 x=.035+i*.325
 box(a,x,.28,.29,.41,t,b,[BLUE,TEAL,AMBER][i])
a.text(.5,.12,"Compare tools, prior experience and recovery requirements as well.",ha="center",fontsize=15,color=MUT)
save(f,"artificial-general-intelligence-1")
f=fig("Long tasks amplify small step-level error rates","Hypothetical independent steps; all must succeed");a=axis(f)
n=np.arange(1,51)
for p,c in [(.98,TEAL),(.95,AMBER)]:
 a.plot(n,100*p**n,color=c,lw=3,label=f"{p*100:g}% per step")
 a.scatter([20],[100*p**20],color=c,s=70)
 a.text(21,100*p**20+2,f"{100*p**20:.1f}%",color=c,weight="bold")
a.set(xlabel="Required steps",ylabel="All steps succeed (%)",ylim=(0,105));a.legend(frameon=False,loc="upper right",labelcolor=FG)
save(f,"artificial-general-intelligence-2","Illustrative independence assumption; real tasks may allow recovery and have correlated failures.")

# Alignment
f=fig("A proxy can diverge from the real purpose","Illustrative ticket handling; no assumption of model intent");a=dia(f)
box(a,.31,.74,.38,.22,"Goal","help customers",TEAL)
arrow(a,.5,.74,.5,.60)
box(a,.30,.38,.4,.22,"Measured proxy","tickets closed",BLUE)
arrow(a,.42,.38,.26,.25);arrow(a,.58,.38,.74,.25)
box(a,.04,.05,.43,.20,"Resolve and close","proxy and goal agree",TEAL)
box(a,.53,.05,.43,.20,"Close unanswered","proxy rises; goal fails",AMBER)
save(f,"ai-alignment-and-existential-risk-1")
flow("A risk claim contains multiple causal links","Each link needs its own evidence; no probabilities assigned","ai-alignment-and-existential-risk-2",[("Observed behavior","specific test"),("Deployment","context and access"),("Oversight","failure or detection"),("Consequence","impact and recovery")])

group_bar("Same average, different ability profiles","Two imaginary systems; all task categories equally weighted","theories-of-intelligence-1",["Language","Spatial","Rule-learning"],[("System A",[90,60,60]),("System B",[70,70,70])],"Accuracy (%)","Illustrative equal 70% averages; not a real benchmark.")
group_bar("Matched initial scores can hide transfer differences","Unfamiliar presentation with the underlying rule preserved","theories-of-intelligence-2",["Initial set","New presentation"],[("System A",[9,2]),("System B",[9,8])],"Correct out of 10","Illustrative tests; do not establish the exact internal reasoning mechanism.")
f=fig("Scaling produces diminishing modeled returns","Illustrative reducible prediction loss with exponent 0.2");a=axis(f)
c=np.geomspace(1,100,150);l=c**(-.2)
a.plot(c,l,color=TEAL,lw=3);a.set_xscale("log");a.set(xlabel="Compute (relative to baseline)",ylabel="Relative reducible loss",ylim=(0,1.08));a.scatter([2,10],[2**-.2,10**-.2],s=75,color=AMBER)
a.text(2.2,2**-.2+.04,"2×: 0.871",color=AMBER);a.text(11,10**-.2+.04,"10×: 0.631",color=AMBER)
save(f,"ai-scaling-limits-1","Example functional form; exponent is hypothetical, not a measured scaling law.")
f=fig("Doubling devices does not halve elapsed time","Same numerical job with a fixed component and added overhead");a=axis(f,[.23,.18,.68,.55])
base=[80,40,40];fixed=[20]*3;over=[0,0,10]
for i in range(3):
 a.barh(i,base[i],color=BLUE);a.barh(i,fixed[i],left=base[i],color=TEAL);a.barh(i,over[i],left=base[i]+fixed[i],color=AMBER)
 a.text(base[i]+fixed[i]+over[i]+1,i,f"{base[i]+fixed[i]+over[i]} h",va="center",fontsize=13)
a.set(yticks=range(3),yticklabels=["Original","2× accelerators","2× + overhead"],xlim=(0,111),xlabel="Elapsed hours");a.invert_yaxis();a.grid(axis="x",color=GRID)
save(f,"ai-scaling-limits-2","Illustrative; blue divisible work, teal fixed work, amber added coordination.")
