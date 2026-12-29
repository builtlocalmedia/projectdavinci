"""Independent arithmetic checks and structural/asset QA for the 21 infra lessons."""
from pathlib import Path
import re, hashlib, math
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
SLUGS = """gpu-architecture tensor-cores high-bandwidth-memory gpu-interconnects distributed-computing distributed-model-training ai-networking collective-communications scale-up-and-scale-out inference-optimization ai-accelerators frontier-model-training-costs inference-economics open-weights-vs-proprietary-ai sovereign-ai ai-and-employment ai-national-security artificial-general-intelligence ai-alignment-and-existential-risk theories-of-intelligence ai-scaling-limits""".split()
hashes=set()
counts=[]
for slug in SLUGS:
    path=ROOT/"courses"/slug/"lessons"/"001.md"
    body=path.read_text()
    assert body.count("\n## Resources\n")==1, slug
    parts=body.split("\n## Resources\n")
    links=re.findall(r'(?m)^- \[[^]]+\]\((https?://[^\s)]+)\)$',parts[1])
    assert len(links)>=2 and len(links)==len(set(links)),slug
    refs=re.findall(r'!\[([^]]+)\]\(../../../(shared-assets/p2-infra-[^)]+\.png)\)',parts[0])
    assert len(refs)==2,slug
    assert [Path(ref[1]).name for ref in refs]==[f"p2-infra-{slug}-{i}.png" for i in (1,2)],slug
    for alt,img in refs:
        p=ROOT/img; assert p.is_file() and len(alt)>=25
        with Image.open(p) as im: assert im.format=="PNG" and im.size==(1430,832); im.verify()
        h=hashlib.sha256(p.read_bytes()).hexdigest(); assert h not in hashes; hashes.add(h)
    n=len(re.findall(r"\w+(?:[’'-]\w+)*",parts[0]))
    assert 800<=n<=1500,(slug,n)
    counts.append(n)
    print(f"{slug}: {n} body words, 2 figures, {len(links)} sources")
def eq(a,b,tol=1e-9): assert math.isclose(a,b,rel_tol=tol,abs_tol=tol),(a,b)
def approx(a,b,digits): eq(round(a,digits),b)
# GPU
eq(32*4,128); eq(4*32,128); eq(32*32,1024); eq(128/1024,.125)
eq(100/2,50); eq(10*2,20)
# Tensor
A=[[1,2,3],[4,5,6]]; B=[[7,8],[9,10],[11,12]]
assert [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]==[[58,64],[139,154]]
eq(2*128**3,4194304);eq(128**2*(2+2+4),131072);eq(2*128**3/131072,32); eq(128**3*4,8388608);eq(128**2*4,65536)
approx(1/(.6/5+.4),1.92,2)
# HBM
eq(1024*4/8,512); eq(8*512,4096); eq(40/2000*1000,20);eq(40/4000*1000,10);eq(80/2000*1000,40);eq(80/4000*1000,20);eq(2000/40*4,200)
# Interconnect
eq(400/8,50);eq(100/50,2);eq(100/100,1);eq(100/25,4)
# Distributed
eq(10+90/2,55);approx(100/55,1.82,2);eq(10+90/10,19);approx(100/19,5.26,2);approx((1-.99**64)*100,47.4,1)
# Model training
eq(128/4,32);approx(100*4/7,57,0);approx(100*16/19,84,0);eq(20*(2+2+4+4+4),320)
# Network
eq(100/8,12.5);eq((200-100)*.0008/8*1000,10);eq(10/12500*1000,.8);eq((120/100-1)*100,20)
# Collectives
assert [sum(10**i*j for i in range(4)) for j in range(1,5)]==[1111,2222,3333,4444]
eq(2*7/8*800,1400);eq(1.4/12.5*1000,112)
# Scale-up
eq(8*100/200,4);eq(24*(.1/100+.00001)*1000,24.24);eq(24*(.1/10+.0001)*1000,242.4)
eq((2.4/100+.00001)*1000,24.01);eq((2.4/10+.0001)*1000,240.1);eq(240.1-100,140.1)
# Inference
eq(2*32*8*128*2,131072);eq(131072*8192/2**30,1);eq(1/.02,50);eq(4/.032,125);eq(1/.032,31.25)
# Accelerators
approx(100/55,1.82,2);approx(100/19,5.26,2);approx(100/91,1.10,2)
# Training costs
eq(2000*30*24,1440000);eq(2000*30*24*3,4320000);eq(2000*27*24*3,3888000)
eq(4320000-3888000,432000);eq(60e6/4,15e6);eq(2000*365*24*.6,10512000)
approx(15e6/10512000,1.43,2);approx(15e6/(10512000/2),2.85,2);eq(2*720,1440);eq(1440*80,115200)
# Inference economics
eq(4*2,8);eq(100*3600,360000);approx(8/.36,22.22,2);approx(8/.09,88.89,2)
eq(6000*2/1e6+1000*8/1e6,.02);eq(.02/.5,.04);approx(.03/.9,.0333,4)
# Open models
eq(6000/(.05-.01),150000);eq(.05*1e5,5000);eq(6000+.01*1e5,7000);eq(.05*250000,12500);eq(6000+.01*250000,8500)
# Sovereignty
eq(1000*30*24,720000);eq(720000*.95,684000);eq(684000*.7,478800);eq(100*10*24,24000)
# Employment
eq(6/40,.15);approx((40/34-1)*100,17.6,1);eq(4/40,.10);approx((40/36-1)*100,11.1,1)
# National security
eq(.01*9900,99);eq(9900-99,9801);eq((95+9801)/10000*100,98.96);approx(95/194*100,49.0,1)
# AGI
approx(.98**20*100,66.8,1);approx(.95**20*100,35.8,1)
# Intelligence / scaling
eq(sum([90,60,60])/3,70);eq(sum([70,70,70])/3,70)
approx(2**-.2,.871,3);approx(10**-.2,.631,3);eq(80/2+20,60);eq(60+10,70)
approx(100/60,1.67,2);approx(100/70,1.43,2);eq(2*70/100-1,.4)
print(f"PASS: {len(SLUGS)} canonical lessons, {sum(counts)} body words, {len(hashes)} unique PNGs, independent arithmetic")
