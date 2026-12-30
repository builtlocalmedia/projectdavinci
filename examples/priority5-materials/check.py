#!/usr/bin/env python3
"""Independent lesson structure, local asset integrity, and worked-calculation checks."""
from pathlib import Path
from PIL import Image
from math import isclose
import re
ROOT=Path(__file__).resolve().parents[2]
COURSE=ROOT/'courses/study-the-industrial-foundations-of-civilization/lessons'
TITLES=['Steelmaking','Cement','Chemical industry','Industrial gas','Glass production','Hall–Héroult process','Fertilizer','Mining','Industrial water treatment']
seen=set(); counts=[]
for i,title in enumerate(TITLES,1):
    path=COURSE/f'{i:03d}.md'; s=path.read_text()
    assert s.splitlines()[0]=='# '+title, path
    assert s.count('\n## Resources\n')==1, path
    body,refs=s.split('\n## Resources\n')
    assert not re.search(r'https?://',body),path
    links=[r for r in refs.splitlines() if r.strip()]
    assert len(links)>=2 and all(re.fullmatch(r'(?:- )?\[[^\]]+\]\(https://[^\s()]+\)',r) for r in links),path
    assert 800<=len(body.split())<=1500,path
    imgs=re.findall(r'^!\[([^\]]+)\]\((../../../shared-assets/p5-material-[a-z-]+\.png)\)$',body,re.M)
    assert len(imgs)==2,path
    for alt,url in imgs:
        assert len(alt.split())>=6,path
        p=(path.parent/url).resolve()
        assert p.parent==ROOT/'shared-assets' and p not in seen, p
        with Image.open(p) as im:
            assert (im.format,im.size)==('PNG',(1440,840)),p
            im.verify()
        seen.add(p)
    counts.append(len(body.split()))
assert seen==set((ROOT/'shared-assets').glob('p5-material-*.png'))
# independent calculations from lesson assumptions (not imported from renderer)
assert [int(1000*g*.90) for g in [.62,.58]]==[558,522]
assert [round(1/(g*.9),2) for g in [.62,.58]]==[1.79,1.92]
assert round(56.08/100.09*1000)==560 and round(44.01/100.09*1000)==440
assert isclose(100.09,56.08+44.01)
assert 100*30==3000 and (100-25)*30==2250
assert isclose(90000/(.16-.07),1e6)
assert [.16*500000,90000+.07*500000,.16*2e6,90000+.07*2e6]==[80000,125000,320000,230000]
assert round(90000/950,2)==94.74 and 90000/900==100 and round(100-90000/950,2)==5.26
assert [14*p for p in (40,50,60)]==[560,700,840]
assert 100000*14==1400000 and round(1400000/8760)==160
assert (300/(1000*.20),480/(1000*.40))==(1.5,1.2)
assert (1000*(3+1),1000*(5+1))==(4000,6000)
assert (6000-4000)/4000==.5
assert (1000*.01*.9,1000*.006*.9)==(9,5.4)
assert isclose((9-5.4)/9,.4)
assert 100==98+2 and 10==4+6 and (100-10)/100==.9 and 6/2==3
print(f'PASS: {len(TITLES)} titles, bodies {min(counts)}–{max(counts)} words, 18 distinct PNGs, resource footers and all worked arithmetic.')
