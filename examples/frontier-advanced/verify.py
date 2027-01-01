"""Check all illustrative arithmetic and the structure/graphics of this track."""
from pathlib import Path
import re
from PIL import Image
from math import isclose
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
slugs=('scramjet-and-hypersonic-propulsion','electromagnetic-launch-systems','solar-sail-propulsion','combined-cycle-propulsion','fusion-propulsion')
def near(a,b,tol=.01):assert abs(a-b)<=tol,(a,b)
near(300/300,1);near(300/340,.88)
assert [10*v*v/2 for v in (1,2,3)]==[5,20,45]
assert [100/t for t in (10,1)]==[10,100]
assert [100/t for t in (10,100)]==[10,1]
S=1361;c=299792458
near(S/c*1e6,4.54);near(2*S/c*1e6,9.08)
p=2*S/c*1e6
for r,b in zip((1,2,3,4),(9.08,2.27,1.01,.568)):near(p/r**2,b)
for m,b in zip((10,20,40),(90.8,45.4,22.7)):near(p*100/m,b,.05)
near(90.8e-6*86400,7.85)
assert 30-20==10 and 30-35==-5
assert 20+80==100
near(3.15/2.05,1.54);near((3.15/2.05-1)*100,54,.4)
assert 30/100==.3 and 60/100==.6 and 60/30==2
assets=set();words=0;resources=0
for s in slugs:
 for n in (1,2):
  path=R/f'courses/frontier-{s}/lessons/{n:03}.md'
  t=path.read_text()
  assert t.startswith('# ') and t.count('\n## Resources\n')==1,path
  body,refs=t.split('\n## Resources\n')
  prose=re.sub(r'^([#!]).*$', '',body,flags=re.M)
  count=len(re.findall(r"\w+(?:[’'-]\w+)*",prose));assert 800<=count<=1500,(path,count);words+=count
  fs=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/frontier-adv-[^\)]+\.png)\)',body)
  assert len(set(fs))==2 and not assets.intersection(fs),path
  assets.update(fs)
  links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)$',refs,re.M)
  assert len(links)>=3 and len({url for _,url in links})==len(links),path
  resources+=len(links)
assert len(assets)==20
hashes=set()
for a in assets:
 p=R/a;b=p.read_bytes();h=sha256(b).digest();assert h not in hashes;hashes.add(h)
 with Image.open(p) as im:assert im.size==(1260,787);im.verify()
assert {p.relative_to(R).as_posix() for p in (R/'shared-assets').glob('frontier-adv-*.png')}==assets
print(f'PASS {len(slugs)*2} lessons, {words} prose words, {resources} references, {len(assets)} uniquely decoded PNG files; arithmetic checks passed.')
