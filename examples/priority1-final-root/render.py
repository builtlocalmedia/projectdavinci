"""Original teaching illustrations for Priority 1 connection audit.
All data are illustrative unless explicitly labelled historical.
Run from any directory with matplotlib and numpy installed.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#102033'; FG='#f2f6fa'; MUT='#bacbdc'; GRID='#3a5269'; BLUE='#70b8f4'; TEAL='#4bd1b7'; AMBER='#ffd180'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':16,'text.parse_math':False,'text.color':FG,'axes.labelcolor':FG,'xtick.color':FG,'ytick.color':FG,'axes.edgecolor':GRID,'axes.facecolor':BG,'figure.facecolor':BG,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
def fig(title,sub,h=6.6):
    f=plt.figure(figsize=(10,h),dpi=120)
    f.text(.055,.94,title,fontsize=24,fontweight='bold',va='top')
    f.text(.055,.865,sub,fontsize=14,color=MUT,va='top')
    return f
def finish(f,name,foot='Illustrative teaching example · not equipment specifications'):
    f.text(.055,.035,foot,fontsize=12,color=MUT,va='bottom')
    f.savefig(OUT/f'p1final-root-{name}.png',dpi=120,facecolor=BG)
    plt.close(f)
def bars(name,title,sub,labels,vals,unit,fmt=lambda x:f'{x:g}',foot=None,colors=None):
    f=fig(title,sub); ax=f.add_axes([.27,.20,.64,.56])
    y=np.arange(len(vals))
    ax.barh(y,vals,color=colors or [BLUE,TEAL,AMBER,BLUE,TEAL,AMBER,BLUE,TEAL][:len(vals)],height=.54)
    ax.set_yticks(y,labels);ax.invert_yaxis()
    ax.set_xlim(0,max(vals)*1.32);ax.set_xlabel(unit,labelpad=12)
    ax.xaxis.grid(True,color=GRID,alpha=.5);ax.set_axisbelow(True);ax.tick_params(length=0)
    for j,v in enumerate(vals):ax.text(v+max(vals)*.025,j,fmt(v),va='center',fontsize=17,fontweight='bold')
    finish(f,name,foot or 'Illustrative teaching example · calculated from lesson assumptions')
def flow(name,title,sub,nodes,foot='Conceptual system · simplified, not a construction or operating drawing'):
    f=fig(title,sub,h=8.0); ax=f.add_axes([.055,.10,.89,.68]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
    n=len(nodes);step=.95/n;h=min(.145,step*.78);xx=.05;ww=.90
    for i,(head,body) in enumerate(nodes):
        y=.975-(i+.5)*step
        rect=FancyBboxPatch((xx,y-h/2),ww,h,boxstyle='round,pad=.01,rounding_size=.018',facecolor='#203c55',edgecolor=TEAL if i==n-1 else GRID,linewidth=1.7)
        ax.add_patch(rect);ax.text(.075,y+.021,head,fontsize=16,fontweight='bold',va='center');ax.text(.075,y-.027,body,fontsize=15,color=MUT,va='center')
        if i<n-1:ax.annotate('',xy=(.5,y-step+h/2+.008),xytext=(.5,y-h/2-.008),arrowprops=dict(arrowstyle='-|>',color=TEAL,lw=2))
    finish(f,name,foot)
flow('fx-chain','Currency risk begins with a cash flow','Example: a manufacturer buying foreign components',[('Contract signed','Invoice specifies foreign currency and due date'),('Exposure outstanding','Home-currency cost changes as exchange rate moves'),('Payment date','Buy foreign currency, or settle agreed forward'),('Economic result','Revenue minus converted costs and funding costs')])
bars('fx-margin','Only the net dollar exposure matters','Fictional $100 receipts less $70 components',['10 LC units per USD','12 LC units per USD'],[300,360],'Local-currency contribution',lambda x:f'{x:g} LC')
f=fig('Prices rise even as inflation slows','Illustrative basket; start = $100')
ax=f.add_axes([.12,.22,.80,.52]);x=np.arange(3);y=[100,110,112.2]
ax.bar(x,y,color=[BLUE,TEAL,AMBER],width=.55);ax.set_ylim(0,127);ax.set_xticks(x,['Start','Year 1: +10%','Year 2: +2%']);ax.set_ylabel('Basket cost (USD)');ax.yaxis.grid(color=GRID,alpha=.45);ax.set_axisbelow(True)
for i,v in enumerate(y):ax.text(i,v+2,f'${v:,.2f}',ha='center',fontweight='bold')
finish(f,'inflation-basket','Illustrative example · price level compounds, not the inflation-rate change')
bars('inflation-history','US inflation slowed sharply','All-items CPI-U, 12-month unadjusted change',['June 2022','June 2023'],[9.1,3.0],'12-month increase (%)',lambda x:f'{x:.1f}%',foot='Source: BLS CPI releases July 13, 2022 and July 12, 2023')
f=fig('A subsidy race can hurt both ports','Fictional profit units; first payoff = Port A, second = Port B',h=7)
ax=f.add_axes([.12,.19,.80,.58]);ax.set_xlim(0,3);ax.set_ylim(0,3);ax.axis('off')
for r,rr in enumerate(['A: no subsidy','A: subsidy']):
 for c,cc in enumerate(['B: no subsidy','B: subsidy']):
  x=1+c;y=1-r;ax.add_patch(FancyBboxPatch((x+.025,y+.025),.94,.9,boxstyle='round,pad=.01',facecolor='#28475b' if (r,c)!=(1,1) else '#225f57',edgecolor=TEAL if (r,c)==(1,1) else GRID,linewidth=2))
  vals=[[(10,10),(4,12)],[(12,4),(7,7)]][r][c];ax.text(x+.5,y+.55,f'{vals[0]}, {vals[1]}',ha='center',va='center',fontsize=22,fontweight='bold')
  if (r,c)==(1,1):ax.text(x+.5,y+.22,'Equilibrium',ha='center',fontsize=14)
for c,l in enumerate(['B: no subsidy','B: subsidy']):ax.text(1.5+c,2.21,l,ha='center',fontsize=15)
for r,l in enumerate(['A: no subsidy','A: subsidy']):ax.text(.94,1.5-r,l,ha='right',fontsize=15)
finish(f,'game-matrix','Illustrative simultaneous game · both prefer subsidy given either rival choice')
bars('game-repeat','Cooperation can change future payoffs','Fictional two-period example for Port A',['Cooperate twice','Deviate, then subsidy'],[20,19],'Total profit units',lambda x:f'{x:g}',foot='Illustrative model with credible next-period response · not evidence of actual port decisions')
flow('curse-chain','A windfall can create competing pressures','Potential channels, not an inevitable causal sequence',[('Resource revenue rises','Royalties and taxes increase fiscal receipts'),('Public and private spending','Labor and local services become more expensive'),('Non-resource industry','Export competitiveness may weaken'),('Downturn','Revenue falls while recurring commitments persist')])
bars('curse-budget','Budget exposure to a commodity shock','Fictional government revenue, 10 billion total before shock',['Before shock','After royalty loss'],[10,7],'Billion currency units',lambda x:f'{x:g} bn')
flow('cuba-feedback','Fuel, services and foreign exchange','Next cycle repeats the sequence · conceptual, not a map',[('Imported fuel and other inputs','Require convertible earnings or credit'),('Electricity and transport','Support businesses and essential services'),('Output and foreign receipts','Tourism and exports generate purchasing power'),('Next import cycle','Receipts and credit constrain future purchases')])
bars('cuba-oil','Historical petroleum balance','Cuba in 2015 · EIA estimates',['Production','Consumption'],[49,172],'Thousand barrels per day',lambda x:f'{x:g}',foot='Source: EIA Cuba country analysis, July 2016 · historical estimates, not current flows')
flow('europe-integration','Market integration does not erase geography','Historical steps and their separate roles',[('1950s · early communities','Seek economic integration and cooperation'),('1993 · single market','Free movement of goods, services, capital and people'),('1999 · euro launch','Common currency among participating states'),('2022 · energy crisis','Connected markets transmit shocks; national exposure differs')],foot='Sources: EU official history; IEA Gas Market Report Q4 2022')
bars('europe-price','Same region, different marginal cost','Fictional constrained power-market example',['Western supply price','Eastern marginal price'],[50,120],'EUR per MWh',lambda x:f'€{x:g}')
bars('russia-gas','Gas transport used fixed infrastructure','Russian natural gas exports, 2021',['Pipeline','Liquefied natural gas'],[84,16],'Share of exported gas (%)',lambda x:f'{x}%',foot='Source: EIA December 2022 analysis of 2021 Russian exports; rounded')
bars('russia-net','Volume is only one revenue driver','Fictional sales after a market shock',['Baseline net receipts','Reduced net receipts'],[800,420],'Million USD',lambda x:f'${x:g}m')
bars('hormuz-trade','Different commodities share one market risk','Historical 2024 estimates; denominators differ',['Global liquids use','Global LNG trade'],[20,20],'Approximate share (%)',lambda x:f'~{x}%',foot='Source: EIA June 2025 analysis · shares of different totals; not additive')
flow('hormuz-balance','A disruption affects the market balance','Hypothetical global oil market; million barrels/day',[('Starting market','Supply and use 100 each'),('Supply disturbance','Production and deliveries fall to 97'),('Inventory release','Stocks temporarily provide 1'),('Adjustment','Remaining shortfall 2; demand or new supply must adjust')],foot='Invented aggregate balance; not a forecast or estimate of a specific closure')
