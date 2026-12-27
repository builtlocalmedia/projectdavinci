"""Python 3.10+ | run from any directory. Failure exits nonzero."""
import json,hashlib,re,sys
from pathlib import Path
from urllib.parse import unquote
from jsonschema import Draft202012Validator,FormatChecker
from markdown_it import MarkdownIt
root=Path(__file__).resolve().parents[1]
schemas={}
seen=set()
owners={}
checks=[]
md=MarkdownIt()
def require(test,message):
 if not test:raise ValueError(message)
def safe(p):
 q=(root/p).resolve()
 require(not Path(p).is_absolute() and q.is_relative_to(root) and q.is_file() and q.relative_to(root).as_posix()==p,'Missing or unsafe path '+p)
 return q
def strict(pairs):
 require(len(dict(pairs))==len(pairs),'Duplicate JSON key')
 return dict(pairs)
def parse(p):
 return json.loads(safe(p).read_text(encoding='utf8'),object_pairs_hook=strict)
def read(p,key):
 d=parse(p)
 try:schemas[key].validate(d)
 except Exception as e:raise ValueError(p+' '+str(e)[:350])
 return d
def register(row):
 uid=row['id'];require(uid not in seen,'Duplicate ID '+uid);seen.add(uid);return uid
def sha(b):return hashlib.sha256(b).hexdigest()
def verify(files):
 require(len(files)==len({x['path'] for x in files}),'Repeated file')
 for f in files:
  b=safe(f['path']).read_bytes()
  require(len(b)==f['bytes'] and sha(b)==f['sha256'],'Bad SHA or size '+f['path'])
def refs(ls,valid):
 for x in ls:require(x in valid,'Unresolved reference '+x)
def checkmd(p,allowed):
 body=safe(p).read_text(encoding='utf8')
 require(body.strip(),'Empty lesson '+p)
 for token in md.parse(body):
  for t in token.children or [token]:
   if t.type=='image' or (t.type=='link_open' and not t.attrGet('href').startswith(('http://','https://','#'))):
    target=unquote((t.attrGet('src') if t.type=='image' else t.attrGet('href')).split('#')[0])
    require(target and not target.startswith('/') and ':' not in target,'Bad relative target '+target)
    dest=(root/p).parent.joinpath(target).resolve().relative_to(root).as_posix()
    safe(dest);require(dest in allowed,'Missing from course inventory '+dest)
   if t.type.startswith('html'):require('<img' not in t.content.lower(),'Use Markdown images in '+p)
 return len(re.findall(r"\w+(?:[’'-]\w+)*",body))
def main():
 for f in (root/'schema').glob('*.schema.json'):
  schema=parse('schema/'+f.name);Draft202012Validator.check_schema(schema)
  schemas[f.name.split('.')[0]]=Draft202012Validator(schema,format_checker=FormatChecker())
 cat=read('catalog.json','catalog');tax=read(cat['disciplines'],'disciplines')
 ds={register(v):v['guide'] for v in tax['disciplines']}
 subjects={register(v):v['disciplineId'] for v in tax['subjects']};refs(subjects.values(),ds)
 assets=read(cat['assets'],'files');verify(assets)
 shared={a['path'] for a in assets}
 cs={register(c) for c in cat['courses']}
 require({c['manifest'] for c in cat['courses']}=={p.relative_to(root).as_posix() for p in (root/'courses').glob('*/course.json')},'Course inventory mismatch')
 for path in read(cat['paths'],'paths')['paths']:
  register(path);checks.extend(path['steps'])
 for c in cat['courses']:
  cid=c['id'];m=read(c['manifest'],'course');folder=Path(c['manifest']).parent
  require(all(c[k]==m[k] for k in c.keys()-{'manifest','fileIndex','downloadBytes','sha256'}),'Metadata mismatch '+cid)
  refs(m['disciplineIds'],ds);refs(m['subjectIds'],subjects);refs(m['relatedCourseIds'],cs)
  require(m['subjectIds'] and all(subjects[t] in m['disciplineIds'] for t in m['subjectIds']),'Taxonomy '+cid)
  if m['guideId']:require(ds[m['guideId']]==m['disciplineGuide'],'Guide '+cid)
  require(len(m['chapters'])==c['chapterCount'] and len(m['lessons'])==c['lessonCount']>0,'Counts '+cid)
  inventory=read(c['fileIndex'],'files');files={f['path'] for f in inventory}
  actual={f.relative_to(root).as_posix() for f in (root/folder).rglob('*') if f.is_file()}-{c['fileIndex']}
  require(files==actual|set(m['assets']),'File set '+cid)
  refs(m['assets'],actual|shared);refs([m['sources'],m['quizzes']],actual)
  if c['cover']:refs([c['cover']],m['assets'])
  src={register(u):u['lessonId'] for u in read(m['sources'],'sources')}
  words=0;local=set()
  for l in m['lessons']:
   schemas['lesson'].validate(l);lid=register(l);local.add(lid);owners[lid]=cid
   checks.extend(l['related']);refs([l['originalCourseId']],cs)
   require(l['markdown'] in actual,'Lesson '+lid);words+=checkmd(l['markdown'],files)
   if l['thumbnail']:refs([l['thumbnail']],m['assets'])
   for k in l['sourceIds']:require(src.get(k)==lid,'Source '+lid)
  refs(src.values(),local);require(words==c['wordCount'],'Word count '+cid)
  for ch in m['chapters']:register(ch);refs(ch['lessonIds'],local)
  for q in read(m['quizzes'],'quizzes'):
   register(q);refs([q['lessonId']],local);require(q['correctIndex']<len(q['answers']),'Answer index')
  verify(inventory)
  digest=sha(''.join(f['sha256']+'  '+f['path']+'\n' for f in sorted(inventory,key=lambda v:v['path'])).encode())
  require(digest==c['sha256'],'Course checksum '+cid)
  require(sum(f['bytes'] for f in inventory)+safe(c['fileIndex']).stat().st_size==c['downloadBytes'],'Download size '+cid)
 for r in checks:
  refs([r['courseId']],cs)
  if 'lessonId' in r:require(owners.get(r['lessonId'])==r['courseId'],'Lesson relationship '+str(r))
 print(f'PASS {len(ds)} disciplines, {len(subjects)} subjects, {len(cs)} packages, {len(owners)} lessons, {len(shared)} assets')
if __name__=='__main__':
 try:main()
 except Exception as e:sys.exit('FAIL '+str(e))
