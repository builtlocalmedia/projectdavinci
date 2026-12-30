"""Independent mechanical checks for five Priority 6 canonical lesson revisions."""
import hashlib
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
lessons={
    'china-demographics':('China demographics',['china-flows','china-ages']),
    'grain-exporters':('Grain exporters',['grain-balance','grain-exposure']),
    'nato-collective-defense':('NATO collective defense',['nato-articles','nato-timeline']),
    'africa-population':('Africa population',['africa-growth','africa-cohort']),
    'us-overseas-bases':('US overseas bases',['base-agreements','base-funding']),
}
assets=[]
for course,(title,stems) in lessons.items():
    text=(ROOT/'courses'/course/'lessons/001.md').read_text(encoding='utf-8')
    assert text.startswith('# '+title+'\n\n')
    assert text.count('\n## Resources\n')==1
    body,resources=text.split('\n## Resources\n')
    words=len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",re.sub(r'!\[.*?\]\(.*?\)','',body)))
    assert 800<=words<=1500,(course,words)
    refs=re.findall(r'!\[([^]]+)\]\(../../../shared-assets/(p6-conn-[^)]+\.png)\)',body)
    assert {path for alt,path in refs}=={f'p6-conn-{s}.png' for s in stems}
    assert len(refs)==2 and all(len(alt)>30 for alt,path in refs)
    assert 'wikipedia.org' not in resources and 'http' not in body
    links=re.findall(r'\[[^]]+\]\((https://[^)]+)\)',resources)
    assert len(links)>=3 and len(set(links))==len(links)
    assert all(line.startswith('- [') for line in resources.strip().splitlines())
    assets.extend(path for _,path in refs)
    print(f'{course}: {words} instructional words, {len(links)} sources, two distinct images')
assert len(set(assets))==10
for name in assets:
    p=ROOT/'shared-assets'/name
    with Image.open(p) as im:
        assert im.format=='PNG' and im.size==(1440,840)
        im.verify()

# All numerical anchors recomputed independently from stated quantities.
close=lambda a,b:math.isclose(a,b,rel_tol=0,abs_tol=1e-7)
assert close(1408.28-1404.89,3.39)
assert close(11.31-7.92,3.39) and close(10.93-9.54,1.39)
assert close(230.15+851.36+323.38,1404.89)
assert close(239.99+857.98+310.31,1408.28)
assert round(100*323.38/851.36)==38 and round(100*310.31/857.98)==36
assert 100*10**6*50000==5*10**12
assert 98*10**6*51500==5.047*10**12
assert close((5.047/5-1)*100,.94)
assert 120-100==20 and 108-100==8 and close((20-8)/20,.60)
assert 108+8-100==16 and 120-8-100==12
assert 240+50==290 and 240+80==320
assert round(36/55*100)==65 and 55-36==19
assert round(19/55*100)==35
assert 1000000*100/1000==100000
assert 1400000*80/1000==112000
assert close((80/100-1)*100,-20) and close((112000/100000-1)*100,12)
assert 100000-90000==10000 and 120000-90000==30000
assert 400/4==100

# Reproducible source-to-image generation. Fresh render must agree byte-for-byte.
with tempfile.TemporaryDirectory() as dest:
    subprocess.run([sys.executable,str(ROOT/'examples/priority6-connections/render.py'),'--out',dest],check=True)
    for name in assets:
        original=(ROOT/'shared-assets'/name).read_bytes()
        rerender=(Path(dest)/name).read_bytes()
        assert hashlib.sha256(original).digest()==hashlib.sha256(rerender).digest(),name
print('PASS: five lessons, ten valid reproducible PNGs, arithmetic and structure')
