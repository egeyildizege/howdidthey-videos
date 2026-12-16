from px import *
from tl import *
from PIL import Image
NM={'HANDLE':'HANDLE','ROOF':'CANOPY','CHARGE':'CHARGE','ROCKET':'ROCKET','MINI CHUTE':'MINI CHUTE','MAIN CHUTE':'MAIN CHUTE'}
CP=[(a,b,"BUT THE CANOPY IS" if 'ROOF' in c else c,d) for a,b,c,d in CAPS]
LB=[(7.2,8.8,'ENGINE','engine','ff7a2b',(180,150)),(11.2,14.2,'HANDLE','handle','ffe25a',(170,262)),(15,17.4,'CANOPY','canopy','8ff0ff',(190,100)),(17.8,19.4,'EXPLOSIVES','bolts','ff4fa8',(10,272)),
(21.4,23.9,'CHARGE','charge','ffe25a',(10,268)),(28.0,31.2,'TAILS','tail','ff7a2b',(212,140)),(31.6,33.9,'ROCKET','rocket','ffe25a',(190,130)),(39.2,41.4,'MINI CHUTE','drogue','ffe25a',(14,110)),(42.6,44.6,'SEAT','seat','cfcfe8',(200,264))]
def grade(im,t,n):
    a=np.asarray(im,np.float32);l=a.mean(2,keepdims=True);a=np.clip(l+(a-l)*1.22,0,255);a=np.clip((a-128)*1.06+128,0,255)
    if 4.8<t<6.4:
        g=np.random.default_rng(n)
        for y in range(H):
            if (y+int(t*900))%61<8:a[y]=np.roll(a[y],int(g.integers(-16,16)),0)*.85+36
    v=np.clip(a+BAY*.85,0,255).astype(np.int32)>>3
    return LUT[v[...,0]*1024+v[...,1]*32+v[...,2]].copy()
def big(a,s,y,cc,z=16):
    x=(W-len(s)*z)/2
    for dx,dy in((-2,0),(2,0),(0,-2),(0,2),(2,2),(-2,-2)):text(a,s,x+dx,y+dy,'0b0a14',z)
    text(a,s,x,y,cc,z)
def mark(a,x,y):
    s='@HOWDIDTHEY1'
    for dx,dy in((-1,0),(1,0),(0,-1),(0,1)):text(a,s,x+dx,y+dy,'0b0a14')
    text(a,s,x,y,'f7f6ff')
def hud(a,t,p,n):
    e=float(E(t));g=float(G(e));ra=rate(t);rng=np.random.default_rng(n)
    for t0,t1,s,k,cc,at in LB:
        if t0<t<t1:
            x,y=p[k];x=int(np.clip(x,-20,W+20));y=int(np.clip(y,-20,H+20));w=len(s)*8+7;bx=min(max(at[0],4),W-w-5);by=at[1];m=(int(np.clip(x,bx+4,bx+w-4)),by+(14 if y>by else 0))
            for wd,c2 in((3,'0b0a14'),(1,cc)):cv2.line(a,m,(x,y),RGB(c2),wd)
            cv2.circle(a,(x,y),3,RGB(cc),-1);cv2.circle(a,(x,y),4,RGB('0b0a14'),1);box(a,bx,by,w,14,cc);text(a,s[:int((t-t0)*40)+1],bx+4,by+3,cc)
    if 51.8<t<55.9:
        u=float(sm(51.8,52.2,t)-sm(55.6,55.9,t));X0=int(270-u*120);box(a,X0,92,112,220,'8ff0ff')
        if u>.98:
            q=float(sm(52.8,53.1,t));text(a,'SPINE',X0+36,98,'8ff0ff');gap=18.5-2.8*q;yb=276
            for i in range(9):
                v_=i/8;y=int(yb-i*gap);x=int(X0+58+7*math.sin(v_*5.2+.4));w=int(15-5*v_);d=int(4-2*q)
                cv2.fillPoly(a,[np.array([[x-w-2,y-9],[x-w-13,y-4],[x-w-12,y],[x-w-2,y-3]])],RGB('b09a78'));cv2.polylines(a,[np.array([[x-w-2,y-9],[x-w-13,y-4],[x-w-12,y],[x-w-2,y-3]])],True,RGB('0b0a14'),1)
                if i<8:cv2.rectangle(a,(x-w+2,y-10-d),(x+w-2,y-10),RGB('d93b34' if q>.4 else '3fc3e6'),-1)
                cv2.rectangle(a,(x-w,y-10),(x+w,y),RGB('efe2bd'),-1);cv2.rectangle(a,(x-w,y-2),(x+w,y),RGB('d8c79c'),-1);cv2.rectangle(a,(x-w,y-10),(x+w,y),RGB('0b0a14'),1)
            y0=int(yb-8*18.5-12);yt=int(yb-8*gap-12)
            if q>.2:
                a[y0,X0+30:X0+104:3]=RGB('8a89bd');cv2.arrowedLine(a,(X0+98,y0),(X0+98,yt),RGB('ffe25a'),1,tipLength=.35)
            if t>53.4:text(a,'UP TO 1 IN',X0+16,286,'ffe25a');text(a,'SHORTER',X0+28,298,'ffe25a')
    N=1/max(ra,1e-6);rew=4.8<t<6.4;s='REWIND <<' if rew else 'REAL SPEED' if N<1.2 else f'SLOW-MO 1/{N:.0f}';cc='ff4fa8' if rew else 'ff7a2b' if N<1.2 else '8ff0ff'
    if not 51.2<t<60:box(a,8,30,len(s)*8+7,13,cc);text(a,s,12,32,cc)
    s='FIRE!' if BLOW<e<BOOM else 'OK' if e<=BLOW else 'SAFE' if e>2.4 else 'FALLING';cc='d93b34' if s=='FIRE!' else '8cf07a' if s in('OK','SAFE') else 'ffb52e'
    if s!='FIRE!' or int(t*5)%3:box(a,W-15-len(s)*8,30,len(s)*8+7,13,cc);text(a,s,W-11-len(s)*8,32,cc)
    if t<4.75:box(a,24,50,222,46,'f7f6ff');text(a,'HOW DID THEY',39,56,'cfcfe8',16);text(a,'SURVIVE THIS?',31,76,'ffe25a',16)
    for t0,t1,l1,l2 in CP:
        if t0<t<t1:
            w=max(len(l1),len(l2))*8+9;m=int((t-t0)*(38 if t<60 else 17));box(a,(W-w)/2,52,w,26);text(a,l1[:m],(W-len(l1)*8)/2,56,'f7f6ff');text(a,l2[:max(0,m-len(l1))],(W-len(l2)*8)/2,67,'ffe25a')
    for t0,nm,s in STEPS:
        if t0<t<t0+2:
            s=NM[s];u=float(sm(t0,t0+.2,t)-sm(t0+1.75,t0+2,t));w=30+len(s)*16+6;x=-w-4+u*(w+12);box(a,x,294,w,21,'ffe25a');text(a,nm,x+5,297,'ffe25a',16);text(a,s,x+27,297,'f7f6ff',16)
    if (t>6.4 and not 51.2<t<60) or t<4.8:
        box(a,8,336,150,58,'6a6aa6');ee=max(0,min(e,2.5));text(a,'SINCE HANDLE',14,341,'8a89bd');text(a,f'{ee:.2f}',14,352,'8cf07a' if e>=2.45 else 'f7f6ff',24);text(a,'SEC',118,364,'8a89bd')
        cv2.rectangle(a,(14,382),(152,388),RGB('262552'),-1);cv2.rectangle(a,(14,382),(14+int(138*ee/2.5),388),RGB('8cf07a' if e>=2.45 else 'ffb52e'),-1)
        for m_ in(.03,.13,.33,1.46,1.76,2.0):a[380:391,14+int(138*m_/2.5)]=RGB('f7f6ff')
        gx,gy,gr=198,362,30;cv2.circle(a,(gx,gy),gr,RGB('0b0a14'),-1);cv2.circle(a,(gx,gy),gr,RGB('f7f6ff'),1);ang=lambda d:math.radians(150+d/20*240)
        for d in range(0,21,2):
            u=ang(d);q=[(int(gx+r_*math.cos(u)),int(gy+r_*math.sin(u))) for r_ in(gr-5,gr-2)];cv2.line(a,*q,RGB('d93b34' if d>=10 else 'f7f6ff'),1)
        gg=g+(rng.normal(0,.3) if g>1.5 else 0);cc='d93b34' if g>9 else 'ffb52e' if g>2 else '8cf07a';u=ang(gg);cv2.line(a,(gx,gy),(int(gx+(gr-7)*math.cos(u)),int(gy+(gr-7)*math.sin(u))),RGB(cc),2);cv2.circle(a,(gx,gy),2,RGB('f7f6ff'),-1)
        s=f'{min(g,14):.0f}';text(a,s,gx-len(s)*4,gy+9,cc);text(a,'G',gx-4,gy+18,'8a89bd')
        mark(a,10,322)
    else:mark(a,87,372)
    if 56.4<t<59.95:big(a,'7,800+',318,'8cf07a',24);big(a,'LIVES SAVED',346,'f7f6ff',16)
    return a
def full(im,p,t):
    n=int(round(t*30));return hud(grade(im,t,n),t,p,n)
