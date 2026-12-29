"""Wave 3: numerical checks, canonical copies and source/asset parity."""
import json, math, re, csv
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).parent
def close(a,b,tol=.001):assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-8),(a,b)
# Institutions: fictional planning/financial/energy examples.
close(200-120,80);close((3+2+4+1)*1e6/500000,20)
close(100-(130-40),10)
close(90*60-(40*30+50*60),1200);close(90*60-(25*30+65*60),750)
close(90*45+10*70,4750);close(50*100*365,1825000);close(50*4*45,9000)
n=[120,160,130];s=[150,130,180]
assert [a+b for a,b in zip(n,s)]==[270,290,310]
close(max(n)+max(s)-max(a+b for a,b in zip(n,s)),30)
close(40+70,110);close(240/60,4);close(7*4,28);close(7*10,70)
close(60*(45-30),900);close(30*(45-30),450)
close(100*35+50*45,5750);close(5750/150,38.3333)
close(8500-6000,2500) # Dated conditional PSC planning range, not installed capacity.
# Wholesale market: independently compute physical and financial ledgers.
close(150*30+30*45,5850);close(120*30+60*45,6300)
close(180*45-120*30-60*45,1800);close(120*(45-30),1800)
close(100*40+10*100,5000);close(100*40-10*100,3000)
close(100000*.08+250*12+100,11100)
close(11100-20*.25*.08-20*12,10859.60)
close(7.5*5+7.5,45);close(7.5*7+7.5,60);close(12*7+5,89)
close((150*30+130*45+20*65)-(150*30+150*45),400)
close(50*(-20-20),-2000);close(50*100*30,150000)
close(6000*(65-45)+150000,270000);close(80*30+160*70,13600)
close((240*70)-(80*30+160*70),3200)
# Hedging: calculate cash signs, residual risks and collateral.
close(500*(65-7*3.5-4),18250);close(3.412/7,.48742857)
close((650*75)-(500*(65-50)),41250)
close(500*50+500*(75-65)+150*75,41250)
close(sum(max(t-65,0) for t in [75,79,77,78,76]),60)
close((60-40)*400,8000);close(41250-8000,33250)
close((15000+35000)/2,25000);close((11000+12000)/2,11500)
close(500*(65-50)-2000-5000,500)
cash=-500*np.diff([50,60,65,55]);assert cash.tolist()==[-5000,-2500,5000]
close(-np.cumsum(cash).min()+3000,10500);close(500*55+cash.sum()-14250,10750)
# Forecasts: independently reconstruct rolling fitted models.
data=list(csv.DictReader((HERE/'forecast.csv').open()))
t=np.array([float(x['issued_temp_f']) for x in data])
y=np.array([float(x['actual_mw']) for x in data])
X=np.column_stack((np.ones(len(t)),np.maximum(65-t,0),np.maximum(t-65,0)))
b=np.linalg.lstsq(X[:8],y[:8],rcond=None)[0]
np.testing.assert_allclose(b,[277.3692,3.26972,3.550999],rtol=.0001)
close(X[8]@b,348.389)
pred=np.array([X[i]@np.linalg.lstsq(X[:i],y[:i],rcond=None)[0] for i in range(8,14)])
err=y[8:]-pred; persistence=y[8:]-y[7:13]
close(abs(err).mean(),4.5907);close(np.sqrt((err**2).mean()),5.50064);close(err.mean(),4.5907)
close(abs(persistence).mean(),17.5);close(np.sqrt((persistence**2).mean()),19.3778);close(persistence.mean(),-6.1667)
np.testing.assert_allclose([12**2+15**2-2*r*12*15 for r in [-.6,0,.6]],[585,369,153])
close(.4*45+.4*65+.2*65,57)
close(sum([225,235,290,315,365,285])*4,6860)
# Capstone independently reproduce from original hourly.csv.
rows=list(csv.DictReader((HERE.parent/'power-desk'/'hourly.csv').open()))
a={k:np.array([float(r[k]) for r in rows]) for k in rows[0]}
q,m,da,rt,dh,rh=[a[k] for k in ['scheduled_mwh','metered_mwh','da_node','rt_node','da_hub','rt_hub']]
bill=sum(q*da+(m-q)*rt);close(bill,31958);close(sum(q),600);close(sum(m),620)
close(sum(q*da),28800);close(sum((m-q)*rt),3158)
perfect=sum(m*da);hub=sum(q*dh+(m-q)*rh);ph=sum(m*dh)
close(perfect,29708);close(hub,25941);close(ph,24870)
close(bill-perfect,2250);close(bill-hub,6017);close(bill-ph,7088)
close((bill-perfect)-(hub-ph),1179);close(sum(100*da+(m-100)*rt),33248)
close(sum((q-100)*(da-dh)),410)
# Check every synchronized entry and new referenced image.
short=['eastern-western-and-texas-interconnections','power-markets']
long=['study-who-runs-the-us-grid','study-wholesale-power-and-settlement','study-hedging-on-the-power-desk','study-power-forecasting-and-market-analytics','power-desk-six-hours']
origins={'course-'+x:(ROOT/f'courses/{x}/lessons/001.md').read_bytes() for x in short}
catalog=json.loads((ROOT/'catalog.json').read_text());entries=0;packages=set();new=set()
for c in catalog['courses']:
 if c['id']=='course-cuba':continue
 manifest=json.loads((ROOT/c['manifest']).read_text())
 src={x['id']:x for x in json.loads((ROOT/manifest['sources']).read_text())}
 for l in manifest['lessons']:
  o=l['originalCourseId']
  if o not in origins and o not in {'course-'+x for x in long}:continue
  data=(ROOT/l['markdown']).read_bytes()
  if o in origins:assert data==origins[o],l['id']
  body=data.decode();assert 'oldid=' not in body and body.count('\n## Resources\n')==1,l['id']
  visuals=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
  assert len(set(visuals))>=2 and all(p in manifest['assets'] for p in visuals),l['id']
  new.update(p for p in visuals if Path(p).name.startswith('wave3-'))
  links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
  assert [(src[i]['label'],src[i]['url']) for i in l['sourceIds']]==links,l['id']
  packages.add(c['id']);entries+=1
assert entries==55 and len(packages)==14,(entries,len(packages))
assert len(new)==90
assert new=={str(x.relative_to(ROOT)) for x in (ROOT/'shared-assets').glob('wave3-*.png')}
archive=json.loads((HERE/'retired-sources.json').read_text())
assert len({s['id'] for s in archive})==len(archive)
print(f'PASS Wave 3: institutions, market, hedge, forecast and Power Desk numerical anchors; {entries} synchronized entries across {len(packages)} packages; {len(new)} new referenced graphics; source parity')
