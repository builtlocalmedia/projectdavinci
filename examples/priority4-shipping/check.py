"""Check lesson graphic inventory, reference paths, and worked numerical claims."""
from pathlib import Path
import re,math
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
SLUGS=['global-shipping','containerization','container-ship-economics','shipping-lanes','strait-of-malacca','suez-canal','panama-canal','turkish-straits','bab-el-mandeb','ports','flags-of-convenience']
files=[];words=0;sources=0
for slug in SLUGS:
 p=ROOT/'courses'/slug/'lessons/001.md'
 b=p.read_text()
 assert b.count('\n## Resources\n')==1,slug
 assert b.startswith('# '),slug
 figs=re.findall(r'^!\[([^\]]+)\]\((../../../shared-assets/p4-ship-[^\s)]+\.png)\)$',b,re.M)
 assert len(figs)==2,slug
 for alt,rel in figs:
  q=(p.parent/rel).resolve()
  assert len(alt)>30 and q.parent==ROOT/'shared-assets'
  with Image.open(q) as im:
   assert im.size==(1440,840) and im.format=='PNG'
   im.verify()
  files.append(q)
 footer=b.split('\n## Resources\n')[1].strip().splitlines()
 src=[re.fullmatch(r'- \[[^\]]+\]\((https://[^\s)]+)\)',s) for s in footer]
 assert all(src) and len({m[1] for m in src})==len(src),slug
 sources+=len(src)
 words+=len(b.split())
assert len(files)==len(set(files))==22
# Independent computations of all material illustrative numbers.
assert math.isclose(10*50_000/30,16666.666666667)
assert 10*50_000/40==12500
assert math.isclose((10*50_000/40)/(10*50_000/30),.75)
assert 300+350==650 and 300+350*2==1000
assert round(1_000_000/600)==1667 and 1_000_000/800==1250 and 1_000_000/1000==1000
assert 42//7==6 and 56//7==8
assert 20*1_000_000/40==500_000 and 20*1_000_000/50==400_000
assert 500_000*50/1_000_000==25
assert 10*45_000-400_000==50_000 and 10*70_000==700_000
assert round(100*(1-2118/2660))==20
assert 20*50_000==1_000_000 and 16*45_000==720_000
assert (1-720_000/1_000_000)*100>27.9999 and min(12,16)==12
assert round(100*(1-4.1/9.3))==56
assert 8*5000/40==1000 and 8*5000/50==800
assert 2000*3==6000 and 2000*5==10000
print(f'PASS {len(SLUGS)} originals, {len(files)} distinct 1440×840 PNGs, {sources} source mentions, {words:,} whitespace words; numerical anchors checked.')
