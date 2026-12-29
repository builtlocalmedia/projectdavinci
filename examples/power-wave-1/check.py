"""Independent numerical regression and canonical-reading synchronization checks.

Run from any directory after package generation: python examples/power-wave-1/check.py.
Examples are hypothetical, except explicitly labeled physical constants. No market estimates.
"""
from pathlib import Path
import json, math, re
root=Path(__file__).resolve().parents[2]
def near(actual,expected,rel=0.005):
    assert math.isclose(actual,expected,rel_tol=rel,abs_tol=1e-9),(actual,expected)

# Recompute representative values by direct unit arithmetic.
near(12*5,60)
near(12/2.4,5)
near(2*0.25*8,4)
near(4*0.15,0.60)
near(0.6*24,14.4)
near(10e6/0.96-10e6,0.417e6)
near((10e6/0.96)/(2*math.pi*1800/60),55260)
near(4*1800/120,60)
near(120*math.sqrt(2),170)
near(100*0.25,25)
near(math.sqrt(3)*230,398)
near(math.sqrt(3)*400*100/1000,69.3)
near(math.sqrt(3)*400*100*.8/1000,55.4)
near(100/.8,125)
near((125/100)**2,1.5625)
near(math.sqrt(3)*400*100*.9/1000,62.4)
near(240*20,4800)
near(4800/2400,2)
near(10*.8,8)
near(1e8/1e5,1000)
near((1e8/1e5)**2*4/1e6,4)
near((1e8/5e5)**2*4/1e6,.16)
near(3/1+3/3,4)
near(900-300-500,100)
near(100*2,200)
near(2*math.pi*60*1e-6*1e5,37.7)
near((320-80)/(1.5-.9),400)
near(80+1.5*100,230)
near(320+.9*100,410)
near(80+1.5*800,1280)
near(320+.9*800,1040)

# Circuit chapters 1–8: voltage, current, energy, resistance and phase calculations.
near(1*(0-12),-12)
near(12/.03,400)
near(400*50/1000*3,60)
near(400*50/1000*.5,10)
near(3/2,1.5)
near(10/(8.5e28*1.6e-19*2e-6),.000368)
near(1/(10/(8.5e28*1.6e-19*2e-6))/60,45.33)
near(100**2*.05,500)
near(200**2*.05,2000)
near(1.68e-8*200/25e-6,.1344)
near(50*.1344,6.72)
near(50**2*.1344,336)
near((400-6.72)*50,19664)
near(12/(2+1/(1/6+1/6)),2.4)
near(2.4*2,4.8)
near((12-4.8)/6,1.2)
near(2.4**2*2+2*7.2*1.2,28.8)
near(12/(2+6),1.5)
near(math.hypot(6,8),10)
near(math.degrees(math.atan2(8,6)),53.1)
near(100/math.hypot(6,8),10)
near(10**2*6,600)
near(10**2*8,800)
near(math.hypot(600,800),1000)
near(.1*20,2)
near(.5*.1*4**2,.8)
near(.5*.1*8**2,3.2)
near(2*math.pi*60*.1,37.7)
near(2*math.pi*120*.1,75.4)
near(.001*10,.01)
near(.5*.001*10**2,.05)
near(.5*.001*20**2,.2)
near(.1/.001*.05,5)
near(math.hypot(8,6),10)
near(10000/(250*1),40)
near(10000/(250*.8),50)
near(40**2*.1,160)
near(50**2*.1,250)
near((250-160)/160,.5625)
near(math.sqrt(12.5**2-10**2),7.5)

# Chapter 9 three-phase power and the two-hour energy integral.
apparent=math.sqrt(3)*480*100/1000
near(apparent,83.14)
near(apparent*.90,74.82)
near(apparent*math.sqrt(1-.90**2),36.24)
near(apparent*.90*2,149.65)

# Verify all readers of each rewritten canonical short lesson contain identical bytes.
slugs=['electricity-basics','generators','ac-and-dc','three-phase-power',
'transformers-and-substations','high-voltage-transmission','hvdc','us-electric-grid']
study='study-circuit-theory-for-the-trading-desk'
canonical={f'course-{s}':(root/f'courses/{s}/lessons/001.md').read_bytes() for s in slugs}
catalog=json.loads((root/'catalog.json').read_text())
active_entries=0
packages=set()
for c in catalog['courses']:
    m=json.loads((root/c['manifest']).read_text())
    src={x['id']:x for x in json.loads((root/m['sources']).read_text())}
    for l in m['lessons']:
        origin=l['originalCourseId']
        if origin not in canonical and origin!=f'course-{study}':continue
        data=(root/l['markdown']).read_bytes()
        if origin in canonical:assert data==canonical[origin],l['markdown']
        body=data.decode()
        assert '## Resources' in body and 'oldid=' not in body
        assert re.search(r'!\[[^\]]+\]\(../../../shared-assets/wave1-',body),l['markdown']
        links=re.findall(r'^- \[([^\]]+)\]\((https?://[^\s]+)\)\s*$',body.split('\n## Resources\n')[1],re.M)
        assert [(src[i]['label'],src[i]['url']) for i in l['sourceIds']]==links,l['id']
        active_entries+=1;packages.add(c['id'])
assert active_entries==41 and len(packages)==17,(active_entries,packages)
retired=json.loads((root/'examples/power-wave-1/retired-sources.json').read_text())
assert len({x['id'] for x in retired})==len(retired)
print(f'PASS Wave 1: numerical anchors, {active_entries} synchronized readings across {len(packages)} packages, active source parity, archived IDs')
