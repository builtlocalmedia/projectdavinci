"""Check finance casebook local figures, cited sources, and worked arithmetic.
Does not imply online URL validation or certification of all prose claims."""
from pathlib import Path
import re, math
from PIL import Image
root = Path(__file__).resolve().parents[2]
def near(a,b,tol=1e-8): assert math.isclose(a,b,abs_tol=tol,rel_tol=tol),(a,b)
def rounded(a,b,n=1): near(round(a,n),b)
def grow(a,b): return (b/a-1)*100
# Mortgage illustrations
for total,loss in [(4,[4,0,0]),(12,[5,7,0]),(25,[5,15,5])]:
    j=min(5,total);m=min(15,max(0,total-j));s=max(0,total-j-m)
    assert [j,m,s]==loss and sum(loss)==total
assert 20-6-8==6
assert 1000-800==200 and 800-200==600
rounded(grow(1000,800),-20);rounded(grow(1000,600),-40)
rounded(100*80/100,80);rounded(100*100/100,100);rounded(100*100/90,111.1)
assert 100-35-45==20 and 40-14-45==-19
assert (2009-2007)*12+6-12==18 and 4-2==2
# Earnings examples and disclosed ratios
assert 10*10000/40==2500 and 10*10000/50==2000
rounded(grow(2500,2000),-20)
rounded(grow(33.653,37.388),11.1)
rounded(100*2.227/33.653,6.6);rounded(100*4.743/37.388,12.7)
near(4.743-2.227,2.516);near(6.499-3.934,2.565)
near(0.84*3.2,2.688);near(.69*3.2,2.208)
rounded(grow(78.598,87.327),11.1);near(7.768-6.878,.890)
rounded(100*7.768/78.598,9.9);rounded(100*6.878/87.327,7.9)
assert 100-80==20 and 120-105==15
rounded(grow(20167,23191),15.0);rounded(grow(2513,2816),12.1)
rounded(100*2513/20167,12.5);rounded(100*2816/23191,12.1)
rounded(71.3-61.0,10.3);rounded(100*4.5/44.1,10.2)
near(4.5-1.9,2.6);assert 100-30==70
near(100/1.25-70,10);near(100/1-70,30)
# Exact local figure paths, meaningful alt text, no reused image among lessons.
assets=set()
for course,prefix in [('anatomy-of-a-global-economic-crisis','id-crisis-'),('from-geopolitical-event-to-corporate-earnings','id-earnings-')]:
    lessons=root/'courses'/course/'lessons'
    for i in range(1,6):
        f=lessons/f'{i:03}.md'; t=f.read_text()
        body,resources=t.split('\n## Resources\n')
        assert t.startswith('# ') and 800<=len(body.split())<=1500, f
        assert len(re.findall(r'^- \[.*?\]\(https://.+?\)$',resources,re.M))>=2, f
        refs=re.findall(r'!\[([^\]]+)\]\(([^)]+)\)',body)
        assert len(refs)==2, f
        for alt,path in refs:
            image=(f.parent/path).resolve()
            assert len(alt)>30 and image.name.startswith(prefix) and image.parent==root/'shared-assets' and image not in assets
            with Image.open(image) as im:
                assert im.size==(1344,784) and im.format=='PNG'
                im.verify()
            assets.add(image)
assert len(assets)==20
print('PASS: 10 lessons / 20 distinct local PNGs, Resources, alt text, illustrative arithmetic and reported ratios.')
