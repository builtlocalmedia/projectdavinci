"""Recreate original PDV China-industry graphics from measured inputs and illustrative models."""
from pathlib import Path
import textwrap
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams.update({"text.parse_math":False,"font.family":"DejaVu Sans"})
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
R=Path(__file__).resolve().parents[2]/"shared-assets"
BG="#112a3a"; FG="#f4f8fa"; SUB="#c2d8e2"; GRID="#385566"
C=["#40cbbb","#65aeed","#ffc066","#c9a6eb"]
def page(key,title,sub,foot):
 f,ax=plt.subplots(figsize=(12,7.6),dpi=100,facecolor=BG)
 ax.set_facecolor(BG);f.subplots_adjust(left=.13,right=.94,bottom=.23,top=.73)
 f.text(.06,.94,title,fontsize=22,weight="bold",color=FG,va="center")
 f.text(.06,.86,textwrap.fill(sub,92),fontsize=13,color=SUB,va="center")
 f.text(.06,.065,textwrap.fill(foot,110),fontsize=10,color=SUB,va="center")
 return f,ax
def save(f,key):
 f.savefig(R/f"china-ind-{key}.png",dpi=100,facecolor=BG)
 plt.close(f)
def bars(key,title,sub,labels,values,unit,foot="PDV hypothetical example; not measured country data.",ylim=None,fmt=lambda n:f"{n:,.2f}".rstrip("0").rstrip(".")):
 f,ax=page(key,title,sub,foot)
 for s in ax.spines.values():s.set_visible(False)
 ax.grid(axis="y",color=GRID);ax.set_axisbelow(True)
 ax.tick_params(colors=FG,labelsize=12,length=0,pad=8);ax.set_ylabel(unit,color=SUB,fontsize=13)
 x=np.arange(len(values));ax.bar(x,values,width=.58,color=[C[i%4] for i in range(len(values))]);ax.set_xticks(x,labels);ax.set_ylim(0,ylim or max(values)*1.35)
 for p,v in zip(x,values):ax.annotate(fmt(v),(p,v),xytext=(0,8),textcoords="offset points",ha="center",color=FG,weight="bold",fontsize=16)
 save(f,key)
def flow(key,title,sub,nodes,foot="PDV explanatory model; simplified causal sequence."):
 f,ax=page(key,title,sub,foot);ax.set_position([.07,.195,.86,.54]);ax.axis("off");ax.set_xlim(0,1);ax.set_ylim(0,1)
 n=len(nodes);h=.74/n
 for i,(head,detail) in enumerate(nodes):
  y=.94-i*(.95/n)-h;col=C[i%4]
  ax.add_patch(FancyBboxPatch((.10,y),.80,h,boxstyle="round,pad=.008,rounding_size=.015",fc="#173d50",ec=col,lw=2))
  ax.text(.14,y+h*.70,head,ha="left",va="center",color=col,weight="bold",fontsize=15)
  ax.text(.14,y+h*.32,detail,ha="left",va="center",color=FG,fontsize=13)
  if i<n-1:ax.annotate("",xy=(.5,y-(.95/n-h)+.005),xytext=(.5,y-.008),arrowprops={"arrowstyle":"-|>","color":SUB,"lw":1.5})
 save(f,key)
def compare(key,title,sub,groups,foot="PDV explanatory model; schematic, not to scale."):
 f,ax=page(key,title,sub,foot);ax.set_position([.05,.20,.90,.52]);ax.axis("off");ax.set_xlim(0,1);ax.set_ylim(0,1)
 n=len(groups);w=.87/n
 for i,(head,detail) in enumerate(groups):
  x=(i+.5)/n;col=C[i%4]
  ax.add_patch(FancyBboxPatch((x-w/2,.12),w,.76,boxstyle="round,pad=.008,rounding_size=.02",fc="#173d50",ec=col,lw=2))
  ax.text(x,.77,head,color=col,fontsize=15,weight="bold",ha="center",va="center")
  ax.text(x,.46,detail,color=FG,fontsize=13,ha="center",va="center",linespacing=1.35)
 save(f,key)
def hbars(key,title,sub,labels,values,unit,foot="PDV hypothetical example; not measured country data.",xmax=None):
 f,ax=page(key,title,sub,foot);ax.set_position([.24,.23,.66,.49])
 for s in ax.spines.values():s.set_visible(False)
 ax.grid(axis="x",color=GRID);ax.set_axisbelow(True);ax.tick_params(colors=FG,labelsize=12,length=0,pad=7)
 y=np.arange(len(values));ax.barh(y,values,height=.56,color=[C[i%4] for i in range(len(values))]);ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlabel(unit,color=SUB,fontsize=13);ax.set_xlim(0,xmax or max(values)*1.36)
 for p,v in zip(y,values):ax.annotate(f"{v:,.2f}".rstrip("0").rstrip("."),(v,p),xytext=(6,0),textcoords="offset points",va="center",color=FG,weight="bold",fontsize=15)
 save(f,key)
# Electric vehicle course.
compare("ev-01-drives","Three ways to move an electric car","All can recharge from an external electricity source.",[("BEV","Large battery\nElectric motor\nNo combustion engine"),("PHEV","Battery + motor\nEngine can also supply\npropulsion"),("EREV","Battery + motor\nEngine generates power\nwhen needed")],"PDV schematic; EREV is a range-extended electric design, classified separately here.")
bars("ev-01-sales","China's production and market scale","2024 electric cars (battery electric and plug-in hybrid); rounded world and China estimates.",["China sales","Global sales","China production","Global production"],[11,17,12.4,17.3],"million cars",foot="IEA Global EV Outlook 2025; sales >11m and >17m, plotted lower round anchors.",ylim=21,fmt=lambda v:f">{v:g}" if v in (11,17) else f"{v:g}")
compare("ev-02-chem","Chemistry changes the design trade-off","LFP and NMC are families of lithium-ion cathode materials.",[("LFP","Iron & phosphate\nGenerally lower cost\nLower energy density"),("NMC","Nickel, manganese, cobalt\nGenerally higher density\nMore costly inputs")],"PDV qualitative comparison; specific cell architecture, temperature and duty cycle matter.")
bars("ev-02-pack","Same capacity, different pack costs","Illustrative 60 kWh vehicle pack; $100 versus $70 per kWh.",["$100/kWh","$70/kWh"],[6000,4200],"USD / pack",ylim=7500,fmt=lambda n:f"${n:,.0f}")
bars("ev-03-output","Fixed cost per car and utilization","Hypothetical factory; annual fixed expense CNY 600m.",["60,000 cars","120,000 cars","200,000 cars"],[10000,5000,3000],"CNY / car",ylim=12500)
flow("ev-03-chain","Capabilities are complementary","Vertical integration is a make-or-buy choice, not a claim of universal ownership.",[("Cell and pack engineers","Cell dimensions, thermal behavior and software targets"),("Vehicle architecture","Platform and production fixtures designed around the pack"),("Factory operations","Yield, rework, throughput and quality feedback"),("Sales and service","Warranty data, customer demand and engineering feedback")])
bars("ev-04-charge","Fast public chargers in China","IEA fast charger category excludes ultra-fast in these China counts.",["2023","2024"],[1.2,1.6],"million charging points",foot="IEA Global EV Outlook 2025, p. 102; rounded counts.",ylim=2)
bars("ev-04-electricity","A charging session is energy, not power","Illustrative car: 15 kWh/100 km, 200 km driving, 90% charging efficiency.",["Battery energy","Meter energy"],[30,33.33],"kWh / session",ylim=42)
# Critical materials course.
flow("mat-01-chain","A mine is the start of a value chain","Separate geology from chemical processing and component manufacture.",[("Deposit and extraction","Recover mineral-bearing material from an economic deposit"),("Beneficiation","Separate wanted solids from waste rock"),("Refining","Convert and purify to the specified chemical form"),("Component and final product","Qualify the refined input for production and use")])
bars("mat-01-refine","Refining has become more concentrated","Average of the top-three refining countries' shares across key energy minerals.",["2020","2024"],[82,86],"percent",foot="IEA Global Critical Minerals Outlook 2025; copper, lithium, nickel, cobalt, graphite, rare earths.",ylim=100,fmt=lambda n:f"~{n:g}%")
bars("mat-02-graphite","Natural graphite production in China","USGS estimate of 2024 world mine production shares.",["China","Other countries"],[78,22],"percent of mined output",foot="USGS Mineral Commodity Summaries 2025, graphite; approximate shares.",ylim=100,fmt=lambda n:f"~{n:g}%")
bars("mat-02-recovery","Same mineral in different forms","Illustrative 1,000 t of concentrate at 5% target metal; 80% recovery.",["Metal in concentrate","Recovered metal","Metal not recovered"],[50,40,10],"tonnes of contained metal",ylim=65)
flow("mat-03-magnets","Mine production is not magnet production","Rare-earth materials must pass multiple qualification stages.",[("Ore to concentrate","Raise the proportion of rare-earth-bearing material"),("Chemical separation","Produce individual high-purity oxide streams"),("Metals and alloy","Convert selected oxides to metal and alloy material"),("Form and qualify magnet","Mechanical, thermal and magnetic specifications")])
bars("mat-03-shares","Refining is more concentrated than mining","Magnet rare-earth elements specifically, 2024.",["Mining in China","Refining in China"],[60,91],"share of global stage (%)",foot="IEA Rare Earth Elements: Pathways to Secure and Diversified Supply Chains, p. 8.",ylim=110,fmt=lambda n:f"{n:g}%")
bars("mat-04-recycle","Collection and recovery both matter","Illustrative 100 t of target material in batteries reaching end of life.",["At end of life","Collected at 70%","Recovered at 90% of collected"],[100,70,63],"tonnes of target material",ylim=125)
compare("mat-04-procure","Three distinct commercial commitments","One cannot substitute for another.",[("Ownership","Legal equity interest\nCapital at risk"),("Offtake","Contract to buy output\nVolume & quality terms"),("Qualification","Evidence input meets spec\nProcess consistency")],"PDV schematic; contract terms and rights vary.")
# Energy course.
bars("energy-01-mix","An energy mix is broader than electricity","China, preliminary national energy consumption categories, calendar 2024.",["Coal","NBS 'clean energy'","Remaining categories"],[53.2,28.6,18.2],"share of total (%)",foot="NBS 2024 statistical communiqué; 'clean energy' includes natural gas; remaining = 100 − others.",ylim=65)
compare("energy-01-end","One economy has different energy uses","An industrial energy input is not necessarily electricity.",[("Electricity","Motors, lighting\nControl systems\nElectric process heat"),("Fuel","Heat, steam\nTransport fuel\nCombustion"),("Feedstock","Chemical input\nMolecules retained\nin product")],"PDV schematic; energy carriers may overlap, and technologies differ by process.")
hbars("energy-02-cap","Installed generating capacity","China, end-2024 capacity by selected technology.",["Thermal","Hydro","Nuclear","Wind","Solar"],[1444.45,435.95,60.83,520.68,886.66],"GW nameplate capacity",foot="NBS 2024 statistical communiqué; wind and solar grid-connected. Thermal is not only coal.",xmax=1760)
bars("energy-02-gwh","Capacity does not determine annual output","Illustrative 1 GW plant; full year 8,760 hours.",["25% factor","50% factor","80% factor"],[2.19,4.38,7.008],"TWh/year",ylim=8.5)
flow("energy-03-market","Power trading is a coordinated service","Illustrative market organization, not actual network or operating map.",[("Forward arrangement","Arrange quantity and price before delivery"),("Near-term scheduling","Forecast demand, weather and equipment availability"),("Physical delivery","Match supply and demand within system constraints"),("Settlement","Account for metered delivery and differences")])
bars("energy-03-value","Same energy, different timing","Illustrative 100 MWh volume priced at CNY 150 or CNY 400 per MWh.",["Lower-price period","Higher-price period"],[15000,40000],"CNY gross revenue",ylim=50000)
bars("energy-04-oil","Domestic crude and crude oil imports","China, historical average daily quantities in 2024.",["Crude production","Crude imports"],[4.3,11.1],"million barrels/day",foot="EIA February 11, 2025; crude streams only, not total petroleum consumption.",ylim=14)
compare("energy-04-switch","Electrification moves the energy boundary","Illustrative 100 km journey; distinct energy carriers.",[("Gasoline car","7 L fuel\nApprox. 62.3 kWh\nchemical energy"),("Electric car","15 kWh at battery\n16.7 kWh meter\nat 90% efficiency")],"PDV assumptions: gasoline 8.9 kWh/L lower heating value; excludes upstream production.")
# Technological self-sufficiency course.
bars("tech-01-rd","R&D spending measures an input","China, 2024 NBS reported research expenditure.",["Basic research","Other R&D"],[249.7,3363.3],"CNY billions",foot="NBS 2024 communiqué; total 3613.0, basic 249.7, other calculated residual.",ylim=4100)
bars("tech-01-patents","International patent applications","PCT filings by country of origin, 2024; March 2025 vintage.",["China","United States","Japan"],[70160,54087,48397],"applications",foot="WIPO PCT Newsletter, March 2025; application origin, not grants or economic value.",ylim=85000)
flow("tech-02-chain","Chip production is a set of complements","Simplified distinct capabilities rather than a national ranking.",[("Design","Describe circuits and validate functional requirements"),("Process and fabrication","Convert compatible design into physical wafer structures"),("Assembly and test","Package and establish electrical performance"),("System qualification","Integrate components into repeatable commercial products")])
bars("tech-02-yield","Fixed wafer cost spread over good units","Fictional 100 potential dies, $6,000 wafer cost; excludes later stages.",["90 acceptable dies","60 acceptable dies"],[6000/90,100],"USD / acceptable die",ylim=125)
bars("tech-03-robots","A large customer base for robotics","Industrial robot installations in 2024.",["China","Rest of world"],[54,46],"share of installations (%)",foot="IFR World Robotics 2025, executive summary; China 295,045 units and rounded share 54%.",ylim=70,fmt=lambda n:f"~{n:g}%")
flow("tech-03-thread","Digital manufacturing links information","Digital thread is persistent product and process information, not simply more robots.",[("Design authority","Released dimensions, requirements and revisions"),("Manufacturing planning","Transform approved requirements into process instructions"),("Measurement and control","Detect departures and record actual outcomes"),("Product support and feedback","Inform engineering and future process improvements")])
flow("tech-04-maturity","Technology milestones are distinct","A complex commercial product crosses technical and economic validation.",[("Research and design","Validate concepts, prototype and refine"),("Qualification","Demonstrate prescribed test and design requirements"),("Repeatable manufacturing","Consistent quality, support and supplier capability"),("Commercial service","Meet user needs over time; manage lifetime cost")])
bars("tech-04-scale","A product's cost depends on repeatability","Illustrative $300m fixed development; 100, 300 or 600 delivered units.",["100 units","300 units","600 units"],[3,1,.5],"USD million / unit",ylim=3.8)
# Infrastructure course.
flow("infra-01-build","China's high-speed rail build-out","Historical milestones from the World Bank's 2019 study.",[("2008: First fully high-speed line","Began a new phase of dedicated passenger rail construction"),("End of 2017: 25,162 km","High-speed lines open; design speed range 200–350 km/h"),("2019 study: about 1.7bn trips annually","Annual demand around the period examined; not a current count")],"World Bank, China's High-Speed Rail Development (2019), chapter 1.")
bars("infra-01-load","Railway seats versus actual travel","Illustrative 400 km trip, 500 seats and 300 full-distance passengers.",["Available seat-km","Occupied passenger-km"],[200000,120000],"seat- or passenger-kilometers",ylim=250000)
bars("infra-02-mass","China's freight modes by weight","Selected recorded transport categories in 2024.",["Road","Rail","Water"],[41.88,5.17,9.81],"billion tonnes",foot="NBS 2024 communiqué, table 5; includes repeated transport events; not unique cargo.",ylim=53)
flow("infra-02-chain","Intermodal freight connects services","Standardized loading units can move across compatible modes.",[("Shipper","Prepare goods and load transport equipment"),("Initial transport and transfer","Move to terminal, record custody and coordinate connection"),("Long-distance transport","Carry consolidated freight to the next transfer"),("Final delivery","Arrange onward movement and receipt")])
compare("infra-03-networks","Urban networks supply different services","Each system has ongoing operating and renewal requirements.",[("Transport","Vehicles and roads\nTravel access\nMaintenance"),("Water supply","Treatment\nDistribution\nWater quality"),("Wastewater","Collection\nTreatment\nSafe discharge")])
bars("infra-03-land","China's state-owned construction land supply","Government statistical categories in 2024; not built area.",["Infrastructure","Industry etc.","Real estate"],[380,155,72],"thousand hectares",foot="NBS 2024 communiqué; rounded categories; industry includes mining and warehousing.",ylim=470)
bars("infra-04-return","Two ways to value a public service","Illustrative annual net flows after recurring operating costs.",["Financial net receipts","Economic net benefit"],[3,9],"CNY million/year",ylim=12)
bars("infra-04-cost","Compare whole-life cost, not only construction","Illustrative 20 years, 5% discount rate; no terminal value.",["Design A","Design B"],[100+6*(1-1.05**-20)/.05,120+3*(1-1.05**-20)/.05],"present value, CNY million",ylim=220)
# Food and water security course.
bars("food-01-yield","Cereal yields and the broader grain category","China, 2024; cereals are a subset of the official grain aggregate.",["All grain","Cereals only"],[5921,6493],"kg per hectare of sown area",foot="NBS Bulletin on the National Grain Production in 2024; composition differs.",ylim=8000)
bars("food-01-output","Different ways to raise harvest output","Illustrative baseline 100 hectares at 5 tonnes/hectare.",["Baseline","Area +20%","Yield +20%","Both +10%"],[500,600,600,605],"tonnes",ylim=750)
compare("food-02-crush","Oilseed processing yields multiple products","Illustrative 100 tonnes of soybeans entering a process.",[("Oil stream","18 tonnes\nFood and other\napplications"),("Meal stream","78 tonnes\nProtein-rich\nfeed ingredient"),("Other streams","4 tonnes\nOther material and\nprocess differences")],"PDV hypothetical mass allocation; not a measured plant or universal extraction rate.")
bars("food-02-imports","Domestic output and imported soybeans","China, marketing year 2022/23; historical 2024 report vintage.",["Production","Imports"],[20.284,104.5],"million tonnes",foot="USDA FAS Oilseeds and Products Update CH2024-0116; excludes stocks and other balances.",ylim=130)
bars("food-03-water","China's reported water aggregates","Calendar 2024; two different statistical quantities, not an availability balance.",["Total water resources","Reported water consumption"],[3001,592.5],"billion cubic meters",foot="NBS 2024 communiqué; water-resource and use aggregates have different boundaries.",ylim=3750)
compare("food-03-balance","Withdrawal savings are not always water savings","Illustrative matched local crop evapotranspiration under two methods.",[("Original method","100 m³ withdrawn\n60 m³ evapotranspired\n40 m³ returned"),("Upgraded method","75 m³ withdrawn\n60 m³ evapotranspired\n15 m³ returned")],"PDV illustrative local water balance; assuming all return flows recoverable.")
compare("food-04-balance","A commodity balance keeps stock and flow separate","Illustrative annual quantities; supply and accounted uses each sum to 140 million tonnes.",[("Supply","30 opening stock\n100 production\n10 imports"),("Uses & ending stock","110 use\n5 exports + 3 loss\n22 ending stock")],"PDV hypothetical example; not an estimate of Chinese supply or inventories.")
compare("food-04-dimensions","Food security has four dimensions","FAO framework; national output directly captures only a piece of availability.",[("Availability","Enough suitable\nfood exists"),("Access","People can\nobtain it"),("Utilization","Food supports\nnutrition and health"),("Stability","Across time,\nnot just today")],"FAO, An Introduction to the Basic Concepts of Food Security; PDV paraphrase.")
