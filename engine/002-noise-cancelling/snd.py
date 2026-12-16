import numpy as np,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
J=json.load(open('t.json'));T=J['T'];H=J['H'];K=J['K'];R=48000;DUR=H+T[18];N=int(R*DUR);rng=np.random.default_rng(3);t=np.arange(N)/R-H
S=lambda n:[x for c,x in J['sub'] if c==n]
_,vo=wavfile.read('vo.wav');vo=np.pad(vo.astype(float),(0,max(0,N-len(vo))))[:N];sfx=np.zeros(N)
def tt(d):return np.arange(int(d*R))/R
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def ns(d,a,b):x=bp(rng.standard_normal(int(d*R)),a,b);return x/(x.std()+1e-9)*.25
def add(x,at,g):
    i=int((at+H)*R)
    if 0<=i<N:x=x[:N-i];sfx[i:i+len(x)]+=g*x
def env(x,a,r):
    k=np.ones(len(x));A=int(a*R);B=int(r*R);k[:A]=np.linspace(0,1,A);k[-B:]*=np.linspace(1,0,B);return x*k
def whoosh(d=.7):k=tt(d);return ns(d,250,2500)*np.sin(np.pi*k/d)**2
def thud(f=70,d=.35):k=tt(d);return np.sin(2*np.pi*(f*k+1-np.exp(-k*30)))*np.exp(-k*14)+.4*ns(d,80,900)*np.exp(-k*40)
def clk(f=900):k=tt(.2);return np.sin(2*np.pi*f*k)*np.exp(-k*40)+.5*ns(.2,1500,7000)*np.exp(-k*70)
def blip(f):k=tt(.3);return np.sin(2*np.pi*f*k)*np.exp(-k*12)*np.minimum(1,k*300)
i=np.arange(N+R)/R;n=bp(rng.standard_normal(N+R),90,520);n/=n.std();n+=.8*np.sin(2*np.pi*112*i)+.55*np.sin(2*np.pi*224*i)+.35*np.sin(2*np.pi*338*i);n=n[R:]/n.std()*.2
hiss=ns(DUR,900,5000);hiss=np.pad(hiss,(0,max(0,N-len(hiss))))[:N]
g=.85;gone=S(8)[1]
ev=np.interp(t,[-H,K[1]-H,K[1]-H+.1,K[2]-H,K[2]-H+.1,K[3]-H-.1,K[3]-H+.5,-.6,0,.2,T[1],T[2],T[3],gone-.1,gone+.45,S(9)[0]+.2,S(9)[0]+1.1,S(9)[2]+.2,T[10]-.1,T[10]+1.5,T[13]-.2,T[13]+.2,T[14],T[15]-.1,T[15]+.5,T[16]-.1,T[16]+.2,T[17]-.1,T[17]+.6,T[18]-1,T[18]-.3,T[18]],
 [1.5,1.5,.8,.9,.35,.35,0,0,0,.45,.7,.8,.6,.75,0,0,.9,1.6,1.8,0,0,.8,1.1,1.2,.35,.35,.4,.35,0,0,.5,.9])
hs=np.interp(t,[0,.2,T[3]+.6,T[3]+1.3],[0,.12,.12,0])
for w in(K[1]-H-.1,K[2]-H-.1,0,T[1]+.4,T[2],T[3]-.1,T[4],T[5]-.1,S(5)[2]-.1,T[7]-.1,T[9]+.3,T[13]-.3,T[16]-.3,T[17]+.2):add(whoosh(),w,.3)
for k in range(5):add(blip(980 if k%2 else 740),K[2]-H+.15+k*.36,.22)
add(thud(45,.8),K[3]-H-.08,.8);k=tt(.6);add(env(ns(.6,800,6000),.04,.03)[::-1],-.62,.5);add(thud(60,.4),0,.6)
for j in range(9):add(thud(150,.12),T[3]+.4+j*.06,.22)
add(clk(1400),T[6]+.65,.4);add(clk(500),T[7]+.45,.5);add(thud(80,.2),T[7]+.45,.4);add(clk(1000),S(7)[1]+.4,.4)
d=T[12]+.2-S(11)[1];k=tt(d);f=900+700*np.minimum(1,k/.6);add(env(np.sin(2*np.pi*np.cumsum(f)/R+.6*np.sin(2*np.pi*31*k)),.15,.12),S(11)[1]+.1,.13)
for j,nn in enumerate((523,659,784)):add(blip(nn),S(15)[1]+.35+j*.1,.16)
a=np.convolve((abs(vo)>.01).astype(float),np.ones(9600)/9600,'same');a=np.clip(a*2,0,1)
bed=n*ev*(.55-.40*a)+hiss*hs*(.5-.3*a)+sfx*(.5-.28*a)
m=vo*1.12+bed;m=np.tanh(m*1.35)*.86;m[-int(.12*R):]*=np.linspace(1,0,int(.12*R))
q=(t>gone+1.5)&(t<S(9)[0]-.15);print('bed under voice dB',20*np.log10(bed[a>.9].std()/(vo*1.12)[a>.9].std()),'gap rms dB',20*np.log10(m[q].std()+1e-9),'peak',abs(m).max())
wavfile.write('mix.wav',R,np.stack([m,m],1).astype('float32'))
