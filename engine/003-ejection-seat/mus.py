import re
import numpy as np
src=open('../v6/mus.py').read()
pre=src[:src.index("ph=phi(t)")];mid=src[src.index("bq=lambda"):src.index("# beat grid")];inst=src[src.index("kick,drum,hat"):src.index("ROOT=")]
exec(pre);exec(mid);exec(inst)
ex=Z();wind=Z();calm=Z()
def SQ(m,u,g,pw=.5,dec=9):          # dark detuned pluck instead of the chip sound
    u=u*1.5;q,e=env(u,.006);fr=440*2**((m-12-69)/12);x=sum(np.sin(2*np.pi*h*fr*d*q+h*d*7)/h for h in range(1,12) for d in(.994,1.,1.007))/1.8
    return g*1.25*e*(lo(x,900+500*(dec<8))+.25*lo(x,2600))*np.exp(-q*dec*.7)
# D minor, 150 BPM, darker and more urgent
ROOT=[26,26,22,21];CH=[(62,65,69),(62,65,69),(58,62,65),(57,61,64)]
MEL={0:74,2:74,3:77,6:76,8:74,11:69,14:72, 16:74,18:74,19:77,22:81,24:79,27:77,30:76, 32:77,34:77,35:74,38:70,40:74,43:77,46:79, 48:76,51:73,54:69,56:73,59:76,62:81}
NB=160
def sec(s):
    return ('hook' if s<4.8 else 'rew' if s<6.4 else 'a' if s<14.4 else 'b' if s<20.8 else 'c' if s<27.2 else 'd' if s<38.4 else 'e' if s<44.8 else 'f' if s<51.2 else 'g' if s<56 else 'h' if s<60 else 'hook')
for b in range(NB):
    s=b*BT;x=sec(s+.001);bar=(b//4)%4;bt=b%4
    full=x in('hook','d','h');med=x in('c','e');
    if full or med or x=='b' or (x=='a' and s>=8) or (x=='g' and bt in(0,)):add(kick,s,K(.95 if full or med else .75))
    if full and b%4==3:add(kick,s+BT/2,K(.7))
    if bt in(1,3) and (full or med or (x=='b')):add(drum,s,CL(.5 if full else .35))
    for h in range(4):
        ss=s+h*BT/4
        if full:add(hat,ss,HH((.28,.12,.36,.15)[h],.09 if h==2 else .04))
        elif med or x=='b':add(hat,ss,HH((.2,.08,.28,.1)[h]))
        elif x in('a','g') and h==2:add(hat,ss,HH(.18))
        if x in('a','b','c','d','e','h','hook','g'):
            if h==0 and x!='a':pass
            else:
                m=ROOT[bar]+12+(12 if h==3 and bt%2 else 0);add(bass,ss,SAW(m,BT/4*.95,.5 if x!='g' else .3,1000 if full else 520))
        if x in('b','c','d','e','h','hook'):
            q=b*4+h;add(arp,ss,SQ(CH[bar][(q*2)%3]+12*((q//3)%2),BT/4*1.2,.12 if x!='b' else .08,.25,16))
        q=(b%16)*4+h
        if full and q in MEL:add(lead,ss,SQ(MEL[q]+(12 if x=='h' else 0)*0+12,BT*.62,.17,.5,5))
    if x in('f',) :
        if bt%2==0:add(calm,s,SQ(CH[bar][(b//2)%3]+12,.9,.10,.5,4))
        if bt==0:
            for no in CH[bar]:
                q,e=env(1.6,.2);add(calm,s,.05*e*sum(np.sin(2*np.pi*440*2**((no-69)/12)*w*q)/w for w in(1,2,3)))
    if x=='g' and bt==2:add(calm,s,SQ(CH[bar][(b//2)%3]+12,.5,.08,.25,7))
# effects
def boomx(s,g,u=2.4,lowf=70):
    q,e=env(u);w=rg.normal(0,1,len(q));y=lo(w,900)*np.exp(-q*2.6)*1.6+bq(w,900,5000)*np.exp(-q*9)*.8;p=2*np.pi*np.cumsum(38+lowf*np.exp(-q*7))/R
    add(ex,s,g*np.tanh(1.8*(y+1.1*np.sin(p)*np.exp(-q*2.4)))*e)
def whoosh(s,u,g,a,b,up=True):
    q,e=env(u,.02);w=rg.normal(0,1,len(q));v=q/u;y=bq(w,a,b)*(v**1.5 if up else np.exp(-v*3));add(fx,s,g*y*e)
def blip(s,fr,g=.08,u=.08):
    q,e=env(max(u,.06),.002);f2=fr if fr<900 else fr/2
    add(fx,s,g*.9*e*(np.sin(2*np.pi*f2*q)+.4*np.sin(2*np.pi*2.01*f2*q))*np.exp(-q*30))
def clank(s,g=.25):
    q,e=env(.35);add(fx,s,g*e*sum(np.sin(2*np.pi*f*q)*np.exp(-q*d) for f,d in((1870,18),(2730,24),(4110,30)))/2)
def flap(s,g=.4):
    for i in range(7):
        q,e=env(.07);add(fx,s+i*.075,g*(.5+.5*i/6)*e*bq(rg.normal(0,1,len(q)),250,2200)*np.exp(-q*40))
    q,e=env(.5);add(fx,s+.5,g*1.2*e*lo(rg.normal(0,1,len(q)),700)*np.exp(-q*9)*2)
def rocket(s,u,g):
    q,e=env(u,.03);w=rg.normal(0,1,len(q));add(ex,s,g*e*(lo(w,500)*1.6+bq(w,700,3500)*.5)*(.8+.2*np.sin(2*np.pi*31*q))*np.minimum(1,(u-q)/.3))
boomx(.4,.75);boomx(2.8,.95,2.2)
whoosh(1.73,.2,.3,600,4000);rocket(1.75,.6,.55);flap(3.6,.35)
q,e=env(1.55,.02);v=q/1.55;add(fx,4.82,.30*e*bq(rg.normal(0,1,len(q)),500,4500)*(.5+.5*np.sign(np.sin(2*np.pi*(14+30*v)*q)))+.06*e*np.sin(2*np.pi*np.cumsum(1400-900*v)/R))
boomx(6.4,.6,3)
for i in range(10):                                    # cockpit alarm
    blip(7.2+i*.8,880,.05,.12);blip(7.4+i*.8,660,.05,.12)
clank(13.6);clank(14.2,.35)
for i in range(8):blip(15.2+i*.3,1500+60*i,.05,.04)
boomx(17.6,.5,1.2,120);clank(17.65,.2);whoosh(17.6,2.5,.12,900,6000,False)
boomx(20.8,.85,2.0,140);rocket(21,2.6,.22)
for i in range(4):add(boom,24+i*.8,BOOM(.55))
rocket(27.2,5.6,.30)
whoosh(33.4,1.8,.18,400,3000)
boomx(36.8,1.0,3.0)
flap(38.8,.4);clank(41.7,.35);whoosh(42,1.4,.10,300,2000,False)
flap(46.0,.5);boomx(47.6,.28,1.0)
for i in range(6):blip(52.8+i*.07,900-90*i,.08,.06)
boomx(52.8,.3,.8)
for i,fr in enumerate((587,740,880,1175)):blip(56.4+i*.1,fr,.09,.16)
whoosh(58.6,1.4,.2,800,7000)
whoosh(60.53,.2,.3,600,4000);rocket(60.55,.6,.55);boomx(61.6,.95,2.2);flap(62.4,.35)
for s_ in (10.4,14.4,20.8,27.2,38.4,41.6):boomx(s_,.22,1.2,60);clank(s_,.10)
def rise(a,b,g):
    i=np.arange(int((b-a)*R))/R;u=i/(b-a);y=hp(rg.normal(0,1,len(i)),1500)*u**2.2*g+.2*g*u**2*np.sin(2*np.pi*np.cumsum(220*2**(u*2.2))/R);add(fx,a,y*np.minimum(1,(b-a-i)/.01))
rise(19.2,20.8,.14);rise(25.6,27.2,.14);rise(35.2,36.8,.16);rise(62.4,64,.10)
e_=E(t);wd=sm(44.5,50,t);wind=.035*lo(bq(rg.normal(0,1,n),250,1600),1600)*(1-wd*.8)*(1+.4*np.sin(2*np.pi*.6*t))
sub=.10*np.tanh(1.6*np.sin(2*np.pi*36.7*t)+.6*np.sin(2*np.pi*73.4*t))*(sm(6.4,7,t)-sm(20.7,20.8,t))
ke=lo(np.abs(kick),12);duck=1-.5*np.clip(ke/ke.max(),0,1)
bl=lo(np.abs(ex),6);duck2=1-.65*np.clip(bl/bl.max()*1.6,0,1)           # explosions push the music down
mus=duck2*(.9*kick+.8*drum+.75*hat+duck*(.58*bass+1.0*arp+lead+sub))+calm*1.3
mix=.85*mus+ex+fx+boom+wind
q=np.arange(int(.6*R))/R;ir=rg.normal(0,1,len(q))*np.exp(-q*8);ir/=np.sqrt((ir**2).sum())
sp=[fftconvolve(hp(lead+.6*arp+.4*drum+1.5*calm+.7*fx+.5*ex,450),np.roll(ir,j),'full')[:n] for j in(0,977)]
out=np.stack([mix+.2*s for s in sp],1);out=out-.40*np.stack([lo(out[:,0],105),lo(out[:,1],105)],1)
for ch in(0,1):out[:,ch]=sosfilt(butter(2,32,'high',fs=R,output='sos'),out[:,ch])
out=np.tanh(out*1.0);e=int(.003*R);out[:e]*=np.linspace(0,1,e)[:,None];out[-e:]*=np.linspace(1,0,e)[:,None];out*=.72/abs(out).max();wavfile.write('mix.wav',R,out.astype('float32'))
for a,b in((0,.39),(.4,1.6),(2.8,3.6),(6.4,10),(14.4,17.5),(21,27),(27.2,35),(36.8,38),(40,44),(48,51),(52,56),(56,60)):
    x=out[int(a*R):int(b*R),0];print(a,b,'rms',round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1))
