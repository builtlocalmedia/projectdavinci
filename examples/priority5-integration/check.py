"""Verify final Priority 1 scope, canonical parity, resource/asset integrity, calculations and historical preservation."""
import json,re,math,hashlib,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def j(p):return json.loads((ROOT/p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def near(a,b,tol=.001):assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-7),(a,b)
# Independent City and Opportunity calculations (models except dated census counts).
near(12/18*60,40);near(20/60*60,20)
assert 60000+5000*18==150000 and 100000+5000*8==140000
assert 400000/400+100==1100 and 400000/1600+100==350
assert 2000*3==6000 and 2000*5==10000
assert 40000/250==160
near(300/40,7.5);near(290/55,5.272727)
near(1-639111/1849568,.65445)
assert 20000000/40000==500 and 120000/30==4000 and 400000/200==2000
assert -100+904+21-4==821 and 929+2889+607-44==4381 and 126-129+376+7==380
assert 9500+500==10000 and 9860+620==10480
assert 50*8760==438000 and 30*8760==262800
near(20578+141.7,20719.7);near(315.36-78.84-190-50,-3.48)
cat=j('catalog.json');assert tuple(map(int,cat['catalogVersion'].split('.'))) >= (1,15,0)
scope={'discipline-trade-logistics','discipline-connectivity'}
scopeids=set(j('examples/priority5-integration/scope-plan.json')['scopeCourseIds']);assert len(scopeids)==5
led=j('examples/priority5-integration/lesson-ledger.json');scopeled=j('examples/priority5-integration/scope-ledger.json')
byid={x['lessonId']:x for x in led};scopeby={x['lessonId']:x for x in scopeled};assert len(byid)==len(led)
prev=j('examples/priority5-integration/scope-plan.json')
targets={x['lessonId'] for x in prev['scopeEntries'] if x['rewrite']}
assert len(targets)==34 and {x['lessonId'] for x in scopeled if x['status']=='rewritten-in-priority5'}==targets
canon=[x for x in led if x['role'] in ('primary','chapter')];origins={x['origin']:x['sha256'] for x in canon};assert len(canon)==len(origins)==40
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
   if x['mode']=='enhanced':
    assert sha(re.sub(r'!\[[^\n]+\]\(../../../shared-assets/p5-city-opportunity-[^)]+\)\n\n','',b).encode())==x['priorSha256'],i
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   assert len({u for _,u in links})==len(links);allurls.update(u for _,u in links)
   figures=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',b)
   assert len(set(figures))>=2 and all(x in m['assets'] and (ROOT/x).is_file() for x in figures)
   images.update(x for x in figures if Path(x).name.startswith('p5-'))
   assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',b,re.M|re.I),i
  if i in scopeby:
   assert b.count('\n## Resources\n')==1 and 'oldid=' not in b,i
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',b.split('\n## Resources\n')[1],re.M)
   assert links and [(src[k]['label'],src[k]['url']) for k in l['sourceIds']]==links,i
   if l['role']=='connection':
    p=next(z['markdown'] for z in j(next(c2['manifest'] for c2 in cat['courses'] if c2['id']==l['originalCourseId']))['lessons'] if z['role']=='primary')
    assert body==(ROOT/p).read_bytes(),i
   scopesources.update(u for _,u in links)
assert seen==set(byid) and scopeseen==set(scopeby) and len(scopeseen)==40 and len(allids)>=2096
assert images=={str(p.relative_to(ROOT)) for p in (ROOT/'shared-assets').glob('p5-*.png')} and len(images)==74
ret=j('examples/priority5-integration/retired-sources.json');assert len(ret)==len({x['id'] for x in ret}) and not {x['id'] for x in ret}&allactive
print(f'PASS Priority 5: {len(canon)} originals, {len(led)} synchronized entries, {len(scopeseen)}/40 scoped chapters (34 rewritten, 6 visually enhanced), {len(images)} original figures, {len(allurls)} distinct URLs; arithmetic, source and body parity')

# Subsequent additive editions may increase the catalog count; 1.17 baseline ledger verifies original identities.
