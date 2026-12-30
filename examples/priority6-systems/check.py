from pathlib import Path
import re,math
from PIL import Image
R=Path(__file__).resolve().parents[2]
files=[R/'courses/geography-of-power/lessons'/f'{i:03}.md' for i in [5,6,8]]+[R/'courses'/d/'lessons/001.md' for d in ['arctic','greenland']]
seen=set()
for p in files:
 s=p.read_text();body,src=s.split('\n## Resources\n')
 f=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/p6-system-[^)]+)\)',body);assert len(f)==2
 assert 800<=len(re.findall(r"\w+(?:[’'-]\w+)*",body))<=1500
 assert len(re.findall(r'^- \[.*\]\(https?://[^ ]+\)$',src,re.M))>=3
 for x in f:
  assert x not in seen;seen.add(x);im=Image.open(R/x);assert im.format=='PNG' and im.size==(1428,819);im.verify()
assert len(seen)==10 and 100*60==6000 and 100*75==7500 and 96*75==7200
assert 10000*5000==50000000 and 10000*7000==70000000 and 70/7==10 and 91/7==13
assert 110000*.95==104500 and 130000*.75==97500 and 130000*.85==110500
assert math.ceil(35/7)==5 and math.ceil(43/7)==7 and 300e6/10e6==30 and 300e6/50e6==6
print('PASS systems: 5 chapters, 10 unique PNGs, resource and arithmetic checks')
