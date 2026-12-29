"""Original Critical Materials figures. Python 3 + Matplotlib, no external assets.
Run from any directory. Data explicitly dated and defined; illustrative threshold
calculation only in quartz (1000 kg times stated ppm thresholds).
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
OUT=Path(__file__).resolve().parents[2]/'shared-assets'
BG='#102033'; FG='#f2f6fa'; MUT='#bacbdc'; GRID='#3a5269'; BLUE='#70b8f4'; TEAL='#4bd1b7'; AMBER='#ffd180'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':15,'text.color':FG,'axes.labelcolor':FG,'xtick.color':FG,'ytick.color':FG,'axes.facecolor':BG,'figure.facecolor':BG,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
def fig(title,sub):
    f=plt.figure(figsize=(11,6.4),dpi=130)
    f.text(.05,.94,title,fontsize=24,fontweight='bold',va='top')
    f.text(.05,.86,sub,fontsize=14,color=MUT,va='top')
    return f
def save(f,slug,kind,foot):
    f.text(.05,.045,foot,fontsize=11,color=MUT,va='bottom')
    f.savefig(OUT/f'p1-materials-{slug}-{kind}.png',dpi=130,facecolor=BG)
    plt.close(f)
def route(slug,title,sub,cols,links):
    f=fig(title,sub); ax=f.add_axes([.05,.125,.90,.65]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
    positions={}
    for i,column in enumerate(cols):
        x=i*.348; w=.30
        ax.text(x+.15,.94,['Feedstock','Transformation','Usable product'][i],ha='center',fontsize=14,color=AMBER,fontweight='bold')
        for j,(head,body) in enumerate(column):
            y=([.49] if len(column)==1 else [.68,.30] if len(column)==2 else [.76,.48,.20])[j]
            h=.24
            positions[(i,j)]=(x,y,w,h)
            ax.add_patch(FancyBboxPatch((x+.006,y-h/2),w-.012,h,boxstyle='round,pad=.006,rounding_size=.02',facecolor='#203c55',edgecolor=TEAL if i==2 else GRID,linewidth=1.5))
            ax.text(x+.15,y+.045,head,ha='center',va='center',fontsize=15,fontweight='bold',linespacing=1.15)
            ax.text(x+.15,y-.052,body,ha='center',va='center',fontsize=12,color=MUT,linespacing=1.2)
    for a,b in links:
        x,y,w,h=positions[a];x2,y2,w2,h2=positions[b]
        ax.annotate('',xy=(x2+.002,y2),xytext=(x+w-.002,y),arrowprops=dict(arrowstyle='-|>',color=TEAL,lw=1.8,shrinkA=0,shrinkB=0))
    save(f,slug,'chain','Conceptual material pathways · selected examples; not an operating or construction diagram')
def chart(slug,title,sub,labels,vals,unit,foot):
    f=fig(title,sub)
    ax=f.add_axes([.32,.19,.59,.55])
    y=np.arange(len(labels)); colors=[TEAL,BLUE,AMBER,BLUE,TEAL]
    ax.barh(y,vals,color=colors[:len(vals)],height=.53)
    ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlim(0,max(vals)*1.29)
    ax.set_xlabel(unit,labelpad=9);ax.xaxis.grid(True,color=GRID,alpha=.45);ax.set_axisbelow(True);ax.tick_params(length=0)
    for j,v in enumerate(vals):ax.text(v+max(vals)*.018,j,f'{v:,.0f}',va='center',fontsize=15,fontweight='bold')
    save(f,slug,'data',foot)
def links(n,m):
    return [((0,j),(1,0)) for j in range(n)]+[((1,0),(2,j)) for j in range(m)]
def common(slug,title,sub,inputs,mid,outputs):
    route(slug,title,sub,[inputs,[mid],outputs],links(len(inputs),len(outputs)))
common('lithium','Different ores, common chemical challenge','A mined tonne is not a tonne of battery chemicals',
 [('Hard rock','Spodumene\nmineral concentrate'),('Salt brine','Dissolved lithium\nand competing salts')],
 ('Conversion','Separate and refine\nqualify chemical grade'),
 [('Carbonate','One cathode\nchemical feed'),('Hydroxide','Another cathode\nchemical feed')])
common('cobalt','Cobalt follows host metals','Copper and nickel production influence cobalt output',
 [('Copper ores','Co-bearing feed\nfrom copper mining'),('Nickel ores','Co-bearing feed\nfrom nickel mining')],
 ('Cobalt recovery','Intermediate\nand refining'),
 [('Battery chemicals','Specified cobalt\ncompound'),('Alloy material','Metal of specified\ncomposition')])
route('nickel','Nickel product forms are not equal','Selected routes; further processing can permit crossovers',
 [[('Sulfide ore','Mineral concentrate'),('Laterite ore','Weathered mineral\nmixture')],[('Metal refining','Sulfide processing\nand refining'),('Laterite processing','Heat-based or\nchemical routes')],[('Steel inputs','Metal or iron-rich\nalloy'),('Battery chemicals','Refine to suitable\nnickel compounds')]],
 [((0,0),(1,0)),((0,1),(1,1)),((1,0),(2,0)),((1,0),(2,1)),((1,1),(2,0)),((1,1),(2,1))])
common('rare-earths','One mineral family, many markets','Separating individual elements is the industrial challenge',
 [('Ore minerals','Mixed rare earth\nmineral concentrate')],
 ('Separation','Individual oxide\nand metal products'),
 [('Nd / Pr','Magnet alloys'),('Dy / Tb','Some high-temp\nmagnet designs'),('La / Ce','Catalysts, optics\nand polishing')])
common('gallium','Gallium is a host-industry by-product','Extraction and semiconductor manufacture are different stages',
 [('Bauxite','Alumina process\nstreams'),('Other residues','Some zinc-related\nfeedstocks')],
 ('Gallium recovery','Primary product,\nthen purification'),
 [('GaN materials','Selected power\nelectronics'),('GaAs materials','Selected optical /\nradio-frequency\ndevices')])
common('germanium','Refined products diverge by use','The host industry supplies potential feed, not finished devices',
 [('Zinc residues','Germanium-bearing\nintermediate'),('Other feed','Suitable carbon-rich\nmaterials')],
 ('Purification','Dioxide or\nmetal products'),
 [('Fiber optics','Index-controlling\nmaterials'),('Infrared optics','Lens material'),('Semiconductors','Specialized\nsubstrates')])
common('helium','Deliverable helium requires equipment','Geological volume is not a measure of delivered coolant',
 [('Geological gas','Helium-rich gas\nstreams')],
 ('Recovery','Purify and prepare\nfor delivery'),
 [('Gaseous helium','Leak detection and\nother gas uses'),('Liquid helium','Liquefy and insulate\nfor cryogenic use')])
common('graphite','Two sources of engineered carbon','Natural and synthetic graphite have different upstream dependencies',
 [('Natural graphite','Mine and concentrate\ncrystalline material'),('Synthetic graphite','Carbon-rich feed\nand heat processing')],
 ('Product upgrading','Control impurity,\nshape and structure'),
 [('Anode material','Qualified battery\nparticles'),('Other grades','Refractory and\nindustrial uses')])
common('potash','Potassium moves from rock to roots','Mineral salts supply crop nutrient in suitable form',
 [('Evaporite salts','Conventional\nmining'),('Evaporite salts','Solution mining')],
 ('Separation','Concentrate /\nrefine potassium salts'),
 [('KCl grade','Muriate of potash\nfor nutrient supply'),('K₂SO₄ grade','Sulfate of potash\nfor suitable crops')])
common('phosphate-rock','Rock is not crop-ready phosphorus','Commercial phosphorus fertilizer often requires chemical conversion',
 [('Phosphate ore','Apatite-bearing\nmineral material')],
 ('Beneficiation','Upgrade rock then\nmake phosphoric acid'),
 [('MAP / DAP','Ammonium\nphosphate products'),('Other products','Other phosphate\nfertilizers')])
common('neon-gas','A trace gas enables a precision process','Neon recovery and laser-gas quality are separate capacities',
 [('Atmospheric air','Trace neon; oxygen\nplant throughput')],
 ('Separation','Capture, purify\nand certify gas'),
 [('Laser mixture','Qualified buffer gas\nfor selected DUV tools'),('Other uses','Lighting and\nspecialized gases')])
common('titanium','Titanium has two industrial identities','Mineral concentrates feed oxide and metal markets',
 [('Mineral ore','Ilmenite / rutile\nconcentrates')],
 ('Conversion','Product-specific\nchemical transformation'),
 [('Oxide pigment','TiO₂ particles\nscatter visible light'),('Structural metal','Sponge, melt,\nfabricate and qualify')])
route('high-purity-quartz','The crucible is not the wafer','High-purity quartz and silicon arrive from separate supply chains',
 [[('Natural quartz','Remove impurities\nand qualify grade'),('Silicon feed','Separate purified\nsilicon production')],[('Fused quartz','Vessel manufacture'),('Molten silicon','Silicon feed\nfor crystal growth')],[('Crystal and wafers','Crucible supports growth;\ncrystals later sliced')]],
 [((0,0),(1,0)),((0,1),(1,1)),((1,0),(2,0)),((1,1),(2,0))])
src='USGS Mineral Commodity Summaries 2026 · 2025 estimates; rounded reporting totals'
chart('lithium','Lithium mine production','2025 estimate · world 290,000 t excluding withheld US production',['Australia','China','Chile'],[92,62,56],'Thousand metric tons contained Li',src)
chart('cobalt','Cobalt mining concentration','2025 estimate · DRC accounts for about 74% of world output',['DRC','Indonesia','World total'],[230,44,310],'Thousand metric tons contained Co',src)
chart('nickel','Indonesia dominates nickel mining','2025 estimate · world total 3.9 million metric tons',['Indonesia','Rest of world*'],[2600,1300],'Thousand metric tons contained Ni',src+' · *difference of rounded estimates')
chart('rare-earths','Rare earth mine production','2025 estimate · China about 69% of world output',['China','Rest of world*'],[270,120],'Thousand metric tons REO-equivalent',src+' · *difference of rounded estimates')
chart('gallium','Primary gallium: output vs capacity','China, 2025 estimates · low-purity primary gallium only',['Output','Annual capacity'],[900,1600],'Thousand kilograms',src)
chart('germanium','Two distinct germanium price series','European quotes, minimum 99.999% purity · January vs October 2025',['Metal · Jan','Metal · Oct','Dioxide · Jan','Dioxide · Oct'],[3150,5380,2200,2850],'US dollars per kg of specified product','USGS Mineral Commodity Summaries 2026, citing Argus Media · not annual or global price averages')
chart('helium','Where US helium imports came from','2021–2024 shares of US imports · excludes domestic output',['Canada','Qatar','Algeria','China','Other'],[47,28,10,5,10],'Share of US imports (%)','USGS Mineral Commodity Summaries 2026 · import sources 2021–24')
chart('graphite','Natural graphite mining concentration','2025 estimate · excludes synthetic graphite and anode output',['China','Rest of world*'],[1400,400],'Thousand metric tons natural graphite',src+' · *difference of rounded estimates')
chart('potash','Canada leads potash production','2025 estimate · Canada about 31% of world output',['Canada','World total'],[15,49],'Million metric tons K₂O-equivalent',src)
chart('phosphate-rock','Phosphate rock production','2025 estimate · China about 44% of world output',['China','Rest of world*'],[110,140],'Million metric tons phosphate rock',src+' · *difference of rounded estimates')
chart('neon-gas','Neon production volume','2025 estimate · all reported neon grades combined',['United States','World total'],[110,800],'Million liters',src)
chart('titanium','Titanium sponge production','2025 estimate · not titanium pigment or finished alloys',['China','Rest of world*'],[260,110],'Thousand metric tons sponge',src+' · *difference of rounded estimates')
chart('high-purity-quartz','What tenfold purity improvement means','Illustrative impurity mass at the USGS reference thresholds · 1 metric ton quartz',['100 ppm','10 ppm'],[100,10],'Grams of total impurities per metric ton','Calculated from USGS Mineral Commodity Summaries 2026 purity definitions · individual impurity limits may differ')
