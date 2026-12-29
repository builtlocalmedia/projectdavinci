"""Check canonical lesson body links, asset uniqueness and synthetic calculations."""
from pathlib import Path
import math, re, hashlib
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
slugs=('ai-history machine-learning supervised-and-unsupervised-learning neural-networks '
       'weights-and-biases gradient-descent backpropagation embeddings probability-and-prediction '
       'transformers attention-mechanisms tokenization large-language-models context-windows '
       'training-vs-inference reinforcement-learning post-training-and-alignment reasoning-models '
       'mixture-of-experts multimodal-models ai-agents world-models robotics-and-physical-ai').split()
files=set(); words=0; links=set()
for slug in slugs:
    text=(ROOT/'courses'/slug/'lessons/001.md').read_text()
    assert text.startswith('# ') and text.count('\n## Resources\n')==1,slug
    body,res=text.split('\n## Resources\n')
    n=len(re.findall(r"\w+(?:[’'-]\w+)*",body));assert n>=800,(slug,n)
    words+=n
    refs=re.findall(r'!\[[^\]]+\]\(../../../(shared-assets/[^)]+)\)',body)
    assert len(refs)==2 and len(set(refs))==2,slug
    for fn in refs:
        assert fn not in files and fn.startswith('shared-assets/p2-found-'),fn
        files.add(fn)
        with Image.open(ROOT/fn) as im: assert im.size==(1430,832) and im.format=='PNG';im.verify()
    urls=re.findall(r'^- \[[^\]]+\]\((https?://[^\s]+)\)\s*$',res,re.M)
    assert len(urls)>=2 and len(set(urls))==len(urls),slug
    links.update(urls)
assert len(files)==46 and len({hashlib.sha256((ROOT/f).read_bytes()).digest() for f in files})==46
# Independent recomputation of quantitative examples.
def close(x,y,tol=1e-8):assert math.isclose(x,y,rel_tol=tol,abs_tol=tol),(x,y)
close(10+4*(25-20),30);close(10+4*(30-20),50);close((50-55)**2,25)
close(sum([1,2,3])/3,2);close(sum([9,10])/2,9.5)
close(2*.5+3*(-.2)+.1,.5)
for a,b,y in [(0,0,0),(0,1,1),(1,0,1),(1,1,0)]:close(max(0,a+b)-2*max(0,a+b-1),y)
assert 512*2048==1048576
assert 2*3+3==9
w,b=1,0;x,y=2,5;g=2*(w*x+b-y)
close(g*x,-12);close(g,-6);w-=.1*g*x;b-=.1*g;close(w,2.2);close(b,.6);close(w*x+b,5)
assert 100_000_000*2==200_000_000
w=-1
for v,loss in [(1,4),(2,1),(2.5,.25)]:
    w-=.25*2*(w-3);close(w,v);close((w-3)**2,loss)
close(abs(1-2*.75),.5);close(abs(1-2*1.1),1.2)
assert 1_000_000//1000==1000
w1,w2=2,3;p=w1*w2;d=2*(p-4);g1=d*w2;g2=d*w1;close(g1,12);close(g2,8)
w1-=.05*g1;w2-=.05*g2;close(w1*w2,3.64);close((w1*w2-4)**2,.1296)
close(2+3,5)
assert 50_000*256==12_800_000 and 1_000_000*768*4==3_072_000_000
close(7/math.sqrt(50),.990,1e-3);close((-3+3)/math.sqrt(100),0)
close(10/1000,.01);close(5/50,.1);close(1/(1+math.exp(-2)),.881,1e-3)
close(-math.log(.9),.105,1e-3);close(-math.log(.1),2.303,1e-3)
close(.1*2000,200);close(100/2000,.05)
assert 2048**2==4_194_304 and 4096**2==16_777_216
s=2/math.sqrt(2);alpha=math.exp(s)/(math.exp(s)+1)
close(s,1.414,1e-3);close(alpha,.804,1e-3);close(4*alpha,3.216,2e-3);close(2*(1-alpha),.392,2e-3)
assert 50_000*2048==102_400_000 and 100_000*2048==204_800_000
close(sum([.25,.4,.3,.05]),1);close(-math.log(.4),.916,1e-3);assert 10_000_000_000*2==20_000_000_000
assert 16000-2000-5000-7000==2000 and (16384/4096)**2==16
kv=2*32*8*128*2;assert kv==131072 and kv*16384==2*2**30
w=1;g=2*(w*2-6)*2;close(g,-16);w-=.1*g;close(w,2.6);close((w*2-6)**2,.64);close(w*3,7.8)
assert 2+2+8==12
close(.9*8,7.2);close(.5*8,4);close(2+.2*(1+.9*5-2),2.7)
close(1/(1+math.exp(-2)),.881,1e-3)
close(120*.8*.95,91.2);close(1-.4**3,.936)
assert 8*100==800 and 2*100==200 and 80*2==160 and 160/8==20
assert sum([40,25,20,25,15,20,15,0])==160
assert (224//16)**2==196 and 16*16*3==768
close(.95**4,.815,1e-3);close(.95**10,.599,1e-3)
close(3+2*.5,4);close((2.1-2)*.5*10,.5);close((2.1-2)*.5*20,1)
close(.4*(10-8),.8)
print(f'PASS {len(slugs)} canonical AI foundations, {words} instructional tokens/words by repo regex, {len(files)} unique PNGs, {len(links)} distinct URLs, synthetic numerical anchors.')
