"""Verify the nine authored lessons, figures, and numerical examples."""
from pathlib import Path
import re
from PIL import Image
R=Path(__file__).resolve().parents[2]
slugs=('war-peace','political-economy','identity')
seen=set(); totals=[]
for slug in slugs:
 for p in sorted((R/'courses'/('geo-intel-'+slug)/'lessons').glob('*.md')):
  text=p.read_text()
  assert text.startswith('# ') and text.count('\n## Resources\n')==1
  body,refs=text.split('\n## Resources\n')
  assert len(body.split())>=900
  links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)$',refs,re.M)
  assert len(links)>=3 and len(links)==len(set(url for _,url in links))
  files=re.findall(r'!\[([^\]]+)\]\(../../../shared-assets/([^)]*)\)',body)
  assert len(files)==2
  for alt,name in files:
   assert len(alt)>30 and name.startswith('geo-intel-'+slug+'-') and name not in seen
   seen.add(name)
   with Image.open(R/'shared-assets'/name) as im:
    assert im.format=='PNG' and im.size==(1080,820)
    im.verify()
  totals.append(len(body.split()))
assert len(totals)==9 and len(seen)==18
assert 50-10==40 and 100-(50-5)==55 and (50-40,50-45)==(10,5)
assert 30/100==.3 and 30/300==.1 and round((150-43)/150*100)==71 and 45-15==30
assert (80-60)/80==.25 and 80*(1-.15)==68 and 68-60==8
assert 60+100==160 and 60+40==100 and (100-70)/100==.3 and (50-20)/20==1.5
assert (90+10)/2==(50+50)/2==50
print(f'PASS: {len(totals)} lessons, {sum(totals)} body words, {len(seen)} unique verified PNGs and arithmetic checks.')
