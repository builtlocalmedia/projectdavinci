"""Additive release check. Preserves the entire pre-edition package ledger."""
import json,re,hashlib,math
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def j(p):return json.loads((R/p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def packed(x):return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
b=j('examples/interdisciplinary-integration/baseline.json');cat=j('catalog.json')
old={c['id']:c for c in cat['courses'] if c['id'] in b['catalogCourses']}
assert len(old)==446 and {k:packed(v) for k,v in old.items()}==b['catalogCourses']
priorids=sorted(l['id'] for c in old.values() for l in j(c['manifest'])['lessons'])
assert len(priorids)==2096 and packed(priorids)==b['oldLessonIds']
tax=j('disciplines.json');paths=j('paths.json');assets=j('shared-assets/index.json')
assert packed(tax['disciplines'][:b['disciplineCount']])==b['disciplines']
assert packed(tax['subjects'][:b['subjectCount']])==b['subjects']
assert packed(paths['paths'][:b['pathCount']])==b['paths']
assert packed(assets[:b['assetCount']])==b['assetPrefix']
ledger=j('examples/interdisciplinary-integration/lesson-ledger.json')
byid={x['lessonId']:x for x in ledger};allfigs=set();seen=set();hashes=set();links=0
new=[c for c in cat['courses'] if c['disciplineIds']==['discipline-interdisciplinary-studies']]
assert len(new)==6 and len(ledger)==len(byid)==30
for c in new:
 m=j(c['manifest']);assert len(m['lessons'])==len(m['chapters'])==5
 assert j(m['quizzes'])==[];sources={s['id']:s for s in j(m['sources'])}
 localfig=set()
 for l in m['lessons']:
  x=byid[l['id']];body=(R/l['markdown']).read_bytes();s=body.decode()
  assert sha(body)==x['sha256'] and x['sha256'] not in hashes and l['id'] not in priorids
  hashes.add(x['sha256']);seen.add(l['id'])
  assert s.splitlines()[0]=='# '+l['title']== '# '+x['title']
  assert x['wordCount']>=800 and s.count('\n## Resources\n')==1
  refs=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',s.split('\n## Resources\n')[1],re.M)
  assert refs and len(set(u for _,u in refs))==len(refs)==x['sourceCount']
  assert [(sources[k]['label'],sources[k]['url']) for k in l['sourceIds']]==refs
  figs=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',s)
  assert figs==x['figures'] and len(set(figs))>=2 and not allfigs.intersection(figs)
  assert all((R/p).read_bytes().startswith(b'\x89PNG\r\n\x1a\n') for p in figs)
  allfigs.update(figs);localfig.update(figs)
  assert len(l['related'])>=2
  for r in l['related']:
   assert r['courseId'] in old and r['lessonId'] in {z['id'] for z in j(old[r['courseId']]['manifest'])['lessons']}
  links+=len(l['related'])
  assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',s,re.M|re.I)
 assert set(m['assets'])==localfig
assert seen==set(byid) and len(allfigs)==60
assert allfigs=={p.relative_to(R).as_posix() for p in (R/'shared-assets').glob('id-*.png')}
assert allfigs<={a['path'] for a in assets}
assert [s['courseId'] for s in next(p for p in paths['paths'] if p['id']=='path-interdisciplinary-systems-case-studies')['steps']]==[c['id'] for c in new]
assert math.isclose(900e6/900000+300,1300) and math.isclose(900e6/500000+300,2100)
assert round(3e6/(100*8760*.8)+1,2)==5.28 and round(3e6/(100*8760*.4)+1,2)==9.56
assert 70*8760*60+10e6==46792000 and 90*8760*60+10e6==57304000
assert round(46792000/(70*8760),2)==76.31 and round(57304000/(90*8760),2)==72.68
assert 1020/480==2.125 and 1080/400==2.7 and -100+160-15==45 and -100+80-15==-35
print(f'PASS 1.17 additive review: {len(old)} original packages, {len(priorids)} original lesson IDs, {len(new)} new packages, {len(ledger)} chapters, {len(allfigs)} figures, {links} cross-disciplinary lesson links; preserved taxonomy/path/asset prefixes.')
