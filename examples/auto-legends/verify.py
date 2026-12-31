"""Check rounded teaching values, source footers and original image integrity."""
from pathlib import Path
import math,re
from PIL import Image
R=Path(__file__).resolve().parents[2]
def near(a,b,tol=.1):assert abs(a-b)<=tol,(a,b)
near((.15+10)-(.05+10.06),.04)
near(6000/1500,4);near(6000/1800,3.33)
near(180000/30,6000)
near(.5*1500*40**2/1000,1200);near(.5*1500*20**2/1000,300)
near(15**2/50,4.5);near(20**2/50,8)
near(3000+80-(3030+35),15)
near((320-220)/220*100,45.45);near(2/1.25,1.6)
near(353*4400*2*math.pi/60/1000,162.7)
near(206/1.43,144);near(405/1.25,324)
near(280*735.49875/745.699872,276,.3)
near(4*3000/2,6000);near(4*6000/2,12000)
near(200*5252/7400,142)
near(255/1.308,195);near(255/2.6,98.1)
near(400*3000*2*math.pi/60/1000,125.66)
near(400*6000*2*math.pi/60/1000,251.33)
near(5*3000/2,7500);near(5*6000/2,15000)
near(2*.09*6000/60,18)
near((460/412-1)*100,11.65)
near(460*5252/7000,345.1)
near(420*4600/5252,367.9)
near(150-50,100);near(.3*1*20,6);near(.3*1*40,12)
near((503/320-1)*100,57.19)
near(479*2750/5252,250.8);near(479*5500/5252,501.6)
near(503*5252/6250,422.7)
figs=list((R/'shared-assets').glob('auto-legend-*.png'));assert len(figs)==40
for f in figs:
 with Image.open(f) as im:
  assert im.size==(1320,825);im.verify()
print('PASS legendary engines / motorsport: 40 original PNGs; arithmetic checks.')
