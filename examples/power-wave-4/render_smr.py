"""Original Wave 4 SMR teaching figures. Python 3, matplotlib, numpy.

All numerical illustrations are fictional except explicitly dated project milestones.
Run: python examples/power-wave-4/render_smr.py
"""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'power-wave-2'))
from render_common import chart, diagram, box, arrow, label, OUT, BLUE, ORANGE, GREEN, PURPLE, INK, MUTED, GRID, BG

def save(fig, name):
    fig.savefig(OUT / f"wave4-smr-{name}.png", dpi=144)
    plt.close(fig)

# 1. Idealized energy balance. MW are power rates, not cumulative energy.
f, a = diagram("Heat in, electricity out", "Illustrative 900 MW thermal • net efficiency 1/3")
box(a, .05, 2.1, 2.9, 1.7, "Reactor heat\n900 MWth", ORANGE, size=20)
box(a, 3.55, 2.1, 2.65, 1.7, "Whole plant\nconversion", BLUE, size=20)
box(a, 7.0, 3.45, 2.95, 1.75, "Net electricity\n300 MWe", GREEN, size=20)
box(a, 7.0, .55, 2.95, 1.85, "Heat + losses\n600 MW", ORANGE, size=20)
arrow(a, (2.98, 2.95), (3.5, 2.95), ORANGE)
arrow(a, (6.2, 3.15), (6.96, 4.25), GREEN)
arrow(a, (6.2, 2.77), (6.96, 1.55), ORANGE)
label(a, 5, .12, "300 + 600 = 900 MW • same energy accounting at any scale", size=16, color=MUTED)
save(f, "energy-balance")

# 2. Capacity in service at year-end; staged module case and delayed single unit.
f, a = chart("Earlier capacity, same final total", "Fictional commissioning dates • full capacity at end of year 7")
x = np.arange(0, 9)
a.step(x, [0,0,0,0,250,500,750,1000,1000], where='post', lw=4, color=GREEN, label='Four staged modules')
a.step(x, [0,0,0,0,0,0,0,1000,1000], where='post', lw=3, ls='--', color=BLUE, label='One large unit')
a.fill_between(x, [0,0,0,0,250,500,750,1000,1000], [0,0,0,0,0,0,0,1000,1000], color=GREEN, alpha=.13, step='post')
a.set_xlim(.0,8); a.set_ylim(0,1120); a.set_xticks(np.arange(1,9)); a.set_yticks([0,250,500,750,1000]);a.set_ylabel("Installed MW");a.set_xlabel("End of year");a.legend(loc='upper left',fontsize=15)
a.annotate("11.826 TWh earlier\nat 90% capacity factor", xy=(6.2,230), xytext=(1.5,455), ha='left', va='center', fontsize=15, color=GREEN, weight='bold', arrowprops={"arrowstyle":"->","color":GREEN,"lw":1.7})
save(f, "staging")

# 3. $600 million tooling allocated equally across N orders.
n = np.array([3,6,12,30])
base_million, tool_million, module_kw, large_kw = 1600, 600, 250000, 6600
unit_cost = (base_million + tool_million/n)*1e6/module_kw
assert np.array_equal(unit_cost, [7200.,6800.,6600.,6480.])
f, a = chart("Fixed cost per module falls", "Fictional overnight costs • identical direct module cost")
p = np.arange(len(n))
a.bar(p, unit_cost, color=GREEN, width=.6)
a.axhline(large_kw, color=BLUE, ls='--', lw=3, label='Large unit: $6,600/kW')
a.set_xticks(p, n);a.set_xlabel("Number of orders");a.set_ylabel("Capital cost ($/kW)")
a.set_ylim(0,9500);a.set_yticks([0,2000,4000,6000,8000]);a.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
for q, cost in zip(p,unit_cost):
    a.annotate(f'${cost:,.0f}', (q,cost), ha='center', va='bottom', xytext=(0,5), textcoords='offset points', color=INK, fontsize=16, weight='bold')
a.legend(loc='upper right',fontsize=15, facecolor=BG, frameon=False)
save(f,"series-cost")

# 4. Dated milestones, distinct milestone labels instead of implied rank.
# Source: IAEA 2022 booklet and 2024 Technology Review; CNSC and NRC 2025;
# UK Great British Energy–Nuclear announcement April 2026.
f, a = diagram("Five different SMR milestones", "Documented dates • milestones are not equivalent")
rows = [
    ("May 2020", "Akademik Lomonosov • Russia", "Commercial operation", GREEN),
    ("Dec 2023", "HTR-PM • China", "Commercial operation", GREEN),
    ("Apr 2025", "BWRX-300 • Canada", "Construction licence", BLUE),
    ("May 2025", "NuScale US460 • US", "Standard design approval", PURPLE),
    ("Apr 2026", "Rolls-Royce • UK", "Technology design contract", ORANGE),
]
for i, (date, name, stage, color) in enumerate(rows):
    y = 5.06 - i*1.13
    box(a,.05,y-.34,2.0,.68,date,color,size=17)
    label(a,2.28,y+.16,name,size=18,bold=True,ha='left')
    label(a,2.28,y-.22,stage,size=17,color=color,ha='left')
    if i < len(rows)-1: a.plot([2.28,9.9],[y-.55,y-.55],color=GRID,lw=1.4)
save(f,"milestones")

# Arithmetic independently recomputable from inputs in the lesson.
assert 900/3 == 300 and 900 - 300 == 600
assert 3*250 == 750
assert 250*8760*.9 == 1971000
assert (3+2+1)*250*8760*.9 == 11826000
assert 1000*8760*.9 == 7884000
assert round(1e9*0.08) == 80000000
assert round(1e9*1.08**2-1e9) == 166400000
print("SMR energy, phase-in, tooling and interest examples verified; four original figures rendered.")
