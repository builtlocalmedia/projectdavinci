"""PDV original teaching charts. Run from any directory with matplotlib installed."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
root = Path(__file__).resolve().parents[2]
out = root / "shared-assets"
bg='#101c30'; fg='#ecf4ff'; sub='#b5c8df'; blue='#65bafa'; gold='#ffc77a'; teal='#60d3ba'; pink='#f08c9f'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':17,'text.color':fg,'axes.labelcolor':sub,'xtick.color':sub,'ytick.color':sub,'axes.facecolor':bg,'figure.facecolor':bg,'axes.edgecolor':sub,'axes.unicode_minus':True})
def base(name,title,subtitle,foot):
    f=plt.figure(figsize=(12,7),dpi=112)
    f.text(.07,.91,title,ha='left',va='center',fontsize=25,weight='bold')
    f.text(.07,.845,subtitle,fontsize=16,color=sub,va='center')
    f.text(.07,.045,foot,fontsize=12,color=sub,va='center')
    ax=f.add_axes([.10,.19,.82,.58])
    return f,ax
def save(f,name):
    f.savefig(out/(name+'.png'),facecolor=bg,dpi=112);plt.close(f)
def bars(name,title,subtitle,foot,labels,vals,unit,colors=None,fmt=lambda x:f'{x:g}',max_y=None):
    f,a=base(name,title,subtitle,foot)
    a.bar(range(len(vals)),vals,width=.57,color=colors or [blue]*len(vals))
    a.set_xticks(range(len(vals)),labels);a.set_ylabel(unit)
    a.spines[['right','top']].set_visible(False);a.grid(axis='y',alpha=.14);a.set_axisbelow(True)
    a.axhline(0,color=sub,lw=1)
    if max_y is None: 
        m=max(abs(v) for v in vals);a.set_ylim(min(0,min(vals)*1.2),max(0,max(vals)*1.25)+.05*m)
    else:a.set_ylim(max_y)
    span=a.get_ylim()[1]-a.get_ylim()[0]
    for i,v in enumerate(vals): a.text(i,v + (.035*span if v>=0 else -.035*span),fmt(v),ha='center',va='bottom' if v>=0 else 'top',weight='bold')
    save(f,name)
def stack(name,title,subtitle,foot,labels,series,ylabel,colors,legend):
    f,a=base(name,title,subtitle,foot)
    b=np.zeros(len(labels))
    for vals,c,l in zip(series,colors,legend):
        a.bar(range(len(labels)),vals,bottom=b,width=.56,color=c,label=l)
        for i,v in enumerate(vals):
            if v: a.text(i,b[i]+v/2,f'{v:g}',va='center',ha='center',weight='bold',color=bg)
        b+=np.array(vals)
    a.set_ylabel(ylabel);a.set_xticks(range(len(labels)),labels);a.set_ylim(0,max(b)*1.26)
    a.grid(axis='y',alpha=.14);a.set_axisbelow(True);a.spines[['right','top']].set_visible(False)
    a.legend(loc='upper left',ncol=len(legend),frameon=False,fontsize=13,labelcolor=fg)
    save(f,name)
def flow(name,title,subtitle,foot,nodes,loop=False,return_index=0):
    f,a=base(name,title,subtitle,foot);a.set_axis_off()
    n=len(nodes);w=(.95-.06*(n-1))/n;x=np.linspace(.025,.975-w,n);y=.38;h=.33
    for i,(pos,lab) in enumerate(zip(x,nodes)):
        c=[blue,gold,teal,pink][i%4]
        a.add_patch(FancyBboxPatch((pos,y),w,h,boxstyle='round,pad=.018,rounding_size=.03',fc='#203550',ec=c,lw=2))
        a.text(pos+w/2,y+h/2,lab,ha='center',va='center',fontsize=15,weight='bold')
        if i<n-1:a.add_patch(FancyArrowPatch((pos+w+.008,y+h/2),(x[i+1]-.008,y+h/2),arrowstyle='-|>',mutation_scale=17,color=sub,lw=2))
    if loop:
        # Straight return path under flow, with clearly visible direction.
        a.plot([x[-1]+w/2,x[-1]+w/2,x[return_index]+w/2],[y-.02,.15,.15],color=sub,lw=2)
        a.add_patch(FancyArrowPatch((x[return_index]+w/2,.15),(x[return_index]+w/2,y-.025),arrowstyle='-|>',mutation_scale=17,color=sub,lw=2))
        a.text(.5,.06,'Feedback reinforces the original pressure',ha='center',color=sub,fontsize=14)
    a.set_xlim(0,1);a.set_ylim(0,1);save(f,name)
def group(name,title,subtitle,foot,labels,first,second,unit,legend=('2021','2022'),fmt=lambda x:f'{x:g}'):
    f,a=base(name,title,subtitle,foot)
    x=np.arange(len(labels)); w=.34
    for off,vals,c,l in [(-w/2,first,blue,legend[0]),(w/2,second,teal,legend[1])]:
        a.bar(x+off,vals,width=w,color=c,label=l)
    a.set_xticks(x,labels);a.set_ylabel(unit);a.axhline(0,color=sub,lw=1);a.grid(axis='y',alpha=.14);a.set_axisbelow(True);a.spines[['right','top']].set_visible(False)
    lo=min(0,*first,*second);hi=max(0,*first,*second);span=hi-lo;a.set_ylim(lo-.13*span if lo else 0,hi+.24*span)
    for off,vals in [(-w/2,first),(w/2,second)]:
        for i,v in enumerate(vals):a.text(i+off,v+(.03*span if v>=0 else -.03*span),fmt(v),ha='center',va='bottom' if v>=0 else 'top',fontsize=14,weight='bold')
    a.legend(loc='upper right',frameon=False,fontsize=14,labelcolor=fg); save(f,name)
# Crisis lesson 1
flow('id-crisis-mortgage-pool','Mortgage payments become securities','Illustrative $100m pool; cash paid by contractual priority','PDV illustration • Principal losses are allocated in reverse priority (junior first).',['Borrowers’\npayments','Pooled\nmortgages','Senior $80m\nMid $15m\nJunior $5m'])
stack('id-crisis-tranche-loss','When do senior securities start losing principal?','Hypothetical pool: junior $5m, intermediate $15m, senior $80m','PDV illustration • No guarantees, interest or complex cash-flow triggers.',['$4m total\nloss','$12m total\nloss','$25m total\nloss'],[[4,5,5],[0,7,15],[0,0,5]],'Allocated loss, $m',[pink,gold,blue],['Junior','Intermediate','Senior'])
stack('id-crisis-rollover-gap','A maturity creates a cash gap','Illustrative obligation due: $20 million','PDV illustration • A funding shortfall is not necessarily evidence of insolvency.',['Obligation due\ntoday'],[[6],[8],[6]],'USD million',[teal,blue,pink],['Cash','New borrowing','Unfunded gap'])
flow('id-crisis-funding-loop','A funding shock can feed on itself','Simplified financial-market feedback','PDV conceptual model • Magnitude depends on liquidity, capital and policy.',['Withdrawals\nand doubt','Less lending;\nforced sales','Lower asset\nprices','More cash\nrequired'],True)
bars('id-crisis-trade-collapse','The 2009 collapse in world merchandise exports','Annual change as reported in the WTO World Trade Report 2010','Source: WTO World Trade Report 2010 • Nominal USD values include price and exchange-rate effects.',['Volume','Nominal USD value'],[-12.2,-22.6],'Percent change',[blue,pink],lambda x:f'{x:.1f}%',(-30,0))
group('id-crisis-inventory-orders','Order cuts can exceed the sales shock','Illustrative retailer; inventory drawdown magnifies the demand change','PDV illustration • Ending inventory falls by 200 units in stressed period.',['Units sold','Units ordered'],[1000,1000],[800,600],'Physical units',('Normal','Stressed'))
bars('id-crisis-sovereign-ratio','Debt can rise while GDP falls','Illustration, not observations for Ireland','PDV illustration • Ratio = debt divided by GDP; injection financed by new debt.',['€80bn debt\n€100bn GDP','€100bn debt\n€100bn GDP','€100bn debt\n€90bn GDP'],[80,100,111.111],'Debt / GDP (%)',[blue,gold,pink],lambda x:f'{x:.1f}%')
flow('id-crisis-sovereign-loop','Bank and sovereign stress can reinforce each other','Illustrative fiscal and financial feedback','PDV conceptual model • Bank losses, guarantees, recession and refinancing costs interact.',['Property\nlosses','Banks\nweaken','Fiscal\npressure','Sovereign\nstress'],True,1)
group('id-crisis-pandemic-cash','A temporary sales stop can exhaust cash','Fictional restaurant, one month; variable costs scale at 35% of sales','PDV illustration • Fixed costs remain $45k; excludes taxes, debt principal and other cash flows.',['Sales','Variable\ncosts','Fixed\ncosts','Surplus /\ndeficit'],[100,35,45,20],[40,14,45,-19],'USD thousands',('Normal','Stressed'))
bars('id-crisis-recession-duration','How long did the US contractions last?','NBER business-cycle peak to trough; not depth of the output loss','Source: NBER US Business Cycle Expansions and Contractions • Month durations as dated by NBER.',['Dec 2007–Jun 2009','Feb–Apr 2020'],[18,2],'Months',[blue,teal])
# Earnings casebook
bars('id-earnings-maersk-capacity','Longer voyages reduce effective fleet capacity','Ten ships × 10,000 cargo units per round voyage; hypothetical','PDV illustration • Constant fleet, load, and continuous operation; excludes port and other delays.',['40-day round voyage','50-day round voyage'],[2500,2000],'Cargo units / day',[blue,gold])
group('id-earnings-maersk-ocean','Maersk Ocean: higher revenue and operating profit','Reported full-year results, 2023 and 2024','Source: Maersk Annual Report 2024 • Operating margins: 6.6% (2023) and 12.7% (2024).',['Ocean revenue','Ocean EBIT'],[33.653,2.227],[37.388,4.743],'USD billion',('2023','2024'),lambda x:f'{x:.3f}')
bars('id-earnings-basf-energy','BASF: additional energy costs, 2022','€3.2bn global increase; geography and energy source are overlapping classifications','Source: BASF full-year results, February 24, 2023 • Percentages not additive.',['In Europe','Higher natural gas costs'],[84,69],'Share of global increase (%)',[blue,gold],lambda x:f'{x}%')
group('id-earnings-basf-accounts','BASF: sales increased as profits fell','Reported full-year measures; EBIT before special items is company-defined','Source: BASF Report 2022, Results of Operations • Negative net income includes investment impairment.',['Sales','EBIT before\nspecial items','Net income'],[78.598,7.768,5.523],[87.327,6.878,-.627],'EUR billion',('2021','2022'),lambda x:f'{x:.3f}')
def deere_flow():
    f,a=base('id-earnings-deere-channels','Trade policy reaches both factory and customer','Two possible channels; neither implies a specific measured tariff-only loss','PDV conceptual model • Direction and scale depend on market demand, contracts and substitutions.')
    a.set_axis_off();a.set_xlim(0,1);a.set_ylim(0,1)
    rows=[(.65,['Input tariffs','Steel costs\nmay rise','Factory unit\nmargin pressure'],blue),(.15,['Retaliation','Crop markets;\nfarm income','Equipment\ndemand pressure'],gold)]
    for y,nodes,col in rows:
        for i,(x,lab) in enumerate(zip([.02,.365,.71],nodes)):
            a.add_patch(FancyBboxPatch((x,y),.27,.22,boxstyle='round,pad=.015,rounding_size=.025',fc='#203550',ec=col,lw=2))
            a.text(x+.135,y+.11,lab,ha='center',va='center',fontsize=16,weight='bold')
            if i<2:a.add_patch(FancyArrowPatch((x+.285,y+.11),(x+.33,y+.11),arrowstyle='-|>',mutation_scale=16,color=sub,lw=2))
    save(f,'id-earnings-deere-channels')
deere_flow()
bars('id-earnings-deere-margin','Deere Agriculture & Turf: sales grew faster','Fiscal 2018 compared with fiscal 2017','Source: Deere fiscal 2018 SEC earnings supplement • Reported operating margin: 12.5% → 12.1%.',['Net sales\ngrowth','Operating profit\ngrowth'],[14.9947934745,12.0573020294],'Year-over-year change (%)',[blue,teal],lambda x:f'{x:.1f}%')
bars('id-earnings-nvidia-h20','NVIDIA: three different H20 disclosures','Fiscal Q1 2026, ended April 27, 2025; amounts are not additive','Source: NVIDIA May 28, 2025 earnings announcement • Charge includes excess inventory and obligations.',['H20 sales\nbefore licensing','Additional revenue\nunshipped','Recognized\nH20 charge'],[4.6,2.5,4.5],'USD billion',[blue,gold,pink],lambda x:f'{x:.1f}')
bars('id-earnings-nvidia-gross','One charge materially reduced gross margin','Fiscal Q1 2026: company-reported measures','Source: NVIDIA May 28, 2025 • Non-GAAP without charge is not an alternative no-restriction quarter.',['GAAP','Non-GAAP','Non-GAAP\nexcl. H20 charge'],[60.5,61,71.3],'Gross margin (%)',[blue,teal,gold],lambda x:f'{x:.1f}%')
bars('id-earnings-airbus-fx','A hedge changes the effective exchange rate','Illustration: $100m receipt with €70m costs; contribution before other costs','PDV illustration • Not actual Airbus prices or hedge rates; excludes all other costs.',['Unhedged\n$1.25 / €','Unhedged\n$1.00 / €','Hedge fixes\n$1.25 / €'],[10,30,10],'Contribution, EUR million',[blue,teal,gold])
group('id-earnings-airbus-results','Airbus commercial aircraft business, 2022','Reported segment revenue and EBIT Adjusted','Source: Airbus Annual Report 2022 • Deliveries: 611 (2021) and 661 (2022 net of two reversed aircraft).',['Revenue','EBIT Adjusted'],[36.164,3.570],[41.428,4.600],'EUR billion',('2021','2022'),lambda x:f'{x:.3f}')
