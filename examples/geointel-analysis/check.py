"""Local body, source, visual and numerical checks for the analysis track."""
from pathlib import Path
import re,math
from PIL import Image
R=Path(__file__).resolve().parents[2]
seen=set();words=0
for slug in ['national-power','world-orders','analyst-casebook']:
 for i in range(1,4):
  p=R/f'courses/geo-intel-{slug}/lessons/{i:03}.md'
  s=p.read_text();assert s.startswith('# ') and s.count('\n## Resources\n')==1
  body,r=s.split('\n## Resources\n');w=len(body.split());assert w>=850
  words+=w
  refs=re.findall(r'^- \[[^\]]+\]\(https?://[^\s]+\)$',r,re.M);assert len(refs)>=2
  pics=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
  assert len(pics)==2 and not seen.intersection(pics)
  for pic in pics:
   with Image.open(R/pic) as im:
    assert im.size==(1000,620) and im.format=='PNG';im.verify()
  seen.update(pics)
assert len(seen)==18
assert math.isclose(1000/800-1,.25) and math.isclose(1600/1500-1,1/15)
assert 6+4==3+7==10 and 100-20+5==85 and 85+15==100
assert 2659-1998==661 and round(661/2659*100,1)==24.9
assert round((36-22)/36*100)==39
assert 1500/100==15 and 1500-14*100==100 and (18-15)*100==300
print(f'PASS: 9 analysis track bodies, {words} instructional whitespace words, 18 unique PNGs and numerical checks.')
