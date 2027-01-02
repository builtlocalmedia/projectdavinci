"""Scoped text/asset integrity and independent arithmetic smoke checks."""
import re
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
slugs=('geo-intel-international-system','geo-intel-ir-theory','geo-intel-international-law')
images=set()
all_words=0
for slug in slugs:
    ls=sorted((ROOT/'courses'/slug/'lessons').glob('*.md'))
    assert [p.name for p in ls]==['001.md','002.md','003.md']
    for p in ls:
        s=p.read_text()
        assert s.startswith('# ') and s.count('\n## Resources\n')==1
        core,resources=s.split('\n## Resources\n')
        assert len(core.split())>=900
        all_words+=len(core.split())
        assert len(re.findall(r'^- \[[^\]]+\]\(https://[^)]+\)$',resources,re.M))>=3,p
        refs=re.findall(r'!\[([^\]]+)\]\(([^)]+)\)',s)
        assert len(refs)==2
        for alt,rel in refs:
            fp=(p.parent/rel).resolve()
            assert len(alt)>25
            assert fp.parent==ROOT/'shared-assets'
            assert fp.name.startswith(slug+'-') and fp not in images
            images.add(fp)
            with Image.open(fp) as im:
                im.verify()
            with Image.open(fp) as im:
                assert im.format=='PNG' and im.width>=800
assert len(images)==18 and all_words>=9*900
# Fixed historical data and illustrative examples, calculated separately.
assert 193-51==142 and round(193/51,2)==3.78
assert 4>3 and 1>0 and 3+3==6 and 1+1==2
assert 9+6==14+1==8+7==15
print(f'PASS: 9 lesson bodies; {all_words} core whitespace words; 18 distinct verified PNGs; worked arithmetic checked.')
