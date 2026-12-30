"""Offline integrity and arithmetic checks for the 36 revised credit lessons."""
import json, re
from pathlib import Path
from math import isclose
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
DATA=Path(__file__).resolve().parent
EXPECTED={
    'study-borrowing-against-a-home':9,
    'study-real-estate-credit-and-leverage':8,
    'study-personal-capital-allocation':9,
    'study-rates-and-the-global-cycle':10,
}
def payment(principal, rate, months):
    monthly=rate/12
    return principal*monthly/(1-(1+monthly)**-months)
def balance(p, rate, months, elapsed):
    r=rate/12
    return p*(1+r)**elapsed-payment(p,rate,months)*((1+r)**elapsed-1)/r
def almost(x,y,tolerance=.02):
    assert abs(x-y)<tolerance,(x,y)
def audit():
    figures={}
    lessons=set()
    for course,n in EXPECTED.items():
        rows=json.loads((DATA/(course+'.json')).read_text())
        assert len(rows)==n
        for row in rows:
            p=ROOT/row['lesson']
            assert p.parent.parent.name==course and p not in lessons
            lessons.add(p)
            text=p.read_text()
            assert text.startswith('# ') and text.count('\n## Resources\n')==1
            assert len(re.findall(r'^- \[[^\]]+\]\(https://[^)]+\)$',text.split('## Resources')[1],re.M))>=2
            assert len(row['figures'])==2
            for i,spec in enumerate(row['figures'],1):
                f=ROOT/'shared-assets'/f"p3-credit-{row['key']}-{i}.png"
                rel=f"../../../shared-assets/{f.name}"
                assert text.count(rel)==1 and f.name not in figures
                figures[f.name]=spec
                with Image.open(f) as im:
                    assert im.size==(1428,819) and im.format=='PNG'
                    im.verify()
                if 'series' in spec:
                    assert all(len(s[1])==len(spec['labels']) for s in spec['series'])
    assert (len(lessons),len(figures))==(36,72)
    almost(payment(300000,.06,360),1798.6516)
    almost(balance(300000,.06,360,12),296315.965)
    almost(payment(300000,.06,180),2531.570)
    almost(payment(300000,.045,360),1520.0559)
    almost(payment(60000,.08,120),727.9656)
    almost(payment(60000,.10,120),792.9044)
    almost(payment(1000000,.06,300)*12,77316.1682)
    almost(balance(1680000,.06,300,60),1510859.0585)
    almost(55000/1.04+55000/1.04**2,103735.2071)
    almost(55000/1.1+55000/1.1**2,95454.5455)
    almost(2000*(1.06**20-1)/.06,73571.1824)
    almost(4000*(1.06**10-1)/.06,52723.1798)
    almost((1.05/1.08-1)*100,-2.7778)
    almost(10000*1.045**20,24117.1402)
    almost(10000+.75*(10000*1.06**20-10000),26553.5160)
    pvs=[(40+1000*(t==5))/1.04**t for t in range(1,6)]
    almost(sum(pvs),1000)
    almost(sum(t*v for t,v in enumerate(pvs,1))/sum(pvs),4.6299)
    almost(sum(40/1.05**t for t in range(1,6))+1000/1.05**5,956.7052)
    almost(payment(300000,.04,360),1432.2459)
    almost(payment(300000,.07,360),1995.9075)
    almost(70*1.06/1.03,72.0388)
    almost(1010000/1060000,.9528302)
    print('PASS: 36 distinct lessons, 72 original PNGs, 2 images each, resources, data shapes and sample calculations.')
if __name__=='__main__':
    audit()
