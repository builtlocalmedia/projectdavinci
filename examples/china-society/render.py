"""Original PDV figures for maritime, consumer and modern history courses."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'shared-assets'
BG='#112435';FG='#eef5f8';MUT='#b8cbd5';GRID='#345062';COL=['#56d1c0','#78baf4','#ffd080','#e1a2be']
plt.rcParams.update({'font.family':'DejaVu Sans','text.parse_math':False,'text.color':FG})
def frame(title,subtitle,foot):
 f=plt.figure(figsize=(12,7.8),dpi=115,facecolor=BG)
 f.text(.055,.93,title,color=FG,fontsize=26,weight='bold',va='center')
 f.text(.055,.86,subtitle,color=MUT,fontsize=15,va='center')
 f.text(.055,.055,foot,color=MUT,fontsize=11)
 return f
def save(f,n):
 f.savefig(OUT/f'china-soc-{n}.png',facecolor=BG,dpi=115);plt.close(f)
def axes(f,rect=[.32,.19,.58,.57]):
 ax=f.add_axes(rect,facecolor=BG);ax.grid(axis='x',color=GRID,alpha=.8);ax.set_axisbelow(True)
 for s in ax.spines.values():s.set_visible(False)
 ax.tick_params(colors=FG,labelsize=14,length=0,pad=8);return ax
def bars(n,t,sub,foot,labels,values,unit,limit=None,colors=None):
 f=frame(t,sub,foot);ax=axes(f);v=np.array(values);y=np.arange(len(v));ax.barh(y,v,color=colors or [COL[i%4] for i in y],height=.5)
 ax.set_yticks(y,labels);ax.invert_yaxis();limit=limit or max(v)*1.25;ax.set_xlim(0,limit);ax.set_xlabel(unit,color=MUT,fontsize=14,labelpad=12)
 for i,b in enumerate(v):ax.text(b+limit*.016,i,f'{b:,.3f}'.rstrip('0').rstrip('.'),va='center',fontsize=17,fontweight='bold')
 save(f,n)
def paired(n,t,sub,foot,labels,a,b,unit,legend):
 f=frame(t,sub,foot);ax=axes(f,[.14,.19,.78,.57]);ax.grid(axis='x',visible=False);ax.grid(axis='y',color=GRID)
 x=np.arange(len(labels));w=.33;ax.bar(x-w/2,a,w,label=legend[0],color=COL[0]);ax.bar(x+w/2,b,w,label=legend[1],color=COL[1]);ax.set_xticks(x,labels);ax.set_ylabel(unit,color=MUT,fontsize=14);ax.set_ylim(0,max(a+b)*1.30)
 for j,series in enumerate([a,b]):
  for i,v in enumerate(series):ax.text(i+(j-.5)*w,v+max(a+b)*.025,f'{v:g}',ha='center',fontsize=15,weight='bold')
 ax.legend(facecolor=BG,edgecolor=BG,labelcolor=FG,loc='upper left',fontsize=12);save(f,n)
def boxes(n,t,sub,foot,items,remark='',loop=False,arrows=True):
 f=frame(t,sub,foot);ax=f.add_axes([.05,.20,.90,.56]);ax.axis('off')
 N=len(items);cols=3 if N>4 else N;rows=(N+cols-1)//cols
 for i,(h,b) in enumerate(items):
  row=i//cols;col=i%cols
  w=.85/cols;hgt=.66 if rows==1 else .32;x=(col+.5)/cols-w/2;y=.23 if rows==1 else .60-row*.49
  ax.add_patch(FancyBboxPatch((x,y),w,hgt,boxstyle='round,pad=.01,rounding_size=.025',fc='#1b3a4b',ec=COL[i%4],lw=2,transform=ax.transAxes))
  ax.text(x+w/2,y+hgt*.77,h,color=COL[i%4],ha='center',va='center',fontsize=17,weight='bold',transform=ax.transAxes)
  ax.text(x+w/2,y+hgt*.38,b,ha='center',va='center',fontsize=14,linespacing=1.15,transform=ax.transAxes)
  if arrows and col<cols-1 and i+1<N:ax.add_patch(FancyArrowPatch((x+w+.012,y+hgt/2),(x+1/cols-.012,y+hgt/2),arrowstyle='-|>',mutation_scale=15,color=MUT,lw=1.5,transform=ax.transAxes))
  if arrows and i==cols-1 and N>cols:
   ax.plot([x+w/2,x+w/2,.5/cols],[y-.02,.52,.52],color=MUT,lw=1.3,transform=ax.transAxes)
   ax.add_patch(FancyArrowPatch((.5/cols,.52),(.5/cols,.45),arrowstyle='-|>',mutation_scale=15,color=MUT,transform=ax.transAxes))
 if loop and rows==1:
  y=.23;ax.plot([.5/cols, .5/cols+(cols-1)/cols, .5/cols+(cols-1)/cols],[.08,.08,y-.02],color=MUT,lw=1.4,transform=ax.transAxes);ax.add_patch(FancyArrowPatch((.5/cols,.08),(.5/cols,y-.02),arrowstyle='-|>',mutation_scale=15,color=MUT,transform=ax.transAxes))
 f.text(.055,.13,remark,color=FG,fontsize=13);save(f,n)
def stacked(n,t,sub,foot,labels,series,leg,unit):
 f=frame(t,sub,foot);ax=axes(f,[.14,.19,.78,.57]);ax.grid(axis='x',visible=False);ax.grid(axis='y',color=GRID);x=np.arange(len(labels));bottom=np.zeros(len(x))
 for i,a in enumerate(series):
  ax.bar(x,a,bottom=bottom,color=COL[i],label=leg[i],width=.53)
  for j,val in enumerate(a):ax.text(j,bottom[j]+val/2,f'{val:g}',ha='center',va='center',fontsize=15,color=BG,weight='bold')
  bottom+=np.array(a)
 ax.set_xticks(x,labels);ax.set_ylabel(unit,color=MUT,fontsize=14);ax.set_ylim(0,max(bottom)*1.3)
 ax.legend(loc='upper left',facecolor=BG,edgecolor=BG,labelcolor=FG,fontsize=12,ncol=2);save(f,n)
def timelines(n,t,sub,foot,events,remark):
 boxes(n,t,sub,foot,events,remark)
boxes('maritime-port-chain','A port connects commercial systems','Conceptual intermodal flow • not a route map','Original teaching diagram; generalized cargo movement.', [('Factory','Manufacture\n& pack'),('Inland','Truck or rail\nconnection'),('Terminal','Transfer and\nhandling'),('Vessel','International\ncarriage'),('Buyer','Receive and\nuse cargo')],'Regular demand supports transport frequency.')
bars('maritime-port-throughput','China: port cargo handled','Historical 2024 national totals; foreign trade is a subset.','Source: NBS 2024 Statistical Communiqué, transport.', ['Total port cargo','Foreign-trade\nport cargo'],[17.6,5.4],'billion tonnes',21)
boxes('maritime-yard-chain','Shipbuilding requires coordination','Conceptual manufacturing sequence; different vessel types differ.','Original teaching visualization.', [('Design','Specification\nand approvals'),('Suppliers','Components &\nmaterials'),('Assembly','Outfitting &\nintegration'),('Acceptance','Tests and\ncommissioning')],'Contractual completion is not a shipping service.')
bars('maritime-yard-shares','World shipbuilding output','2024, measured in gross tonnage; not revenue or vessel count.','Source: UNCTAD Review of Maritime Transport 2025, table II.1.', ['China','Republic of Korea','Japan','Other producers'],[54.57,28.02,12.56,4.85],'percent of world GT',65)
paired('maritime-terminal-revenue','COSCO SHIPPING Ports: financial results','Historical consolidated amounts; port operator, not the whole group.','Source: COSCO SHIPPING Ports historical financial highlights.', ['2023','2024'],[1.454,1.503],[.275,.267],'USD billions',['Revenue','Operating profit'])
paired('maritime-terminal-model','Terminal operating leverage','Hypothetical revenue and simple contribution after specified costs.','Fixed $30m; $70 revenue and $30 variable cost per unit.', ['1m units','800k units'],[70,56],[10,2],'USD millions',['Revenue','Contribution'])
bars('maritime-crude','China: daily average crude oil flows','Imports and domestic production, not total petroleum consumption.','Source: EIA February 2025 crude oil analysis.', ['2023 imports','2024 imports','2024 domestic\nproduction'],[11.3,11.1,4.3],'million barrels/day',14)
stacked('maritime-crude-margin','Transport expense changes contribution','Hypothetical $92 proceeds per barrel; no actual refinery prices.','PDV model; excludes other costs and complexities.', ['Original','Higher freight'],[[70,70],[4,7],[10,10],[8,5]],['Feedstock','Transport','Conversion','Contribution'],'USD / barrel')
stacked('consumer-gdp-model','Consumption can grow at the same share','Fictional national expenditure identity; not Chinese observations.','Household consumption / GDP = 40% in each scenario.', ['GDP = 100','GDP = 150'],[[40,60],[15,22.5],[40,60],[5,7.5]],['Households','Government','Investment','Net exports'],'monetary units')
bars('consumer-gdp-share','Two definitions of consumption','China • World Bank 2024 figures; measures overlap.','Source: WDI NE.CON.PRVT.ZS and NE.CON.TOTL.ZS.', ['Households + NPISH','All final\nconsumption'],[40,56.7],'percent of GDP',70)
bars('consumer-income','The distribution of buying power','NBS 2024 per capita disposable income, nominal yuan.','Source: NBS 2024 Statistical Communiqué; urban/rural by residence.', ['National mean','National median','Urban mean','Rural mean'],[41314,34707,54188,23119],'yuan per person / year',66000)
stacked('consumer-marginal','Same income receipt, different spending','Fictional household responses to a one-time 1,000-yuan payment.','Marginal propensity to consume: additional spending / additional income.', ['Household A','Household B'],[[800,300],[200,700]],['Spent','Saved'],'yuan')
bars('consumer-payments','Digital account use in China','2021 Findex survey; groups overlap, not transaction shares.','Source: World Bank Global Findex 2021, ages 15 and above.', ['Own an account','Digital merchant\npayment','Digital online\nmerchant payment'],[89,82,71],'percent of adults',100)
bars('consumer-online','Online physical goods are a subset','NBS Chinese retail sales measures, historical 2024.','Source: NBS 2024 communiqué, domestic trade.', ['Consumer goods\nretail total','Online physical\ngoods'],[48.3345,12.7878],'trillion yuan',60)
paired('consumer-jd','JD.com: revenue composition','Reported consolidated fiscal years through December 31.','Source: JD.com fiscal 2024 annual Form 20-F.', ['2023','2024'],[871.2,928],[213.4,230.8],'billion yuan',['Net product','Net service'])
boxes('consumer-policy','One subsidy, several causal effects','Fictional 600-yuan trade-in benefit on a 3,000-yuan appliance.','Original model; not measured consumer behavior.', [('Buyer A','Same purchase\nthis year'),('Buyer B','Next year’s\npurchase moved'),('Buyer C','Purchase otherwise\nnot made')],'Only the last example creates an additional purchase over the full horizon.',arrows=False)
timelines('history-qing-timeline','The late empire in context','Selected institutional milestones; chronology not to scale.','Sources: Columbia timeline; US Department of State historians.', [('1644','Qing rule\nbegins'),('1842','Treaty of\nNanjing'),('1844','Treaty of\nWangxia'),('1911–12','Republic and\nabdication')],'Treaty changes and regime change were different events.')
boxes('history-qing-mechanism','A machine cannot modernize a state','Conceptual complementary-capability mechanism.','Original teaching model; no historical quantitative claim.', [('Equipment','Acquire tools\nand designs'),('Skills','Train operators\nand technicians'),('Finance','Fund operations\nand upkeep'),('Institutions','Coordinate work\nand rules')],'Productive capability depends on more than equipment.')
bars('history-republic-fees','Fragmentation can raise trading costs','Fictional 100-unit shipment before transport.','Model of additive fees; not historical Chinese tariffs.', ['Single 5-unit fee','Three 5-unit fees'],[105,115],'monetary units',135)
timelines('history-republic-timeline','A contested republic','Selected milestones, not to scale.','Sources: Columbia Asia for Educators; Office of the Historian; ANU.', [('1912','Republic'),('1919','May Fourth\nMovement'),('1921','CCP founded'),('1928','Nationalist\nconsolidation'),('1937–45','War with\nJapan'),('1949','PRC founded')],'Regime changes, social movements and international war are distinct.')
bars('history-mao-reporting','Information and resource accounting','Fictional local resource allocation, not historical grain data.','True output 100; reported 130; modeled allocation 65; local need 65.', ['True output','Reported output','Local requirement','Actual remainder'],[100,130,65,35],'quantity units',150)
timelines('history-mao-timeline','The Mao era','Selected period markers; not time-scaled.','Sources: LOC country study; Cambridge historian; UK National Archives.', [('1949','PRC founded'),('1953','First Five-Year\nPlan'),('1958','Great Leap\nForward begins'),('1966–76','Cultural\nRevolution')],'Political campaigns and industrial programs had distinct consequences.')
boxes('history-reform-mechanism','Experimentation can alter policy','Conceptual policy learning; political continuity is a separate dimension.','Original synthesis; not a claim of universal reform success.', [('Experiment','Selected new\narrangements'),('Observe','Assess actual\nresults'),('Adapt','Revise rules\nand incentives'),('Extend','Apply elsewhere\nif suitable')],'Different locations can produce different results.',loop=True)
timelines('history-reform-timeline','Reforms and international integration','Selected milestones; not time-scaled.','Sources: Columbia timeline; US State Department; HRW; HK DOJ; WTO.', [('1978','Reform era\nbegins'),('1979','US–PRC\ndiplomatic ties'),('1989','Protest\nrepression'),('1997','Hong Kong\nhandover'),('2001','WTO accession')],'Political rights, governance and trade participation are distinct.')
