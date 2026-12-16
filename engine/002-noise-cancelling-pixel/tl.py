import numpy as np
BPM=140;BT=60/BPM;D=148*BT;FPS=30;k=.084
def sm(a,b,t):
    u=np.clip((np.asarray(t,float)-a)/(b-a),0,1);return u*u*(3-2*u)
def F(t):   # visible cycles per second; 100 = real speed
    t=np.asarray(t,float)
    lo=np.log10(BPM/120)
    e=2-(2-lo)*(sm(4.8,6.4,t)-.45*sm(49.8,52.3,t)-.55*sm(53.2,56.6,t))
    return 10**e
_n=int(D*4800)+1;_tt=np.arange(_n)/4800.;_ph=np.cumsum(F(_tt))/4800*2*np.pi
def phi(t): return np.interp(t,_tt,_ph)
SW=[(1.7,1),(3.3,0),(33.4,1),(62.6,0)]   # switch on/off
def on(t):
    t=np.asarray(t,float)
    return sm(1.7,1.78,t)-sm(3.3,3.38,t)+sm(33.4,34.4,t)-sm(62.6,62.68,t)
def delta(t): return np.pi*(sm(42.2,43.4,t)-sm(48.2,49.2,t))
def res(t): return 1-.93*on(t)*np.exp(1j*delta(t))
def dB(t): return 85+20*np.log10(np.abs(res(t)))
CAPS=[(6.3,10.0,"SOUND IS JUST AIR","GETTING PUSHED + PULLED"),(10.0,13.2,"YOUR EARDRUM","COPIES EVERY PUSH"),
(13.2,16.6,"FOAM STOPS","THE HIGH NOTES"),(16.6,20.2,"BUT A LOW RUMBLE","WALKS RIGHT THROUGH"),
(20.2,26.2,"SO A TINY MIC OUTSIDE","HEARS IT COMING"),(26.2,28.4,"A CHIP COPIES","THE WAVE"),
(28.4,33.2,"AND FLIPS IT INTO ITS","EXACT OPPOSITE"),(33.2,37.6,"NOISE PUSHES?","THE SPEAKER PULLS"),
(37.6,42.2,"ADD THEM TOGETHER:","NOTHING IS LEFT"),(42.2,48.2,"BUT 5 MS TOO LATE,","AND PUSH MEETS PUSH"),
(48.2,50.2,"BACK ON TIME...",""),(50.2,53.2,"NOW SPEED IT UP",""),(53.2,57.0,"100 TIMES A SECOND,","WITHOUT A BREAK"),
(57.4,62.5,"THAT SILENCE IS","TWO NOISES FIGHTING")]
STEPS=[(13.2,"1","FOAM"),(20.2,"2","MIC"),(26.2,"3","CHIP"),(33.4,"4","SPEAKER")]

def cut(t): return float(sm(3.7,4.7,t)-sm(57.6,58.7,t))   # 0 = whole headphones, 1 = cut open
CAPS[-1]=(58.2,62.5,"THAT SILENCE IS","TWO NOISES FIGHTING")
