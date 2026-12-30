"""Original PDV diagrams and charts; run from any directory. No third-party artwork."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['text.parse_math']=False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
R=Path(__file__).resolve().parents[2]/'shared-assets'
BG='#102638'; FG='#f0f6f9'; SUB='#b0c6d4'; GRID='#355063'
C=['#29ceb2','#6db9f5','#ffbc64','#c795e6']
def page(title,sub,foot):
 f,ax=plt.subplots(figsize=(13.6,7.8),dpi=105,facecolor=BG);ax.set_facecolor(BG)
 f.subplots_adjust(left=.14,right=.94,bottom=.23,top=.74)
 f.text(.06,.93,title,fontsize=24,weight='bold',color=FG,va='center')
 f.text(.06,.855,sub,fontsize=14,color=SUB,va='center')
 f.text(.06,.065,foot,fontsize=11,color=SUB)
 return f,ax
def save(f,k):
 f.savefig(R/f'p6-system-{k}.png',dpi=105,facecolor=BG);plt.close(f)
def bars(k,t,sub,labels,values,unit,foot='Illustrative model • hypothetical values',threshold=None,ylim=None,fmt=None):
 f,ax=page(t,sub,foot)
 for s in ax.spines.values():s.set_visible(False)
 ax.tick_params(colors=FG,labelsize=13,length=0,pad=8);ax.set_ylabel(unit,color=SUB,fontsize=14)
 ax.grid(axis='y',color=GRID,alpha=.7);ax.set_axisbelow(True)
 x=np.arange(len(values));ax.bar(x,values,width=.57,color=C[:len(values)])
 ax.set_xticks(x,labels);ax.set_ylim(0,ylim or max(values)*1.25)
 for a,b in zip(x,values):ax.annotate(fmt(b) if fmt else f'{b:,.2f}'.rstrip('0').rstrip('.'),(a,b),xytext=(0,9),textcoords='offset points',ha='center',fontsize=16,weight='bold',color=FG)
 if threshold:
  y,label=threshold;ax.axhline(y,color=C[2],lw=2,ls='--');ax.annotate(label,(1.0,y),xytext=(0,25),textcoords='offset points',ha='center',fontsize=12,color=C[2])
 save(f,k)
def cards(k,t,sub,labels,foot):
 f,ax=page(t,sub,foot);ax.axis('off');ax.set_position([.055,.22,.89,.56]);ax.set_xlim(0,1);ax.set_ylim(0,1)
 n=len(labels);w=.82/n
 for i,(h,b) in enumerate(labels):
  x=(i+.5)/n;c=C[i%len(C)]
  ax.add_patch(FancyBboxPatch((x-w/2,.22),w,.56,boxstyle='round,pad=.012,rounding_size=.02',fc='#173b50',ec=c,lw=2))
  ax.text(x,.66,h,color=c,fontsize=17,weight='bold',ha='center',va='center')
  ax.text(x,.43,b,color=FG,fontsize=15,ha='center',va='center',linespacing=1.35)
 save(f,k)
bars('hormuz-shares','Two different global measures','Calendar 2024 • both historical shares are approximately one-fifth.',
 ['Oil flow compared with\nworld petroleum liquids consumption','LNG flow compared with\nworld LNG trade'],[20,20],'percent',foot='Source: EIA, June 2025 historical analysis. Denominators differ.',ylim=100,fmt=lambda x:f'≈{x}%')
bars('hormuz-spend','A higher price can raise total spending','Expenditure = price × daily quantity; all inputs fictional.',
 ['100 units at $60','100 units at $75','96 units at $75'],[6000,7500,7200],'dollars per day',fmt=lambda x:'$'+f'{x:,.0f}')
bars('suez-work','Transport work can rise without more cargo','Both journeys carry the same 10,000 tonnes.',
 ['5,000 miles','7,000 miles'],[50,70],'million tonne-miles')
bars('suez-index','Suez transits during the 2024 diversions','Indexed to average mid-December 2023 levels; historical comparison.',
 ['Mid-December 2023','June 2024'],[100,30],'index (baseline = 100)',foot='Source: UNCTAD Review of Maritime Transport 2024, chapter II; approximately 70% lower.')
cards('chips-chain','Chip production depends on distinct capabilities','Conceptual stages; different specialist firms and regions may contribute.',[
 ('DESIGN','Circuit layouts\nSoftware & IP'),('FABRICATION','Wafer processing\nEquipment & materials'),('PACKAGING','Connect & protect\nSemiconductor dies'),('TEST & USE','Verify performance\nIntegrate devices')],'PDV original conceptual diagram • not a geographic or operating map')
bars('chips-yield','Capacity is not the same as good output','Nominal devices × yield = devices meeting fictional requirements.',
 ['110,000 × 95%','130,000 × 75%','130,000 × 85%'],[104500,97500,110500],'qualified devices / month',threshold=(100000,'100,000 demand'),ylim=140000)
bars('arctic-ice','Sea ice extent changes substantially by season','2024 historical observations; extent is not ice thickness.',
 ['March 14 maximum','September 11 minimum'],[15.01,4.28],'million square kilometers',foot='Source: NSIDC, September 2024 minimum and January 2025 seasonal analysis.')
bars('arctic-schedule','Variable trip duration changes fleet needs','Minimum vessels = round trip days ÷ seven, rounded up; fictional service.',
 ['35-day round trip','43-day round trip'],[5,7],'minimum vessels',ylim=9)
cards('greenland-governance','Greenland: changes in governance and population','Selected milestones; cards are chronological, not time-scaled.',[
 ('1979','Home-rule\narrangement'),('2009','Self-Government\nAct'),('2026','56,740 residents\non January 1')],'Sources: Danish Prime Minister’s Office; Statistics Greenland annual population status.')
bars('greenland-scale','Fixed infrastructure cost depends on lifetime volume','Illustrative DKK 300 million fixed investment; financing and operating costs excluded.',
 ['10 million tonnes','50 million tonnes'],[30,6],'DKK / tonne')
