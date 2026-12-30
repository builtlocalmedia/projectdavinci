"""Edition 1.17 builder; pinned to the verified 1.16 tree, run from repo root with that tree available."""
import json, re, math, hashlib, subprocess
from pathlib import Path
from datetime import datetime, timezone
R=Path(__file__).resolve().parents[2]
BASE='fb39e4618fdb3dc8f8de3c0a2b1cf0d89ba7188d'
D='discipline-interdisciplinary-studies'
GUIDE={'title':'Trace the causal chain','method':'Start with the physical process or historical institution. Follow its resource, capital, labor and information flows into observable outcomes. Distinguish evidence, mechanisms, alternative explanations and illustrative calculations.','example':'A factory’s technical capacity does not determine its profit: utilization, yield, demand, energy and financing jointly shape the result.'}
def j(p):return json.loads((R/p).read_text())
def base(p):return json.loads(subprocess.check_output(['git','show',BASE+':'+p],cwd=R))
def dump(p,x):(R/p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def packed(x):return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
def file(p):
 b=(R/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':sha(b)}
def course_id(s):return 'course-'+s
def oldlinks(s):return [course_id(x) for x in s.split()]
S=[
('how-nations-become-wealthy','How Nations Become Wealthy','Compare five historical development paths through institutions, energy, productivity, trade and mineral wealth.',[
'history-of-commerce-and-credit atlas-netherlands global-shipping','industrial-revolution productivity-and-growth history-of-knowledge-and-technology','atlas-japan productivity-and-growth study-who-makes-the-machines','atlas-south-korea comparative-advantage labor-force-participation','resource-curse dutch-disease sovereign-wealth-funds']),
('why-great-civilizations-decline','Why Great Civilizations Decline','Investigate fiscal capacity, environmental constraints, institutional adaptation and economic stagnation across five historical cases.',[
'roman-republic-and-empire byzantine-empire sovereign-debt','water-scarcity agricultural-economics complex-systems','water-scarcity study-how-a-city-earns-its-location complex-systems','ottoman-empire sovereign-debt history-of-commerce-and-credit','soviet-collapse productivity-and-growth inflation-and-deflation']),
('the-hidden-systems-behind-civilization','The Hidden Systems Behind Civilization','Follow water, energy, materials, freight and infrastructure finance into everyday urban life.',[
'water-scarcity freshwater-geopolitics study-the-industrial-foundations-of-civilization','study-power-from-fuel-to-busbar electricity-basics water-scarcity','study-the-industrial-foundations-of-civilization study-who-makes-the-machines study-how-a-city-earns-its-location','us-freight-rail global-shipping study-the-physical-commodity-desk','study-location-decisions-and-regional-wealth geography-of-opportunity study-real-estate-credit-and-leverage']),
('anatomy-of-a-global-economic-crisis','Anatomy of a Global Economic Crisis','Trace mortgage finance, funding markets, trade contagion and sovereign risk through historical crises.',[
'banking-crises study-real-estate-credit-and-leverage','study-rates-and-the-global-cycle bank-money-creation','global-shipping study-rates-and-the-global-cycle','sovereign-debt europe','monetary-policy quantitative-easing-and-tightening']),
('from-geopolitical-event-to-corporate-earnings','From Geopolitical Event to Corporate Earnings','Follow documented events through corporate operations and actual company disclosures; distinguish measured effects from attribution.',[
'global-shipping study-from-world-events-to-earnings study-earnings-quality-and-the-annual-report','natural-gas-production study-from-world-events-to-earnings study-reading-a-company-from-its-accounts','comparative-advantage study-from-world-events-to-earnings agricultural-economics','chip-export-controls study-from-world-events-to-earnings study-earnings-quality-and-the-annual-report','foreign-exchange study-from-world-events-to-earnings study-reading-a-company-from-its-accounts']),
('the-economics-of-strategic-technologies','The Economics of Strategic Technologies','Connect fabrication, computation, electricity contracts, productivity and industrial subsidies through capital allocation.',[
'chip-fabrication fabless-business-model study-reading-a-company-from-its-accounts','ai-accelerators cloud-infrastructure study-valuation-across-industries','ai-electricity-demand data-center-power-distribution study-power-from-fuel-to-busbar','ai-and-employment productivity-and-growth ai-agents','chip-export-controls nearshoring-and-reshoring study-what-a-business-is-worth'])
]
def build():
 cat=base('catalog.json');tax=base('disciplines.json');paths=base('paths.json');assetindex=base('shared-assets/index.json')
 oldcat=cat['courses'][:];oldtax=json.loads(json.dumps(tax));oldpaths=json.loads(json.dumps(paths));oldassets=assetindex[:]
 oldman={c['id']:j(c['manifest']) for c in oldcat}
 baseline={'tree':BASE,'catalogCourses':{c['id']:packed(c) for c in oldcat},'oldLessonIds':packed(sorted(l['id'] for m in oldman.values() for l in m['lessons'])),'assetPrefix':packed(oldassets),'assetCount':len(oldassets),'disciplines':packed(oldtax['disciplines']),'subjects':packed(oldtax['subjects']),'disciplineCount':len(oldtax['disciplines']),'subjectCount':len(oldtax['subjects']),'paths':packed(oldpaths['paths']),'pathCount':len(oldpaths['paths'])}
 dump('examples/interdisciplinary-integration/baseline.json',baseline)
 tax['disciplines'].append({'id':D,'title':'Interdisciplinary studies','guide':GUIDE})
 known={c['id']:c for c in oldcat}
 template=oldcat[0]
 newassets=set();ledger=[]
 for slug,title,desc,rel in S:
  cid=course_id(slug);folder='courses/'+slug;sid='subject-'+slug
  tax['subjects'].append({'id':sid,'disciplineId':D,'title':title})
  chapters=[];lessons=[];src=[];assets=[];words=0;related=[]
  for i,connection in enumerate(rel,1):
   n=f'{i:03}';p=f'{folder}/lessons/{n}.md';body=(R/p).read_text();heading=body.splitlines()[0].removeprefix('# ')
   lid=f'lesson-{slug}-{n}';ch=f'chapter-{slug}-{n}'
   assert body.startswith('# ') and body.count('\n## Resources\n')==1,p
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
   assert links and len({u for _,u in links})==len(links),p
   sids=[]
   for k,(label,url) in enumerate(links,1):
    x=f'source-{slug}-{n}-{k}';sids.append(x);src.append({'id':x,'label':label,'url':url,'lessonId':lid})
   figs=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
   assert len(set(figs))>=2 and not newassets.intersection(figs),p
   for a in figs:assert (R/a).is_file(),a
   assets.extend(figs);newassets.update(figs)
   link=[]
   for r in oldlinks(connection):
    assert r in known,r
    rm=oldman[r];chosen=next((z for z in rm['lessons'] if z['role'] in ('primary','chapter')),rm['lessons'][0])
    link.append({'courseId':r,'lessonId':chosen['id']});related.append(r)
   chapters.append({'id':ch,'title':heading,'lessonIds':[lid]})
   lessons.append({'id':lid,'title':heading,'markdown':p,'sourceIds':sids,'thumbnail':None,'originalCourseId':cid,'related':link,'sourceCategory':'Interdisciplinary studies','role':'chapter','interactive':None})
   wc=len(re.findall(r"\w+(?:[’'-]\w+)*",body));words+=wc
   ledger.append({'lessonId':lid,'title':heading,'body':p,'sha256':sha(body.encode()),'wordCount':wc,'figures':figs,'sourceCount':len(links)})
  metadata={'id':cid,'title':title,'description':desc,'kind':'course','version':'1.0.0','disciplineIds':[D],'subjectIds':[sid],'cover':assets[0],'chapterCount':5,'lessonCount':5,'estimatedMinutes':math.ceil(words/200),'wordCount':words,'difficulty':None,'publicationStatus':'published','completeness':'introductory','originalRoute':None}
  m={**metadata,'disciplineGuide':GUIDE,'chapters':chapters,'lessons':lessons,'relatedCourseIds':list(dict.fromkeys(related+[course_id(t[0]) for t in S if t[0]!=slug])),'assets':assets,'sources':folder+'/sources.json','quizzes':folder+'/quizzes.json','guideId':D}
  dump(folder+'/course.json',m);dump(m['sources'],src);dump(m['quizzes'],[])
  entries=[file(p) for p in sorted({x.relative_to(R).as_posix() for x in (R/folder).rglob('*') if x.is_file() and x.name!='files.json'}|set(assets))]
  idx=folder+'/files.json';dump(idx,entries)
  cat['courses'].append({**metadata,'manifest':folder+'/course.json','fileIndex':idx,'downloadBytes':sum(x['bytes'] for x in entries)+(R/idx).stat().st_size,'sha256':sha(''.join(f"{x['sha256']}  {x['path']}\n" for x in entries).encode())})
 paths['paths'].append({'id':'path-interdisciplinary-systems-case-studies','title':'Interdisciplinary systems case studies','description':'A suggested sequence linking historical development, shared infrastructure, crises, corporate earnings and strategic technologies.','steps':[{'courseId':course_id(s[0])} for s in S]})
 assetindex.extend(file(p) for p in sorted(newassets))
 cat['catalogVersion']='1.17.0';cat['lastUpdated']=datetime.now(timezone.utc).isoformat(timespec='milliseconds')
 dump('catalog.json',cat);dump('disciplines.json',tax);dump('paths.json',paths);dump('shared-assets/index.json',assetindex);dump('examples/interdisciplinary-integration/lesson-ledger.json',ledger)
 print(len(cat['courses']),len(ledger),len(newassets),sum(x['wordCount'] for x in ledger),sum(x['sourceCount'] for x in ledger))
if __name__=='__main__':build()
