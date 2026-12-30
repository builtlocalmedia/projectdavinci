"""Independent arithmetic, structure and graphic integrity checks; does not certify every prose claim."""
from pathlib import Path
from PIL import Image
import re
ROOT=Path(__file__).resolve().parents[2]
LESSONS=ROOT/'courses/geography-of-power/lessons'
checks=[
 ('001','Geography and national power','grain-margin','power-chain'),
 ('002','America’s river advantage','river-network','barge-rates'),
 ('003','Russia and strategic depth','dispersion','russia-spatial'),
 ('004','China’s maritime dilemma','china-mode','china-horizons'),
 ('007','Three theories of world power','three-lenses','cooperation'),
]
seen=set()
for num,title,*images in checks:
    md=(LESSONS/(num+'.md')).read_text()
    body,resources=md.split('\n## Resources\n')
    assert body.splitlines()[0]=='# '+title
    assert 800<=len(body.split())<=1500
    assert md.count('\n## Resources\n')==1
    refs=re.findall(r'!\[[^\]]+\]\(../../../shared-assets/(p6-found-[^)]*\.png)\)',body)
    assert refs==[f'p6-found-{s}.png' for s in images]
    assert not seen.intersection(refs)
    seen.update(refs)
    for ref in refs:
        with Image.open(ROOT/'shared-assets'/ref) as im:
            assert im.format=='PNG' and im.size==(1440,840)
            im.verify()
    links=re.findall(r'(?m)^- \[.+\]\((https://[^ )]+)\)$',resources)
    assert len(links)>=2 and len(links)==len(set(links))
    print(f'{num}: {title}: {len(body.split()):,} words; {len(refs)} PNGs; {len(links)} resources')
assert len(seen)==10
# 001: hypothetical 200k harvest less domestic consumption; per-unit contribution and difference
assert 200_000-80_000==120_000
assert 180-130-15==35 and 180-130-40==10
assert (35-10)*120_000==3_000_000
# 002: USDA observed two spot quotes; hypothetical one-thousand-ton shipment
assert round(105.85-72.58,2)==33.27
assert round((105.85-72.58)/105.85*100)==31
assert round((105.85-72.58)*1000)==33_270
# 003: equal local weather shock on two civilian agricultural economies
assert 80+20==50+50==100 and 80/2+20==60 and 50/2+50==75
# 004: two deliberately different ratios/dates/scopes; round to displayed precision
assert round(11.1*.92,1)==10.2 and round(11.1*.08,1)==.9
assert 92+8==100 and round(23.2/79.8*100)==29
# 007: official historical milestones are chronological
assert sorted([1950,1951,1952,1957])==[1950,1951,1952,1957]
print('Verified 5 lesson titles, 10 original PNGs, resource uniqueness, and arithmetic.')
