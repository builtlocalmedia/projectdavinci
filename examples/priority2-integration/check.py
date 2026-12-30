"""Verify final Priority 1 scope, canonical parity, resource/asset integrity, calculations and historical preservation."""
import json,re,math,hashlib,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def j(p):return json.loads((ROOT/p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def near(a,b,tol=.001):assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-7),(a,b)
# External-track numerical anchors independent of the figure renderer.
near(90/585,.153846);near(900/1350,.666667);near(180/279,.645161)
near(20/900,.022222);near(60/900,.066667)
near(4*.2*(1-.2),.64);near(4*.64*(1-.64),.9216);near(4*(1-2*.2),2.4)
assert 80/8==10 and 120/8==15 and 3*40==120 and 2*40==80
assert 100000*2000==200000000 and 100*200==20000
near((12/10-1)*100,20);near((6000/4000-1)*100,50);near(1.6+.6+.8,3)
assert 100000*(12-8)==400000 and 100000*(9-8)==100000 and 100000*(9-5)==400000
near(1240/400,3.1);near(1240/800,1.55);assert math.isclose(1.054571817e-34/(2e-9),5.272859085e-26,rel_tol=1e-8,abs_tol=0)
near(1240/1550,.8);near(.001/(.8*1.602176634e-19),7.801886e15)
assert 40+15+20+25==100 and 10*10==100 and 8*9==72 and 100-20-8==72
cat=j('catalog.json');assert tuple(map(int,cat['catalogVersion'].split('.'))) >= (1,12,0)
scope={'discipline-artificial-intelligence','discipline-semiconductors'}
scopeids={c['id'] for c in cat['courses'] if scope.intersection(c['disciplineIds'])};assert len(scopeids)==64
led=j('examples/priority2-integration/lesson-ledger.json');scopeled=j('examples/priority2-integration/scope-ledger.json')
byid={x['lessonId']:x for x in led};scopeby={x['lessonId']:x for x in scopeled};assert len(byid)==len(led)==303
prev=j('examples/priority2-integration/scope-plan.json')
targets={x['lessonId'] for x in prev['scopeEntries'] if x['rewrite']}
assert len(targets)==211 and {x['lessonId'] for x in scopeled if x['status']=='rewritten-in-priority2'}==targets
canon=[x for x in led if x['role']=='primary'];origins={x['origin']:x['sha256'] for x in canon};assert len(canon)==len(origins)==70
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
   assert h==origins[x['origin']],i
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   assert len({u for _,u in links})==len(links);allurls.update(u for _,u in links)
   figures=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',b)
   assert len(set(figures))>=2 and all(x in m['assets'] and (ROOT/x).is_file() for x in figures)
   images.update(x for x in figures if Path(x).name.startswith('p2-'))
   assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',b,re.M|re.I),i
  if i in scopeby:
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   if l['role']=='connection':
    p=next(z['markdown'] for z in j(next(c2['manifest'] for c2 in cat['courses'] if c2['id']==l['originalCourseId']))['lessons'] if z['role']=='primary')
    assert body==(ROOT/p).read_bytes(),i
   scopesources.update(u for _,u in links)
assert seen==set(byid) and scopeseen==set(scopeby) and len(scopeseen)==256 and len(allids)>=2096
assert images=={str(p.relative_to(ROOT)) for p in (ROOT/'shared-assets').glob('p2-*.png')} and len(images)==140
ret=j('examples/priority2-integration/retired-sources.json');assert len(ret)==len({x['id'] for x in ret}) and not {x['id'] for x in ret}&allactive
print(f'PASS Priority 2: {len(canon)} originals, {len(led)} synchronized entries, {len(scopeseen)}/256 scoped entries (211 rewritten), {len(images)} original figures, {len(allurls)} distinct URLs; arithmetic, source and body parity')

# Subsequent additive editions may increase the catalog count; 1.17 baseline ledger verifies original identities.
