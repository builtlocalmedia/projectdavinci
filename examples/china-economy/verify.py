"""Check Tier 1's authored content/graphics and illustrative numerical identities.

Run from any directory with Python 3 and Pillow installed:
    python examples/china-economy/verify.py
This is a structural/arithmetic check, not a substitute for source or editorial review.
"""
from pathlib import Path
import math
import re
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
COURSES = {
    'china-great-economic-transformation': 't',
    'inside-chinas-manufacturing-machine': 'm',
    'understanding-chinas-financial-system': 'f',
    'chinas-property-market-and-debt-problem': 'p',
    'chinas-demographic-future': 'd',
}
IMG = re.compile(r'!\[([^\]]+)\]\(([^)]+)\)')
references = set()
words = {}
for slug, prefix in COURSES.items():
    lessons = ROOT/'courses'/slug/'lessons'
    for i in range(1, 5):
        path = lessons/f'{i:03}.md'
        raw = path.read_text()
        assert raw.splitlines()[0].startswith('# '), path
        assert len(re.findall(r'^# ', raw, re.M)) == 1, path
        assert raw.count('\n## Resources\n') == 1, path
        body, footer = raw.split('\n## Resources\n')
        assert not re.search(r'^## ', footer, re.M), path
        words[str(path.relative_to(ROOT))] = len(body.split())
        assert words[str(path.relative_to(ROOT))] >= 850, path
        assert len(re.findall(r'https://', footer)) >= 2, path
        figures = IMG.findall(body)
        assert len(figures) == 2, path
        for alt, ref in figures:
            assert len(alt) > 30 and ref.startswith('../../../shared-assets/china-econ-'+prefix+str(i)+'-'), (path, ref)
            asset = (path.parent/ref).resolve()
            assert asset not in references, asset
            references.add(asset)
            with Image.open(asset) as image:
                assert image.format == 'PNG' and image.size == (1440, 840), asset
                image.verify()
assert references == {p.resolve() for p in (ROOT/'shared-assets').glob('china-econ-*.png')}
assert len(references) == 40
assert len(words) == 20

# Explicit checks of quantitative mechanisms and rounded comparisons in the text/graphics.
assert math.isclose(100-94.2, 5.8)
assert 35+65 == 100
assert 70*2+30*5 == 290
assert 30*2+70*5 == 410
assert round((410/290-1)*100,1) == 41.4
assert round(.98**5*100,1) == 90.4
assert round(.995**5*100,1) == 97.5
assert round(.98**5*10000) == 9039
assert round(.995**5*10000) == 9752
assert 9752-9039 == 713
assert 40000/2000 == 20 and 40000/40000 == 1
assert 80+12+7 == 99 and 90+8+4 == 102
assert round(10000*.12*30/365) == 99
assert 15+85 == 100 and 45+55 == 100
assert 100-42-30-12 == 16
assert 100-90 == 120-110 == 10 and 115-110 == 5
assert 1000000*.04 == 40000 and 1000000*.03 == 30000
assert 5-1 == 4 and 100-80 == 20
assert math.isclose(sum([43.38,29.31,12.28,7.59,7.44]),100)
assert 25+45+5+10+15 == 100
assert 30e6*.05 == 1.5e6
assert 100-80 == 20 and 90-80 == 10 and 75-80 == -5
assert 45-(15+10) == 20
assert math.isclose(8.7-5.8,2.9)
assert 8-4 == 4 and 4-5 == -1
assert math.isclose(100e6*(.05-.03), 2e6)
assert 60+6-12 == 54 and 60+10-8 == 62
assert 1e6*70/1000 == 70000 and 600000*80/1000 == 48000
assert 50000+10000 == 60000
assert 300*1000 == 100*3000 and 100*3000-200*1000 == 100000
assert [round(v/1000) for v in [1173239.154,1260289.093,1347929.527,405575.165,633368.113,954158.191]] == [1173,1260,1348,406,633,954]
assert 100*10 == 1000 and 90*10 == 900 and 90*12 == 1080
assert round((1080/1000-1)*100) == 8
assert round((100/90-1)*100,1) == 11.1
print(f'PASS: {len(words)} lessons ({sum(words.values()):,} body words), {len(references)} unique valid 1440×840 PNGs and numeric checks.')
