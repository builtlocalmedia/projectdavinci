"""Independent arithmetic and local asset checks for the final Priority 1 nine-lesson batch."""
import math
from pathlib import Path
import re
import struct

BASE = Path(__file__).resolve().parents[2]
COURSES = ('chip-export-controls','chip-fabrication','chipmaking-equipment','manufacturing-yield','photolithography','semiconductor-physics','silicon-wafers','fiber-optics','submarine-cables')
assets = set()
for slug in COURSES:
    p = BASE / 'courses' / slug / 'lessons' / '001.md'
    body = p.read_text()
    assert body.startswith('# '), p
    assert '\n## Resources\n' in body, p
    resource = body.split('\n## Resources\n',1)[1]
    assert len(re.findall(r'\[[^\]]+\]\(https://[^)]+\)',resource)) >= 2, p
    links = re.findall(r'!\[([^\]]+)\]\(([^)]+)\)',body)
    assert len(links) == 2, (slug,links)
    for alt, relative in links:
        a = (p.parent / relative).resolve()
        assert a.parent == BASE / 'shared-assets' and a.name.startswith('p1final-semi-'), a
        assert a not in assets, a
        assets.add(a)
        assert len(alt) >= 15, alt
        with a.open('rb') as image:
            head = image.read(24)
        assert head[:8] == b'\x89PNG\r\n\x1a\n' and head[12:16] == b'IHDR', a
        assert struct.unpack('>II',head[16:24]) == (1430,832), a
assert len(assets) == 18
assert assets == set((BASE / 'shared-assets').glob('p1final-semi-*.png'))

def close(actual, stated, tolerance=0.01):
    assert math.isclose(actual,stated,rel_tol=tolerance,abs_tol=1e-12), (actual,stated)

# Semiconductor dynamic charging power; wafer areas, wafer economy.
close(10e-15 * 1**2 * 1e8, 1e-6)
close(1e6 * 1e-6, 1)
close((0.5/1)**2,.25)
close(math.pi*100**2,31416)
close(math.pi*150**2,70686)
close((150/100)**2,2.25)
close(4000/250,16)
close(6800/525,12.95)
close(1-(6800/525)/(4000/250),.19)
close(6800/350,19.43)
# Fabrication quality control.
close(.03*.8*3000,72)
close(.03*.8*3000-50,22)
close(.01*.8*3000,24)
# Lithography resolution and overlay geometry.
close(.3*193/1.35,42.89)
close(.3*13.5/.33,12.27)
assert [(30-20)/2-s for s in [0,3,7]] == [5,2,-2]
# Yield and Poisson values.
close(10000/(500*.8),25)
close(10000/(500*.5),40)
close(.95*.8*.98,.7448)
close(.8/.5-1,.6)
close(1-25/40,.375)
close(math.exp(-.2),.8187)
close(math.exp(-.8),.4493)
# Equipment throughput, financial shares and capacity stock.
assert 800/20 == 40 and 1200/40 == 30
assert 720*30 == 21600 and 720*40 == 28800
close(6.5/28.3,.2297)
assert 100+3*(20-10)==130 and 100+3*(5-10)==85 and 130-85==45
# Fiber attenuation and dispersion; cable throughput and propagation.
close(80*.25+2,22)
close(1000*10**(-22/10),6.31)
close(17*80*.2,272)
close(1/10e9*1e12,100)
close(40*100/1000,4)
close(60*200/1000,12)
close(6000/200000,.03)
print('PASS: 9 canonical lessons, 18 distinct PNGs with expected dimensions, Resources, and worked-example arithmetic.')
