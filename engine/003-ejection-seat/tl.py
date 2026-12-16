import numpy as np
BPM=150;BT=.4;D=64.0;FPS=30
def sm(a,b,t):
    u=np.clip((np.asarray(t,float)-a)/(b-a),0,1);return u*u*(3-2*u)
# video time -> seconds since the handle was pulled
KE=[(0,-1.6),(4.8,3.2),(6.4,-1.14),(10.4,-.8),(13.2,-.14),(14.4,0),(15.2,.008),(17.6,.03),(20.8,.13),(24,.22),(27.2,.33),(31.2,.56),(35.2,.86),(36.8,1.2),(38.4,1.42),(41.6,1.74),(44.8,1.96),(48,2.4),(51.2,2.9),(60,4.3)]
KX,KY=map(np.array,zip(*KE))
def E(t):
    t=np.asarray(t,float);return np.where(t<60,np.interp(t,KX,KY),-.4+(t-60))
def rate(t):
    if t<4.79 or t>=60:return 1.
    t=min(t,59.97);return abs(float(E(t+.02)-E(t-.02)))/.04
BLOW=-1.2;BOOM=1.2
CAPS=[(6.6,10.4,"YOUR ENGINE JUST BLEW UP","YOU HAVE SECONDS"),(10.4,14.4,"YOU PULL THE HANDLE","BETWEEN YOUR KNEES"),
(14.4,17.6,"BUT THERE'S A ROOF","ABOVE YOUR HEAD"),(17.6,20.8,"SO TINY EXPLOSIVES","BLOW IT OFF FIRST"),
(20.8,24,"THEN A CHARGE GOES OFF","RIGHT UNDER YOUR SEAT"),(24,27.2,"14 G: FOR A MOMENT","YOU WEIGH OVER A TON"),
(27.2,31.2,"BUT NOW THE TAILS","ARE COMING AT YOU"),(31.2,35.2,"SO A ROCKET","LIFTS YOU OVER THEM"),
(35.2,38.4,"NOW YOU'RE TUMBLING","AT JET SPEED"),(38.4,41.6,"A TINY PARACHUTE","STOPS THE SPIN"),
(41.6,44.8,"THEN THE SEAT","LETS GO OF YOU"),(44.8,48,"AND THE REAL PARACHUTE","FINALLY OPENS"),
(48,51.2,"HANDLE TO PARACHUTE:","ABOUT 2.5 SECONDS"),(51.2,56,"THE PRICE?","YOUR SPINE GETS SQUASHED"),
(56,60,"BUT ONE SEAT MAKER ALONE","HAS SAVED 7,800+ LIVES"),(60.1,64,"AND ALL OF IT HAPPENS","BEFORE YOU FINISH THIS")]
STEPS=[(10.4,"1","HANDLE"),(14.4,"2","ROOF"),(20.8,"3","CHARGE"),(27.2,"4","ROCKET"),(38.4,"5","MINI CHUTE"),(41.6,"6","MAIN CHUTE")]
def G(e):
    e=np.asarray(e,float)
    return 1+13*(sm(.12,.16,e)-sm(.3,.36,e))+7*(sm(.3,.36,e)-sm(.70,.78,e))+4*(sm(1.46,1.54,e)-sm(1.62,1.74,e))+5*(sm(2.0,2.12,e)-sm(2.35,2.6,e))
