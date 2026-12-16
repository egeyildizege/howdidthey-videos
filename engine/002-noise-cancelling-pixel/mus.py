import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from tl import *
R=48000;n=int(D*R);t=np.arange(n)/R;rg=np.random.default_rng(1)
ph=phi(t);f=F(t);r=np.abs(res(t));d=delta(t)/np.pi
bq=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
lo=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=R,output='sos'),x)
hp=lambda x,a:sosfilt(butter(2,a,'high',fs=R,output='sos'),x)
Z=lambda:np.zeros(n)
def add(b,s,x):
    i=int(round(s*R))
    if i<0:x=x[-i:];i=0
    x=x[:max(0,n-i)];b[i:i+len(x)]+=x
env=lambda u,a=.002:(lambda q:(q,np.minimum(1,q/a)*np.minimum(1,(u-q)/.004)))(np.arange(int(u*R))/R)
# beat grid: every push on the eardrum in slow motion falls on a beat
c=np.floor((ph-k*122-np.pi)/(2*np.pi));ix=np.where(np.diff(c)>0)[0]
s0=[i/R for i in ix if 8<i/R<48];off=s0[0]%BT;print('grid',round(off,3),'drift ms',round(1000*(((s0[-1]-off+BT/2)%BT)-BT/2),1))
bars=lambda s:round((s-s0[0])/(4*BT))*4*BT+s0[0]
A0,DROP,LATE,FIX,SIL=bars(6.4),33.4,42.4,48.4,57.2
snap=lambda s:round((s-off)/BT)*BT+off
DROP,LATE,FIX,SIL=map(snap,(DROP,LATE,FIX,SIL));print('drop',DROP,LATE,FIX,SIL)
kick,drum,hat,bass,arp,lead,pad,boom,fx=[Z() for _ in range(9)]
def K(g=1):
    q,e=env(.26);p=2*np.pi*np.cumsum(50+190*np.exp(-q*42))/R;return g*e*(np.tanh(1.9*np.sin(p)*np.exp(-q*11))+.3*np.exp(-q*400)*rg.normal(0,1,len(q)))
def BOOM(g=1):
    q,e=env(1.1);p=2*np.pi*np.cumsum(46+120*np.exp(-q*9))/R;return g*e*(np.tanh(2.4*(np.sin(p)+.35*np.sin(2*p)+.15*np.sin(3*p))*np.exp(-q*3.2))+.35*bq(rg.normal(0,1,len(q)),300,2500)*np.exp(-q*9))
def CL(g=1):
    q,e=env(.2);return g*e*bq(rg.normal(0,1,len(q)),900,5500)*(np.exp(-q*24)+.6*np.exp(-((q-.012)*300)**2))
def HH(g=1,u=.05):
    q,e=env(u,.0008);return g*e*hp(rg.normal(0,1,len(q)),7000)*np.exp(-q*(4.5/u))
def SQ(m,u,g,pw=.5,dec=9):
    q,e=env(u);fr=440*2**((m-69)/12);x=np.where((q*fr)%1<pw,1.,-1.)-(2*pw-1);return g*e*x*np.exp(-q*dec)
def SAW(m,u,g,cut=700):
    q,e=env(u);fr=440*2**((m-69)/12);x=sum(np.sin(2*np.pi*h*fr*q)/h for h in range(1,14));return g*e*lo(x,cut)*np.exp(-q*3.5)
ROOT=[29,25,27,24]           # F  Db Eb C
CH=[(65,68,72),(65,68,73),(63,67,70),(64,67,72)]
MEL={0:72,3:75,6:72,8:77,11:75,14:72,16:73,19:72,22:68,24:72,27:70,30:68, 32:70,35:72,38:75,40:70,43:67,46:63, 48:72,51:70,54:67,56:64,59:67,62:70}
nb=int(D/BT)+2;g0=(off-s0[0])/BT
for j in range(-1,nb):
    s=off+j*BT;b=int(round((s-s0[0])/BT));bar=(b//4)%4;bt=b%4
    if s<-.01 and s+BT<0:continue
    hook=s<4.75;slow=4.75<=s<DROP-.01;main=DROP-.01<=s<LATE-.01;late=LATE-.01<=s<FIX-.01;build=FIX-.01<=s<SIL-.01;sil=SIL-.01<=s<62.5;end=s>=62.5
    lvl=0 if s<A0 else 1 if s<13.2 else 2 if s<20.2 else 3
    # kick
    if hook or main or build or end or (slow and lvl>=2) or (slow and lvl==1 and bt%2==1 and s>8): add(kick,s,K())
    if (slow and lvl>=3 and b%8==7) or (main and b%4==3): add(kick,s+BT/2,K(.7))
    if late and bt in(0,):add(kick,s,K())
    # clap
    if bt in(1,3) and (hook or main or build or end or(slow and lvl>=3)):add(drum,s,CL(.55))
    # hats
    for h in range(4):
        ss=s+h*BT/4
        if hook or main or end or build: add(hat,ss,HH((.30,.13,.38,.16)[h],.10 if h==2 else .045))
        elif slow and lvl>=2 or late: 
            if h%2==0 or lvl>=3:add(hat,ss,HH((.22,.09,.30,.11)[h]))
        elif slow and lvl==1 and h==2:add(hat,ss,HH(.2))
    # bass, eighths
    if not sil and not(slow and lvl==0):
        for h in range(4):
            if late and h%2:continue
            if h==0 and not late and lvl>=2:continue      # leaves room for the kick
            m=ROOT[bar]+12+(12 if h==3 and bt%2 else 0)+(1 if late and h==2 else 0)
            add(bass,s+h*BT/4,SAW(m,BT/4*.95,.5,900 if (main or build or hook or end) else 420 if not late else 1500))
    # arp, sixteenths
    if (slow and lvl>=3) or main or build or hook or end:
        for h in range(4):
            q=(b*4+h);no=CH[bar][(q*2)%3]+12*((q//3)%2);add(arp,s+h*BT/4,SQ(no,BT/4*1.2,.15,.25,16))
    # lead
    if main or build or hook or end:
        for h in range(4):
            q=(b%16)*4+h
            if q in MEL:add(lead,s+h*BT/4,SQ(MEL[q]+12,BT*.62,.17,.5,5))
    # quiet ending: just a soft pluck
    if sil and s>SIL+2*BT and bt%2==0:add(pad,s,SQ(CH[bar][(b//2)%3]+12,.8,.06,.5,5))
# booms = the noise itself
for i in ix:
    s=i/R;w=1-np.clip((np.log2(f[i])-1)/(np.log2(9)-1),0,1)
    if w>.02 and r[i]>.3:add(boom,s,BOOM(.62*w*min(1.25,r[i])))
# engine noise, real speed
w=np.clip((np.log2(f)-np.log2(7))/(np.log2(30)-np.log2(7)),0,1)
dr=sum(a*np.sin(h*ph+p) for h,a,p in((1,1,0),(2,.75,.4),(3,.5,1.1),(4,.35,2),(5,.2,.5),(6,.16,1.7)))
eng=(.11*dr+.10*bq(rg.normal(0,1,n),300,2400)*np.clip((f-20)/80,0,1))*w*np.where(r>.5,r,r**1.2)
# sub drone under slow motion
sub=Z()+np.tanh(1.6*np.sin(2*np.pi*43.65*t)+.5*np.sin(2*np.pi*87.3*t))*.12*sm(5.6,7,t)*(1-sm(DROP-.1,DROP,t))+np.tanh(2*np.sin(2*np.pi*46.2*t)*(1+.4*np.sin(2*np.pi*4.67*t)))*.12*(sm(LATE,LATE+.2,t)-sm(FIX-.2,FIX,t))
def rise(a,b,g):
    i=np.arange(int((b-a)*R))/R;u=i/(b-a);x=rg.normal(0,1,len(i));y=hp(x,1500)*u**2.2*g+.05*g*4*u**2*np.sin(2*np.pi*np.cumsum(220*2**(u*2.2))/R);add(fx,a,y*np.minimum(1,(b-a-i)/.01))
rise(DROP-4*BT,DROP,.16);rise(FIX+4*BT,SIL,.13);rise(61.7,62.6,.1)
j=0
while SIL-8*BT+j*BT/4<SIL-.01:
    if j>=16 or j%2==0:add(drum,SIL-8*BT+j*BT/4,CL(.12+.35*j/32))
    j+=1
def crash(s,g=.28):
    q,e=env(1.4);add(fx,s,g*e*hp(rg.normal(0,1,len(q)),3500)*np.exp(-q*3.4))
crash(DROP);crash(FIX,.2)
def blip(s,fr,g=.05,u=.035):
    q,e=env(u);add(fx,s,g*e*np.sign(np.sin(2*np.pi*fr*q))*np.exp(-q*60))
for s,up in SW:
    for dt,fr in((0,1900 if up else 1300),(.035,900 if up else 650)):
        q,e=env(.03,.0005);add(fx,s+dt,.4*e*(rg.normal(0,.5,len(q))+np.sin(2*np.pi*fr*q))*np.exp(-q*220))
for s,_,_ in STEPS:blip(s+.1,698,.09,.07);blip(s+.18,1047,.09,.1)
for j_ in range(8):blip(29.5+j_*.12,1400*2**(-j_/4),.08,.1)
for j_,fr in enumerate((523,784,1047)):blip(39.75+j_*.07,fr,.09,.2)
q,e=env(.95,.05);add(fx,3.72,.22*e*bq(rg.normal(0,1,len(q)),2200,6500)*(.6+.4*np.sign(np.sin(2*np.pi*46*q))))     # saw
q,e=env(.95,.05);add(fx,57.7,.05*e*bq(rg.normal(0,1,len(q)),1200,4000))
# the noise buries the music: dull while it is loud, clear once it is cancelled
mus=.95*kick+.8*drum+.8*hat+.62*bass+arp+lead
kt=np.ones(n);ke=np.abs(kick);ke=lo(ke,12);duck=1-.55*np.clip(ke/max(ke.max(),1e-9),0,1)
mus=.95*kick+.8*drum+.75*hat+duck*(.62*bass+1.0*arp+1.0*lead)
clear=on(t)*(1-sm(LATE,LATE+.15,t)+sm(FIX-.1,FIX,t))
inslow=sm(5,7,t)*(1-sm(DROP-.05,DROP,t))
dull=lo(mus,650)
hk=(1-sm(4.7,4.9,t))+sm(62.55,62.6,t)
mix=clear*mus+(1-clear)*(hk*.75*dull+inslow*(.8*mus+.35*arp+.25*hat)+ (1-hk)*(1-inslow)*.75*lo(mus,1800))
mix=mix+duck*(sub)+boom+1.0*eng+fx+pad
# small room on the tuned parts
q=np.arange(int(.5*R))/R;ir=rg.normal(0,1,len(q))*np.exp(-q*11);ir/=np.sqrt((ir**2).sum())
sp=[fftconvolve(hp(clear*(lead+.6*arp+.5*drum)+2*pad,500),np.roll(ir,j)*(1+.0*j),'full')[:n] for j in(0,977)]
out=np.stack([mix+.22*s for s in sp],1)
for ch in(0,1):out[:,ch]=sosfilt(butter(2,32,'high',fs=R,output='sos'),out[:,ch])
out=out-.42*np.stack([lo(out[:,0],105),lo(out[:,1],105)],1);out=np.tanh(out*1.0);e=int(.003*R);out[:e]*=np.linspace(0,1,e)[:,None];out[-e:]*=np.linspace(1,0,e)[:,None]
out*=.66/abs(out).max();wavfile.write('mix.wav',R,out.astype('float32'))
for a,b in((0,1.6),(1.9,3.2),(3.5,4.6),(7,13),(14,20),(21,33),(34,42),(43,48),(50,57),(57.6,62.4),(62.7,63.4)):
    x=out[int(a*R):int(b*R),0];print(a,b,'rms',round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1))
