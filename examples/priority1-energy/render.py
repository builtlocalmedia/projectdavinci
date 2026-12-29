"""Original educational graphics; run python examples/priority1-energy/render.py.
All numerical plots are hypothetical examples defined in corresponding lesson.
No third-party image inputs; Pillow/DejaVu Sans vector drawing primitives.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
OUT = Path(__file__).resolve().parents[2] / 'shared-assets'
W,H=1200,720
BG='#102336'; PANEL='#1d374b'; LINE='#4c6c81'; TXT='#f5f9fc'; MUT='#b9cbd7'
TEAL='#54d4c4'; BLUE='#76a9e8'; AMBER='#ffcb74'; RED='#ff9a94'; GREY='#7e94a8'; DARK='#081c29'
FONTPATH='/usr/share/fonts/truetype/dejavu/DejaVuSans'
def font(size,bold=False): return ImageFont.truetype(FONTPATH+('-Bold.ttf' if bold else '.ttf'),size)
def title(im,d,heading,sub):
    d.text((52,40),heading,font=font(45,True),fill=TXT)
    d.text((54,105),sub,font=font(25),fill=MUT)
def new(heading,sub):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); title(im,d,heading,sub); return im,d
def save(im,name): im.save(OUT/f'p1-energy-{name}.png',optimize=True)
def centered(d,xy,s,size=28,color=TXT,bold=False):
    x,y=xy
    d.multiline_text((x,y),s,font=font(size,bold),fill=color,anchor='mm',align='center',spacing=6)
def rect(d,box,color=PANEL,stroke=LINE,r=18,width=2):
    d.rounded_rectangle(box,radius=r,fill=color,outline=stroke,width=width)
def arrow(d,a,b,color=TEAL,width=5):
    d.line((a,b),fill=color,width=width)
    angle=math.atan2(b[1]-a[1],b[0]-a[0])
    pts=[b]+[(b[0]-20*math.cos(angle)+k*10*math.sin(angle),b[1]-20*math.sin(angle)-k*10*math.cos(angle)) for k in(-1,1)]
    d.polygon(pts,fill=color)
def foot(d,s): d.text((54,659),s,font=font(22),fill=MUT)
def node(d,box,heading,body,color=TEAL):
    rect(d,box); x1,y1,x2,y2=box
    d.rounded_rectangle((x1+10,y1+11,x1+18,y2-11),radius=4,fill=color)
    centered(d,((x1+x2)//2+4,y1+40),heading,28,TXT,True)
    centered(d,((x1+x2)//2+4,y1+105),body,23,MUT)
def flow(name,heading,sub,steps,note):
    im,d=new(heading,sub); n=len(steps)
    if n==4:
        boxes=[(58,178,520,358),(680,178,1142,358),(680,421,1142,601),(58,421,520,601)]
        for i,(head,body) in enumerate(steps): node(d,boxes[i],head,body, [BLUE,TEAL,AMBER,TEAL][i])
        for a,b in [((520,268),(670,268)),((911,358),(911,411)),((680,511),(530,511))]: arrow(d,a,b)
    else:
        x0=58; gap=46; width=(1084-(n-1)*gap)//n
        boxes=[(x0+i*(width+gap),245,x0+i*(width+gap)+width,440) for i in range(n)]
        for i,(head,body) in enumerate(steps): node(d,boxes[i],head,body,[BLUE,TEAL,AMBER,TEAL,BLUE][i])
        for i in range(n-1): arrow(d,(boxes[i][2]+4,342),(boxes[i+1][0]-4,342))
    foot(d,note); save(im,name)
def bars(name,heading,sub,rows,maximum,note):
    im,d=new(heading,sub); n=len(rows); y=190; h=min(86,400//n); step=min(120,400//n+18)
    x=360; bw=750
    for label,val,display,col in rows:
        d.text((54,y+h//2),label,font=font(27,True),fill=TXT,anchor='lm')
        rect(d,(x,y,x+bw,y+h),color=PANEL,stroke=PANEL,r=10)
        npx=max(1,int(bw*val/maximum))
        if val: rect(d,(x,y,x+npx,y+h),color=col,stroke=col,r=min(10,npx//2))
        if npx>170:
            d.text((x+npx-14,y+h//2),display,font=font(30,True),fill=DARK,anchor='rm')
        else:
            d.text((x+npx+12,y+h//2),display,font=font(28,True),fill=TXT,anchor='lm')
        y+=step
    foot(d,note); save(im,name)
def stacks(name,heading,sub,rows,maximum,note):
    im,d=new(heading,sub); x=320; bw=820; n=len(rows); h=94 if n<3 else 73; step=140 if n<3 else 115
    for i,(label,items) in enumerate(rows):
        y=190+i*step
        d.text((55,y+h//2),label,font=font(26,True),fill=TXT,anchor='lm')
        rect(d,(x,y,x+bw,y+h),PANEL,PANEL,r=7)
        xx=x
        for val,lab,col in items:
            w=int(bw*val/maximum)
            d.rectangle((xx,y,xx+w,y+h),fill=col)
            if w>80: centered(d,(xx+w/2,y+h/2),lab,25,DARK,True)
            else: d.text((xx+w/2,y+h+9),lab,font=font(22),fill=TXT,anchor='mt')
            xx+=w
    foot(d,note); save(im,name)
def process_routes(name,heading,sub,rows,note):
    im,d=new(heading,sub)
    for i,(label,first,second,third) in enumerate(rows):
        y=190+i*145
        d.multiline_text((55,y+49),label,font=font(25,True),fill=TXT,anchor='lm',spacing=4)
        for j,t in enumerate([first,second,third]):
            x=270+j*300
            rect(d,(x,y,x+250,y+98))
            centered(d,(x+125,y+49),t,23,[BLUE,TEAL,AMBER][j],True)
            if j<2: arrow(d,(x+255,y+49),(x+292,y+49))
    foot(d,note); save(im,name)
flow('oil-market-chain','The physical petroleum chain','Oil is a flow; inventory is a stock.',[
 ('Extract','Oil leaves\na reservoir'),('Transport + store','Crude inventory\nbuffers timing'),('Refine','Convert crude to\nusable products'),('Distribute','Product inventory\nand end users')],'Conceptual system • no site or capacity data')
bars('oil-market-balance','A small mismatch adds up','Hypothetical daily flows over two 30-day periods',[
 ('Month 1 supply',100,'100',BLUE),('Month 1 use',101,'101',AMBER),('Month 2 supply',102,'102',BLUE),('Month 2 use',100,'100',AMBER)],110,'Million barrels per day • Month 1 stock −30 million; Month 2 +60 million')
# Geological schematic, not a diagram of any actual reservoir.
im,d=new('Oil is stored inside rock','Porosity measures void volume; permeability tracks connection.')
for box,c,lab in [((55,183,1150,274),'#526579','Overburden / seal'),((55,274,1150,349),'#b99d68','Gas-rich zone'),((55,349,1150,465),'#b97948','Oil-rich porous rock'),((55,465,1150,563),'#578aa7','Water-rich zone')]:
    d.rectangle(box,fill=c); d.text((80,(box[1]+box[3])//2),lab,font=font(30,True),fill=DARK,anchor='lm')
for x in range(560,1120,48):
    for y in range(385,460,32):
        d.ellipse((x,y,x+12,y+12),fill='#473e34')
d.line((875,169,875,458),fill=TXT,width=14); d.line((875,169,875,420),fill=DARK,width=6)
arrow(d,(817,414),(862,414),AMBER,6); arrow(d,(932,414),(890,414),AMBER,6)
d.text((898,163),'Well connection',font=font(26,True),fill=TXT)
foot(d,'Idealized sections and pore textures • not a field-specific interpretation'); save(im,'extraction-reservoir')
stacks('extraction-recovery','Oil in place ≠ recovered oil','Two imagined lifetime outcomes from 100 million barrels',[
 ('Base case',[(30,'30 recovered',TEAL),(70,'70 remains',GREY)]),('Alternate',[(35,'35 recovered',TEAL),(65,'65 remains',GREY)])],100,'Million barrels • five additional million recovered; estimates are not proved reserves')
flow('refining-process','A refinery rearranges a mixture','Conversion is distinct from simple separation.',[
 ('Distillation','Separate by\nboiling behavior'),('Conversion','Modify molecule\nsize or structure'),('Treatment','Remove unwanted\ncompounds'),('Blending','Meet fuel\nspecifications')],'Conceptual sequence • real intermediates travel along multiple paths')
bars('refining-margin','A refinery sells a product basket','Hypothetical output from 100 barrels of crude',[
 ('Gasoline • 45 bbl',4050,'$4,050',TEAL),('Diesel • 25 bbl',2500,'$2,500',BLUE),('Jet • 10 bbl',950,'$950',AMBER),('Other • 20 bbl',1000,'$1,000',GREY)],4500,'Revenue $8,500 − crude $7,000 = $1,500 before other costs.')
process_routes('benchmark-links','Different barrels, different routes','The quoted price is not necessarily the delivered cost.',[
 ('WTI-linked','Inland barrel','Land transport','Coastal refinery'),('Brent-linked','Coastal barrel','Marine transport','Coastal refinery')],'Conceptual comparison • both paths require compatible transport and quality')
stacks('benchmark-cost','Compare cost at destination','Fictional prices in US dollars per barrel',[
 ('WTI-linked',[(75,'75 reference',BLUE),(4,'+4',AMBER)]),('Brent-linked',[(80,'80 reference',BLUE),(2,'+2',AMBER)])],90,'Delivered totals: $79 and $82 per barrel • hypothetical, not live quotes.')
flow('opec-mechanism','Policy is not physical output','A target influences the market through realized production.',[
 ('Coordination','Announced\nproduction targets'),('Implementation','Physical output\nand compliance'),('Global market','Supply, demand\nand other producers'),('Revenue','Price × volume\nfeeds incentives')],'Illustrative causal sequence; effects also depend on market expectations.')
bars('opec-cuts','Three measures of a cut','Hypothetical change, million barrels per day',[
 ('Announced target',2,'2.0',BLUE),('Group output',1.5,'1.5',TEAL),('Net world output',1.1,'1.1',AMBER)],2.25,'0.5 already absent before decision; 0.4 offset by outside growth.')
# Simplified line chart
im,d=new('Stock duration depends on release rate','Hypothetical initial reserve: 300 million barrels')
x0,x1,y0,y1=140,1110,552,182
for val in (0,100,200,300):
    y=y0-(y0-y1)*val/300; d.line((x0,y,x1,y),fill=LINE,width=2); d.text((x0-16,y),str(val),font=font(24),fill=MUT,anchor='rm')
for val in (0,75,150,225,300):
    x=x0+(x1-x0)*val/300; d.text((x,y0+27),str(val),font=font(24),fill=MUT,anchor='mm')
d.line((x0,y1,x1,y0),fill=TEAL,width=9); d.line((x0,y1,(x0+x1)//2,y0),fill=AMBER,width=9)
d.text((765,311),'1 million/day',font=font(29,True),fill=TEAL)
d.text((180,473),'2 million/day',font=font(28,True),fill=AMBER)
centered(d,(640,615),'Elapsed days',25,MUT)
foot(d,'Remaining stock, million barrels • constant withdrawals; no replenishment.'); save(im,'spr-duration')
flow('spr-delivery','Stock still needs an outlet','Emergency crude cannot bypass the rest of the fuel system.',[
 ('Reserve','Release oil\nfrom stock'),('Transport','Add to available\ncrude flow'),('Refinery','Manufacture\nfinished fuel'),('Distribution','Supply users\nand industry')],'Conceptual steps • releasable inventory and delivery capacity both matter')
# Rock pore comparison, intentionally schematic.
im,d=new('Connectivity changes recoverability','Conceptual geometry — not a drilling design')
for j,(label,sub) in enumerate([('Connected pores','Fluid moves through linked pathways'),('Tight rock','A well can contact more of the formation')]):
    x=55+j*585; rect(d,(x,176,x+535,590)); centered(d,(x+268,211),label,29,TXT,True)
    for r in range(5):
        for c in range(7):
            xx=x+66+c*65+(r%2)*12; yy=270+r*54
            d.ellipse((xx-17,yy-13,xx+17,yy+13),fill=AMBER if j==0 else GREY)
            if j==0 and c<6: d.line((xx+17,yy,xx+48,yy),fill=AMBER,width=8)
    if j:
        d.line((x+39,391,x+496,391),fill=TEAL,width=11); d.line((x+39,246,x+39,391),fill=TEAL,width=11)
        for k in range(4):
            xx=x+117+k*112; d.line((xx-38,338,xx,391,xx+29,445),fill=TEAL,width=6)
    centered(d,(x+268,552),sub,20,MUT)
foot(d,'Pore drawings are symbolic; flow depends on the rock and fluid.'); save(im,'shale-geology')
stacks('shale-treadmill','Legacy decline consumes growth','Fictional production rate snapshots in thousand barrels/day',[
 ('Start',[(100,'100 legacy',BLUE)]),('Year end',[(80,'80 legacy',BLUE),(25,'25 new',TEAL)])],110,'Net growth: 105 − 100 = 5 thousand barrels/day • not cumulative annual volume.')
flow('gas-production','Make gas fit a pipeline','Raw gas contains multiple components with different uses.',[
 ('Wellhead','Recover raw\ngas mixture'),('Gathering','Move to\nprocessing'),('Treatment','Separate liquids\nand impurities'),('Delivery','Dry gas to pipe;\nliquids sold apart')],'Conceptual flow • plant sequence varies by incoming composition')
bars('gas-heating','Equal volume, unequal energy','Both fictional shipments measure 1,000 standardized Mcf',[
 ('Shipment A',1000,'1,000 MMBtu',BLUE),('Shipment B',1050,'1,050 MMBtu',TEAL)],1150,'At $3.80/MMBtu: $3,800 versus $3,990 • assumed heating values')
flow('lng-chain','LNG makes gas shippable','About 600 gas volumes become one liquid volume.',[
 ('Pipeline gas','Treated gas\narrives'),('Liquefaction','Refrigerate to\nabout −162°C'),('Shipping','Insulated\nliquid cargo'),('Regasification','Warm for\nreceiving network')],'Conceptual LNG system • approximate ratio and temperature from EIA')
bars('lng-energy','The energy shrinks along the chain','Imagined self-powered chain, units of gas energy',[
 ('Feed',100,'100',BLUE),('Loaded LNG',90,'90',TEAL),('Delivered',87,'87',TEAL)],105,'Ten units liquefaction + three shipping/receiving = thirteen units deducted.')
im,d=new('Three scales of gas delivery','Storage and large customers connect to bulk transmission.')
for box,heading,body,col in [((55,184,350,365),'Gather','Wells to\ntreatment',BLUE),((450,184,750,365),'Transmit','Bulk gas between\nmarkets',TEAL),((850,184,1145,365),'Distribute','Gas to buildings\nand small users',AMBER),((450,448,750,610),'Storage','Seasonal inventory',BLUE)]:
    node(d,box,heading,body,col)
arrow(d,(350,270),(440,270)); arrow(d,(750,270),(840,270))
arrow(d,(575,365),(575,438),BLUE); arrow(d,(625,448),(625,375),BLUE)
foot(d,'Conceptual network • large industry may connect directly to transmission.')
save(im,'pipeline-network')
stacks('pipeline-balance','A buffer is not unlimited supply','Imagined daily demand: 100 gas volume units',[
 ('Demand',[(100,'100 requested',BLUE)]),('Coverage',[(80,'80 incoming',TEAL),(10,'10',AMBER),(10,'10',RED)])],100,'Amber: usable linepack; red: unmet volume • fictional daily balance.')
process_routes('coal-routes','Three pathways to steel','Different routes need different inputs and energy services.',[
 ('Integrated','Ore + coke','Blast furnace','Oxygen furnace'),('Recycled','Scrap metal','Electric arc\nfurnace','Steel'),('Direct\nreduction','Ore +\nreducing gas','Direct\nreduced iron','Electric arc\nfurnace')],'Conceptual routes • steel finishing and other material inputs omitted')
stacks('coal-mass','Iron is chemically bound to oxygen','Idealized pure Fe₂O₃ mass balance using rounded atomic masses',[
 ('160 t hematite',[(112,'112 t iron',TEAL),(48,'48 t oxygen',AMBER)])],160,'Oxygen leaves in reaction products • actual ore has impurities and losses.')
process_routes('hydrogen-pathways','Hydrogen must be manufactured','The production route determines part of the emissions burden.',[
 ('Fossil route','Fuel + reactants','Conversion','Hydrogen + CO₂'),('Electrolysis','Power + water','Electrolyzer','Hydrogen + O₂')],'Simplified pathways • downstream delivery and lifecycle emissions vary.')
stacks('hydrogen-cost','Cheaper power can cost more per kg','Invented electricity and fixed annual costs, US dollars per kilogram',[
 ('8,000 hours',[(2,'$2.00 power',BLUE),(.625,'$0.625',AMBER)]),('2,000 hours',[(1,'$1.00',BLUE),(2.5,'$2.50 fixed',AMBER)])],4,'Totals: $2.625/kg vs $3.50/kg. Amber = fixed cost; water and other costs omitted.')
# Water basin partition diagram: branches explicitly show returned and consumed flow.
im,d=new('Withdrawal is not consumption','Some water returns to the basin; some is no longer available.')
node(d,(55,250,350,440),'River / aquifer','Withdrawal\nfrom a source',BLUE)
node(d,(465,250,760,440),'Use','City, crops\nor industry',TEAL)
node(d,(870,170,1144,344),'Consumption','Evaporation or\nincorporation',AMBER)
node(d,(870,402,1144,576),'Return flow','May differ in\nquality or timing',BLUE)
arrow(d,(350,340),(455,340)); arrow(d,(760,310),(860,260),AMBER); arrow(d,(760,380),(860,485),BLUE)
d.line((1008,576,1008,612,205,612,205,450),fill=BLUE,width=5)
arrow(d,(205,612),(205,450),BLUE)
foot(d,'Conceptual water accounting • quantity, quality and timing all matter.'); save(im,'water-cycle')
stacks('water-timing','A reservoir redistributes seasonal flow','Fictional downstream volumes over one year',[
 ('Before',[(80,'80 wet season',BLUE),(20,'20 dry',TEAL)]),('After',[(55,'55 wet season',BLUE),(40,'40 dry',TEAL),(5,'5',AMBER)])],100,'Annual downstream volume 100 → 95; five evaporate (amber).')
