"""Check stated illustrative arithmetic and 38 local image links."""
from decimal import Decimal as D
from pathlib import Path
import re
from PIL import Image
root=Path(__file__).resolve().parents[2]
def check(expr,expected):
    assert expr==expected,(expr, expected)
# Desk 1–10
check((D("2204.62")/60*D("5.60")).quantize(D(".01")),D("205.76"))
check((D("6.15")-D("5.60")-D(".22")-D(".08")-D(".05")-D(".07"))*100000, D("13000"))
check(D("13000")-D(".10")*100000,D("3000"))
check(100000//5000,20); check(D(".50")*100000,D("50000"))
check(D("6.15")-D("5.60")-D(".22")-D(".08")-D(".05"),D(".20"))
check(D("6.18")-D("5.60")-D(".34")-D(".08")-D(".05"),D(".11"))
check((D("6.30")-D("5.60"))*100000,D("70000"))
check((D("5.60")-D("5.00"))*100000,D("60000"))
check(D("560000")*D(".06")*D(".25"),D("8400"))
check(D("18000")-D("8400")-D("6000")-D("2000"),D("1600"))
check(D("630000")-(D("600000")-D("16400")),D("46400"))
check(D("10000")*D(".05")*D(".5")+90,D("340"))
check(D("10000")*D(".08")*D(".5")+90,D("490"))
check(D("10000")*(1+D(".03")*D(".5"))+90,D("10240"))
check(D(".50")*100000-D(".50")*70000,D("15000"))
check(D("4.85")+D("6.00")-D("5.20"),D("5.65"))
check(D("5.80")-D("5.65"),D(".15"))
check((77-70)*100000,700000)
check((73-70)*100000+(75-73)*100000+(77-75)*100000,700000)
# Crude/gas 1–9
check(1000000*10,10000000)
check(D("111.26")-D("94.87"),D("16.39"))
check(76-3-71,2);check(76-7-71,-2)
check(D("80")+D("1.40"),D("81.40"))
check(D("80")-D(".60")+D("2.50"),D("81.90"))
check((D("2.40")*42*2+D("2.65")*42-D("80")*3)/3,D("24.30"))
check(D("24.30")-(D(".20")*42*2/3),D("18.70"))
check((D("4")+D("3"))-(D("3")+D(".40")),D("3.60"))
check((D("3.60")-D("1"))*10000,D("26000"))
check((D("10.80")-D(".80")-(D("12")-D("2.30")))*3000000,D("900000"))
check(D(".40")*30000+D(".30")*18000+D(".30")*12000,D("21000"))
check(D(".40")*40000+D(".30")*18000+D(".30")*12000,D("25000"))
check((24000-18000)*20,120000)
check(26000*20-120000,400000)
check(400000-18000*20,40000)
check(16000*20+(18000-16000)*20,360000)
check(26000*5,130000)
check((900000-300000)//30,20000)
check(round((900000-300000)/35),17143)
check(round(600000/19000,2),31.58)
# Reference and image integrity.
files=[]
for course,n in [('study-the-physical-commodity-desk',10),('study-crude-gas-and-the-price-of-distance',9)]:
    for num in range(1,n+1):
        p=root/'courses'/course/'lessons'/f'{num:03}.md'
        s=p.read_text()
        assert s.count('## Resources')==1,p
        end=s.split('## Resources\n\n')[1].strip()
        assert all(re.fullmatch(r'- \[[^\]]+\]\(https://[^)]+\)',line) for line in end.splitlines()),p
        refs=re.findall(r'!\[([^\]]+)\]\((../../../shared-assets/p1-desk-[^)]+)\)',s)
        assert len(refs)==2,p
        for alt,link in refs:
            assert len(alt)>40,p
            asset=(p.parent/link).resolve()
            with Image.open(asset) as im:
                assert im.format=='PNG' and im.width==1040
                im.verify()
            files.append(asset)
assert len(set(files))==38
print('PASS: 38 illustrative arithmetic comparisons, 19 resources sections, 38 distinct local PNG references.')
