"""One-time integration of Priority 5 Industrial Systems and Manufacturing revisions from the verified 1.14.0 baseline."""
import json,re,hashlib,math,datetime,subprocess,collections,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];os.chdir(ROOT)
OUT=Path('examples/priority5-integration')
BASE='0acb1ab131c1f3542382bfbb6445c3d0db8aae69' # verified 1.14.0 published tree
def load(p):return json.loads(Path(p).read_text())
def save(p,d):Path(p).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def entry(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha(b))
def before(p):return subprocess.check_output(['git','show',f'{BASE}:{p}'])
cat=load('catalog.json');assert cat['catalogVersion']=='1.14.0'
plan=load(OUT/'scope-plan.json');assert plan['baseline']==BASE
scope={'discipline-industry','discipline-economic-geography'}
scopeids=set(plan['scopeCourseIds']);assert len(scopeids)==5
targets={x['lessonId']:x for x in plan['scopeEntries'] if x['rewrite']}
enhanced={x['lessonId'] for x in plan['scopeEntries'] if x['enhance']}
originids=set(plan['origins']);assert len(targets)==34 and len(enhanced)==6 and len(originids)==40
def key(l):return l['id'] if l['role']=='chapter' else l['originalCourseId']
origins={}
for c in cat['courses']:
 m=load(c['manifest'])
 for l in m['lessons']:
  if l['role'] not in ('primary','chapter') or key(l) not in originids:continue
  p=Path(l['markdown']);b=p.read_bytes();old=before(p)
  assert b!=old and b.decode().splitlines()[0]==old.decode().splitlines()[0],p
  if key(l) in enhanced:
   assert re.sub(r'!\[[^\n]+\]\(../../../shared-assets/p5-city-opportunity-[^)]+\)\n\n','',b.decode())==old.decode(),p
  origins[key(l)]=b
assert set(origins)==originids
for o,b in origins.items():
 body=b.decode(); assert body.count('\n## Resources\n')==1,o
 images=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
 assert len(set(images))==2 and all(Path(x).is_file() for x in images), (o,images)
 links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
 assert links and len({u for _,u in links})==len(links),(o,links)
archive=[];stats=[];allnew=set();count=0;pruned=[];ledger=[];scopeledger=[]
reg=Path('CURRICULUM_QUALITY_REGISTER.md').read_text()
for c in cat['courses']:
 m=load(c['manifest']);in_scope=c['id'] in scopeids
 hits=[l for l in m['lessons'] if key(l) in origins]
 if not hits and not in_scope:continue
 assert not c['manifest'].startswith('courses/atlas-')
 if hits:
  old=load(m['sources']);src=[];used=set()
  for l in m['lessons']:
   prior=[s for s in old if s['lessonId']==l['id']]
   if l not in hits:src.extend(prior);continue
   p=Path(l['markdown']);b=origins[key(l)]
   assert b!=before(p),l['id']
   p.write_bytes(b);body=b.decode()
   assert body.count('\n## Resources\n')==1,p
   images=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
   assert len(set(images))>=2,(p,images)
   for x in images:
    assert Path(x).is_file(),x
    if x not in m['assets']:m['assets'].append(x)
    if Path(x).name.startswith('p5-'):allnew.add(x)
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M);assert links,p
   assert len({u for _,u in links})==len(links),(p,links)
   rec=[]
   for i,(label,url) in enumerate(links,1):
    match=next((s for s in prior if s['label']==label and s['url']==url and s['id'] not in used),None)
    if match is None:match=dict(id=l['id'].replace('lesson-','source-',1)+f'-p5-{i}',label=label,url=url,lessonId=l['id'])
    used.add(match['id']);rec.append(match)
   l['sourceIds']=[s['id'] for s in rec];src.extend(rec)
   archive.extend(dict(s,courseId=c['id'],supersededIn='1.15.0') for s in prior if s['id'] not in used)
   ledger.append(dict(courseId=c['id'],lessonId=l['id'],origin=key(l),role=l['role'],mode='enhanced' if l['id'] in enhanced else 'rewritten',title=l['title'],words=len(re.findall(r"\w+(?:[’'-]\w+)*",body.split('\n## Resources\n')[0])),figures=len(images),sources=len(links),sha256=sha(b),priorSha256=sha(before(p))))
  metadata=json.dumps({k:v for k,v in m.items() if k!='assets'},ensure_ascii=False);markdown='\n'.join(Path(l['markdown']).read_text() for l in m['lessons'])
  removed=[x for x in m['assets'] if x.startswith('shared-assets/') and x not in markdown and x not in metadata]
  m['assets']=[x for x in m['assets'] if x not in removed];pruned.extend((c['id'],x) for x in removed)
  oldver=m['version'];v=oldver.split('.');m['version']=f'{v[0]}.{int(v[1])+1}.0'
  m['wordCount']=sum(len(re.findall(r"\w+(?:[’'-]\w+)*",Path(l['markdown']).read_text())) for l in m['lessons']);m['estimatedMinutes']=math.ceil(m['wordCount']/200)
  save(m['sources'],src);save(c['manifest'],m)
  files=sorted(({str(p) for p in Path(c['manifest']).parent.rglob('*') if p.is_file()}-{c['fileIndex']})|set(m['assets']));inv=[entry(p) for p in files];save(c['fileIndex'],inv)
  for k in c.keys()-{'manifest','fileIndex','downloadBytes','sha256'}:c[k]=m[k]
  c['downloadBytes']=sum(x['bytes'] for x in inv)+Path(c['fileIndex']).stat().st_size;c['sha256']=sha(''.join(x['sha256']+'  '+x['path']+'\n' for x in inv).encode())
  stats.append(dict(courseId=c['id'],title=m['title'],priorVersion=oldver,version=m['version'],rewrittenEntries=sum(l['id'] in targets for l in hits),enhancedEntries=sum(l['id'] in enhanced for l in hits),totalEntries=len(m['lessons']),prunedAssets=len(removed),priority5=in_scope))
 if in_scope:
  for l in m['lessons']:
   p=Path(l['markdown']);body=p.read_bytes()
   q='rewritten-in-priority5' if l['id'] in targets else 'visual-enhancement-priority5'
   assert body==origins[key(l)]
   scopeledger.append(dict(courseId=c['id'],lessonId=l['id'],origin=key(l),role=l['role'],sha256=sha(body),status=q))
 pattern=r'^\| \['+re.escape(c['id'])+r'\]\([^\n]+$'
 match=re.search(pattern,reg,re.M);assert match,c['id']
 row=match.group().split(' | ');assert len(row)==12
 row[2]=m['version']
 if in_scope:row[3]='P'
 if hits:
  for i in range(4,9):row[i]='W'
  row[9]='P';row[10]='W'
 olde=row[11].removesuffix(' |')
 extra=f"[Priority 5 modernization](./PRIORITY5_MODERNIZATION.md) ({sum(l['id'] in targets for l in hits)} rewritten, {sum(l['id'] in enhanced for l in hits)} visually enhanced)"
 row[11]=(olde+'; ' if olde!='—' else '')+extra+' |';reg=reg[:match.start()]+' | '.join(row)+reg[match.end():]
assert len(scopeledger)==40 and len(ledger)==40 and len(stats)==5
assert {x['lessonId'] for x in scopeledger if x['status']=='rewritten-in-priority5'}==set(targets)
assert allnew=={str(p) for p in Path('shared-assets').glob('p5-*.png')};assert len(allnew)==74
assets=load(cat['assets']);assets.extend(entry(p) for p in sorted(allnew));save(cat['assets'],assets);cat['catalogVersion']='1.15.0';cat['lastUpdated']=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='milliseconds');save('catalog.json',cat)
for name,v in [('retired-sources',archive),('package-changes',stats),('pruned-package-assets',pruned),('lesson-ledger',ledger),('scope-ledger',scopeledger)]:save(OUT/(name+'.json'),v)
reg=reg.replace('Unchanged packages remain at their previously reviewed baseline.','The [Priority 5 modernization](PRIORITY5_MODERNIZATION.md) reconciles 40 industrial systems and economic geography chapters: 34 rewritten and six already-original case studies visually enhanced. Publication follows Priority 5 release validation. Unchanged packages remain at their previously reviewed baseline.')
Path('CURRICULUM_QUALITY_REGISTER.md').write_text(reg)
print('entries',len(ledger),'scope',collections.Counter(x['status'] for x in scopeledger),'packages',len(stats),'in-scope packages changed',sum(x['priority5'] for x in stats),'new images',len(allnew),'retired',len(archive),'pruned',len(pruned))
