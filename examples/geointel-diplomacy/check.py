"""Track-level editorial integration and worked arithmetic checks (not client rendering)."""
import re, math
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
courses=['geo-intel-foreign-policy','geo-intel-diplomacy','geo-intel-alliances']
images=set()
for course in courses:
    paths=sorted((ROOT/'courses'/course/'lessons').glob('*.md'))
    assert len(paths)==3
    for p in paths:
        body=p.read_text()
        assert body.startswith('# ')
        assert body.count('\n## Resources\n')==1
        prose, resources=body.split('\n## Resources\n')
        links=re.findall(r'^- \[([^\]]+)\]\((https://[^)]+)\)$',resources,re.M)
        assert len(links)>=4 and len(set(url for _,url in links))==len(links)
        assert len(prose.split())>=900
        assets=re.findall(r'!\[([^\]]+)\]\(([^)]+)\)',prose)
        assert len(assets)==2
        for alt,loc in assets:
            im=(p.parent/loc).resolve()
            assert im.parent==ROOT/'shared-assets' and im.name.startswith(course)
            assert im not in images and len(alt)>=40
            images.add(im)
            with Image.open(im) as img:
                assert img.width==960 and img.height>=500 and img.format=='PNG'
                img.verify()
        print(p.relative_to(ROOT),len(prose.split()),'body words;',len(links),'references')
# Senate illustrative calculations, denominator = recorded votes, not evidence of additional present senators.
assert math.ceil((38+53)*2/3)==61
assert math.ceil((49+35)*2/3)==56 and 56-49==7
# Fictional two-level water allocation and fixed-sum project utility examples.
assert [x for x in range(101) if x>=50 and 100-x>=45]==list(range(50,56))
assert [x for x in range(101) if x>=45 and 100-x>=35]==list(range(45,66))
assert 55-45==45-35==10
assert len(images)==18
print('Passed: 9 lessons, 18 distinct PNGs, source format, vote and bargaining calculations.')
