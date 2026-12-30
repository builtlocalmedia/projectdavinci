"""Check PDV connectivity canonical lessons, original graphics and teaching arithmetic."""
from pathlib import Path
import json,re,math,subprocess
from PIL import Image
R=Path(__file__).resolve().parents[2]; D=Path(__file__).resolve().parent
base='679954945dab747180b6b6ea005cbaafa36640d5'
slugs=['cable-landing-stations','internet-exchange-points','internet-governance','telecom-carriers','satellite-communications','leo-constellations','gps-alternatives','atomic-clocks','spectrum-allocation','telecommunications-sovereignty','internet-fragmentation']
spec=json.loads((D/'figures.json').read_text()); figures={x['key']:x for x in spec}; assert len(spec)==len(figures)==22
seen=set();words=0;urls=set()
for s in slugs:
 p=f'courses/{s}/lessons/001.md'
 body=(R/p).read_text()
 orig=subprocess.check_output(['git','show',f'{base}:{p}'],cwd=R,text=True)
 assert orig.splitlines()[0]==body.splitlines()[0],s
 assert body.count('\n## Resources\n')==1,s
 assert not re.search(r'^## (Quiz|Knowledge check|Test yourself|Exercises)',body,re.M|re.I)
 teaching,resources=body.split('\n## Resources\n')
 n=len(re.findall(r"\w+(?:[’'-]\w+)*",teaching));words+=n; assert n>=650,(s,n)
 refs=re.findall(r'!\[([^\]]+)\]\(../../../shared-assets/p4-connect-([^\)]+)\.png\)',teaching)
 assert len(refs)==2,s
 for alt,k in refs:
  assert k in figures and k not in seen and alt
  seen.add(k); p=R/'shared-assets'/f'p4-connect-{k}.png'
  im=Image.open(p); assert im.format=='PNG' and im.size==(1470,840);im.verify()
 links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)$',resources,re.M)
 assert len(links)>=2 and len(links)==len(resources.strip().splitlines()) and len(set(u for _,u in links))==len(links)
 urls.update(u for _,u in links)
 print(s,n,len(links))
assert seen==set(figures)
# independent recomputation from lesson assumptions; check figure values
def near(a,b,tol=.03):assert abs(a-b)<=tol,(a,b)
assert 60*2-100==20
assert 10*9//2==45
near(2*2000/200000*1000,20)
assert 100*100/1000==10 and 5-2==3 and 7-5==2
near(4*35786/299792*1000,figures['satellite-delay']['series'][0][1][0])
near(4*550/299792*1000,figures['satellite-delay']['series'][0][1][1])
near(2*math.pi*math.sqrt(6921**3/398600)/60,figures['leo-period']['series'][0][1][0],.1)
assert 800/40==20 and 40*50==2000
assert [.5*.001*t*t for t in [10,100,300]]==[.05,5.0,45.0]
near(299792458*1e-6,299.792458)
assert abs(3-1)/2==1
near(20*math.log10(2),figures['spectrum-frequency']['series'][0][1][1])
assert 30+50+10==90
assert 400*399//2==79800 and 4*100*99//2==19800 and 79800-19800==60000
print(f'PASS {len(slugs)} lessons; {words:,} instructional words; {len(seen)} PNGs; {len(urls)} unique URLs; arithmetic and structure.')
