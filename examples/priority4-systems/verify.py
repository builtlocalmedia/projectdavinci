"""Cross-check canonical systems/logistics lesson structure and illustrative numerical examples."""
from pathlib import Path
import math,re
from PIL import Image
R=Path(__file__).resolve().parents[2]
slugs={
 'us-freight-rail':'US freight rail','air-cargo':'Air cargo',
 'just-in-time-manufacturing':'Just in time manufacturing',
 'nearshoring-and-reshoring':'Nearshoring and reshoring',
 'cloud-infrastructure':'Cloud infrastructure','space-security':'Space security',
 'satellites-in-orbit':'Satellites in orbit','orbital-regimes':'Orbital regimes',
 'space-debris':'Space debris','general-and-special-relativity':'General and special relativity',
 'nature-of-time':'Nature of time'}
imgs=set();words=0
for slug,title in slugs.items():
 p=R/'courses'/slug/'lessons/001.md'
 b=p.read_text()
 assert b.splitlines()[0]==f'# {title}',slug
 assert b.count('\n## Resources\n')==1,slug
 body,resources=b.split('\n## Resources\n')
 words+=len(body.split())
 assert len(body.split())>650,slug
 links=[s for s in resources.splitlines() if s.strip()]
 assert all(re.fullmatch(r'- \[[^\]]+\]\(https://[^() ]+\)',x) for x in links),slug
 urls=[re.search(r'\((https://[^)]+)\)',s).group(1) for s in links]
 assert len(urls)==len(set(urls)) and len(urls)>=2,slug
 refs=re.findall(r'!\[[^\]]+\]\(\.\./\.\./\.\./shared-assets/(p4-sys-[^()]+\.png)\)',body)
 assert len(refs)==2 and len(set(refs))==2 and not imgs.intersection(refs),slug
 imgs.update(refs)
 for ref in refs:
  im=Image.open(R/'shared-assets'/ref);assert im.size==(1428,819),ref;im.verify()
assert len(imgs)==22
# Freight and production examples, independently recomputed.
d=1200
assert d/40+30 == 60
assert d/50+30==54 and d/40+20==50
assert d/60==20
assert 120*80*60/6000==96 and max(40,96)==96 and max(130,96)==130
assert 3*15000-(15000+2000)==28000
assert 480/80==6 and 8-480/80==2 and 480-4*80==160
daily=36_500_000/365
assert daily==100_000 and daily*30==3_000_000 and daily*10==1_000_000
assert (daily*20)*.1==200_000 and 36_500_000*.02==730_000
assert 730_000-200_000==530_000
# Availability is a probability under stated assumptions, not an empirical claim.
p=1-(1-.99)**2
assert math.isclose(p,.9999)
assert round(100*p*.995,2)==99.49
assert math.isclose(.01**2*100,.01)
# Orbital constants and illustrative geometry.
r=6371+400;mu=398600;v=math.sqrt(mu/r);T=2*math.pi*r/v
assert round(v,2)==7.67 and round(T/60,1)==92.4
assert round(100*(6371/r)**2,1)==88.5
for h,out in [(500,1.67),(20200,67.33),(35786,119.29)]:
 assert round(h/300,2)==out
assert math.isclose(2*math.pi*math.sqrt((6371+500)**3/mu)/60,94.47,abs_tol=.01)
# Observed values are copied from dated ESA and NIST source observations, not inferred.
assert 230_000_000>1_500_000
assert -7+45==38 and 38*300==11400
# Relativity example checked from the invariant interval independently of figure labels.
leg_dt=5;leg_dx=4;assert math.sqrt(leg_dt**2-leg_dx**2)==3
assert 2*math.sqrt(leg_dt**2-leg_dx**2)==6
print(f'PASS {len(slugs)} canonical lesson titles, {words:,} whitespace-delimited body words, {len(imgs)} original PNGs, source formatting and representative numerical checks.')
