"""Original PDV explanatory diagrams for the foreign-policy / diplomacy / alliance courses."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
W=960
BG='#f3f6fa'; INK='#17283a'; SOFT='#3d5269'; TEAL='#0a736e'; BLUE='#285b97'; GOLD='#96631e'; LIGHT='#ffffff'; BORDER='#cbd9e6'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(n,b=False): return ImageFont.truetype(BOLD if b else REG,n)
def wrap(d,s,font,width):
    lines=[]
    for p in s.split('\n'):
        line=''
        for word in p.split():
            t=(line+' '+word).strip()
            if line and d.textlength(t,font=font)>width: lines.append(line); line=word
            else: line=t
        lines.append(line)
    return lines

def txt(d,xy,s,sz=32,b=False,clr=INK,width=860):
    x,y=xy; font=f(sz,b)
    lines=wrap(d,s,font,width)
    for line in lines:
        assert d.textlength(line,font=font)<=width, (line,width)
        d.text((x,y),line,font=font,fill=clr)
        y+=int(sz*1.24)
    return y

def new(h,title,subtitle):
    im=Image.new('RGB',(W,h),BG); d=ImageDraw.Draw(im)
    y=txt(d,(46,28),title,41,True)
    y=txt(d,(46,y+10),subtitle,28,False,SOFT)
    d.line((46,y+10,W-46,y+10),fill=BORDER,width=3)
    return im,d,y+33

def footer(d,y,h,s):
    d.line((46,y,W-46,y),fill=BORDER,width=3)
    at=txt(d,(46,y+13),s,25,False,SOFT)
    assert at<h-8,(s,at,h)

def arrow(d,x,y1,y2):
    d.line((x,y1,x,y2-11),fill=TEAL,width=5)
    d.polygon([(x,y2),(x-11,y2-18),(x+11,y2-18)],fill=TEAL)

def cardheight(d,a,b,width):
    return 42+len(wrap(d,a,f(34,True),width-62))*42+len(wrap(d,b,f(30),width-62))*37+20

def flow(name,title,subtitle,items,foot):
    temp=Image.new('RGB',(W,1)); dd=ImageDraw.Draw(temp)
    base=28+len(wrap(dd,title,f(41,True),868))*50+10+len(wrap(dd,subtitle,f(28),868))*34+33
    n=sum(cardheight(dd,a,b,868) for a,b in items)+(len(items)-1)*45
    h=base+n+85+len(wrap(dd,foot,f(25),868))*31
    im,d,y=new(h,title,subtitle)
    for i,(a,b) in enumerate(items):
        hh=cardheight(d,a,b,868); d.rounded_rectangle((46,y,914,y+hh),radius=16,fill=LIGHT,outline=BORDER,width=2)
        d.rounded_rectangle((46,y,57,y+hh),radius=5,fill=(TEAL,BLUE,GOLD)[i%3])
        yy=txt(d,(76,y+12),a,34,True,width=806)
        end=txt(d,(76,yy+4),b,30,False,SOFT,width=806)
        assert end<=y+hh
        y+=hh
        if i!=len(items)-1: arrow(d,480,y+3,y+41); y+=45
    footer(d,y+20,h,foot); im.save(OUT/name,optimize=True)

def split(name,title,subtitle,items,foot):
    # vertical band matrix: bold column for evidence/condition, explanation adjacent
    temp=Image.new('RGB',(W,1)); dd=ImageDraw.Draw(temp)
    base=28+len(wrap(dd,title,f(41,True),868))*50+10+len(wrap(dd,subtitle,f(28),868))*34+33
    def ht(a,b): return max(len(wrap(dd,a,f(33,True),265))*40,len(wrap(dd,b,f(30),510))*37)+39
    h=base+sum(ht(a,b)+10 for a,b in items)+76+len(wrap(dd,foot,f(25),868))*31
    im,d,y=new(h,title,subtitle)
    for i,(a,b) in enumerate(items):
        hh=ht(a,b)
        d.rounded_rectangle((46,y,914,y+hh),radius=16,fill=LIGHT,outline=BORDER,width=2)
        d.rounded_rectangle((46,y,350,y+hh),radius=15,fill=['#dcefeb','#e0eaf8','#f3e8d6'][i%3])
        yy=txt(d,(64,y+17),a,33,True,width=265)
        zz=txt(d,(372,y+17),b,30,False,SOFT,width=510)
        assert max(yy,zz)<=y+hh
        y+=hh+10
    footer(d,y+12,h,foot); im.save(OUT/name,optimize=True)

def bargaining():
    im,d,y=new(620,'A bargaining range','Illustrative utility points, not historical data')
    x0=84; x1=878; yy=y+140
    d.line((x0,yy,x1,yy),fill=INK,width=4)
    def x(v): return x0+(x1-x0)*v/100
    for v in [0,45,65,100]:
        xx=x(v); d.line((xx,yy-9,xx,yy+10),fill=INK,width=3)
        txt(d,(xx-23,yy+16),str(v),29,b=True,width=70)
    d.rectangle((x(45),yy-40,x(65),yy-6),fill=TEAL)
    txt(d,(x(45)-22,yy-86),'Overlap',29,True,TEAL,width=220)
    txt(d,(x0,y+10),'B prefers less for A',30,True,BLUE,width=360)
    txt(d,(500,y+10),'A prefers more',30,True,TEAL,width=385)
    txt(d,(56,yy+73),'A accepts 45 or more. B accepts 65 or less. A share = x; B share = 100 - x.',30,False,SOFT,width=850)
    footer(d,505,620,'Both find bargains in the shaded interval at least as good as the outside option.')
    im.save(OUT/'geo-intel-diplomacy-001-range.png',optimize=True)

flow('geo-intel-foreign-policy-001-chain.png','From policy to practice','A decision is not yet an implemented commitment.',[
 ('Authority','Who may legally authorize an agreement?'),
 ('Approval','Which legislature, court or political group can block it?'),
 ('Delivery','Which agency has resources, rules and authority to act?'),
 ('Feedback','Domestic costs and reactions can alter support.')],'Institutional model; the steps can overlap or recur.')
split('geo-intel-foreign-policy-001-versailles.png','The Versailles gap','U.S. Senate votes on consent to ratification',[
 ('1919\n38 yes, 53 no','Treaty fails; 91 votes recorded, 61 yes needed if all present voted.'),
 ('1920\n49 yes, 35 no','Majority supports the revised measure, but 56 yes needed on 84 recorded votes.'),
 ('Consequence','United States never joined the League of Nations.')],'Source: U.S. Senate, Rejected Treaties; count assumes recorded votes equal senators present.')
split('geo-intel-foreign-policy-002-lenses.png','Three explanations','Graham Allison’s 1969 conceptual models',[
 ('National choice','A government selects a policy to serve its objectives.'),
 ('Organization routines','Existing routines and capacity shape feasible outputs.'),
 ('Bureaucratic politics','Officials bargain over conflicting objectives and authority.')],'Models may operate together; a hypothesis is not a verdict.')
flow('geo-intel-foreign-policy-002-implementation.png','Where an announcement can stall','Illustrative cross-border trade policy',[
 ('Political decision','Cabinet announces a new customs arrangement.'),
 ('Ministry instructions','Legal text and operational definitions must be prepared.'),
 ('Implementation','Customs officers need interoperable records, staffing and clear rules.'),
 ('Visible result','Lower delays, unchanged delays or new bottlenecks.')],'An implementation lag does not, by itself, prove political resistance.')
split('geo-intel-foreign-policy-003-priors.png','Same event, different readings','Illustrative government notice about a trade review',[
 ('Prior: cooperation','Review may be routine administrative maintenance.'),
 ('Prior: conflict','Review may signal a move toward a restriction.'),
 ('Better evidence','Actual rules, exemptions, legal authority and follow-through.')],'Prior beliefs filter interpretation; test both readings against evidence.')
split('geo-intel-foreign-policy-003-evidence.png','Evidence is not a mind reader','A graded route from observation to judgment',[
 ('Direct record','Dated speech, vote, or official decision: what was said or done.'),
 ('Inference','A reason deduced from observable patterns.'),
 ('Alternative','Another plausible reason for the same record.'),
 ('Confidence','Strength of supporting evidence; not the chance of an outcome.')],'Use explicit time limits and identify missing information.')
bargaining()
flow('geo-intel-diplomacy-001-obstacles.png','Why overlap may not be enough','A deal may be mutually beneficial in theory yet fail.',[
 ('Information problem','Each side cannot reliably see the other’s minimum acceptable terms.'),
 ('Commitment problem','A side fears its counterpart will reverse the bargain later.'),
 ('Domestic consent','Negotiators need approval from actors outside the room.')],'Obstacles may coexist. A formal signature alone does not resolve them.')
split('geo-intel-diplomacy-002-signals.png','Read the signal, not just the headline','Illustrative diplomatic communication',[
 ('Speech','Direct evidence of the announced position, not intent.'),
 ('Formal proposal','Adds specificity; may still be reversible.'),
 ('Implemented agreement','Observable compliance may strengthen confidence.')],'The context and alternative interpretations matter at every stage.')
flow('geo-intel-diplomacy-002-normalization.png','A staged rapprochement','U.S.–People’s Republic of China, 1971–1979',[
 ('1971','Public table-tennis exchange and high-level diplomatic talks.'),
 ('1972','Shanghai Communiqué: cooperation alongside stated disagreements.'),
 ('1973','Liaison offices expand routine diplomatic contact.'),
 ('1979','Formal diplomatic relations begin.')],'Source: U.S. Department of State Office of the Historian; chronology is not causal proof.')
flow('geo-intel-diplomacy-003-agreement.png','A settlement is a process','Mediation and implementation logic',[
 ('Consent','Parties accept a process and define the mediator’s role.'),
 ('Negotiation','Interests are translated into terms and commitments.'),
 ('Implementation','Institutions, funding and dispute procedures make terms actionable.'),
 ('Review','Evidence of compliance and inclusion tests durability.')],'Based on the UN Guidance for Effective Mediation (2012); simplified.')
split('geo-intel-diplomacy-003-belfast.png','The Belfast Agreement','1998: three linked institutional strands',[
 ('Strand One','Assembly and Executive for governance within Northern Ireland.'),
 ('Strand Two','North–South cooperation between Northern Ireland and Ireland.'),
 ('Strand Three','East–West institutions for relations involving the UK and Ireland.')],'Source: Northern Ireland Office; agreement encompasses additional rights and commitments.')
split('geo-intel-alliances-001-articles.png','NATO treaty: read the articles','Distinct legal and institutional functions',[
 ('Article 3','Members develop individual and collective ability to resist armed attack.'),
 ('Article 4','Consultation about threats to a member’s security or independence.'),
 ('Article 5','Duty to assist after qualifying armed attack; each member chooses necessary action.'),
 ('Article 6','Geographic scope of Article 5 is specified.')],'Source: North Atlantic Treaty (1949); this is a plain-language summary.')
split('geo-intel-alliances-001-compare.png','Two treaty designs','Similar solidarity, different geographic scope',[
 ('NATO, 1949','Multilateral mutual assistance in the covered North Atlantic area.'),
 ('Japan–U.S., 1960','Bilateral commitment concerning attacks in territories administered by Japan.'),
 ('Analytic distinction','Neither text guarantees an identical response in every situation.')],'Sources: NATO treaty Arts. 5–6; Japan–U.S. Security Treaty Art. V.')
split('geo-intel-alliances-002-mechanisms.png','Deterrence and reassurance','Three different questions about a commitment',[
 ('Denial','Does the other party believe its intended gain is unlikely?'),
 ('Punishment','Does the other party expect unacceptable consequences?'),
 ('Reassurance','Does an ally or rival understand the promise and its limits?')],'Conceptual distinctions; actual beliefs can differ from public declarations.')
flow('geo-intel-alliances-002-confidence.png','A qualified analytic judgment','Why capability is not credibility on its own',[
 ('Declared obligation','Text and consistent public commitments establish the claim.'),
 ('Feasible commitments','Institutional authority and resources constrain available actions.'),
 ('Perceived resolve','Other actors form judgments under uncertainty.'),
 ('Outcome','No confrontation may reflect deterrence, absence of intent or other causes.')],'Confidence depends on the quality of evidence at each link.')
split('geo-intel-alliances-003-spiral.png','The security dilemma','Illustrative reciprocal insecurity, not a prediction',[
 ('A seeks security','A strengthens its own defenses.'),
 ('B sees uncertainty','B cannot reliably distinguish defensive motives from hostile ones.'),
 ('B responds','B seeks its own security; A may interpret this as a threat.'),
 ('Feedback','Each reaction can reinforce the other’s original fears.')],'Adapted conceptual explanation of Jervis (1978); aggressive intent remains possible.')
split('geo-intel-alliances-003-helsinki.png','Helsinki’s three dimensions','1975 Final Act; 35 participating states',[
 ('Political & security','Principles and confidence-building among states.'),
 ('Economy & environment','Cooperation across material and technological needs.'),
 ('Human','Human rights, freedoms and exchange.')],'Source: OSCE Helsinki Summit history and Final Act; commitments were political.')
