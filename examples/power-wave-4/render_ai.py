"""Render five original AI demand figures. Requires numpy and matplotlib.
Run from repo root: python examples/power-wave-4/render_ai.py.
Source data are explicitly enumerated in evidence_ai.md; no source artwork copied.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2]
BG='#f6f8fa'; INK='#19334b'; MUTED='#516676'; BLUE='#126eae'; GREEN='#127654'; ORANGE='#aa480b'; GRID='#d2dce4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':18,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':GRID,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'text.color':INK,'axes.facecolor':BG,'figure.facecolor':BG,'savefig.facecolor':BG,'legend.frameon':False,'text.parse_math':False})
def chart(title,sub,foot):
 f,a=plt.subplots(figsize=(10,6),dpi=140)
 f.subplots_adjust(left=.15,right=.95,top=.75,bottom=.20)
 f.text(.05,.94,title,va='top',weight='bold',fontsize=24)
 f.text(.05,.86,sub,va='top',color=MUTED,fontsize=16)
 f.text(.05,.055,foot,va='bottom',color=MUTED,fontsize=13)
 a.grid(axis='y',color=GRID);a.set_axisbelow(True)
 return f,a
def save(f,name):
 f.savefig(ROOT/'shared-assets'/f'wave4-ai-{name}.png',dpi=140);plt.close(f)
def values(a,x,y,offset,fmt='{:.0f}'):
 for xx,yy in zip(x,y):a.text(xx,yy+offset,fmt.format(yy),ha='center',va='bottom',weight='bold',fontsize=17)
# 1000 hypothetical identical servers, active time fractions 75% and 25%.
active=np.array([.75,.25])*1.2*1000
idle=np.array([.25,.75])*.3*1000
f,a=chart('Installed hardware is not demand','1,000 identical fictional servers','Each server: 1.2 kW active, 0.3 kW idle • illustrative two-state model')
x=np.arange(2); a.bar(x,active,width=.47,color=BLUE,label='Time-weighted active power');a.bar(x,idle,bottom=active,width=.47,color=ORANGE,label='Time-weighted idle power')
a.set_xticks(x,['75% active time','25% active time']);a.set_ylabel('Average fleet power (kW)');a.set_ylim(0,1200);values(a,x,active+idle,22)
a.legend(loc='upper right',fontsize=13,ncol=1);save(f,'utilization')
# The connection rating is already total facility power.
f,a=chart('Same capacity, different annual energy','Fictional 100 MW whole-site connection rating','No additional PUE multiplier: both bars refer to whole-facility electricity.')
energies=[100*.5*8760/1000,100*.9*8760/1000]
a.bar(x,energies,width=.48,color=[BLUE,GREEN]);a.set_xticks(x,['50% average\nsite utilization','90% average\nsite utilization']);a.set_ylabel('Annual energy (GWh)');a.set_ylim(0,1000);values(a,x,energies,20,'{:g}');save(f,'site-energy')
# Source estimates from distinct vintages. Chart constructed from numerical facts, not source graphics.
f,a=chart('US data center electricity','Historical estimates and model outlook • separate report vintages','Whisker = compounded uncertainty scenarios, not a confidence interval.\nLBNL Dec 2024 executive summary; June 2026 update, Figure 1 / Table 2.')
f.subplots_adjust(left=.14,right=.96,top=.72,bottom=.22)
x=np.array([0,1,2,3.75,5.0]);y=[60,76,176,192,649]
a.bar(x[:3],y[:3],width=.62,color=BLUE,label='2024 report estimates')
a.bar(x[3],y[3],width=.62,color=GREEN,label='2026 update estimate')
a.bar(x[4],y[4],width=.62,color=ORANGE,alpha=.82,label='2030 reference projection')
a.errorbar(x[4],649,yerr=[[649-521],[843-649]],fmt='none',ecolor=INK,capsize=8,elinewidth=2.6)
a.text(x[4]+.18,843+17,'843',fontsize=15,ha='left');a.text(x[4]+.18,521-22,'521',fontsize=15,ha='left');a.text(x[4]-.38,649,'649 ref.',ha='right',va='center',color=INK,fontsize=17,weight='bold')
values(a,x[:4],y[:4],15)
a.axvline(2.88,color=MUTED,ls='--',lw=1.6)
a.text(.98,915,'Dec 2024 vintage',ha='center',fontsize=16,weight='bold',color=BLUE)
a.text(4.36,915,'June 2026 vintage',ha='center',fontsize=16,weight='bold',color=GREEN)
a.set_xticks(x,['2014–16','2018','2023','2024','2030\nprojection']);a.set_ylim(0,985);a.set_xlim(-.6,5.75);a.set_ylabel('Electricity (TWh/year)')
save(f,'us-estimates')
# IEA global numbers from Apr 2026 report executive summary
f,a=chart('Global demand: estimate vs projection','All data centers worldwide, not AI alone','IEA: Key Questions on Energy and AI (16 April 2026), executive summary.')
a.bar(x[:2],[485,950],width=.53,color=[BLUE,ORANGE]);a.set_xticks(x[:2],['2025\nestimate','2030\ncentral projection']);a.set_ylim(0,1160);a.set_ylabel('Electricity (TWh/year)');values(a,x[:2],[485,950],22);save(f,'global')
# Georgia Power Q1 2026 Table 2 aggregate development status; not actual meter readings.
f,a=chart('Georgia: pipeline is not load','Winter 2028–29 • data through 31 March 2026','Georgia Power, Docket 56002, Q1 2026 large-load report, Table 2. Not metered load.')
f.subplots_adjust(left=.37,right=.94,bottom=.20,top=.73)
y=np.arange(3);v=[23.6,7.8,6.8]
a.grid(False);a.grid(axis='x',color=GRID);a.barh(y,v,height=.58,color=[BLUE,GREEN,ORANGE]);a.invert_yaxis();a.set_yticks(y,['Large-load pipeline','Customer commitments','Construction begun\n(committed projects)']);a.set_xlabel('Announced/development load (GW)');a.set_xlim(0,28)
for j,n in enumerate(v):a.text(n+.4,j,f'{n:g}',va='center',weight='bold',fontsize=17)
save(f,'georgia')
