"""Regenerate the original Wave 1 teaching figures (Python 3, matplotlib, numpy).

All figures use idealized or explicitly illustrative inputs from the lesson text.
Run from anywhere: python examples/power-wave-1/render.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "shared-assets"
BG = "#f5f7fa"
INK = "#182d41"
BLUE = "#126eae"
ORANGE = "#ad430c"
GREEN = "#147450"
PURPLE = "#69499f"
MUTED = "#4c6071"
GRID = "#d1dae2"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 18, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "text.color": INK,
    "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.titleweight": "bold", "legend.frameon": False,
})

def chart(title, subtitle=None):
    fig, ax = plt.subplots(figsize=(8.2, 5.0), dpi=144)
    fig.subplots_adjust(left=.14, right=.95, top=.76 if subtitle else .82, bottom=.17)
    fig.text(.05, .94, title, fontsize=24, weight="bold", va="top")
    if subtitle:
        fig.text(.05, .85, subtitle, fontsize=15, color=MUTED, va="top")
    ax.grid(axis="y", color=GRID, linewidth=1.0, zorder=0)
    ax.set_axisbelow(True)
    return fig, ax

def diagram(title, subtitle=None):
    fig, ax = chart(title, subtitle)
    fig.subplots_adjust(left=.05, right=.95, top=.76 if subtitle else .82, bottom=.07)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    return fig, ax

def label(ax, x, y, text, *, size=18, color=INK, bold=False, ha="center", va="center"):
    ax.text(x, y, text, ha=ha, va=va, fontsize=size, color=color,
            weight="bold" if bold else "normal", zorder=5)

def wire(ax, points, color=INK, lw=2.7, style="-"):
    x, y = zip(*points)
    ax.plot(x, y, style, lw=lw, color=color, solid_capstyle="round", clip_on=False)

def arrow(ax, p, q, color=BLUE, width=3, style="-|>"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=18,
                                 color=color, lw=width, shrinkA=0, shrinkB=0))

def box(ax, x, y, w, h, text, color=BLUE, fill="#ffffff", size=17):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=.10",
                                facecolor=fill, edgecolor=color, linewidth=2.2, zorder=4))
    label(ax, x+w/2, y+h/2, text, size=size, color=color, bold=True)

def dot(ax, x, y, c=INK):
    ax.add_patch(Circle((x,y), .07, facecolor=c, edgecolor=c))

def save(fig, name):
    fig.savefig(OUT / f"wave1-{name}.png", dpi=144)
    plt.close(fig)

# 1. Source, closed path, load
f,a = diagram("Energy transfer in a closed circuit", "Conceptual direct-current circuit")
wire(a, [(2,1.55),(8,1.55),(8,4.7),(2,4.7),(2,1.55)])
box(a,1.05,2.12,1.9,2.0,"Source\n(voltage)",BLUE)
box(a,6.93,2.12,2.14,2.0,"Load\n(energy use)",ORANGE,size=15)
arrow(a,(3.3,4.7),(6.7,4.7)); label(a,5,5.22,"Conventional current",color=BLUE,bold=True)
arrow(a,(6.7,1.55),(3.3,1.55)); label(a,5,.85,"Return path",color=BLUE)
arrow(a,(3.2,3.12),(6.8,3.12),GREEN); label(a,5,3.72,"Energy delivered",size=16,color=GREEN,bold=True)
save(f,"electric-circuit")

# 2. Duty cycle
f,a = chart("Power is a rate; energy accumulates", "Illustrative heater: 2 kW for 15 min each hour")
xs = [0]; ys=[0]
for h in range(8):
    xs.extend([h,h+.25,h+.25,h+1]); ys.extend([2,2,0,0])
a.fill_between(xs,ys,color=BLUE,alpha=.25,step=None)
a.plot(xs,ys,color=BLUE,lw=2)
a.axhline(.5,color=ORANGE,ls="--",lw=2.5)
a.text(7.95,.55,"0.5 kW average",ha="right",va="bottom",fontsize=16,color=ORANGE,
       bbox=dict(facecolor=BG,edgecolor="none",pad=2))
a.text(4,2.27,"Shaded area = 4 kWh",ha="center",fontsize=19,weight="bold",color=BLUE)
a.set(xlim=(0,8), ylim=(0,2.6), xlabel="Time (hours)", ylabel="Power (kW)", xticks=np.arange(9), yticks=[0,1,2])
save(f,"duty-cycle")

# 3. Generator: flux vs induced EMF
f,a = chart("A generator needs changing flux", "Ideal coil · one revolution · normalized amplitudes")
t=np.linspace(0,360,500); r=np.deg2rad(t)
a.plot(t,np.cos(r),color=BLUE,lw=3,label="Magnetic flux")
a.plot(t,np.sin(r),color=ORANGE,lw=3,ls="--",label="Induced voltage")
a.axhline(0,c=GRID,lw=1.2)
a.axvline(90,c=MUTED,ls=":",lw=1.7)
a.scatter([90,90],[0,1],color=[BLUE,ORANGE],s=55,zorder=4)
a.set(xlim=(0,360),ylim=(-1.2,1.2),xticks=[0,90,180,270,360],yticks=[-1,0,1],
      xlabel="Rotation angle (degrees)")
f.subplots_adjust(bottom=.25)
a.legend(loc="upper center",bbox_to_anchor=(.48,-.31),fontsize=15,ncol=2,handlelength=1.9)
save(f,"generator")

# 4. AC/DC
f,a=chart("Direct vs alternating voltage","120 V DC and 120 V RMS AC (60 Hz sine wave)")
t=np.linspace(0,1000/60,600)
a.plot(t,np.full_like(t,120),color=BLUE,lw=3,label="DC: 120 V")
a.plot(t,120*np.sqrt(2)*np.sin(2*np.pi*60*t/1000),color=ORANGE,lw=3,label="AC: 120 V RMS")
a.axhline(0,color=GRID,lw=1.3)
a.set(xlim=(0,1000/60),ylim=(-190,190),xticks=[0,4.17,8.33,12.5,16.67],yticks=[-170,0,120,170],
      xlabel="Time (ms)",ylabel="Voltage (V)")
f.subplots_adjust(bottom=.25)
a.legend(loc="upper center",bbox_to_anchor=(.48,-.31),fontsize=15,ncol=2)
save(f,"ac-dc")

# 5. Three phase
f,a=chart("Three phases share one cycle","Balanced sinusoidal currents, 120° apart")
theta=np.linspace(0,360,600)
for ph, col, st, name in [(0,BLUE,"-","A"),(120,ORANGE,"--","B"),(240,GREEN,"-.","C")]:
    a.plot(theta,np.cos(np.deg2rad(theta-ph)),color=col,ls=st,lw=3,label=f"Phase {name}")
a.axhline(0,color=MUTED,ls=":",lw=2,label="A + B + C")
a.set(xlim=(0,360),ylim=(-1.2,1.2),xticks=[0,90,180,270,360],yticks=[-1,0,1],xlabel="Cycle position (degrees)")
f.subplots_adjust(bottom=.27)
a.legend(ncol=4,loc="upper center",bbox_to_anchor=(.48,-.35),fontsize=13,handlelength=1.6,columnspacing=.8)
save(f,"three-phase")

# 6. Wye / delta arrangements
f,a=diagram("Wye and delta connections","Balanced sinusoidal systems · ideal relationships")
label(a,2.45,5.73,"Wye (Y)",bold=True,size=21,color=BLUE)
label(a,7.55,5.73,"Delta (Δ)",bold=True,size=21,color=ORANGE)
nodes=[(2.45,4.85),(.95,2.45),(3.95,2.45)]
center=(2.45,3.25)
for i,(x,y) in enumerate(nodes):
    wire(a,[center,(x,y)],BLUE,4); dot(a,x,y,BLUE)
    label(a,x,y+(.30 if i==0 else -.32),["A","B","C"][i],size=14,color=BLUE,bold=True)
dot(a,*center,BLUE); label(a,2.75,3.25,"N",color=BLUE,size=15,ha="left")
nds=[(7.55,4.85),(6.05,2.45),(9.05,2.45)]
wire(a,nds+[nds[0]],ORANGE,4)
for i,(x,y) in enumerate(nds):
    dot(a,x,y,ORANGE); label(a,x,y+(.30 if i==0 else -.32),["A","B","C"][i],size=14,color=ORANGE,bold=True)
wire(a,[(5,.9),(5,5.35)],GRID,1.5)
label(a,2.45,1.36,"Vline = √3 × Vphase\nIline = Iphase",size=18,bold=True,color=BLUE)
label(a,7.55,1.36,"Vline = Vphase\nIline = √3 × Iphase",size=18,bold=True,color=ORANGE)
label(a,5,.16,"Conceptual only; not a wiring diagram.",size=14,color=MUTED)
save(f,"wye-delta")

# 7. Transformer
f,a=diagram("A transformer trades voltage for current","Ideal 10:1 step-down example")
# magnetic core represented by shared rectangular ring
a.add_patch(Rectangle((3,1.1),4,4,facecolor="#a8b6c2",edgecolor=MUTED,lw=1.5))
a.add_patch(Rectangle((3.65,1.75),2.7,2.7,facecolor=BG,edgecolor=MUTED,lw=1.5))
# coils shown as curves (symbolic, not actual count)
for y in np.linspace(1.6,4.6,9):
    a.plot([2.72,2.62,2.65,2.95,3.4,3.82,4.0,3.96,3.77],
           [y-.12,y-.02,y+.10,y+.16,y+.16,y+.10,y-.01,y-.11,y-.14],lw=2.3,c=BLUE)
for y in np.linspace(2.1,4.1,4):
    a.plot([6.12,6.0,6.03,6.3,6.6,7.22,7.38,7.33,7.15],
           [y-.12,y-.02,y+.10,y+.16,y+.16,y+.10,y-.01,y-.11,y-.14],lw=2.8,c=ORANGE)
label(a,1.43,3.9,"Primary",color=BLUE,bold=True);label(a,1.43,3.1,"2,400 V",color=BLUE,bold=True)
label(a,8.68,3.9,"Secondary",color=ORANGE,bold=True);label(a,8.68,3.1,"240 V",color=ORANGE,bold=True)
arrow(a,(4.05,4.78),(5.95,4.78),GREEN); arrow(a,(5.95,1.42),(4.05,1.42),GREEN)
label(a,5,3.0,"Shared\ncore",color=MUTED,bold=True)
label(a,5,.46,"10:1 turns ratio (symbolic); flux at one instant",size=15,bold=True)
save(f,"transformer")

# 8. Substation stages
def flow_vertical(title,subtitle,name,stages):
    f,a=diagram(title,subtitle)
    n=len(stages); height=.65; spacing=5.45/n
    for i,(left,right,col) in enumerate(stages):
        y=5.55-height-spacing*i
        box(a,.28,y,4.55,height,left,color=col,size=16)
        label(a,5.15,y+height/2,right,size=15,ha="left",color=MUTED)
        if i<n-1: arrow(a,(2.55,y),(2.55,y-spacing+height),MUTED,2)
    save(f,name)

flow_vertical("What happens at a substation?","Conceptual transmission-to-distribution path","substation",[
    ("Transmission line","Incoming supply",BLUE),("Protection + breaker","Detect and isolate faults",BLUE),
    ("High-voltage bus","Common connection point",BLUE),("Transformer","Reduces voltage",ORANGE),
    ("Lower-voltage bus","Routes output",ORANGE),("Distribution feeders","Supply local branches",GREEN)
])

# 9. Transmission loss
f,a=diagram("Voltage changes resistive losses","100 MW delivered · illustrative 4 Ω DC circuit")
label(a,2.6,5.45,"100 kV",size=23,bold=True,color=BLUE)
label(a,7.4,5.45,"500 kV",size=23,bold=True,color=GREEN)
label(a,2.6,4.69,"1,000 A",size=19,bold=True,color=BLUE)
label(a,7.4,4.69,"200 A",size=19,bold=True,color=GREEN)
label(a,.35,3.75,"I²R loss",size=16,ha="left",color=MUTED)
for x,h,col,value in [(2.1,2.1,BLUE,"4 MW"),(6.9,2.1*.16/4,GREEN,"0.16 MW")]:
    a.add_patch(Rectangle((x,1.03),1.0,h,facecolor=col))
    label(a,x+.5,1.14+h+(.17 if h>1 else .23),value,bold=True,color=col,size=20)
wire(a,[(.85,1.03),(9.15,1.03)],GRID,1.8)
label(a,5,.4,"5× voltage → 1/5 current → 1/25 loss",size=19,bold=True)
save(f,"transmission-loss")

# 10. Parallel paths
f,a=diagram("Parallel paths share the voltage","Illustrative DC resistances · same terminal difference")
wire(a,[(1.3,1.4),(1.3,4.5),(8.7,4.5),(8.7,1.4),(1.3,1.4)])
wire(a,[(.6,3),(1.3,3)]); wire(a,[(8.7,3),(9.4,3)])
dot(a,1.3,3); dot(a,8.7,3)
label(a,.75,3.48,"3 V",size=16,bold=True); label(a,9.25,3.48,"0 V",size=16,bold=True)
box(a,3.8,4.02,2.4,.96,"1 Ω",BLUE);box(a,3.8,.92,2.4,.96,"3 Ω",ORANGE)
arrow(a,(2,4.5),(3.5,4.5),BLUE); arrow(a,(2,1.4),(3.5,1.4),ORANGE)
label(a,6.95,5.12,"3 A",color=BLUE,bold=True);label(a,6.95,.78,"1 A",color=ORANGE,bold=True)
label(a,5,3,"4 A total | 3 V across each path",size=18,bold=True)
save(f,"parallel-paths")

# 11. HVDC link
f,a=diagram("HVDC links independent AC regions","Conversion at both ends enables controlled transfer")
box(a,.15,3.65,2,1.3,"AC region\nA",BLUE,size=16)
box(a,2.5,3.65,2,1.3,"AC → DC\nconverter",PURPLE,size=16)
box(a,5.5,3.65,2,1.3,"DC → AC\nconverter",PURPLE,size=16)
box(a,7.85,3.65,2,1.3,"AC region\nB",ORANGE,size=16)
for p,q in [((2.15,4.3),(2.47,4.3)),((4.5,4.3),(5.47,4.3)),((7.5,4.3),(7.82,4.3))]:arrow(a,p,q,GREEN,2.1)
label(a,5,5.44,"DC cable",color=GREEN,bold=True,size=16)
for x,c,ph in [(1.15,BLUE,0),(8.85,ORANGE,1.8)]:
    tt=np.linspace(0,2*np.pi,150)
    a.plot(x+.92*(tt/np.pi-1),2.30+.48*np.sin(tt+ph),c=c,lw=2.7)
wire(a,[(4.1,2.5),(5.9,2.5)],GREEN,3)
label(a,5,1.65,"DC voltage",color=GREEN,size=16)
label(a,5,.62,"AC frequency and phase need not match",bold=True,size=18)
save(f,"hvdc")

# 12. HVDC crossover
f,a=chart("Why distance changes the economics","Invented example · not project cost estimates")
d=np.linspace(0,800,500)
a.plot(d,80+1.5*d,c=BLUE,lw=3,label="AC: 80 + 1.5d")
a.plot(d,320+.9*d,c=ORANGE,lw=3,ls="--",label="DC: 320 + 0.9d")
a.scatter([400],[680],s=70,color=GREEN,zorder=5)
a.axvline(400,c=GREEN,ls=":",lw=2)
a.annotate("400 km\n$680m",xy=(400,680),xytext=(230,940),fontsize=16,color=GREEN,weight="bold",
           arrowprops=dict(arrowstyle="->",color=GREEN,lw=2))
a.set(xlim=(0,800),ylim=(0,1350),xticks=[0,200,400,600,800],yticks=[0,400,800,1200],xlabel="Route distance d (km)",ylabel="Cost ($ million)")
a.legend(loc="lower right",fontsize=14,frameon=True,facecolor=BG,framealpha=.98)
save(f,"hvdc-crossover")

# 13. Grid path
flow_vertical("From generation to customer","Illustrative voltage levels · not universal","grid-path",[
    ("Generation","Generator: 20 kV",BLUE),("Step-up transformer","Raises to 230 kV",BLUE),
    ("Transmission","Long-distance transfer",BLUE),("Substation step-down","Reduces to 13.8 kV",ORANGE),
    ("Distribution feeder","Local delivery",ORANGE),("Customer service","Local transformer to 120/240 V",GREEN)
])

# 14. US interconnections
f,a=diagram("Three major synchronous regions","Selected limited links · not a boundary map")
box(a,.3,3.6,3.1,1.45,"Western\nInterconnection",BLUE,size=15)
box(a,6.60,3.6,3.1,1.45,"Eastern\nInterconnection",ORANGE,size=15)
box(a,3.45,1.15,3.1,1.45,"Texas\nInterconnection",GREEN,size=15)
arrow(a,(3.52,4.32),(6.48,4.32),PURPLE,2.5,"<->")
arrow(a,(7.0,3.50),(6.0,2.70),PURPLE,2.5,"<->")
label(a,5,5.03,"Limited links",size=16,color=PURPLE,bold=True)
label(a,5,.45,"Each region maintains its own AC synchronism.",size=16,color=MUTED)
save(f,"interconnections")

# 15. Potential difference
f,a=diagram("Voltage measures energy per charge","Example: positive charge moves down 12 V of potential")
box(a,.55,3.55,3.25,1.55,"Higher potential\n12 V",BLUE,size=18)
box(a,6.2,1.22,3.25,1.55,"Reference\n0 V",ORANGE,size=18)
arrow(a,(3.9,4.15),(6.05,2.0),GREEN,3.2)
label(a,5.1,3.96,"+1 C",color=GREEN,bold=True,size=20)
label(a,4.7,1.53,"12 J of energy\ntransferred",color=GREEN,bold=True,size=17)
label(a,5,.42,"Difference: 12 V = 12 joules per coulomb",size=18,bold=True)
save(f,"potential-step")

# 16. Current
f,a=diagram("Current measures charge flow","Example: 3 C of charge crosses a plane in 2 seconds")
a.add_patch(Rectangle((.6,1.45),8.8,3.25,facecolor="#dce8ef",edgecolor=MUTED,lw=1.5))
wire(a,[(5,1.3),(5,4.87)],MUTED,2.2,"--")
label(a,5,5.28,"Measurement plane",size=16,color=MUTED)
for x,y in [(1.2,3.45),(2.3,2.0),(4.25,3.2),(5.9,2.25),(7.6,3.55),(8.75,2.5)]:
    a.add_patch(Circle((x,y),.18,fc=BG,ec=BLUE,lw=1.8))
    label(a,x,y,"−",color=BLUE,bold=True,size=14)
arrow(a,(8.7,3),(6,3),BLUE); label(a,7.3,4.17,"Electron drift",color=BLUE,size=16,bold=True)
arrow(a,(1.4,3),(4.0,3),ORANGE); label(a,2.8,4.17,"Conventional current",color=ORANGE,size=14,bold=True)
label(a,5,.6,"I = Δq / Δt = 3 C / 2 s = 1.5 A",size=20,bold=True)
save(f,"current-flow")

# 17. Ohm
f,a=chart("A fixed resistor has a linear response","Ideal 6 Ω resistor at constant temperature")
v=np.linspace(0,20,100);a.plot(v,v/6,c=BLUE,lw=3)
for x,y in [(6,1),(12,2),(18,3)]:
    a.scatter([x],[y],s=70,c=ORANGE,zorder=5)
    a.text(x+.45,y-.22,f"{x} V, {y} A",fontsize=16,color=ORANGE,weight="bold")
a.set(xlim=(0,21.5),ylim=(0,3.6),xticks=[0,6,12,18],yticks=[0,1,2,3],xlabel="Voltage (V)",ylabel="Current (A)")
save(f,"ohm")

# 18. Kirchhoff
f,a=diagram("Charge and energy balance a circuit","Illustrative ideal DC circuit")
# series path down common split
wire(a,[(1.3,4.8),(3.1,4.8),(6.25,4.8),(8.85,4.8),(8.85,1.1),(1.3,1.1),(1.3,4.8)])
wire(a,[(6.25,4.8),(6.25,1.1)])
box(a,.3,2.3,2,1.2,"12 V\nsource",PURPLE,size=16)
box(a,3.1,4.35,2.0,.9,"2 Ω",BLUE,size=18)
box(a,5.35,2.17,1.8,1.25,"6 Ω",ORANGE,size=18)
box(a,7.95,2.17,1.8,1.25,"6 Ω",ORANGE,size=18)
arrow(a,(1.8,4.8),(2.85,4.8),BLUE);label(a,2.3,5.35,"2.4 A",color=BLUE,bold=True,size=17)
for x in [6.25,8.85]:
    arrow(a,(x,4.48),(x,3.60),ORANGE)
    label(a,x+.14,4.05,"1.2 A",color=ORANGE,bold=True,ha="left",size=14)
dot(a,6.25,4.8);dot(a,6.25,1.1)
label(a,4.1,3.76,"4.8 V drop",size=16,color=BLUE,bold=True)
label(a,7.55,1.68,"7.2 V drop",size=16,color=ORANGE,bold=True)
label(a,5,.38,"2.4 A = 1.2 A + 1.2 A   |   12 V = 4.8 V + 7.2 V",size=15,bold=True)
save(f,"kirchhoff")

# 19. Impedance
f,a=diagram("Impedance has magnitude and phase","Illustrative series RL circuit · R=6 Ω, X=+8 Ω")
# equal scale set using coordinate ratio, shape approximate angle due axes distortion
p=(1.4,.85); q=(3.9,.85); r=(3.9,5.13)
arrow(a,p,q,BLUE); arrow(a,q,r,ORANGE); arrow(a,p,r,GREEN)
label(a,2.65,.41,"R = 6 Ω",color=BLUE,bold=True)
label(a,4.35,2.6,"X = +8 Ω",color=ORANGE,bold=True,ha="left")
label(a,1.85,3.6,"|Z| = 10 Ω",color=GREEN,bold=True)
label(a,2.60,1.48,"53.1°",size=16,bold=True)
label(a,7.25,4.7,"Inductive\ncurrent lags",size=17,bold=True,color=MUTED)
save(f,"impedance")

# 20-21. Reactive waveform examples
def reactive(name,title,subtitle,phase):
    f,a=chart(title,subtitle)
    t=np.linspace(0,360,500); x=np.deg2rad(t)
    a.plot(t,np.sin(x),color=BLUE,lw=3,label="Voltage")
    a.plot(t,np.sin(x+np.deg2rad(phase)),color=ORANGE,lw=3,ls="--",label="Current")
    a.axhline(0,color=GRID,lw=1)
    a.set(xlim=(0,360),ylim=(-1.25,1.25),xticks=[0,90,180,270,360],yticks=[-1,0,1],xlabel="Cycle position (degrees)")
    f.subplots_adjust(bottom=.25)
    a.legend(loc="upper center",bbox_to_anchor=(.48,-.31),fontsize=15,ncol=2)
    save(f,name)
reactive("inductance","Ideal inductor: voltage leads","Voltage leads current by 90° · normalized sine waves",-90)
reactive("capacitance","Ideal capacitor: current leads","Current leads voltage by 90° · normalized sine waves",90)

# 22. Power factor comparison
f,a=diagram("Low power factor increases current","Same real power: 10 kW · 250 V RMS")
for y,amp,pf,c in [(4.15,40,"PF = 1.0",BLUE),(2.45,50,"PF = 0.8",ORANGE)]:
    label(a,.1,y+.48,pf,size=17,color=c,bold=True,ha="left")
    a.add_patch(Rectangle((.1,y-.48),amp/50*7,.7,fc=c))
    label(a,.22+amp/50*7,y-.13,f"{amp} A",color=c,bold=True,ha="left",size=20)
label(a,5,.77,"25% more current → 1.56× conductor loss",size=18,bold=True)
label(a,5,.21,"Assumes unchanged conductor resistance.",size=14,color=MUTED)
save(f,"pf")

# 23. AC instantaneous power
f,a=chart("AC power can briefly flow backward","Illustrative 60° current lag · normalized amplitudes")
t=np.linspace(0,360,600); rad=np.deg2rad(t)
v=np.cos(rad); i=np.cos(rad-np.pi/3); p=v*i
a.plot(t,v,c=BLUE,lw=2.4,label="Voltage")
a.plot(t,i,c=ORANGE,lw=2.4,ls="--",label="Current")
a.plot(t,p,c=GREEN,lw=3.3,label="Instantaneous power")
a.axhline(0,color=MUTED,lw=1.4)
a.axhline(.25,color=GREEN,lw=1.8,ls=":",label="Mean power")
a.fill_between(t,p,0,where=p<0,color=PURPLE,alpha=.18)
a.set(xlim=(0,360),ylim=(-1.2,1.2),xticks=[0,90,180,270,360],yticks=[-1,0,1],xlabel="Cycle position (degrees)")
f.subplots_adjust(bottom=.32)
a.legend(loc="upper center",bbox_to_anchor=(.48,-.39),fontsize=14,ncol=2)
save(f,"ac-power")
