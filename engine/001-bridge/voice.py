import numpy as np,json,re
from scipy.signal import resample_poly
from scipy.io import wavfile
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/k.onnx','/home/claude/tts/v.bin');R=48000
# (clause id, text, pause after)  * marks yellow keywords
L=[(0,"Day one. You need a *bridge tower",.02),(0,"in the middle of a *river.",.15),(1,"So you drop in tons of *stone.",.12),(2,"But the mud just *swallows it.",.15),
(3,"The *solid rock is buried way down here.",.2),(4,"So you build a giant box",.03),(4,"with *no bottom.",.12),(5,"And you *sink it.",.15),(6,"But the river *floods in.",.2),
(7,"So you pump in *air",.03),(7,"until it pushes the *water back out.",.15),(8,"Now you can stand on the bottom of a river",.02),(8,"completely *dry.",.25),
(9,"But open the *hatch",.02),(9,"and the air escapes",.02),(9,"and the water comes *back.",.18),(10,"So you add an *airlock.",.1),(10,"Two doors",.02),(10,"*never open at the same time.",.2),
(11,"Then you *dig.",.1),(11,"And as you dig, the box *sinks.",.12),(12,"You stack the tower on top",.02),(12,"and its *weight pushes you deeper.",.2),
(21,"Then you hit a *boulder, too big to dig.",.12),(21,"So you drill it, pack it with powder",.02),(21,"and blow it *up.",.75),(21,"Yes. *Under a river.",.2),
(13,"But at *thirty three feet",.02),(13,"the pressure has *doubled.",.15),(14,"Climb out too *fast",.02),(14,"and your blood *bubbles like an open soda.",.2),
(15,"So you wait in the airlock",.02),(15,"while the pressure drops *slowly.",.25),(22,"But pump in too *much air",.02),(22,"and it bursts out under the edge.",.1),(22,"The river shoots up like a *geyser.",.3),
(16,"Finally, you hit solid *rock.",.2),(17,"You climb out",.02),(17,"and fill the whole box with *concrete.",.3),
(18,"And a *hundred years later?",.12),(18,"The box you stood in is *still down there",.1),(19,"*holding up the bridge.",.9)]
HK=[(0,"You're building a *bridge.",.05),(0,"One slip, and the river *swallows you.",.2),(1,"One leak, and you *drown at the bottom.",.2),(2,"Come up too fast, and your blood *bubbles.",.2),(3,"So how did anyone ever build *this?",1.05)]
t=.05;parts=[];words=[];cl={};sub=[];HT=None
for c,tx,p in [(100+a,b,d) for a,b,d in HK]+L:
    if c==0 and HT is None:HT=t-.08
    sub.append((c,t))
    cl.setdefault(c,t);a,_=k.create(tx.replace('*',''),voice='am_michael',speed=1.14,lang='en-us')
    i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-200):i[-1]+700];a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.18
    d=len(a)/24000;ws=tx.split();w=np.array([len(re.sub(r'\W','',x))+1.6 for x in ws]);e=np.r_[0,np.cumsum(w)/w.sum()]*d
    for j,x in enumerate(ws):words.append((t+e[j],t+e[j+1],re.sub(r'[*.,?]','',x),'*' in x))
    parts.append((t,resample_poly(a,2,1)));t+=d+p
N=int(t*R);v=np.zeros(N)
for s,a in parts:
    i=int(s*R);a=a[:N-i];v[i:i+len(a)]+=a
wavfile.write('vo.wav',R,v.astype('float32'));H=HT
json.dump({'H':H,'K':[cl[100+i] for i in range(4)],'T':[cl[i]-H for i in range(20)]+[t-H,cl[21]-H,cl[22]-H],'words':words,'sub':[(c,x-H) for c,x in sub]},open('t.json','w'))
print('total',t,'hook',H,[round(cl[100+i],2) for i in range(4)],cl[21],cl[13],cl[22],cl[16])
