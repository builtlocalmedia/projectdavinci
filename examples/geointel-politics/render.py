"""Render original instructional diagrams, no external artwork or data dependencies."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math,textwrap
R=Path(__file__).resolve().parents[2]
W,H=1080,820
BG='#f4f3ee'; INK='#182b3f'; BLUE='#246987'; TEAL='#287b70'; RUST='#a54a36'; GOLD='#b27824'; LINE='#b3bdc5'
def f(size,bold=False): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
def base(title,foot):
 im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
 d.rectangle((0,0,W,12),fill=BLUE)
 yy=32
 for l in textwrap.wrap(title,width=34):
  d.text((50,yy),l,font=f(43,True),fill=INK);yy+=51
 d.line((50,143,1030,143),fill=LINE,width=2)
 for i,l in enumerate(textwrap.wrap(foot,65)):
  d.text((50,735+30*i),l,font=f(24),fill=INK)
 return im,d
def box(d,xy,label,body,color=BLUE):
 x,y,w,h=xy
 d.rounded_rectangle((x,y,x+w,y+h),radius=18,fill='#ffffff',outline=color,width=4)
 d.rounded_rectangle((x,y,x+w,y+57),radius=16,fill=color)
 d.rectangle((x,y+35,x+w,y+57),fill=color)
 d.text((x+17,y+10),label,font=f(30,True),fill='white')
 yy=y+72
 for l in textwrap.wrap(body,max(14,int((w-34)/16))):
  d.text((x+17,yy),l,font=f(29),fill=INK);yy+=35
 assert yy<=y+h+3,(label,yy,y+h)
def arrow(d,a,b,col=INK):
 d.line((*a,*b),fill=col,width=6); theta=math.atan2(b[1]-a[1],b[0]-a[0])
 pts=[b,(b[0]-18*math.cos(theta-.55),b[1]-18*math.sin(theta-.55)),(b[0]-18*math.cos(theta+.55),b[1]-18*math.sin(theta+.55))]
 d.polygon(pts,fill=col)
def save(im,slug): im.save(R/'shared-assets'/('geo-intel-'+slug+'.png'),optimize=True)
def pair(slug,title,foot,a,b,c,d1):
 im,d=base(title,foot)
 for xy,item,col in zip([(50,178,470,245),(560,178,470,245),(50,457,470,245),(560,457,470,245)],[a,b,c,d1],[BLUE,TEAL,RUST,GOLD]): box(d,xy,*item,col)
 save(im,slug)
def chain(slug,title,foot,items,mode='sequence'):
 im,d=base(title,foot)
 for i,(lab,body) in enumerate(items):
  y=165+184*i;box(d,(100,y,880,155),lab,body,[BLUE,TEAL,GOLD][i])
  if i<2 and mode!='parallel':arrow(d,(540,y+157),(540,y+181))
 if mode=='loop':
  d.line((980,609,1015,609,1015,245),fill=INK,width=6);arrow(d,(1015,245),(981,245))
 if mode=='parallel':
  d.line((980,245,1015,245,1015,609,980,609),fill=INK,width=6);d.line((980,427,1015,427),fill=INK,width=6)
 save(im,slug)
# WAR
im,d=base('The bargaining range','Illustrative utility points, not a prediction of military outcomes.')
d.text((80,181),'State A gets x; State B gets 100 − x',font=f(34,True),fill=INK)
x0,x1,y=100,980,400
d.line((x0,y,x1,y),fill=INK,width=6)
for v in [0,40,55,100]:
 x=x0+(x1-x0)*v/100;d.line((x,y-15,x,y+25),fill=INK,width=4);d.text((x-20,y+38),str(v),font=f(30,True),fill=INK)
a=x0+880*.4;b=x0+880*.55
d.rounded_rectangle((a,300,b,380),14,fill=TEAL)
d.text((a+12,318),'40–55',font=f(29,True),fill='white')
d.text((70,490),'A rejects x below 40',font=f(31,True),fill=BLUE);d.text((570,490),'B rejects x above 55',font=f(31,True),fill=RUST)
d.text((70,565),'A war value: 50 − 10 = 40',font=f(29),fill=INK);d.text((570,565),'B war value: 50 − 5 = 45',font=f(29),fill=INK)
d.text((70,640),'At x = 50, each gets more than its war value.',font=f(32,True),fill=TEAL)
save(im,'war-peace-bargain')
pair('war-peace-obstacles','Why a deal may remain elusive','Conceptual synthesis after Fearon (1995); mechanisms may overlap.',('Information','Private estimates of costs or resolve may conflict.'),('Commitment','A promise made today may not be credible tomorrow.'),('Indivisibility','Some claims are seen as not open to division.'),('Other drivers','Leaders’ incentives, bias and institutions also matter.'))
pair('war-peace-types','Identify the relationship at issue','Scope distinction based on UCDP definitions; not a legal classification.',('Interstate','Original disputants are governments of states.'),('Intrastate','Government and domestic challenger dispute rule or territory.'),('Internationalized','Internal dispute gains direct outside state military involvement.'),('Non-state','Neither organized party is a government.'))
chain('war-peace-cycle','An exclusion–insecurity feedback','Conceptual risk pathway, not a universal causal law.',[('Blocked access','Grievances rise when institutions exclude communities.'),('Weak trust','People doubt fair redress and ordinary cooperation.'),('Escalating insecurity','Fear and displacement magnify exclusion and distrust.')],mode='loop')
pair('war-peace-implementation','A settlement is not yet peace','Conceptual implementation stages; actual sequencing differs.',('Agreement','Shared text establishes duties and political terms.'),('Verification','Independent reporting reduces factual disputes.'),('Institutions','Participation and dispute resolution make consent durable.'),('Outcomes','Security, rights and services reveal implementation.'))
chain('war-peace-belfast','Three interconnected strands','Belfast Agreement, 10 April 1998; simplified institutional design.',[('Northern Ireland','Assembly and executive share internal authority.'),('North–South','Institutions link Northern Ireland and Ireland.'),('East–West','British–Irish structures support wider cooperation.')],mode='parallel')
# IPE
pair('political-economy-asymmetry','Identical trade, unequal exposure','Illustrative annual goods flows, currency units; no actual countries.',('A buys 30','A total imports = 100. B share = 30%.'),('B sells 30','B total exports = 300. A share = 10%.'),('Buyer cost','A has limited alternatives in the short run.'),('Seller cost','B has other customers, but switching still costs.'))
im,d=base('EU imports of Russian natural gas','European Commission, 15 February 2024; annual billion cubic metres.')
for i,(year,val,share) in enumerate([(2021,150,'45%'),(2022,80,''),(2023,43,'15%')]):
 y=202+i*145;d.text((65,y+12),str(year),font=f(35,True),fill=INK)
 d.rounded_rectangle((220,y,220+int(660*val/150),y+75),radius=8,fill=BLUE if i==0 else TEAL)
 d.text((230+int(660*val/150),y+18),str(val),font=f(31,True),fill=INK)
 if share:d.text((220,y+78),share+' of EU gas imports',font=f(27),fill=INK)
d.text((65,664),'Volume declined by roughly 71% from 2021 to 2023.',font=f(31,True),fill=INK)
save(im,'political-economy-gas')
pair('political-economy-tools','Statecraft instruments differ','Mechanisms and legal authorities vary; not a compliance guide.',('Tariff','Tax on covered imports; changes relative price.'),('Export control','Restricts covered exports or transfers.'),('Asset freeze','Restricts use or transfer of covered assets.'),('Positive offer','Aid, credit or market access can alter incentives.'))
chain('political-economy-evidence','Measure effects before success','Conceptual assessment chain; harms and confounders need separate evidence.',[('Policy adopted','Defined instrument, scope, objective and start date.'),('Economic response','Prices, trade, access and substitution change.'),('Political outcome','Compare behavior with objective and counterfactual.')])
im,d=base('Gross trade is not value added','Illustrative value in currency units; simplified production chain.')
box(d,(70,175,940,150),'A → B','A ships components worth 60 to B.',BLUE)
box(d,(70,365,940,150),'B → C','B adds 40; finished good exported to C for 100.',TEAL)
arrow(d,(540,327),(540,361))
d.text((85,568),'Gross recorded exports: 60 + 100 = 160',font=f(35,True),fill=INK)
d.text((85,633),'New value created: 60 + 40 = 100',font=f(35,True),fill=TEAL)
save(im,'political-economy-value')
pair('political-economy-fragmentation','Four channels of fragmentation','Illustrative channels, consistent with IMF 2023 research.',('Trade','Fewer sourcing options may raise input costs.'),('Capital','Restricted funding changes investment location.'),('Technology','Less collaboration may slow diffusion of knowledge.'),('Feedback','Adjustment shifts flows, widening or reducing exposure.'))
# IDENTITY
im,d=base('One person, many identities','Illustrative overlapping memberships; identity is not fixed by citizenship.')
for i,(label,desc,col) in enumerate([('Citizenship','Political and legal membership',BLUE),('Language','Speech and cultural practice',TEAL),('Belief','Religion, worldview or none',RUST),('Place and work','Region, occupation, community',GOLD)]):
 y=165+130*i;d.rounded_rectangle((90,y,990,y+105),18,fill='white',outline=col,width=4);d.text((120,y+12),label,font=f(34,True),fill=col);d.text((120,y+57),desc,font=f(29),fill=INK)
save(im,'identity-membership')
chain('identity-quebec','Quebec secession reference','Supreme Court of Canada, 1998; simplified constitutional reasoning.',[('Clear expression','Clear majority on a clear question favoring secession.'),('Negotiation','Constitutional duty to negotiate; minority rights matter.'),('No automatic outcome','Vote alone does not create unilateral legal secession.')])
pair('identity-language','Language law: different questions','India Constitution, Arts. 343–344 and Eighth Schedule; selected provisions.',('Union language','Article 343 names Hindi in Devanagari.'),('English','Article 343 allows Parliament to provide for continued use.'),('Recognition','Eighth Schedule enumerates 22 languages.'),('Practice','Regional usage and language proficiency require separate data.'))
im,d=base('Same average, different societies','Illustrative survey: percent responding “yes”; equal-sized subgroups.')
for i,(label,vals) in enumerate([('Society X',(90,10)),('Society Y',(50,50))]):
 y=185+i*255;d.text((70,y),label,font=f(36,True),fill=INK)
 for j,val in enumerate(vals):
  z=y+55+j*62;d.text((70,z+3),f'Group {j+1}',font=f(28),fill=INK)
  d.rectangle((250,z,250+7*val,z+45),fill=[BLUE,TEAL][j]);d.text((265+7*val,z+3),str(val)+'%',font=f(30,True),fill=INK)
 d.text((70,y+187),'Population average = 50%',font=f(28,True),fill=INK)
save(im,'identity-average')
pair('identity-pew','Two different kinds of constraint','Pew 2022 methodology; conceptual distinction, no country ratings.',('Public rules','Government limits on belief or practice.'),('Private actions','Individuals or groups restrict others’ conduct.'),('GRI','Government Restrictions Index: 20 indicators.'),('SHI','Social Hostilities Index: 13 indicators.'))
pair('identity-mozambique','A plural mediation coalition','1992 Mozambique General Peace Agreement, preamble; simplified roles.',('Conflict parties','Mozambique government and RENAMO sign.'),('State mediator','Italian government representative coordinates.'),('Faith actors','Archbishop and Sant’Egidio figures mediate.'),('Observers','UN and governments participate as observers.'))
