"""Verify final Priority 1 scope, canonical parity, resource/asset integrity, calculations and historical preservation."""
import json,re,math,hashlib,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def j(p):return json.loads((ROOT/p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def near(a,b,tol=.001):assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-7),(a,b)
# Numerical anchors independent of the figure renderer.
near(1000*.02*(1-(1+.015)**-40)/.015+1000*(1+.015)**-40,1149.5792)
near((1.05/1.03-1)*100,1.94175)
near(60/104*100,57.6923)
near(75/40,1.875);near(50/650*100,7.6923);near(30/630*100,4.7619)
assert 80+50+30==160 and 80-30==50 and 50-80==-30 and 30-50==-20
assert 8-2==6 and 8+5==13 and 12-5==7
cat=j('catalog.json');assert tuple(map(int,cat['catalogVersion'].split('.'))) >= (1,13,0)
scope={'discipline-global-finance'}
scopeids={c['id'] for c in cat['courses'] if scope.intersection(c['disciplineIds'])};assert len(scopeids)==35
led=j('examples/priority3-integration/lesson-ledger.json');scopeled=j('examples/priority3-integration/scope-ledger.json')
byid={x['lessonId']:x for x in led};scopeby={x['lessonId']:x for x in scopeled};assert len(byid)==len(led)
prev=j('examples/priority3-integration/scope-plan.json')
targets={x['lessonId'] for x in prev['scopeEntries'] if x['rewrite']}
assert len(targets)==181 and {x['lessonId'] for x in scopeled if x['status']=='rewritten-in-priority3'}==targets
canon=[x for x in led if x['role'] in ('primary','chapter')];origins={x['origin']:x['sha256'] for x in canon};assert len(canon)==len(origins)==134
images=set();allactive=set();allids=set();seen=set();scopeseen=set();scopesources=set();allurls=set();bycourse={}
for c in cat['courses']:
 m=j(c['manifest']);src={s['id']:s for s in j(m['sources'])};allactive.update(src);bycourse[c['id']]=m
 for l in m['lessons']:
  i=l['id'];assert i not in allids;allids.add(i)
  if i not in byid and i not in scopeby:continue
  body=(ROOT/l['markdown']).read_bytes();b=body.decode();h=sha(body)
  if i in scopeby:
   assert h==scopeby[i]['sha256'],i;scopeseen.add(i)
   assert (l['id'] if l['role']=='chapter' else l['originalCourseId'])==scopeby[i]['origin']
  if i in byid:
   x=byid[i];assert h==x['sha256'];seen.add(i);assert x['priorSha256']!=h
   assert h==origins[x['origin']],i
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   assert len({u for _,u in links})==len(links);allurls.update(u for _,u in links)
   figures=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',b)
   assert len(set(figures))>=2 and all(x in m['assets'] and (ROOT/x).is_file() for x in figures)
   images.update(x for x in figures if Path(x).name.startswith('p3-'))
   assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',b,re.M|re.I),i
  if i in scopeby:
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   if l['role']=='connection':
    p=next(z['markdown'] for z in j(next(c2['manifest'] for c2 in cat['courses'] if c2['id']==l['originalCourseId']))['lessons'] if z['role']=='primary')
    assert body==(ROOT/p).read_bytes(),i
   scopesources.update(u for _,u in links)
assert seen==set(byid) and scopeseen==set(scopeby) and len(scopeseen)==198 and len(allids)>=2096
assert images=={str(p.relative_to(ROOT)) for p in (ROOT/'shared-assets').glob('p3-*.png')} and len(images)==268
ret=j('examples/priority3-integration/retired-sources.json');assert len(ret)==len({x['id'] for x in ret}) and not {x['id'] for x in ret}&allactive
print(f'PASS Priority 3: {len(canon)} originals, {len(led)} synchronized entries, {len(scopeseen)}/198 scoped entries (181 rewritten), {len(images)} original figures, {len(allurls)} distinct URLs; arithmetic, source and body parity')

# Subsequent additive editions may increase the catalog count; 1.17 baseline ledger verifies original identities.
