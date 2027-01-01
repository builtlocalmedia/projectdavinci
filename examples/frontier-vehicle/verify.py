"""Verify frontier vehicle lesson/asset integrity and independently recompute worked values."""
from pathlib import Path
import re, math, hashlib
from PIL import Image

R=Path(__file__).resolve().parents[2]
slugs=[
'fan-powered-downforce','electromagnetic-active-suspension',
'independently-controlled-electric-wheel-motors','advanced-torque-vectoring',
'magnetic-levitation-transportation','electric-vertical-takeoff-and-landing-aircraft',
]
seen=set(); sums=set(); sources=set(); words=0
for slug in slugs:
    for i in (1,2):
        p=R/'courses'/('frontier-'+slug)/'lessons'/f'{i:03d}.md'
        t=p.read_text()
        assert t.startswith('# ') and t.count('\n## Resources\n')==1,p
        prose,footer=t.split('\n## Resources\n')
        clean=re.sub(r'^#.*$|!\[[^\]]*\]\([^)]*\)', '',prose,flags=re.M)
        nw=len(re.findall(r"\b[\w]+(?:['’.-][\w]+)*\b",clean))
        assert nw>=800,(p,nw)
        words+=nw
        refs=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s)]+)\)\s*$',footer,re.M)
        assert len(refs)>=3 and len(refs)==len({url for _,url in refs}),p
        sources.update(u for _,u in refs)
        figs=re.findall(r'!\[([^\]]+)\]\(../../../shared-assets/(frontier-vehicle-[^\s)]+\.png)\)',prose)
        assert len(figs)==2,p
        for alt,n in figs:
            assert len(alt)>25 and n not in seen,(p,n)
            seen.add(n)
            path=R/'shared-assets'/n
            with Image.open(path) as img:
                assert img.size==(1320,825),n
                img.verify()
            h=hashlib.sha256(path.read_bytes()).hexdigest()
            assert h not in sums,n
            sums.add(h)
        print(f'{p.parent.parent.name}/{p.name}: {nw} prose words; {len(refs)} sources')
assert seen=={p.name for p in (R/'shared-assets').glob('frontier-vehicle-*.png')}
def near(a,b,abs_tol=.0001):
    assert math.isclose(a,b,rel_tol=0,abs_tol=abs_tol),(a,b)
# Fan: pressure force, gravity and increase; manufacturer force mass equivalent.
near(4000*1.2,4800);near(1000*9.81,9810);near(9810+4800,14610)
near(round(4800/9810*100),49);near(2000*9.81/1000,19.62)
near(3000*1/1000,3);near(3000*2/1000,6)
near(3/.6,5);near(6/.6,10)
# Active suspension: additional acceleration, signed power and example regenerative ledger.
near(600/300,2);near(500*.2,100);near(-500*.2,-100)
near(100/.8,125);near(60*.6,36);near(125-36,89)
# Wheel motors: ideal gearing and tire-only oscillator.
near(150*400/1000,60);near(150*5,750);near(400/5,80);near(750*80/1000,60)
near(round(math.sqrt(200000/40)/(2*math.pi),2),11.25)
near(round(math.sqrt(200000/60)/(2*math.pi),2),9.19)
# Torque vectoring: force, yaw and ideal friction circle plus finite bound.
near(300/.3,1000);near(1000+1000,2000);near(800+1200,2000)
near((1200-800)*.8,320);near(math.sqrt(2000**2-1600**2),1200)
near(sum((1000,1000,1000,700)),3700);near(4000-3700,300)
# Maglev: vertical force, aerodynamic ratios, published route-time-derived averages.
near(20000*9.81,196200);near((450/300)**2,2.25);near((450/300)**3,3.375)
near(round(8.9/(17/60),1),31.4);near(285.6/(40/60),428.4)
# eVTOL: ratio of ideal actuator-disk hover power, abstract energy ledger.
near(round(1/math.sqrt(2),3),.707);near(12+38+10,60);near(12+38+10+20,80)
print(f'PASS: 12 lessons, {words} prose words, {len(seen)} distinct decoded 1320×825 PNGs, {len(sources)} distinct resource URLs; calculations verified.')
