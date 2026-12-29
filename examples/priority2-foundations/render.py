"""Reproduce original teaching graphics for Priority 2 AI foundations."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'shared-assets'
BG='#0e1929';FG='#edf3fb';MUT='#9fb3ca';GRID='#32455b';PANEL='#1e3047';TEAL='#51d6c4';BLUE='#79a7fb';AMBER='#ffc36c';PINK='#f49ca8'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':14,'text.color':FG,'axes.labelcolor':FG,'axes.edgecolor':GRID,'xtick.color':MUT,'ytick.color':MUT,'axes.facecolor':BG,'figure.facecolor':BG,'legend.facecolor':PANEL,'legend.edgecolor':GRID,'legend.labelcolor':FG,'axes.titlecolor':FG})
def new(title,sub):
    f=plt.figure(figsize=(11,6.4));f.text(.05,.94,title,fontsize=23,weight='bold',va='top');f.text(.05,.865,sub,color=MUT,fontsize=13,va='top');return f
def save(f,key,foot='Original conceptual teaching graphic; illustrative values where shown.'):
    f.text(.05,.035,foot,color=MUT,fontsize=10,va='bottom');f.savefig(OUT/f'p2-found-{key}.png',dpi=130,facecolor=BG);plt.close(f)
def diagram(f,rect=(.05,.12,.9,.66)):
    a=f.add_axes(rect);a.set_xlim(0,1);a.set_ylim(0,1);a.axis('off');return a
def axis(f,rect=(.12,.16,.80,.57)):
    a=f.add_axes(rect);a.grid(alpha=.4,color=GRID);a.set_axisbelow(True);return a
def box(a,x,y,w,h,title,body='',ec=GRID,fill=PANEL,fs=15):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.007,rounding_size=.018',facecolor=fill,edgecolor=ec,lw=1.5))
    a.text(x+w/2,y+h*(.69 if body else .5),title,ha='center',va='center',fontsize=fs,weight='bold')
    if body:a.text(x+w/2,y+h*.30,body,ha='center',va='center',color=MUT,fontsize=12)
def arrow(a,x,y,X,Y,c=TEAL,style='-|>'):
    a.annotate('',xy=(X,Y),xytext=(x,y),arrowprops={'arrowstyle':style,'lw':2,'color':c,'shrinkA':1,'shrinkB':1})
def row(a,items,y=.4,colors=None):
    n=len(items);gap=.05;w=(.97-gap*(n-1))/n
    for i,(t,b) in enumerate(items):
        x=.015+i*(w+gap);box(a,x,y,w,.29,t,b,ec=(colors[i] if colors else GRID),fs=14)
        if i:arrow(a,x-gap+.004,y+.145,x-.004,y+.145)
def note(a,x,y,t,c=MUT,fs=13):
    a.text(x,y,t,ha='center',va='center',color=c,fontsize=fs)
def grid(a,data,x,y,w,h,labels=None):
    m,n=np.shape(data)
    for i in range(m):
        for j in range(n):
            d=data[i][j];a.add_patch(Rectangle((x+j*w/n,y+(m-1-i)*h/m),w/n,h/m,facecolor=TEAL if d else PANEL,edgecolor=GRID))
            a.text(x+(j+.5)*w/n,y+(m-i-.5)*h/m,str(d) if labels is None else labels[i][j],ha='center',va='center',color=BG if d else FG,fontsize=14)
# history
f=new('AI: recurring changes in the bottleneck','Selected milestones in order; spacing is not proportional to time')
a=diagram(f);a.plot([.06,.94],[.52,.52],color=GRID,lw=3)
for i,(yr,label) in enumerate([('1955','Dartmouth\nproposal'),('1986','Backpropagation\npaper'),('1997','Deep Blue\nmatch'),('2012','ImageNet\nnetwork'),('2017','Transformer\npaper'),('2020','GPT-3\npaper')]):
    x=.06+i*.176;y=.52;hi=i%2==0;a.scatter([x],[y],s=160,color=TEAL if hi else BLUE,zorder=3);a.plot([x,x],[y,.72 if hi else .32],lw=1.6,color=MUT);note(a,x,.83 if hi else .2,yr+'\n'+label,FG,13)
save(f,'ai-history-a','Sources: Dartmouth proposal; Rumelhart et al. (1986); IBM history; ImageNet (2012); Vaswani (2017); Brown (2020).')
f=new('Where the decision logic originates','Both approaches execute precisely defined operations')
a=diagram(f)
note(a,.1,.83,'Explicit rules',AMBER,15);row(a,[('Human expertise','Specify conditions'),('Program','Apply rules'),('Decision','Flag or ignore')],.49)
note(a,.16,.34,'Learned model',TEAL,15);row(a,[('Examples','Inputs and labels'),('Training','Fit parameters'),('Decision','Predict from inputs')],.00)
save(f,'ai-history-b')
# ML
f=new('A model approximates a relationship','Cooling-demand model: 10 + 4 × (outdoor °C − 20)')
a=axis(f);xx=np.arange(20,36);a.plot(xx,10+4*(xx-20),color=TEAL,lw=3,label='Model prediction');a.scatter([30],[55],s=130,color=AMBER,label='Observation at 30°C');a.scatter([30],[50],s=110,color=TEAL);a.annotate('5 kW error',(30,52.5),(31,42),arrowprops={'arrowstyle':'->','color':MUT},color=FG);a.set(xlabel='Temperature (°C)',ylabel='Cooling demand (kW)',xlim=(19,36),ylim=(0,80));a.legend(loc='upper left')
save(f,'machine-learning-a','Invented operating example; not an empirical load forecast.')
f=new('Training, selection and independent testing','Keep evaluation information out of the training inputs')
a=diagram(f);row(a,[('Train data','Fit weights'),('Validation','Select design'),('Test data','Final assessment'),('Production','Monitor shift')],.47,[BLUE,AMBER,TEAL,GRID]);note(a,.5,.27,'Independent test data estimates transfer to unseen examples.',FG);note(a,.5,.13,'Production outcomes reveal changing conditions.')
save(f,'machine-learning-b')
# supervised
f=new('Similar inputs do not imply similar outcomes','Clustering finds structure; labels enable a supervised prediction')
a=f.add_axes([.08,.19,.40,.56]);b=f.add_axes([.56,.19,.40,.56]);points=np.array([[1,2],[1.5,1.5],[2,2.5],[2.2,1.8],[6,5],[6.2,6],[7,5.1],[7,6.4]])
for ax in [a,b]:ax.set(xlim=(0,8),ylim=(0,7.5),xlabel='Route index',ylabel='Weight index');ax.grid(color=GRID,alpha=.5)
a.scatter(*points.T,color=BLUE,s=120);a.set_title('Unlabeled')
labels=np.array([0,1,0,0,1,0,1,1])
for j,c in [(0,TEAL),(1,AMBER)]:b.scatter(*points[labels==j].T,s=120,color=c,label=['On time','Late'][j])
b.legend(fontsize=11,loc='upper left');b.set_title('Known outcomes')
save(f,'supervised-and-unsupervised-learning-a','Invented examples; axes are arbitrary index values.')
f=new('Text supplies its own learning targets','Self-supervised pretraining; curated examples can come later')
a=diagram(f);row(a,[('Text sequence','the shipment arrived'),('Prefix','the shipment'),('Target','arrived')],.53,[GRID,TEAL,AMBER]);arrow(a,.5,.50,.5,.29);box(a,.3,.02,.4,.26,'Fine-tuning','Optional curated examples',ec=BLUE);note(a,.75,.35,'Later training stage')
save(f,'supervised-and-unsupervised-learning-b')
# neurons
f=new('One neuron: multiply, add, transform','Inputs and weights from the worked example')
a=diagram(f)
box(a,.02,.63,.19,.22,'x₁ = 2','w₁ = 0.5',ec=BLUE);box(a,.02,.15,.19,.22,'x₂ = 3','w₂ = −0.2',ec=AMBER)
box(a,.32,.39,.29,.27,'Weighted sum','1 − 0.6 + 0.1 = 0.5',ec=GRID);arrow(a,.21,.74,.32,.57);arrow(a,.21,.26,.32,.48);box(a,.7,.39,.27,.27,'ReLU','max(0, 0.5) = 0.5',ec=TEAL);arrow(a,.61,.525,.7,.525);note(a,.46,.18,'Bias b = 0.1 enters sum')
save(f,'neural-networks-a')
f=new('Two hidden units can express XOR','No single straight decision boundary separates the positive corners')
a=f.add_axes([.08,.20,.36,.53]);a.set(xlim=(-.3,1.3),ylim=(-.3,1.3),xlabel='x₁',ylabel='x₂');a.set_xticks([0,1]);a.set_yticks([0,1]);a.scatter([0,1],[1,0],color=TEAL,s=210,label='y = 1');a.scatter([0,1],[0,1],color=AMBER,s=210,label='y = 0');a.legend(loc='center',fontsize=11)
b=diagram(f,(.51,.15,.44,.62));box(b,.03,.62,.94,.3,'h₁ = ReLU(x₁ + x₂)','0, 1, 1, 2');box(b,.03,.23,.94,.3,'h₂ = ReLU(x₁ + x₂ − 1)','0, 0, 0, 1');note(b,.5,.08,'y = h₁ − 2h₂ → 0, 1, 1, 0',TEAL,14)
save(f,'neural-networks-b','Values ordered by input pairs (0,0), (0,1), (1,0), (1,1).')
# weight
f=new('Weights change slope; biases shift baseline','Hold the other input at zero; invented fan power model')
a=axis(f);x=np.linspace(0,4,100)
for w,b,c,lab in [(2,1,TEAL,'2x + 1 (original)'),(1,1,BLUE,'x + 1 (weight)'),(2,3,AMBER,'2x + 3 (bias)')]:a.plot(x,w*x+b,color=c,lw=3,label=lab)
a.legend(loc='upper left');a.set(xlabel='Normalized utilization',ylabel='Predicted power (kW)');save(f,'weights-and-biases-a')
f=new('A dense layer counts its connections','Two inputs × three outputs = six weights; one bias per output')
a=diagram(f)
for i,y in enumerate([.72,.28]):a.add_patch(Circle((.12,y),.065,facecolor=BLUE,edgecolor=FG));note(a,.12,y,f'x{i+1}',BG)
for i,y in enumerate([.82,.5,.18]):
    for j,Y in enumerate([.72,.28]):a.plot([.185,.65],[Y,y],color=GRID,lw=2)
    a.add_patch(Circle((.71,y),.065,facecolor=TEAL,edgecolor=FG));note(a,.71,y,f'z{i+1}',BG);note(a,.9,y,f'+ b{i+1}',AMBER)
note(a,.43,.96,'W: 3 × 2 matrix');save(f,'weights-and-biases-b')
# Gradient
f=new('Follow local slope downhill','Quadratic loss L(w) = (w − 3)²; learning rate 0.25')
a=axis(f);w=np.linspace(-1.3,5.6);a.plot(w,(w-3)**2,color=TEAL,lw=3)
for i,v in enumerate([-1,1,2,2.5]):a.scatter([v],[(v-3)**2],s=100,color=AMBER);a.annotate(f'{v:g}',(v,(v-3)**2),xytext=(0,9),textcoords='offset points',ha='center')
a.set(xlabel='Parameter w',ylabel='Loss',ylim=(-.8,20));save(f,'gradient-descent-a')
f=new('Too large a step can make loss grow','Distance |w − 3| in the same synthetic problem')
a=axis(f);t=np.arange(9)
for rate,c in [(.10,BLUE),(.25,TEAL),(.75,MUT),(1.10,AMBER)]:a.plot(t,4*np.abs(1-2*rate)**t,lw=2.6,label=f'η = {rate:.2f}',color=c,ls='--' if rate==.75 else '-')
a.set(xlabel='Update number',ylabel='Distance to minimum',xticks=t);a.legend(loc='upper left',ncol=2,fontsize=12);save(f,'gradient-descent-b','Rates 0.25 and 0.75 have equal distance; 0.75 alternates across the minimum.')
# Backprop
f=new('Forward values, backward sensitivities','Two scalar weights; squared loss and exact chain-rule derivatives')
a=diagram(f)
row(a,[('x = 1','Input'),('h = 2','w₁x; w₁=2'),('p = 6','w₂h; w₂=3'),('L = 4','(p−4)²')],.50)
for x,X,t in [(.87,.65,'dL/dp = 4'),(.60,.38,'dL/dh = 12')]:arrow(a,x,.38,X,.38,AMBER);note(a,(x+X)/2,.29,t,AMBER,11)
note(a,.38,.12,'dL/dw₁ = 12',FG);note(a,.65,.12,'dL/dw₂ = 8',FG)
save(f,'backpropagation-a')
f=new('Gradients add where paths join','A shared value h contributes through two separate paths')
a=diagram(f);box(a,.02,.35,.19,.28,'h');box(a,.36,.62,.25,.26,'a = 2h','Slope 2');box(a,.36,.08,.25,.26,'b = 3h','Slope 3');box(a,.76,.35,.22,.28,'z = a + b','Combined slope 5')
for x,y,X,Y in [(.21,.49,.36,.75),(.21,.49,.36,.21),(.61,.75,.76,.49),(.61,.21,.76,.49)]:arrow(a,x,y,X,Y,TEAL)
note(a,.17,.14,'dz/dh = 2 + 3 = 5',AMBER);save(f,'backpropagation-b')
# Embedding
f=new('Token ID is not a learned feature','A small toy vocabulary illustrates one-hot versus dense lookup')
a=diagram(f);note(a,.22,.95,'One-hot input (5 categories)',FG,15);grid(a,[[0,0,1,0,0]],.02,.52,.40,.23);arrow(a,.44,.635,.58,.635);note(a,.77,.95,'Embedding vector (3 features)',FG,15)
for i,t in enumerate(['0.3','−0.4','0.8']):box(a,.58+i*.135,.52,.118,.23,t,fs=15,ec=TEAL)
note(a,.5,.27,'The selected row of the embedding table is learned.',FG)
save(f,'embeddings-a','Invented vectors; dimensions are illustrative.')
f=new('Vector direction can represent similarity','Cosine similarity compares angles rather than length')
a=axis(f,(.16,.16,.68,.60));a.axhline(0,color=MUT,lw=1);a.axvline(0,color=MUT,lw=1)
for v,c,t,pos in [((3,1),TEAL,'pump',(3.1,1)),((2,1),BLUE,'motor',(1.5,1.38)),((-1,3),AMBER,'harbor',(-1.7,3.17))]:arrow(a,0,0,*v,c);a.text(*pos,t,color=c,weight='bold')
a.set(xlim=(-2.1,4.3),ylim=(-.4,3.9),xlabel='Illustrative component 1',ylabel='Illustrative component 2');a.set_aspect('equal')
save(f,'embeddings-b','Pump–motor cosine ≈ 0.990. Pump–harbor cosine = 0. These are not trained embeddings.')
# Probability
f=new('From score to estimated probability','The sigmoid logistic function maps any real input into (0, 1)')
a=axis(f);x=np.linspace(-6,6,300);a.plot(x,1/(1+np.exp(-x)),color=TEAL,lw=3);a.scatter([0,2],[.5,1/(1+np.exp(-2))],s=100,color=AMBER);a.annotate('p = 0.5',(0,.5),(-2,.7),arrowprops={'arrowstyle':'->','color':MUT});a.annotate('p ≈ 0.881',(2,.881),(2.8,.63),arrowprops={'arrowstyle':'->','color':MUT});a.set(xlabel='Raw score z',ylabel='Predicted probability',ylim=(0,1.03));save(f,'probability-and-prediction-a')
f=new('Calibration is a separate evaluation','Invented bins of predicted and observed event frequencies')
a=axis(f);a.plot([0,1],[0,1],ls='--',color=MUT,label='Ideal calibration');p=np.array([.1,.3,.5,.7,.9]);actual=[.12,.30,.43,.60,.76];a.plot(p,actual,'o-',color=AMBER,lw=2.5,ms=8,label='Illustrative model');a.legend(loc='upper left');a.set(xlabel='Average predicted probability',ylabel='Observed frequency',xlim=(0,1),ylim=(0,1));save(f,'probability-and-prediction-b','Synthetic comparison; real calibration requires adequate sample sizes and uncertainty analysis.')
# Transformer
f=new('A transformer repeatedly transforms token vectors','Illustrative decoder-only sequence; actual position encoding mechanisms vary')
a=diagram(f);row(a,[('Tokens','IDs and order'),('Embeddings','N × d array'),('Block stack','Attention + MLP'),('Scores','Vocabulary')],.45,[GRID,BLUE,TEAL,AMBER]);note(a,.42,.21,'Position information enters before or within attention.');note(a,.5,.08,'N = number of tokens; d = representation width.')
save(f,'transformers-a')
f=new('Two distinct jobs inside a transformer block','Attention routes across positions; feed-forward operations transform each position')
a=diagram(f);row(a,[('Input','Token arrays'),('Attention','Mix positions'),('Feed-forward','Mix features'),('Output','Updated vectors')],.44)
for x,X in [(.13,.38),(.39,.65)]:a.plot([x,x,X,X],[.43,.22,.22,.43],color=AMBER,lw=2);arrow(a,X,.25,X,.43,AMBER)
note(a,.5,.12,'Residual additions; normalization applied in the block (architecture dependent).',AMBER,12)
save(f,'transformers-b','MLP: multilayer perceptron; block is simplified and does not depict an exact implementation.')
# Attention
f=new('Attention is a weighted sum of values','Toy query = (1,1); key dimension = 2')
a=diagram(f);box(a,.02,.59,.25,.26,'Scaled scores','1.414 and 0',ec=BLUE);box(a,.37,.59,.25,.26,'Softmax','0.804 and 0.196',ec=TEAL);box(a,.72,.59,.25,.26,'Values','(4,0) and (0,2)',ec=AMBER)
arrow(a,.27,.72,.37,.72);arrow(a,.62,.72,.72,.72)
arrow(a,.845,.59,.845,.42);box(a,.31,.10,.66,.31,'Weighted output','≈ (3.216, 0.392)',ec=TEAL);note(a,.16,.25,'Weighted\nmixture')
save(f,'attention-mechanisms-a','Rounded intermediate weights; illustrative vectors, not real model activations.')
f=new('A causal mask blocks future positions','Rows = queries; columns = keys')
a=diagram(f);grid(a,np.tril(np.ones((4,4),dtype=int)),.23,.06,.57,.80,labels=[['✓' if j<=i else '×' for j in range(4)] for i in range(4)])
for j in range(4):note(a,.23+(j+.5)*.57/4,.92,f'K{j+1}',FG,14);note(a,.17,.06+(3.5-j)*.80/4,f'Q{j+1}',FG,14)
note(a,.91,.59,'✓\nVisible',TEAL,14);note(a,.91,.28,'×\nMasked',MUT,14);save(f,'attention-mechanisms-b')
# Tokenization
f=new('Tokens need not be words','The same word under three invented tokenization schemes')
a=diagram(f)
for j,(label,parts) in enumerate([('Whole word',['pump']),('Characters',['p','u','m','p']),('Subword',['pu','mp'])]):
    y=.73-j*.29;note(a,.12,y+.10,label,FG,14)
    for i,p in enumerate(parts):box(a,.32+i*.14,y,.12,.20,p,fs=17,ec=[BLUE,TEAL,AMBER][j])
    note(a,.94,y+.10,str(len(parts))+' token'+('s' if len(parts)>1 else ''),MUT,12)
save(f,'tokenization-a','Invented vocabulary; real tokenizers produce model-dependent splits.')
f=new('Learn frequent adjacent merges','Toy corpus has a b c twice and a b d once')
a=diagram(f)
row(a,[('Initial symbols','a b c (×2)\na b d (×1)'),('First merge','a+b → ab\npair count = 3'),('Second merge','ab+c → abc\npair count = 2')],.46,[BLUE,TEAL,AMBER]);note(a,.5,.22,'Final sequences:  [abc]  [abc]  [ab,d]',FG,17);note(a,.5,.09,'Rare sequences remain representable by smaller symbols.')
save(f,'tokenization-b','Illustrative byte-pair-style procedure; production tokenizers add encoding and boundary rules.')
# LLM
f=new('Training asks: which token actually followed?','Toy probability distribution for the prefix “the shipment arrived”')
a=axis(f);names=['early','late','today','blue'];prob=[.25,.40,.30,.05];bars=a.bar(names,prob,color=[BLUE,TEAL,BLUE,BLUE],width=.6)
for b,p in zip(bars,prob):a.text(b.get_x()+b.get_width()/2,p+.018,f'{p:.2f}',ha='center',color=FG)
a.set(ylabel='Model probability',ylim=(0,.58));a.text(1,.52,'Observed target: late',color=TEAL,ha='center',weight='bold')
save(f,'large-language-models-a','Invented four-token vocabulary; loss = −ln(0.40) ≈ 0.916.')
f=new('Autoregressive tokens extend their own context','Inference reuses stored weights rather than retraining them')
a=diagram(f);items=[('The truck','Prompt'),('The truck delivered','One token added'),('The truck delivered steel','One more token added')]
for i,(s,b) in enumerate(items):
    y=.67-i*.28;box(a,.16,y,.68,.22,s,b,ec=[GRID,BLUE,TEAL][i],fs=15)
    if i:arrow(a,.50,y+.28,.50,y+.23)
save(f,'large-language-models-b','Simplified word-as-token example. Real tokenization is model-dependent.')
# Context
f=new('A context budget includes more than the question','Example system: shared 16,000-token prompt/output limit')
a=axis(f,(.10,.33,.82,.38));left=0
for qty,c,label in [(2000,BLUE,'Instructions'),(5000,TEAL,'History'),(7000,AMBER,'Documents'),(2000,PINK,'Generation')]:
    a.barh([0],[qty],left=left,color=c,height=.6);a.text(left+qty/2,0,f'{qty:,}',ha='center',va='center',color=BG,weight='bold',fontsize=15);left+=qty
a.set(yticks=[],xlim=(0,16000),xlabel='Token capacity');a.set_xticks([0,4000,8000,12000,16000]);a.set_ylim(-.9,.9)
for i,(lab,c) in enumerate([('Instructions',BLUE),('History',TEAL),('Documents',AMBER),('Generation',PINK)]):f.text(.13+.20*i,.18,'■ '+lab,color=c,fontsize=11)
save(f,'context-windows-a','Illustrative shared budget; actual providers account for inputs and outputs differently.')
f=new('KV-cache storage grows with context','Worked model: 128 KiB per token per sequence')
a=axis(f);t=np.array([0,4096,8192,16384,32768]);g=t*131072/2**30;a.plot(t,g,'o-',color=TEAL,lw=3,ms=8);a.set(xlabel='Retained token count',ylabel='Cache storage (GiB)',ylim=(0,4.5));a.annotate('16,384 tokens = 2 GiB',(16384,2),(5000,3),arrowprops={'arrowstyle':'->','color':MUT})
save(f,'context-windows-b','Hypothetical 32 layers × 8 KV heads × 128 dimensions × key & value × 2 bytes; excludes other memory.')
# Training / inference
f=new('Same function, different computation','Training updates weights; inference applies fixed parameters')
a=diagram(f);note(a,.11,.92,'Training',AMBER,16);row(a,[('Forward','Prediction'),('Loss','Compare target'),('Backward','Get gradients'),('Update','Adjust weights')],.57,[GRID,AMBER,BLUE,TEAL])
note(a,.115,.40,'Inference',TEAL,16);row(a,[('New input','No training target'),('Forward','Fixed weights'),('Output','Prediction')],.04,[GRID,BLUE,TEAL]);save(f,'training-vs-inference-a')
f=new('Training stores additional numerical state','1 billion parameters; hypothetical precisions')
a=axis(f,(.14,.28,.79,.46))
for y,vals in [(1,[(2,TEAL,'Weights')]),(0,[(2,TEAL,'Weights'),(2,BLUE,'Gradients'),(8,AMBER,'Two optimizer stats')])]:
    left=0
    for v,c,label in vals:a.barh(y,v,left=left,color=c,height=.45);a.text(left+v/2,y,f'{v} GB',color=BG,ha='center',va='center',weight='bold');left+=v
a.set(yticks=[0,1],yticklabels=['Training','Inference'],xlim=(0,13),xlabel='Storage (decimal GB)')
for i,(t,c) in enumerate([('Weights',TEAL),('Gradients',BLUE),('Optimizer stats',AMBER)]):f.text(.17+.26*i,.13,'■ '+t,color=c,fontsize=12)
save(f,'training-vs-inference-b','Illustrative accounting only; excludes activations, working buffers, caches and other state.')
# Reinforcement
f=new('An agent learns from the result of action','Observation and reward arrive after the environment updates')
a=diagram(f);box(a,.05,.35,.30,.35,'Agent','Policy chooses action',ec=TEAL);box(a,.65,.35,.30,.35,'Environment','State transitions',ec=BLUE);arrow(a,.35,.61,.65,.61);note(a,.50,.73,'Action',TEAL,15);arrow(a,.65,.41,.35,.41,AMBER);note(a,.5,.26,'Reward + next observation',AMBER,14);save(f,'reinforcement-learning-a')
f=new('Delay changes discounted value','Two illustrative paths; discount factor γ = 0.9')
a=diagram(f);note(a,.18,.85,'Immediate',FG,15);note(a,.46,.85,'Next step',FG,15);note(a,.80,.85,'Discounted return',FG,15)
for y,name,v1,v2,r,c in [(.47,'A','5','Terminal','5.0',TEAL),(.05,'B','0','8','7.2',AMBER)]:
    note(a,.045,y+.13,name,c,18);box(a,.10,y,.19,.26,v1,ec=c,fs=18);arrow(a,.29,y+.13,.36,y+.13);box(a,.36,y,.21,.26,v2,ec=GRID);arrow(a,.57,y+.13,.66,y+.13);box(a,.66,y,.31,.26,r,ec=c,fs=18)
save(f,'reinforcement-learning-b','Return = r₀ + γr₁; invented reward values and terminal conditions.')
# Post training
f=new('Post-training changes behavior','Illustrative stages; real pipelines vary and may repeat')
a=diagram(f);row(a,[('Pretrain','Text prediction'),('Demonstrations','Follow instructions'),('Preferences','Compare responses'),('Evaluation','Verify behavior')],.48,[GRID,TEAL,BLUE,AMBER]);note(a,.5,.22,'Preference improvements do not establish factual accuracy.',FG);note(a,.5,.09,'Evaluation and deployment safeguards remain necessary.')
save(f,'post-training-and-alignment-a')
f=new('Learn relative preference from a comparison','One response acknowledges the missing field; another invents it')
a=diagram(f);box(a,.03,.58,.42,.28,'Response A','“Invoice number not supplied.”',ec=TEAL);box(a,.55,.58,.42,.28,'Response B','Invented invoice number',ec=AMBER);arrow(a,.24,.58,.42,.39);arrow(a,.76,.58,.58,.39);box(a,.26,.10,.48,.28,'Preferred: A','Pairwise comparison',ec=TEAL);save(f,'post-training-and-alignment-b','Synthetic example. Preference data depends on evaluator criteria.')
# Reasoning
f=new('A checkable solution exposes intermediate values','Illustrative factory throughput: availability and yield assumed independent')
a=diagram(f);row(a,[('120 units/h','Nominal throughput'),('96 units/h','× 0.80 availability'),('91.2 units/h','× 0.95 yield')],.44,[GRID,BLUE,TEAL]);note(a,.5,.20,'Units and assumptions can be checked independently.',FG)
save(f,'reasoning-models-a')
f=new('Additional attempts help only under assumptions','Each attempt succeeds with probability 0.6; perfect selection')
a=axis(f);n=np.arange(1,9);a.plot(n,1-.4**n,'o-',color=TEAL,lw=3,label='Independent attempts');a.plot(n,np.full_like(n,.6,dtype=float),'--',color=AMBER,lw=2.5,label='Perfectly correlated attempts');a.scatter([3],[.936],s=100,color=FG);a.annotate('3 attempts: 93.6%',(3,.936),(3.8,.78),arrowprops={'arrowstyle':'->','color':MUT});a.legend(loc='lower right',fontsize=12);a.set(xlabel='Number of attempts',ylabel='Chance any is correct',ylim=(0,1.05),xticks=n)
save(f,'reasoning-models-b','Fictional probabilities; real outputs are correlated and verifiers imperfect.')
# MoE
f=new('A router selects a subset of available experts','Eight expert subnetworks; top-2 routing in this example')
a=diagram(f);box(a,.04,.35,.23,.29,'Router','Token chooses 2',ec=BLUE)
for i in range(8):
    x=.42+(i%4)*.14;y=.57-(i//4)*.32;active=i in (1,6)
    box(a,x,y,.125,.25,f'E{i+1}',ec=TEAL if active else GRID,fill='#16483f' if active else PANEL,fs=15)
    if active:arrow(a,.27,.495,x,y+.125,TEAL)
note(a,.68,.10,'800M total expert parameters; 200M active',FG,14)
save(f,'mixture-of-experts-a','Illustrative stage, eight equal 100-million-parameter experts; excludes shared modules and routing.')
f=new('An average load can conceal a hotspot','80 tokens × 2 expert selections = 160 assignments')
a=axis(f);counts=[40,25,20,25,15,20,15,0];a.bar(np.arange(1,9),counts,color=[AMBER]+[TEAL]*7);a.axhline(25,color=PINK,ls='--',lw=2,label='Hypothetical capacity');a.axhline(20,color=MUT,ls=':',lw=2,label='Balanced average');a.legend(loc='upper right',fontsize=11);a.set(xlabel='Expert number',ylabel='Assignments',xticks=np.arange(1,9),ylim=(0,46));save(f,'mixture-of-experts-b','Invented distribution and capacity limit; actual routing policies vary.')
# Multimodal
f=new('An image can be represented as patches','224 × 224 pixels; 16 × 16 patch size → 196 patches')
a=diagram(f);x=.04;y=.12;w=.50;h=.80
for i in range(14):
 for j in range(14):
    fill=TEAL if (i,j)==(4,8) else '#213b54' if (i+j)%2==0 else PANEL
    a.add_patch(Rectangle((x+j*w/14,y+i*h/14),w/14,h/14,facecolor=fill,edgecolor=GRID,lw=.5))
arrow(a,.37,.38,.65,.50);box(a,.65,.36,.31,.29,'Patch vector','16 × 16 × 3\n= 768 raw values',ec=TEAL,fs=14);note(a,.8,.22,'Then learned projection',FG)
save(f,'multimodal-models-a','Illustration, not a photograph. RGB = three color channels; additional model tokens excluded.')
f=new('Matched image and text become nearby vectors','Toy cosine similarities; larger scores imply greater resemblance')
a=diagram(f);M=np.array([[.8,.1,.2],[.1,.85,.22],[.2,.25,.82]])
for i in range(3):
 for j in range(3):
    a.add_patch(Rectangle((.25+j*.22,.08+(2-i)*.27),.22,.27,facecolor=TEAL if i==j else PANEL,edgecolor=GRID,lw=1.5))
    note(a,.36+j*.22,.215+(2-i)*.27,f'{M[i,j]:.2f}',BG if i==j else FG,18)
for j,t in enumerate(['Pump','Motor','Valve']):note(a,.36+j*.22,.94,t+' text',FG,13);note(a,.12,.215+(2-j)*.27,t+' image',FG,13)
save(f,'multimodal-models-b','Synthetic scores; cosine similarity is not calibrated classification probability.')
# Agents
f=new('An agent uses observations to choose actions','External results, not a claim in generated text, establish operation status')
a=diagram(f);box(a,.04,.54,.36,.29,'Goal and state','Task plus current evidence',ec=BLUE);box(a,.60,.54,.36,.29,'Choose action','Permission-checked tool',ec=TEAL);box(a,.60,.06,.36,.29,'Observe result','Success, error or information',ec=AMBER);box(a,.04,.06,.36,.29,'Re-evaluate','Continue, ask or finish',ec=GRID)
for x,y,X,Y in [(.40,.685,.60,.685),(.78,.54,.78,.35),(.60,.205,.40,.205),(.22,.35,.22,.54)]:arrow(a,x,y,X,Y)
save(f,'ai-agents-a')
f=new('End-to-end reliability may compound','Chance all n required steps succeed; independence assumed')
a=axis(f);n=np.arange(1,21)
for p,c in [(.95,AMBER),(.99,TEAL)]:a.plot(n,p**n,'o-',color=c,ms=4,lw=2,label=f'{p*100:.0f}% per step')
a.legend(loc='upper right');a.set(xlabel='Required steps',ylabel='Overall success probability',ylim=(0,1.05),xticks=[1,5,10,15,20]);save(f,'ai-agents-b','Synthetic independence model; real steps can be correlated, detected or repaired.')
# World models
f=new('Predict how the state changes under an action','A world model can operate on a compressed learned state')
a=diagram(f);row(a,[('Observation','Sensors'),('Encoder','Latent state'),('Dynamics','Given an action'),('Next state','Predicted')],.50,[GRID,BLUE,TEAL,AMBER]);arrow(a,.64,.40,.64,.50,AMBER);note(a,.64,.29,'Action',AMBER,15);note(a,.50,.12,'Optional decoder predicts observable outcomes.')
save(f,'world-models-a')
f=new('Small dynamics errors accumulate','Initial position 3 m; half-second steps; no observational correction')
a=axis(f);n=np.arange(21);actual=3+2*.5*n;pred=3+2.1*.5*n
a.plot(n,actual,color=TEAL,lw=3,label='Actual: 2.0 m/s');a.plot(n,pred,color=AMBER,lw=3,ls='--',label='Model: 2.1 m/s');a.legend(loc='upper left');a.set(xlabel='Step count',ylabel='Position (m)',xticks=[0,5,10,15,20]);a.annotate('1 m drift',(20,24),(13,24),arrowprops={'arrowstyle':'->','color':MUT});save(f,'world-models-b','Simple constant-velocity model; nonlinear systems may have more complex error growth.')
# Robotics
f=new('Robotic action is a feedback loop','Perception, planning and control operate at different timescales')
a=diagram(f);row(a,[('Sensors','Measurements'),('Estimate','State'),('Plan','Trajectory'),('Control','Actuators')],.52,[BLUE,GRID,TEAL,AMBER]);arrow(a,.875,.52,.875,.29,AMBER);a.plot([.875,.125],[.29,.29],color=AMBER,lw=2);arrow(a,.125,.29,.125,.52,AMBER);note(a,.50,.16,'Physical movement changes the next measured state.',FG)
save(f,'robotics-and-physical-ai-a')
f=new('Language goals do not replace physical control','A learned proposal passes through constrained local control')
a=diagram(f);box(a,.02,.60,.24,.26,'Instruction','Pick permitted object',ec=BLUE);box(a,.02,.12,.24,.26,'Camera','Current observation',ec=BLUE);box(a,.36,.35,.25,.30,'VLA model','Propose action',ec=TEAL);box(a,.72,.35,.26,.30,'Controller','Physical constraints',ec=AMBER)
arrow(a,.26,.73,.36,.57);arrow(a,.26,.25,.36,.43);arrow(a,.61,.50,.72,.50);note(a,.85,.19,'Local loop + independent\nsafety engineering',FG,11)
save(f,'robotics-and-physical-ai-b','Conceptual architecture, not a robot control design; VLA = vision-language-action.')
