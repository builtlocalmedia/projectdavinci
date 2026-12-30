"""Original charts for finance curriculum. Run from any directory; optional skip existing."""
from pathlib import Path
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#f5f8fb';INK='#152d45';MID='#52667b';BLUE='#2567a9';TEAL='#118478';ORANGE='#c5752d';PURPLE='#77579e';GRAY='#cfdae4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':17,'text.color':INK,'axes.labelcolor':INK,'xtick.color':MID,'ytick.color':MID})
def base(title,sub,axis=True):
    f,ax=plt.subplots(figsize=(12,7),dpi=120)
    f.patch.set_facecolor(BG);ax.set_facecolor(BG)
    f.text(.042,.934,title,fontsize=26,weight='bold')
    f.text(.042,.880,sub,fontsize=15,color=MID)
    ax.set_position([.12,.18,.83,.62] if axis else [.04,.13,.92,.67])
    if axis:
        ax.spines[['top','right']].set_visible(False);ax.spines[['left','bottom']].set_color(GRAY)
        ax.grid(axis='y',color=GRAY,alpha=.8);ax.set_axisbelow(True)
    else:ax.set_xlim(0,12);ax.set_ylim(0,6);ax.axis('off')
    return f,ax
def save(f,name,foot='Illustrative figures; not reported company data.'):
    f.text(.042,.033,foot,fontsize=13,color=MID)
    p=OUT/('p3-corp-'+name+'.png')
    if not (os.getenv('P3_CORP_SKIP_EXISTING') and p.exists()):f.savefig(p,dpi=120,facecolor=BG)
    plt.close(f)
def bars(name,title,sub,labels,values,ylabel,foot='Illustrative, hypothetical amounts.',colors=None,fmt=None):
    f,a=base(title,sub)
    cs=colors or [BLUE,TEAL,ORANGE,PURPLE]*20
    xx=np.arange(len(labels));r=a.bar(xx,values,color=cs[:len(values)],width=.62)
    a.set_xticks(xx,labels,fontsize=15);a.set_ylabel(ylabel,fontsize=16)
    l,h=min(0,min(values)),max(0,max(values));span=max(h-l,1)
    a.set_ylim(l-.13*span,h+.15*span)
    for x,v in zip(xx,values):
        a.text(x,v+(.025*span if v>=0 else -.025*span),(fmt(v) if fmt else f'{v:,.2f}'.rstrip('0').rstrip('.')),ha='center',va='bottom' if v>=0 else 'top',fontsize=16,weight='bold')
    save(f,name,foot)
def stack(name,title,sub,groups,series,ylabel,foot='Illustrative, hypothetical amounts.'):
    f,a=base(title,sub);x=np.arange(len(groups));bottom=np.zeros(len(groups));neg=np.zeros(len(groups))
    for label,v,c in series:
        vv=np.array(v,dtype=float);starts=np.where(vv>=0,bottom,neg);a.bar(x,vv,bottom=starts,label=label,color=c,width=.57)
        for i,(st,val) in enumerate(zip(starts,vv)):
            if abs(val)>0 and abs(val)>=.06*max(1,max(sum(abs(np.asarray(k[1],float)) for k in series))):
                a.text(i,st+val/2,f'{val:,.1f}'.rstrip('0').rstrip('.'),ha='center',va='center',color='white',fontsize=16,weight='bold')
        bottom+=np.maximum(vv,0);neg+=np.minimum(vv,0)
    a.set_xticks(x,groups,fontsize=15);a.set_ylabel(ylabel,fontsize=15)
    a.legend(loc='upper center',bbox_to_anchor=(.5,1.15),ncol=min(4,len(series)),frameon=False,fontsize=12)
    a.set_ylim(min(0,neg.min())*1.1,max(1,bottom.max())*1.09)
    save(f,name,foot)
def bridge(name,title,sub,labels,values,ylabel,totals=(),foot='Illustrative, hypothetical amounts.'):
    f,a=base(title,sub);total=0;xx=np.arange(len(values));ys=[]
    for i,v in enumerate(values):
        if i in totals:
            b=0;h=v;total=v;color=BLUE if i==0 else TEAL
        else:
            b=min(total,total+v);h=abs(v);total+=v;color=ORANGE if v<0 else PURPLE
        a.bar(i,h,bottom=b,color=color,width=.62);ys.extend([b,b+h])
        a.text(i,b+h+.025*max(1,max(ys)),f'{v:+,.1f}'.rstrip('0').rstrip('.') if i not in totals else f'{v:,.1f}'.rstrip('0').rstrip('.'),ha='center',va='bottom',fontsize=15,weight='bold')
        if i<len(values)-1:a.plot([i+.31,i+1-.31],[total,total],color=MID,lw=1,ls=':')
    a.set_xticks(xx,labels,fontsize=13);a.set_ylabel(ylabel,fontsize=15);a.set_ylim(min(ys)*1.1 if min(ys)<0 else 0,max(ys)*1.19)
    save(f,name,foot)
def line(name,title,sub,x,curves,xlabel,ylabel,foot='Illustrative, hypothetical amounts.'):
    f,a=base(title,sub)
    for label,y,c in curves:a.plot(x,y,marker='o',lw=3,label=label,color=c)
    a.set_xlabel(xlabel,fontsize=16);a.set_ylabel(ylabel,fontsize=16)
    if len(curves)>1:a.legend(loc='best',frameon=False,fontsize=14)
    save(f,name,foot)
def flow(name,title,sub,steps,foot='Illustrative conceptual model.'):
    f,a=base(title,sub,False);xs=np.linspace(.3,9.3,len(steps));w=min(2.35,9/(len(steps)-.2))
    for i,(head,detail) in enumerate(steps):
        x=xs[i];y=2.25
        a.add_patch(FancyBboxPatch((x,y),w,1.65,boxstyle='round,pad=.08',fc=[BLUE,TEAL,PURPLE,ORANGE][i%4],ec='none'))
        a.text(x+w/2,y+1.07,head,ha='center',va='center',fontsize=16,weight='bold',color='white')
        a.text(x+w/2,y-.42,detail,ha='center',va='top',fontsize=14,color=MID)
        if i<len(steps)-1:a.add_patch(FancyArrowPatch((x+w+.08,y+.83),(xs[i+1]-.06,y+.83),arrowstyle='-|>',mutation_scale=20,color=MID,lw=2))
    save(f,name,foot)
def timeline(name,title,sub,points,foot='Illustrative timeline; spacing is proportional.'):
    f,a=base(title,sub,False);d=[p[0] for p in points];xs=1+10*(np.array(d)-min(d))/(max(d)-min(d));a.plot([1,11],[3,3],lw=3,color=GRAY)
    for i,(x,(day,h,detail)) in enumerate(zip(xs,points)):
        c=[BLUE,TEAL,ORANGE,PURPLE][i%4];dy=1 if i%2==0 else -1
        a.scatter(x,3,s=150,color=c,zorder=3);a.plot([x,x],[3,3+dy*.75],color=c,lw=2)
        a.text(x,3+dy*1.05,h,ha='center',va='center',fontsize=16,weight='bold',color=c)
        a.text(x,3+dy*1.5,detail,ha='center',va='center',fontsize=14,color=MID)
    save(f,name,foot)
def accounts():
    flow('accounts-map','Four reports, one economic system','A transaction affects different measures at different times.',
         [('Opening\nposition','Assets and\nclaims'),('Economic\nevents','Sales, costs,\nsettlement'),('Period\nresults','Earnings and\ncash movements'),('Closing\nposition','Assets, claims,\nand equity')])
    stack('accounts-stocks','The same machine, three different dates','A sale on credit increases equity before cash is collected.',
          ['Opening','Sale on credit','Cash collected'],[('Cash',[100,100,200],BLUE),('Inventory',[60,0,0],ORANGE),('Receivable',[0,100,0],TEAL)],'$ thousands','Illustrative; no debt or taxes. Total assets equal equity at every date.')
    bridge('income-stack','From revenue to net income','Beacon Controls; hypothetical annual income statement.',
           ['Revenue','Cost of\nsales','Gross\nprofit','Operating\ncost','Operating\nincome','Interest','Tax','Net\nincome'],[1000,-600,400,-250,150,-20,-26,104],'$ thousands',(0,2,4,7))
    bars('income-drivers','Same sales decline, different profit','Sales fall from $1,000k to $900k in both alternatives.',
         ['Baseline','10% lower\nvolume','10% lower\nprice'],[150,100,50],'Operating income ($k)')
    stack('balance-structure','Resources equal claims on resources','Illustrative firm; balance sheet totals both $20 million.',
          ['Assets','Liabilities + equity'],[('Cash',[1,0],BLUE),('Receivables + inventory',[9,0],TEAL),('Equipment',[10,0],PURPLE),('Creditors',[0,10],ORANGE),('Equity',[0,10],BLUE)],'$ millions')
    stack('balance-financing','Debt finances additional assets','An equipment purchase rearranges assets; equity is unchanged.',
          ['Before','After'],[('Liabilities',[10,13],ORANGE),('Equity',[10,10],BLUE)],'$ millions','Illustrative. Total assets match the combined claims ($20m then $23m).')
    bridge('cash-bridge','Accrual profit is not operating cash','Noncash expenses and operating balances reconcile earnings to cash.',
           ['Net\nincome','Deprec-\niation','Receiv-\nables','Inventory','Payables','Operating\ncash'],[104,50,-70,-40,25,69],'$ thousands',(0,5))
    bridge('cash-total','Why cash fell despite a profit','Equipment spending exceeded cash from operations.',
           ['Opening\ncash','Operating','Investing','Financing','Closing\ncash'],[100,69,-120,35,84],'$ thousands',(0,4))
    timeline('wc-cycle','Working capital has a time dimension','75 days between payment to the supplier and customer collection.',
             [(0,'Day 0','Receive goods'),(30,'Day 30','Pay supplier'),(60,'Day 60','Sell goods'),(105,'Day 105','Collect cash')])
    bars('wc-growth','Faster growth needs more funding','Same turnover days; operating working capital rises 20%.',['Before growth','After 20% growth'],[630,756],'Operating working capital ($k)')
    line('depr-schedule','Carrying amount falls over time','$500k cost less $50k estimated residual over five years.',
         range(6),[('Carrying amount',[500,410,320,230,140,50],BLUE)],'Years elapsed','$ thousands')
    bars('depr-compare','Estimated life changes annual cost','Same $500k asset and $50k residual under straight-line method.',
         ['Five-year life','Ten-year life'],[90,45],'Annual depreciation ($k)')
    stack('goodwill-allocation','Purchase consideration is allocated','A $18m acquisition includes $10m identifiable net assets.',
          ['Consideration'],[('Identifiable net assets',[10],BLUE),('Goodwill',[8],TEAL)],'$ millions')
    bars('goodwill-impair','A reporting-unit write-down','Carrying value $30m, fair value $25m; assumed ASC 350 test.',
         ['Goodwill before','Impairment charge','Goodwill after'],[8,5,3],'$ millions')
    bars('capex-timing','Investment now, cost allocation later','Machine costs $600k, six-year straight line, no residual.',
         ['Purchase\nyear 0','Expense\nyear 1','Expense\nyear 2','Expense\nyear 3','Expense\nyear 4','Expense\nyear 5','Expense\nyear 6'],[600,100,100,100,100,100,100],'$ thousands')
    stack('capex-maintenance','The maintenance estimate changes the story','$150m operating cash and $100m total investment in both cases.',
          ['Maintenance $30m','Maintenance $60m'],[('Cash after investment',[50,50],BLUE),('Growth capex',[70,40],TEAL),('Maintenance capex',[30,60],ORANGE)],'$ millions')
def quality():
    bridge('ebitda-bridge','Reconstruct EBITDA from net income','Hypothetical industrial firm; all amounts in $ millions.', ['Net\nincome','Tax','Interest','Deprec. +\namort.','EBITDA'],[18,6,6,12,42],'$ millions',(0,4))
    bridge('ebitda-cash','EBITDA is not available cash','A stylized cash bridge from the same firm.', ['EBITDA','Working\ncapital','Cash\ntaxes','Cash\ninterest','Capex','Cash\nremaining'],[42,-8,-6,-6,-20,2],'$ millions',(0,5))
    stack('fcf-uses','From operating cash to free cash','Illustrative operating cash flow equals $60 million.', ['Operating cash'],[('Maintenance investment',[20],ORANGE),('Expansion investment',[15],PURPLE),('Free cash flow',[25],TEAL)],'$ millions')
    line('fcf-timing','An investment cycle changes free cash flow','Operating cash is flat; expansion raises year-two capital spending.',[1,2,3],[('Operating cash',[60,60,60],BLUE),('Capex',[25,65,25],ORANGE),('Free cash flow',[35,-5,35],TEAL)],'Year','$ millions')
    bars('roic-charge','Return above the capital charge','15% ROIC versus assumed 10% cost of capital on $150m.', ['NOPAT','Capital charge','Economic profit'],[22.5,15,7.5],'$ millions')
    bars('roic-paths','Different mechanisms, similar returns','Software: 18% margin × 1.67 turnover; distribution: 5% × 5.', ['Software maintenance','Distribution'],[30,25],'ROIC (%)',fmt=lambda v:f'{v:.0f}%')
    stack('margin-dollar','How much of each sales dollar remains?','Hypothetical manufacturer; $200 million sales.', ['Revenue allocation'],[('Cost of sales',[120],BLUE),('Operating expenses',[50],TEAL),('Interest and tax',[15],ORANGE),('Net income',[15],PURPLE)],'$ millions')
    line('margin-volume','Fixed operating expense amplifies demand changes','$100 price, $60 variable cost, $50m fixed cost.', [1.8,2,2.2],[('Operating margin',[22/180*100,15,38/220*100],BLUE)],'Units sold (millions)','Operating margin (%)')
    stack('dilution-ownership','The same shares, a smaller ownership fraction','One million shares held unchanged.', ['Before issue','After issue'],[('Founder',[1,1],TEAL),('Other shares',[9,11],BLUE)],'Millions of shares','Illustrative. Founder fraction falls from 10% to 8.33%.')
    bars('dilution-eps','The denominator changes per-share earnings','$12m earnings in both cases; denominator rises from 10m to 11m.', ['Basic EPS','Diluted EPS'],[1.2,12/11],'Dollars per share',fmt=lambda x:f'${x:.2f}')
    bars('management-expense','Deferring expense overstates current profit','Same operations and cash; $20m incorrectly capitalized.', ['Correct expense','Improper capitalization'],[30,50],'Current-year operating profit ($m)')
    f,a=base('Two routes to changing reported earnings','Accounting action changes recognition; economic action changes activity.',False)
    for y,labels,colors in [(4.05,['Accounting judgment','Timing of expense','Reported earnings'],[BLUE,TEAL,PURPLE]),(1.6,['Real business decision','Operating activity','Current + future results'],[BLUE,TEAL,ORANGE])]:
        for i,(label,color) in enumerate(zip(labels,colors)):
            x=.25+4*i;a.add_patch(FancyBboxPatch((x,y),3.4,1.1,boxstyle='round,pad=.08',fc=color,ec='none'))
            a.text(x+1.7,y+.55,label,ha='center',va='center',fontsize=15,weight='bold',color='white')
            if i<2:a.add_patch(FancyArrowPatch((x+3.5,y+.55),(x+3.95,y+.55),arrowstyle='-|>',mutation_scale=20,color=MID,lw=2))
    save(f,'management-paths')
    flow('10k-map','A filing is an interconnected record','Read across disclosures rather than relying on one financial subtotal.', [('Business','Products and\ndependencies'),('Risk factors','Where the system\ncan fail'),('MD&A','Management\nexplanation'),('Statements\n+ notes','Measured results\nand policies')])
    bars('10k-question','Receivables grew faster than sales','Growth rates from hypothetical prior- and current-year balances.', ['Revenue\n100 → 120','Operating profit\n15 → 19','Receivables\n15 → 30'],[20,4/15*100,100],'Change (%)',fmt=lambda x:f'{x:.1f}%')
    bars('quarter-season','One quarter, two different comparisons','Quarterly revenue; seasonal fourth-quarter peak.', ['Prior Q1','Prior Q4','Current Q1'],[40,70,50],'Revenue ($m)')
    bars('quarter-ytd','Quarter cash versus year-to-date cash','Q3 operating cash = nine-month minus six-month total.', ['Six months\nYTD','Nine months\nYTD','Q3 only'],[24,30,6],'Operating cash ($m)')
    bridge('call-drivers','Separate volume from pricing','Illustrative management explanation; no other revenue changes.', ['Prior\nrevenue','Volume\neffect','Pricing\neffect','Current\nrevenue'],[100,8,4,112],'$ millions',(0,3))
    f,a=base('Guidance is a dated, conditional range','An invented annual revenue forecast, revised as conditions change.')
    a.hlines([0,1],[110,120],[118,130],colors=[ORANGE,BLUE],linewidth=14)
    for y,lo,hi in [(0,110,118),(1,120,130)]:
        a.text(lo-.6,y,f'{lo}',ha='right',va='center',fontsize=16,weight='bold');a.text(hi+.6,y,f'{hi}',ha='left',va='center',fontsize=16,weight='bold')
    a.set_yticks([0,1],['Later call','Initial call']);a.set_xlim(100,138);a.set_ylim(-.5,1.5);a.set_xlabel('Forecast annual sales ($ millions)')
    save(f,'call-guidance','Illustrative forecast ranges; neither is realized revenue.')
def valuation():
    bars('pe-comparison','Same share price, different earnings multiple','Both shares cost $40; annual EPS is $2 and $4, respectively.', ['Firm A\n$2 EPS','Firm B\n$4 EPS'],[20,10],'P/E multiple (×)',fmt=lambda x:f'{x:.0f}×')
    bars('pe-risk','Required return changes the implied multiple','No growth; all annual earnings are distributed forever.', ['8% return','10% return','12% return'],[1/.08,1/.10,1/.12],'Forward P/E (×)',fmt=lambda x:f'{x:.2f}×')
    f,a=base('Basic EPS weights shares by time','Ten million shares for half the year; twelve million for the other half.')
    a.step([0,6,12],[10,12,12],where='post',color=BLUE,lw=4);a.axhline(11,ls='--',color=TEAL,lw=3)
    a.text(2,11.15,'11m weighted average',color=TEAL,fontsize=17,weight='bold')
    a.set(xlim=(0,12),ylim=(0,14),xlabel='Months elapsed',ylabel='Common shares (millions)');a.set_xticks([0,3,6,9,12])
    save(f,'eps-time')
    bars('eps-denominator','EPS can rise with unchanged total earnings','$20m earnings; weighted-average shares decline from 10m to 8m.', ['Before\n10m shares','After\n8m shares'],[2,2.5],'EPS ($ per share)',fmt=lambda x:f'${x:.2f}')
    bridge('ev-bridge','From common equity to enterprise value','A simplified market-value bridge; no other claims.', ['Common\nequity','Debt','Excess\ncash','Enterprise\nvalue'],[200,100,-30,270],'$ millions',(0,3))
    stack('ev-structures','Same operations, different equity claims','Subtract excess cash from equity plus debt; both EVs equal $270m.', ['Firm A','Firm B'],[('Equity',[200,240],BLUE),('Debt',[100,40],ORANGE),('Less excess cash',[-30,-10],TEAL)],'$ millions')
    f,a=base('Multiples change with the denominator','Both firms: $300m enterprise value and $150m sales.')
    xx=np.arange(3);w=.34
    for i,(n,vs,c) in enumerate([('Firm A',[2,300/45,300/35],BLUE),('Firm B',[2,10,30],TEAL)]):
        p=xx+(i-.5)*w;a.bar(p,vs,width=w,color=c,label=n)
        for x,v in zip(p,vs):a.text(x,v+.55,f'{v:.1f}×',ha='center',weight='bold',fontsize=15)
    a.set_xticks(xx,['EV / revenue','EV / EBITDA','EV / EBIT']);a.set_ylim(0,35);a.legend(frameon=False);a.set_ylabel('Enterprise multiple (×)')
    save(f,'multiples-grid')
    stack('multiples-capex','Capital expenditure changes the cash picture','Difference before working capital and tax; not free cash flow.', ['Firm A','Firm B'],[('EBITDA less capex',[33,6],TEAL),('Capex',[12,24],ORANGE)],'$ millions')
    f,a=base('Future cash is worth less today','Year-end cash flows discounted at 10% per year.')
    xx=np.arange(3);w=.34;vals=[20,24,28];pvs=[v/1.1**(i+1) for i,v in enumerate(vals)]
    for i,(n,vs,c) in enumerate([('Nominal cash flow',vals,BLUE),('Present value',pvs,TEAL)]):
        p=xx+(i-.5)*w;a.bar(p,vs,width=w,color=c,label=n)
        for x,v in zip(p,vs):a.text(x,v+.45,f'{v:.2f}',ha='center',fontsize=15,weight='bold')
    a.set_xticks(xx,['Year 1','Year 2','Year 3']);a.set_ylim(0,35);a.legend(frameon=False);a.set_ylabel('$ millions')
    save(f,'dcf-periods')
    stack('dcf-terminal','Most value lies beyond this brief forecast','Estimated operations value ≈ $327.27m in hypothetical DCF.', ['Present operating value'],[('Explicit years 1–3',[59.05],BLUE),('Beyond year 3',[357/1.1**3],TEAL)],'$ millions')
    stack('wacc-contribution','Capital providers contribute to WACC','60% equity × 12%; 40% debt × 6% × (1 − 25%).', ['Weighted average'],[('Equity contribution',[7.2],BLUE),('Debt contribution',[1.8],TEAL)],'Percentage points')
    line('wacc-leverage','Borrowing can eventually raise funding costs','Rate assumptions change with leverage; this is not an observed curve.',[0,40,70],[('WACC',[10,9,12.3],BLUE)],'Debt share of capital (%)','WACC (%)')
    bars('terminal-time','Terminal value must be discounted to today','Year-five value $850m; discount five years at 8%.', ['End of year 5','Present value'],[850,850/1.08**5],'$ millions')
    stack('terminal-reinvest','Growth needs reinvestment','Both firms earn $80m NOPAT; both initially grow operating profit 2%.', ['10% return on\nnew capital','5% return on\nnew capital'],[('Free cash flow',[64,48],TEAL),('Net reinvestment',[16,32],ORANGE)],'$ millions')
    bars('relative-peer','A peer range is not a valuation distribution','Three hypothetical operating comparables; median 8×.', ['Peer A','Peer B\n(median)','Peer C'],[7,8,10],'EV / EBITDA (×)',fmt=lambda x:f'{x:.0f}×')
    bars('relative-range','Equity is the residual after debt and cash','$25m EBITDA; debt $60m; excess cash $10m; 15m shares.', ['7× multiple','8× multiple','10× multiple'],[125/15,150/15,200/15],'Implied equity value ($/share)',fmt=lambda x:f'${x:.2f}')
    f,a=base('Value is sensitive to the rate-growth spread','Next-year cash flow fixed at $10m; perpetual model, $ millions.',False)
    rates=[.08,.09,.10,.11];growth=[.01,.02,.03];m=np.array([[10/(r-g) for g in growth] for r in rates])
    a.set_xlim(0,12);a.set_ylim(0,6)
    for i,r in enumerate(rates):
        a.text(1.8,4.55-i*.95,f'{r:.0%}',ha='center',va='center',fontsize=17,weight='bold')
        for j,g in enumerate(growth):
            x=3.05+j*2.85;y=4.1-i*.95;c=plt.cm.Blues(.28+.55*(m[i,j]-m.min())/(m.max()-m.min()))
            a.add_patch(FancyBboxPatch((x,y),2.5,.86,boxstyle='round,pad=.03',fc=c,ec='none'))
            a.text(x+1.25,y+.43,f'{m[i,j]:.1f}',ha='center',va='center',fontsize=19,weight='bold',color='white' if m[i,j]>165 else INK)
    for j,g in enumerate(growth):a.text(4.3+j*2.85,5.3,f'{g:.0%} growth',ha='center',fontsize=16,weight='bold')
    a.text(1.8,5.3,'Discount rate',ha='center',fontsize=15,weight='bold')
    save(f,'sensitivity-grid')
    stack('sensitivity-scenarios','Demand and capital requirements move together','After-tax operating earnings allocated to reinvestment and FCFF.', ['Downturn','Base','Strong demand'],[('Free cash flow',[5.1,7.25,8.025],TEAL),('Net reinvestment',[3,4,6],ORANGE)],'$ millions')
def industries():
    bars('growth-increment','Growth depends on the return on new capital','Both firms reinvest $10m; incremental returns differ.', ['Firm A\n20% return','Firm B\n5% return'],[2,.5],'Additional annual operating profit ($m)')
    line('growth-compound','Compounding magnifies forecast differences','$100m starting revenue; constant growth assumed for five years.', range(6),[(f'{g:.0%} growth',[100*(1+g)**i for i in range(6)],c) for g,c in [(0.05,BLUE),(.15,TEAL),(.25,ORANGE)]],'Years elapsed','Revenue ($ millions)')
    flow('semi-chain','Chip economics extend across the value chain','Different firms capture different production stages.', [('Design','Architecture and\nverification'),('Fabrication','Process and\nwafer yield'),('Package\n+ test','Assembly and\nperformance'),('System\nintegration','Final product\nand demand')])
    bars('semi-yield','Lower yield raises usable-die cost','$10,000 wafer processing cost; 500 gross dies, no packaging.', ['50% yield\n250 good dies','80% yield\n400 good dies'],[40,25],'Wafer cost per good die ($)',fmt=lambda x:f'${x:.0f}')
    line('saas-recognition','Cash collection and revenue recognition diverge','$120k paid upfront for twelve months of access.',[0,3,6,9,12],[('Cash collected',[120]*5,BLUE),('Revenue recognized',[0,30,60,90,120],TEAL),('Unearned revenue',[120,90,60,30,0],ORANGE)],'Months elapsed','$ thousands, cumulative / balance')
    bridge('saas-retention','Existing customer retention is not new sales','Recurring revenue from one starting customer cohort.', ['Starting\nARR','Customer\nchurn','Expansion','Ending\ncohort ARR'],[1000,-100,150,1050],'$ thousands',(0,3))
    stack('distress-waterfall','More proceeds reach junior claims last','Simplified priority illustration; actual recoveries depend on law and terms.', ['Low value\n$80m','High value\n$120m'],[('Secured debt',[60,60],BLUE),('Unsecured debt',[20,40],TEAL),('Common equity',[0,20],ORANGE)],'$ millions')
    bars('distress-recovery','Scenario recovery and the time value of money','60% low / 40% high, two years, assumed 15% rate.', ['Low\ncase','High\ncase','Expected\nnominal','Discounted\nexpected'],[20,40,28,28/1.15**2],'Recovery value ($ millions)')
    bridge('reit-noi','From potential rent to property income','Simplified annual net operating income (NOI).', ['Potential\nrent','Vacancy and\ncredit loss','Property\nexpenses','NOI'],[30,-3,-9,18],'$ millions',(0,3))
    stack('reit-caprate','A higher cap rate reduces residual equity','Same $18m NOI, fixed $120m debt; no other adjustments.', ['6% cap rate','7.5% cap rate'],[('Debt',[120,120],ORANGE),('Residual equity',[180,120],TEAL)],'$ millions')
    flow('fundamental-map','Fundamentals connect the economy to cash','Trace business mechanisms to measurable outcomes.', [('Economy','Rates, wages,\ninput prices'),('Industry','Competition and\ncapacity'),('Enterprise','Products, costs,\nresources'),('Financial\nresults','Profit, investment,\nand cash')])
    bars('fundamental-drivers','Operating profit responds to economic forces','Baseline, a materials shock and partial pricing response.', ['Baseline','Input cost shock','Pricing response'],[15,10,12.05],'Operating profit ($m)')
    bars('sotp-segments','Separate businesses, separate assumptions','Utility 8× EBITDA; software 12×; manufacturing 6×.', ['Utility','Software','Manufacturing'],[400,240,180],'Segment enterprise value ($m)')
    bridge('sotp-bridge','From segment values to parent equity','Illustrative combined EV and adjustments; no other claims.', ['Segment\nEVs','Corporate\noverhead','Group\nEV','Debt','Excess\ncash','Equity'],[820,-40,780,-200,30,610],'$ millions',(0,2,5))
if __name__=='__main__':accounts();quality();valuation();industries()
