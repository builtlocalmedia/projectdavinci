"""Offline verification of the automotive dynamics track's lesson/graphic pairs and illustrative arithmetic."""
from pathlib import Path
from math import isclose, sqrt
from PIL import Image
import re
ROOT=Path(__file__).resolve().parents[2]
COURSES={
 "standalone-engine-management":"ecu",
 "science-of-engine-failure":"fail",
 "transmission-engineering-and-gear-ratios":"gear",
 "differentials-and-drivetrain-systems":"diff",
 "physics-of-vehicle-acceleration":"acc",
 "tire-engineering-and-traction":"tire",
 "suspension-geometry-and-vehicle-handling":"susp",
 "automotive-aerodynamics-and-downforce":"aero",
 "braking-systems-and-thermal-management":"brake",
 "weight-distribution-and-weight-transfer":"load",
}
def check(a,b): assert isclose(a,b,rel_tol=1e-8,abs_tol=1e-8),(a,b)
def main():
 used=set();count=0;words=0;urls=set()
 for slug,key in COURSES.items():
  for n in [1,2]:
   p=ROOT/f"courses/auto-{slug}/lessons/{n:03d}.md"
   s=p.read_text(); assert s.startswith("# ") and s.count("\n## Resources\n")==1
   body,refs=s.split("\n## Resources\n"); w=len(re.findall(r"\b[\w’'-]+\b",body))
   assert w>=800,(p,w); words+=w;count+=1
   assert "http://" not in body and "https://" not in body
   links=re.findall(r"^- \[[^\]]+\]\((https://[^)]+)\)$",refs,re.MULTILINE)
   assert len(links)>=2,(p,links);urls.update(links)
   assets=re.findall(r"!\[[^\]]+\]\(../../../shared-assets/(auto-dyn-[^)]+\.png)\)",body)
   assert len(assets)==2 and all(v.startswith(f"auto-dyn-{key}-{n:02d}-") for v in assets),(p,assets)
   for v in assets:
    assert v not in used;used.add(v)
    q=ROOT/"shared-assets"/v
    with Image.open(q) as im:
     assert im.format=="PNG" and im.size==(1200,760);im.verify()
 assert len(used)==40 and used=={p.name for p in (ROOT/"shared-assets").glob("auto-dyn-*.png")}
 # Time/kinematics, inertial leading-term ratios
 for rpm,ms in [(3000,40),(6000,20),(9000,40/3)]:check(120000/rpm,ms)
 for n,r in [(3000,1),(6000,4),(9000,9)]:check((n/3000)**2,r)
 # Gear torque and contact force, speeds at fixed wheel speed
 check(300*3*4*.9,3240)
 for gr,force,rpm in [(3,10800,6000),(2,7200,4000),(1,3600,2000)]:
  check(300*gr*4*.9/.30,force);check(6000*gr/3,rpm)
 check(8/10,.8);check(10/8,1.25)
 check(2*100,200);check(100+min(3*100,400),400);check(100+400,500)
 for m,a in [(1200,2.5),(1500,2),(1800,5/3)]:check(3000/m,a)
 check(120000/10,12000);check(120000/6000,20)
 for v,e in [(10,75),(20,300),(30,675)]:check(.5*1500*v*v/1000,e)
 check((300-75)/100,2.25);check((675-300)/100,3.75)
 check(.012*1500*9.81,176.58)
 for v,drag,rolling_kw,drag_kw in [(20,156,3.5316,3.12),(40,624,7.0632,24.96)]:
  check(.5*1.2*.65*v*v,drag);check(.012*1500*9.81*v/1000,rolling_kw);check(drag*v/1000,drag_kw)
 check(sqrt(.6**2+.8**2),1);check(8*.9,7.2)
 check(1200/30,40);check(1200/60,20)
 for v,drag,down,pkw in [(20,144,240,2.88),(40,576,960,23.04)]:
  check(.5*1.2*.60*v*v,drag);check(.5*1.2*1.0*v*v,down);check(drag*v/1000,pkw)
 check(860*9.81/1000,8.4366)
 for v,e in [(15,180),(30,720)]:check(.5*1600*v*v/1000,e)
 check(240000/(6*500),80);check(240000/(12*500),40)
 W=1500*9.81;front=.55*W;rear=.45*W;d=1500*4*.55/2.75
 check(W,14715);check(front,8093.25);check(rear,6621.75);check(d,1200)
 check(front-d,6893.25);check(rear+d,7821.75);check(front+d,9293.25);check(rear-d,5421.75)
 check(1500*5*.55/1.6,2578.125);check(1500*5*.55/1.8,2291.66666666667)
 check(4+4,8);check(2*1.1+6*.9,7.6)
 print(f"Verified {count} lessons, {words:,} body words, {len(used)} decoded unique original PNGs, {len(urls)} distinct resource URLs, all illustrative arithmetic.")
if __name__=="__main__":main()
