"""Wave 2 regression checks: illustrative numbers, reference and canonical-copy parity."""
import json,math,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def close(a,b,tol=.005):
 assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-9),(a,b)
# Primary lessons; physical units and assumptions in the associated text.
close(1800/60*2,60)
close(.05*360,18); close(.05*360*10,180)
close(100*5,500);close(500/3600,.139)
close(-60*100/(2*5000),-.6);close(-60*100/(2*10000),-.3)
close(120/3,40);close(120/2,60)
close(20*.25,5)
close(4/1,4);close(8*1-4,4)
s=json.loads((Path(__file__).parent/'scenario.json').read_text())
gross=[p['grossMW'] for p in s['periods']]
wind=[p['windMW'] for p in s['periods']]
solar=[p['solarMW'] for p in s['periods']]
duration=[p['endHour']-p['startHour'] for p in s['periods']]
net=[g-w-x for g,w,x in zip(gross,wind,solar)]
assert net==[180,180,160,200,340,240] and sum(duration)==24
close(sum(g*h for g,h in zip(gross,duration)),6960)
close(sum(n*h for n,h in zip(net,duration)),5200)
close(sum((w+x)*h for w,x,h in zip(wind,solar,duration)),1760)
close(max(net),340);close(max(gross),380);close(min(gross),220)
close(net[4]-net[3],140)
units=s['fleet'];cost=[u['heatRateMMBtuPerMWh']*u['fuelDollarsPerMMBtu']+u['variableNonFuelDollarsPerMWh'] for u in units]
assert cost==[30,45,65]
close(sum(u['maxMW'] for u in units)-max(net),60)
# Lossless baseline dispatch; minimum output, startup and reserve constraints deliberately ignored.
schedule=[]
for demand in net:
 remaining=demand;out=[]
 for u in units:
  mw=min(remaining,u['maxMW']);out.append(mw);remaining-=mw
 assert remaining==0
 schedule.append(out)
assert schedule==[[150,30,0],[150,30,0],[150,10,0],[150,50,0],[150,150,40],[150,90,0]]
energy=[sum(row[i]*h for row,h in zip(schedule,duration)) for i in range(len(units))]
assert energy==[3600,1440,160] and sum(energy)==5200
close(sum(e*c for e,c in zip(energy,cost)),183200)
# Expanded operating chapters: distinct, explicitly fictional variants.
close(60/50,1.2);close((60/50)**2,1.44)
i115=100e6/(math.sqrt(3)*115e3);i230=100e6/(math.sqrt(3)*230e3)
close(i115,502);close(i230,251);close(3*i115**2*2/1e6,1.512);close(3*i230**2*2/1e6,.378)
close(90/3,30);close(90*2/3,60);close(90-70,20)
close(4000*.5/240,8.333);close(3000*.8/240,10);close((4000*.5+3000*.8)/240,18.333)
close(math.sqrt(100**2-80**2),60)
close(15-20-10*(-20)*(59.98-60),-9)
close(40*.9,36);close(36*.9,32.4);close(32.4/40,.81);close(32.4*75-40*30,1230)
close(100*8760*.35,306600);close(335+245,580);close(5*(65-45),100)
close((240-200)/60,.667);close(25*.5,12.5);close(25/3,8.333)
# Six illustrative generation and engineering calculations.
close(648000/(1000*720),.9);close(.9*1000*9.81*100*50/1e6,44.145)
close(.9*1000*9.81*100*40/1e6,35.316);close(100*50/40,125)
close(sum([50,90,130,110,60]),440);close(sum([50,90,100,100,60]),400)
close(440/1.3,338.4615)
close(375-25,350);close(3412/.35,9749);close(3412/.35/1000*2.5,24.37)
close((95-85)*2,20);close(10*4,40);close(3412/.55,6204)
close((8/6)**3,2.37037);close(.5*1.225*math.pi*60**2*8**3*.4*.95/1e6,1.348)
close(.5*1.225*math.pi*60**2*6**3*.4*.95/1e6,.569)
close(1-303.15/423.15,.2836);close(6-1,5);close(50000/(4.2*50),238.095)
close(1e6*1000*9.81*100/3.6e9,272.5);close(272.5*.9,245.25)
close(80*35-100*30,-200);close(100*30/80,37.5)
# Dispatch variants, not market predictions.
close(6960/24/380,.763);close(5200/24/340,.637)
close(4e6/(65-45),200000);close(200000/100/8760,.2283)
close((150*30+150*45+40*65)/340,40.7353);close(30*(65-45),600)
close(30*4*(45-30)+10*8*(45-30),3000)
close(3.412/10,.3412);close(3.412/7.5,.454933);close(3.412/12,.284333)
close(4e6/(100*8760*.10),45.6621);close(4e6/(100*8760*.50),9.1324)
close(183200/5200,35.23077);close(183200+80*(65-45)+3000,187800)
close(20/3,6.6667);close(.5*20*(20/3)/60,1.1111)
close(20*40/60,13.3333);close(15-20*40/60,1.6667);close(20*(65-30),700)
# Check synchronized sources and illustrations.
short=['frequency-synchronization','grid-inertia','cascading-blackouts','black-start','microgrids','baseload-and-peak-demand']
long=['study-power-from-fuel-to-busbar','study-operating-a-synchronized-system','study-dispatch-and-the-cost-of-a-megawatt']
origins={'course-'+x:(ROOT/f'courses/{x}/lessons/001.md').read_bytes() for x in short}
catalog=json.loads((ROOT/'catalog.json').read_text());entries=0;packages=set();new=set()
for c in catalog['courses']:
 if c['id']=='course-cuba':continue # User excluded country material, including this reused reading.
 m=json.loads((ROOT/c['manifest']).read_text())
 src={x['id']:x for x in json.loads((ROOT/m['sources']).read_text())}
 for l in m['lessons']:
  o=l['originalCourseId']
  if o not in origins and o not in {'course-'+x for x in long}:continue
  data=(ROOT/l['markdown']).read_bytes()
  if o in origins:assert data==origins[o],l['id']
  body=data.decode();assert 'oldid=' not in body and body.count('\n## Resources\n')==1
  visuals=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
  assert len(set(visuals))>=2 and all(p in m['assets'] for p in visuals),l['id']
  new.update(p for p in visuals if Path(p).name.startswith('wave2-'))
  links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
  assert [(src[i]['label'],src[i]['url']) for i in l['sourceIds']]==links,l['id']
  packages.add(c['id']);entries+=1
assert entries==51 and len(packages)==17
assert new=={str(x.relative_to(ROOT)) for x in (ROOT/'shared-assets').glob('wave2-*.png')}
archive=json.loads((Path(__file__).parent/'retired-sources.json').read_text())
assert len({s['id'] for s in archive})==len(archive)
print(f'PASS Wave 2: primary numerical anchors and fleet ledger; {entries} synchronized entries across {len(packages)} packages; {len(new)} new referenced graphics; source parity')
