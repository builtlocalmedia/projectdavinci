"""Wave 4 arithmetic, copy parity, source and visual inventory regression."""
import collections,json,math,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).parent
def close(a,b,tol=.001):
    assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-8),(a,b)
# Transformers: same nominal summed ratings do not imply substitution;
# fictional manufacturing queue with no cancellations.
close(100/1,100)
backlog=60;seq=[backlog]
for year in range(1,9):
    backlog+=130-(100 if year<=2 else 150);seq.append(backlog)
assert seq==[60,90,120,100,80,60,40,20,0]
# Data center: energy boundary and series efficiency.
close(.96*.94,.9024);close(1/(.96*.94),1.108156)
close((1/.94-1/.97)*8760,288.221)
close(.9/6*60,9);close(.9/7.2*60,7.5)
assert [3,3+1,2*3]==[3,4,6]
close(60*20,15*80);close(80/20,4)
close(1.2*8760,10512);close(1.5*8760,13140);close(.3*8760,2628)
close(13140/10512,1.25);close(2628/13140,.2)
# AI load, energy, efficiency and units.
close((.75*1.2+.25*.3)*1000,975);close((.25*1.2+.75*.3)*1000,525)
close(80*8760,700800);close(.25*80*8760,175200)
close(80*1.25*8760,876000);close(100*1.2*8760,1051200)
close(100*.5*8760/1000,438);close(100*.9*8760/1000,788.4)
close((.4*3000)/(.8*1000)-1,.5)
close(23600/1000,23.6);close(7800/1000,7.8);close(6800/1000,6.8)
close(6000+2500,8500);close(950/485,1.958763)
# SMR fictional comparisons and finance, not project costs.
close(900/3,300);close(900-300,600);close(3*250,750)
one=250*8760*.9;close(one,1971000);close(one*(3+2+1),11826000);close(one*4,7884000)
close(6.6e9/1e6,6600)
assert [(1.6e9+600e6/n)/250000 for n in (3,6,12,30)]==[7200,6800,6600,6480]
close(1e9*.08,80e6);close(1e9*((1.08)**2-1),166.4e6)
# Canonical content and package references.
slugs=['transformer-shortages','data-center-power-distribution','ai-electricity-demand','small-modular-reactors']
origins={'course-'+s:(ROOT/f'courses/{s}/lessons/001.md').read_bytes() for s in slugs}
catalog=json.loads((ROOT/'catalog.json').read_text());entries=0;packages=set();new=set()
for c in catalog['courses']:
    m=json.loads((ROOT/c['manifest']).read_text())
    src={x['id']:x for x in json.loads((ROOT/m['sources']).read_text())}
    for l in m['lessons']:
        o=l['originalCourseId']
        if o not in origins:continue
        data=(ROOT/l['markdown']).read_bytes();assert data==origins[o],l['id']
        body=data.decode();assert 'oldid=' not in body and body.count('\n## Resources\n')==1
        visuals=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
        assert len(set(visuals))>=4 and all(p in m['assets'] for p in visuals),l['id']
        new.update(p for p in visuals if Path(p).name.startswith('wave4-'))
        links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
        assert [(src[i]['label'],src[i]['url']) for i in l['sourceIds']]==links,l['id']
        packages.add(c['id']);entries+=1
assert entries==18 and len(packages)==14
assert len(new)==17 and new=={str(x.relative_to(ROOT)) for x in (ROOT/'shared-assets').glob('wave4-*.png')}
archive=json.loads((HERE/'retired-sources.json').read_text());assert len({x['id'] for x in archive})==len(archive)
print(f'PASS Wave 4: manufacturing, data center, AI and SMR numerical anchors; {entries} synchronized entries across {len(packages)} packages; {len(new)} new referenced graphics; source parity')
