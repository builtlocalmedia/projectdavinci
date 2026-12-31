"""Edition 1.18 builder; pinned to the verified 1.17 tree, run from repo root with that tree available."""
import json, re, math, hashlib, subprocess
from pathlib import Path
from datetime import datetime, timezone
R=Path(__file__).resolve().parents[2]
BASE='a0d9d5e72349df6f48d40aa47510c9e101b78223'
D='discipline-china-studies'
GUIDE={'title':'Read China as interconnected systems','method':'Start with the historical institution or physical process. Follow labor, materials, credit, authority and trade into observable outcomes. Separate official statistics, independent research, company disclosures, causal estimates and illustrative calculations.','example':'A rise in manufactured exports may involve imported components, domestic labor and capital, supplier networks and foreign demand; gross export value is not domestic value added.'}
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
('china-great-economic-transformation','China’s Great Economic Transformation','Follow rural reform, industrialization, trade integration and the transition towards higher productivity.',['agricultural-economics productivity-and-growth','industrial-revolution urbanization','comparative-advantage trade-deficits','productivity-and-growth how-nations-become-wealthy']),
('inside-chinas-manufacturing-machine','Inside China’s Manufacturing Machine','Understand industrial clusters, scale, yield, automation and delivered costs.',['just-in-time-manufacturing supply-chain-resilience','economies-of-scale manufacturing-yield','global-shipping comparative-advantage','automation-and-labor-shortages supply-chain-resilience']),
('understanding-chinas-financial-system','Understanding China’s Financial System','Trace bank balance sheets, monetary policy, nonbank credit and currency markets.',['bank-money-creation central-banking','monetary-policy inflation-and-deflation','banking-crises study-real-estate-credit-and-leverage','foreign-exchange financial-network-infrastructure']),
('chinas-property-market-and-debt-problem','China’s Property Market and Debt Problem','Explain land rights, developer funding, local-government debt and balance-sheet adjustment.',['study-real-estate-credit-and-leverage urbanization','banking-crises study-real-estate-credit-and-leverage','sovereign-debt study-rates-and-the-global-cycle','anatomy-of-a-global-economic-crisis banking-crises']),
('chinas-demographic-future','China’s Demographic Future','Understand fertility, migration, aging, pensions and productivity scenarios.',['china-demographics population-growth-and-decline','urbanization labor-force-participation','population-aging japan-demographics','productivity-and-growth automation-and-labor-shortages']),
('chinas-electric-vehicle-revolution','China’s Electric Vehicle Revolution','Explore demand, battery technology, vertically integrated manufacturing and trade.',['battery-storage economies-of-scale','battery-storage materials-science','manufacturing-yield study-reading-a-company-from-its-accounts','tariffs supply-chain-resilience']),
('chinas-critical-materials-empire','China’s Critical Materials Empire','Follow mineral extraction through processing, industrial demand and recycling.',['rare-earths materials-science','battery-storage study-the-physical-commodity-desk','rare-earths study-the-industrial-foundations-of-civilization','supply-chain-resilience study-the-physical-commodity-desk']),
('chinas-energy-and-power-systems','China’s Energy and Power Systems','Connect electricity generation, grid economics, demand and fuel markets.',['study-power-from-fuel-to-busbar electricity-basics','solar-and-wind-economics battery-storage','power-markets three-phase-power','oil-markets natural-gas-and-food-security']),
('chinas-quest-for-technological-self-sufficiency','China’s Quest for Technological Self-Sufficiency','Examine technological capability, semiconductor ecosystems, automation and research policy.',['history-of-knowledge-and-technology productivity-and-growth','china-semiconductor-industry chipmaking-equipment','manufacturing-yield automation-and-labor-shortages','the-economics-of-strategic-technologies chip-export-controls']),
('chinas-infrastructure-revolution','China’s Infrastructure Revolution','Investigate transport networks, urban investment, project finance and lifecycle economics.',['us-freight-rail urbanization','ports global-shipping','water-scarcity study-real-estate-credit-and-leverage','study-location-decisions-and-regional-wealth sovereign-debt']),
('chinas-food-and-water-security','China’s Food and Water Security','Connect farming productivity, imported feed, water allocation and resilience.',['global-food-production agricultural-economics','agricultural-supply-chains grain-exporters','water-scarcity freshwater-geopolitics','natural-gas-and-food-security supply-chain-resilience']),
('how-china-is-governed','How China Is Governed','Understand party-state institutions, regional implementation, policy planning and accountability.',['china atlas-china','sovereign-debt urbanization','productivity-and-growth history-of-knowledge-and-technology','china atlas-china']),
('state-capitalism-the-chinese-model','State Capitalism: The Chinese Model','Distinguish state ownership, corporate control, public investment and private-sector competition.',['study-reading-a-company-from-its-accounts china','sovereign-debt productivity-and-growth','bank-money-creation study-earnings-quality-and-the-annual-report','the-economics-of-strategic-technologies comparative-advantage']),
('china-and-the-global-south','China and the Global South','Explore infrastructure finance, sovereign debt and commodity trade across regions.',['global-shipping sovereign-debt','sovereign-debt africa','africa history-of-commerce-and-credit','study-the-physical-commodity-desk global-shipping']),
('the-us-china-economic-relationship','The US–China Economic Relationship','Explain trade balances, jobs, tariffs, technology restrictions and diversification.',['trade-deficits comparative-advantage','labor-force-participation productivity-and-growth','tariffs global-shipping','chip-export-controls supply-chain-resilience']),
('china-and-its-neighbors','China and Its Neighbors','Compare regional production, trade integration and energy relationships.',['atlas-japan atlas-south-korea atlas-taiwan','global-shipping comparative-advantage','atlas-india trade-deficits','atlas-russia oil-markets']),
('chinas-maritime-economy','China’s Maritime Economy','Follow ports, shipbuilding, terminal financial results and resource freight economics.',['ports global-shipping','container-ship-economics manufacturing-yield','study-reading-a-company-from-its-accounts ports','oil-markets oil-refining']),
('the-chinese-consumer-economy','The Chinese Consumer Economy','Connect household income, consumption, digital commerce and retail incentives.',['productivity-and-growth trade-deficits','china-demographics labor-force-participation','financial-network-infrastructure history-of-commerce-and-credit','study-reading-a-company-from-its-accounts human-decision-making-and-behavioral-economics']),
('the-history-of-modern-china','The History of Modern China','Trace the late Qing, Republican era, Mao-era institutions and reform-era transformation.',['china history-of-commerce-and-credit','china geography-of-power','china productivity-and-growth','china how-nations-become-wealthy']),
]
# Course-level bridges across tiers, using zero-based positions in the approved outline.
BRIDGES={0:[1,4,18],1:[0,5,8,14],2:[3,12,17],3:[2,4,9],4:[0,3,17],5:[1,6,7,8],6:[5,7,8],7:[5,6,10],8:[1,5,12,14],9:[3,7,13,16],10:[6,7,15],11:[12,0,18],12:[2,11,8],13:[9,10,16],14:[0,1,8,15],15:[10,13,14,16],16:[1,9,13,15],17:[2,3,4,5],18:[0,11,12]}
def build():
 cat=base('catalog.json');tax=base('disciplines.json');paths=base('paths.json');assetindex=base('shared-assets/index.json')
 oldcat=cat['courses'][:];oldtax=json.loads(json.dumps(tax));oldpaths=json.loads(json.dumps(paths));oldassets=assetindex[:]
 oldman={c['id']:j(c['manifest']) for c in oldcat}
 baseline={'tree':BASE,'catalogCourses':{c['id']:packed(c) for c in oldcat},'oldLessonIds':packed(sorted(l['id'] for m in oldman.values() for l in m['lessons'])),'assetPrefix':packed(oldassets),'assetCount':len(oldassets),'disciplines':packed(oldtax['disciplines']),'subjects':packed(oldtax['subjects']),'disciplineCount':len(oldtax['disciplines']),'subjectCount':len(oldtax['subjects']),'paths':packed(oldpaths['paths']),'pathCount':len(oldpaths['paths'])}
 dump('examples/china-integration/baseline.json',baseline)
 tax['disciplines'].append({'id':D,'title':'China Studies','guide':GUIDE})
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
   for r in oldlinks(connection):
    assert r in known,r
    rm=oldman[r];chosen=next((z for z in rm['lessons'] if z['role'] in ('primary','chapter')),rm['lessons'][0])
    link.append({'courseId':r,'lessonId':chosen['id']});related.append(r)
   chapters.append({'id':ch,'title':heading,'lessonIds':[lid]})
   lessons.append({'id':lid,'title':heading,'markdown':p,'sourceIds':sids,'thumbnail':None,'originalCourseId':cid,'related':link,'sourceCategory':'China studies','role':'chapter','interactive':None})
   wc=len(re.findall(r"\w+(?:[’'-]\w+)*",body));words+=wc
   ledger.append({'lessonId':lid,'title':heading,'body':p,'sha256':sha(body.encode()),'wordCount':wc,'figures':figs,'sourceCount':len(links)})
  metadata={'id':cid,'title':title,'description':desc,'kind':'course','version':'1.0.0','disciplineIds':[D],'subjectIds':[sid],'cover':assets[0],'chapterCount':4,'lessonCount':4,'estimatedMinutes':math.ceil(words/200),'wordCount':words,'difficulty':None,'publicationStatus':'published','completeness':'introductory','originalRoute':None}
  m={**metadata,'disciplineGuide':GUIDE,'chapters':chapters,'lessons':lessons,'relatedCourseIds':list(dict.fromkeys(related+[course_id(S[k][0]) for k in BRIDGES[S.index((slug,title,desc,rel))]])),'assets':assets,'sources':folder+'/sources.json','quizzes':folder+'/quizzes.json','guideId':D}
  dump(folder+'/course.json',m);dump(m['sources'],src);dump(m['quizzes'],[])
  entries=[file(p) for p in sorted({x.relative_to(R).as_posix() for x in (R/folder).rglob('*') if x.is_file() and x.name!='files.json'}|set(assets))]
  idx=folder+'/files.json';dump(idx,entries)
  cat['courses'].append({**metadata,'manifest':folder+'/course.json','fileIndex':idx,'downloadBytes':sum(x['bytes'] for x in entries)+(R/idx).stat().st_size,'sha256':sha(''.join(f"{x['sha256']}  {x['path']}\n" for x in entries).encode())})
 for num,(a,b,title) in enumerate([(0,5,'China studies: economic foundations'),(5,11,'China studies: industrial systems and resources'),(11,19,'China studies: institutions, global relations and society')],1):
  paths['paths'].append({'id':f'path-china-studies-tier-{num}','title':title,'description':'Suggested sequence; each course can also be read independently.','steps':[{'courseId':course_id(s[0])} for s in S[a:b]]})
 assetindex.extend(file(p) for p in sorted(newassets))
 cat['catalogVersion']='1.18.0';cat['lastUpdated']=datetime.now(timezone.utc).isoformat(timespec='milliseconds')
 dump('catalog.json',cat);dump('disciplines.json',tax);dump('paths.json',paths);dump('shared-assets/index.json',assetindex);dump('examples/china-integration/lesson-ledger.json',ledger)
 print(len(cat['courses']),len(ledger),len(newassets),sum(x['wordCount'] for x in ledger),sum(x['sourceCount'] for x in ledger))
if __name__=='__main__':build()
