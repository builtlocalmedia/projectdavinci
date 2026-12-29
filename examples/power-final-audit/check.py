"""Final audit numerical anchors, canonical parity and complete pilot coverage."""
from pathlib import Path
import json,math,re,hashlib,collections,subprocess
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).parent
def j(p):return json.loads((ROOT/p).read_text())
def near(a,b,tol=.002):assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-8),(a,b)
# New mechanisms, independently reproduced from the text's stated inputs.
near(100*(.003-.001)/.02,10);near(100*.002/.04,5)
r=1.72e-8*100/1e-4;near(r,.0172);near(100**2*r,172)
near(100**2*2.65e-8*100/1e-4,265);near(100*2.65/1.72,154.07)
near(.01*8960,89.6);near(100*2.65/1.72*1e-6*100*2760,42.52);near((265-172)*4000/1000,372)
assert 100*8760*.25==219000 and 100*8760*.40==350400
near(12e6/219000,54.79);near(12e6/350400,34.25)
assert 80*20+20*100==3600 and 20*20+80*100==8400
near((.8-.2)*400*.95,228);assert [228/x for x in (100,50,25)]==[2.28,4.56,9.12]
assert 90*60-100*30==2400;near(3000/90,33.33)
assert 20*2==40 and 80*2==160 and 90-20==70 and 90-45==45
for rise,expected in [(5,287),(10,144),(20,72)]:near(100*60/4.18/rise,expected,.004)
near(12000/120,100);near(8*1.2*8760,84096);near(84096*60,5.05e6)
assert 10*100==1000 and 4*200==800 and 4*300==1200 and 1000/4==250
near((800-400)/(1000-400),.6667);near((1200-400)/(1000-400),1.3333);near(1-1200/2000,.4)
assert min(10,8,6)==6
assert sum([32,28,15,7,18])==100;near(.13*76.01+.87*55.91,58.52)
assert 80000*50+20000*100==6000000;near(6000000/100000,60)
assert [1000000/q+30 for q in (10000,50000,100000)]==[130,50,40]
near(2e6/101000+30,49.80);near(2e6/200000+30,40)
short=['electromagnetism','copper','solar-and-wind-economics','battery-storage','european-energy-security','liquid-cooling','ai-data-centers','jevons-paradox','nuclear-fuel-cycle','uranium','economies-of-scale']
origins={'course-'+s:(ROOT/f'courses/{s}/lessons/001.md').read_bytes() for s in short}
catalog=j('catalog.json');assert tuple(map(int,catalog['catalogVersion'].split('.'))) >= (1,9,0)
pilot=0;pilot_packages=0;hits=0;pk=set();p_hits=0;imgs=set();distinct=collections.defaultdict(list);ledger=[];all_ids=set();all_active_sources=set()
for c in catalog['courses']:
 m=j(c['manifest']);src={s['id']:s for s in j(m['sources'])};is_pilot='discipline-power-grids' in m['disciplineIds']
 all_active_sources.update(src)
 if is_pilot:pilot_packages+=1
 for l in m['lessons']:
  o=l['originalCourseId'];p=ROOT/l['markdown']
  if not (is_pilot or o in origins):continue
  data=p.read_bytes();body=data.decode();assert body.count('\n## Resources\n')==1 and 'oldid=' not in body,l['id']
  links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
  assert links and [(src[i]['label'],src[i]['url']) for i in l['sourceIds']]==links,l['id']
  assert len({url for _,url in links})==len(links),l['id']
  visuals=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
  assert len(visuals)>0 and all(p in m['assets'] and (ROOT/p).is_file() for p in visuals),l['id']
  assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',body,re.M|re.I),l['id']
  if o in origins:
   assert data==origins[o] and len(set(visuals))==2,l['id']
   hits+=1;pk.add(c['id']);imgs.update(visuals)
   if is_pilot:p_hits+=1
  if is_pilot:
   pilot+=1;all_ids.add(l['id']);distinct[hashlib.sha256(data).hexdigest()].append(l['id'])
   # Validate every short-course connection against the origin's primary reading.
   if l['role']=='connection':
    slug=o.removeprefix('course-');assert data==(ROOT/f'courses/{slug}/lessons/001.md').read_bytes(),l['id']
   ledger.append(dict(courseId=c['id'],lessonId=l['id'],origin=o,role=l['role'],title=l['title'],words=len(re.findall(r"\w+(?:[’'-]\w+)*",body.split('\n## Resources\n')[0])),figures=len(visuals),sources=len(links),sha256=hashlib.sha256(data).hexdigest()))
assert (pilot_packages,pilot,len(distinct),len(all_ids),hits,len(pk),p_hits,len(imgs))==(29,160,111,160,55,45,16,22)
assert imgs=={str(p.relative_to(ROOT)) for p in (ROOT/'shared-assets').glob('audit-*.png')}
retired=j('examples/power-final-audit/retired-sources.json');assert len(retired)==len({s['id'] for s in retired})==110
assert all(s['id'] not in all_active_sources for s in retired)
# Every pruned asset is still globally registered; no longer downloaded by that package.
shared={x['path'] for x in j('shared-assets/index.json')};manifests={c['id']:j(c['manifest']) for c in catalog['courses']}
pruned=j('examples/power-final-audit/pruned-package-assets.json')
for c,p in pruned:assert p in shared and p not in manifests[c]['assets'] and (ROOT/p).exists()
path=next(p for p in j('paths.json')['paths'] if p['id']=='path-power-grids-from-foundations-to-emerging-infrastructure')
assert len(path['steps'])==len({x['lessonId'] for x in path['steps']})==20
for s in path['steps']:
 assert any(l['id']==s['lessonId'] and l['role']=='primary' for l in manifests[s['courseId']]['lessons'])
# Ledger is immutable evidence of the reviewed body, not a proof of factual accuracy.
assert ledger==j('examples/power-final-audit/lesson-ledger.json')
print(f'PASS final audit: {pilot}/{pilot} pilot entries, {len(distinct)} distinct readings; {hits} canonical copies across {len(pk)} packages; {len(imgs)} new figures; source, stable ID, path and inventory checks')
