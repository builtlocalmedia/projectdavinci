"""Deterministic scope, graphic, resource and representative arithmetic audit for Tier 2."""
from pathlib import Path
import re
from math import isclose
from PIL import Image

root = Path(__file__).resolve().parents[2]
courses = [
    "chinas-electric-vehicle-revolution",
    "chinas-critical-materials-empire",
    "chinas-energy-and-power-systems",
    "chinas-quest-for-technological-self-sufficiency",
    "chinas-infrastructure-revolution",
    "chinas-food-and-water-security",
]
images = set()
words = 0
for course in courses:
    lessons = root / "courses" / course / "lessons"
    assert sorted(p.name for p in lessons.glob("*.md")) == [f"{n:03}.md" for n in range(1, 5)], course
    for file in sorted(lessons.glob("*.md")):
        body = file.read_text()
        assert body.startswith("# "), file
        assert body.count("\n## Resources\n") == 1, file
        prose, resources = body.split("\n## Resources\n", 1)
        assert re.search(r"\]\(https://[^)]+\)", resources), file
        assert len(prose.split()) >= 800, (file, len(prose.split()))
        references = re.findall(r"!\[([^\]]+)\]\(\.\./\.\./\.\./shared-assets/(china-ind-[^()\s]+\.png)\)", prose)
        assert len(references) == 2, file
        for alt, name in references:
            assert len(alt) > 10 and name not in images, (file, name)
            images.add(name)
            graphic = root / "shared-assets" / name
            with Image.open(graphic) as im:
                assert im.format == "PNG" and im.size == (1200, 760), graphic
                im.verify()
        words += len(prose.split())
assert len(images) == 48
assert images == {p.name for p in (root / "shared-assets").glob("china-ind-*.png")}

# Representative numerical checks: observed input ratios and illustrative calculations.
def approx(a, b, tol=0.01):
    assert isclose(a, b, rel_tol=0, abs_tol=tol), (a,b)

# EV: sales versus production categories, costs, output, charging.
approx(12.4/17.3*100, 71.68)
assert (60*100,60*70,60/15*100,54/15*100)==(6000,4200,400,360)
approx(54.160964/777.102455*100,6.97)
assert [600e6/x for x in (60e3,120e3,200e3)]==[10000,5000,3000]
approx((200*15/100)/.9/7,4.76)
approx((200*15/100)/.9/50,.67)
assert 16000*1.2==19200

# Minerals: mass accounting and denominator-specific shares.
approx(10*.8,8)
assert 1000*.05==50
assert 50*.8==40
assert 50-40==10
assert 20000/40==500 and 20000/50==400
approx(270/390*100,69.23)
approx(100*.7*.9,63)

# Energy and electricity: conversion, units, same-boundary arithmetic.
approx(100-53.2-28.6,18.2)
approx(1/.4,2.5)
assert (30*500)-(27*500)==1500
approx(1444.45+435.95+60.83+520.68+886.66,3348.57)
for factor,expected in [(0.25,2.19),(.50,4.38),(.80,7.008)]:
    approx(8760*factor/1000,expected)
assert (100*150,100*400,200*(280-180))==(15000,40000,20000)
approx(11.1/(11.1+4.3)*100,72.08)
approx(7*8.9,62.3)
approx(15/.9,16.67)

# Technology: input ratios, wafer yield, automation quality, scale.
approx(249.7/3613*100,6.91)
approx(3613-249.7,3363.3)
approx(70160/273900*100,25.62)
approx(6000/90,66.67)
assert 6000/60==100
approx(100*.95,95)
approx(140*.9,126)
approx((126-95)/95*100,32.63)
assert [300e6/x for x in (100,300,600)]==[3e6,1e6,.5e6]

# Infrastructure: distance, travel work, cost and discounted cash streams.
assert 400/250*60+45+20==161
assert 500*400==200000 and 300*400==120000
assert 10*20==200 and 10*500==5000
assert 20*3==60
assert 380+155+72==607  # independent rounding vs reported total 606
assert 10e6/100e3==100 and 10e6/200e3==50
annuity=(1-1.05**-20)/.05
approx(100/1.05,95.24)
approx(9*annuity-100,12.16)
approx(3*annuity-100,-62.61)
approx(100+6*annuity,174.77)
approx(120+3*annuity,157.39)

# Food: crop units, joint outputs, local water balance and cost increments.
approx(119.319*5.921,706.49)
approx(100.458*6.493,652.27,0.03)
assert 100*5==500 and 120*5==100*6==600 and 110*5.5==605
approx(104.5/20.284,5.15)
approx(17.203/96*100,17.92)
assert 18+78+4==100
assert 18*900+78*400-100*440==3400
approx(592.5/3001*100,19.74)
assert 100==60+40 and 75==60+15 and 100-75==25
assert 30+100+10==110+5+3+22
assert 800*.25/(800+3200)==.05

print(f"PASS: {len(courses)} courses, 24 chapters, {len(images)} referenced, unique and decoded PNG graphics, {words:,} lesson words excluding resources, representative arithmetic.")
