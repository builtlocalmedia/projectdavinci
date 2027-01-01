"""Edition 1.20 builder; pinned to the verified 1.19 tree, run from repo root with that tree available."""
import json, re, math, hashlib, subprocess
from pathlib import Path
from datetime import datetime, timezone
R=Path(__file__).resolve().parents[2]
BASE='c06662b7d23da6984b42956264ee771201ce6d08'
D='discipline-frontier'
# Inherit the existing Frontier engineering discipline guide unchanged.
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
('frontier-cold-gas-thruster-technology', 'Cold-Gas Thruster Technology', 'Momentum exchange, control authority, spacecraft heritage and the Roadster demonstration.', ['rocket-propulsion classical-mechanics', 'auto-automotive-aerodynamics-and-downforce auto-tire-engineering-and-traction']),
('frontier-rotating-detonation-engines', 'Rotating Detonation Engines', 'Pressure-gain combustion, rotating waves and evidence from ground tests.', ['thermodynamics rocket-propulsion', 'jet-engines materials-science']),
('frontier-aerospike-rocket-engines', 'Aerospike Rocket Engines', 'Altitude compensation, nozzle expansion and experimental spacecraft programs.', ['rocket-propulsion aerodynamics', 'reusable-rockets structural-engineering']),
('frontier-ion-and-plasma-propulsion', 'Ion and Plasma Propulsion', 'Electrical acceleration, energy accounting and long-duration spacecraft missions.', ['electromagnetism electricity-basics', 'rocket-propulsion orbital-mechanics']),
('frontier-nuclear-thermal-propulsion', 'Nuclear Thermal Propulsion', 'Reactor heat, specific impulse, historical ground tests and development constraints.', ['nuclear-fission-and-fusion thermodynamics', 'rocket-propulsion materials-science']),
('frontier-scramjet-and-hypersonic-propulsion', 'Scramjet and Hypersonic Propulsion', 'Compressible flow and NASA civil research demonstrations, not operational vehicle design.', ['jet-engines aerodynamics', 'thermodynamics materials-science']),
('frontier-electromagnetic-launch-systems', 'Electromagnetic Launch Systems', 'Electric traction, energy and civil space-launch concept limits.', ['electromagnetism electricity-basics', 'rocket-propulsion structural-engineering']),
('frontier-solar-sail-propulsion', 'Solar Sail Propulsion', 'Radiation pressure, orbital evolution and actual sail missions.', ['electromagnetism classical-mechanics', 'orbital-mechanics rocket-propulsion']),
('frontier-combined-cycle-propulsion', 'Combined-Cycle Propulsion', 'Propulsion-mode integration, thermal constraints and evidence boundaries.', ['jet-engines rocket-propulsion', 'thermodynamics materials-science']),
('frontier-fusion-propulsion', 'Fusion Propulsion', 'Fusion energy partition, research milestones and unresolved propulsion systems.', ['nuclear-fission-and-fusion electromagnetism', 'rocket-propulsion thermodynamics']),
('frontier-fan-powered-downforce', 'Fan-Powered Downforce', 'Suction, pressure, power, grip and documented prototypes.', ['auto-automotive-aerodynamics-and-downforce classical-mechanics', 'auto-tire-engineering-and-traction auto-circuit-racing-engineering']),
('frontier-electromagnetic-active-suspension', 'Electromagnetic Active Suspension', 'Active body control, sensing, actuator architecture and power limits.', ['auto-suspension-geometry-and-vehicle-handling electromagnetism', 'robotics-and-automation electricity-basics']),
('frontier-independently-controlled-electric-wheel-motors', 'Independently Controlled Electric Wheel Motors', 'Electric drive architectures, gearing, unsprung mass and integration.', ['electromagnetism auto-transmission-engineering-and-gear-ratios', 'chinas-electric-vehicle-revolution auto-differentials-and-drivetrain-systems']),
('frontier-advanced-torque-vectoring', 'Advanced Torque Vectoring', 'Yaw moment, tire-force budget and electronically coordinated drive forces.', ['auto-differentials-and-drivetrain-systems auto-tire-engineering-and-traction', 'auto-suspension-geometry-and-vehicle-handling robotics-and-automation']),
('frontier-magnetic-levitation-transportation', 'Magnetic Levitation Transportation', 'Levitation, guidance, linear propulsion and infrastructure economics.', ['electromagnetism study-hyperloop', 'electricity-basics structural-engineering']),
('frontier-electric-vertical-takeoff-and-landing-aircraft', 'Electric Vertical Takeoff and Landing Aircraft', 'Powered lift, transition, batteries and aviation readiness.', ['aerodynamics electricity-basics', 'battery-storage robotics-and-automation']),
('frontier-autonomous-flying-vehicles', 'Autonomous Flying Vehicles', 'Decision authority, aircraft perception, assurance and fleet integration.', ['robotics-and-physical-ai robotics-and-automation', 'complex-systems electricity-basics']),
('frontier-vacuum-tube-transportation-systems', 'Vacuum-Tube Transportation: Systems Engineering', 'Beyond the legacy Hyperloop introduction: fluid constraints, capacity, utilization and interoperability.', ['study-vacuum-tube-transportation aerodynamics', 'study-hyperloop complex-systems']),
('frontier-high-speed-hydrofoil-technology', 'High-Speed Hydrofoil Technology', 'Submerged lift, cavitation, control and electric ferry applications.', ['aerodynamics classical-mechanics', 'robotics-and-automation battery-storage']),
('frontier-ground-effect-aircraft', 'Ground-Effect Aircraft', 'Induced drag, surface proximity, transition energy and maritime operations.', ['aerodynamics classical-mechanics', 'thermodynamics structural-engineering']),
('frontier-hydrogen-powered-aviation', 'Hydrogen-Powered Aviation', 'Fuel-energy density, propulsion architectures, thermal constraints and supply chains.', ['hydrogen-economics thermodynamics', 'jet-engines electricity-basics']),
('frontier-solid-state-battery-vehicles', 'Solid-State Battery Vehicles', 'Ion conduction, mechanical interfaces, pack integration and manufacturing yield.', ['battery-storage materials-science', 'chinas-electric-vehicle-revolution electricity-basics'])
]
BRIDGES={'frontier-cold-gas-thruster-technology': 'frontier-fan-powered-downforce', 'frontier-rotating-detonation-engines': 'frontier-combined-cycle-propulsion', 'frontier-aerospike-rocket-engines': 'frontier-combined-cycle-propulsion', 'frontier-ion-and-plasma-propulsion': 'frontier-solar-sail-propulsion', 'frontier-nuclear-thermal-propulsion': 'frontier-fusion-propulsion', 'frontier-scramjet-and-hypersonic-propulsion': 'frontier-combined-cycle-propulsion', 'frontier-electromagnetic-launch-systems': 'frontier-magnetic-levitation-transportation', 'frontier-solar-sail-propulsion': 'frontier-ion-and-plasma-propulsion', 'frontier-combined-cycle-propulsion': 'frontier-scramjet-and-hypersonic-propulsion', 'frontier-fusion-propulsion': 'frontier-nuclear-thermal-propulsion', 'frontier-fan-powered-downforce': 'frontier-cold-gas-thruster-technology', 'frontier-electromagnetic-active-suspension': 'frontier-advanced-torque-vectoring', 'frontier-independently-controlled-electric-wheel-motors': 'frontier-advanced-torque-vectoring', 'frontier-advanced-torque-vectoring': 'frontier-independently-controlled-electric-wheel-motors', 'frontier-magnetic-levitation-transportation': 'frontier-vacuum-tube-transportation-systems', 'frontier-electric-vertical-takeoff-and-landing-aircraft': 'frontier-hydrogen-powered-aviation', 'frontier-autonomous-flying-vehicles': 'frontier-electric-vertical-takeoff-and-landing-aircraft', 'frontier-vacuum-tube-transportation-systems': 'frontier-magnetic-levitation-transportation', 'frontier-high-speed-hydrofoil-technology': 'frontier-ground-effect-aircraft', 'frontier-ground-effect-aircraft': 'frontier-high-speed-hydrofoil-technology', 'frontier-hydrogen-powered-aviation': 'frontier-electric-vertical-takeoff-and-landing-aircraft', 'frontier-solid-state-battery-vehicles': 'frontier-electric-vertical-takeoff-and-landing-aircraft'}
def build():
 cat=base('catalog.json');tax=base('disciplines.json');paths=base('paths.json');assetindex=base('shared-assets/index.json')
 oldcat=cat['courses'][:];oldtax=json.loads(json.dumps(tax));oldpaths=json.loads(json.dumps(paths));oldassets=assetindex[:]
 oldman={c['id']:j(c['manifest']) for c in oldcat}
 baseline={'tree':BASE,'catalogCourses':{c['id']:packed(c) for c in oldcat},'oldLessonIds':packed(sorted(l['id'] for m in oldman.values() for l in m['lessons'])),'assetPrefix':packed(oldassets),'assetCount':len(oldassets),'disciplines':packed(oldtax['disciplines']),'subjects':packed(oldtax['subjects']),'disciplineCount':len(oldtax['disciplines']),'subjectCount':len(oldtax['subjects']),'paths':packed(oldpaths['paths']),'pathCount':len(oldpaths['paths'])}
 dump('examples/frontier-integration/baseline.json',baseline)
 GUIDE=next(x['guide'] for x in tax['disciplines'] if x['id']==D)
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
   target=BRIDGES[slug];link.append({'courseId':course_id(target),'lessonId':f'lesson-{target}-001'});related.append(course_id(target))
   chapters.append({'id':ch,'title':heading,'lessonIds':[lid]})
   lessons.append({'id':lid,'title':heading,'markdown':p,'sourceIds':sids,'thumbnail':None,'originalCourseId':cid,'related':link,'sourceCategory':'Frontier engineering','role':'chapter','interactive':None})
   wc=len(re.findall(r"\w+(?:[’'-]\w+)*",body));words+=wc
   ledger.append({'lessonId':lid,'title':heading,'body':p,'sha256':sha(body.encode()),'wordCount':wc,'figures':figs,'sourceCount':len(links)})
  metadata={'id':cid,'title':title,'description':desc,'kind':'course','version':'1.0.0','disciplineIds':[D],'subjectIds':[sid],'cover':assets[0],'chapterCount':2,'lessonCount':2,'estimatedMinutes':math.ceil(words/200),'wordCount':words,'difficulty':None,'publicationStatus':'published','completeness':'introductory','originalRoute':None}
  m={**metadata,'disciplineGuide':GUIDE,'chapters':chapters,'lessons':lessons,'relatedCourseIds':list(dict.fromkeys(related+[course_id(BRIDGES[slug])])),'assets':assets,'sources':folder+'/sources.json','quizzes':folder+'/quizzes.json','guideId':D}
  dump(folder+'/course.json',m);dump(m['sources'],src);dump(m['quizzes'],[])
  entries=[file(p) for p in sorted({x.relative_to(R).as_posix() for x in (R/folder).rglob('*') if x.is_file() and x.name!='files.json'}|set(assets))]
  idx=folder+'/files.json';dump(idx,entries)
  cat['courses'].append({**metadata,'manifest':folder+'/course.json','fileIndex':idx,'downloadBytes':sum(x['bytes'] for x in entries)+(R/idx).stat().st_size,'sha256':sha(''.join(f"{x['sha256']}  {x['path']}\n" for x in entries).encode())})
 for num,(a,b,title) in enumerate([(0,10,'Frontier Engineering: Revolutionary Propulsion'),(10,22,'Frontier Engineering: Next-Generation Transportation')],1):
  paths['paths'].append({'id':f'path-frontier-tier-{num}','title':title,'description':'Suggested sequence; each course can also be read independently.','steps':[{'courseId':course_id(s[0])} for s in S[a:b]]})
 assetindex.extend(file(p) for p in sorted(newassets))
 cat['catalogVersion']='1.20.0';cat['lastUpdated']=datetime.now(timezone.utc).isoformat(timespec='milliseconds')
 dump('catalog.json',cat);dump('disciplines.json',tax);dump('paths.json',paths);dump('shared-assets/index.json',assetindex);dump('examples/frontier-integration/lesson-ledger.json',ledger)
 print(len(cat['courses']),len(ledger),len(newassets),sum(x['wordCount'] for x in ledger),sum(x['sourceCount'] for x in ledger))
if __name__=='__main__':build()
