"""Verify local interdisciplinary history lesson figures and arithmetic."""
from pathlib import Path
import re
from math import isclose
from PIL import Image

root=Path(__file__).resolve().parents[2]
references=set()
for course in ("how-nations-become-wealthy","why-great-civilizations-decline"):
    paths=[root/"courses"/course/"lessons"/f"{n:03}.md" for n in range(1,6)]
    for p in paths:
        text=p.read_text()
        assert text.startswith("# ")
        assert "## Resources" in text
        assert len(re.findall(r"\]\(https://",text.split("## Resources")[1]))>=2, p
        links=re.findall(r"!\[[^\]]+\]\(([^)]+)\)",text)
        assert len(links)==2,p
        for link in links:
            f=(p.parent/link).resolve()
            assert f.is_file(),f
            with Image.open(f) as im:
                assert im.size==(1440,840),(f,im.size)
                im.verify()
            assert f not in references,f
            references.add(f)
assert len(references)==20
assert references==set((root/"shared-assets").glob("id-wealth-*.png"))|set((root/"shared-assets").glob("id-decline-*.png"))
assert isclose(100*.95,95) and round(100/.95,2)==105.26
assert [80*2,32*2+50,80*.5,32*.5+50]==[160,114,40,66]
assert round(50/48,2)==1.04 and round(25/48,2)==.52
assert 200*(30-10)==4000
assert [round(1400*.8),round(1400*.98)]==[1120,1372]
assert 60+40==100 and 30+40==70 and 100-70==30
assert 100*.2==20 and 65*.2==13 and 18-13==5 and round(100*18/65,1)==27.7
assert 120-100==20 and 20-3*(100-90)==-10
assert 50-25-20==5
assert 5/80==.0625 and 100-25-60==15 and 85-25-60==0
assert 200/100==2 and 216/120==1.8 and isclose(216/200-1,.08)
print("Verified 10 lessons, 20 original PNGs, and worked arithmetic.")
