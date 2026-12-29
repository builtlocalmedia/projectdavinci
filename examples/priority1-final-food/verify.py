"""Check figures, lesson structure, and illustrative arithmetic."""
from pathlib import Path
from math import isclose
import re
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
IDS=[
    'agricultural-economics','fertilizer-production','global-food-production',
    'grain-and-soybean-markets','haber-bosch-process','natural-gas-and-food-security',
    'nile-water-politics','transboundary-river-disputes']
seen=set()
for slug in IDS:
    p=ROOT/'courses'/slug/'lessons/001.md'
    txt=p.read_text()
    assert txt.startswith('# ') and txt.count('\n## Resources\n')==1, slug
    assert len(txt.split('## Resources')[0].split())>=800, slug
    refs=re.findall(r'!\[[^]]+\]\(([^)]+)\)',txt)
    assert len(refs)==2,slug
    for ref in refs:
        q=(p.parent/ref).resolve()
        assert q.parent==ROOT/'shared-assets' and q.name.startswith('p1final-food-') and q not in seen, q
        with Image.open(q) as im:
            assert im.format=='PNG' and im.width==1200 and im.height>=800
            im.verify()
        seen.add(q)
    print(slug,len(txt.split('## Resources')[0].split()),'body words; 2 figures')
assert len(seen)==16 and seen==set((ROOT/'shared-assets').glob('p1final-food-*.png'))
# Farm budgets and break-evens
assert [round(y*p,2) for y,p in [(180,4.8),(135,5.2),(200,3.9)]]==[864,702,780]
assert [rev-760 for rev in [864,702,780]]==[104,-58,20]
assert round(760/180,2)==4.22 and round(760/135,2)==5.63
assert 104*1000==104000 and -58*1000==-58000
# Fertilizer comparability
assert 300/.2==1500 and 500/.4==1250
# Grain mass conservation and crush margin
assert 100+800+100==150+300+100+100+350==1000
assert 300+50==350 and 270+30==300
meal=44*400/2000; oil=11*.50
assert isclose(meal,8.8) and isclose(oil,5.5)
assert isclose(meal+oil-12.70-1.20,.40)
assert 10+70+5-45-25==15 and 10+60+5-45-25==5
assert round(100*15/70,1)==21.4 and round(100*5/70,1)==7.1
assert round(257.88/802.47*100,1)==32.1
# Ideal composition and cost sensitivity (not industrial specifications)
assert 28+6==34 and round(28/34*100,1)==82.4 and round(6/34*100,1)==17.6
assert 30*3==90 and 30*8==240 and 240-90==150
assert round(100/.46,1)==217.4
assert round(100/.46/1000*400)==87 and round(100/.46/1000*550)==120
assert round((100/.46/1000)*150/8,2)==4.08
# Water mass balances and hypothetical incremental benefit
assert 10-6-1==3 and 2-5-0==-3 and 3-3==0
assert 7-11-1==-5
assert 84-10==55.5+18.5==74
assert 8-1-(4-1.5)==4.5
assert 8+10-5==13 and 8-5==3 and 10-5==5
print('PASS: 8 lessons, 16 distinct PNGs, all numeric checks.')
