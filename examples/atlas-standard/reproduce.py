"""Re-render the 58 profile graphic sets from the frozen public-source snapshot.
Requires Python 3.10+, numpy, matplotlib, pyshp and shapely 2.
Output goes to a separate directory to avoid changing validated package checksums.
"""
from pathlib import Path as P
import argparse,gzip,urllib.request,json,re,math,shapefile,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from shapely.geometry import shape,Point,box
from shapely.ops import unary_union
from shapely import make_valid
from shapely.strtree import STRtree
from matplotlib.collections import LineCollection

HERE=P(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--out',required=True,type=P)
parser.add_argument('--natural-earth',required=True,type=P,help='Directory to cache the pinned Natural Earth shape files')
parser.add_argument('--country',choices=list(__import__('json').load(gzip.open(HERE/'atlas-data.json.gz','rt'))),help='Render only one country')
args=parser.parse_args()
data=args.natural_earth
data.mkdir(parents=True,exist_ok=True)
revision='ca96624a56bd078437bca8184e78163e5039ad19'
for layer,scale in [('admin_0_countries','50m'),('admin_0_countries','10m'),('railroads','10m'),('ports','10m'),('airports','10m')]:
    for ext in ['shp','shx','dbf']:
        name=f'ne_{scale}_{layer}.{ext}'
        target=data/name
        if not target.exists():
            urllib.request.urlretrieve(f'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/{revision}/{scale}_cultural/{name}',target)
with gzip.open(HERE/'atlas-data.json.gz','rt',encoding='utf8') as f:
    snapshot=json.load(f)
iso={'argentina': 'ARG', 'australia': 'AUS', 'bangladesh': 'BGD', 'brazil': 'BRA', 'canada': 'CAN', 'chile': 'CHL', 'china': 'CHN', 'colombia': 'COL', 'cuba': 'CUB', 'democratic-republic-of-the-congo': 'COD', 'dominican-republic': 'DOM', 'egypt': 'EGY', 'ethiopia': 'ETH', 'finland': 'FIN', 'france': 'FRA', 'germany': 'DEU', 'greece': 'GRC', 'guyana': 'GUY', 'haiti': 'HTI', 'india': 'IND', 'indonesia': 'IDN', 'iran': 'IRN', 'iraq': 'IRQ', 'israel': 'ISR', 'italy': 'ITA', 'jamaica': 'JAM', 'japan': 'JPN', 'kazakhstan': 'KAZ', 'kenya': 'KEN', 'malaysia': 'MYS', 'mexico': 'MEX', 'morocco': 'MAR', 'netherlands': 'NLD', 'new-zealand': 'NZL', 'nigeria': 'NGA', 'north-korea': 'PRK', 'norway': 'NOR', 'oman': 'OMN', 'pakistan': 'PAK', 'panama': 'PAN', 'philippines': 'PHL', 'poland': 'POL', 'qatar': 'QAT', 'russia': 'RUS', 'saudi-arabia': 'SAU', 'singapore': 'SGP', 'south-africa': 'ZAF', 'south-korea': 'KOR', 'spain': 'ESP', 'sweden': 'SWE', 'switzerland': 'CHE', 'taiwan': 'TWN', 'thailand': 'THA', 'turkey': 'TUR', 'ukraine': 'UKR', 'united-arab-emirates': 'ARE', 'united-kingdom': 'GBR', 'united-states': 'USA', 'venezuela': 'VEN', 'vietnam': 'VNM'}
keys=[args.country] if args.country else list(snapshot)
cities={k:v['maps']['cities'] for k,v in snapshot.items()}
# Natural Earth maps: use 50m borders, actual mapped generalized rails, ports and airports.
def rd(n):return shapefile.Reader(str(data/n),encoding='utf8',encodingErrors='replace')
world50=[(r.record['ADM0_A3'],make_valid(shape(r.shape.__geo_interface__))) for r in rd('ne_50m_admin_0_countries').iterShapeRecords()]
world10=[(r.record['ADM0_A3'],make_valid(shape(r.shape.__geo_interface__))) for r in rd('ne_10m_admin_0_countries').iterShapeRecords()]
rails=[shape(s.__geo_interface__) for s in rd('ne_10m_railroads').iterShapes()]
rtree=STRtree(rails)
ports=[(r.record['name'],shape(r.shape.__geo_interface__),r.record['scalerank']) for r in rd('ne_10m_ports').iterShapeRecords()]
ar=rd('ne_10m_airports'); print('airport fields', [x[0] for x in ar.fields][:12],flush=True)
air=[(r.record['name'],shape(r.shape.__geo_interface__),r.record['scalerank']) for r in ar.iterShapeRecords()]
BG='#102638';TXT='#f7f2e7';GOLD='#ffbf65';TEAL='#5fdfc8';GREY='#bbd0dc'
plt.rcParams['font.family']='DejaVu Sans'
def start(title,subtitle,height=5.5):
 f=plt.figure(figsize=(8,height),facecolor=BG)
 # allow long title without clipping
 f.text(.05,.905,title,color=TXT,fontsize=19 if len(title)<45 else 16,weight='bold')
 f.text(.05,.975,k.replace('-',' ').title().replace('United States','United States').replace('United Arab Emirates','United Arab Emirates'),color=GOLD,fontsize=9,weight='bold',va='top')
 f.text(.05,.835,subtitle,color=GREY,fontsize=11 if len(subtitle)<74 else 9.4)
 a=f.add_axes([.12,.16,.80,.60],facecolor=BG);a.spines[:].set_visible(False);a.tick_params(colors=TXT,labelsize=12,length=0)
 return f,a
def end(f,name,cap,path):
 f.text(.05,.045,cap,fontsize=10.5,color=GREY);f.savefig(path/(name+'.png'),dpi=170);plt.close(f)
def econ(k,path):
 e=snapshot[k]['econ']
 ys=e['years'];v=np.array(e['total']);per=np.array(e['per'])
 src='World Bank WDI'
 if k=='taiwan':src='IMF WEO estimates'
 if k=='north-korea':src='Bank of Korea estimates / World Bank population'
 f,a=start('Output and output per resident',f'Real GDP and real GDP per resident • {ys[0]} = 100')
 a.set_position([.12,.17,.68,.60])
 for values,col,label,offset in [(v,GOLD,'Total',13 if v[-1]>=per[-1] else -15),(per,TEAL,'Per resident',13 if per[-1]>v[-1] else -15)]:
  a.plot(ys,values,('o-' if label=='Total' else 's--'),lw=2.5,c=col,markersize=5)
  a.annotate(f'{label}\n{values[-1]:.1f}',(ys[-1],values[-1]),xytext=(12,offset),textcoords='offset points',color=col,size=10,va='center')
 a.set_xticks(ys,[str(y) for y in ys],fontsize=9);a.set_xlim(ys[0]-.16,ys[-1]+.25);a.axhline(100,color=GREY,ls=':',alpha=.7);a.grid(axis='y',alpha=.2)
 end(f,'output',src+'  •  Compounded annual real growth',path)
 if k=='north-korea':
  f,a=start('What external observers can measure','Recorded goods flows • US$ billions, 2023 and 2024')
  a.bar([-.17,.83],[.33,.36],width=.3,color=GOLD,label='Exports');a.bar([.17,1.17],[2.44,2.34],width=.3,color=TEAL,label='Imports');a.set_xticks([0,1],['2023','2024']);a.set_yticks([0,1,2,3]);a.legend(labelcolor=TXT,facecolor=BG,edgecolor=BG);end(f,'prices','Bank of Korea / KOTRA  •  Excludes inter-Korean trade',path)
 else:
  yy=e['price_years'];rr=e['prices']
  psrc='World Bank WDI'
  if k in ['taiwan','democratic-republic-of-the-congo']:psrc='IMF WEO estimates'
  if k=='cuba':psrc='UN Cuba 2025 results report / ONEI'
  f,a=start('How consumer prices changed',f'Annual CPI inflation • {yy[0]}–{yy[-1]} • percent')
  a.bar(yy,rr,width=.67,color=[GOLD if z>=0 else TEAL for z in rr]);lo=min(0,min(rr));hi=max(0,max(rr));span=max(hi-lo,1);a.set_ylim(lo-.2*span,hi+.25*span);a.axhline(0,c=GREY,lw=.8);a.set_xticks(yy);a.set_yticks([]);a.set_xlim(yy[0]-.6,yy[-1]+.6)
  for x,z in zip(yy,rr):a.text(x,z+(.025*span if z>=0 else -.025*span),f'{z:.1f}%',ha='center',va='bottom' if z>=0 else 'top',color=TXT,size=12)
  end(f,'prices',psrc+'  •  See series definition in Resources',path)
def polygons(g):
 if g.geom_type=='Polygon':return [g]
 if hasattr(g,'geoms'):return [p for r in g.geoms for p in polygons(r)]
 return []
def lineparts(g):
 if g.geom_type=='LineString':return [g]
 if hasattr(g,'geoms'):return [p for r in g.geoms for p in lineparts(r)]
 return []
def maps(k,path):
 c=iso[k];parts=[p for code,g in world if code==c for p in polygons(g)]
 assert parts,k
 # focus on continental France/contiguous US, and European Norway. explicitly labeled
 focus={'united-states':(-125,24,-66,50),'france':(-6,41,10,52),'norway':(3,57,32,72),'russia':(19,41,180,83)}
 if k in focus:parts=[p.intersection(box(*focus[k])) for p in parts if p.intersects(box(*focus[k]))]
 geo=unary_union(parts);cs=cities[k]
 cs=[x for x in cs if not k in focus or box(*focus[k]).covers(Point(x['lon'],x['lat']))]
 assert cs,k
 mnx,mny,mxx,mxy=geo.bounds;lon0=(mnx+mxx)/2;lat0=(mny+mxy)/2;factor=max(.30,np.cos(np.deg2rad(lat0)))
 def xy(x,y):return ((np.array(x)-lon0)*factor,np.array(y)-lat0)
 wx=(mxx-mnx)*factor;hy=mxy-mny;pad=max(wx,hy)*.08;bx=[mnx-pad/factor,mny-pad,mxx+pad/factor,mxy+pad];viewport=box(*bx)
 data_geom=geo.buffer(max(.03,min(.15,(mxx-mnx)*.003)))
 focuslabel={'united-states':'Contiguous US','france':'Metropolitan France','norway':'Mainland Norway','russia':'Mainland view to 180°E'}.get(k,'National geographic view')
 def base(title,sub):
  f,a=start(title,sub,6.5);a.set_position([.025,.15,.62,.64]);a.set_aspect('equal');a.axis('off')
  for code,g in world:
   if not g.intersects(viewport):continue
   gg=g.intersection(viewport)
   for p in polygons(gg):a.fill(*xy(*zip(*p.exterior.coords)),fc='#386079' if code==c else '#1d3846',ec=BG,lw=.55,zorder=1)
  x,y=xy([bx[0],bx[2]],[bx[1],bx[3]]);a.set_xlim(*x);a.set_ylim(*y)
  return f,a
 f,a=base('Where people concentrate',focuslabel+' • UN city estimates, mid-2025')
 largest=cs[:min(6,len(cs))];mx=largest[0]['population']
 for z in reversed(cs):
  if z in largest:continue
  x,y=xy(z['lon'],z['lat']);a.scatter(x,y,s=max(3,480*z['population']/mx),c=GREY,alpha=.30,linewidths=0,zorder=2)
 for j,z in reversed(list(enumerate(largest,1))):
  x,y=xy(z['lon'],z['lat']);a.scatter(x,y,s=max(25,480*z['population']/mx),c=GOLD,edgecolor=BG,lw=.7,zorder=3)
  a.annotate(str(j),(x,y),color=BG,ha='center',va='center',weight='bold',fontsize=8,zorder=4)
 f.text(.68,.77,'LARGEST MAPPED CITIES',color=GOLD,fontsize=10.4,weight='bold')
 for j,z in enumerate(largest,1):
  name=z['name'];name=name if len(name)<=24 else name[:22]+'…'
  f.text(.68,.73-(j-1)*.086,f'{j}  {name}',color=TXT,fontsize=11)
  f.text(.715,.70-(j-1)*.086,f'{z["population"]/1e6:.3f} million',color=GREY,fontsize=10)
 end(f,'population','UN DESA WUP 2025, File 21  •  Cities ≥ 50,000 • proportional areas (minimum visible size)',path)
 f,a=base('Transport networks and gateways',focuslabel+' • Selected railway lines, ports and airports')
 lines=[]
 for ii in rtree.query(geo):
  g=rails[ii].intersection(geo)
  for ln in lineparts(g):
   if ln.length>0:
    x,y=xy(*zip(*ln.coords));lines.append(np.column_stack([x,y]))
 if lines:a.add_collection(LineCollection(lines,colors=TEAL,linewidths=.55,alpha=.7,zorder=2))
 portmatches=[(name,p,rank) for name,p,rank in ports if data_geom.covers(p)]
 airmatches=[(name,p,rank) for name,p,rank in air if data_geom.covers(p)]
 # The generalized land polygon can exclude harbor points. Add principal city-region gateways
 # where the coarse dataset fails, using rounded regional locations rather than terminal locations.
 extras={'democratic-republic-of-the-congo':[('Matadi',13.45,-5.80)],'iraq':[('Umm Qasr',47.9,30.05)],'north-korea':[('Nampo',125.4,38.7)],'kazakhstan':[('Aktau',51.2,43.65)]}
 for name,x,y in extras.get(k,[]):
  portmatches.append((name,Point(x,y),1))
 for group,col,marker in [(portmatches,GOLD,'s'),(airmatches,TXT,'^')]:
  for name,pt,rank in group:
   a.scatter(*xy(pt.x,pt.y),s=24,c=col,marker=marker,edgecolor=BG,lw=.5,zorder=3)
 shown=sorted(portmatches,key=lambda x:x[2])[:3]+sorted(airmatches,key=lambda x:x[2])[:3]
 if not shown:print('No mapped ports/airports',k,flush=True)
 f.text(.68,.77,'MAPPED FEATURES',color=GOLD,fontsize=10.4,weight='bold')
 f.text(.68,.72,'—  Railway',color=TEAL,fontsize=11)
 f.text(.68,.675,'■  Port',color=GOLD,fontsize=11)
 f.text(.68,.63,'▲  Airport',color=TXT,fontsize=11)
 for j,(name,pt,rank) in enumerate(shown,1):
  name=str(name);name=name if len(name)<=25 else name[:23]+'…'
  f.text(.68,.565-(j-1)*.060,f'{j}  {name}',color=GREY,fontsize=9.5)
  a.annotate(str(j),xy(pt.x,pt.y),color=TXT,xytext=(4,4),textcoords='offset points',fontsize=7,zorder=4,weight='bold')
 end(f,'corridors','Natural Earth • Selected generalized features; no service-status information',path)
 return {'cities':cs,'largest':largest,'focus':focuslabel,'ports':[(n,p.x,p.y) for n,p,r in portmatches],'airports':[(n,p.x,p.y) for n,p,r in airmatches],'rail_segments':len(lines)}
def trade(k,path):

 groups=snapshot[k]["trade"]
 f,a=start('Where merchandise trade is concentrated',f'Leading listed export destinations ({groups[0][0]}) and import origins ({groups[1][0]})',6.8)
 a.remove()
 for j,(year,arr) in enumerate(groups):
  ax=f.add_axes([.19+j*.49,.20,.27,.54],facecolor=BG);ax.spines[:].set_visible(False)
  names=[n if len(n)<18 else n[:16]+'…' for n,v in arr];values=[v for n,v in arr];maxv=max(v for year,a in groups for n,v in a)
  ax.barh(range(len(arr)),values,height=.52,color=GOLD if j==0 else TEAL);ax.set_yticks(range(len(arr)),names,color=TXT,fontsize=10.5);ax.tick_params(length=0);ax.invert_yaxis();ax.set_xticks([]);ax.set_xlim(0,maxv*1.38);ax.set_title('EXPORTS' if j==0 else 'IMPORTS',loc='left',color=GOLD if j==0 else TEAL,fontsize=13)
  for i,v in enumerate(values):ax.text(v+.012*maxv,i,f'{v:g}%',va='center',color=TXT,size=11)
 end(f,'partners','Archived World Factbook • rounded shares of merchandise trade only',path)
 return groups

for k in keys:
    world=world10 if k in ['singapore','qatar','united-arab-emirates'] else world50
    path=args.out/k
    path.mkdir(parents=True,exist_ok=True)
    econ(k,path)
    maps(k,path)
    trade(k,path)
    print(k,'ok')
