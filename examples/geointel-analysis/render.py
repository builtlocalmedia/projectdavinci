"""Original explanatory PNGs, reproduced using Pillow and DejaVu Sans."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, textwrap
R=Path(__file__).resolve().parents[2]
W,H=1000,620
bg='#ecf1f5';ink='#182c40';blue='#31658b';teal='#0b746c';orange='#a04c21';gray='#53667a';white='#ffffff'
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(n,b=False):return ImageFont.truetype(bold if b else font,n)
def canvas(title,sub):
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 d.rectangle((0,0,W,120),fill=ink)
 d.text((34,24),title,font=f(32,True),fill=white)
 d.text((34,76),sub,font=f(20),fill='#dce8f2')
 return im,d
def text(d,x,y,txt,n=25,c=ink,b=False,anchor=None):d.text((x,y),txt,font=f(n,b),fill=c,anchor=anchor)
def wrap(d,box,txt,n=24,c=ink,b=False):
 x,y,w,h=box; lines=[]
 for s in txt.split('\n'):
  line=''
  for word in s.split():
   t=(line+' '+word).strip()
   if d.textlength(t,font=f(n,b))>w and line:lines.append(line);line=word
   else:line=t
  lines.append(line)
 step=n+7
 assert len(lines)*step<=h,(txt,lines,h)
 for i,l in enumerate(lines):text(d,x+w/2,y+(h-len(lines)*step)/2+i*step,l,n,c,b,'mt')
def card(d,x,y,w,h,title,body,color=blue):
 d.rounded_rectangle((x,y,x+w,y+h),radius=16,fill=white,outline=color,width=3)
 wrap(d,(x+10,y+8,w-20,64),title,24,color,True)
 wrap(d,(x+13,y+72,w-26,h-80),body,19 if h<200 else 23)
def arrow(d,a,b,color=gray):
 d.line((a,b),fill=color,width=5)
 t=math.atan2(b[1]-a[1],b[0]-a[0]);p=[b,(b[0]-14*math.cos(t-.55),b[1]-14*math.sin(t-.55)),(b[0]-14*math.cos(t+.55),b[1]-14*math.sin(t+.55))]
 d.polygon(p,fill=color)
def save(im,slug,n,a):im.save(R/f'shared-assets/geo-intel-{slug}-{n:03}-{a}.png',optimize=True)
def footer(d,s):wrap(d,(38,540,924,66),s,21,gray)
def flow(slug,n,a,title,sub,items,foot):
 im,d=canvas(title,sub);m=len(items);w=(920-(m-1)*27)//m
 for i,(t,b) in enumerate(items):
  x=40+i*(w+27);card(d,x,175,w,310,t,b,[blue,teal,orange,blue][i%4])
  if i<m-1:arrow(d,(x+w+2,330),(x+w+24,330))
 footer(d,foot);save(im,slug,n,a)
def columns(slug,n,a,title,sub,groups,foot):
 im,d=canvas(title,sub);m=len(groups);w=(920-(m-1)*18)//m
 for i,(t,b) in enumerate(groups):card(d,40+i*(w+18),166,w,350,t,b,[blue,teal,orange][i%3])
 footer(d,foot);save(im,slug,n,a)
def bars(slug,n,a,title,sub,rows,maxval,foot):
 im,d=canvas(title,sub);nrow=len(rows);top=145;step=365/nrow
 for i,(name,val,c) in enumerate(rows):
  y=int(top+i*step);text(d,36,y+8,name,24,ink,True)
  d.rounded_rectangle((370,y,370+int(520*val/maxval),y+int(step*.55)),radius=7,fill=c)
  text(d,380+int(520*val/maxval),y+int(step*.28),str(val),24,c,True,'lm')
 footer(d,foot);save(im,slug,n,a)
s='national-power'
flow(s,1,'a','From resources to influence','Four conditional layers of power',[('Endowment','People, productive assets and geography'),('Mobilization','Revenue, institutions and legitimacy'),('Delivery','Networks, diplomacy and partners'),('Outcome','Response, adaptation and cost')],'The outcome feeds back into resources, partner choices and future policy.')
bars(s,1,'b','Same economies, different measures','Hypothetical output: market USD bn vs PPP international dollars bn',[('A • market',1000,blue),('B • market',800,teal),('A • PPP',1500,blue),('B • PPP',1600,teal)],1700,'PPP measures real production volumes; it does not measure foreign-currency payment capacity.')
columns(s,2,'a','Ends, ways and means','Fictional objective: reduce vulnerability to energy shocks',[('Diversify suppliers','Ways: contracts and alternate routes. Means: infrastructure, finance and time.'),('Reduce demand','Ways: more efficient equipment. Means: investment and coordination.'),('Emergency reserves','Ways: temporary inventory. Means: storage and budget; reserves are finite.')],'Each approach depends on specific assumptions and incurs an opportunity cost.')
im,d=canvas('Competing uses of ten budget units','Illustrative allocations, not a forecast or policy recommendation')
for i,(t,a,b) in enumerate([('Relief-heavy',6,4),('Resilience-heavy',3,7)]):
 y=178+i*155;text(d,40,y,t,26,ink,True);x=40;w=920
 d.rectangle((x,y+44,x+w*a/10,y+110),fill=blue);d.rectangle((x+w*a/10,y+44,x+w,y+110),fill=teal)
 text(d,x+w*a/20,y+77,f'Relief {a}',25,white,True,'mm');text(d,x+w*(a+b/2)/10,y+77,f'Resilience {b}',25,white,True,'mm')
footer(d,'Same total of 10 units; which allocation works depends on shock duration and effectiveness.');save(im,s,2,'b')
im,d=canvas('Geography and practical access','Conceptual network • not a map or to scale')
card(d,40,160,280,145,'Coastal A','Multiple port connections');card(d,40,345,280,145,'Inland B','Depends on transit');card(d,380,345,235,145,'Neighbor','Transit institutions');card(d,680,250,275,145,'Market','Shipping, demand and access')
arrow(d,(320,225),(680,293));arrow(d,(320,415),(380,415));arrow(d,(615,415),(680,355));footer(d,'Infrastructure and agreements affect the cost, capacity and reliability of every link.');save(im,s,3,'a')
bars(s,3,'b','Substitution changes exposure over time','Hypothetical commodity supply: units per month',[('Initial supply',100,blue),('Immediately after loss',85,orange),('After adaptation',100,teal)],120,'Loss of 20 units, immediate offset of 5, later offset of 15 if investment succeeds.')
s='world-orders'
im,d=canvas('Polarity as an analytical model','Large circles represent major power centers; dots represent other actors')
for i,(t,pts) in enumerate([('Unipolar',[(150,290)]),('Bipolar',[(415,290),(565,290)]),('Multipolar',[(780,230),(710,360),(880,360)])]):
 x=30+330*i;text(d,x+135,165,t,26,ink,True,'mm')
 for xx,yy in pts:d.ellipse((xx-45,yy-45,xx+45,yy+45),fill=blue)
 for dx,dy in [(18,65),(65,110),(125,145),(200,110),(260,60)]:d.ellipse((x+dx-8,385+dy/2-8,x+dx+8,385+dy/2+8),fill=teal)
footer(d,'These schematic categories do not measure all types of power or imply control of other states.');save(im,s,1,'a')
im,d=canvas('Power shifts and institutions overlap','Selected historical milestones • spacing is schematic, not proportional')
d.line((75,315,925,315),fill=gray,width=5)
for i,(year,lab) in enumerate([('1945','UN Charter'),('1955','Bandung'),('1961','Belgrade'),('1991','Soviet dissolution'),('1995','WTO begins')]):
 x=100+i*200;d.ellipse((x-11,304,x+11,326),fill=teal)
 yy=176 if i%2==0 else 350;text(d,x,yy,year,28,blue,True,'mt');wrap(d,(x-92,yy+42,184,75),lab,23,ink)
footer(d,'Sources: UN Charter, UN document A/34/357, State Department historical account, WTO.');save(im,s,1,'b')
im,d=canvas('One state, several relationships','Hypothetical and issue-specific; no implied obligations')
card(d,380,225,240,175,'Regional state','Competing needs');card(d,40,150,260,143,'Market A','Commercial trade');card(d,40,380,260,143,'Partner B','Security ties');card(d,700,260,260,143,'Group C','Diplomatic forum')
arrow(d,(300,222),(380,270));arrow(d,(300,440),(380,350));arrow(d,(620,310),(700,330));footer(d,'A government may preserve options without treating its relationships as interchangeable.');save(im,s,2,'a')
flow(s,2,'b','How regional convening can matter','Conceptual mechanism in ASEAN’s 2019 Outlook',[('Members','Coordinate common positions'),('Existing forums','Engage dialogue partners'),('Negotiation','Seek practical cooperation')],'Centrality is an announced institutional aspiration; implementation depends on participation.')
columns(s,3,'a','Why competition intensifies','Three interacting mechanisms—not inevitable war',[('Relative capacity','Changing resources alter available options and expectations.'),('Rules and status','Actors contest representation and the interpretation of institutions.'),('Interpretation','Ambiguous decisions can reinforce mutual suspicion.')],'Each mechanism can also generate bargaining, reassurance or institutional adaptation.')
columns(s,3,'b','Compare outcomes for A and B','Hypothetical commercial technology competition; no assigned probabilities',[('Guarded rivalry','Indicators: ongoing talks, limited disputes, functioning agreements.'),('Wider restrictions','Indicators: enacted commercial limits and documented effects.'),('Accommodation','Indicators: specific negotiated relief and actual implementation.')],'Scenarios are conditional; observable public evidence changes their relative plausibility.')
s='analyst-casebook'
flow(s,1,'a','Separate information and interpretation','Fictional trade-policy example',[('Evidence','Minister publicly discusses restrictions'),('Assumption','Minister influences relevant approvals'),('Judgment','Restrictions may be more plausible')],'A speech does not prove a law was enacted; review contrary evidence before updating.')
im,d=canvas('Probability is not evidential confidence','Notional estimates; probability here is subjective')
for i,(t,p,c,b) in enumerate([('Event A',70,'LOW','Ambiguous draft; few independent sources'),('Event B',30,'HIGH','Well documented procedural obstacle')]):
 y=150+i*185;text(d,40,y,t,26,ink,True)
 d.rounded_rectangle((40,y+48,560,y+92),radius=10,fill='#cbd5df');d.rounded_rectangle((40,y+48,40+520*p/100,y+92),radius=10,fill=blue)
 text(d,570,y+70,f'{p}%',26,blue,True,'lm');text(d,665,y+12,c+' confidence',22,teal,True)
 wrap(d,(630,y+45,330,110),b,22)
footer(d,'Likelihood concerns the event; confidence concerns the basis for the estimate.');save(im,s,1,'b')
columns(s,2,'a','Why Suez became a political crisis','Retrospective, overlapping mechanisms; not exclusive causes',[('Material interests','Commercial value and prior company ownership.'),('Sovereignty','Political significance of control and independence.'),('Alignment','Different external governments’ interests and diplomacy.')],'The historical evidence does not establish precise relative causal weights.')
im,d=canvas('Evidence matrix: Suez, 1956','Qualitative consistency, not scored probabilities')
headers=['Material','Sovereignty','Alignment'];rows=[('Prior company relationship','Consistent','Consistent','Not decisive'),('Nationalization and anti-colonial concerns','Consistent','Informative','Not decisive'),('Outside-power disagreement','Not decisive','Consistent','Informative')]
for i,t in enumerate(headers):wrap(d,(315+i*215,140,210,68),t,23,ink,True)
for j,row in enumerate(rows):
 y=215+j*103;wrap(d,(30,y,270,90),row[0],23,ink,True)
 for i,t in enumerate(row[1:]):
  x=315+i*215;d.rounded_rectangle((x,y,x+204,y+90),radius=12,fill={'Consistent':'#dcebf6','Informative':'#bce5dc','Not decisive':'#e0e5e9'}[t]);wrap(d,(x+4,y,196,90),t,23)
footer(d,'Interpretations are illustrative; consult diverse national and independent historical records.');save(im,s,2,'b')
bars(s,3,'a','Panama Canal transit restrictions','Daily transits reported by UNCTAD, February 2024',[('Prior average',36,blue),('Reduced level',22,teal),('Then-planned level',18,orange)],42,'18 was a reported plan, not a verified realized level. Source: UNCTAD, February 2024.')
im,d=canvas('Inventory coverage and delay','Fictional 1,500 units; consumption 100 per day; no other receipts')
x0,y0,x1,y1=120,485,940,165
for v in (0,500,1000,1500):
 y=y0-(y0-y1)*v/1500;d.line((x0,y,x1,y),fill='#c2ced8',width=2);text(d,104,y,str(v),21,gray,False,'rm')
for day in (0,5,10,14,15,18):
 x=x0+(x1-x0)*day/18;d.line((x,y0,x,y0+8),fill=gray,width=2);text(d,x,y0+20,str(day),19,gray,False,'mt')
pts=[(x0+(x1-x0)*day/18,y0-(y0-y1)*max(1500-100*day,0)/1500) for day in range(19)]
d.line(pts[:16],fill=blue,width=6);d.line(pts[15:],fill=orange,width=6)
for day,lbl,yy in [(10,'Planned d10',218),(14,'Delay +4d',280),(18,'Delay +8d',340)]:
 x=x0+(x1-x0)*day/18;d.line((x,yy+35,x,y0),fill=gray,width=2);text(d,x-4,yy,lbl,19,ink,True,'rt')
footer(d,'Stock reaches zero on day 15; day 18 arrival leaves 3 days (300 units) uncovered.');save(im,s,3,'b')
