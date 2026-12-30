"""Validate the Priority 3 market lesson assets, Markdown and worked-example anchors."""
from pathlib import Path
import json, re
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
BASE=Path(__file__).parent
courses={
 'how-a-stock-changes-hands':8,
 'who-owns-the-market':9,
 'derivatives-and-portfolio-risk':8,
 'event-driven-investing':8,
 'from-world-events-to-earnings':8,
}
files=set(); lessons=0; words=0
for slug,count in courses.items():
 specs=json.loads((BASE/f'figures-{slug}.json').read_text())
 assert len(specs)==count*2
 spec_byname={s['filename']: s for s in specs}
 for n in range(1,count+1):
  p=ROOT/'courses'/f'study-{slug}'/'lessons'/f'{n:03}.md'
  body=p.read_text(); lessons+=1; words+=len(body.split())
  assert body.startswith('# ') and body.count('\n## Resources\n')==1
  before,after=body.split('\n## Resources\n')
  assert len(re.findall(r'^- \[[^\]]+\]\(https://[^)]+\)$',after,re.M))>=2,(p,after)
  pics=re.findall(r'!\[([^\]]+)\]\(([^)]+)\)',before)
  assert len(pics)==2
  for alt,ref in pics:
   pic=(p.parent/ref).resolve()
   assert pic.name in spec_byname and pic.parent==ROOT/'shared-assets'
   assert pic.name not in files; files.add(pic.name)
   assert len(alt)>10
   with Image.open(pic) as image:
    assert image.size==(1440,840) and image.format=='PNG'
    image.verify()
   s=spec_byname[pic.name]
   if s['type']=='bar':assert len(s['labels'])==len(s['values'])
   if s['type']=='line':assert all(len(t['y'])==len(s['x']) for t in s['series'])
assert lessons==41 and len(files)==82
# Independent arithmetic checks for representative hypothetical examples.
assert round((100/90-1)*100,1)==11.1
assert 130*.1-30*.1==10 and -130*.1-30*.1==-16
assert 5*5000==25000 and 4200/1000*5000+4000==25000
assert abs(5000/(1-.30)-7142.857142857)<.001
assert sum([.4,5.6,-.4])==5.6
assert 70*(25-12)-300==610 and 50*(25-17)-300==100
assert abs((1.2/1.4-1)*100+14.285714)<.00001
assert (6*50)/(75-50)==12
assert 40*1.25*8760==438000
assert round(30/55*100,1)==54.5
assert 800*(500-300)-120000==40000
print(f'{lessons} lessons, {len(files)} PNGs, {words:,} Markdown tokens separated by whitespace; representative calculations passed.')
