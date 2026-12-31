"""Original teaching figures for PDV China economy courses; no third-party artwork."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import textwrap
ROOT=Path(__file__).resolve().parents[2]
BG='#121f2a'; FG='#eef5fa'; MUT='#b7c7d4'; GRID='#425363'; COLORS=['#67cbe2','#f5c46f','#84ddb2','#ee9dac']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':17,'text.color':FG,'axes.labelcolor':MUT,'xtick.color':FG,'ytick.color':FG,'axes.edgecolor':GRID})
def frame(title,sub,src):
    f=plt.figure(figsize=(12,7),dpi=120,facecolor=BG)
    f.text(.055,.925,title,fontsize=26,fontweight='bold')
    f.text(.055,.86,sub,fontsize=15,color=MUT)
    f.text(.055,.045,src,fontsize=12,color=MUT)
    return f
def save(f,name):
    f.savefig(ROOT/'shared-assets'/f'china-econ-{name}.png',dpi=120,facecolor=BG);plt.close(f)
def bars(name,title,sub,src,labels,values,unit,limit=None,colors=None,fmt=None):
    f=frame(title,sub,src);ax=f.add_axes([.28,.18,.63,.59],facecolor=BG)
    a=list(range(len(values))); ax.barh(a,values,color=colors or [COLORS[i%4] for i in a],height=.52)
    ax.set_yticks(a,labels);ax.invert_yaxis();ax.set_xlabel(unit,labelpad=9)
    mx=limit or max(values)*1.30; mn=min(0,min(values)*1.25);ax.set_xlim(mn,mx);ax.axvline(0,color=MUT,lw=1)
    ax.xaxis.grid(True,color=GRID,alpha=.7);ax.set_axisbelow(True)
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(length=0)
    for i,v in enumerate(values):
        ax.text(v+(.018*(mx-mn) if v>=0 else -.018*(mx-mn)),i,(fmt(v) if fmt else f'{v:g}'),va='center',ha='left' if v>=0 else 'right',fontweight='bold',fontsize=19)
    save(f,name)
def cards(name,title,sub,src,items,foot='',loop=False):
    f=frame(title,sub,src);ax=f.add_axes([.05,.21,.90,.55]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
    n=len(items);w=.20 if n==4 else .27; xs=[.012+i*(.976-w)/(n-1) for i in range(n)]
    for i,((a,b),x) in enumerate(zip(items,xs)):
        ax.add_patch(FancyBboxPatch((x,.27),w,.61,boxstyle='round,pad=.009,rounding_size=.022',facecolor='#203344',edgecolor=COLORS[i%4],linewidth=1.9))
        ax.text(x+w/2,.77,a,fontsize=17,fontweight='bold',ha='center',va='top',color=COLORS[i%4])
        ax.text(x+w/2,.56,b,fontsize=14,linespacing=1.2,ha='center',va='top')
        if i+1<n:ax.add_patch(FancyArrowPatch((x+w+.009,.57),(xs[i+1]-.007,.57),arrowstyle='-|>',mutation_scale=16,color=MUT,linewidth=1.8))
    if loop:
        ax.plot([xs[-1]+w/2,xs[-1]+w/2,xs[0]+w/2],[.26,.11,.11],color=MUT,lw=1.6)
        ax.add_patch(FancyArrowPatch((xs[0]+w/2,.11),(xs[0]+w/2,.26),arrowstyle='-|>',mutation_scale=16,color=MUT,lw=1.6))
    if foot:f.text(.055,.12,foot,fontsize=14)
    save(f,name)
def stacked(name,title,sub,src,labels,segments,unit,limit=None):
    f=frame(title,sub,src);ax=f.add_axes([.30,.25,.62,.50],facecolor=BG)
    y=list(range(len(labels)));last=[0]*len(labels)
    for j,(lab,vals) in enumerate(segments):
        ax.barh(y,vals,left=last,label=lab,color=COLORS[j],height=.49)
        for i,v in enumerate(vals):
            if v>max(sum(t[1][i] for t in segments) for i in y)*.07:ax.text(last[i]+v/2,i,f'{v:g}',color=BG,fontsize=16,ha='center',va='center',fontweight='bold')
        last=[a+b for a,b in zip(last,vals)]
    ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlabel(unit,labelpad=9);ax.set_xlim(0,limit or max(last)*1.15)
    for s in ax.spines.values():s.set_visible(False)
    ax.xaxis.grid(True,color=GRID,alpha=.65);ax.set_axisbelow(True);ax.tick_params(length=0)
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.25),frameon=False,ncol=len(segments),fontsize=13)
    save(f,name)
def parallel(name,title,sub,src,items,foot=''):
    f=frame(title,sub,src);ax=f.add_axes([.055,.22,.89,.56]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
    for i,row in enumerate(items):
        y=.54 if i==0 else .02
        for j,(a,b) in enumerate(row):
            x=.01+.35*j
            ax.add_patch(FancyBboxPatch((x,y),.28,.39,boxstyle='round,pad=.009,rounding_size=.022',facecolor='#203344',edgecolor=COLORS[i],linewidth=1.9))
            ax.text(x+.14,y+.31,a,fontsize=17,fontweight='bold',ha='center',va='top',color=COLORS[i])
            ax.text(x+.14,y+.19,b,fontsize=14,ha='center',va='top')
            if j+1<len(row):ax.add_patch(FancyArrowPatch((x+.288,y+.195),(x+.342,y+.195),arrowstyle='-|>',mutation_scale=16,color=MUT,linewidth=1.8))
    if foot:f.text(.055,.12,foot,fontsize=14)
    save(f,name)
def transformation():
    cards('t1-incentive','Changing the return to extra effort','Illustrative household contract','PDV conceptual example; historical model inspired by rural reform',[('Contract','Deliver agreed\nquota'),('Choice','Household decides\nhow to farm'),('Surplus','Retain or sell\nextra output'),('Learning','Invest and\nchange process')],'The reform changed control and incentives; land remained collectively owned.',True)
    bars('t1-adoption','A reform scaled from pilot to national use','Share of rural households under the new system, end of 1983','World Bank / DRC, Four Decades of Poverty Reduction in China (2022), p. 27.',['New system','Other'],[94.2,5.8],'Percent of rural households',112)
    parallel('t2-zones','Two distinct routes to industrialization','Rural enterprise and special economic zones','PDV synthesis from World Bank / DRC (2022) and Zeng (2015).',[[('Rural firms','Nearby labor and demand'),('Local supply','Domestic relationships'),('Growth','Rural employment')],[('Coastal zones','New rules and capital'),('Foreign investment','Export relationships'),('Growth','Wider market access')]],'Rural firms and coastal zones coexisted.')
    bars('t2-tves','Rural enterprises multiplied','Township and village enterprises, historical count','World Bank / DRC (2022), Four Decades of Poverty Reduction in China.',['1978','1996'],[1.5,23],'Million enterprises',28)
    cards('t3-membership','The opening of trade was a sequence','Selected institutional milestones; not to scale','Zeng (World Bank, 2015); WTO accession records, 2001.',[('1978','Reform and\nopening'),('1980','Four early\nSEZs'),('1990s','Broader market\nreforms'),('2001','WTO\naccession')],'Trade commitments changed expectations; factories and suppliers still had to be built.')
    stacked('t3-value','Export value is not national income','Fictional appliance sold to an overseas buyer for 100 currency units','PDV illustrative price decomposition, not observed Chinese trade data.',['Gross export'],[('Imported inputs',[35]),('Domestic value added',[65])],'Currency units',110)
    bars('t4-shift','The shift out of agriculture','Agricultural share of total employment, historical estimates','World Bank / DRC 2022, citing Cai 2017; employment series vintage.',['1978','2015'],[69.6,18.3],'Percent',82)
    stacked('t4-productivity','Output can rise without adding workers','Fictional economy, same 100 workers in both cases','PDV illustration: farm output 2 units/worker; industry output 5 units/worker.',['70 farm / 30 industrial','30 farm / 70 industrial'],[('Farm output',[140,60]),('Industrial output',[150,350])],'Annual output units',470)
def manufacturing():
    bars('m1-scale','Manufacturing expanded on a global scale','China’s share of global manufacturing value added','UNIDO, Industrial Statistics Yearbook 2025; selected years.',['1990','2024'],[2.8,32],'Percent of world manufacturing value added',40)
    cards('m1-cluster','How a cluster can reinforce itself','Conceptual mechanism, illustrated by Wenzhou footwear','PDV synthesis from World Bank, Tales from the Development Frontier (2013).',[('Suppliers','Specialized parts\nand expertise'),('Assemblers','Frequent orders\nand trials'),('Market','More recurring\ndemand'),('Capacity','New expertise\nand investment')],'Shared demand supports specialization; this feedback is not automatic.',True)
    bars('m2-yield','Small process gains compound','Final first-pass yield through five hypothetical stages','PDV illustration: 0.98⁵ = 90.4%; 0.995⁵ = 97.5%.',['98% per stage','99.5% per stage'],[90.4,97.5],'Percent of initial units passing all five stages',110)
    stacked('m2-robots','Industrial robot installations','Worldwide new robot installations in 2024','International Federation of Robotics, 2024 installations in updated 2026 release.',['World total'],[('China',[54]),('Rest of world',[46])],'Percent of new installations',110)
    stacked('m3-delivered','Price is only one part of delivered cost','Two fictional suppliers; no observed tariffs or factory prices','PDV illustrative calculation: 80 + 12 + 7 = 99; 90 + 8 + 4 = 102.',['Distant supplier','Nearer supplier'],[('Price',[80,90]),('Delivery / import',[12,8]),('Finance / quality',[7,4])],'Currency units per product',115)
    bars('m3-logistics','Logistics ratings vary across dimensions','China’s 2023 Logistics Performance Index ratings','APEC Economic Report, 2023, Table A.8, using World Bank LPI data.',['Customs','Infrastructure','Intl. shipments','Competence','Tracking / tracing','Timeliness'],[3.3,4.0,3.6,3.8,3.8,3.7],'Rating on 1–5 scale',5.4)
    stacked('m4-value','Identical exports, different domestic income','Hypothetical controller exported at 100 currency units','PDV illustration; economic value added is not a legal rule of origin.',['Assembly alone','Deeper local supply'],[('Domestic value added',[15,45]),('Foreign value added',[85,55])],'Currency units',110)
    bars('m4-vietnam','Local firms can remain outside global chains','Vietnam: firms meeting broad GVC participation indicator','World Bank, Viet Nam 2045: Trading Up in a Changing World.',['2009','2023'],[35,18],'Percent of surveyed local businesses',45)
def financial():
    bars('f1-banks','Large institutions dominate banking assets','Approximate shares of total banking assets; IMF assessment vintage','IMF, Financial System Stability Assessment, China (2025); residual calculated.',['Six large banks','Medium-sized','Small banks','Other'],[42,30,12,16],'Percent of banking assets',50)
    f=frame('A loan creates both an asset and a liability','Fictional simplified bank: balance-sheet totals in millions','PDV accounting example. Three points in time; no income, taxes or other changes modelled.')
    ax=f.add_axes([.07,.18,.87,.61],facecolor=BG);ax.axis('off');ax.set_xlim(0,1);ax.set_ylim(0,1)
    for i,(a,b,c,d) in enumerate([('Initial',100,90,10),('Loan + deposit',120,110,10),('Loss recognized',115,110,5)]):
        x=.02+i*.33;ax.text(x+.085,.94,a,fontsize=18,ha='center',weight='bold')
        for j,(v1,v2) in enumerate([(b,0),(c,d)]):
            xx=x+.02+j*.13; ax.bar(xx,v1/170,width=.10,color=COLORS[j],bottom=.11);ax.text(xx,.11+v1/340,str(v1),color=BG,ha='center',weight='bold')
            if v2:ax.bar(xx,v2/170,width=.10,bottom=.11+v1/170,color=COLORS[2]);ax.text(xx,.12+(v1+v2)/170,f'+{v2}',ha='center',fontsize=12,weight='bold')
            ax.text(xx,.055,('Assets','Liab.')[j],ha='center',fontsize=13)
    ax.text(.79,.015,'Green cap = equity',color=COLORS[2],fontsize=13,ha='center')
    save(f,'f1-balance')
    cards('f2-transmission','Monetary policy has several links','Simplified transmission chain; each link depends on other conditions','PDV synthesis from PBOC Governor Pan, June 2024 speech.',[('PBOC','Liquidity and\npolicy price'),('Banks','Funding and\nrisk capacity'),('Credit','Loan rates and\navailability'),('Demand','Borrower plans\nand spending')],'A rate cut need not create new spending if investment demand is weak.')
    bars('f2-interest','Borrowing rates change financing cost','Hypothetical one-year simple-interest loan of ¥1 million','PDV example, not quoted rates or actual loan terms.',['4% annual rate','3% annual rate'],[40000,30000],'Annual interest in yuan',48000,fmt=lambda v:f'{v:,}')
    parallel('f3-routes','Two routes for savings to reach borrowers','Simplified legal and economic structures; actual products vary','PDV synthesis from BIS Working Paper 822 (2019).',[[('Depositor','Bank deposit claim'),('Bank','On-balance-sheet loan'),('Borrower','Project or business')],[('Investor','Investment product'),('Managed pool','Credit assets'),('Borrower','Project or business')]],'Identify which entity ultimately bears the credit risk.')
    f=frame('When financing matures before the asset','Hypothetical one-year funding of a five-year project','PDV illustration: repayment terms simplified; no intermediate cash flows shown.');ax=f.add_axes([.1,.24,.82,.48],facecolor=BG)
    ax.set_xlim(-.2,5.3);ax.set_ylim(-.4,2.0);ax.set_xticks(range(6),[str(n) for n in range(6)]);ax.set_xlabel('Year')
    ax.set_yticks([]);[sp.set_visible(False) for sp in ax.spines.values()]
    for y,end,label,c in [(1.45,1,'Investor repayment due',COLORS[0]),(.55,5,'Project principal due',COLORS[1])]:
        ax.plot([0,end],[y,y],lw=13,color=c,solid_capstyle='round');ax.text(0,y+.20,label,fontsize=17,weight='bold')
    ax.annotate('Funding gap: 4 years', xy=(1,.06),xytext=(5,.06),ha='right',va='center',arrowprops=dict(arrowstyle='<->',color=MUT,lw=2),fontsize=16)
    save(f,'f3-maturity')
    bars('f4-fx','Currency trading is not reserve ownership','Selected currencies in global OTC FX turnover, April 2025','BIS Triennial Survey 2025, revised results; all currency shares sum to 200%.',['US dollar','Euro','Japanese yen','Sterling','Renminbi'],[89.2,28.9,16.8,10.2,8.5],'Percent of transactions on one side',108)
    bars('f4-sdr','The SDR uses a defined currency basket','Weights effective August 2022; not observed reserve holdings','IMF Executive Board, 2022 SDR valuation review.',['US dollar','Euro','Renminbi','Japanese yen','Sterling'],[43.38,29.31,12.28,7.59,7.44],'Percent weight in basket',52)
def property_market():
    cards('p1-cycle','The economics of developing a site','Simplified development sequence; payment timing varies','PDV conceptual diagram.',[('Land rights','Access to\ndevelopment site'),('Finance','Equity, debt and\nsales receipts'),('Construction','Labor, materials\nand contractors'),('Sales','Recover costs;\nrepay obligations')],'Future projects depend on funding, demand and suitable sites.')
    bars('p1-budget','Where anticipated sales proceeds go','Fictional housing development: revenue of 100 million yuan','PDV illustration: projected expenses of 85 and surplus of 15.',['Land rights','Construction','Finance','Other expenses','Surplus'],[25,45,5,10,15],'Million yuan',55,colors=[COLORS[0]]*4+[COLORS[2]])
    cards('p2-feedback','Delivery confidence affects funding','Conceptual presale feedback; not inevitable','PDV synthesis from IMF Global Financial Stability Report, October 2022.',[('Confidence','Buyers worry\nabout delivery'),('Presales','New receipts\ndecline'),('Funding','Less cash for\nconstruction'),('Delivery','Delays can raise\nconcern')],'Project completion funding can interrupt this cycle.',True)
    bars('p2-countrygarden','Country Garden annual financial results','Consolidated revenue and loss; nominal yuan, rounded','Country Garden Holdings Annual Report 2024; prior-year comparatives.',['2023 revenue','2024 revenue','2023 loss magnitude','2024 loss magnitude'],[401,252.8,201,35.1],'Billion yuan',480,colors=[COLORS[0],COLORS[0],COLORS[3],COLORS[3]])
    bars('p3-land','Land revenue declined from its peak','Land-use-rights sales receipts, selected years','PIIE (2024), citing Ministry of Finance data.',['2012','2021','2022','2023'],[2.7,8.7,6.7,5.8],'Trillion yuan (nominal)',10.5)
    bars('p3-bridge','A useful bridge can still have a cash gap','Illustrative infrastructure vehicle: annual operating cash and interest','PDV illustration: ¥8m income − ¥4m cost = ¥4m available; interest ¥5m.',['Operating revenue','Operating costs','Cash available','Interest payment'],[8,4,4,5],'Million yuan per year',9.5,colors=[COLORS[0],COLORS[1],COLORS[2],COLORS[3]])
    bars('p4-activity','Construction activity weakened in 2024','NBS comparable year-on-year changes; distinct stages','National Bureau of Statistics, 2024 real estate development and sales release.',['Development investment','Under construction','New starts','Completions'],[-10.6,-12.7,-23,-27.7],'Percent year-on-year change',3,colors=[COLORS[3]]*4)
    bars('p4-stock','Sales alone do not determine inventory','Fictional city: homes available at the beginning and end of a year','PDV example: 60k + 6k − 12k = 54k; 60k + 10k − 8k = 62k.',['Starting stock','A: ending stock','B: ending stock'],[60,54,62],'Thousand unsold homes',73)
def demographics():
    bars('d1-aging','Older cohorts account for a rising share','Share of measured population aged 60 or older','NBS: 2010 and 2020 censuses; 2025 annual communiqué (different reference dates).',['2010 census','2020 census','2025 estimate'],[13.26,18.7,23.0],'Percent aged 60 or older',28)
    bars('d1-cohort','A higher birth rate can yield fewer births','Hypothetical women in one age interval, not TFR','PDV illustration: 1m × 70/1,000 = 70k; 0.6m × 80/1,000 = 48k.',['Larger cohort','Smaller cohort'],[70,48],'Thousand births in one year',85)
    bars('d2-migration','Residence and registration can differ','Reported floating population under census definitions','Kam Wing Chan, KNOMAD/World Bank (2021), citing census data.',['2010','2020'],[221,376],'Million people',450)
    stacked('d2-services','Schools serve actual residents','Hypothetical district: capacity based on registration only','PDV illustration: if all resident children require seats, gap is 10,000.',['Resident children'],[('Registered',[50]),('Nonregistered residents',[10])],'Thousand children',68)
    stacked('d3-pension','Fewer contributors change pension cash flow','Illustrative annual contributions needed for fixed benefits','PDV example: 300 or 200 contributors at ¥1,000; 100 benefits at ¥3,000.',['300 contributors','200 contributors'],[('Contribution revenue',[300,200]),('Financing gap',[0,100])],'Thousand yuan per year',330)
    f=frame('Retirement ages are changing gradually','General statutory ages by prior category; from 2025 over 15 years','NPC decision, September 2024; Library of Congress legal summary. Conditions and exceptions apply.')
    ax=f.add_axes([.31,.23,.60,.52],facecolor=BG);ys=[2,1,0]
    for y,a,b,c in zip(ys,[60,50,55],[63,55,58],COLORS):
        ax.plot([a,b],[y,y],lw=5,color=c);ax.scatter([a,b],[y,y],s=130,color=c,zorder=3);ax.text(a-.3,y+.18,str(a),ha='right',weight='bold');ax.text(b+.3,y+.18,str(b),ha='left',weight='bold')
    ax.set_yticks(ys,['Men: prior 60','Women: prior 50','Women: prior 55']);ax.set_xlim(47,66);ax.set_ylim(-.5,2.5);ax.set_xlabel('Statutory retirement age (years)');ax.xaxis.grid(True,color=GRID);[sp.set_visible(False) for sp in ax.spines.values()]
    save(f,'d3-retirement')
    f=frame('Demographic uncertainty grows over time','UN WPP 2024: conditional endpoints; lines are guides, not annual series','UN Population Division, WPP 2024 total-population variants, rounded to nearest million.')
    ax=f.add_axes([.18,.22,.73,.55],facecolor=BG);ax.set_xticks([0,1],['2050','2100']);ax.set_ylabel('Million people')
    for label,vals,c in zip(['Low','Medium','High'],[[1173,406],[1260,633],[1348,954]],COLORS):
        ax.plot([0,1],vals,marker='o',ms=10,lw=2.5,color=c,label=label);ax.text(-.04,vals[0],f'{vals[0]:,}',va='center',ha='right',color=c,weight='bold',fontsize=15);ax.text(1.04,vals[1],f'{vals[1]:,}',va='center',ha='left',color=c,weight='bold',fontsize=15)
    ax.set_xlim(-.24,1.24);ax.set_ylim(0,1500);ax.yaxis.grid(True,color=GRID);[sp.set_visible(False) for sp in ax.spines.values()];ax.legend(loc='upper center',bbox_to_anchor=(.5,-.12),ncol=3,frameon=False)
    save(f,'d4-variants')
    bars('d4-productivity','Output depends on labor and productivity','Fictional economy; same output units, simplified annual identity','PDV illustration: 100 × 10 = 1,000; 90 × 10 = 900; 90 × 12 = 1,080.',['100 workers × 10','90 workers × 10','90 workers × 12'],[1000,900,1080],'Annual output units',1250)
if __name__=='__main__':
    import sys
    for group in (sys.argv[1:] or ['transformation','manufacturing','financial','property_market','demographics']): globals()[group]()
