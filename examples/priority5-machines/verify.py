"""Verify independently recomputed illustrative arithmetic and local lesson assets.

Run from any directory: python wave4/examples/priority5-machines/verify.py
Pillow is needed for image integrity validation. This does not test live URLs.
"""
from pathlib import Path
from PIL import Image
from math import isclose, ceil
import re

ROOT=Path(__file__).resolve().parents[2]
LESSONS=ROOT/'courses'/'study-who-makes-the-machines'/'lessons'
ASSETS=ROOT/'shared-assets'
TITLES=['Transformer','Aircraft engine','Shipbuilding','Machine tool','Photolithography','Semiconductor industry','Import substitution industrialization','Industrial policy']
asset_names=set()
for index,title in enumerate(TITLES,1):
    p=LESSONS/f'{index:03d}.md'
    text=p.read_text()
    assert text.splitlines()[0]==f'# {title}',p
    assert len(re.findall(r'^# ',text,re.M))==1,p
    assert text.count('\n## Resources\n')==1,p
    body,resources=text.rsplit('\n## Resources\n',1)
    body=re.sub(r'^!\[.*\]\(.*\)$','',body,flags=re.M)
    assert len(body.split())>=800,p
    lines=[line for line in resources.strip().splitlines() if line.strip()]
    assert len(lines)>=2 and all(re.fullmatch(r'- \[[^\]]+\]\(https://[^\s)]+\)',line) for line in lines),p
    images=re.findall(r'!\[([^\]]+)\]\(\.\./\.\./\.\./shared-assets/(p5-machine-[^\)]+\.png)\)',text)
    assert len(images)==2,p
    for alt,name in images:
        assert len(alt)>40 and name not in asset_names,(p,name)
        asset_names.add(name)
        with Image.open(ASSETS/name) as im:
            assert im.size==(1428,819) and im.format=='PNG',(name,im.size)
            im.verify()
    print(f'{p.name} {title}: {len(body.split())} body words, {len(images)} images, {len(lines)} resources')
assert len(asset_names)==16
assert {p.name for p in ASSETS.glob('p5-machine-*.png')}==asset_names
# Transformer bottleneck output: units per month.
assert min(8,6,5)==5 and min(10,6,5)==5
# Engines: independent conditional stage survival and starts needed.
yield_total=98/100*95/100*97/100
assert isclose(yield_total,0.90307) and ceil(1000/yield_total)==1108
# Shipbuilding: potential annual dock cycles, percentage change.
base=52/20; delay=52/24
assert round(base,2)==2.60 and round(delay,2)==2.17 and round(100*(1-delay/base),1)==16.7
# Machine tools: independent thermal geometry and OEE.
assert isclose(100/1000*12*10,12)
assert isclose(0.9*0.8*0.95,0.684) and isclose(8*10*0.684,54.72)
# Lithography: assumed Rayleigh inputs, not real product specs.
assert round(193*0.35/1.35,1)==50.0 and round(13.5*0.35/0.33,1)==14.3
# Chips: independently calculate final units and cost from modeled stage assumptions.
for frac,accepted,cost in [(0.9,441,23.47),(0.8,392,26.02)]:
    available=500*frac
    final=available*0.98
    assert isclose(final,accepted)
    assert round((9000+3*available)/final,2)==cost
# Import substitution: fixed equipment purchase and recurrent import reduction.
annual=10_000*(100-40)
assert annual==600_000 and 1_200_000/annual==2
assert annual*4-1_200_000==1_200_000
assert 10_000*(120-100)==200_000
# Policy additionality: estimated gross vs baseline count.
assert 60_000_000/1000==60_000
assert 60_000_000/(1000-600)==150_000
print('All 8 lessons, 16 unique PNGs, resources and illustrative arithmetic passed.')
