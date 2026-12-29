"""Independent arithmetic and structure checks on the canonical semiconductor readings."""
from pathlib import Path
import re, math, subprocess
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
SLUGS = ['transistor-history','asml-euv','process-nodes','advanced-packaging','chiplets','hbm-manufacturing','tsmc-samsung-intel','fabless-business-model','broadcom','china-semiconductor-industry','moores-law']
BASE = 'c22c82bb8f667fe0a6c3470c65f68aba59f564ba'
def near(a,b,tol=.01):
    assert abs(a-b)<=tol,(a,b)
assert 1000*3/60 == 50
near(.32*13.5/.33,13.09)
near(.32*13.5/.55,7.85)
near(.7**6*100,11.76)
assert 100*24*.8==1920 and 1920/10==192
near(4800/2700,1.78)
assert 6000/300==12000/600==20
near(12000/450,26.67)
assert 8e12*4e-12==32 and 8e12*1e-12==8
assert .08*150==12
assert min(10000,40000/4,8000)*.95==7600
assert 100*.64==64 and 200*.8/2==80 and 80*.95==76
near(.8*.8,.64)
assert 10000/64==156.25 and 10000/80==125
near(10000/64+15,171.25)
near((10000+80*60)/76,194.74)
near(1024*9.6e9/8/1e12,1.2288)
assert 12*3==36 and 8*3==24
near(.99**8*100,92.27)
near(.99**12*100,88.64)
near(.995**12*100,94.16)
assert min(120000/6,25000,21000)*.95==19000
near(25/(5*4),1.25);near(25/(1*4),6.25)
near(17.543-.385,17.158);near(.385/17.543*100,2.1957)
assert 600e6/1e6==600 and 600e6/.5e6==1200
assert 1e6*30/600000==50 and 600000*30==18e6
assert 51200/800==64 and 51200/400==128
assert 48*800/1000==38.4 and 16*800/1000==12.8
near(51.574-35.819,15.755)
near(21.478-7.637,13.841)
near((21.478-7.637)/(51.574-35.819)*100,87.85)
assert 60000*(12/8)**2==135000
assert sum([44,38,17])==99
near((2**.5-1)*100,41.42)
assert 2**3==8 and 2**5==32 and 2**6==64 and 2**10==1024
near(.7*.7**2,.343)
near(.343/.7/.7**2,1)
near(.7/.7**2,1.43)
assets=set()
words=0
for slug in SLUGS:
    rel=f'courses/{slug}/lessons/001.md'
    p=ROOT/rel
    text=p.read_text()
    base=subprocess.check_output(['git','show',f'{BASE}:{rel}'],cwd=ROOT).decode()
    assert base.splitlines()[0]==text.splitlines()[0],slug
    body,res=text.split('\n## Resources\n')
    w=len(re.findall(r"\w+(?:[’'-]\w+)*",body))
    assert 800<=w<=1500,(slug,w)
    words+=w
    refs=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/p2-chip-[^)]+\.png)\)',body)
    assert len(set(refs))==2,slug
    for a in refs:
        img=Image.open(ROOT/a)
        assert img.size==(1440,840)
        img.verify()
        assert a not in assets
        assets.add(a)
    links=re.findall(r'^- \[[^\]]+\]\((https?://[^\s]+)\)$',res,re.M)
    assert len(set(links))==len(links)>=3,slug
    print(slug,w,'instructional words, 2 graphics,',len(links),'sources')
assert len(assets)==22
print('PASS',len(SLUGS),'lessons,',words,'instructional words,',len(assets),'distinct PNGs and all worked arithmetic')
