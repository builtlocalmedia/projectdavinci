"""Verify the automotive controls teaching track: source/resource structure, image contracts and arithmetic."""
import math, re
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[2]
SLUGS=['science-of-nitrous-oxide','intercooling-and-charge-air-management',
       'advanced-forced-induction','understanding-the-ecu','fuel-mapping',
       'ignition-timing','boost-control-and-management','automotive-sensors',
       'reading-a-dyno-graph','automotive-datalogging']
seen=set(); words=0; sources=0
for slug in SLUGS:
    path=R/'courses'/('auto-'+slug)/'lessons'
    for i in (1,2):
        p=path/f'{i:03}.md'; s=p.read_text()
        heading,body=s.split('\n',1)
        assert heading.startswith('# ') and s.count('\n## Resources\n')==1,p
        text,footer=body.split('\n## Resources\n')
        w=len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b", text))
        assert 800<=w<=1500,(p,w)
        words+=w
        refs=re.findall(r'^- \[[^\]]+\]\((https?://[^\s]+)\)$',footer,re.M)
        assert len(refs)>=2 and len(set(refs))==len(refs),(p,refs)
        sources+=len(refs)
        assert not re.search(r'https?://',text),p
        pics=re.findall(r'!\[([^\]]+)\]\(../../../shared-assets/(auto-control-[^)]+\.png)\)',text)
        assert len(pics)==2,(p,pics)
        for alt,img in pics:
            assert len(alt)>25 and img not in seen,(p,img)
            seen.add(img)
            with Image.open(R/'shared-assets'/img) as image:
                image.load()
                assert image.size==(1260,798) and image.format=='PNG',img
assert seen=={p.name for p in (R/'shared-assets').glob('auto-control-*.png')}
# Recalculate all numeric teaching examples from the stated inputs.
assert round(15.999/44.0128*100,2)==36.35
assert round(298*2**(.4/1.4))==363
assert round(298+(298*2**(.4/1.4)-298)/.72)==389
assert round(200000/(287*389),2)==1.79
assert round(190000/(287*330),2)==2.01
assert round((190000/(287*330))/(200000/(287*389))*100-100)==12
assert math.isclose(1.5*1.4,2.1)
assert math.isclose(60/3000,.020)
assert math.isclose(2*60/3000,.040)
assert round(100000/(287*290),2)==1.20
assert round(100000/(287*330),2)==1.06
assert 14.7/14.7==9/9==1
P=lambda t,n:t*(2*math.pi*n/60)/1000
assert round(P(280,4000),1)==117.3
assert round(P(280,4000)*1000/745.7,1)==157.3
assert round(P(260,5000),1)==136.1
assert round(P(210,6000),1)==131.9
assert max(range(5),key=lambda i:P([200,260,280,260,210][i],[2000,3000,4000,5000,6000][i]))==3
assert (200-170)/200==.15
assert 10/2==5
for n in range(11):
    assert math.isclose(math.sin(2*math.pi*7*n/10),-math.sin(2*math.pi*3*n/10),abs_tol=1e-12)
print(f'Auto controls verified: {len(SLUGS)} courses, 20 lessons, {words:,} body words, {sources} source references, {len(seen)} unique decoded PNGs; arithmetic passed.')
