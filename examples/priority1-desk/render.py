"""Reproducible original PDV lesson visuals; no third-party images or chart data.
Run: python examples/priority1-desk/render.py (requires Pillow).
Each chart includes units and illustrative/historical status.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from math import ceil
import textwrap

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
W=1040
BG='#F5F4EF'; INK='#182D3D'; MUTED='#465E6D'; BLUE='#176E8C'; TEAL='#207B70'; RUST='#A54C36'; LINE='#C6D0CF'; WHITE='#FFFFFF'; GOLD='#B5771F'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n,b=False): return ImageFont.truetype(BOLD if b else REG,n)
def wrap(d,s,size,width,b=False):
    words=s.split(); rows=[]; cur=''
    for word in words:
        test=(cur+' '+word).strip()
        if cur and d.textlength(test,font=font(size,b))>width:
            rows.append(cur); cur=word
        else: cur=test
    if cur: rows.append(cur)
    return rows
def lines(d,s,x,y,size,width,color=INK,b=False,gap=8):
    rows=wrap(d,s,size,width,b)
    for row in rows:
        d.text((x,y),row,font=font(size,b),fill=color)
        y+=size+gap
    return y
def canvas(title,sub,height):
    im=Image.new('RGB',(W,height),BG); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,12),fill=BLUE)
    y=lines(d,title,44,35,46,W-88,INK,True,8)
    y=lines(d,sub,44,y+10,31,W-88,MUTED,False,8)
    d.line((44,y+12,W-44,y+12),fill=LINE,width=3)
    return im,d,y+36
def save(im,name):
    im.save(OUT/f'p1-desk-{name}.png',optimize=True)
def arrow(d,x,y,dy=32):
    d.line((x,y,x,y+dy),fill=BLUE,width=5)
    d.polygon([(x-12,y+dy-6),(x+12,y+dy-6),(x,y+dy+10)],fill=BLUE)
def flow(name,title,sub,stages,foot=''):
    # Each step combines the process with the key conceptual annotation.
    im,d,y=canvas(title,sub,200+len(stages)*144+120)
    for i,(a,b) in enumerate(stages):
        d.rounded_rectangle((75,y,965,y+107),radius=16,fill=WHITE,outline=LINE,width=3)
        d.rounded_rectangle((75,y,92,y+107),radius=7,fill=TEAL if i==len(stages)-1 else BLUE)
        d.text((115,y+11),a,font=font(34,True),fill=INK)
        lines(d,b,115,y+57,27,820,MUTED,False,5)
        y+=107
        if i<len(stages)-1:
            arrow(d,520,y+4,25); y+=37
    if foot: y=lines(d,foot,75,y+20,29,890,MUTED)
    im=im.crop((0,0,W,min(im.height,y+45))); save(im,name)
def bars(name,title,sub,items,foot='',vmax=None):
    # All bars start at a single zero baseline; signed values diverge.
    # Each tuple label, value, display string, semantic color.
    neg=min(0,min(v for _,v,_,_ in items))
    pos=max(0,max(v for _,v,_,_ in items),vmax or 0)
    if neg==pos: pos=1
    im,d,y=canvas(title,sub,215+len(items)*112+130)
    x0,x1=70,970
    zero=x0+(-neg)/(pos-neg)*(x1-x0)
    y0=y+42
    for lab,v,disp,col in items:
        d.text((70,y),lab,font=font(31,True),fill=INK)
        tw=d.textlength(disp,font=font(31,True))
        d.text((970-tw,y),disp,font=font(31,True),fill=INK)
        d.rounded_rectangle((x0,y+51,x1,y+77),radius=9,fill='#DEE5E3')
        ex=x0+(v-neg)/(pos-neg)*(x1-x0)
        if abs(ex-zero)>1: d.rounded_rectangle((min(zero,ex),y+51,max(zero,ex),y+77),radius=7,fill=col)
        d.line((zero,y+46,zero,y+82),fill=INK,width=3)
        y+=112
    if foot: y=lines(d,foot,70,y-2,29,900,MUTED)
    im=im.crop((0,0,W,min(im.height,y+42))); save(im,name)
def chart(name,title,sub,labels,vals,unit,foot):
    im,d,y=canvas(title,sub,700)
    ymin=min(vals); ymax=max(vals)
    # Explicit axis values and scaled span; no implicit zero.
    spread=max(ymax-ymin,0.01); lo=ymin-spread*.15; hi=ymax+spread*.25
    if lo<0 and min(vals)==0: lo=0
    x0,x1=155,930; top=y+22; bottom=y+330
    for i in range(5):
        v=lo+(hi-lo)*i/4; yy=bottom-(v-lo)/(hi-lo)*(bottom-top)
        d.line((x0,yy,x1,yy),fill=LINE,width=2)
        lab=f'{v:.2f}' if max(vals)<100 else f'{v:.0f}'
        d.text((x0-12-d.textlength(lab,font=font(26)),yy-15),lab,font=font(26),fill=MUTED)
    coords=[]
    for i,v in enumerate(vals):
        x=x0+(x1-x0)*i/(len(vals)-1); yy=bottom-(v-lo)/(hi-lo)*(bottom-top); coords.append((x,yy))
        lab=labels[i]; d.text((x-d.textlength(lab,font=font(29,True))/2,bottom+15),lab,font=font(29,True),fill=INK)
    d.line(coords,fill=BLUE,width=8)
    for i,(x,yy) in enumerate(coords):
        d.ellipse((x-10,yy-10,x+10,yy+10),fill=BLUE,outline=WHITE,width=2)
        s=f'{vals[i]:g}'; d.text((x-d.textlength(s,font=font(30,True))/2,yy-48),s,font=font(30,True),fill=INK)
    d.text((70,bottom+65),unit,font=font(28),fill=MUTED)
    yy=lines(d,foot,70,bottom+107,29,900,MUTED)
    save(im.crop((0,0,W,min(im.height,yy+38))),name)
def B(n,t,s,a,f='',m=None): bars(n,t,s,a,f,m)
def F(n,t,s,a,f=''): flow(n,t,s,a,f)
def C(n,t,s,l,v,u,f): chart(n,t,s,l,v,u,f)
# Physical commodity desk.
F('01-chain','A merchant joins physical markets','Schematic: grain and payment obligations',[
 ('Grower','Sells qualifying wheat at the agreed loading point.'),
 ('Merchant','Receives, grades, finances and schedules transport.'),
 ('Mill','Accepts qualifying grain within the contracted window.')],
 'Grain moves downstream; payments and credit obligations move upstream.')
B('01-economics','From spread to contribution','Illustrative cents per bushel',[
 ('Gross spread',55,'55¢',BLUE),('Freight',22,'22¢',RUST),('Handling',8,'8¢',RUST),('Financing',5,'5¢',RUST),('Risk allowance',7,'7¢',RUST),('Remainder',13,'13¢',TEAL)],
 '55 − 22 − 8 − 5 − 7 = 13¢ before fixed overhead.')
F('02-clearing','Two linked but distinct ledgers','Exchange clearing and physical inventory',[
 ('Long futures','Gains when futures prices rise.'),
 ('Clearinghouse','Manages collateral and settlement obligations.'),
 ('Short futures','Gains when futures prices fall.'),
 ('Physical merchant','Separately holds wheat and delivery obligations.')],
 'Closing financial exposure does not sell the wheat.')
B('02-payoff','A futures position is symmetric','Illustrative 100,000 bushels; $ thousands',[
 ('Price falls: long',-50,'−$50k',RUST),('Price falls: short',50,'+$50k',TEAL),('Price rises: long',50,'+$50k',TEAL),('Price rises: short',-50,'−$50k',RUST)],
 'A 50¢ per bushel move changes position value by $50,000.')
F('03-chain','A cash price has a location','Illustrative physical quotation chain',[
 ('Elevator bid: $5.60/bu','Grain acquired at origin.'),
 ('Movement and handling','Freight, care and financing add cost.'),
 ('Mill: $6.15/bu delivered','Buyer prices the delivered grain.')],
 'Quotes at origin and destination are not interchangeable.')
B('03-routes','A higher price can pay less','Illustrative contribution after listed costs, $/bu',[
 ('Nearby sale $6.15',6.15,'$6.15',BLUE),('Nearby cost $5.95',5.95,'$5.95',RUST),('Nearby remainder',.20,'$0.20',TEAL),
 ('Far sale $6.18',6.18,'$6.18',BLUE),('Far cost $6.07',6.07,'$6.07',RUST),('Far remainder',.11,'$0.11',TEAL)],
 'Same grain; route costs reverse the apparent ranking.')
F('04-timing','A forward contract spans time','Illustrative three-month delivery commitment',[
 ('Today: agreement','Price, grade, volume and delivery window set.'),
 ('Before delivery','Merchant aligns storage, freight and quality.'),
 ('Month 3: delivery','Inspection and contractual acceptance.'),
 ('Payment','Timing and amount follow the negotiated terms.')])
B('04-prices','The price commitment stays fixed','Illustrative purchase cost for 100,000 bushels',[
 ('Forward in either scenario',560,'$560k',BLUE),('Prompt if price rises',630,'$630k',RUST),('Prompt if price falls',500,'$500k',TEAL)],
 'Opportunity comparison, not a separate settlement.')
C('05-curve','Contango: later is higher','Illustrative wheat curve at one observation time',['Dec','Mar','Jun'],[5.60,5.78,5.92],'USD per bushel','The horizontal axis is contract month, not elapsed time.')
B('05-carry','An 18¢ spread leaves little','Illustrative 100,000-bushel carry, USD',[
 ('Spread',18000,'$18,000',BLUE),('Interest',8400,'$8,400',RUST),('Storage',6000,'$6,000',RUST),('Handling',2000,'$2,000',RUST),('Residual',1600,'$1,600',TEAL)],
 'Additional carry can erase the projected contribution.')
C('06-curve','Backwardation: prompt premium','Illustrative wheat curve at one observation time',['Dec','Mar','Jun'],[6.30,6.00,5.85],'USD per bushel','Prompt inventory has immediate operational usefulness.')
B('06-decision','The opportunity cost of waiting','Illustrative 100,000-bushel cash realization',[
 ('Sell now',630000,'$630,000',BLUE),('Later gross sale',600000,'$600,000',BLUE),('Later after carry',583600,'$583,600',RUST)],
 'Later cash after listed carry is $46,400 lower.')
B('07-cost','Inventory has a carrying cost','Illustrative 6 months, USD',[
 ('Original inventory',10000,'$10,000',BLUE),('Financing',250,'$250',RUST),('Warehouse and care',90,'$90',RUST),('Break-even realization',10340,'$10,340',TEAL)],
 'Simple annual interest of 5% applied for half a year.')
B('07-sensitivity','Funding changes the hurdle','Illustrative six-month full-carry break-even',[
 ('3% annual interest',10240,'$10,240',BLUE),('5% annual interest',10340,'$10,340',BLUE),('8% annual interest',10490,'$10,490',RUST)],
 'Zero-based bars: underlying inventory remains $10,000.')
F('08-exposure','Hedges oppose the exposure','Physical risk and financial response',[
 ('Inventory owner','Cash-price fall harms inventory value.'),
 ('Short futures','Futures-price fall produces gain.'),
 ('Unpriced buyer','Cash-price rise increases input cost.'),
 ('Long futures','Futures-price rise produces gain.')],
 'The two prices need not change by the same amount.')
B('08-hedge','A partial hedge leaves exposure','Illustrative 70% hedge, falling markets; USD',[
 ('Physical change',-50000,'−$50,000',RUST),('Futures change',35000,'+$35,000',TEAL),('Combined move',-15000,'−$15,000',RUST)],
 'At a parallel 50¢ rise instead, every sign reverses.')
B('09-basis','Cash weakens relative to futures','Illustrative basis = cash minus futures, $/bu',[
 ('At hedge: $5.80 − $6.00',-.20,'−$0.20',BLUE),('At sale: $4.85 − $5.20',-.35,'−$0.35',RUST)],
 'Basis weakens by 15¢; a short hedge leaves this exposure.')
B('09-realization','Reconcile the effective sale','Illustrative dollars per bushel',[
 ('Physical realization',4.85,'$4.85',BLUE),('Short futures gain',.80,'$0.80',TEAL),('Effective sale',5.65,'$5.65',TEAL),('Initial cash valuation',5.80,'$5.80',BLUE)],
 'Net proceeds = initial futures price + final basis.')
B('10-value','Economic offset, not cash offset','Illustrative $7 rise × 100,000 barrels',[
 ('Inventory market value',700000,'+$700,000',TEAL),('Short futures value',-700000,'−$700,000',RUST),('Combined price move',0,'$0',BLUE)],
 'Basis, fees and financing excluded.')
B('10-cash','Cash leaves before oil is sold','Illustrative daily settlement, USD',[
 ('Day 1: $70 → $73',-300000,'−$300,000',RUST),('Day 2: $73 → $75',-200000,'−$200,000',RUST),('Day 3: $75 → $77',-200000,'−$200,000',RUST),('Cumulative requirement',-700000,'−$700,000',RUST)],
 'Initial margin and potential additional collateral are excluded.')
# Oil, LNG and freight.
F('11-chain','The crude market is a network','Schematic physical pricing points',[
 ('Production and gathering','Crude grade and local outlet matter.'),
 ('Inland hub','Storage and pipeline access shape price.'),
 ('Coastal or inland refinery','Crude grade, delivery and processing fit.'),
 ('Products market','Gasoline and distillate have distinct demand.')])
C('11-inventory','A flow gap accumulates','Illustrative excess supply: 1 million barrels/day',['Day 0','Day 5','Day 10'],[0,5,10],'Million barrels of cumulative imbalance','Actual inventory depends on production, use and transport adjustments.')
B('12-2011','Inland and seaborne diverged','2011 annual average spot prices, USD/barrel (EIA)',[
 ('Cushing WTI',94.87,'$94.87',BLUE),('Brent',111.26,'$111.26',TEAL)],
 'Brent premium: $16.39. EIA identified inland transport bottlenecks.')
B('12-netbacks','Capacity changes the netback','Illustrative USD per barrel; common destination $76',[
 ('Inland acquisition',71,'$71',BLUE),('Pipeline netback: $76 − $3',73,'$73',TEAL),('Alternative netback: $76 − $7',69,'$69',RUST)],
 'If pipeline space is unavailable, the $69 alternative loses $2.')
F('13-complex','Brent is a pricing institution','Schematic: related, nonidentical markets',[
 ('Eligible physical streams','North Sea grades and eligible Midland WTI.'),
 ('Physical price assessment','Defined timing, quality and delivery conventions.'),
 ('Cargo formula','Reference benchmark plus negotiated differential.'),
 ('ICE Brent futures','Related standardized price exposure.')])
B('13-cargo','The origin discount can mislead','Illustrative delivered crude, USD/barrel',[
 ('Cargo A: delivered',81.40,'$81.40',TEAL),('Cargo B: origin',79.40,'$79.40',BLUE),('Cargo B: after $2.50 freight',81.90,'$81.90',RUST)],
 'With comparable delivery terms, B costs $0.50 more.')
F('14-process','Model the conversion margin','Illustrative 3:2:1 crack-spread recipe',[
 ('3 barrels crude','Feedstock cost at compatible price reference.'),
 ('Refinery','Processes and separates crude into products.'),
 ('2 barrels gasoline','Modeled output, priced in $/barrel.'),
 ('1 barrel distillate','Modeled output, priced in $/barrel.')],
 'This is a pricing model, not a refinery yield guarantee.')
B('14-crack','Compare revenue with crude cost','Illustrative three-barrel bundle, USD',[
 ('Modeled products',312.90,'$312.90',BLUE),('Three barrels crude',240,'$240.00',RUST),('Gross spread',72.90,'$72.90',TEAL)],
 'Divide $72.90 by three input barrels = $24.30 per barrel.')
F('15-network','Gas prices follow a network','Schematic local basis and benchmark price',[
 ('Hub benchmark','Connected supply and trading location.'),
 ('Pipeline link','Capacity and transport rights matter.'),
 ('Regional delivery','Local scarcity can increase differential.'),
 ('Generator or factory','Requires actual delivered fuel.')])
B('15-basis','Hub and local price move apart','Illustrative USD per MMBtu',[
 ('Initial hub',3,'$3.00',BLUE),('Initial delivered',3.40,'$3.40',TEAL),('Stressed hub',4,'$4.00',BLUE),('Stressed delivered',7,'$7.00',RUST)],
 'Local differential rises from $0.40 to $3.00.')
F('16-chain','LNG connects distant gas systems','Schematic chain: capacity is required at every link',[
 ('Pipeline feedgas','Treated gas enters liquefaction facility.'),
 ('Liquefaction and storage','Cooling creates compact liquid cargo.'),
 ('LNG carrier','Specialized insulated tanks cross the ocean.'),
 ('Regasification','Receiving terminal returns LNG to pipeline gas.')])
B('16-netbacks','Highest destination price can lose','Illustrative USD per MMBtu',[
 ('Asia delivered value',12,'$12.00',BLUE),('Asia after $2.30 cost',9.70,'$9.70',TEAL),('Europe delivered value',10.80,'$10.80',BLUE),('Europe after $0.80 cost',10,'$10.00',TEAL)],
 'Europe netback exceeds Asia by $0.30, under equal-term assumptions.')
F('17-classes','Three dry-bulk vessel segments','Baltic Dry Index time-charter components',[
 ('Capesize','Large bulk cargo and suitable port constraints.'),
 ('Panamax','Different ship specifications and route markets.'),
 ('Supramax','Another capacity class with distinct employment.')],
 'Not container, oil tanker or LNG carrier rates.')
B('17-weights','What the BDI weights','Baltic Exchange published composition; percent',[
 ('Capesize',40,'40%',BLUE),('Panamax',30,'30%',TEAL),('Supramax',30,'30%',GOLD)],
 'Weights of time-charter averages, not shares of cargo or fleet.',100)
F('18-ledgers','Freight price versus vessel access','Two contracts serve different purposes',[
 ('Physical exporter','Requires a suitable ship and actual journey.'),
 ('Physical charter','Creates transport obligations under agreed terms.'),
 ('Financial FFA','Creates exposure to freight index settlement.'),
 ('Cash settlement','Financial gain or loss; no ship is delivered.')])
B('18-ffa','The freight hedge leaves basis','Illustrative 20-day exposure in USD',[
 ('Actual charter hire',520000,'$520,000',RUST),('Financial gain',120000,'$120,000',TEAL),('Effective cost',400000,'$400,000',BLUE),('Original reference',360000,'$360,000',BLUE)],
 'Residual $40,000 = 20 days × $2,000/day.')
F('19-charters','Charter responsibilities differ','Common patterns; the agreement controls',[
 ('Voyage charter','Owner commonly pays included voyage expenses.'),
 ('Time charter','Owner runs ship; charterer directs commercial use.'),
 ('Bareboat charter','Charterer takes greater operational responsibility.')],
 'Specific costs and risks are negotiated in the charter party.')
B('19-tce','Extra days reduce daily earnings','Illustrative USD/day; fixed voyage contribution $600k',[
 ('30-day cycle',20000,'$20,000',TEAL),('Comparison hire',19000,'$19,000',BLUE),('35-day cycle',600000/35,'$17,143',RUST)],
 'TCE = voyage contribution divided by relevant voyage days.')
# Non-sequential and parallel relationships must not be illustrated as one flow.
def card(d,x,y,w,h,a,b,col=BLUE):
    d.rounded_rectangle((x,y,x+w,y+h),radius=18,fill=WHITE,outline=LINE,width=3)
    d.rounded_rectangle((x,y,x+12,y+h),radius=6,fill=col)
    ty=lines(d,a,x+25,y+12,33,w-50,INK,True,6)
    by=lines(d,b,x+25,ty+8,29,w-50,MUTED,False,5)
    assert by<=y+h+10,(a,by,y+h)
def diagram(name,title,sub,layout,foot):
    im,d,y=canvas(title,sub,950)
    end=layout(d,y)
    yy=lines(d,foot,55,end+20,30,930,MUTED)
    save(im.crop((0,0,W,yy+40)),name)
def clearing_layout(d,y):
    card(d,55,y,440,150,'Long futures','Gains when the benchmark rises.',TEAL)
    card(d,545,y,440,150,'Short futures','Gains when the benchmark falls.',TEAL)
    d.line((275,y+150,275,y+182,520,y+182,765,y+182,765,y+150),fill=BLUE,width=5)
    arrow(d,520,y+182,32)
    card(d,240,y+230,560,145,'Clearinghouse','Manages collateral and settlement.')
    d.line((55,y+400,985,y+400),fill=LINE,width=4)
    card(d,55,y+423,930,112,'Separate physical ledger','Merchant holds wheat and makes actual delivery.',GOLD)
    return y+535
diagram('02-clearing','Two linked but distinct ledgers','Exchange clearing versus physical inventory',clearing_layout,'Offsetting a futures position does not sell or deliver the actual wheat.')
def exposure_layout(d,y):
    card(d,55,y,440,170,'Inventory owner','Cash-price fall harms inventory value.')
    card(d,545,y,440,170,'Unpriced buyer','Cash-price rise increases input cost.')
    arrow(d,275,y+174,35); arrow(d,765,y+174,35)
    card(d,55,y+224,440,150,'Short futures','Futures-price fall produces gain.',TEAL)
    card(d,545,y+224,440,150,'Long futures','Futures-price rise produces gain.',TEAL)
    return y+374
diagram('08-exposure','Hedges oppose the exposure','Two alternative physical risks and financial offsets',exposure_layout,'The physical and benchmark prices need not move by the same amount.')
def complex_layout(d,y):
    card(d,55,y,930,110,'Eligible physical supply','North Sea grades and eligible Midland WTI.')
    arrow(d,520,y+114,32)
    card(d,55,y+160,930,110,'Physical price assessment','Defined timing, grade and delivery conventions.')
    d.line((520,y+270,520,y+300,275,y+300,765,y+300),fill=BLUE,width=5)
    arrow(d,275,y+300,35); arrow(d,765,y+300,35)
    card(d,55,y+352,440,170,'Cargo formula','Reference price plus grade or delivery differential.',TEAL)
    card(d,545,y+352,440,170,'ICE Brent futures','Related standardized price exposure.',TEAL)
    return y+522
diagram('13-complex','Brent is a pricing institution','Schematic: connected pricing markets, not identical instruments',complex_layout,'A physical assessment and an exchange futures contract have different terms.')
def crack_layout(d,y):
    card(d,55,y,930,105,'3 barrels of crude','Feedstock priced in dollars per barrel.')
    arrow(d,520,y+109,32)
    card(d,55,y+156,930,105,'Refinery','Processing and separation produce multiple streams.')
    d.line((520,y+261,520,y+292,275,y+292,765,y+292),fill=BLUE,width=5)
    arrow(d,275,y+292,30); arrow(d,765,y+292,30)
    card(d,55,y+338,440,150,'2 barrels gasoline','Modeled output, $/barrel.',TEAL)
    card(d,545,y+338,440,150,'1 barrel distillate','Modeled output, $/barrel.',TEAL)
    return y+488
diagram('14-process','Model the conversion margin','Illustrative 3:2:1 crack-spread recipe',crack_layout,'This is a pricing model, not a refinery yield guarantee.')
def relative_card(d,x,y,w,h,a,b,c):
    card(d,x,y,w,h,a,b,c)
def classes_layout(d,y):
    card(d,55,y,930,110,'Capesize','Large bulk cargo and suitable port constraints.',BLUE)
    card(d,55,y+130,930,110,'Panamax','Different ship specifications and route markets.',TEAL)
    card(d,55,y+260,930,110,'Supramax','Another capacity class with distinct employment.',GOLD)
    return y+370
diagram('17-classes','Three dry-bulk vessel segments','Baltic Dry Index time-charter components',classes_layout,'These are not the container, oil tanker or LNG carrier markets.')
def ffa_layout(d,y):
    card(d,55,y,440,164,'Physical charter','Reserves transport under negotiated terms.')
    card(d,545,y,440,164,'Financial FFA','Exposure to a defined freight index.')
    arrow(d,275,y+168,35); arrow(d,765,y+168,35)
    card(d,55,y+218,440,170,'Actual voyage','Ship, cargo, dates and delivery performance.',TEAL)
    card(d,545,y+218,440,170,'Cash settlement','Financial gain or loss; no ship delivered.',TEAL)
    return y+388
diagram('18-ledgers','Freight price versus vessel access','Two parallel contracts with distinct outcomes',ffa_layout,'An index hedge cannot supply vessel capacity.')
def charter_layout(d,y):
    card(d,55,y,930,145,'Voyage charter','Owner commonly operates ship and pays included voyage expenses.')
    card(d,55,y+165,930,145,'Time charter','Owner runs ship; charterer directs permitted commercial use.',TEAL)
    card(d,55,y+330,930,145,'Bareboat charter','Charterer takes greater operational responsibility.',GOLD)
    return y+475
diagram('19-charters','Charter responsibilities differ','Common contractual patterns; not an operational sequence',charter_layout,'Specific costs and risks are negotiated in the charter party.')
