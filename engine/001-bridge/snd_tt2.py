import numpy as np,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
J=json.load(open('t.json'));T=J['T'];R=48000;H=J['H'];K=J['K'];DUR=H+T[20];N=int(R*DUR);S21=[x for c,x in J['sub'] if c==21];S22=[x for c,x in J['sub'] if c==22];BOOM=S21[3]-.68;GEY=S22[1]+.25;rng=np.random.default_rng(2);sfx=np.zeros(N);mus=np.zeros(N)
_,vo=wavfile.read('vo.wav');vo=vo[:N].astype(float)
def tt(d):return np.arange(int(d*R))/R
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def ns(d,a,b):
    x=bp(rng.standard_normal(int(d*R)),a,b);return x/(x.std()+1e-9)*.25
def add(b,x,t,g):
    i=int((t+H)*R)
    if i<0:return
    if i<N:x=x[:N-i];b[i:i+len(x)]+=g*x
def env(x,a,r):
    n=len(x);k=np.ones(n);A=int(a*R);B=int(r*R);k[:A]=np.linspace(0,1,A);k[-B:]*=np.linspace(1,0,B);return x*k
def thud(f=70,d=.35):k=tt(d);return np.sin(2*np.pi*(f*k+30*(1-np.exp(-k*30))/30))*np.exp(-k*14)+.5*ns(d,80,900)*np.exp(-k*40)
def splash():k=tt(.5);return ns(.5,500,6000)*np.exp(-k*9)*np.minimum(1,k*80)
def clank(f=620):k=tt(.5);return sum(a*np.sin(2*np.pi*f*m*k)*np.exp(-k*d) for m,a,d in((1,.6,12),(2.76,.5,16),(5.4,.35,22)))+ns(.5,1500,7000)*np.exp(-k*60)
def whoosh(d=.7):k=tt(d);return ns(d,250,2500)*np.sin(np.pi*k/d)**2
def blub():k=tt(.12);return np.sin(2*np.pi*(260*k+2300*k*k))*np.exp(-k*26)
# ambience
add(sfx,env(ns(DUR,120,700),.3,.6),-H,.16)
for i in range(17):
    add(sfx,splash(),T[1]+i*.095+.34,.35)
    if i%2==0:add(sfx,thud(55),T[1]+i*.095+1.45,.35)
for j,t in enumerate([T[1]-.3,T[2],T[3]-.1,T[4]-.35,T[7]-.1,T[7]+1,T[9]-.2,T[9]+1,T[10]-.1,T[11]-.2,T[12]-.1,T[21]-.1,T[13],T[14]+.6,T[22]-.2,T[16]-.4,T[17],T[17]+1.4,T[18],T[19]-.25]):add(sfx,whoosh(),t,.32)
add(sfx,splash(),T[4]+.95,1.0);add(sfx,thud(45,.6),T[4]+1,.9);add(sfx,thud(42,.7),T[6]+.75,1.0)
add(sfx,env(ns(1.7,200,2200),.15,.5),T[6],.75)
for i in range(26):add(sfx,blub(),T[5]+rng.uniform(0,4.2),.16)
t=T[7]-.1
while t<T[9]+.2:
    add(sfx,thud(90,.18),t,.38 if t<T[7]+1.3 else .1);add(sfx,env(ns(.16,900,4000),.02,.1),t+.16,.2 if t<T[7]+1.3 else .04);t+=.36
add(sfx,env(ns(1.5,1500,9000),.02,1.0),T[9]+.15,.6);add(sfx,env(ns(1.7,200,2200),.3,.5),T[9]+.8,.6)
add(sfx,clank(420),T[10]+.1,.5)
for o in(.15,.75,1.35,2.2):add(sfx,clank(540+o*60),T[10]+.7+o,.42)
for ph in(0,.4,.7):
    k=np.ceil(T[11]*1.25+ph)
    while (k+.71-ph)/1.25<T[17]+.1:
        t=(k+.71-ph)/1.25
        if t>T[11]:
            w=.5 if t<T[12] or S21[0]<t<S21[1] or T[13]+.3<t<T[14] else .5 if T[16]<t else 0 if S21[1]<t<T[13]+.1 or t>GEY else .08
            add(sfx,clank(1500) if t>T[16]+.1 else thud(80,.16),t,w*(.6 if t>T[16]+.1 else 1))
        k+=1
for i in range(4):add(sfx,thud(50,.5),T[12]+.1+i*.6+.58,.85)
add(sfx,env(np.sin(2*np.pi*38*tt(1.8))+ns(1.8,50,160),.3,.6),T[13],.3)
for i in range(6):
    for o,g in((0,.9),(.17,.6)):add(sfx,thud(52,.22),T[14]+.2+i*.5+o,g)
for i in range(40):add(sfx,blub(),T[14]+1.2+rng.uniform(0,1.9),.2)
add(sfx,env(ns(2.5,2500,9000),.2,1.2),T[15]+.2,.22)
add(sfx,env(ns(2,120,1300),.3,.5),T[17]+.7,.6)
k=tt(.18)
for i in range(16):
    f=rng.uniform(2600,3800);add(sfx,np.sin(2*np.pi*(f*k+90*np.sin(2*np.pi*22*k)/22))*np.exp(-k*16)*np.minimum(1,k*90),T[18]+.2+rng.uniform(0,5),.05)
# boulder blast
add(sfx,env(ns(BOOM-S21[1]-.5,3000,9000),.1,.02),S21[1]+.5,.28)
k=tt(1.8);add(sfx,np.sin(2*np.pi*(46*k+14*(1-np.exp(-k*9))))*np.exp(-k*3.2)*1.3+ns(1.8,40,1400)*np.exp(-k*4)*2.2+ns(1.8,900,8000)*np.exp(-k*14)*1.6,BOOM,1.25)
for i in range(14):add(sfx,thud(130,.12),BOOM+.35+rng.uniform(0,.9),.25)
# blowout
d=S22[2]+1.7-GEY;add(sfx,env(ns(d,60,500)*1.2+ns(d,700,7000)*.9,.25,.4),GEY,.8);add(sfx,thud(40,.8),GEY,1.1);add(sfx,splash(),S22[2]+1.55,1)
# hook
k=tt(.9);z=-H
add(sfx,thud(150,.15),z+.3,.5);add(sfx,clank(300),z+.34,.3)
add(sfx,env(ns(.65,400,3500),.5,.05),z+.45,.5);add(sfx,splash(),z+1.1,1.5);add(sfx,thud(50,.5),z+1.1,1.3)
for i in range(34):add(sfx,blub(),z+1.3+rng.uniform(0,1.9),.2)
add(sfx,thud(42,.8),z+K[1]-.1,1.2);add(sfx,env(ns(K[2]-K[1],150,3000),.05,.2),z+K[1]-.1,.75)
add(sfx,thud(42,.8),z+K[2]-.1,1.2)
for i in range(5):
    for o,g in((0,1),(.16,.65)):add(sfx,thud(52,.22),z+K[2]+.1+i*.43+o,g)
for i in range(26):add(sfx,blub(),z+K[2]+.4+rng.uniform(0,1.6),.2)
add(sfx,thud(38,1.0),z+K[3]-.08,1.4)
k=tt(.62);add(sfx,env(np.sin(2*np.pi*(1500*k-900*k*k+60*np.sin(2*np.pi*17*k)/17))*.25+ns(.62,800,6000),.04,.03)[::-1],-.62,.6);add(sfx,thud(60,.4),0,1.1)
# low drone under hook
k=tt(K[3]);add(mus,env((np.sin(2*np.pi*55*k)+.6*np.sin(2*np.pi*82.4*k)+.35*np.sin(2*np.pi*58.3*k))*(.7+.3*np.sin(2*np.pi*2*k)),.05,.15),z,.4)
# music: minor pulse, brightens at the end
def pl(f,d=.45):k=tt(d);return (np.sin(2*np.pi*f*k)+.4*np.sin(4*np.pi*f*k)*np.exp(-k*9)+.2*np.sin(6*np.pi*f*k)*np.exp(-k*16))*np.exp(-k*7)*np.minimum(1,k*300)
b=60/108/2;ch=[[110,220,261.6,329.6],[87.3,174.6,220,261.6],[130.8,196,261.6,329.6],[98,196,246.9,293.7]];maj=[[130.8,261.6,329.6,392],[98,246.9,293.7,392],[110,261.6,329.6,440],[87.3,261.6,349.2,440]]
i=0
while i*b<T[20]-.5:
    t=i*b
    if not (T[14]+.6<t<T[15]-.1 or S21[2]-.1<t<BOOM+1.0):
        S=(maj if t>T[18]-.1 else ch)[(i//8)%4];add(mus,pl(S[[1,2,3,2,1,3,2,3][i%8]]),t,.16)
        if i%4==0:add(mus,pl(S[0],.9),t,.42)
        if i%2 and t>T[4]:add(mus,ns(.05,5000,12000)*np.exp(-tt(.05)*70),t,.16)
        if i%8==0:
            for f in S[1:]:k=tt(8*b);add(mus,np.sin(2*np.pi*f*k)*np.minimum(1,k/.3)*np.clip((8*b-k)/.4,0,1),t,.028)
    i+=1
a=np.convolve((abs(vo)>.01).astype(float),np.ones(9600)/9600,'same');a=np.clip(a*2,0,1)
mus[:]=0
m=vo*1.1+sfx*(.42-.31*a)+mus*(.85-.46*a);m=np.tanh(m*1.35)*.9
f=int(.35*R);m[-f:]*=np.linspace(1,0,f)
print('bed vs voice dB',20*np.log10((sfx*.11+mus*.39)[a>.9].std()/(vo*1.1)[a>.9].std()),'peak',abs(m).max())
wavfile.write('mix_tt2.wav',R,np.stack([m,m],1).astype('float32'))
