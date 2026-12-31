"""Original teaching graphics for China Governance casebooks. Python 3 + matplotlib.
Run from any directory. Each figure pairs with a specific reading; no source artwork copied.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['text.parse_math']=False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

OUT=Path(__file__).resolve().parents[2]/'shared-assets'
BG='#122633'; PANEL='#234052'; FG='#f1f6f7'; SUB='#bad1dc'; GRID='#405b68'
C=['#45ccb4','#78bdf7','#ffbf6e','#d5a0e5']
def page(title,subtitle,foot):
 f,ax=plt.subplots(figsize=(13.6,8),dpi=105,facecolor=BG)
 ax.set_facecolor(BG); f.subplots_adjust(left=.17,right=.94,bottom=.23,top=.72)
 f.text(.055,.93,title,fontsize=24,weight='bold',color=FG,va='center')
 f.text(.055,.855,subtitle,fontsize=13,color=SUB,va='center')
 f.text(.055,.06,foot,fontsize=11,color=SUB,va='center')
 return f,ax
def save(f,n):
 f.savefig(OUT/f'china-gov-{n}.png',facecolor=BG,dpi=105);plt.close(f)
def setup(ax):
 for s in ax.spines.values():s.set_visible(False)
 ax.tick_params(colors=FG,labelsize=13,length=0,pad=8)
 ax.grid(axis='y',color=GRID,alpha=.7);ax.set_axisbelow(True)
def bars(n,title,subtitle,labels,values,unit,foot,fmt=None,ylim=None):
 f,ax=page(title,subtitle,foot);setup(ax);x=np.arange(len(values))
 ax.bar(x,values,width=.56,color=[C[i%4] for i in range(len(values))]);ax.set_xticks(x,labels)
 ax.set_ylabel(unit,color=SUB,fontsize=14);ax.set_ylim(0,ylim or max(values)*1.24)
 for a,b in zip(x,values):ax.annotate(fmt(b) if fmt else f'{b:g}',(a,b),xytext=(0,7),textcoords='offset points',ha='center',fontsize=16,color=FG,weight='bold')
 save(f,n)
def paired(n,title,subtitle,labels,series,unit,foot,fmt=None,ylim=None):
 f,ax=page(title,subtitle,foot);setup(ax);x=np.arange(len(labels))
 w=.32
 for i,(label,values) in enumerate(series):
  xx=x+(i-(len(series)-1)/2)*w
  ax.bar(xx,values,width=w*.9,color=C[i],label=label)
  for a,b in zip(xx,values):ax.annotate(fmt(b) if fmt else f'{b:g}',(a,b),xytext=(0,7),textcoords='offset points',ha='center',fontsize=15,color=FG,weight='bold')
 ax.set_xticks(x,labels);ax.set_ylabel(unit,color=SUB,fontsize=14);ax.set_ylim(0,ylim or max(max(v) for _,v in series)*1.32)
 ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12)
 save(f,n)
def line(n,title,subtitle,labels,values,unit,foot,fmt=None,ylim=None):
 f,ax=page(title,subtitle,foot);setup(ax)
 x=np.arange(len(labels));ax.plot(x,values,marker='o',markersize=9,lw=3,color=C[0])
 for a,b in zip(x,values):ax.annotate(fmt(b) if fmt else f'{b:g}',(a,b),xytext=(0,11),textcoords='offset points',ha='center',fontsize=14,color=FG,weight='bold')
 ax.set_xticks(x,labels);ax.set_ylabel(unit,color=SUB,fontsize=14);ax.set_ylim(*(ylim or (0,max(values)*1.2)))
 save(f,n)
def box(ax,x,y,w,h,head,body,color):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.009,rounding_size=.02',fc=PANEL,ec=color,lw=2))
 ax.text(x+w*.5,y+h*.72,head,color=color,fontsize=15,weight='bold',ha='center',va='center',linespacing=1.18)
 ax.text(x+w*.5,y+h*.33,body,color=FG,fontsize=13,ha='center',va='center',linespacing=1.25)
def arrow(ax,x,y,x2,y2,color=SUB):
 ax.add_patch(FancyArrowPatch((x,y),(x2,y2),arrowstyle='-|>',color=color,mutation_scale=16,lw=1.7))
def flow(n,title,subtitle,steps,foot,arrows=True):
 f,ax=page(title,subtitle,foot);ax.axis('off');ax.set_position([.045,.2,.91,.55]);ax.set_xlim(0,1);ax.set_ylim(0,1)
 count=len(steps);w=.84/count
 for i,(h,b) in enumerate(steps):
  center=(i+.5)/count
  box(ax,center-w*.5,.22,w,.55,h,b,C[i%4])
  if i and arrows:arrow(ax,i/count-w*.06-.02,.50,i/count+w*.06+.02,.50)
 save(f,n)
def two_columns(n,title,subtitle,columns,foot):
 f,ax=page(title,subtitle,foot);ax.axis('off');ax.set_position([.075,.16,.85,.6]);ax.set_xlim(0,1);ax.set_ylim(0,1)
 for i, (heading, steps) in enumerate(columns):
  x=.04+i*.53; w=.4;ax.text(x+w/2,1,heading,color=C[i],ha='center',va='center',fontsize=17,weight='bold')
  for j,(h,b) in enumerate(steps):
   y=.55-j*.44;box(ax,x,y,w,.30,h,b,C[i])
   if j:arrow(ax,x+w*.5,y+.44-.012,x+w*.5,y+.31)
 ax.annotate('Party leadership\nshapes state action',xy=(.57,.49),xytext=(.49,.49),color=SUB,ha='center',va='center',fontsize=10)
 save(f,n)

two_columns('structure','The Party and the state are not the same','Simplified institutional relationships, not a complete organization chart.',
 [('PARTY',[('National Congress','Elects Central Committee'),('Senior leadership','Politburo, Standing Committee,\ngeneral secretary')]),('STATE',[('National People’s Congress','National legislature'),('State Council','Central government\nadministration')])],
 'Sources: PRC Constitution (2018); CPC Constitution (2022); CRS political system overview.')
bars('npc','Representation in the national legislature','Composition of the 14th NPC at its first session, March 2023.',
 ['Women','Men'],[26.54,73.46],'percent of deputies','Source: National People’s Congress, 2023 Issue 1, p. 45; total 2,977 deputies.',fmt=lambda x:f'{x:.2f}%',ylim=100)
paired('budget','Local administrations execute most spending','China general public budget, 2023, central and local spending boundaries.',
 ['Own-level revenue','Own-level expenditure'],[('Central',[9.9566,3.8219]),('Local',[11.7218,23.6355])],
 'trillion yuan','Source: Ministry of Finance, February 2024. Transfers not double-counted.',fmt=lambda x:f'{x:.2f}',ylim=30)
bars('transfer','A transfer changes the local funding gap','Fictional one-year county budget: expenditure commitment is 100.',
 ['Own revenue','Transfer','Financing gap'],[60,30,10],'units of currency','Illustrative model. Excludes special funds, capital financing and timing.')
flow('plan','A plan is the start of implementation','Conceptual sequence, not the exact formal route for every policy.',
 [('DIRECTION','National objectives'),('INSTRUMENTS','Budget, rules,\nand funding'),('EXECUTION','Local agencies\nand enterprises'),('RESULTS','Observed outcomes\nand feedback')],
 'PDV conceptual model • Feedback may inform the next planning cycle.')
line('rd','Compounding a spending objective','Fictional R&D expenditure starts at 100 and grows 7% each year.',
 [str(x) for x in range(6)],[100*1.07**x for x in range(6)],'index (starting year = 100)','Illustrative arithmetic, not measured Chinese spending.',fmt=lambda x:f'{x:.1f}',ylim=(85,160))
flow('supervision','Institutions with distinct responsibilities','These functions can interact; no single sequence describes every case.',
 [('PARTY','Member conduct\nand discipline'),('SUPERVISION','Public-power\nmisconduct inquiries'),('PROCURATORATES','Prosecution and\nlegal supervision'),('COURTS','Judicial\nadjudication')],
 'Source: PRC Constitution (2018 amendments); conceptual comparison, not case-routing instructions.',arrows=False)
bars('audit','Why denominators change interpretation','Fictional reviews: 50 findings / 1,000 and 70 findings / 2,000.',
 ['First review','Second review'],[5,3.5],'percent of reviewed cases','Illustrative ratios; findings do not establish an underlying population incidence.',fmt=lambda x:f'{x:g}%',ylim=7)
flow('ownership','Ownership is not the only source of control','Three questions that a company’s commercial status cannot settle.',
 [('EQUITY','Who receives\nresidual income?'),('GOVERNANCE','Who votes or\nappoints directors?'),('POLICY','Who can shape\nfinancing and rules?')],
 'PDV conceptual comparison; the dimensions may overlap.',arrows=False)
f,ax=page('How a dividend flows through ownership','Fictional company distributes 20 units to investors.','Illustrative only; assumes identical economic rights per share.')
ax.axis('off');ax.set_position([.06,.16,.88,.6]);ax.set_xlim(0,1);ax.set_ylim(0,1)
box(ax,.33,.61,.34,.30,'Operating company','20-unit dividend',C[0])
box(ax,.03,.10,.40,.30,'State holding company','60% of shares\n12 units',C[1]);box(ax,.57,.10,.40,.30,'Other investors','40% of shares\n8 units',C[2])
arrow(ax,.42,.60,.25,.41);arrow(ax,.58,.60,.75,.41);save(f,'ownership-chain')
bars('state-investment','Investment by central state enterprises','Centrally administered SOEs, reporting year 2023.',
 ['Total fixed-asset\ninvestment','Included: strategic\nemerging industries'],[5.09,2.18],'trillion yuan','Source: SCIO, 25 Jan 2024. Strategic investment is part of total, not additional.',fmt=lambda x:f'{x:.2f}',ylim=7)
f,ax=page('Commercial return and social benefits can differ','Two fictional projects, each with an initial cost of 100 units.','Illustrative model; excludes financing, time value, maintenance and uncertainty.')
setup(ax);ax.bar([0,1],[12,8],width=.52,color=C[0],label='Commercial annual surplus');ax.bar([0,1],[0,7],bottom=[12,8],width=.52,color=C[2],label='Estimated external benefits')
ax.set_xticks([0,1],['Project A','Project B']);ax.set_ylabel('units per year',color=SUB,fontsize=14);ax.set_ylim(0,21)
for i,(a,b) in enumerate([(12,0),(8,7)]):
 ax.text(i,a/2,f'{a}',ha='center',va='center',fontsize=17,color=BG,weight='bold')
 if b:ax.text(i,a+b/2,f'+{b}',ha='center',va='center',fontsize=17,color=BG,weight='bold')
ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12);save(f,'mandate')
bars('credit','Access to credit changes investment economics','Fictional firms borrow 10 million yuan for one year.',
 ['4% simple interest','7% simple interest'],[400,700],'thousand yuan annual interest','Illustrative interest rates, not measured Chinese loan offers.',fmt=lambda x:f'{x:g}',ylim=900)
bars('unicom','A major mixed-ownership reform','2017 shareholding, China United Network Communications Limited.',
 ['Parent group','Strategic investors','Other public\nshareholders'],[37.7,36.2,26.1],'percent of equity','Source: China Unicom (Hong Kong) 2017 annual report, ownership chart; 31 Dec 2017.',fmt=lambda x:f'{x:.1f}%',ylim=60)
flow('subsidy-channels','Support can enter through several channels','Conceptual comparison of instruments; costs depend on actual terms.',
 [('CASH & TAX','Explicit grants or\ntax concessions'),('FINANCE','Cost of credit\nor equity'),('INPUTS','Preferential pricing\nof goods or energy')],
 'Source: OECD Government Support in Industrial Sectors, 2023; PDV diagram.',arrows=False)
f,ax=page('Electricity cost can alter an aluminium bid','Hypothetical 14 MWh per tonne; other costs fixed at $1,300/t.','Illustrative model, not the energy prices or costs of a named producer.')
setup(ax);ax.bar([0,1],[1300,1300],width=.55,color=C[1],label='Other costs');ax.bar([0,1],[840,630],bottom=[1300,1300],width=.55,color=C[2],label='Electricity')
ax.set_xticks([0,1],['$60/MWh','$45/MWh']);ax.set_ylabel('dollars per tonne',color=SUB,fontsize=14);ax.set_ylim(0,2800)
for i,(a,b) in enumerate([(1300,840),(1300,630)]):
 for pos,num in [(a/2,a),(a+b/2,b)]:ax.text(i,pos,f'${num:,}',ha='center',va='center',fontsize=16,color=BG,weight='bold')
 ax.text(i,a+b+75,f'${a+b:,}',ha='center',va='bottom',fontsize=16,color=FG,weight='bold')
ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12);save(f,'smelter')
flow('bri-chain','Transport changes the cost of doing business','A project’s value depends on how the whole transport system works.',
 [('SERVICE','Reliable transport\nand shorter trips'),('INVENTORY','Less stock tied up\nin transit'),('COMMERCE','Faster orders and\nmarket access')],'PDV conceptual mechanism. Complementary logistics, institutions and demand matter.')
f,ax=page('Potential trade gains are not measured outcomes','World Bank 2019 BRI modeling, conditional on full implementation.','Source: World Bank, Belt and Road Economics (2019); modeled trade increase ranges.')
for s in ax.spines.values():s.set_visible(False)
ax.tick_params(colors=FG,labelsize=13,length=0,pad=8);ax.grid(axis='x',color=GRID);ax.set_axisbelow(True);ax.set_xlim(0,11);ax.set_ylim(-.7,1.7)
for i,(lo,hi) in enumerate([(1.7,6.2),(2.8,9.7)]):
 ax.hlines(i,lo,hi,color=C[i],lw=15);ax.plot([lo,hi],[i,i],'o',color=C[i],markersize=10)
 ax.text(lo,i+.25,f'{lo:.1f}%',ha='center',color=FG,fontsize=16,weight='bold');ax.text(hi,i+.25,f'{hi:.1f}%',ha='center',color=FG,fontsize=16,weight='bold')
ax.set_yticks([0,1],['Global trade','Corridor economies']);ax.set_xlabel('percent increase in trade',color=SUB,fontsize=14);save(f,'bri-trade')
f,ax=page('Cash generation may fall short of debt service','Hypothetical $100m loan at 5%, equal principal payments over ten years.','Illustrative model. First repayment year only; ignores fees and other funding.')
setup(ax);ax.bar([0],[12],.55,color=C[0]);ax.bar([1],[10],.55,color=C[1],label='Principal');ax.bar([1],[5],.55,bottom=[10],color=C[2],label='Interest')
ax.set_xticks([0,1],['Available cash','Debt service']);ax.set_ylabel('million US dollars',color=SUB,fontsize=14);ax.set_ylim(0,20)
ax.text(0,6,'12',ha='center',color=BG,fontsize=17,weight='bold');ax.text(1,5,'10',ha='center',color=BG,fontsize=17,weight='bold');ax.text(1,12.5,'5',ha='center',color=BG,fontsize=17,weight='bold');ax.text(1,15.6,'15 total',ha='center',color=FG,fontsize=16,weight='bold');ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12);save(f,'debt-service')
flow('restructure','Debt treatment is a coordination problem','Restructuring requires more than reducing a headline debt number.',
 [('CAPACITY','Evaluate resources\nand payment burden'),('COORDINATION','Negotiate comparable\ntreatment of claims'),('TERMS','Revise timing, interest\nor principal')],'PDV simplified framework; each restructuring depends on specific terms and creditors.')
bars('africa-sectors','Energy and transport dominated historic lending','Selected loan commitment sectors, Africa, 2000–2023.',
 ['Energy','Transport','Information &\ncommunication','Financial'],[62.72,52.65,15.67,11.98],'billion US dollars','Source: Boston University GDP Center, August 2024; commitments, not outstanding debt.',fmt=lambda x:f'{x:.2f}',ylim=78)
bars('africa-finance','The mix of lending changed substantially in 2023','Financial sector share of Chinese loan commitments in Africa.',
 ['2000–2022','2023'],[5.29,56.2],'percent of commitments','Source: Boston University GDP Center, August 2024; 2023 alone had only 13 commitments.',fmt=lambda x:f'{x:g}%',ylim=70)
bars('latam-products','Five products dominate regional exports to China','Latin America and the Caribbean, 2020–2022; export value.',
 ['Soybeans, copper ore, iron ore,\noil and copper cathodes','All other products'],[67,33],'percent of export value','Source: ECLAC, International Trade Outlook 2023. Approximate reported share.',fmt=lambda x:f'{x:g}%',ylim=85)
bars('soy','China purchased most Brazilian soybean exports','Brazil soybean export volumes, 2023.',
 ['China','All other destinations'],[74.5,27.4],'million metric tonnes','Source: USDA Brazil Soybean Transportation Guide 2023; total 101.9m tonnes.',fmt=lambda x:f'{x:.1f}',ylim=93)
f,ax=page('A persistent goods-trade imbalance','US merchandise trade with China, 2017–2022; nominal US dollars.','Source: US BIS, 2022 Statistical Analysis of U.S. Trade with China (2023), p. 2.')
setup(ax);years=list(range(2017,2023));ax.plot(years,[130.0,120.3,106.5,124.5,151.4,153.8],'-o',color=C[0],linewidth=3,label='US exports to China');ax.plot(years,[505.2,538.5,449.1,432.7,504.9,536.8],'-o',color=C[1],linewidth=3,label='US imports from China')
ax.set_xticks(years,[str(x) for x in years]);ax.set_ylabel('billion US dollars',color=SUB,fontsize=14);ax.set_ylim(0,700);ax.legend(loc='upper center',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12)
for x,y in [(2017,130.0),(2017,505.2),(2022,153.8),(2022,536.8)]:ax.annotate(f'{y:.1f}',(x,y),xytext=(0,10),textcoords='offset points',ha='center',fontsize=15,color=FG,weight='bold')
save(f,'us-goods')
f,ax=page('Gross imports do not identify where value was created','A fictional device with a $250 customs value and Chinese origin.','Illustrative allocation. Excludes retail distribution and taxes; assumes complete attribution.')
ax.axis('off');ax.set_position([.075,.19,.85,.55]);ax.set_xlim(0,250);ax.set_ylim(0,1)
left=0
for i,(value,label) in enumerate([(100,'US design'),(100,'Other Asian inputs'),(50,'China\nassembly')]):
 ax.barh(.48,value,left=left,height=.40,color=C[i]);ax.text(left+value/2,.49,f'{label}\n${value}',color=BG,ha='center',va='center',fontsize=16,weight='bold');left+=value
ax.text(125,.83,'Total customs value: $250',color=FG,ha='center',fontsize=20,weight='bold');save(f,'value-added')
paired('local-exposure','The same shock can affect regions very differently','Fictional localities, each beginning with 1,000 manufacturing jobs.',
 ['Locality A','Locality B'],[('Jobs in exposed industries',[600,100]),('Jobs lost under 20% shock',[120,20])],
 'manufacturing jobs','Illustrative only; assumes no indirect effects and unchanged other employment.',ylim=810)
bars('shock','Import competition explains part of the decline','Estimated share of US manufacturing employment decline, 1990–2007.',
 ['Chinese import competition','Other forces or\nunexplained change'],[25,75],'approximate percent of decline','Source: Autor, Dorn & Hanson, NBER WP 18054 (2012); conservative estimate, not an exact allocation.',fmt=lambda x:f'≈{x:g}%',ylim=100)
f,ax=page('The statutory rate is not the total economic burden','Fictional 25% duty; supplier price may change in response.','Illustrative arithmetic. Excludes other taxes, fees, margins and downstream price changes.')
setup(ax);ax.bar(range(3),[100,100,96],.55,color=C[1],label='Exporter price');ax.bar(range(3),[0,25,24],.55,bottom=[100,100,96],color=C[2],label='Duty')
ax.set_xticks(range(3),['No tariff','Price unchanged','Exporter discounts']);ax.set_ylabel('US dollars per item',color=SUB,fontsize=14);ax.set_ylim(0,175);ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12)
for i,(base,duty) in enumerate([(100,0),(100,25),(96,24)]):
 ax.text(i,base/2,f'${base}',ha='center',color=BG,fontsize=16,weight='bold')
 if duty:ax.text(i,base+duty/2-2,f'${duty}',ha='center',color=BG,fontsize=16,weight='bold')
 ax.text(i,base+duty+5,f'${base+duty}',ha='center',color=FG,fontsize=16,weight='bold')
save(f,'tariff')
f,ax=page('Tariff effects differ across measured outcomes','USITC estimates, directly affected Section 301 products, 2018–2021.','Source: USITC Economic Impact of Section 232 and 301 Tariffs (2023); not economy-wide welfare.')
for s in ax.spines.values():s.set_visible(False)
ax.set_position([.27,.22,.66,.50]);ax.grid(axis='x',color=GRID);ax.set_axisbelow(True);ax.tick_params(colors=FG,labelsize=13,length=0,pad=8)
labels=['Imports from China','US production value','US producer prices'];vals=[-13,.4,.2]
ax.barh(range(3),vals,color=[C[2],C[0],C[0]],height=.5);ax.axvline(0,color=SUB,lw=1);ax.set_yticks(range(3),labels);ax.invert_yaxis();ax.set_xlim(-16,3);ax.set_xlabel('estimated percent change',color=SUB,fontsize=14)
for i,v in enumerate(vals):ax.text(v+(.15 if v>0 else -.25),i,f'{v:+g}%',ha='left' if v>0 else 'right',va='center',fontsize=16,weight='bold',color=FG)
save(f,'usitc')
flow('policy-tools','Economic policy changes different decisions','Four mechanisms that influence cross-border industry relationships.',
 [('TARIFF','Raises covered\nimport cost'),('EXPORT\nCONTROL','Regulates covered\ntransactions'),('SCREENING','Reviews covered\ninvestments'),('SUPPORT','Changes incentives\nto invest')],'PDV conceptual comparison. Not a description of current legal requirements.',arrows=False)
f,ax=page('Redundancy can raise annual sourcing costs','Fictional 100,000 units a year at $100 variable cost per unit.','Illustrative annual cost. Excludes interruption losses, capacity and supplier correlations.')
setup(ax);ax.bar([0,1],[10,10],.55,color=C[1],label='Variable purchases');ax.bar([0,1],[2,4],.55,bottom=[10,10],color=C[2],label='Fixed costs')
ax.set_xticks([0,1],['One supplier','Two suppliers']);ax.set_ylabel('million US dollars',color=SUB,fontsize=14);ax.set_ylim(0,19);ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12)
for i,fc in enumerate([2,4]):
 ax.text(i,5,'10',ha='center',color=BG,fontsize=17,weight='bold');ax.text(i,10+fc/2-.2,f'{fc}',ha='center',color=BG,fontsize=17,weight='bold');ax.text(i,10+fc+.5,f'{10+fc}',ha='center',color=FG,fontsize=17,weight='bold')
save(f,'diversification')
bars('japan-trade','Japan and China are major trading partners','Japan–China merchandise trade excluding Hong Kong, 2023.',
 ['Japan’s exports to China','Japan’s imports from China'],[17.8,24.4],'trillion Japanese yen','Source: Japan Foreign Trade Council, Foreign Trade 2024; rounded nominal trade values.',fmt=lambda x:f'{x:.1f}',ylim=31)
paired('korea-trade','Trade expanded after diplomatic normalization','South Korea’s merchandise trade with China, two historical endpoints.',
 ['1994','2023'],[('Korean exports',[6.2,124.8]),('Korean imports',[5.5,142.9])],
 'billion US dollars','Sources: KIEP historical trade analysis; Swiss Economic Report 2024 corroborates 2023 figures.',fmt=lambda x:f'{x:.1f}',ylim=195)
flow('rcep','One framework can connect many producers','Illustrative production stages in a regional trading agreement.',
 [('PARTS','Components from\nseveral economies'),('PROCESSING','Regional assembly\nand transformation'),('MARKETS','Commerce governed\nby agreed rules')],'Source: RCEP overview (New Zealand MFAT). Conceptual network; not a shipment route.')
bars('asean-trade','ASEAN–China goods trade more than doubled','Total goods trade, exports plus imports, 2013 and 2022.',
 ['2013','2022'],[351.58,722.10],'billion US dollars','Source: ASEAN Statistical Yearbook 2023, goods trade by trading partner (historical membership).',fmt=lambda x:f'{x:.2f}',ylim=900)
bars('india-trade','India’s imports from China exceeded exports','India fiscal year 2023–24, provisional merchandise trade.',
 ['Indian exports to China','Indian imports from China'],[16.67,101.75],'billion US dollars','Source: India Department of Commerce, Annual Report 2024–25, provisional values.',fmt=lambda x:f'{x:.2f}',ylim=125)
f,ax=page('Domestic sourcing can change upstream value','Hypothetical $100 final product; assembly value added stays unchanged.','Illustrative model. Equal prices and quality assumed; substitute inputs assumed entirely domestic.')
setup(ax);ax.bar([0,1],[60,40],.55,color=C[1],label='Imported intermediates');ax.bar([0,1],[15,35],.55,bottom=[60,40],color=C[2],label='Domestic intermediates');ax.bar([0,1],[25,25],.55,bottom=[75,75],color=C[0],label='Direct value added')
ax.set_xticks([0,1],['Initial sourcing','Local substitution']);ax.set_ylabel('dollars per item',color=SUB,fontsize=14);ax.set_ylim(0,145);ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12)
for i,(a,b,c) in enumerate([(60,15,25),(40,35,25)]):
 for y,v in [(a/2,a),(a+b/2,b),(a+b+c/2,c)]:ax.text(i,y-1,f'{v}',ha='center',color=BG,fontsize=16,weight='bold')
save(f,'india-inputs')
f,ax=page('Lower sales prices reduce contribution per unit','Fictional energy producer; continuing operating cost remains $40 per unit.','Illustrative only. Excludes finance, taxes, other fixed costs, and recovery of past investment.')
setup(ax);ax.bar([0,1],[40,40],.55,color=C[1],label='Operating cost');ax.bar([0,1],[30,10],.55,bottom=[40,40],color=C[0],label='Contribution above cost')
ax.set_xticks([0,1],['$70 selling price','$50 selling price']);ax.set_ylabel('US dollars per unit',color=SUB,fontsize=14);ax.set_ylim(0,98);ax.legend(loc='upper left',facecolor=BG,labelcolor=FG,edgecolor=GRID,fontsize=12)
for i,margin in enumerate([30,10]):
 ax.text(i,20,'$40',ha='center',color=BG,fontsize=16,weight='bold');ax.text(i,40+margin/2-1,f'${margin}',ha='center',color=BG,fontsize=16,weight='bold')
save(f,'energy-margin')
bars('russian-oil','Russia became China’s largest crude-oil source','Reported share of China’s crude-oil imports, 2023.',
 ['Russia','All other sources'],[19,81],'percent of crude imports','Source: US EIA, 16 Apr 2024; imports, not total domestic consumption.',fmt=lambda x:f'≈{x:g}%',ylim=100)
