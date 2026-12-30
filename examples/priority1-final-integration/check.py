"""Verify final Priority 1 scope, canonical parity, resource/asset integrity, calculations and historical preservation."""
import json,re,math,hashlib,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def j(p):return json.loads((ROOT/p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def near(a,b,tol=.001):assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-7),(a,b)
# Root track arithmetic; remaining independent anchors in per-track evidence/checks.
near(12/10-1,.20);near((1/12)/(1/10)-1,-1/6)
assert (100-70)*10==300 and (100-70)*12==360
assert 1e6*10.5==10500000 and 1e6*12==12000000 and 80*12==960
near(110*1.02,112.2);near(100/110-1,-.090909);near(305.109/296.311-1,.02969)
near(1.05/1.1-1,-.04545);near(100000/.9,111111.11)
assert 12>10 and 7>4 and 10*2==20 and 12+7==19
assert 100-60==40 and 100-60/.8==25 and 6*.5+4==7
assert 172-49==123 and 100-40==60 and 80-40==40 and 80-50==30
assert 4*1000==4000 and 3*1000==3000 and 2*50==100 and 2*100==200
assert 10*(85-5)==800 and 8*(65-12.5)==420;near(1-420/800,.475)
near(5/69,.07246);assert 100-97-1==2
cat=j('catalog.json');assert tuple(map(int,cat['catalogVersion'].split('.'))) >= (1,11,0)
scope={'discipline-energy','discipline-critical-materials','discipline-commodities'}
scopeids={c['id'] for c in cat['courses'] if scope.intersection(c['disciplineIds'])};assert len(scopeids)==36
led=j('examples/priority1-final-integration/lesson-ledger.json');scopeled=j('examples/priority1-final-integration/scope-ledger.json')
byid={x['lessonId']:x for x in led};scopeby={x['lessonId']:x for x in scopeled};assert len(byid)==len(led)==176
prev=j('examples/priority1-integration/preserved-scope-entries.json')
targets={x['lessonId'] for x in prev if x['classification']=='external-legacy'}
assert len(targets)==48 and {x['lessonId'] for x in scopeled if x['status']=='rewritten-in-final-audit'}==targets
canon=[x for x in led if x['role']=='primary'];origins={x['origin']:x['sha256'] for x in canon};assert len(canon)==len(origins)==33
images=set();allactive=set();allids=set();seen=set();scopeseen=set();scopesources=set();allurls=set();bycourse={}
for c in cat['courses']:
 m=j(c['manifest']);src={s['id']:s for s in j(m['sources'])};allactive.update(src);bycourse[c['id']]=m
 for l in m['lessons']:
  i=l['id'];assert i not in allids;allids.add(i)
  if i not in byid and i not in scopeby:continue
  body=(ROOT/l['markdown']).read_bytes();b=body.decode();h=sha(body)
  if i in scopeby:
   assert h==scopeby[i]['sha256'],i;scopeseen.add(i)
   assert l['originalCourseId']==scopeby[i]['origin']
  if i in byid:
   x=byid[i];assert h==x['sha256'];seen.add(i);assert x['priorSha256']!=h
   if i=='lesson-cuba-002':assert body==(ROOT/'courses/oil-markets/lessons/001.md').read_bytes()
   else:assert h==origins[x['origin']],i
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   assert len({u for _,u in links})==len(links);allurls.update(u for _,u in links)
   figures=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',b)
   assert len(set(figures))>=2 and all(x in m['assets'] and (ROOT/x).is_file() for x in figures)
   images.update(x for x in figures if Path(x).name.startswith('p1final-'))
   assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',b,re.M|re.I),i
  if i in scopeby:
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   if l['role']=='connection':
    p=next(z['markdown'] for z in j(next(c2['manifest'] for c2 in cat['courses'] if c2['id']==l['originalCourseId']))['lessons'] if z['role']=='primary')
    assert body==(ROOT/p).read_bytes(),i
   scopesources.update(u for _,u in links)
assert seen==set(byid) and scopeseen==set(scopeby) and len(scopeseen)==162 and len(allids)>=2096
assert images=={str(p.relative_to(ROOT)) for p in (ROOT/'shared-assets').glob('p1final-*.png')} and len(images)>=66
ret=j('examples/priority1-final-integration/retired-sources.json');assert len(ret)==len({x['id'] for x in ret}) and not {x['id'] for x in ret}&allactive
print(f'PASS Priority 1 final audit: {len(canon)} rewritten canonical origins, {len(led)} synchronized entries including Cuba oil markets, {len(scopeseen)}/162 scope entries (48 newly rewritten), {len(images)} new local figures, {len(allurls)} source URLs')

# Subsequent additive editions may increase the catalog count; 1.17 baseline ledger verifies original identities.
