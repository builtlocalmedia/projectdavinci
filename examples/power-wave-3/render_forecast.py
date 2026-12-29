"""Original Wave 3 forecasting and capstone figures. Python 3, numpy, matplotlib."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'power-wave-2'))
from render_common import chart,diagram,box,wire,arrow,label,BLUE,ORANGE,GREEN,PURPLE,INK,MUTED,GRID,OUT
def save(fig,name):
    fig.savefig(OUT/('wave3-'+name+'.png'),dpi=144)
    plt.close(fig)
def style(ax,x=None,y=None):
    if x:ax.set_xlabel(x)
    if y:ax.set_ylabel(y)
def base(title,subtitle):
    return chart(title,subtitle)
def diag(title,subtitle):
    return diagram(title,subtitle)
def points(ax,x,y,c=BLUE,**kw):
    ax.plot(x,y,marker='o',lw=2.7,color=c,**kw)
def bars(ax,x,y,c=BLUE,**kw):
    return ax.bar(x,y,color=c,**kw)
def values(ax,x,y,fmt='{:.0f}'):
    for a,b in zip(x,y):ax.annotate(fmt.format(b),(a,b),xytext=(0,6 if b>=0 else -7),textcoords='offset points',ha='center',va='bottom' if b>=0 else 'top',fontsize=13,color=INK)
def figline(name,title,sub,x,y,ylabel,color=BLUE):
    f,a=base(title,sub);points(a,x,y,color);style(a,'Hour ending',ylabel);a.set_xticks(x);save(f,name)
# Shared 14-day dataset
d=np.genfromtxt(HERE/'forecast.csv',delimiter=',',names=True)
day=d['day'].astype(int);t=d['issued_temp_f'];y=d['actual_mw']
X=np.c_[np.ones(len(t)),np.maximum(65-t,0),np.maximum(t-65,0)]
b=np.linalg.lstsq(X[:8],y[:8],rcond=None)[0]
fit=X[:8]@b
fore=np.array([X[i]@np.linalg.lstsq(X[:i],y[:i],rcond=None)[0] for i in range(8,len(y))])
prev=y[7:-1];act=y[8:];e=act-fore
# 01
f,a=base('Forecast the shape of demand','Fictional gross load • average MW in each four-hour block')
p=np.arange(6);points(a,p,[220,240,300,320,380,280]);points(a,p,[225,235,290,315,365,285],ORANGE,ls='--')
a.set_xticks(p,['00–04','04–08','08–12','12–16','16–20','20–24']);style(a,'Time block','Average MW');a.legend(['Realized','Forecast'],fontsize=13);save(f,'forecast-01-profile')
f,a=diag('Separate issue time and outcome','Illustrative chronology • information available at origin')
box(a,.1,3.7,2.8,1.2,'Issued weather\nDay 8 noon',BLUE,size=16);box(a,3.6,3.7,2.8,1.2,'Forecast\nDay 8 evening',GREEN,size=16);box(a,7.1,3.7,2.8,1.2,'Target load\nDay 9 evening',ORANGE,size=16)
arrow(a,(2.9,4.3),(3.6,4.3));arrow(a,(6.4,4.3),(7.1,4.3));label(a,5,2.25,'Only prior observations + issued inputs',size=17,bold=True);label(a,5,1.2,'Later measurements cannot inform an earlier prediction',size=15,color=MUTED);save(f,'forecast-01-clock')
# 02
f,a=base('The marginal cost staircase','Fictional unconstrained bids equal variable cost • lossless')
for lo,hi,c,col in [(0,150,30,BLUE),(150,300,45,GREEN),(300,400,65,ORANGE)]:
    a.hlines(c,lo,hi,lw=5,color=col)
a.vlines([150,300],[30,45],[45,65],color=MUTED,ls='--');a.scatter([180,340],[45,65],s=100,color=INK,zorder=5);a.annotate('180 MW → $45',(180,45),xytext=(160,25),arrowprops={'arrowstyle':'->'},fontsize=13);a.annotate('340 MW → $65',(340,65),xytext=(247,74),arrowprops={'arrowstyle':'->'},fontsize=13);a.set_xlim(0,410);a.set_ylim(0,83);style(a,'Demand (MW)','Marginal $/MWh');save(f,'forecast-02-stack')
f,a=base('A price calculated from scenarios','40%, 40%, 20% probabilities • hypothetical')
p=np.arange(3);bars(a,p,[45,65,65],[BLUE,ORANGE,ORANGE]);a.axhline(57,color=GREEN,ls='--',lw=2,label='Weighted mean = $57');a.axhline(65,color=MUTED,ls=':',lw=2,label='Price at mean load = $65');a.set_xticks(p,['280 MW\n40%','310 MW\n40%','340 MW\n20%']);a.set_ylim(0,85);style(a,None,'Price ($/MWh)');a.legend(fontsize=12,loc='upper left');values(a,p,[45,65,65]);save(f,'forecast-02-scenarios')
# 03
temp=np.linspace(40,90,101)
f,a=base('Weather indicators','65°F base • daily mean temperature')
a.plot(temp,np.maximum(65-temp,0),color=BLUE,lw=3,label='Heating degree days');a.plot(temp,np.maximum(temp-65,0),color=ORANGE,lw=3,label='Cooling degree days');a.axvline(65,ls=':',color=MUTED);style(a,'Daily mean (°F)','Degree-days');a.legend(fontsize=13);save(f,'forecast-03-degree')
f,a=base('From weather to modeled load','Toy model: 280 + 3 × HDD + 3.5 × CDD')
a.plot(temp,280+3*np.maximum(65-temp,0)+3.5*np.maximum(temp-65,0),lw=3,color=GREEN);a.scatter([50,65,80],[325,280,332.5],color=INK,s=60);values(a,[50,65,80],[325,280,332.5],'{:.1f}');style(a,'Issued daily mean (°F)','Average load (MW)');save(f,'forecast-03-load')
# 04
def power(v):
    v=np.asarray(v);return np.where((v<3)|(v>=25),0,np.minimum(100,100*(v**3-27)/(1728-27)))
v=np.linspace(0,29,581)
f,a=base('A wind speed is not a power output','Invented curve • not a turbine specification')
a.plot(v,power(v),color=GREEN,lw=3);a.set_xticks([0,3,8,12,18,25,29]);a.set_ylim(0,120);style(a,'Wind speed (m/s)','Power (MW)');a.annotate('Rated cap',(12,100),xytext=(10,111),fontsize=13);a.annotate('Cut-out',(25,0),xytext=(22,26),arrowprops={'arrowstyle':'->'},fontsize=13);save(f,'forecast-04-curve')
f,a=base('Three wind-speed outcomes','Equal probabilities • fictional curve')
w=np.array([7.2,8.,8.8]);pw=power(w);p=np.arange(3);bars(a,p,pw,[BLUE,GREEN,ORANGE]);values(a,p,pw,'{:.1f}');a.axhline(pw.mean(),color=MUTED,ls='--',lw=2,label=f'Mean = {pw.mean():.1f} MW');a.legend(fontsize=13);a.set_xticks(p,[f'{z:.1f} m/s' for z in w]);style(a,None,'Output (MW)');a.set_ylim(0,49);save(f,'forecast-04-uncert')
# 05
x=np.arange(1,22);trend=260+1.8*x;week=trend-np.where((x-1)%7>=5,22,0)
f,a=base('Patterns can coexist','Synthetic sequence • rising trend and weekend reduction')
a.plot(x,trend,ls='--',color=MUTED,label='Underlying trend');points(a,x,week,GREEN,label='Observed pattern');a.set_xticks([1,7,14,21]);style(a,'Day','Average load (MW)');a.legend(fontsize=13);save(f,'forecast-05-pattern')
f,a=base('The fourteen-day teaching dataset','Initial train days 1–8 • test days 9–14')
points(a,day,y,BLUE);a.axvspan(8.5,14.3,color=ORANGE,alpha=.12);a.axvline(8.5,ls='--',color=ORANGE);a.set_xticks(day);style(a,'Target day','16–20 average (MW)');save(f,'forecast-05-series')
# 06
f,a=base('Fit the weather model','First eight fictional days only • hold out day 9')
tt=np.linspace(53,87,120);a.plot(tt,b[0]+b[1]*np.maximum(65-tt,0)+b[2]*np.maximum(tt-65,0),lw=3,color=GREEN,label='Fitted line');a.scatter(t[:8],y[:8],s=80,color=BLUE,label='Train');a.scatter([t[8]],[X[8]@b],marker='D',s=80,color=ORANGE,label='Day 9 forecast');style(a,'Issued mean (°F)','Load (MW)');a.legend(fontsize=12);save(f,'forecast-06-regression')
f,a=base('Training residuals','Actual minus fitted • days 1–8')
res=y[:8]-fit;bars(a,day[:8],res,[BLUE if v>=0 else ORANGE for v in res]);a.axhline(0,color=INK,lw=1);style(a,'Training day','Residual (MW)');a.set_xticks(day[:8]);save(f,'forecast-06-residual')
# 07
sd=np.sqrt([585,369,153]);xx=np.linspace(-80,80,321)
f,a=base('Dependence changes net-load risk','Illustrative normal errors • same marginal variances')
for s,c,r in zip(sd,[ORANGE,BLUE,GREEN],[-.6,0,.6]):
    a.plot(xx,np.exp(-xx**2/(2*s*s))/(s*np.sqrt(2*np.pi)),lw=3,color=c,label=f'r = {r:+.1f} • SD {s:.1f}')
style(a,'Net-load error (MW)','Density (1/MW)');a.legend(fontsize=12);save(f,'forecast-07-distributions')
f,a=base('Central 90% model intervals','Baseline 200 MW • analytic normal approximation')
p=np.arange(3);a.errorbar([200]*3,p,xerr=1.645*sd,fmt='o',color=BLUE,capsize=8,lw=3);a.set_yticks(p,['r = −0.6','r = 0','r = +0.6']);a.set_xlim(150,250);style(a,'Net load (MW)',None);save(f,'forecast-07-intervals')
# 08
f,a=base('Rolling forecast origins','Train only on days before each target')
for j in range(6):
    a.barh(j,8+j,left=.5,color=BLUE,height=.55)
    a.barh(j,1,left=8.5+j,color=ORANGE,height=.55)
a.set_yticks(np.arange(6),[f'Target {i}' for i in range(9,15)]);a.invert_yaxis();a.set_xticks(np.arange(1,15));style(a,'Day',None);a.grid(False);save(f,'forecast-08-origins')
f,a=base('Test forecasts, not fitted values','Six later target days • same information deadline')
points(a,day[8:],act,INK,label='Actual');points(a,day[8:],prev,ORANGE,ls='--',label='Persistence');points(a,day[8:],fore,GREEN,ls=':',label='Weather model');style(a,'Target day','Average MW');a.set_xticks(day[8:]);a.legend(fontsize=12);save(f,'forecast-08-errors')
# 09
f,a=diag('Extreme weather affects both sides','Conceptual mechanism • based on historical findings')
box(a,3.5,4.7,3,1,'Severe cold',BLUE,size=18);box(a,.35,2.7,4.0,1,'Customer needs rise',ORANGE,size=17);box(a,5.65,2.7,4.0,1,'Available supply falls',ORANGE,size=17);arrow(a,(4.3,4.7),(2.5,3.75));arrow(a,(5.7,4.7),(7.5,3.75));box(a,2.4,.55,5.2,1.1,'Reliability and public\nservice consequences',GREEN,size=17);arrow(a,(2.5,2.7),(4.0,1.65));arrow(a,(7.5,2.7),(6.0,1.65));save(f,'forecast-09-causal')
f,a=base('Needs may exceed available supply','Hypothetical grid • not Texas data')
p=np.arange(2);bars(a,p-.18,[200,280],BLUE,width=.36,label='Needs');bars(a,p+.18,[260,230],ORANGE,width=.36,label='Available supply');a.set_xticks(p,['Ordinary','Severe weather']);style(a,None,'Average MW');a.legend(fontsize=12);a.set_ylim(0,340);values(a,p-.18,[200,280]);values(a,p+.18,[260,230]);save(f,'forecast-09-balance')
# Capstone: use original preserved data.
r=np.genfromtxt(HERE.parent/'power-desk'/'hourly.csv',delimiter=',',names=True)
h=r['hour_ending'].astype(int);q=r['scheduled_mwh'];m=r['metered_mwh'];da=r['da_node'];rt=r['rt_node'];dh=r['da_hub'];rh=r['rt_hub']
err=m-q;dollars=q*da+err*rt;timing=err*(rt-da);loc=q*(da-dh)+err*(rt-rh);flat=100*da+(m-100)*rt
f,a=base('The signed delivery position','Metered minus scheduled • six one-hour intervals')
bars(a,h,err,[ORANGE if z>0 else BLUE for z in err]);a.axhline(0,color=INK);style(a,'Hour ending','Deviation (MWh)');a.set_xticks(h);save(f,'desk-01-position')
f,a=base('Two settlements per hour','Scheduled energy at local DA; signed deviation at RT')
bars(a,h,q*da,BLUE,label='Day-ahead');bars(a,h,err*rt,ORANGE,bottom=np.where(err>=0,q*da,0),label='Deviation');a.axhline(0,color=INK);a.set_xticks(h);style(a,'Hour ending','Dollars');a.legend(fontsize=13);save(f,'desk-02-cash')
f,a=base('The timing effect is a product','Deviation × (real-time minus day-ahead price)')
a.axhline(0,color=MUTED);a.axvline(0,color=MUTED);a.scatter(err,rt-da,s=95,c=ORANGE)
for i,x,z in zip(h,err,rt-da):
    a.annotate(f'HE{i}',(x,z),xytext=(5,5),textcoords='offset points',fontsize=12)
style(a,'Deviation (MWh)','Price spread ($/MWh)');save(f,'desk-03-product')
f,a=base('Original and flat schedules','Same 600 MWh advance purchase • different shape')
points(a,h,m,INK,label='Metered');points(a,h,q,GREEN,label='Original');a.axhline(100,ls='--',color=ORANGE,label='Flat');a.set_xticks(h);style(a,'Hour ending','MWh');a.legend(fontsize=12);save(f,'desk-04-shape')
f,a=base('Timing cost differs by hour','Actual schedule vs flat 100 MWh • fictional prices')
p=np.arange(6);bars(a,p-.18,timing,BLUE,width=.36,label='Original');bars(a,p+.18,(m-100)*(rt-da),ORANGE,width=.36,label='Flat');style(a,'Hour ending','Dollars vs perfect local');a.set_xticks(p,h);a.axhline(0,color=INK);a.legend(fontsize=13);save(f,'desk-04-cost')
f,a=base('Local versus hub price spread','Same locations and hours in two settlement markets')
points(a,h,da-dh,BLUE,label='Day-ahead spread');points(a,h,rt-rh,ORANGE,label='Real-time spread');style(a,'Hour ending','$/MWh');a.set_xticks(h);a.legend(fontsize=13);save(f,'desk-05-spread')
f,a=base('A flat right and a shaped right','100 MW each hour or matching the schedule')
p=np.arange(6);bars(a,p-.18,q*(da-dh),BLUE,width=.36,label='Shaped');bars(a,p+.18,100*(da-dh),ORANGE,width=.36,label='Flat');style(a,'Hour ending','Illustrative receipt ($)');a.set_xticks(p,h);a.legend(fontsize=12);save(f,'desk-06-right')
f,a=base('The residual of a flat right','Shaped receipt minus flat receipt • totals $410')
z=(q-100)*(da-dh);bars(a,h,z,[ORANGE if v>0 else BLUE for v in z]);a.axhline(0,color=INK);a.set_xticks(h);values(a,h,z);style(a,'Hour ending','Dollars');a.set_ylim(-100,440);save(f,'desk-06-mismatch')
f,a=diag('Reconcile an interval','Fictional HE18 • signed units and same price location')
box(a,.3,3.9,4.1,1,'115 MWh × $55\n= $6,325',BLUE,size=16);box(a,5.6,3.9,4.1,1,'15 MWh × $160\n= $2,400',ORANGE,size=16);box(a,3.0,1.4,4.0,1.2,'Sum = $8,725',GREEN,size=19);arrow(a,(2.4,3.9),(4.3,2.6));arrow(a,(7.6,3.9),(5.7,2.6));save(f,'desk-07-ledger')
f,a=diag('Tests are not all the same','Validate the case, then compare against independent evidence')
for j,(txt,c) in enumerate([('Inputs: units, interval, location',BLUE),('Ledger: row identities and totals',GREEN),('External: known invoice or tariff',ORANGE)]):
    box(a,1.0,4.6-j*1.8,8,1.0,txt,c,size=17)
    if j<2:arrow(a,(5,4.6-j*1.8),(5,3.8-j*1.8))
save(f,'desk-07-validation')
f,a=base('Reconcile the invoice','DA cost + extra energy at DA + timing effect')
z=[28800,908,2250];bottom=np.r_[0,np.cumsum(z)[:-1]];bars(a,np.arange(3),z,[BLUE,ORANGE,GREEN],bottom=bottom);bars(a,[3],[sum(z)],INK);a.set_xticks(np.arange(4),['Scheduled','Extra\nenergy','Timing','Total']);style(a,None,'Dollars');a.set_ylim(0,35000);save(f,'desk-08-invoice')
f,a=base('Two valid paths, one difference','From perfect hub $24,870 to actual local $31,958')
bars(a,[0,1],[1071,2250],[BLUE,GREEN],width=.5);bars(a,[0,1],[6017,4838],[ORANGE,ORANGE],bottom=[1071,2250],width=.5);a.set_xticks([0,1],['Hub timing\n+ actual location','Perfect location\n+ local timing']);style(a,None,'Difference ($)');a.set_ylim(0,8200)
# Second path: label order in x axis; bottom green is local timing, upper orange perfect location.
for x,c,hv in [(0,1071,6017),(1,2250,4838)]:a.text(x,c/2,f'{c:,}',ha='center',va='center',color='white',fontsize=15);a.text(x,c+hv/2,f'{hv:,}',ha='center',va='center',color='white',fontsize=15)
save(f,'desk-08-bridges')
# Simulation sanity check; seeded analytic comparison.
rng=np.random.default_rng(1977);z,w=rng.normal(size=(2,100000))
for rr,ss in zip([-.6,0,.6],sd):
    sim=12*z-15*(rr*z+np.sqrt(1-rr*rr)*w)
    assert np.isclose(np.std(sim),ss,rtol=.02)
print('Rendered 30 Wave 3 forecasting/capstone figures; simulation checks passed')
