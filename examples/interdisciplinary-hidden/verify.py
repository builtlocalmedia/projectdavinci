"""Independent arithmetic and original asset checks for Hidden Systems.
Run from any directory (Pillow installed).
"""
from pathlib import Path
from math import isclose
from decimal import Decimal as D
import hashlib,re
from PIL import Image
root=Path(__file__).resolve().parents[2]
flow=100_000*150/1000
assert flow==15_000
sewer=flow*0.8
assert sewer==12_000 and flow-sewer==3_000
water_energy=flow*.6
sewer_energy=sewer*.4
assert water_energy==9000 and sewer_energy==4800
annual=D(str(water_energy+sewer_energy))*365*D('.1')
assert annual==503700 and annual*D('.1')==50370
assert 100-42-20-12-9==17
base=D('14'); rate=D('0.18')
near=base+rate*25; far=base+rate*75
assert near==D('18.50') and far==D('27.50')
assert (far-near)*1000*60==540_000
assert 100*500==50_000 and 10*1000==10_000
assert 100*200==20_000 and 10*10000==100_000
assert 100*4==400 and 100*7==700
assert 400*400==160_000 and 700*400==280_000
assert (280_000-160_000)*D('.08')==9600
results={}
for rate in [0,.03,.04,.06]:
    factor=(1-(1+rate)**-20)/rate if rate else 20
    results[rate]=(4+.4*factor,6+.25*factor)
assert results[0]==(12,11)
assert tuple(round(v,3) for v in results[.04])==(9.436,9.398)
assert tuple(round(v,2) for v in results[.03])==(9.95,9.72)
assert tuple(round(v,2) for v in results[.06])==(8.59,8.87)
assert (4_000_000+1_200_000+800_000)/40_000==150
assert 150/12==12.5
assert D('625')+D('4.1')==D('629.1')
lessons=sorted((root/'courses/the-hidden-systems-behind-civilization/lessons').glob('*.md'))
assert len(lessons)==5
hashes=set()
for lesson in lessons:
    body=lesson.read_text()
    assert body.count('## Resources')==1
    assets=re.findall(r'!\[[^\]]+\]\(([^)]+)\)',body)
    assert len(assets)==2
    assert 800<=len(body.split())<=1500
    for asset in assets:
        path=(lesson.parent/asset).resolve()
        assert path.parent==root/'shared-assets'
        assert path.name.startswith('id-hidden-')
        with Image.open(path) as img:
            assert img.format=='PNG' and img.size==(1000,900)
            img.verify()
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest not in hashes
        hashes.add(digest)
assert len(hashes)==10
print(f'Passed 5 lessons, 10 distinct PNG checks, all worked calculations; PV values: {results}')
