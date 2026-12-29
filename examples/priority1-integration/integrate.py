"""One-time 1.9.0 -> 1.10.0 integration. Run on baseline manifest/catalog only."""
import json,re,hashlib,math,datetime,subprocess,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
import os
os.chdir(ROOT)
def load(p):return json.loads(Path(p).read_text())
def save(p,d):Path(p).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def entry(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def sha(b):return hashlib.sha256(b).hexdigest()
cat=load('catalog.json');assert cat['catalogVersion']=='1.9.0'
scope={'discipline-energy','discipline-critical-materials','discipline-commodities'}
scopeids={c['id'] for c in cat['courses'] if scope.intersection(c['disciplineIds'])}
assert len(scopeids)==36
keep={'course-'+x for x in ['copper','uranium','solar-and-wind-economics','battery-storage','european-energy-security','nuclear-fuel-cycle']}
base='28554e401d973770b7c9bf0488ead72911f615ad'
origins={};canonical={}
for c in cat['courses']:
 if c['id'] not in scopeids:continue
 m=load(c['manifest'])
 for l in m['lessons']:
  if l['role'] not in ('primary','chapter'):continue
  p=Path(l['markdown']);b=p.read_bytes()
  before=subprocess.check_output(['git','show',f'{base}:{p}'])
  if c['id'] in keep:assert b==before;continue
  assert b!=before,p
  assert b.decode().splitlines()[0]==before.decode().splitlines()[0],(str(p),b.decode().splitlines()[0],before.decode().splitlines()[0])
  canonical[l['id']]=(c['id'],p,b)
  if l['role']=='primary':origins[c['id']]=b
assert len(origins)==26 and len(canonical)==60
archive=[];stats=[];allnew=set();count=0;pruned=[];ledger=[];excluded=[];preserved=[];total_scope=0;scope_hits=0
reg=Path('CURRICULUM_QUALITY_REGISTER.md').read_text()
for c in cat['courses']:
 m=load(c['manifest']);in_scope=c['id'] in scopeids
 hits=[l for l in m['lessons'] if l['id'] in canonical or l['originalCourseId'] in origins]
 if c['id']=='course-cuba':
  excluded.extend(dict(courseId=c['id'],lessonId=l['id'],origin=l['originalCourseId'],reason='Preserve previously excluded Cuba package') for l in hits);continue
 if not hits and not in_scope:continue
 assert not c['manifest'].startswith('courses/atlas-')
 old=load(m['sources']);src=[];used=set()
 if in_scope:total_scope+=len(m['lessons'])
 for l in m['lessons']:
  prior=[s for s in old if s['lessonId']==l['id']]
  if l not in hits:
   src.extend(prior)
   if in_scope:
    b=Path(l['markdown']).read_bytes()
    preserved.append(dict(courseId=c['id'],lessonId=l['id'],origin=l['originalCourseId'],role=l['role'],sha256=sha(b),classification='previously-modernized' if l['originalCourseId'] in keep or ('\n## Resources\n' in b.decode() and 'oldid=' not in b.decode() and re.search(r'!\[',b.decode()) and l['originalCourseId'] not in scopeids) else 'external-legacy'))
   continue
  p=Path(l['markdown'])
  b=canonical[l['id']][2] if l['id'] in canonical else origins[l['originalCourseId']]
  p.write_bytes(b);body=b.decode()
  assert body.count('\n## Resources\n')==1,p
  images=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
  assert len(set(images))>=2,(p,images)
  for x in images:
   assert Path(x).is_file(),x
   if x not in m['assets']:m['assets'].append(x)
   if Path(x).name.startswith('p1-'):allnew.add(x)
  links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M);assert links,p
  assert len({u for _,u in links})==len(links),(p,links)
  rec=[]
  for i,(label,url) in enumerate(links,1):
   match=next((s for s in prior if s['label']==label and s['url']==url and s['id'] not in used),None)
   if match is None:match=dict(id=l['id'].replace('lesson-','source-',1)+f'-p1-{i}',label=label,url=url,lessonId=l['id'])
   used.add(match['id']);rec.append(match)
  l['sourceIds']=[s['id'] for s in rec];src.extend(rec)
  archive.extend(dict(s,courseId=c['id'],supersededIn='1.10.0') for s in prior if s['id'] not in used)
  ledger.append(dict(courseId=c['id'],lessonId=l['id'],origin=l['originalCourseId'],role=l['role'],title=l['title'],words=len(re.findall(r"\w+(?:[’'-]\w+)*",body.split('\n## Resources\n')[0])),figures=len(images),sources=len(links),sha256=sha(b)))
 if hits:
  metadata=json.dumps({k:v for k,v in m.items() if k!='assets'},ensure_ascii=False)
  markdown='\n'.join(Path(l['markdown']).read_text() for l in m['lessons'])
  removed=[x for x in m['assets'] if x.startswith('shared-assets/') and x not in markdown and x not in metadata]
  m['assets']=[x for x in m['assets'] if x not in removed]
  pruned.extend((c['id'],x) for x in removed)
  oldver=m['version'].split('.')
  m['version']=f'{oldver[0]}.{int(oldver[1])+1}.0'
  m['wordCount']=sum(len(re.findall(r"\w+(?:[’'-]\w+)*",Path(l['markdown']).read_text())) for l in m['lessons'])
  m['estimatedMinutes']=math.ceil(m['wordCount']/200)
  save(m['sources'],src);save(c['manifest'],m)
  files=sorted(({str(p) for p in Path(c['manifest']).parent.rglob('*') if p.is_file()}-{c['fileIndex']})|set(m['assets']))
  inv=[entry(p) for p in files];save(c['fileIndex'],inv)
  for k in c.keys()-{'manifest','fileIndex','downloadBytes','sha256'}:c[k]=m[k]
  c['downloadBytes']=sum(x['bytes'] for x in inv)+Path(c['fileIndex']).stat().st_size
  c['sha256']=sha(''.join(x['sha256']+'  '+x['path']+'\n' for x in inv).encode())
  count+=len(hits)
  if in_scope:scope_hits+=len(hits)
  stats.append((c['id'],m['title'],m['version'],len(hits),len(m['lessons']),len(removed),in_scope))
 pattern=r'^\| \['+re.escape(c['id'])+r'\]\([^\n]+$'
 match=re.search(pattern,reg,re.M);assert match,c['id']
 row=match.group().split(' | ');assert len(row)==12
 row[2]=m['version']
 if in_scope:row[3]='P'
 if hits:
  for i in range(4,9):row[i]='W'
  row[9]='P';row[10]='W'
 olde=row[11].removesuffix(' |')
 extra=f'[Priority 1 review](./PRIORITY1_MODERNIZATION.md) ({len(hits)} rewritten entries; {len(m["lessons"])-len(hits)} preserved)'
 row[11]=(olde+'; ' if olde!='—' else '')+extra+' |'
 reg=reg[:match.start()]+' | '.join(row)+reg[match.end():]
assert total_scope==162 and len(preserved)+scope_hits==162
assert allnew=={str(p) for p in Path('shared-assets').glob('p1-*.png')},(allnew,{str(p) for p in Path('shared-assets').glob('p1-*.png')}-allnew)
assets=load(cat['assets']);assets.extend(entry(p) for p in sorted(allnew));save(cat['assets'],assets)
cat['catalogVersion']='1.10.0';cat['lastUpdated']=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='milliseconds');save('catalog.json',cat)
out=Path('examples/priority1-integration')
for name,value in [('retired-sources',archive),('package-changes',stats),('pruned-package-assets',pruned),('lesson-ledger',ledger),('preserved-scope-entries',preserved),('excluded-copy',excluded)]:save(out/(name+'.json'),value)
reg=reg.replace('Unchanged packages remain at their previously reviewed baseline.','The [Priority 1 review](PRIORITY1_MODERNIZATION.md) covers Energy, Critical Materials and Commodity Markets & Trading; six previously rewritten canonical lessons are preserved. The evidence ledger distinguishes all rewritten entries, retained connections, and excluded Cuba copy. Publication follows release validation. Unchanged packages remain at their previously reviewed baseline.')
Path('CURRICULUM_QUALITY_REGISTER.md').write_text(reg)
print('entries',count,'scope hits',scope_hits,'packages',len(stats),'scope preserved',collections.Counter(x['classification'] for x in preserved),'assets',len(allnew),'retired',len(archive),'pruned',len(pruned),'excluded',excluded)
