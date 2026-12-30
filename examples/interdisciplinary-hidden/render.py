"""Original instructional figures. Run from any directory with Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import textwrap
ROOT=Path(__file__).resolve().parents[2]/'shared-assets'
W,H=1000,900
BG='#f9f6ef'; INK='#172e3d'; MUTED='#526574'; BLUE='#286888'; TEAL='#19766c'; AMBER='#bd6633'; LIGHT='#dce7e6'; WHITE='#ffffff'; GRID='#cbd5d6'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(s,b=False): return ImageFont.truetype(BOLD if b else FONT,s)
def put(d,x,y,s,size=32,color=INK,b=False,anchor=None):
    d.text((x,y),s,font=font(size,b),fill=color,anchor=anchor)
def wrap(d,text,x,y,width,size=30,color=INK,b=False,gap=8):
    f=font(size,b); words=text.split(); line=''; lines=[]
    for w in words:
        test=' '.join([line,w]).strip()
        if d.textlength(test,font=f)>width and line: lines.append(line); line=w
        else: line=test
    if line: lines.append(line)
    for line in lines:
        put(d,x,y,line,size,color,b); y+=size+gap
    return y
def start(title,subtitle):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,12),fill=TEAL)
    y=wrap(d,title,56,40,888,45,INK,True,7)
    y=wrap(d,subtitle,56,y+13,888,28,MUTED,False,5)
    d.line((56,y+17,944,y+17),fill=GRID,width=2)
    return im,d,y+43
def foot(d,t):
    d.line((56,804,944,804),fill=GRID,width=2)
    wrap(d,t,56,821,888,24,MUTED,gap=5)
def save(im,key): im.save(ROOT/f'id-hidden-{key}.png',optimize=True)
def rect(d,x,y,w,h,fill,head,body=None):
    d.rounded_rectangle((x,y,x+w,y+h),radius=20,fill=fill)
    put(d,x+20,y+16,head,34,WHITE,True)
    if body: wrap(d,body,x+20,y+62,w-40,28,WHITE,gap=5)
def arrow(d,x1,y1,x2,y2,color=MUTED):
    d.line((x1,y1,x2,y2),fill=color,width=7)
    if x1==x2:
        s=1 if y2>y1 else -1; d.polygon([(x2,y2),(x2-14,y2-s*19),(x2+14,y2-s*19)],fill=color)
    else:
        s=1 if x2>x1 else -1; d.polygon([(x2,y2),(x2-s*19,y2-14),(x2-s*19,y2+14)],fill=color)
def bar(d,x,y,maxw,v,maxv,fill,h=42):
    d.rounded_rectangle((x,y,x+maxw,y+h),radius=8,fill=LIGHT)
    d.rounded_rectangle((x,y,x+maxw*v/maxv,y+h),radius=8,fill=fill)
# 001 conceptual
im,d,y=start('Two journeys, shared health','Conventional surface-water and wastewater treatment; conceptual, not a plant design.')
rect(d,56,205,888,110,BLUE,'Drinking water','Source protection → treatment → safe supply')
arrow(d,500,315,500,353)
rect(d,56,353,888,110,'#405867','Homes and businesses','Water use creates demand and wastewater')
arrow(d,500,463,500,505)
rect(d,56,505,888,110,TEAL,'Wastewater','Sewer collection → treatment')
arrow(d,500,615,500,657)
rect(d,56,657,888,110,TEAL,'Treated return','Reduces pollution in shared receiving environments')
foot(d,'Typical barriers vary with source-water quality and discharge requirements. Based on EPA and CDC teaching references.')
save(im,'001-barriers')
# 001 balance
im,d,y=start('Where 15,000 m³/day goes','Hypothetical residential water balance • 100,000 residents × 150 liters/day')
put(d,56,205,'Water delivered',35,INK,True)
bar(d,56,260,888,15000,15000,BLUE,82);put(d,76,298,'15,000 m³/day',39,WHITE,True,anchor='lm')
arrow(d,500,350,500,412); put(d,56,420,'Two output pathways',33,INK,True)
d.rounded_rectangle((56,477,766,557),radius=8,fill=TEAL); d.rounded_rectangle((766,477,944,557),radius=8,fill=AMBER)
put(d,76,517,'12,000',34,WHITE,True,anchor='lm'); put(d,855,517,'3,000',32,WHITE,True,anchor='mm')
rect(d,56,600,540,145,TEAL,'80% via sewer','12,000 m³/day to wastewater treatment')
rect(d,618,600,326,145,AMBER,'20% other','3,000 m³/day via other pathways')
foot(d,'Illustrative split only. Excludes businesses, leaks before delivery, rainfall, sewer infiltration and storage changes.')
save(im,'001-balance')
# 002 energy
im,d,y=start('The water–energy connection','Hypothetical aggregate service electricity • same residential volumes as lesson 1')
for k,(label,formula,val,col) in enumerate([('Water supply','15,000 m³/day × 0.6 kWh/m³',9000,BLUE),('Wastewater service','12,000 m³/day × 0.4 kWh/m³',4800,TEAL)]):
    top=210+k*200; put(d,56,top,label,36,INK,True);put(d,56,top+50,formula,30,MUTED)
    bar(d,56,top+92,888,val,9000,col,62);put(d,76,top+123,f'{val:,} kWh/day',32,WHITE,True,anchor='lm')
rect(d,56,625,888,128,'#405867','Combined: 13,800 kWh/day','At $0.10/kWh × 365 days = $503,700/year')
foot(d,'Assumed constant demand, energy intensity and tariff; excludes power-demand charges and on-site generation.')
save(im,'002-energy')
# 002 recovery
im,d,y=start('Chemical energy in organic waste','Conceptual anaerobic digestion and energy recovery; not a process specification.')
rect(d,56,195,888,120,BLUE,'Organic material','Wastewater solids and suitable organic waste')
arrow(d,500,315,500,353); rect(d,56,353,888,118,'#405867','Anaerobic digestion','Microorganisms transform organic material without oxygen')
arrow(d,266,471,266,513);arrow(d,734,471,734,513)
rect(d,56,513,420,125,TEAL,'Biogas','Contains methane, a fuel');rect(d,524,513,420,125,AMBER,'Residual material','Further management')
arrow(d,266,638,266,674);rect(d,56,674,888,104,TEAL,'Energy conversion','Usable electricity and heat + conversion losses')
foot(d,'Energy originates in the input materials; annual surplus is not the same as round-the-clock independence.')
save(im,'002-recovery')
# 003 uses
im,d,y=start('Where construction sand and gravel goes','United States • estimated shares of 2024 production')
for k,(label,v) in enumerate([('Concrete aggregate',42),('Road base / coverings',20),('Construction fill',12),('Asphalt / bituminous mixes',9),('All other uses combined',17)]):
    top=235+k*106;put(d,56,top,label,30,INK,True);put(d,944,top,f'{v}%',32,INK,True,anchor='ra')
    bar(d,56,top+40,888,v,100,TEAL if k==0 else BLUE,47)
foot(d,'USGS Mineral Commodity Summaries 2025, construction sand and gravel. Other = 100% minus the listed uses.')
save(im,'003-uses')
# 003 delivery
im,d,y=start('The price of geography','Hypothetical aggregate price per metric tonne • trucking cost $0.18/tonne-km')
for k,(dist,transport,total) in enumerate([(25,4.5,18.5),(75,13.5,27.5)]):
    top=210+205*k; put(d,56,top,f'{dist} km from quarry',34,INK,True)
    x0=56; quarry=888*14/30; tr=888*transport/30
    d.rectangle((x0,top+62,x0+quarry,top+138),fill=BLUE)
    d.rectangle((x0+quarry,top+62,x0+quarry+tr,top+138),fill=AMBER)
    put(d,x0+14,top+100,'$14.00',32,WHITE,True,anchor='lm')
    put(d,x0+quarry+tr/2,top+100,f'${transport:.2f}',28,WHITE,True,anchor='mm')
    put(d,944,top+166,f'Total ${total:.2f}/t',31,INK,True,anchor='ra')
d.rectangle((56,643,89,676),fill=BLUE);put(d,102,644,'At quarry',29)
d.rectangle((340,643,373,676),fill=AMBER);put(d,386,644,'Transport',29)
rect(d,56,695,888,86,'#405867','60,000 t × $9 difference = $540,000')
foot(d,'Equal material specification assumed; transportation rate and base price illustrative, not a real quotation.')
save(im,'003-delivered')
# 004 measures
im,d,y=start('Two shipments, two measures','Hypothetical cargo values and transport activity; US freight tons and miles')
put(d,56,190,'100 tons of bulk material × 500 miles',30,INK,True)
put(d,56,235,'10 tons of parts × 1,000 miles',30,INK,True)
for k,(heading,a,b,fmt) in enumerate([('Transportation activity',50000,10000,'{:,.0f} ton-mi'),('Commodity value',20000,100000,'${:,.0f}')]):
    top=300+k*230;put(d,56,top,heading,34,INK,True)
    bar(d,56,top+50,590,a,max(a,b),BLUE,57);put(d,944,top+78,fmt.format(a),28,INK,True,anchor='rm')
    bar(d,56,top+120,590,b,max(a,b),TEAL,57);put(d,944,top+148,fmt.format(b),28,INK,True,anchor='rm')
d.rectangle((56,755,88,787),fill=BLUE);put(d,100,755,'Bulk material',28)
d.rectangle((465,755,497,787),fill=TEAL);put(d,509,755,'Parts',28)
foot(d,'Bulk goods: $200/ton; parts: $10,000/ton. Cargo value is not transport revenue or a measure of profitability.')
save(im,'004-measures')
# 004 transit
im,d,y=start('Time in transit ties up capital','Hypothetical steady throughput: 100 tons/day • common cargo value $400/ton')
for k,(days,tons,val) in enumerate([(4,400,160000),(7,700,280000)]):
    top=220+k*180; put(d,56,top,f'{days} days average transit',35,INK,True)
    bar(d,56,top+58,888,tons,700,BLUE if k==0 else TEAL,72)
    put(d,76,top+94,f'{tons} tons  •  ${val:,}',32,WHITE,True,anchor='lm')
rect(d,56,640,888,125,'#405867','Additional capital: $120,000','At 8% financing cost = $9,600/year more')
foot(d,'Stable flow and uniform cargo value assumed; excludes variations, other holding costs and ownership timing.')
save(im,'004-transit')
# 005 lifecycle
im,d,y=start('When the lower-cost choice changes','Hypothetical 20-year present-value costs • $ million, rounded')
put(d,56,220,'Rate',30,INK,True);put(d,944,220,'A            B',30,INK,True,anchor='ra')
for k,r in enumerate([0,0.03,0.04,0.06]):
    fac=sum((1+r)**(-j) for j in range(1,21)); a=4+.4*fac; b=6+.25*fac
    top=275+k*115;put(d,56,top+23,f'{r:.0%}',35,INK,True)
    bar(d,155,top,485,a,12,BLUE,40);bar(d,155,top+48,485,b,12,TEAL,40)
    put(d,944,top+40,f'{a:.2f}  /  {b:.2f}',30,INK,True,anchor='rm')
d.rectangle((56,755,88,787),fill=BLUE);put(d,100,755,'A: $4m + $0.4m/yr',27)
d.rectangle((522,755,554,787),fill=TEAL);put(d,566,755,'B: $6m + $0.25m/yr',26)
foot(d,'Rates are real; years 1–20 paid at year end. Assumes equivalent service and zero terminal value.')
save(im,'005-lifecycle')
# 005 revenue
im,d,y=start('One year of a service funding plan','Hypothetical annual revenue requirement • fictional town of 100,000 residents')
for k,(name,value,color) in enumerate([('Operations and maintenance',4,BLUE),('Debt service',1.2,TEAL),('Future capital renewal',.8,AMBER)]):
    top=214+k*126;put(d,56,top,name,32,INK,True);put(d,944,top,f'${value:g}m',33,INK,True,anchor='ra')
    bar(d,56,top+49,888,value,6,color,56)
rect(d,56,620,888,150,'#405867','Total annual requirement: $6 million','$6m ÷ 40,000 accounts = $150/year, or $12.50/month per account')
foot(d,'Equal allocation for teaching purposes; not a full utility bill or a recommended rate design.')
save(im,'005-revenue')
