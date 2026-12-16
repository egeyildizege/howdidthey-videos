import numpy as np,json,re
from scipy.signal import resample_poly
from scipy.io import wavfile
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/k.onnx','/home/claude/tts/v.bin');R=48000
HK=[(0,"This engine is about to *destroy your hearing.",.15),(1,"Cover your ears, and the rumble goes *straight through.",.15),(2,"Block out everything, and you miss the *alarm.",.2),(3,"So how did anyone ever *delete a noise?",1.05)]
L=[(0,"It's nineteen seventy eight.",.05),(0,"You're an engineer on an eight hour *flight.",.15),(1,"You put on headphones",.02),(1,"but the *engines drown the music.",.15),(2,"So you turn it *up.",.08),(2,"Now your ears *hurt.",.2),
(3,"So you pack the cups with *foam.",.05),(3,"It stops the *high sounds.",.15),(4,"But the deep *rumble walks right through.",.25),(5,"Sound is just air",.02),(5,"*pushing and pulling.",.15),(5,"So what if you push *back?",.2),
(6,"You hang a tiny *mic inside the cup.",.05),(6,"It hears the rumble.",.12),(7,"A circuit flips it *upside down",.02),(7,"and the speaker plays it back.",.15),(8,"Push meets pull",.03),(8,"and the noise is *gone.",1.2),
(9,"But if you're a split second *late",.02),(9,"the waves add up",.03),(9,"and it gets *louder.",.55),(10,"So you make it react in a *fraction of a millisecond.",.2),(11,"But now the mic hears its own speaker",.03),(11,"and it *screams.",.6),
(12,"So you let it chase only the *low notes",.05),(12,"and the foam handles the rest.",.25),(13,"Eight years later, two pilots try to fly around the *world",.02),(13,"without landing.",.15),(14,"*Nine days beside an engine",.02),(14,"loud enough to ruin their hearing.",.15),
(15,"They wear your *prototype.",.12),(15,"And they *make it.",.3),(16,"Today, it fits in your *pocket.",.25),(17,"And the silence you hear?",.12),(17,"It's still *two noises, fighting.",1.0)]
t=.05;parts=[];words=[];cl={};sub=[];HT=None
for c,tx,p in [(100+a,b,d) for a,b,d in HK]+L:
    if c==0 and HT is None:HT=t-.08
    sub.append((c,t));cl.setdefault(c,t);a,_=k.create(tx.replace('*',''),voice='am_michael',speed=1.12,lang='en-us')
    i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-200):i[-1]+700];a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.18
    d=len(a)/24000;ws=tx.split();w=np.array([len(re.sub(r'\W','',x))+1.6 for x in ws]);e=np.r_[0,np.cumsum(w)/w.sum()]*d
    for j,x in enumerate(ws):words.append((t+e[j],t+e[j+1],re.sub(r'[*.,?]','',x),'*' in x))
    parts.append((t,resample_poly(a,2,1)));t+=d+p
N=int(t*R);v=np.zeros(N)
for s,a in parts:
    i=int(s*R);a=a[:N-i];v[i:i+len(a)]+=a
wavfile.write('vo.wav',R,v.astype('float32'))
json.dump({'H':HT,'K':[cl[100+i] for i in range(4)],'T':[cl[i]-HT for i in range(18)]+[t-HT],'words':words,'sub':[(c,x-HT) for c,x in sub]},open('t.json','w'))
print('total',round(t,1),'hook',round(HT,2),[round(cl[i],1) for i in range(18)])
