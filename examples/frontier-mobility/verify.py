"""Check illustrative arithmetic, images, Markdown and source records."""
from pathlib import Path
import math,re,hashlib
from PIL import Image
R=Path(__file__).resolve().parents[2]
def near(x,y,tol=.01):assert abs(x-y)<tol,(x,y)
near(20*.25,5);near(20,20)
near(.01**2*100,.01);near((.005+.995*.01**2)*100,.50995)
near(2**3,8);near(100*.25,25)
near(20*6,60*2);near(120e6/1e6,120);near(120e6/4e6,30)
near(1000/1.2,833.3333);near(25*1.852,46.3);near(60/20,3);near(60/5,12);near((100-60)/100,.4)
near(12000/1500,8);near(12000/1000,12);near((100-80)/100,.2)
near(1200/120,10);near(1200/43,27.907);near(1200/8,150);near(1200/34,35.294)
near(50*.9,45);near(4*2,8)
near(60000/250,240);near(60000/300,200);near((340-300)/340*100,11.7647)
near(900/90,10);near(900/60,15)
figs=set();words=0;refs=0;lessons=0;digests=set()
for p in (R/'courses').glob('frontier-*/lessons/*.md'):
 s=p.read_text()
 if 'frontier-mobility-' not in s:continue
 lessons+=1
 body,resources=s.split('\n## Resources\n');assert s.startswith('# ')
 prose='\n'.join(x for x in body.splitlines() if not x.startswith(('#','![')))
 count=len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b",prose));assert count>=750,(p,count);words+=count
 urls=re.findall(r'^- \[[^\]]+\]\((https?://[^\s]+)\)',resources,re.M);assert len(urls)==len(set(urls))>=3;refs+=len(urls)
 f=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/frontier-mobility-[^)]+)\)',s)
 assert len(f)==2 and not figs.intersection(f)
 for x in f:
  blob=(R/x).read_bytes();h=hashlib.sha256(blob).hexdigest();assert h not in digests;digests.add(h)
  with Image.open(R/x) as im:assert im.size==(1320,825);im.verify()
 figs.update(f)
assert lessons==12 and len(figs)==24
print(f'PASS mobility: {lessons} lessons, {words} prose words, {refs} source references, {len(figs)} unique decoded PNGs and arithmetic.')
