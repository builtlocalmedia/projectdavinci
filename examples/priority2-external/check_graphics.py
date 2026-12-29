"""Check references, image integrity and independent arithmetic in external-origin diagrams."""
from pathlib import Path
import re, math
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
SLUGS=['ai-ethics','automation-and-labor-shortages','bayesian-reasoning','butterfly-effect','china','complex-systems','creative-destruction','data-sovereignty','drone-warfare-history','economic-sanctions','epistemology','lasers','productivity-and-growth','quantum-mechanics','taiwan']
def near(a,b,tol=.05):assert abs(a-b)<=tol,(a,b)
# Illustrative counts and rates
assert 80+20==40+60==100
near(20/900*100,2.22);near(60/900*100,6.67)
assert 80/8==10 and 120/8==15;near((15/10-1)*100,50)
assert 100*.9==90 and 9900*.05==495;near(90/(90+495)*100,15.38)
near((1000*.9)/(1000*.9+9000*.05)*100,66.67)
near(.9*.01/(.9*.01+.05*.99)*100,15.38)
near(.9*.1/(.9*.1+.05*.9)*100,66.67)
a=.2;b=.200001
near(abs(a-b),1e-6,1e-12)
a1=4*a*(1-a);near(a1,.64,1e-12);near(4*a1*(1-a1),.9216,1e-12)
for n in range(35):
    a,b=4*a*(1-a),4*b*(1-b)
    assert 0<=a<=1 and 0<=b<=1
assert abs(a-b)>.01
assert 40+15+20+25==100
assert 3*40==120 and 120-40==80
assert 12-8==4 and 9-8==1 and 9-5==4
assert 100_000*2000/1_000_000==200 and 100*200/1000==20
assert 200_000/20==10_000
assert 10*10==100 and 8*9==72 and 100-20-8==72
assert 1000/100==10 and 1200/100==12;near((12/10-1)*100,20)
near(.4*4,1.6);near(.6*1,.6);near(3-(1.6+.6),.8)
near(1240/400,3.10);near(1240/800,1.55)
assert 3.10>2>1.55
assert 69-58==11
# Resolve the repository canonical lesson.
assets=set()
for slug in SLUGS:
    p=ROOT/'courses'/slug/'lessons/001.md'
    refs=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/p2-ext-[^)]+\.png)\)',p.read_text())
    assert len(set(refs))==2,(slug,refs)
    for ref in refs:
        assert ref not in assets
        with Image.open(ROOT/ref) as im:
            assert im.size==(1440,840),ref
            im.verify()
        assets.add(ref)
assert len(assets)==30 and assets=={str(p.relative_to(ROOT)) for p in (ROOT/'shared-assets').glob('p2-ext-*.png')}
print('PASS: 15 external canonical readings, 30 distinct 1440×840 PNGs, numerical checks.')
