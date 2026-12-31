"""Structural and arithmetic verification for the five Tier 3 casebooks.
Run from any directory: python examples/china-governance/verify.py.
Does not fetch sources; EVIDENCE.md provides source reconciliation.
"""
from pathlib import Path
import math
import re
from PIL import Image

root=Path(__file__).resolve().parents[2]
courses={
'how-china-is-governed': [('structure','npc'),('budget','transfer'),('plan','rd'),('supervision','audit')],
'state-capitalism-the-chinese-model': [('ownership','ownership-chain'),('state-investment','mandate'),('credit','unicom'),('subsidy-channels','smelter')],
'china-and-the-global-south':[('bri-chain','bri-trade'),('debt-service','restructure'),('africa-sectors','africa-finance'),('latam-products','soy')],
'the-us-china-economic-relationship':[('us-goods','value-added'),('local-exposure','shock'),('tariff','usitc'),('policy-tools','diversification')],
'china-and-its-neighbors':[('japan-trade','korea-trade'),('rcep','asean-trade'),('india-trade','india-inputs'),('energy-margin','russian-oil')],
}
seen=set()
count=0
words=0
for course, figures in courses.items():
    for idx, names in enumerate(figures, 1):
        p=root/'courses'/course/'lessons'/f'{idx:03}.md'
        s=p.read_text()
        assert re.match(r'^# [^\n]+\n\n',s),p
        assert len(re.findall(r'^# ',s,re.M))==1,p
        assert s.count('\n## Resources\n')==1,p
        body,resources=s.split('\n## Resources\n')
        n=len(re.sub(r'!\[[^\]]+\]\([^\)]+\)','',body).split())
        assert 800 <= n <= 1250,(p,n)
        words+=n
        links=re.findall(r'^- \[[^\]]+\]\((https://[^\s]+)\)$',resources,re.M)
        assert len(links)>=2 and len(links)==len(resources.strip().splitlines()),p
        found=re.findall(r'!\[([^\]]+)\]\(([^)]+)\)',body)
        assert [ref for _,ref in found]==[f'../../../shared-assets/china-gov-{x}.png' for x in names],p
        for desc,ref in found:
            assert desc.strip()
            image=(p.parent/ref).resolve()
            assert image not in seen,image
            seen.add(image)
            with Image.open(image) as im:
                assert im.format=='PNG' and im.size==(1428,840),image
                im.verify()
        count+=1
assert len(seen)==40 and count==20
assert set(root.glob('shared-assets/china-gov-*.png'))==seen

def close(a,b,tol=1e-8):
    assert math.isclose(a,b,abs_tol=tol,rel_tol=0),(a,b)

# Governance: dated official aggregates and illustrative ratios.
close(790/2977*100,26.54,.01)
close(100-26.54,73.46)
close(9.9566+11.7218,21.6784)
close(3.8219+23.6355,27.4574)
assert round(11.7218/21.6784*100)==54
assert round(23.6355/27.4574*100)==86
close(100-60-30,10)
close(100*1.07**5,140.25517307)
close(50/1000*100,5)
close(70/2000*100,3.5)
# State capitalism: equity, fixed investment, interest, energy costs.
close(20*.6,12); close(20*.4,8)
close(2.18/5.09*100,42.8,.1)
close(8+7,15)
close(10_000_000*.04,400_000); close(10_000_000*.07,700_000)
close(37.7+36.2+26.1,100)
close(1300+14*60,2140); close(1300+14*45,1930)
# Global South: transport, debt, portfolio composition, commodities.
close(1*10-1*7,3)
close(100/10+100*.05,15); close(15-12,3)
close(15*12/ (15*10)-1,.2)
close(62.72+52.65+15.67+11.98,143.02)
close(2.59/4.61*100,56.2,.1)
close(100-67,33); close(101.9-74.5,27.4)
close(74.5/101.9*100,73.1,.1)
close((480/500-1)*100,-4)
close(1000-500-300,200)
# US–China: merchandise spread, value decomposition, labor and tariffs.
close(536.8-153.8,383)
close(100+100+50,250)
close(600*.2,120); close(100*.2,20)
close(120000/75,1600)
close(100*1.25,125); close(96*1.25,120)
close(250-200,50); close(50/250*100,20)
close(2+100_000*100/1_000_000,12)
close(4+100_000*100/1_000_000,14)
close((14/12-1)*100,16.7,.1)
# Neighbors: trade totals, data rounding and economic illustrations.
close(17.8+24.4,42.2)
close(24.4-17.8,6.6)
close(152.2487/432.4687*100,35.2,.1)
close(9500/10000*100,95); close(8500/10000*100,85)
assert 722.1031/351.5834>2
close(101.75-16.67,85.08)
close(16.67/437.10*100,3.81,.01)
close(101.75/675.45*100,15.06,.01)
close(60+15+25,100); close(40+35+25,100)
close(70-40,30); close(50-40,10); close(100-19,81)
print(f'{count} lessons; {words:,} body words; {len(seen)} unique verified 1428×840 PNGs. All numeric assertions passed.')
