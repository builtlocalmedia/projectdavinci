"""Original PDV teaching graphics — no third-party images. Python 3 + matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['text.parse_math']=False
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Ellipse, Rectangle
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#102638'; FG='#f0f6f9'; SUB='#b0c6d4'; GRID='#355063'; C=['#29ceb2','#6db9f5','#ffbc64','#c795e6']
def page(title,sub,foot):
    fig,ax=plt.subplots(figsize=(14.4,8.4),dpi=100,facecolor=BG)
    ax.set_facecolor(BG)
    fig.subplots_adjust(left=.12,bottom=.20,right=.94,top=.74)
    fig.text(.06,.92,title,fontsize=25,weight='bold',color=FG)
    fig.text(.06,.85,sub,fontsize=14,color=SUB)
    fig.text(.06,.055,foot,fontsize=11,color=SUB)
    return fig,ax
def save(fig,stem):
    fig.savefig(OUT/f'p6-found-{stem}.png',dpi=100,facecolor=BG)
    plt.close(fig)
def chart(ax,y,max_y):
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.grid(axis='y',color=GRID,alpha=.65); ax.set_axisbelow(True)
    ax.tick_params(colors=FG,length=0,pad=7,labelsize=14)
    ax.set_ylabel(y,color=SUB,fontsize=14)
    ax.set_ylim(0,max_y)
def blank(ax):
    ax.set_position([.06,.18,.88,.59]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
def box(ax,x,y,w,h,label,color,fs=16):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.012,rounding_size=.018',facecolor='#173b50',edgecolor=color,linewidth=2,zorder=3))
    ax.text(x,y,label,ha='center',va='center',color=FG,fontsize=fs,linespacing=1.35,zorder=4)
def arrow(ax,x1,y1,x2,y2,color=SUB):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color=color,linewidth=2),zorder=1)
def grain():
    f,a=page('Freight changes the farm margin','Same $180 sale price and $130 growing cost.','PDV original • illustrative, not observed data; excludes fixed and other costs.')
    chart(a,'Dollars per ton',220)
    x=np.arange(2)
    a.bar(x,[130,130],width=.50,color=C[1],label='Growing cost')
    a.bar(x,[15,40],bottom=[130,130],width=.50,color=C[2],label='Freight')
    a.bar(x,[35,10],bottom=[145,170],width=.50,color=C[0],label='Remaining margin')
    for i,vals in enumerate(([130,15,35],[130,40,10])):
        bottom=0
        for j,val in enumerate(vals):
            a.text(i,bottom+val/2,str(val),ha='center',va='center',fontsize=14,weight='bold',color=BG)
            bottom+=val
    a.set_xticks(x,['$15 freight','$40 freight'])
    a.legend(loc='upper center',bbox_to_anchor=(.5,1.14),frameon=False,ncol=3,labelcolor=FG,fontsize=13)
    save(f,'grain-margin')
    f,a=page('From natural resources to national capacity','Geography permits opportunities. Institutions and investment determine what is realized.','PDV original conceptual diagram • outcomes conditional, not guaranteed.')
    blank(a)
    for x,y,label,col in [(.12,.64,'Land and\nresources',C[1]),(.37,.64,'Transport, energy\nand institutions',C[2]),(.62,.64,'Usable output\nand sales',C[0]),(.87,.64,'Earnings',C[0]),(.72,.20,'Business\nreinvestment',C[1]),(.36,.20,'Public\nrevenue',C[3])]:
        box(a,x,y,.20 if x in (.37,.62) else .18,.25,label,col)
    arrow(a,.225,.64,.255,.64);arrow(a,.485,.64,.505,.64);arrow(a,.735,.64,.765,.64)
    arrow(a,.87,.50,.72,.34);arrow(a,.81,.50,.36,.34)
    a.text(.10,.20,'Productive uses of\nrevenue depend on\npublic institutions.',ha='center',va='center',fontsize=14,color=SUB)
    save(f,'power-chain')
def river():
    f,a=page('A branching inland waterway network','Commercial geography of the Mississippi basin, not a navigation chart.','PDV original conceptual schematic • connections simplified, not to scale.')
    blank(a)
    # Approximate branching topology, not coordinates; horizontal orientation symbolic.
    ax=a
    box(ax,.14,.80,.22,.19,'Missouri River\nbasin',C[1])
    box(ax,.86,.80,.22,.19,'Ohio River\nbasin',C[1])
    box(ax,.50,.80,.22,.19,'Upper Mississippi\nbasin',C[1])
    box(ax,.50,.48,.24,.22,'Lower Mississippi\ncommercial corridor',C[0])
    box(ax,.50,.12,.25,.18,'Gulf of Mexico\nand ocean shipping',C[2])
    arrow(ax,.22,.695,.40,.60);arrow(ax,.50,.69,.50,.60);arrow(ax,.78,.695,.60,.60);arrow(ax,.50,.36,.50,.22)
    ax.text(.19,.13,'Inland farms and\nindustries connect\nthrough tributaries.',color=SUB,ha='center',va='center',fontsize=15)
    ax.text(.81,.13,'Inland cargo transfers\nto ocean services.',color=SUB,ha='center',va='center',fontsize=15)
    save(f,'river-network')
    f,a=page('Low water and a volatile freight market','St. Louis barge spot rate, three reporting weeks in October 2022.','Source: USDA Grain Transportation Reports, 20 and 27 October 2022; weekly highlights.')
    chart(a,'U.S. dollars per ton',135)
    vals=[105.85,72.58,88.46]
    a.bar(np.arange(3),vals,width=.58,color=[C[1],C[0],C[2]])
    a.set_xticks(np.arange(3),['Oct 11','Oct 18','Oct 25'])
    for i,v in enumerate(vals): a.text(i,v+4,f'{v:.2f}',ha='center',fontsize=16,weight='bold',color=FG)
    save(f,'barge-rates')


def russia():
    f,a=page('The effect of a localized crop loss','Both hypothetical economies initially produce 100 units a month.','PDV original agricultural illustration • not a forecast or military scenario.')
    chart(a,'Monthly production (units)',125)
    x=np.arange(4)
    a.bar(x,[80,40,50,25],width=.55,color=C[1],label='First region')
    a.bar(x,[20,20,50,50],bottom=[80,40,50,25],width=.55,color=C[0],label='Second region')
    for i,(v,w) in enumerate(zip([80,40,50,25],[20,20,50,50])):
        a.text(i,v/2,str(v),ha='center',va='center',color=BG,weight='bold',fontsize=17)
        a.text(i,v+w/2,str(w),ha='center',va='center',color=BG,weight='bold',fontsize=17)
        a.text(i,v+w+3,str(v+w),ha='center',va='bottom',color=FG,fontsize=16,weight='bold')
    a.set_xticks(x,['A: before','A: after','B: before','B: after'])
    a.legend(loc='upper center',bbox_to_anchor=(.5,1.12),frameon=False,ncol=2,labelcolor=FG,fontsize=13)
    save(f,'dispersion')
    f,a=page('Russia’s spatial economic disparities','Different forces shape settlement patterns and costs.','PDV original conceptual synthesis • World Bank Knowledge Exchange Program 2021–2024, Box 2.')
    blank(a)
    for i,(top,bottom) in enumerate([('Soviet-era industrial\nsettlement patterns','Historical investment\nand cost of adjustment'),('Climate and\nlong distances','Cost of connectivity\nand service provision'),('Uneven resource\nendowments','Regional specialization\nand revenue differences')]):
        xx=.17+.33*i
        box(a,xx,.75,.28,.21,top,C[i],15)
        box(a,xx,.34,.28,.23,bottom,C[i],15)
        arrow(a,xx,.63,xx,.47)
    a.text(.50,.08,'Implications differ across regions and depend on institutions, prices and investment.',ha='center',fontsize=15,color=SUB)
    save(f,'russia-spatial')
def china():
    f,a=page('China’s crude oil import modes, 2024','Approximately 11.1 million barrels per day in total imports.','Source: U.S. EIA, China Country Analysis Brief, May 2025, p. 13. Shares approximate.')
    a.set_position([.09,.30,.82,.35]); a.set_xlim(0,100); a.set_ylim(-.8,.8); a.axis('off')
    a.barh([0],[92],height=.54,color=C[0])
    a.barh([0],[8],left=[92],height=.54,color=C[2])
    a.text(46,0,'92%  Seaborne',ha='center',va='center',color=BG,fontsize=23,weight='bold')
    a.text(96,0,'8%',ha='center',va='center',color=BG,fontsize=17,weight='bold')
    a.text(96,-.40,'Pipeline',ha='right',va='top',color=FG,fontsize=16)
    a.text(0,-.40,'The denominator is imported crude oil, not total oil consumption.',ha='left',va='top',color=SUB,fontsize=16)
    save(f,'china-mode')
    f,a=page('Energy adjustment operates at different timescales','Stocks buy time; contracts and larger investment respond over longer horizons.','PDV original conceptual model • timescale categories only; actual durations vary.')
    blank(a)
    data=[('Short term','Stocks\nheld for use','Finite quantity'),('Medium term','Commercial\nreallocation','Market availability'),('Long term','Infrastructure, efficiency\nand energy substitution','Capital and technology')]
    for i,(label,mid,low) in enumerate(data):
        xx=.17+.33*i
        a.text(xx,.88,label,ha='center',va='center',color=FG,fontsize=18,weight='bold')
        box(a,xx,.56,.28,.32,mid,C[i],15)
        a.text(xx,.25,low,ha='center',va='center',color=SUB,fontsize=15)
        if i<2:arrow(a,xx+.155,.56,xx+.175,.56)
    save(f,'china-horizons')


def theory():
    f,a=page('Three geopolitical lenses','Distinct intellectual models, not a map of borders or areas of control.','PDV original diagram • broad concepts; shapes are symbolic, not geographical.')
    blank(a)
    xx=[.17,.50,.83]
    a.add_patch(Ellipse((xx[0],.64),.29,.32,facecolor='#22546d',edgecolor=C[1],lw=2))
    for dx,dy in [(-.06,.00),(.06,.07),(.065,-.07)]:
        a.plot([xx[0]+dx-.02,xx[0]+dx+.02],[.64+dy,.64+dy],color=C[0],lw=4,solid_capstyle='round')
    a.plot([.125,.215],[.64,.71],color=FG,ls='--');a.plot([.125,.215],[.64,.57],color=FG,ls='--')
    a.add_patch(Ellipse((xx[1],.64),.29,.32,facecolor='#34594c',edgecolor=C[0],lw=2))
    for dx,dy in [(-.065,0),(.065,.07),(.065,-.07)]:
        a.plot(xx[1]+dx,.64+dy,'o',color=C[2],ms=7)
    a.plot([.435,.565,.565,.435],[.64,.71,.57,.64],color=FG,lw=1.8)
    a.add_patch(Ellipse((xx[2],.64),.29,.32,facecolor='#22546d',edgecolor=C[1],lw=2))
    a.add_patch(Ellipse((xx[2],.64),.21,.25,facecolor='#34594c',edgecolor=C[2],lw=8))
    for i,(name,desc) in enumerate([('Mahan','Maritime commerce\nand services'),('Mackinder','Connected\ncontinental interiors'),('Spykman','Coastal margins where\nland and sea meet')]):
        a.text(xx[i],.36,name,ha='center',va='center',color=FG,fontsize=19,weight='bold')
        a.text(xx[i],.16,desc,ha='center',va='center',color=SUB,fontsize=17)
    save(f,'three-lenses')
    f,a=page('Institution-building after World War II','Selected milestones in Western European economic integration.','Source: European Union history 1945–1959 and Founding Agreements.')
    blank(a)
    x=[.12,.34,.56,.88]
    a.plot([.09,.91],[.50,.50],color=SUB,lw=2)
    entries=[('1950','Schuman\nproposal'),('1951','Coal and steel\ntreaty signed'),('1952','Treaty enters\ninto force'),('1957','Treaties of\nRome signed')]
    for i,(year,lab) in enumerate(entries):
        ypos=.76 if i%2==0 else .24
        a.plot([x[i],x[i]],[.50,ypos-.13 if i%2==0 else ypos+.075],lw=2,color=C[i])
        a.scatter([x[i]],[.50],color=C[i],s=105,zorder=4,edgecolors=BG,lw=1)
        a.text(x[i],ypos,year,ha='center',va='bottom',fontsize=19,weight='bold',color=FG)
        a.text(x[i],ypos-.015,lab,ha='center',va='top',fontsize=15,color=SUB)
    a.text(.5,.03,'Milestones shown in order; horizontal spacing is not proportional to elapsed time.',ha='center',color=SUB,fontsize=12)
    save(f,'cooperation')
if __name__=='__main__':
    grain();river();russia();china();theory()
