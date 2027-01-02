"""Original vector-like editorial diagrams rendered to PNG; no external art."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import textwrap
ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'shared-assets'
NAVY='#132A3B'; INK='#182E3C'; MUTED='#49616E'; TEAL='#167269'; BLUE='#215C97'; ORANGE='#A95021'; BG='#F4F6F6'; WHITE='#FFFFFF'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(s,b=False): return ImageFont.truetype(BOLD if b else FONT,s)
def lines(d,t,maxw,fs):
    rows=[]; line=''
    for w in t.split():
        trial=(line+' '+w).strip()
        if line and d.textlength(trial,font=fs)>maxw: rows.append(line);line=w
        else: line=trial
    if line:rows.append(line)
    return rows
def drawtext(d,t,x,y,maxw,fs,color=INK,gap=6):
    for line in lines(d,t,maxw,fs):
        d.text((x,y),line,font=fs,fill=color)
        y+=fs.size+gap
    return y
def panel(name,title,subtitle,items,footer,arrows=False):
    W=860; boxh=146; gap=28 if arrows else 16
    H=166+len(items)*(boxh+gap)+80
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,145),fill=NAVY)
    y=drawtext(d,title,32,19,796,f(36,True),WHITE,3)
    drawtext(d,subtitle,33,y+5,790,f(23), '#D9E9ED',2)
    y=166
    for i,(label,body) in enumerate(items):
        c=[TEAL,BLUE,ORANGE,NAVY][i%4]
        d.rounded_rectangle((30,y,830,y+boxh),radius=16,fill=WHITE,outline='#DCE5E8',width=2)
        d.rounded_rectangle((30,y,42,y+boxh),radius=6,fill=c)
        drawtext(d,label,60,y+15,740,f(30,True),c,1)
        bottom=drawtext(d,body,60,y+61,742,f(26),INK,2)
        assert bottom<=y+boxh+7,(name,label,bottom,y)
        if arrows and i<len(items)-1:
            d.line((430,y+boxh,430,y+boxh+gap-6),fill=MUTED,width=4)
            d.polygon([(420,y+boxh+gap-10),(440,y+boxh+gap-10),(430,y+boxh+gap-2)],fill=MUTED)
        y+=boxh+gap
    drawtext(d,footer,32,y+2,795,f(22),MUTED,3)
    im.save(DIR/f'geo-intel-{name}.png',optimize=True)
def bar():
    im=Image.new('RGB',(860,540),BG);d=ImageDraw.Draw(im)
    d.rectangle((0,0,860,145),fill=NAVY)
    y=drawtext(d,'A changing international system',32,19,795,f(36,True),WHITE,3)
    drawtext(d,'UN membership at two historical milestones',32,y+7,795,f(23),'#D9E9ED')
    for date,value,start in [('1945',51,205),('2011',193,335)]:
        d.text((35,start+15),date,font=f(30,True),fill=INK)
        d.rounded_rectangle((142,start,142+int(650*value/200),start+65),radius=8,fill=TEAL if date=='1945' else BLUE)
        d.text((152+int(650*value/200),start+15),str(value),font=f(30,True),fill=INK)
    d.text((140,435),'0',font=f(23),fill=MUTED);d.text((742,435),'200',font=f(23),fill=MUTED)
    d.line((142,422,792,422),fill=MUTED,width=2)
    drawtext(d,'Source: United Nations, Growth in UN membership. Not a count of all claimed states.',32,478,795,f(22),MUTED,2)
    im.save(DIR/'geo-intel-international-system-membership.png',optimize=True)
def matrix(name):
    im=Image.new('RGB',(860,660),BG);d=ImageDraw.Draw(im)
    d.rectangle((0,0,860,145),fill=NAVY)
    y=drawtext(d,'Why cooperation can fail',32,19,795,f(36,True),WHITE,3)
    drawtext(d,'Illustrative one-round payoffs: A, B (utility units)',32,y+7,795,f(23),'#D9E9ED')
    d.text((410,162),'B chooses',font=f(28,True),fill=INK)
    for x,label in [(237,'Cooperate'),(546,'Defect')]:d.text((x,206),label,font=f(28,True),fill=MUTED)
    for y,label,vals in [(255,'Cooperate',[(3,3),(0,4)]),(400,'Defect',[(4,0),(1,1)])]:
        d.text((35,y+43),label,font=f(23,True),fill=INK)
        for j,(a,b) in enumerate(vals):
            x=225+j*305; c=TEAL if (a,b)==(3,3) else (ORANGE if (a,b)==(1,1) else BLUE)
            d.rounded_rectangle((x,y,x+280,y+126),radius=11,fill=WHITE,outline=c,width=4)
            d.text((x+65,y+40),f'{a},  {b}',font=f(40,True),fill=c)
    drawtext(d,'A chooses the row. Defecting pays more individually; both cooperating pays more jointly.',32,556,795,f(24),MUTED,2)
    im.save(DIR/f'geo-intel-{name}.png',optimize=True)
panel('international-system-statehood','Statehood has multiple dimensions','The Montevideo formulation (1933)',[
('Population','A lasting community, not a minimum headcount.'),('Territory','An identifiable territorial basis, not perfect boundary agreement.'),('Government','Institutions exercising public authority.'),('External relations','Capacity to deal independently with other states.')],'Source: Montevideo Convention, Article 1; criteria need legal and factual interpretation.')
panel('international-system-recognition','Three different institutional acts','Illustrative distinction, not a sequence required for statehood',[
('State recognition','Another state accepts an entity as a state.'),('Government recognition','Another state decides how to treat a governing authority.'),('UN admission','Security Council recommendation and General Assembly decision.')],'Source: UN Charter, Article 4; UN membership guidance.')
panel('international-system-order','The system did not begin in one year','Selected milestones; different processes overlap',[
('1648 • Westphalia','European settlements ended the Thirty Years’ War; sovereignty evolved.'),('1920 • League of Nations','Collective institutions attempted to manage disputes.'),('1945 • United Nations','A global charter joined sovereign equality to special Council powers.'),('1960 • Decolonization','Resolution 1514 asserted peoples’ self-determination.')],'Sources: Osiander (2001); UN Geneva League overview; UN Charter and Resolution 1514.')
bar()
panel('international-system-actors','Who can change an outcome?','Actor map: distinct authorities and resources',[
('State','Legislation, taxation, diplomatic representation.'),('International organization','Authority delegated by members; convening, rules or coordination.'),('Commercial firm','Capital, production, employment and specialized knowledge.'),('Humanitarian organization','Access, expertise, trust and protection mandates.')],'Conceptual diagram; resources differ across particular actors.')
panel('international-system-causal','Tracing a cross-border public problem','Illustrative regulation of a harmful chemical',[
('Research identifies harm','Scientific evidence crosses political borders.'),('States bargain','Governments weigh harm, industrial costs and alternatives.'),('Rules and finance','Treaty commitments and assistance support transition.'),('Domestic change','Firms substitute products; authorities verify progress.')],'Inspired by the Montreal Protocol; simplified mechanism.',True)
panel('ir-theory-realism','Structure versus intentions','Realist mechanism under international anarchy',[
('No superior enforcer','States cannot assume another authority will protect them.'),('Intentions uncertain','Benign assurances may change with leaders or circumstances.'),('Relative capability','A state evaluates capabilities compared with others.'),('Responses','Balance, align, seek autonomy or accept dependence.')],'Conceptual model; not a prediction of every state decision.',True)
panel('ir-theory-security','A security dilemma','Each side interprets the other’s precautions',[
('A fears vulnerability','A increases defensive capability.'),('B cannot verify intent','B interprets A’s new capability as a possible threat.'),('B responds','A sees B’s response as evidence of danger.'),('Feedback','Both can feel less secure despite defensive initial aims.')],'Stylized mechanism. Danger is not always misperception; actual aggression is possible.',True)
panel('ir-theory-preferences','How societies shape policy','Liberal theory of state preferences',[
('Domestic actors','Industries, voters, workers and communities have different stakes.'),('Institutions aggregate','Elections, bureaucracies or other rules weight their influence.'),('State preferences','Government prioritizes some outcomes over alternatives.'),('External bargaining','Other states’ preferences shape feasible agreement.')],'Source: Moravcsik (1997), causal sequence adapted for teaching.',True)
matrix('ir-theory-payoffs')
panel('ir-theory-identity','Interpretation changes incentives','Constructivist logic, stylized example',[
('Observed capability','Partners and rivals may possess similar resources.'),('Meaning','Prior interactions, shared identity and expectations differ.'),('Political judgment','The same material fact becomes a different perceived threat.'),('Repeated interaction','Response reinforces or alters the relationship over time.')],'Conceptual graphic based on constructivist research questions.',True)
panel('ir-theory-europe','One event, three explanations','1950 Schuman Declaration: distinguish evidence types',[
('Realist lens','Security context, distribution of power, external threats.'),('Liberal lens','Industry incentives, preferences and credible joint institutions.'),('Constructivist lens','Changing French–German identities and expectations.')],'No single lens establishes the relative causal contribution by itself.')
panel('international-law-sources','Where obligations come from','Sources referenced in ICJ Statute, Article 38',[
('Treaties','Binding rules agreed by states, within scope of consent.'),('Custom','General practice accepted as legally required or permitted.'),('General principles','Recognized legal principles applied where relevant.'),('Subsidiary materials','Judgments and scholarly work help identify legal rules.')],'Sources are not a simple ladder of legal authority; peremptory norms matter.')
panel('international-law-treaty','A treaty is more than a signature','Illustrative ratification-based treaty',[
('Negotiate and adopt','States reach a text; this alone does not settle consent.'),('Sign and ratify','Follow consent procedures and deposit agreed instruments.'),('Entry into force','Thresholds and dates in treaty determine when it operates.'),('Performance and review','Implement, report, interpret and resolve disputes.')],'Source: Vienna Convention; actual instruments prescribe their own conditions.',True)
panel('international-law-council','How a Council vote works','15 members; 9 affirmative votes normally required',[
('9 yes + 6 abstentions','May pass a substantive vote if no permanent member votes no.'),('14 yes + 1 permanent no','Substantive decision fails through veto.'),('8 yes + 7 abstentions','Insufficient affirmative votes, even with no veto.')],'Source: UN Charter Art. 27 and Council practice. Procedural rules differ.')
panel('international-law-charter','The Charter and use of force','Simplified legal categories, not a case verdict',[
('Article 2(4)','General prohibition of threat or use of force.'),('Chapter VII','Security Council decisions may authorize enforcement.'),('Article 51','Individual or collective self-defense if an armed attack occurs.'),('Case-specific facts','Consent, necessity, proportionality and legal disputes require review.')],'Source: UN Charter, Articles 2, 39–42, 51; not legal advice.')
panel('international-law-courts','Two courts with different subjects','Both located in The Hague',[
('ICJ • states','Decides state-to-state legal disputes when jurisdiction exists; gives advisory opinions.'),('ICC • individuals','Hears specified international crimes subject to Rome Statute criteria.'),('Enforcement','Both depend on cooperation and legal mechanisms; neither rules every dispute.')],'Sources: ICJ Statute and Rome Statute; mandates and procedure differ.')
panel('international-law-delimitation','A dispute moves toward judgment','Romania v. Ukraine, Black Sea',[
('1997 • Agreement','An agreement established conditional ICJ jurisdiction.'),('2004 • Application','Romania instituted the maritime delimitation case.'),('2009 • Judgment','Court fixed a single boundary for specified maritime zones.')],'Source: ICJ case 132. Does not decide later or unrelated territorial disputes.',True)
