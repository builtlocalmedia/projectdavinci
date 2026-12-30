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
 f.savefig(R/f'id-tech-{k}.png',dpi=105,facecolor=BG);plt.close(f)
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

bars('fab-cost','Factory cost rises when utilization falls','Fixed cost $900m/year; variable $300 per wafer; hypothetical.', ['90% utilization','50% utilization'],[1300,2100],'dollars / processed wafer',fmt=lambda x:f'${x:,.0f}')
bars('fab-shipments','TSMC: wafer shipment volumes','Historical company reporting; 12-inch-equivalent units.', ['2023','2024'],[12,12.9],'million equivalent wafers',foot='Source: TSMC 2024 annual report. Shipments are not capacity or yield.',ylim=16)
bars('rental-cost','A sold compute hour carries fixed costs','100 accelerators; $3m annual fixed cost; $1 variable per sold hour.', ['80% sold utilization','40% sold utilization'],[5.28,9.56],'dollars / sold hour',fmt=lambda x:f'${x:.2f}')
bars('ms-depr','Microsoft: depreciation expense','Fiscal years ending June 30; company-wide, not AI-only.', ['FY2023','FY2024','FY2025'],[11,15.2,22],'USD billions',foot='Source: Microsoft fiscal 2025 annual report, property and equipment disclosures.')
f,ax=page('Data-center electricity demand','United States • historical estimates and published 2028 scenario range','Source: LBNL, 2024 U.S. Data Center Energy Usage Report. 2028 is not observed.')
for s in ax.spines.values():s.set_visible(False)
ax.tick_params(colors=FG,labelsize=13,length=0,pad=8);ax.set_ylabel('TWh / year',color=SUB,fontsize=14);ax.grid(axis='y',color=GRID,alpha=.7);ax.set_axisbelow(True)
ax.bar([0,1],[58,176],width=.55,color=C[:2]);ax.bar([2],[255],bottom=[325],width=.55,color=C[2],alpha=.8);ax.hlines([325,580],1.72,2.28,color=FG,lw=2)
ax.set_xticks([0,1,2],['2014 estimate','2023 estimate','2028 scenario range']);ax.set_ylim(0,675)
for x,y,label in [(0,58,'58'),(1,176,'176'),(2,580,'580'),(2,325,'325')]:ax.annotate(label,(x,y),xytext=(0,8 if y!=325 else -23),textcoords='offset points',ha='center',color=FG,fontsize=16,weight='bold')
save(f,'power-demand')
f,ax=page('Electricity contract: fixed and variable charges','Fictional contract: $10m annual fixed + $60 per MWh.','Illustrative model; not a tariff or real customer bill.')
for s in ax.spines.values():s.set_visible(False)
ax.tick_params(colors=FG,labelsize=13,length=0,pad=8);ax.set_ylabel('USD millions / year',color=SUB,fontsize=14);ax.grid(axis='y',color=GRID,alpha=.7);ax.set_axisbelow(True)
ax.bar([0,1],[10,10],width=.5,color=C[0],label='Fixed');ax.bar([0,1],[36.792,47.304],bottom=[10,10],width=.5,color=C[1],label='Energy')
ax.set_xticks([0,1],['70 MW average','90 MW average']);ax.set_ylim(0,70)
for x,y in [(0,46.792),(1,57.304)]:ax.text(x,y+2,f'${y:.3f}m',color=FG,fontsize=16,ha='center',weight='bold')
ax.legend(facecolor=BG,labelcolor=FG,edgecolor=BG,loc='upper left',fontsize=12);save(f,'power-contract')
bars('ai-study','One customer-support study: productivity','Issues resolved per hour; November 2023 working-paper revision.', ['All studied workers','Novice / lower-skilled'],[14,34],'percent gain',foot='Source: NBER working paper 31161, November 2023 revision. Not a universal estimate.',fmt=lambda x:f'{x}%')
bars('ai-workflow','Count quality and all paid hours','Fictional support team; acceptable cases divided by total hours.', ['900 / 400','1,020 / 480','1,080 / 400'],[2.25,2.125,2.7],'acceptable cases / hour',fmt=lambda x:f'{x:.3f}'.rstrip('0').rstrip('.'))
bars('subsidy-award','TSMC Arizona: November 2024 announcement','Maximum direct funding and then-planned total investment.', ['Direct funding maximum','Planned investment'],[6.6,65],'USD billions',foot='Source: NIST November 2024 CHIPS award. Planned investment >$65bn; not actual expenditure.',fmt=lambda x:'up to $6.6bn' if x==6.6 else '>$65bn')
f,ax=page('The policy test depends on incremental benefits','Fictional net present values; subsidy treated as an internal transfer.','Social NPV = pre-support private NPV + spillovers − extra costs; all inputs fictional.')
for s in ax.spines.values():s.set_visible(False)
ax.tick_params(colors=FG,labelsize=13,length=0,pad=8);ax.set_ylabel('USD millions',color=SUB,fontsize=14);ax.grid(axis='y',color=GRID,alpha=.7);ax.set_axisbelow(True);ax.axhline(0,color=FG,lw=1)
vals=[-100,20,45,-35];ax.bar(range(4),vals,color=C,width=.56);ax.set_ylim(-125,65)
ax.set_xticks(range(4),['Private before','Private after','Social: $160m\nspillover','Social: $80m\nspillover'])
for i,v in enumerate(vals):ax.annotate(f'${v}m',(i,v),xytext=(0,7 if v>=0 else -17),textcoords='offset points',color=FG,ha='center',fontsize=15,weight='bold')
save(f,'subsidy-npv')
