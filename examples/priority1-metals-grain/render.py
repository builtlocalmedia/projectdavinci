"""Original teaching illustrations for metals and grain-market modernization.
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
    f.savefig(OUT/f'p1-merchant-{name}.png',dpi=120,facecolor=BG)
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
flow('lme-delivery','A benchmark is not a truckload','Where a futures contract meets physical commerce',[('Exchange trade','Standard Grade A copper, specified prompt date'),('Central clearing','Performance backed by margin and clearing rules'),('Warehouse warrant','Claim to eligible metal in an approved warehouse'),('Local delivery','Freight, insurance, handling and regional premium')])
bars('lme-basis','The remaining cost after a hedge','Fictional 25-tonne purchase',['LME price','Hedged net'],[9000,9350],'USD per tonne',lambda x:f'${x:,.0f}')
flow('copper-route','The ore is not the metal','Illustrative sulfide route; oxide leaching is a different route',[('Mine and mill','Crush and grind ore; liberate copper minerals'),('Flotation','Concentrate valuable sulfide minerals'),('Smelting and converting','Separate iron-rich slag; produce blister copper'),('Electrorefining','Produce high-purity cathodes')])
bars('copper-yield','Recovery matters even at the same grade','1,000 tonnes of ore at 0.8% contained copper',['Contained','90% recovered','75% recovered'],[8,7.2,6],'Tonnes of copper',lambda x:f'{x:g}')
flow('gold-regimes','A change in the monetary system','Historical milestones, not a price forecast',[('1944 · Bretton Woods','Major currencies linked to the dollar'),('1958 · operational system','Official foreign dollar balances tied to gold'),('1971 · gold window closes','US suspends official dollar-to-gold convertibility'),('Afterward','Gold trades without that monetary price guarantee')],foot='Source: Federal Reserve History · Bretton Woods and August 1971')
bars('gold-carry','Gold pays no contractual coupon','Fictional $10,000 holding; one year',['Gold cash income','4% bond coupon'],[0,400],'USD, excluding price movement and fees',lambda x:f'${x:,.0f}')
bars('silver-uses','Silver has industrial and monetary uses','Estimated U.S. end uses in 2025',['Electronics','Other industry/photo','Physical bars','Solar PV','Coins/medals','Jewelry','Brazing'],[25,19,18,15,14,6,3],'Share (%)',lambda x:f'{x}%',foot='Source: USGS Mineral Commodity Summaries 2026 · Silver, U.S. estimates')
flow('silver-supply','Why silver supply can be slow to respond','By-product production links silver to other metals',[('Mine economics','Lead-zinc, copper or gold may drive investment'),('Processing','Silver recovered from selected concentrates or residues'),('Refining','Marketable silver produced'),('Demand shock','Higher silver price alone may not justify another mine')])
bars('uranium-price','Delivered uranium prices differ by contract','U.S. utility deliveries, 2025, reported prices',['Spot','Long-term','All'],[75.83,55.91,58.46],'USD per pound U₃O₈ equivalent',lambda x:f'${x:.2f}',foot='Source: EIA Uranium Marketing Annual Report, Table 7 · 2025')
flow('uranium-chain','Purchasing uranium does not buy reactor fuel','Each stage requires a different service or material',[('Uranium concentrate','Commodity generally quoted in U₃O₈ equivalent'),('Conversion','Chemical conversion to feed for enrichment'),('Enrichment','Increase the proportion of uranium-235'),('Fuel fabrication','Produce qualified reactor-specific fuel assemblies')])
flow('aluminium-process','Where aluminium gets its electricity bill','Conceptual primary metal route',[('Bauxite','Mine aluminium-bearing ore'),('Bayer process','Refine to alumina powder'),('Hall–Héroult','Electrical reduction yields molten aluminium'),('Casting and fabrication','Alloying and forming; separate recycling route')])
bars('aluminium-power','Same smelter, different electricity price','Fictional 14 MWh per tonne of aluminium',['Power at $40/MWh','Power at $75/MWh'],[560,1050],'Electricity cost (USD per tonne)',lambda x:f'${x:,.0f}')
flow('iron-route','Iron ore quality shapes the steel route','Different products suit different furnace and feed systems',[('Ore extraction','Grade, impurities and moisture vary'),('Beneficiation','Remove gangue; concentrate usable iron'),('Lump, fines or pellets','Physical form changes preparation needs'),('Ironmaking','Blast furnace or direct reduction, then steelmaking')])
bars('iron-content','Benchmark prices need a common denominator','Fictional dry ore offered at $100 (62%) or $90 (58%)',['62% grade','58% grade'],[100/.62,90/.58],'USD per contained tonne Fe',lambda x:f'${x:.2f}')
flow('cbot-history','Why Chicago developed a grain exchange','Historical sequence and institutional evolution',[('1840s · transport','Canals and railways connect farms and markets'),('1848 · CBOT','Organized grain commerce in Chicago'),('1865 · standardized futures','Common contract terms support transferable positions'),('Modern market','Clearing and margin discipline manage counterparty risk')],foot='Source: CME Group, history of Midwest grain trade')
bars('cbot-hedge','A futures hedge leaves basis exposure','Fictional 5,000 bushels; cash falls $0.50',['Initial cash price','Final cash price','Hedged net price'],[4.70,4.20,4.70],'USD per bushel',lambda x:f'${x:.2f}')
flow('elevator-flow','A grain elevator does more than store','Physical custody and quality determine saleable inventory',[('Receiving','Weigh truck and sample representative grain'),('Conditioning','Separate lots by quality; dry and clean as needed'),('Storage','Maintain suitable conditions and monitor inventory'),('Load-out','Blend within contract limits; weigh and ship')])
bars('elevator-shrink','Drying removes water, not dry matter','Fictional 100 tonnes at 20% moisture',['Wet received','Dried to 15%','Dry matter'],[100,80/.85,80],'Tonnes',lambda x:f'{x:.2f}')
flow('grain-balance','Where the annual crop goes','Supply and use accounting',[('Beginning stocks','Inventory carried from previous season'),('New supply','Production plus imports'),('Disappearance','Domestic use and exports'),('Ending stocks','Supply minus disappearance')])
bars('grain-stocks','A smaller harvest reduces the buffer','Fictional million-tonne annual balance',['Normal ending stocks','Smaller crop'],[20,10],'Million tonnes',lambda x:f'{x:g}')
flow('cargill-chain','A merchant connects many time horizons','Simplified agricultural supply chain, not a company org chart',[('Farm origin','Buy, contract or receive grain'),('Elevator and transport','Consolidate, grade, store and move'),('Processing','Crushing, food ingredients or feed'),('Customer','Sell contracted quality, quantity and delivery')])
bars('cargill-floor','High turnover does not imply high margin','Fictional merchant purchase + sale, per tonne',['Sale','Grain purchase','Freight + handling','Gross contribution'],[260,240,15,5],'USD per tonne',lambda x:f'${x:g}')
flow('glencore-segments','Two engines, different exposures','Conceptual distinction between industrial and marketing activities',[('Industrial assets','Mines and plants produce materials'),('Marketing network','Purchase, move and market material'),('Financial and logistics layer','Hedging, financing, quality and delivery'),('Group results','Shared capital and risks; different segment measures')])
bars('glencore-metrics','Industrial and group EBITDA','Glencore 2025 reported adjusted measures',['Group EBITDA','Industrial EBITDA'],[13.5,9.9],'USD billion',lambda x:f'${x:.1f}bn',foot='Source: Glencore 2025 preliminary results · adjusted non-IFRS measures')
flow('trafigura-finance','A shipment ties up capital','Fictional cargo under purchase, transport and sale contracts',[('Purchase committed','Merchant owes supplier $10m'),('Transit','Cargo and price exposure require funding and hedge'),('Delivery accepted','Buyer owes contracted payment'),('Settlement','Trade finance and collateral obligations unwind')])
bars('trafigura-profit','Reported net profit changed','Trafigura fiscal years ending September 30',['FY2025 profit','FY2026 profit'],[2.7,8.3],'USD billion',lambda x:f'${x:.1f}bn',foot='Source: Trafigura FY2026 annual results, 8 Dec 2026')
flow('vitol-flow','How energy logistics create commercial value','Conceptual examples—not a report of specific Vitol shipments',[('Source','Purchase crude oil or products'),('Transport or storage','Move material between time and location'),('Refine or blend','Match output to market specifications where applicable'),('Deliver','Supply customers and manage contractual settlement')])
bars('vitol-volume','Energy merchant volume changed','Vitol self-reported crude oil and product deliveries',['2024','2025'],[7.2,8.0],'Million barrels per day',lambda x:f'{x:.1f}',foot='Source: Vitol 2025 volumes and review · not production volumes')
flow('boom-timeline','An industrial demand cycle was not permanent','Selected historical phases, not a continuous price series',[('Early 2000s','China and emerging-market industrial demand expands'),('2008','Oil exceeds $130/bbl; financial crisis follows'),('2011–mid-2014','Oil returns above $100/bbl'),('After mid-2014','Supply growth and weaker balance pressure prices')],foot='Source: World Bank, historical overview of oil supply and demand')
bars('boom-capacity','Capacity arrives after demand changes','Fictional indexed demand and productive capacity',['Initial demand','Initial supply','Peak demand','Peak supply','Later demand','Later supply'],[100,100,125,110,115,135],'Index (initial = 100)',lambda x:f'{x:g}')
