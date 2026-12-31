"""Verify automotive fundamentals chapter/asset set, prose lengths and numerical examples."""
import re, math
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[2]
slugs=['how-a-combustion-engine-works','horsepower-and-torque','engine-architecture','engine-airflow','camshafts-and-valvetrain-engineering','science-of-automotive-fuel','engine-cooling-and-lubrication','building-a-high-performance-engine','science-of-turbocharging','supercharger-engineering']
seen=set(); n=0; total=0
for slug in slugs:
 for number in (1,2):
  p=R/'courses'/('auto-'+slug)/'lessons'/f'{number:03d}.md'
  s=p.read_text()
  assert s.startswith('# ') and s.count('\n## Resources\n')==1,p
  prose,refs=s.split('\n## Resources\n')
  assert 'https://' not in prose,p
  words=len(re.findall(r"\b[\w'-]+\b",'\n'.join(line for line in prose.splitlines() if not line.startswith(('!','#')))))
  assert 800<=words<=1500,(p,words)
  total+=words;n+=1
  refs=[line for line in refs.strip().splitlines() if line]
  assert len(refs)>=3 and all(re.fullmatch(r'- \[[^\]]+\]\(https://[^ ]+\)',r) for r in refs),(p,refs)
  paths=re.findall(r'!\[[^\]]+\]\(../../../shared-assets/(auto-found-[a-z0-9-]+\.png)\)',prose)
  assert len(paths)==2 and not seen.intersection(paths),(p,paths)
  for a in paths:
   with Image.open(R/'shared-assets'/a) as im:
    assert im.format=='PNG' and im.size==(1440,840),a
    im.verify()
   seen.add(a)
assert seen=={p.name for p in (R/'shared-assets').glob('auto-found-*.png')}
assert n==20 and len(seen)==40
near=lambda a,b,tol=1e-4:abs(a-b)<=tol
# four-stroke, work, ideal gas and efficiency
assert 4*500==2000 and 2e6*.005==10000 and 720/4==180
assert 500e3*.0004==200 and (500+50)/50==11
assert [round((1-r**(-.4))*100) for r in (8,10,12)]==[56,60,63]
assert near(35/100,.35)
# torque, power, BMEP, gear reduction
assert 100*.4==40 and round(100*2*math.pi)==628
assert round(100*2*math.pi*3000/60000,1)==31.4
assert [round(t*r*2*math.pi/60000) for t,r in [(280,3000),(320,4500),(300,6000),(240,7000)]]==[88,151,188,176]
assert round(4*math.pi*300/.002/1e5,2)==18.85
assert round(4*math.pi*300/.003/1e5,2)==12.57
assert near(300*3000,900*1000) and near(900*.9,810)
assert round(300*3000*2*math.pi/60000,2)==94.25
assert round(94.2477796*.9,1)==84.8 and 900/.3==3000
# Architecture, air density and acoustic travel
assert round(math.pi*.086**2*.086/4*1e6,1)==499.6
assert 720/12==60 and 720/8==90 and (8000/4000)**2==4
assert round(100000/(287*300),2)==1.16
assert round(100000/(287*330),2)==1.06
assert round((1-300/330)*100,1)==9.1
assert .002*3000==6 and round(6*.9*1.16,2)==6.26
assert round(2*.5/350*1000,2)==2.86 and round(2*.8/350*1000,2)==4.57
# Valvetrain and fuels
assert 6000/120==50 and round(8000/120,1)==66.7 and (98+88)/2==93
assert round(76300/116900*100,1)==65.3
assert round((1-76300/116900)*100,1)==34.7
# cooling, strength, thermal growth, boost and energy
assert 4*1*15==60
assert round(math.pi*.09**2/4*5e6/1000,1)==31.8
assert round((500+55)/55,2)==10.09 and round((500+45)/45,2)==12.11
assert near(.1*20e-6*100*1000,.2)
assert 150/100==1.5 and 150-100==50
ideal=300*1.5**((1.4-1)/1.4);actual=300+(ideal-300)/.7
assert round(ideal)==337 and round(actual)==353 and abs(actual-273.15-80)<1
assert 240-20==220 and 220-180==40
print(f'PASS: {n} lessons, {total:,} prose words, {len(seen)} unique decoded 1440×840 PNGs, all illustrative arithmetic assertions')
