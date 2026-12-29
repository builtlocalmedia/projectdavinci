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
        for p,q in zip(pos,v):a.text(p,q+mx*.03,f"{q:g}",ha="center",fontsize=13,weight="bold")
    a.set_xticks(x,labels);a.set_ylabel(ylabel);a.set_ylim(0,mx*1.24);a.legend(loc="upper left",frameon=False,labelcolor=FG,fontsize=12)
    save(f,name,foot)
ILL="Illustrative assumptions from the accompanying lesson; not measured hardware performance."

# GPU scheduling
f=fig("A kernel becomes groups of cooperating threads","Conceptual NVIDIA CUDA execution hierarchy");a=dia(f)
box(a,.03,.72,.22,.22,"Kernel grid","many blocks",BLUE)
box(a,.39,.72,.23,.22,"Thread block","assigned to one SM",TEAL)
arrow(a,.25,.83,.39,.83)
box(a,.72,.66,.25,.33,"SM","shared memory",AMBER)
arrow(a,.63,.83,.72,.83)
for i in range(4):
    box(a,.14+i*.19,.30,.16,.16,f"Warp {i}","32 lanes",BLUE)
    arrow(a,.84,.66,.22+i*.19,.46,GRID)
a.text(.5,.12,"Example: independent warps let a scheduler issue ready work while others wait.",ha="center",color=MUT)
save(f,"gpu-architecture-1")
f=fig("Same useful payload, different memory traffic","One 32-thread warp reads 32 four-byte words")
a=dia(f)
for row,scattered in enumerate([False,True]):
    y=.72-row*.45
    a.text(.03,y+.17,"Scattered segments" if scattered else "Adjacent aligned words",weight="bold",fontsize=16)
    n=32 if scattered else 4
    for i in range(n):
        x=.04+i*(.88/32); w=.88/32*.86
        a.add_patch(Rectangle((x,y-.005),w,.12,facecolor=GRID,edgecolor=BLUE,lw=1))
        a.add_patch(Rectangle((x,y-.005),w*(.125 if scattered else 1),.12,facecolor=TEAL,lw=0))
    a.text(.04,y-.11,"32 × 32 B = 1,024 B; 128 B useful" if scattered else "4 × 32 B = 128 B; all 128 B useful",fontsize=15,color=AMBER if scattered else TEAL)
save(f,"gpu-architecture-2","Illustrative 32-byte aligned segments; excludes reuse and caching. Source: CUDA Best Practices Guide.")

# Tensor core matrix product
f=fig("One matrix multiply, many reused values","The highlighted row and column produce output 58");a=dia(f)
def matrix(a,x,y,rows,highlight=None):
    h=.12;w=.079
    for i,row in enumerate(rows):
        for j,v in enumerate(row):
            c=TEAL if highlight and highlight(i,j) else GRID
            a.add_patch(Rectangle((x+j*w,y-i*h),w*.92,h*.90,facecolor=c,edgecolor=BG))
            a.text(x+j*w+w*.46,y-i*h+h*.45,str(v),ha="center",va="center",color=BG if c==TEAL else FG,weight="bold",fontsize=16)
matrix(a,.07,.59,[[1,2,3],[4,5,6]],lambda i,j:i==0)
a.text(.34,.56,"×",fontsize=30)
matrix(a,.43,.71,[[7,8],[9,10],[11,12]],lambda i,j:j==0)
a.text(.64,.56,"=",fontsize=30)
matrix(a,.73,.59,[[58,64],[139,154]],lambda i,j:i==0 and j==0)
a.text(.50,.19,"1 × 7 + 2 × 9 + 3 × 11 = 58",ha="center",fontsize=24,weight="bold",color=TEAL)
save(f,"tensor-cores-1","Original worked example; matrix entries are illustrative.")
bar("Reuse reduces external-memory traffic","Same 128 × 128 matrix multiplication in two simplified implementations","tensor-cores-2",["Ideal reuse","Repeated loads"],[.131072,8.454144],"Traffic (MB decimal)",ILL,fmt=lambda v:f"{v:.3f}")

# HBM cross-section
f=fig("HBM moves the interface into the package","Vertical memory stacks and short, wide package-level wiring");a=dia(f)
a.add_patch(Rectangle((.04,.12),.92,.1,facecolor=GRID))
a.text(.50,.17,"Package substrate / dense routing",ha="center",va="center",weight="bold")
a.add_patch(Rectangle((.38,.25),.24,.22,facecolor=BLUE));a.text(.50,.36,"Logic die",ha="center",color=BG,weight="bold",fontsize=18)
for x in [.09,.70]:
    for j in range(4):a.add_patch(Rectangle((x,.26+j*.115),.20,.10,facecolor=TEAL,edgecolor=BG))
    for dx in [.035,.1,.165]:a.plot([x+dx,x+dx],[.27,.70],color=AMBER,lw=2,ls=":")
    a.text(x+.1,.78,"HBM stack",ha="center",weight="bold")
    arrow(a,x+.1,.24,.50,.24,TEAL)
a.text(.5,.63,"Vertical vias connect dies",ha="center",fontsize=14,color=AMBER)
save(f,"high-bandwidth-memory-1")
group_bar("A weight read has a bandwidth floor","Weight size divided by sustained memory bandwidth","high-bandwidth-memory-2",["40 GB weights","80 GB weights"],[("2 TB/s",[20,40]),("4 TB/s",[10,20])],"Transfer floor (ms)",ILL)

# Interconnect local domains
f=fig("A fast local fabric cannot widen a shared cut","Two server domains connected by a distinct network");a=dia(f)
for i in range(2):
    x=.04+i*.62
    for j in range(4):
        box(a,x+(j%2)*.16,.69-(j//2)*.22,.13,.16,f"GPU {i*4+j}","",BLUE)
        arrow(a,x+(j%2)*.16+.065,.69-(j//2)*.22,x+.145,.28,GRID)
    box(a,x,.09,.29,.17,"Local fabric","fast intra-node",TEAL)
arrow(a,.33,.17,.66,.17,AMBER)
a.text(.5,.28,"Shared boundary",ha="center",weight="bold",color=AMBER)
save(f,"gpu-interconnects-1")
bar("Crossing time depends on the bottleneck","100 GB transferred across one unidirectional boundary","gpu-interconnects-2",["25 GB/s","50 GB/s","100 GB/s"],[4,2,1],"Serialization floor (s)",ILL)

flow("MapReduce divides work and recombines answers","Each stage has a separate physical communications cost","distributed-computing-1",[("Input shards","records"),("Map workers","(state, 1)"),("Shuffle","group by key"),("Reduce","sum counts")])
f=fig("Ten percent serial work limits speedup","Ideal strong scaling of a fixed workload");a=axis(f)
n=np.arange(1,65);a.plot(n,1/(.10+.90/n),color=TEAL,lw=3);a.axhline(10,color=AMBER,ls="--")
a.set(xlabel="Worker count",ylabel="Ideal speedup (×)",ylim=(0,11));a.text(34,10.2,"Absolute upper bound = 10×",color=AMBER)
a.scatter([1,2,10],[1,1/(.1+.9/2),1/(.1+.9/10)],c=BLUE,s=75)
save(f,"distributed-computing-2","Amdahl model: no communication or scheduling overhead.")

f=fig("Three ways to put a model on more devices","Distinct partitions create distinct communication dependencies");a=dia(f)
for i,(t,b) in enumerate([("Data parallel","Different batches"),("Tensor parallel","One operation sharded"),("Pipeline parallel","Different layer stages")]):
    x=.02+i*.33
    a.text(x+.145,.94,t,ha="center",weight="bold",fontsize=16)
    a.text(x+.145,.84,b,ha="center",color=MUT,fontsize=12)
    for j in range(3):
        box(a,x+j*.10,.47,.09,.25,["Model","Shard","Stage"][i]+f"\n{j+1}","",[BLUE,TEAL,AMBER][i])
        if j<2:arrow(a,x+j*.10+.09,.60,x+(j+1)*.10,.60,GRID)
    a.text(x+.145,.25,["Combine gradients","Share partial results","Pass activations"][i],ha="center",fontsize=12,color=MUT)
save(f,"distributed-model-training-1")
bar("Training allocates more than weights","20 billion parameters, illustrative mixed-precision optimizer scheme","distributed-model-training-2",["Weights","Gradients","Master copy","Two moments"],[40,40,80,160],"GB decimal",ILL+" Activations and runtime excluded.")

flow("The path from one GPU to another node","A network adapter may move data directly from registered GPU memory","ai-networking-1",[("GPU memory","node A"),("Network adapter","DMA"),("Switch fabric","queues"),("Network adapter","node B GPU")])
f=fig("A single late rank determines completion","90 ms compute, then collective; no overlap");a=axis(f,[.12,.17,.82,.58])
for i in range(8):
    a.barh(i,90,color=BLUE);a.barh(i,30 if i==7 else 10,left=90,color=AMBER if i==7 else TEAL)
a.axvline(100,color=MUT,ls=":");a.axvline(120,color=AMBER,ls="--");a.set(xlim=(0,128),xlabel="Time (ms)",yticks=np.arange(8),yticklabels=[f"Rank {i}" for i in range(8)]);a.invert_yaxis();a.grid(axis="x",color=GRID)
save(f,"ai-networking-2","Illustrative timeline. Blue: compute. Teal/amber: collective.")

f=fig("Reduce-scatter then all-gather","Illustrative four-rank sum");a=dia(f)
for i in range(4):
    y=.76-i*.19
    box(a,.02,y,.27,.14,f"[{10**i}, {2*10**i}, {3*10**i}, {4*10**i}]","",BLUE)
    arrow(a,.29,y+.07,.38,y+.07)
    box(a,.38,y,.19,.14,str((i+1)*1111),"",TEAL)
    arrow(a,.57,y+.07,.64,y+.07)
    box(a,.64,y,.34,.14,"[1111, 2222, 3333, 4444]","",AMBER)
for x,t in [(.155,"Inputs"),(.475,"Reduced chunks"),(.81,"All-gather outputs")]:a.text(x,.98,t,ha="center",fontsize=14,weight="bold")
save(f,"collective-communications-1","Original example; each row corresponds to a rank.")
f=fig("Ring all-reduce bounds the bytes per rank","Input buffer 800 MB; payload sent across both phases");a=axis(f)
n=np.array([2,4,8,16,32,64]);v=1.6*(n-1)/n
a.plot(n,v,color=TEAL,marker="o",lw=3);a.axhline(1.6,color=AMBER,ls="--");a.set(xlabel="Rank count",ylabel="GB sent per rank",ylim=(0,1.82));a.scatter([8],[1.4],s=100,color=BLUE);a.text(11,1.27,"8 ranks: 1.4 GB",color=BLUE)
save(f,"collective-communications-2","Equal chunks; excludes headers, latency, routing and algorithm variations.")

f=fig("Scale-up and scale-out serve different exchanges","Fast local communication and a wider network are complementary");a=dia(f)
for i in range(3):
    x=.025+i*.33
    box(a,x,.5,.29,.40,f"Domain {i+1}","GPU ↔ GPU ↔ GPU",BLUE)
    arrow(a,x+.145,.50,.5,.29)
box(a,.25,.07,.50,.21,"Broader fabric","between domains",TEAL)
save(f,"scale-up-and-scale-out-1")
group_bar("Equal payload, unequal critical path","Setup, bandwidth and independent overlap affect exposed time","scale-up-and-scale-out-2",["Local link","Wider link"],[("24 small",[24.24,242.4]),("One large",[24.01,240.1]),("Large with overlap",[24.01,140.1])],"Time (ms)","Illustrative. 100 ms overlap only on wider large exchange.")

flow("One prompt, sequential generation","Prefill builds context; decode reuses and extends it","inference-optimization-1",[("Prompt","known tokens"),("Prefill","process context"),("KV cache","save history"),("Decode","one next token")])
group_bar("Higher throughput can feel slower","Single sequence vs four concurrent sequences","inference-optimization-2",["Batch of 1\n20 ms/step","Batch of 4\n32 ms/step"],[("Per user",[50,31.25]),("Aggregate",[50,125])],"Output tokens/s",ILL)

f=fig("Move data through local processing elements","Conceptual systolic matrix array");a=dia(f)
for i in range(4):
    for j in range(4):
        x=.27+j*.145;y=.75-i*.17
        box(a,x,y,.105,.12,"MAC","",BLUE)
        if j<3:arrow(a,x+.105,y+.06,x+.145,y+.06,TEAL)
        if i<3:arrow(a,x+.052,y,x+.052,y-.05,AMBER)
    arrow(a,.13,.81-i*.17,.27,.81-i*.17,TEAL)
    arrow(a,.322+i*.145,.99,.322+i*.145,.87,AMBER)
a.text(.04,.53,"Inputs",color=TEAL,fontsize=14,weight="bold")
a.text(.81,.91,"Weights",color=AMBER,fontsize=14,weight="bold")
a.text(.69,.10,"Local partial sums",color=MUT,fontsize=14)
save(f,"ai-accelerators-1")
bar("Faster arithmetic, smaller application gain","Amdahl model; only the original matrix fraction is accelerated","ai-accelerators-2",["10% matrix","50% matrix","90% matrix"],[100/91,100/55,100/19],"Total speedup (×)",ILL,fmt=lambda v:f"{v:.2f}×")
