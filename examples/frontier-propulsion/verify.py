"""Check frontier propulsion structural, graphic and numerical evidence."""
from pathlib import Path
import math, re, hashlib
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
SLUGS=["cold-gas-thruster-technology","rotating-detonation-engines","aerospike-rocket-engines","ion-and-plasma-propulsion","nuclear-thermal-propulsion"]
seen=set();hashes=set();sources=0;words=0
for slug in SLUGS:
    for i in (1,2):
        p=ROOT/"courses"/("frontier-"+slug)/"lessons"/f"{i:03}.md"
        s=p.read_text()
        assert s.startswith("# ") and s.count("\n## Resources\n")==1,p
        body,refs=s.split("\n## Resources\n")
        n=len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b","\n".join(line for line in body.splitlines() if not line.startswith(("#","!")))))
        assert n>=800,(p,n);words+=n
        r=re.findall(r"^- \[([^\]]+)\]\((https?://[^\s]+)\)$",refs,re.M)
        assert len(r)>=3 and len({u for _,u in r})==len(r),p
        sources+=len(r)
        figs=re.findall(r"!\[([^\]]+)\]\(../../../(shared-assets/frontier-prop-[^\)]+\.png)\)",body)
        assert len(figs)==2,p
        for alt,f in figs:
            assert len(alt)>40 and f not in seen,(p,f)
            seen.add(f)
            data=(ROOT/f).read_bytes()
            digest=hashlib.sha256(data).hexdigest()
            assert digest not in hashes,f;hashes.add(digest)
            with Image.open(ROOT/f) as im:
                assert im.size==(1320,825) and im.format=="PNG"
                im.verify()
assert len(seen)==20
assert len(list((ROOT/"shared-assets").glob("frontier-prop-*.png")))==20
def close(x,y,tol=.1):assert abs(x-y)<=tol,(x,y)
close(.1*10,.5*2);close(1/10,.1); close(.1*10,1); close(100+20,120)
close(4000*4.44822/1000,17.8);close(5800*4.44822/1000,25.8)
def fraction(delta_v,isp): return 100*(1-math.exp(-delta_v/(9.80665*isp)))
close(fraction(1000,300),28.8);close(fraction(1000,330),26.6)
close(fraction(1000,300)-fraction(1000,330),2.2)
close(436.5-339,97.5);close((436.5/339-1)*100,28.8)
close(2*1000/20000,.1,.0001);close(2*1000/40000,.05,.0001)
close(.091/3.25e-6,28000);close((.091/3.25e-6)/9.80665,2855,1)
close(.1*100*86400,864000);close(.1*100*86400/1000,864)
close(1/2**2,.25,.00001)
close(fraction(3000,450),49.3);close(fraction(3000,900),28.8)
print(f"PASS 10 frontier propulsion chapters, {words:,} prose words, {sources} source references, 20 unique PNGs; numerical examples checked.")
