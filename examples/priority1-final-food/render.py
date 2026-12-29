"""Reproduce 16 original Food & Water teaching figures (matplotlib and numpy).
All examples fictional unless identified as historical/source data.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
OUT=Path(__file__).resolve().parents[2]/'shared-assets'
BG='#102033'; FG='#f2f6fa'; MUT='#bacbdc'; GRID='#3a5269'; BLUE='#70b8f4'; TEAL='#4bd1b7'; AMBER='#ffd180'; RED='#fa9e92'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':14,'text.parse_math':False,'text.color':FG,'axes.labelcolor':FG,'xtick.color':FG,'ytick.color':FG,'axes.edgecolor':GRID,'axes.facecolor':BG,'figure.facecolor':BG,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
def fig(title,sub,h=6.7):
    f=plt.figure(figsize=(10,h),dpi=120)
    f.text(.055,.942,title,fontsize=23,fontweight='bold',va='top')
    f.text(.055,.867,sub,fontsize=13,color=MUT,va='top')
    return f
def save(f,name,foot='Illustrative calculation from lesson assumptions; not market data.'):
    f.text(.055,.035,foot,fontsize=11,color=MUT,va='bottom')
    f.savefig(OUT/f'p1final-food-{name}.png',dpi=120,facecolor=BG)
    plt.close(f)
def bars(name,title,sub,labels,vals,unit,fmt=lambda x:f'{x:g}',foot=None,colors=None):
    f=fig(title,sub); ax=f.add_axes([.29,.20,.62,.57])
    y=np.arange(len(vals)); maxv=max(vals)
    ax.barh(y,vals,color=colors or [BLUE,TEAL,AMBER,BLUE,TEAL,AMBER][:len(vals)],height=.53)
    ax.set_yticks(y,labels); ax.invert_yaxis(); ax.set_xlim(min(vals+[0])*1.55,maxv*1.30)
    ax.set_xlabel(unit,labelpad=10); ax.xaxis.grid(True,color=GRID,alpha=.5); ax.set_axisbelow(True); ax.tick_params(length=0)
    for j,v in enumerate(vals):
        ax.text(v+maxv*.025 if v>=0 else v-maxv*.025,j,fmt(v),va='center',ha='left' if v>=0 else 'right',fontsize=15,fontweight='bold')
    save(f,name,foot or 'Illustrative calculation from lesson assumptions; not market data.')
def grouped(name,title,sub,labels,series,unit,foot=None,extra=None):
    f=fig(title,sub); ax=f.add_axes([.12,.25,.80,.49]); x=np.arange(len(labels)); w=.68/len(series)
    for i,(lab,vals,c) in enumerate(series):
        xx=x+(i-(len(series)-1)/2)*w
        ax.bar(xx,vals,width=w*.90,color=c,label=lab)
        for a,v in zip(xx,vals):
            ax.text(a,v+(max(abs(n) for _,nums,_ in series for n in nums)*.025)*(1 if v>=0 else -1),f'{v:g}',ha='center',va='bottom' if v>=0 else 'top',fontsize=13,fontweight='bold')
    low=min(0,min(n for _,nums,_ in series for n in nums)); high=max(n for _,nums,_ in series for n in nums)
    ax.set_ylim(low-(high-low)*.13,high+(high-low)*.21); ax.set_xticks(x,labels);ax.set_ylabel(unit)
    ax.axhline(0,color=MUT,linewidth=.8);ax.yaxis.grid(True,color=GRID,alpha=.5);ax.set_axisbelow(True);ax.tick_params(length=0)
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.18),ncol=len(series),frameon=False,labelcolor=FG,fontsize=12)
    if extra:f.text(.055,.09,extra,fontsize=12,color=MUT)
    save(f,name,foot or 'Illustrative calculation from lesson assumptions; not market data.')
def pane(ax,x,y,w,h,head,body,col=GRID):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.012,rounding_size=.015',facecolor='#203c55',edgecolor=col,linewidth=1.5))
    ax.text(x+.018,y+h*.68,head,fontsize=15,fontweight='bold',va='center')
    ax.text(x+.018,y+h*.29,body,fontsize=12.5,color=MUT,va='center')
def arrow(ax,x1,y1,x2,y2):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color=TEAL,lw=2))
def flow(name,title,sub,nodes,foot='Conceptual sequence; simplified to emphasize the mechanism.'):
    f=fig(title,sub,7.5);ax=f.add_axes([.055,.10,.89,.69]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
    n=len(nodes); step=.96/n; h=step*.78
    for i,(head,body) in enumerate(nodes):
        y=.98-(i+1)*step+(step-h)/2; pane(ax,.045,y,.91,h,head,body,TEAL if i==n-1 else GRID)
        if i<n-1: arrow(ax,.5,y-.006,.5,y-(step-h)+.006)
    save(f,name,foot)
grouped('econ-budget','Price and yield jointly drive farm revenue','Three fictional corn budgets, including land and other economic costs',['Planned','Local drought','Bumper crop'],[('Revenue',[864,702,780],BLUE),('Cost',[760,760,760],AMBER),('Net return',[104,-58,20],TEAL)],'USD per acre')
grouped('econ-productivity','More output from slightly fewer inputs','US agricultural output and total inputs; 1948 = 100',['1948','2021'],[('Output',[100,290],BLUE),('Total inputs',[100,98],TEAL)],'Index',foot='Source: USDA ERS Technical Bulletin 1966, Figure 9; rounded changes.')
f=fig('Three nutrients, three industrial origins','Plants need all three; supplying one cannot replace another.',7.4)
ax=f.add_axes([.055,.10,.89,.68]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
for y,head,body in [( .72,'Nitrogen (N)','Air + hydrogen + energy → ammonia'),(.44,'Phosphorus (P)','Phosphate rock → phosphate products'),(.16,'Potassium (K)','Potassium salts or brines → potash')]:
    pane(ax,.025,y,.52,.17,head,body)
    arrow(ax,.56,y+.085,.67,.525)
pane(ax,.68,.41,.30,.23,'Farm nutrient supply','Separate or blended\nproducts',TEAL)
save(f,'fertilizer-routes','Conceptual supply routes; each nutrient has a distinct biological function.')
bars('fertilizer-content','A cheaper product is not always cheaper nitrogen','Fictional products: $300/t at 20% N versus $500/t at 40% N',['20% nitrogen','40% nitrogen'],[1500,1250],'USD per tonne of contained N',lambda v:'$'+f'{v:,.0f}')
bars('production-volume','Production mass differs by commodity','World agricultural output in 2024; selected categories',['Cereals','Oil crops','Sugar crops','Meat','Milk','Eggs'],[3100,1200,2200,374,985,100],'Million tonnes',lambda v:f'{v:,}',foot='Source: FAO, Agricultural Production Statistics 2010–2024; rounded. Not additive.')
f=fig('A harvest is not the same as food consumed','Fictional grain system, tonnes. Each strip is a separate accounting stage.',7.4)
ax=f.add_axes([.055,.15,.89,.64]);ax.set_xlim(0,1000);ax.set_ylim(-.5,3.5);ax.axis('off')
rows=[('Supply: 1,000',[(100,'Begin 100',AMBER),(800,'Harvest 800',BLUE),(100,'Import 100',TEAL)]),
('Use and ending inventory: 1,000',[(150,'Export 150',AMBER),(300,'Feed 300',BLUE),(100,'Seed / ind.\n100',RED),(100,'End 100',MUT),(350,'Food processing 350',TEAL)]),
('Human-food processing: 350',[(300,'Edible 300',TEAL),(50,'',AMBER)]),
('Edible product: 300',[(270,'Consumed 270',TEAL),(30,'',RED)])]
for idx,(lab,seg) in enumerate(rows):
    yy=3-idx; ax.text(0,yy+.32,lab,fontsize=15,fontweight='bold'); off=0
    for v,txt,c in seg:
        ax.barh(yy,v,left=off,height=.33,color=c)
        if txt: ax.text(off+v/2,yy,txt,ha='center',va='center',color=BG,fontsize=10,fontweight='bold')
        off+=v
    if idx>=2:ax.text(off+15,yy,'50 by-products / process loss' if idx==2 else '30 consumer loss',va='center',color=MUT,fontsize=12)
save(f,'production-balance')
bars('grain-crush','Crushing a bushel generates two revenue streams','Fictional meal and oil prices, with bean purchase and conversion costs',['Meal revenue','Oil revenue','Total product rev.','Bean purchase','Conversion cost','Residual'],[8.8,5.5,14.3,12.7,1.2,.4],'USD per bushel',lambda v:'$'+f'{v:.2f}',colors=[TEAL,TEAL,BLUE,AMBER,AMBER,RED])
f=fig('An unchanged use claim leaves a thinner buffer','Fictional balances; beginning inventory and imports held constant.')
ax=f.add_axes([.19,.25,.70,.48]);x=np.arange(2)
ax.bar(x,[70,70],color=BLUE,width=.49,label='Domestic + export use')
ax.bar(x,[15,5],bottom=[70,70],color=AMBER,width=.49,label='Ending stocks')
for i,(s,ratio) in enumerate([(15,21.4),(5,7.1)]):
    ax.text(i,35,'Use: 70',color=BG,ha='center',fontweight='bold')
    ax.text(i,70+s/2,f'{s}',color=BG,ha='center',va='center',fontweight='bold')
    ax.text(i,70+s+3,f'{ratio}% stocks/use',ha='center',fontweight='bold',fontsize=14)
ax.set_xticks(x,['Normal crop','Short crop']);ax.set_ylabel('Million tonnes');ax.set_ylim(0,102)
ax.set_axisbelow(True);ax.yaxis.grid(True,color=GRID,alpha=.5);ax.tick_params(length=0)
ax.legend(frameon=False,labelcolor=FG,loc='upper center',bbox_to_anchor=(.5,-.17),ncol=2)
save(f,'grain-stock')
f=fig('Ammonia contains nitrogen and hydrogen','Ideal theoretical rounded molecular masses; not a process recipe.')
ax=f.add_axes([.14,.32,.72,.36]);ax.set_xlim(0,34);ax.set_ylim(0,1);ax.axis('off')
ax.barh(.5,28,color=BLUE,height=.43);ax.barh(.5,6,left=28,color=TEAL,height=.43)
ax.text(14,.5,'Nitrogen\n28 units · 82.4%',color=BG,ha='center',va='center',fontsize=18,fontweight='bold')
ax.text(31,.5,'H\n6 units',color=BG,ha='center',va='center',fontsize=14,fontweight='bold')
f.text(.14,.25,'34 total mass units in pure ammonia',fontsize=17,fontweight='bold');f.text(.14,.18,'Hydrogen accounts for the remaining 17.6%.',fontsize=14,color=MUT)
save(f,'haber-mass','Theoretical mass conservation using rounded atomic weights, not plant yield.')
flow('haber-history','From chemistry to an industrial system','Selected milestones in the development of nitrogen fertilizer',[('1909 · Laboratory demonstration','Fritz Haber demonstrates the possibility of synthesizing ammonia'),('Commercial scale-up','Carl Bosch leads the engineering effort to industrialize the reaction'),('1913 · Industrial production','First industrial ammonia synthesis plant opens'),('Afterward','Nitrogen fertilizer markets expand')],foot='Source: Gerhard Ertl, Nobel lecture (2007); Haber and Bosch Nobel lectures.')
bars('gas-sensitivity','Gas prices can alter the cost of ammonia','Fictional gas expense assumption: 30 MMBtu per tonne of ammonia',['Gas at $3/MMBtu','Gas at $8/MMBtu'],[90,240],'USD per tonne of ammonia',lambda v:'$'+f'{v:g}',foot='Illustrative cost sensitivity; not a measured plant energy requirement.')
flow('gas-transmission','A gas price shock takes time to reach food','A plausible pathway, not an automatic or one-for-one price pass-through.',[('Energy market','Natural gas price changes ammonia producers’ costs'),('Manufacturing','Firms weigh production, inventories and contracts'),('Fertilizer market','Local prices and availability can change'),('Farm decision','Growers reconsider crop and nutrient budgets'),('Food market','Harvest size, trade, stocks and demand shape prices')])
f=fig('Two major Nile branches join in Sudan','Broad geographic schematic; north is up, not to scale.',7.2)
ax=f.add_axes([.055,.10,.89,.66]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
pane(ax,.32,.80,.36,.12,'Mediterranean Sea','River reaches the coast',TEAL)
pane(ax,.32,.59,.36,.12,'Egypt','Northward flow')
pane(ax,.32,.38,.36,.12,'Sudan','Branches join near Khartoum')
pane(ax,.03,.05,.42,.18,'White Nile','Equatorial lakes / wetlands')
pane(ax,.55,.05,.42,.18,'Blue Nile','Ethiopian highlands')
arrow(ax,.5,.50,.5,.59);arrow(ax,.5,.71,.5,.80)
arrow(ax,.24,.24,.46,.38);arrow(ax,.76,.24,.54,.38)
save(f,'nile-basin','Source: Nile Basin Initiative, Water Resources Atlas (2016), Chapter 7.')
grouped('nile-timing','Storage can move water between seasons','Fictional wet and dry periods; same annual mass balance',['Wet season','Dry season'],[('Inflow',[10,2],BLUE),('Release',[6,5],TEAL),('Other loss',[1,0],AMBER),('Storage change',[3,-3],RED)],'Arbitrary water units',extra='Annual totals: inflow 12, release 11, other loss 1; storage change 0.')
f=fig('Withdrawals are not the same as water consumed','Fictional river account: withdrawal 4, return 1.5, net consumption 2.5.')
ax=f.add_axes([.07,.22,.86,.50]);ax.set_xlim(0,8);ax.set_ylim(-.5,1.5);ax.axis('off')
for yy,segments,lab in [(1,[(4,BLUE,'Withdrawal 4'),(4,MUT,'Not withdrawn 4')],'Gross inflow 8'),(0,[(1,AMBER,'Loss 1'),(2.5,RED,'Consumed 2.5'),(4.5,TEAL,'Boundary flow 4.5')],'Final account 8')]:
    ax.text(0,yy+.32,lab,fontsize=16,fontweight='bold');off=0
    for v,c,s in segments:
        ax.barh(yy,v,color=c,left=off,height=.34);ax.text(off+v/2,yy,s,color=BG,ha='center',va='center',fontweight='bold',fontsize=12);off+=v
f.text(.07,.12,'Return flow of 1.5 rejoins the river; it is not additional inflow.',fontsize=14,color=MUT)
save(f,'transboundary-account')
bars('transboundary-benefit','Coordination can create a positive total surplus','Invented incremental annual economic values; not a treaty estimate.',['Power benefit','Flood losses avoided','Upstream cost','Combined surplus'],[8,10,-5,13],'Million USD per year',lambda v:f'{v:+g}',colors=[TEAL,TEAL,RED,BLUE])
