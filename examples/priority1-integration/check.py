"""Check Priority 1 scope, original/copy parity, source and asset integrity, arithmetic and unchanged IDs."""
from pathlib import Path
import json,re,math,hashlib,collections,subprocess
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).parent
def j(p):return json.loads((ROOT/p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def near(a,b,tol=.001):assert math.isclose(a,b,rel_tol=tol,abs_tol=.0001),(a,b)
# Metals & grain worked calculations independently reproduced
assert 25*9650==241250 and 25*(9300-9000)==7500 and (241250-7500)/25==9350
assert 1000*.008==8;near(8*.9,7.2);near(8*.75,6);near(7.2/.25,28.8);near(1.2/7.2,1/6)
assert 1e6*.008*.9==7200 and 1e6*.006*.9==5400
near(2400*1000/31.1034768,77161.8)
assert 10000*.04==400 and sum([25,19,18,15,14,6,3])==100
assert 2400/30==80 and 2400/24==100;near(100*.7*1.5,105)
assert 5998+40854==46852;near((5998*75.83+40854*55.91)/46852,58.46)
near(5998/46852,.128);assert 80000*55+20000*80==6000000 and 80000*55+20000*100==6400000
assert 14*40==560 and 14*75==1050 and 1050-560==490
near(14*.5,7);near(14*.05,.7);near(100/.62,161.29);near(90/.58,155.17)
near(100000*.92*.62,57040);near(1200000/92000,13.04)
near(5000*4.2,21000);near(5000*.5,2500);near((21000+2500)/5000,4.7);near((20000+2500)/5000,4.5)
near(80/.85,94.11765);near(100-80/.85,5.88235);near(4.5-4.2-.12,.18)
assert 20000+5000-200-7000==17800
assert 20+100+5-80-25==20;near(20/105,.190476);near(10/105,.095238)
assert 220+35==255 and 235+15==250
assert 260-240-15==5;near(5/260,.01923);assert 100000*5==500000
near(1e7*.06*45/365,73972.6);near(1e7*.06*30/365,49315.07)
near(8.3/330.8,.02509);near(2.7/240.3,.01124)
assert 80-75-3==2 and 80-75-5==0
assert 100000*20*70==140000000 and 100000*5*70==35000000
cat=j('catalog.json');assert tuple(map(int,cat['catalogVersion'].split('.'))) >= (1,10,0)
scope={'discipline-energy','discipline-critical-materials','discipline-commodities'}
scopeids={c['id'] for c in cat['courses'] if scope.intersection(c['disciplineIds'])};assert len(scopeids)==36
led=j('examples/priority1-integration/lesson-ledger.json')
pres=j('examples/priority1-integration/preserved-scope-entries.json');ex=j('examples/priority1-integration/excluded-copy.json')
final_path=ROOT/'examples/priority1-final-integration/lesson-ledger.json'
final_updates={x['lessonId']:x for x in json.loads(final_path.read_text())} if final_path.is_file() else {}
byid={x['lessonId']:x for x in led};presby={x['lessonId']:x for x in pres};exby={x['lessonId']:x for x in ex}
assert len(byid)==len(led) and len(ex)==1
assert collections.Counter(x['classification'] for x in pres)['external-legacy']==48
origins={x['origin']:x['sha256'] for x in led if x['role']=='primary'}
canonical=[x for x in led if x['role'] in ('primary','chapter')]
assert len(canonical)==60 and len(origins)==26
imgs=set();sources=set();allids=set();allsrc=set();seen=set();pseen=set()
for c in cat['courses']:
 m=j(c['manifest']);src={s['id']:s for s in j(m['sources'])};allsrc.update(src)
 for l in m['lessons']:
  i=l['id'];assert i not in allids;allids.add(i)
  if i not in byid and i not in presby and i not in exby:continue
  p=ROOT/l['markdown'];b=p.read_bytes();body=b.decode()
  if i in presby:
   if i in final_updates:
    assert presby[i]['classification']=='external-legacy' and final_updates[i]['priorSha256']==presby[i]['sha256'] and sha(b)==final_updates[i]['sha256']
   else:assert sha(b)==presby[i]['sha256']
   pseen.add(i);continue
  if i in exby:
   assert c['id']=='course-cuba'
   if i in final_updates:assert sha(b)==final_updates[i]['sha256']
   continue
  x=byid[i];assert sha(b)==x['sha256'];seen.add(i)
  assert body.count('\n## Resources\n')==1 and 'oldid=' not in body,i
  links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
  assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
  assert len({u for _,u in links})==len(links);sources.update(u for _,u in links)
  figures=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
  assert len(set(figures))>=2 and all(f in m['assets'] and (ROOT/f).is_file() for f in figures),i
  imgs.update(figures)
  if l['role']=='connection':assert sha(b)==origins[l['originalCourseId']],i
  assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',body,re.M|re.I),i
assert seen==set(byid) and pseen==set(presby)
assert len(allids)>=2096 and len(imgs)==120
assert imgs=={str(p.relative_to(ROOT)) for p in (ROOT/'shared-assets').glob('p1-*.png')}
assert sum(x['courseId'] in scopeids for x in led)+len(pres)==162
ret=j('examples/priority1-integration/retired-sources.json')
assert len(ret)==len({x['id'] for x in ret}) and not {x['id'] for x in ret}&allsrc
print(f'PASS Priority 1: {len(canonical)} canonical, {len(led)} synchronized entries; {len(imgs)} new local graphics, {len(sources)} unique URLs, {len(pres)} retained in-scope entries, 1 excluded copy, source parity & arithmetic')

# Subsequent additive editions may increase the catalog count; 1.17 baseline ledger verifies original identities.
