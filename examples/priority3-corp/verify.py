"""Independent arithmetic and structural checks for the 33 corporate finance lessons."""
import math
import re
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[2]
courses = {
    'study-reading-a-company-from-its-accounts': [
        'Financial statement','Income statement','Balance sheet','Cash flow statement',
        'Working capital','Depreciation','Goodwill (accounting)','Capital expenditure'],
    'study-earnings-quality-and-the-annual-report': [
        'EBITDA','Free cash flow','Return on invested capital','Profit margin','Stock dilution',
        'Earnings management','Reading a 10-K','The quarterly update','Earnings call'],
    'study-what-a-business-is-worth': [
        'Price–earnings ratio','Earnings per share','Enterprise value','Comparing enterprise multiples',
        'Discounted cash flow','Weighted average cost of capital','Terminal value (finance)',
        'Valuation using multiples','Sensitivity analysis'],
    'study-valuation-across-industries': [
        'Growth investing','Semiconductor industry','Software as a service','Distressed securities',
        'Real estate investment trust','Fundamental analysis','Sum-of-the-parts analysis']
}
# Explicitly verify declared title literals against the original repository titles.
# Titles for the first course reflect the original lesson sequence.
all_assets=set()
words=[]
for course,titles in courses.items():
    for i,title in enumerate(titles,1):
        p=root/'courses'/course/'lessons'/f'{i:03}.md'
        body=p.read_text()
        assert body.startswith('# '+title+'\n'), (p, body.splitlines()[0],title)
        before,after=body.split('\n## Resources\n')
        assert len(re.findall(r'^## ',before,re.M))>=2
        links=re.findall(r'!\[([^\]]+)\]\(([^)]+)\)',before)
        assert len(links)==2, (p,links)
        for alt,rel in links:
            assert len(alt)>30
            assert rel.startswith('../../../shared-assets/p3-corp-') and rel.endswith('.png')
            img=(p.parent/rel).resolve()
            assert img not in all_assets, img
            all_assets.add(img)
            with Image.open(img) as fp:
                assert fp.format=='PNG' and fp.size==(1440,840), img
                fp.verify()
        resources=[line for line in after.splitlines() if line.strip()]
        assert len(resources)>=2 and all(re.fullmatch(r'- \[[^\]]+\]\(https://[^ )]+\)',line) for line in resources),p
        words.append(len(before.split()))
assert len(all_assets)==66

def eq(actual,expected,tol=1e-8):
    assert math.isclose(actual,expected,rel_tol=0,abs_tol=tol),(actual,expected)
# Accounts: accrual transaction, income bridge, balance sheet, cash bridge.
eq(100+60,160);eq(100+100,200);eq(100-60,40)
eq(1000-600-250-20-26,104);eq(900-450-350,100);eq(900-500-350,50)
eq(1+4+5+10,20)
eq(4+2+4+10,20);eq(20+3,13+10)
eq(104+50-70-40+25,69);eq(100+69-120+60-15-10,84)
eq(60+45-30,75);eq(630*1.2,756);eq((500-50)/5,90);eq((500-50)/10,45)
eq(18-(14-4),8);eq(min(30-25,8),5);eq(8-5,3)
eq(600/6,100);eq(150-100,50);eq(150-30,120);eq(150-60,90)
# Earnings quality: EBITDA/cash, ROIC, operating leverage, dilution, quarterly comparisons.
eq(120-78,42);eq(18+6+6+12,42);eq(42-8-6-6-20,2)
eq(60-35,25);eq(25-18,7);eq(60-65,-5)
eq(30*.75,22.5);eq(22.5/150,.15);eq(22.5-150*.1,7.5);eq(18/60,.3);eq(5/20,.25)
eq((2.2*40-50)/220,38/220);eq((1.8*40-50)/180,22/180)
eq(1/12,.08333333333333333);eq(12/11,1.09090909090909)
eq(100-40-30,30);eq(100-20-30,50)
eq(50/70-1,-2/7);eq(50/40-1,.25);eq(30-24,6)
# Valuation: claim matching, multiples, DCF, WACC, terminal, scenario analysis.
eq(40/2,20);eq(40/4,10);eq(1/.08,12.5);eq(2/.12,16.666666666666668)
eq((10+12)/2,11);eq(22/11,2);eq(20/8,2.5)
eq(200+100-30,270);eq(270-40+10,240)
eq(300/45,6.666666666666667);eq(300/35,8.571428571428571);eq(300/10,30)
pvs=sum(v/1.1**i for i,v in enumerate([20,24,28],1))
tv=28*1.02/(.1-.02)/1.1**3
eq(pvs,59.05,.01);eq(tv,268.22,.01);eq(pvs+tv,327.27,.01);eq(pvs+tv+15-80,262.27,.01)
eq(.6*.12+.4*.06*.75,.09);eq(.3*.2+.7*.12*.75,.123)
eq(51/(.08-.02),850);eq(850/1.08**5,578.50,.01)
eq(80*(1-.02/.1),64);eq(80*(1-.02/.05),48)
eq((25*7-60+10)/15,8.33,.01);eq((25*8-60+10)/15,10);eq((25*10-60+10)/15,13.33,.01)
eq(10/(.09-.02),142.86,.01);eq(10/(.1-.02),125);eq(10/(.09-.03),166.67,.01)
eq(90*.12*.75-3,5.1);eq(100*.15*.75-4,7.25);eq(110*.17*.75-6,8.025)
# Industry applications.
eq(10*.2,2);eq(10*.05,.5);eq(100*1.25**5,305.18,.01)
eq(10000/(500*.5),40);eq(10000/(500*.8),25);eq(120/12*3,30)
eq(1000-100+150,1050);eq((1000-100+150)/1000,1.05)
eq(.6*20+.4*40,28);eq(28/1.15**2,21.17,.01)
eq(30-3-9,18);eq(18/.06,300);eq(18/.075,240);eq(8+10-3,15)
eq(100-60-25,15);eq(100-65-25,10);eq(95_000*(1040-650)/1e6-25,12.05)
eq(50*8+20*12+30*6,820);eq(820-40-200+30,610)
print(f'{len(words)} lessons, {len(all_assets)} unique PNGs, {sum(words):,} whitespace-delimited instructional words; arithmetic and structural checks passed.')
