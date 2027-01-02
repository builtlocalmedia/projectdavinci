"""Edition 1.21 builder; pinned to the verified 1.20 tree, run from repo root with that tree available."""
import json, re, math, hashlib, subprocess
from pathlib import Path
from datetime import datetime, timezone
R=Path(__file__).resolve().parents[2]
BASE='af4d10778cd1092bf05f561b29b145adc662d8dd'
D='discipline-geopolitical-intelligence'
# Add an independent discipline alongside geopolitics, not a replacement.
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
('geo-intel-international-system','The International System & Sovereignty','States, sovereignty, recognition, non-state actors and historical evolution of the international system.', ['geography-of-power:1 world-war-ii:4','world-war-i:3 atlas-taiwan:2','world-war-ii:4 how-china-is-governed:1']),
('geo-intel-ir-theory','International Relations Theory','Realism, liberalism, constructivism and the comparative evaluation of causal explanations.', ['geography-of-power:7 security-dilemma:1','military-alliances:1 the-us-china-economic-relationship:1','world-war-i:3 study-intelligence-analysis-for-consultants:2']),
('geo-intel-national-power','National Power, Interests & Grand Strategy','Measuring power, comparing strategic priorities and explaining how resources become influence.', ['geography-of-power:1 demographics-and-military-power:1','military-strategy:1 how-china-is-governed:3','geography-of-power:6 supply-chain-resilience:1']),
('geo-intel-foreign-policy','Foreign Policy Decision-Making','Institutions, bureaucratic politics, leaders, beliefs and evidence behind foreign-policy choices.', ['how-china-is-governed:1 how-china-is-governed:4','military-strategy:1 how-china-is-governed:3','human-decision-making-and-behavioral-economics:4 study-intelligence-analysis-for-consultants:3']),
('geo-intel-diplomacy','Diplomacy, Bargaining & Negotiation','Negotiation, credible signals, institutional commitments and mediation.', ['military-strategy:4 human-decision-making-and-behavioral-economics:2','security-dilemma:1 study-intelligence-analysis-for-consultants:1','world-war-i:1 nato-collective-defense:1']),
('geo-intel-international-law','International Law, Institutions & Global Governance','Rules, treaty obligations, dispute settlement and enforcement through international institutions.', ['world-war-ii:4 europe:1','economic-sanctions:1 internet-governance:1','world-war-ii:1 atlas-taiwan:6']),
('geo-intel-alliances','Alliances, Deterrence & Escalation','Commitment credibility, reassurance, deterrence and systemic escalation risks.', ['military-alliances:1 nato-collective-defense:1','nuclear-deterrence:1 security-dilemma:1','world-war-i:2 security-dilemma:4']),
('geo-intel-war-peace','War, Peace & Conflict Resolution','Competing explanations for conflict, bargaining and the institutions of peace.', ['world-war-i:1 security-dilemma:1','military-strategy:4 world-war-i:2','world-war-ii:4 military-alliances:1']),
('geo-intel-political-economy','International Political Economy & Statecraft','Interdependence, distributional politics, economic restrictions and adaptation.', ['the-us-china-economic-relationship:1 trade-deficits:3','economic-sanctions:1 economic-warfare:1','from-geopolitical-event-to-corporate-earnings:4 supply-chain-resilience:1']),
('geo-intel-identity','Identity, Culture, Religion & Nationalism','Identity formation, religious and political institutions and nationalism without deterministic stereotypes.', ['world-war-i:3 atlas-taiwan:3','christianity-history:1 judaism-history:1','world-war-i:3 study-intelligence-analysis-for-consultants:2']),
('geo-intel-world-orders','Geopolitical Competition & World Orders','Polarity, institutional order, regional agency and competing explanations of great-power rivalry.', ['geography-of-power:7 world-war-ii:4','china-and-the-global-south:1 atlas-taiwan:6','the-us-china-economic-relationship:4 strategic-foresight-and-forecasting:7']),
('geo-intel-analyst-casebook','International Relations for the Analyst: Casebook','Source evaluation, competing explanations and a worked decision-focused geopolitical risk brief.', ['intelligence-agencies:2 study-intelligence-analysis-for-consultants:1','study-intelligence-analysis-for-consultants:2 geography-of-power:6','strategic-foresight-and-forecasting:7 from-geopolitical-event-to-corporate-earnings:1'])
]
BRIDGES=dict(zip([s[0] for s in S],['geo-intel-ir-theory','geo-intel-national-power','geo-intel-foreign-policy','geo-intel-diplomacy','geo-intel-war-peace','geo-intel-international-system','geo-intel-war-peace','geo-intel-diplomacy','geo-intel-national-power','geo-intel-foreign-policy','geo-intel-ir-theory','geo-intel-world-orders']))
GUIDE={'title':'Explain the mechanism, then test the judgment','method':'Specify actors, interests, institutions, evidence and time horizon. Compare alternative explanations, separate likelihood from evidential confidence, and trace implications for a defined decision.','example':'A trade restriction is not identical to a supply interruption; contract coverage, substitution, implementation and partner decisions determine the actual exposure.'}
def build():
 cat=base('catalog.json');tax=base('disciplines.json');paths=base('paths.json');assetindex=base('shared-assets/index.json')
 oldcat=cat['courses'][:];oldtax=json.loads(json.dumps(tax));oldpaths=json.loads(json.dumps(paths));oldassets=assetindex[:]
 oldman={c['id']:j(c['manifest']) for c in oldcat}
 baseline={'tree':BASE,'catalogCourses':{c['id']:packed(c) for c in oldcat},'oldLessonIds':packed(sorted(l['id'] for m in oldman.values() for l in m['lessons'])),'assetPrefix':packed(oldassets),'assetCount':len(oldassets),'disciplines':packed(oldtax['disciplines']),'subjects':packed(oldtax['subjects']),'disciplineCount':len(oldtax['disciplines']),'subjectCount':len(oldtax['subjects']),'paths':packed(oldpaths['paths']),'pathCount':len(oldpaths['paths'])}
 dump('examples/geointel-integration/baseline.json',baseline)
 assert not any(x['id']==D for x in tax['disciplines'])
 tax['disciplines'].append({'id':D,'title':'Geopolitical Intelligence','guide':GUIDE})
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
   links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)(?:[ \t]+—[^\n]*)?[ \t]*$',body.split('\n## Resources\n')[1],re.M)
   assert links and len({u for _,u in links})==len(links),p
   sids=[]
   for k,(label,url) in enumerate(links,1):
    x=f'source-{slug}-{n}-{k}';sids.append(x);src.append({'id':x,'label':label,'url':url,'lessonId':lid})
   figs=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
   assert len(set(figs))==2 and not newassets.intersection(figs),p
   for a in figs:assert (R/a).is_file(),a
   assets.extend(figs);newassets.update(figs)
   link=[]
   for spec in connection.split():
    slugref,idx=spec.split(':');r=course_id(slugref)
    assert r in known,r
    rm=oldman[r];chosen=rm['lessons'][int(idx)-1]
    link.append({'courseId':r,'lessonId':chosen['id']});related.append(r)
   target=BRIDGES[slug];link.append({'courseId':course_id(target),'lessonId':f'lesson-{target}-001'});related.append(course_id(target))
   chapters.append({'id':ch,'title':heading,'lessonIds':[lid]})
   lessons.append({'id':lid,'title':heading,'markdown':p,'sourceIds':sids,'thumbnail':None,'originalCourseId':cid,'related':link,'sourceCategory':'Geopolitical intelligence','role':'chapter','interactive':None})
   wc=len(re.findall(r"\w+(?:[’'-]\w+)*",body));words+=wc
   ledger.append({'lessonId':lid,'title':heading,'body':p,'sha256':sha(body.encode()),'wordCount':wc,'figures':figs,'sourceCount':len(links)})
  metadata={'id':cid,'title':title,'description':desc,'kind':'course','version':'1.0.0','disciplineIds':[D],'subjectIds':[sid],'cover':assets[0],'chapterCount':3,'lessonCount':3,'estimatedMinutes':math.ceil(words/200),'wordCount':words,'difficulty':None,'publicationStatus':'published','completeness':'introductory','originalRoute':None}
  m={**metadata,'disciplineGuide':GUIDE,'chapters':chapters,'lessons':lessons,'relatedCourseIds':list(dict.fromkeys(related+[course_id(BRIDGES[slug])])),'assets':assets,'sources':folder+'/sources.json','quizzes':folder+'/quizzes.json','guideId':D}
  dump(folder+'/course.json',m);dump(m['sources'],src);dump(m['quizzes'],[])
  entries=[file(p) for p in sorted({x.relative_to(R).as_posix() for x in (R/folder).rglob('*') if x.is_file() and x.name!='files.json'}|set(assets))]
  idx=folder+'/files.json';dump(idx,entries)
  cat['courses'].append({**metadata,'manifest':folder+'/course.json','fileIndex':idx,'downloadBytes':sum(x['bytes'] for x in entries)+(R/idx).stat().st_size,'sha256':sha(''.join(f"{x['sha256']}  {x['path']}\n" for x in entries).encode())})
 paths['paths'].append({'id':'path-geointel-international-relations','title':'Geopolitical Intelligence: International Relations','description':'Suggested sequence from IR foundations through diplomacy, security, political economy and applied public-source analyst practice; every course can be read independently.','steps':[{'courseId':course_id(s[0])} for s in S]})
 assetindex.extend(file(p) for p in sorted(newassets))
 cat['catalogVersion']='1.21.0';cat['lastUpdated']=datetime.now(timezone.utc).isoformat(timespec='milliseconds')
 dump('catalog.json',cat);dump('disciplines.json',tax);dump('paths.json',paths);dump('shared-assets/index.json',assetindex);dump('examples/geointel-integration/lesson-ledger.json',ledger)
 print(len(cat['courses']),len(ledger),len(newassets),sum(x['wordCount'] for x in ledger),sum(x['sourceCount'] for x in ledger))
if __name__=='__main__':build()
