"""Render original Priority 6 connection illustrations; use an optional output directory."""
from pathlib import Path
import argparse
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
parser=argparse.ArgumentParser()
parser.add_argument('--out', type=Path, default=ROOT/'shared-assets')
OUT=parser.parse_args().out
OUT.mkdir(parents=True,exist_ok=True)

BG='#0f1c30'; PANEL='#192e45'; TXT='#e9f2fa'; SUB='#a9bdd0'; TEAL='#45d1c3'; BLUE='#75a7f4'; ORANGE='#f6b66b'; GREY='#58738c'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':15,'text.color':TXT,'axes.labelcolor':TXT,'xtick.color':TXT,'ytick.color':TXT,'axes.facecolor':BG,'figure.facecolor':BG,'axes.edgecolor':GREY,'axes.spines.top':False,'axes.spines.right':False,'grid.color':'#40516a','grid.alpha':.5,'axes.axisbelow':True})
def setup(title,subtitle,footer):
    fig=plt.figure(figsize=(14.4,8.4),dpi=100)
    fig.text(.065,.91,title,fontsize=27,weight='bold')
    fig.text(.066,.85,subtitle,fontsize=17,color=SUB)
    fig.text(.066,.045,footer,fontsize=12,color=SUB)
    return fig
def save(fig,name):
    fig.savefig(OUT/f'p6-conn-{name}.png',dpi=100,facecolor=BG,metadata={'Software':'PDV educational illustrations'})
    plt.close(fig)
def annotate_bar(ax,bars,fmt='{}',offset=.15):
    for b in bars:
        h=b.get_height()
        ax.text(b.get_x()+b.get_width()/2,h+offset,fmt.format(h),ha='center',va='bottom',fontsize=17,weight='bold')
def grouped(fig, labels, series, ylabel, ymax, fmt='{}'):
    ax=fig.add_axes([.13,.22,.80,.54]); xx=np.arange(len(labels)); count=len(series); w=.72/count
    for i,(label,values,col) in enumerate(series):
        bars=ax.bar(xx+(i-(count-1)/2)*w,values,w*.92,label=label,color=col)
        annotate_bar(ax,bars,fmt,ymax*.015)
    ax.set_ylim(0,ymax); ax.set_xticks(xx,labels,fontsize=17); ax.set_ylabel(ylabel,fontsize=16)
    ax.grid(axis='y'); ax.legend(loc='lower center',bbox_to_anchor=(.5,1.015),ncol=len(series),frameon=False,labelcolor=TXT,fontsize=16)
    return ax

# Official Chinese calendar-year births/deaths, not forecasts.
f=setup('Deaths exceeded births in both years','Mainland statistical population · calendar years','Source: China NBS statistical communiqués, 2024 and 2025.')
grouped(f,['2024','2025'],[('Births',[9.54,7.92],TEAL),('Deaths',[10.93,11.31],ORANGE)],'Million people per year',14.5,'{:.2f}')
save(f,'china-flows')

f=setup('The age distribution is shifting','Reported year-end shares · mainland statistical population','Source: China NBS 2024 and 2025 communiqués, Table 1. Shares rounded.')
ax=f.add_axes([.13,.25,.81,.47]); xx=np.arange(2)
data=[('Age 0–15',[17.1,16.4],BLUE),('Age 16–59',[60.9,60.6],TEAL),('Age 60+',[22.0,23.0],ORANGE)]
left=np.zeros(2)
for label,vals,col in data:
    ax.barh(xx,vals,left=left,height=.53,label=label,color=col)
    for i,v in enumerate(vals):
        ax.text(left[i]+v/2,i,f'{v:.1f}%',va='center',ha='center',color=BG,fontsize=18,weight='bold')
    left+=vals
ax.set_yticks(xx,['2024','2025'],fontsize=17); ax.invert_yaxis()
ax.set_xlim(0,100); ax.set_xlabel('Share of population (%)'); ax.legend(loc='upper center',bbox_to_anchor=(.5,-.20),ncol=3,frameon=False,labelcolor=TXT,fontsize=15)
ax.grid(axis='x'); save(f,'china-ages')

f=setup('A 10% crop loss cuts export surplus 60%','Illustrative grain balance · domestic use held at 100 Mt','Mt = million metric tonnes per marketing year. No imports; all other uses held constant.')
ax=f.add_axes([.13,.23,.80,.53]); xx=np.arange(3); home=[100,100,100]; exports=[20,8,16]; total=np.array(home)+exports
ax.bar(xx,home,.58,color=BLUE,label='Domestic use')
ax.bar(xx,exports,.58,bottom=home,color=TEAL,label='Exports')
for i,(h,e,t) in enumerate(zip(home,exports,total)):
    ax.text(i,h/2,str(h),ha='center',va='center',color=BG,weight='bold',fontsize=18)
    ax.text(i,h+e/2,str(e),ha='center',va='center',color=BG,weight='bold',fontsize=17)
    ax.text(i,t+2,f'Total {t}',ha='center',fontsize=15)
ax.annotate('8 Mt from stocks',xy=(2,116),xytext=(2.26,130),ha='center',arrowprops={'arrowstyle':'->','color':SUB},fontsize=14,color=SUB)
ax.set_xticks(xx,['Normal harvest\n120 Mt grown','Smaller harvest\n108 Mt grown','With stock release\n108 Mt grown'],fontsize=15)
ax.set_ylim(0,145); ax.set_ylabel('Mt of available grain'); ax.grid(axis='y'); ax.legend(frameon=False,labelcolor=TXT,loc='lower center',bbox_to_anchor=(.5,1.015),ncol=2)
save(f,'grain-balance')

f=setup('Dependence was uneven before the war','FAO study group: 55 countries experiencing food crises','Source: FAO, July 2022; wheat import sourcing during 2021. Not a measure of total food supply.')
ax=f.add_axes([.13,.35,.80,.28]); ax.barh([0],[36],height=.55,color=TEAL)
ax.barh([0],[19],left=[36],height=.55,color=GREY)
ax.text(18,0,'36 of 55\n65%',ha='center',va='center',color=BG,weight='bold',fontsize=24)
ax.text(45.5,0,'19 of 55\n35%',ha='center',va='center',weight='bold',fontsize=21)
ax.set_xlim(0,55); ax.set_yticks([]); ax.set_xticks([0,10,20,30,40,55]); ax.set_xlabel('')
fig_note = f.text
fig_note(.13,.27,'Over 10% of wheat imports from Russia + Ukraine',color=TEAL,fontsize=17)
fig_note(.13,.21,'Other countries in the 55-country study group',color=SUB,fontsize=17)
save(f,'grain-exposure')

# Demography: historical estimates and projected value are distinctly colored.
f=setup('A growing population, not a certainty','Africa · historical estimates and a 2024-revision projection','Source: UN regional assessment using World Population Prospects 2024. 2024 and 2050 values rounded.')
ax=f.add_axes([.13,.22,.80,.54]); labels=['1950\nEstimate','2024\nEstimate','2050\nProjection']
bars=ax.bar(range(3),[.2275,1.5,2.5],.57,color=[TEAL,TEAL,ORANGE])
bars[2].set_hatch('//'); bars[2].set_edgecolor(BG)
for i,(v,label) in enumerate(zip([.2275,1.5,2.5],['0.2275','≈1.5','≈2.5'])):
    ax.text(i,v+.055,label,ha='center',fontsize=21,weight='bold')
ax.set_ylim(0,3); ax.set_xticks(range(3),labels,fontsize=17); ax.set_ylabel('Population (billion people)'); ax.grid(axis='y')
save(f,'africa-growth')

f=setup('Fewer births per woman, more births overall','Illustrative population momentum · one specified age group','Hypothetical numbers, not country statistics. Births = women × annual rate / 1,000.')
a=f.add_axes([.07,.15,.86,.62]); a.set_xlim(0,1); a.set_ylim(0,1); a.axis('off')
cols=[.15,.50,.85]; xs=[.15,.50,.85]
for x,h in zip(xs,['Women in group','Births per 1,000\nwomen per year','Births in group\nper year']):
    a.text(x,.85,h,ha='center',va='center',weight='bold',color=SUB,fontsize=17)
for y,values,colors in [(.62,['1.0 million','100','100,000'],[BLUE,ORANGE,TEAL]),(.23,['1.4 million','80','112,000'],[BLUE,ORANGE,TEAL])]:
    for x,v,col in zip(xs,values,colors):
        a.add_patch(FancyBboxPatch((x-.105,y-.12),.21,.24,boxstyle='round,pad=.015',facecolor=PANEL,edgecolor=col,lw=2))
        a.text(x,y,v,ha='center',va='center',fontsize=24,weight='bold',color=col)
    a.text(.325,y,'×',ha='center',va='center',fontsize=28,color=SUB); a.text(.675,y,'÷ 1,000 =',ha='center',va='center',fontsize=15,color=SUB)
a.text(.15,.425,'+40%',fontsize=16,color=BLUE,ha='center'); a.text(.50,.425,'−20%',fontsize=16,color=ORANGE,ha='center'); a.text(.85,.425,'+12%',fontsize=16,color=TEAL,ha='center')
save(f,'africa-cohort')

def card(ax,x,y,w,h,title,body,color,title_size=19,body_size=17):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.013,rounding_size=.018',facecolor=PANEL,edgecolor=color,lw=2))
    ax.text(x+w/2,y+h-.062,title,ha='center',va='top',weight='bold',fontsize=title_size,color=color)
    ax.text(x+w/2,y+h/2-.045,body,ha='center',va='center',fontsize=body_size,linespacing=1.3)
def axes_free(f,rect=[.075,.16,.85,.62]):
    ax=f.add_axes(rect); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off'); return ax

# Treaty mechanisms, not operational decision instructions.
f=setup('Article 4 and Article 5 are different commitments','Two complementary mechanisms in the 1949 North Atlantic Treaty','Source: Treaty Articles 4, 5, 6 and 11; NATO collective defence and consultation topic pages.')
ax=axes_free(f)
card(ax,.02,.45,.44,.49,'ARTICLE 4 · Consultation','A member considers its\nsecurity threatened.\n\nMembers consult; collective\ndecisions may follow.',BLUE)
card(ax,.54,.45,.44,.49,'ARTICLE 5 · Assistance','Armed attack within\nthe treaty’s scope.\n\nEach member owes assistance\nand chooses its own action.',TEAL)
ax.text(.5,.22,'Sovereign governments retain national decision-making',ha='center',fontsize=20,weight='bold',color=ORANGE)
ax.text(.5,.10,'Neither mechanism automatically prescribes identical military actions.',ha='center',fontsize=16,color=SUB)
save(f,'nato-articles')

f=setup('The same treaty, different historical contexts','Selected milestones · spacing not to scale','Sources: NATO official North Atlantic Treaty, Article 5 and Article 4 topic pages.')
ax=axes_free(f)
ax.plot([.16,.84],[.54,.54],color=GREY,lw=3)
for x,year,title,body,col in [
    (.16,'1949','Alliance founded','12 governments sign\nthe North Atlantic Treaty',BLUE),
    (.50,'2001','Article 5','First invocation after the\nSeptember 11 attacks',TEAL),
    (.84,'2022','Article 4','Members request consultations\nafter invasion of Ukraine',ORANGE)]:
    ax.scatter([x],[.54],s=260,color=col,zorder=3)
    ax.text(x,.72,year,ha='center',fontsize=32,weight='bold',color=col)
    ax.text(x,.37,title,ha='center',weight='bold',fontsize=20)
    ax.text(x,.20,body,ha='center',va='center',fontsize=16,color=SUB)
save(f,'nato-timeline')

# Institutional layers. This intentionally contains no base locations or military capabilities.
f=setup('An overseas presence rests on agreements','Institutional layers may be negotiated in separate or combined instruments','Source: CRS, U.S. Overseas Basing, R48123 (July 2024). Conceptual summary, not a legal template.')
ax=axes_free(f,[.13,.13,.74,.64])
for y,title,body,col in [
    (.765,'Security relationship','Broad shared commitments and political objectives',BLUE),
    (.515,'Access arrangement','Authorized use under negotiated terms',TEAL),
    (.265,'Status and jurisdiction','Legal treatment and responsibilities of personnel',ORANGE),
    (.015,'Funding and public accountability','Costs, authorization, oversight and community interests',SUB)]:
    ax.add_patch(FancyBboxPatch((.03,y),.94,.20,boxstyle='round,pad=.012',facecolor=PANEL,edgecolor=col,lw=2))
    ax.text(.06,y+.137,title,fontsize=19,weight='bold',color=col,va='center')
    ax.text(.06,y+.056,body,fontsize=16,va='center')
save(f,'base-agreements')

f=setup('Historical burden sharing: two allies','Calendar years 2016–2019 · US dollars, billions','Source: GAO-21-270 (2021). Separate accounting categories; do not subtract to compute net cost.')
grouped(f,['Japan','South Korea'],[('US DOD obligations',[20.9,13.4],BLUE),('Host direct support',[12.6,5.8],TEAL)],'Billion US dollars',26,'{:.1f}')
save(f,'base-funding')
