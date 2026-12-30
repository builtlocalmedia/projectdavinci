#!/usr/bin/env python3
"""Internal validation and byte-for-byte independent regeneration for the regional track."""
from pathlib import Path
import hashlib
import math
import re
import subprocess
import sys
import tempfile
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
titles={"united-states":"United States","north-korea":"North Korea","south-america":"South America",
        "middle-east":"Middle East","india":"India","africa":"Africa"}
assetset=set()
for slug,title in titles.items():
    file=ROOT/"courses"/slug/"lessons/001.md"
    body=file.read_text()
    assert body.startswith("# "+title+"\n\n"),file
    assert body.count("\n## Resources\n")==1,file
    prose,footer=body.split("\n## Resources\n",1)
    assert "http" not in prose and "oldid=" not in body,file
    imgs=re.findall(r"!\[[^\]]+\]\((../../../shared-assets/p6-region-[^\)]+\.png)\)",prose)
    assert len(imgs)==2 and len(set(imgs))==2,file
    words=len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b",re.sub(r"!\[[^\]]+\]\([^\)]+\)","",prose)))
    assert 800 <= words <= 1500,(file,words)
    links=re.findall(r"^- \[[^\]]+\]\(https?://[^\)]+\)$",footer,re.M)
    assert len(links)>=2,(file,links)
    for img in imgs:
        p=(file.parent/img).resolve()
        assert p.parent==ROOT/"shared-assets" and p.name not in assetset
        with Image.open(p) as im:
            assert im.size==(1440,840) and im.format=="PNG"
            im.verify()
        assetset.add(p.name)
    print(title,words,"words, 2 original PNGs,",len(links),"resources")

# Independently recompute worked examples.
assert 240-(35+15)==190 and 240-(55+15)==170
assert 190-170==20
assert 100-98==2
assert math.isclose(100*.9*1.1,99)
assert 400/25==16 and 650/50==13
assert 60*16+.7*400==1240
assert 60*13+.7*650==1235
assert 120==2*60 and 100-75==25
assert (100-80)*1_000_000==20_000_000
assert (100-80)*200_000==4_000_000
assert 20_000_000*365==7_300_000_000 and 4_000_000*365==1_460_000_000
assert (100-85)/100==.15
assert 100-39-45==16 and 80*80==6400 and 88*80==7040 and 88*88==7744
assert math.isclose(7744/6400-1,.21)
assert (1+9)/2==5 and 5*100==500 and 9*100==900 and 900-500==400
assert 153+292==445  # rounded model inputs, not exact headline
assert len(assetset)==12
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable,str(Path(__file__).with_name("render.py")),"--out",tmp],check=True)
    assert {p.name for p in Path(tmp).glob("*.png")}==assetset
    digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for name in assetset:
        assert digest(Path(tmp)/name)==digest(ROOT/"shared-assets"/name),name
print("PASS: six exact titles, 12 PNGs decoded and reproduced byte-for-byte, final resource blocks, independent arithmetic.")
