#!/usr/bin/env python3
"""Independent structural and numerical checks for regional wealth lesson refresh."""
from pathlib import Path
from math import isclose
from hashlib import sha256
from PIL import Image
import re
root=Path(__file__).resolve().parents[2]
course=root/'courses/study-location-decisions-and-regional-wealth/lessons'
titles=['Special economic zone','Industrial district','Industrial corridor','Silicon Valley','Economy of Hawaii','Housing economics','Sun Belt','Land value capture','Economy of Singapore']
images=[]
for i,title in enumerate(titles,1):
    path=course/f'{i:03}.md'
    body=path.read_text()
    assert body.splitlines()[0]==f'# {title}',path
    assert body.count('## Resources')==1,path
    lesson,resources=body.split('## Resources')
    assert 800<=len(lesson.split())<=1500,path
    refs=re.findall(r'^- \[[^]]+\]\(https://[^)]+\)$',resources,re.M)
    assert len(refs)>=2 and len(refs)==len(resources.strip().splitlines()),path
    refs=re.findall(r'!\[([^]]+)\]\(\.\./\.\./\.\./shared-assets/(p5-region-[\w-]+\.png)\)',lesson)
    assert len(refs)==2,path
    for desc,name in refs:
        assert len(desc)>35
        img=root/'shared-assets'/name
        with Image.open(img) as im:
            assert im.format=='PNG' and im.size==(1440,840),img
            im.verify()
        images.append(img)
    print(i,title,len(lesson.split()),'words',len(refs),'figures')
assert len(set(images))==len(images)==18
assert len({sha256(p.read_bytes()).hexdigest() for p in images})==18
assert set(images)==set((root/'shared-assets').glob('p5-region-*.png'))

# Recalculate independently from lesson assumptions, not renderer code.
assert (4-1)*20_000==60_000
assert (4-1)*20_000*.10==6_000
additional=1000-300-100
assert additional==600 and 6_000_000/additional==10_000 and 6_000_000/1000==6_000
assert (120_000+500*25)/500==265 and (180_000+5000*25)/5000==61
a,b=[25*250*t/60*95 for t in (40,100)]
assert round(a)==395_833 and round(b)==989_583 and isclose(b-a,593_750)
assert 2_000_000*9/12==1_500_000 and 1_500_000*15/12==1_875_000
assert sum([350,200,250,150,50])==1000 and 350+200+50==600
new_stock=100_000+1200-100
occupied=100_000-5000+2000
vacant=new_stock-occupied
assert (new_stock,occupied,vacant)==(101_100,97_000,4100)
assert round(vacant/new_stock*100,1)==4.1
assert round(50.5e9/1.02e6)==49_510
assert round((50.5e9/1.02e6)/(50e9/1e6)*100-100,1)==-1.0
assert (130e6-100e6)*.01==300_000 and (130e6-115e6)*.01==150_000
assert (130e6-100e6)*.01-250_000==50_000
assert round((41.12/39.01-1)*100,1)==5.4
assert 100-80==20 and 100+80==180
print('PASS: nine titles, content length, one final resources block, 18 unique decodable PNGs, worked calculations')
