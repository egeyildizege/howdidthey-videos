import numpy as np,cairocffi as C,cv2,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont
from tl import *
W,H=270,480
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
PAL="0b0a14 14122a 1b1a3c 262552 343470 4a4a8c 6a6aa6 8a89bd a9a8d2 cfcfe8 f7f6ff efe2bd d8c79c b09a78 7a6858 ffe25a ffb52e ff7a2b d93b34 8f2438 4e1a33 e8938a c4666c 8ff0ff 3fc3e6 2a7fb0 ff4fa8 8cf07a 1f2f5e 5a2d4a".split()
P=np.array([[int(s[i:i+2],16) for i in(0,2,4)] for s in PAL],np.float32)
g=np.stack(np.meshgrid(*[np.arange(32)*8+4]*3,indexing='ij'),-1).reshape(-1,1,3).astype(np.float32)
LUT=P[(((g-P[None])*np.array([.55,.75,.45],np.float32)**.5)**2).sum(-1).argmin(1)].astype(np.uint8)
B=np.array([[0,2],[3,1]])
for _ in range(1):B=np.block([[4*B,4*B+2],[4*B+3,4*B+1]])
BAY=np.tile(((B+.5)/16-.5)*30,(H//4+1,W//4+1))[:H,:W,None]
ft={s:ImageFont.truetype('f.ttf',s) for s in(8,16,24)};_mc={}
def mask(s,z):
    if (s,z) not in _mc:
        w=int(ft[z].getlength(s))+1;im=Image.new('1',(max(w,1),z+2));d=ImageDraw.Draw(im);d.fontmode='1';d.text((0,1),s,font=ft[z],fill=1);_mc[s,z]=np.array(im)
    return _mc[s,z]
def RGB(c):return tuple(int(round(v*255)) for v in hx(c))
def text(a,s,x,y,c,z=8):
    m=mask(s,z);x=int(round(x));y=int(round(y));x0=max(0,-x);y0=max(0,-y);h=min(m.shape[0],H-y);w=min(m.shape[1],W-x)
    if h>y0 and w>x0:a[y+y0:y+h,x+x0:x+w][m[y0:h,x0:w]]=RGB(c)
def box(a,x,y,w,h,e='f7f6ff',f='0b0a14'):
    x,y,w,h=map(int,(x,y,w,h));cv2.rectangle(a,(x,y),(x+w,y+h),RGB(f),-1);cv2.rectangle(a,(x,y),(x+w,y+h),RGB(e),1)
rng=np.random.default_rng(4)
n1=430;OX=rng.uniform(-232,-104,n1);OY=rng.uniform(-165,165,n1);OS=rng.integers(2,5,n1)
n2=190;IX=rng.uniform(16,62,n2);IY=rng.uniform(-72,72,n2);n3=60
IX=np.r_[IX,rng.uniform(60,116,n3)];IY=np.r_[IY,rng.uniform(-12,12,n3)];IS=rng.integers(2,5,n2+n3)
def pinna(y): return np.where(abs(y)<15,200,np.where(abs(y)<58,40+abs(abs(y)-36)*.7,60))
keep=(IX<pinna(IY)-3)|(abs(IY)<13);IX,IY,IS=IX[keep],IY[keep],IS[keep]
FOAM=rng.uniform(0,1,(150,3))
WIDE=(232,-52,.365,0)
CAM=[(0,WIDE),(1.7,(232,-50,.385,-.02)),(3.5,(232,-50,.395,.02)),(4.9,(-5,0,.8,0)),(6.6,(-150,0,.82,0)),(9.8,(-140,0,.86,0)),(10.6,(70,0,1.35,0)),(13,(78,0,1.45,0)),
(14,(-70,-30,.95,.02)),(16.4,(-70,-30,1.0,0)),(17.4,(-15,0,.8,0)),(20,(-15,0,.8,0)),(21.2,(-85,-70,1.75,0)),(24.5,(-80,-72,1.8,.02)),(27,(-52,-55,1.75,0)),(28.3,(-48,-50,1.75,0)),(29.2,(-48,-36,1.45,0)),(32.8,(-48,-36,1.5,0)),(33.4,(-10,0,1.0,0)),
(34.6,(25,0,1.3,0)),(37.4,(28,0,1.35,0)),(38.6,(70,0,1.5,0)),(42,(74,0,1.6,0)),(43.4,(25,0,1.0,0)),(48,(20,0,1.05,0)),(50,(0,0,.85,0)),(53,(-20,0,.75,-.03)),(57.2,(0,0,.74,.02)),(59.2,(232,-50,.385,0)),(62.6,(232,-50,.40,0)),(63.43,WIDE)]
def cam(t):
    for (a,p),(b,q) in zip(CAM,CAM[1:]):
        if t<=b:
            u=float(sm(a,b,t));return [x+(y-x)*u for x,y in zip(p,q)]
    return list(CAM[-1][1])
def rr(c,x,y,w,h,r,rb=None):
    rb=r if rb is None else rb
    c.move_to(x+r,y);c.line_to(x+w-rb,y);c.arc(x+w-rb,y+rb,rb,-math.pi/2,0);c.line_to(x+w,y+h-rb);c.arc(x+w-rb,y+h-rb,rb,0,math.pi/2);c.line_to(x+r,y+h);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.line_to(x,y+r);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def lin(x0,y0,x1,y1,*s):
    g=C.LinearGradient(x0,y0,x1,y1)
    for i,c in enumerate(s):g.add_color_stop_rgb(i/(len(s)-1),*hx(c))
    return g
WIRE1=[(-92,-70),(-62,-70)];WIRE2=[(-34,-79),(-20,-79),(-20,-58),(-39,-58),(-39,-26)]
def along(pts,u):
    p=np.array(pts,float);d=np.hypot(*np.diff(p,axis=0).T);s=np.r_[0,np.cumsum(d)];q=u*s[-1];return np.interp(q,s,p[:,0]),np.interp(q,s,p[:,1])
def lw(c,w,z):c.set_line_width(max(w,1.05/z))
def frame(t):
    ph=float(phi(t));f=float(F(t));fast=f>12;R=complex(res(t));o=float(on(t));de=float(delta(t));cx,cy,z0,ro=cam(t);z=z0*.92
    r=abs(R);late=de/math.pi*o
    shake=(1.6 if fast else 0)*min(r,1)+(2.2*late if f<3 else 0);q=rng.uniform(-1,1,2)*shake*.5
    wo=lambda x:np.sin(k*x-ph); wi=lambda x:(R*np.exp(1j*(k*x-ph))).imag
    po=lambda x:-np.cos(k*x-ph); pi_=lambda x:-(R*np.exp(1j*(k*x-ph))).real
    S=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(S);c.set_antialias(C.ANTIALIAS_NONE)
    c.set_source(lin(0,0,0,H,'14122a','1f2f5e','14122a'));c.paint()
    c.translate(W/2+q[0],198+q[1]);c.scale(z,z);c.rotate(ro);c.translate(-cx,-cy)
    col=lambda s,a=1:c.set_source_rgba(*hx(s),a)
    ink=lambda w=1.4:(col('0b0a14'),lw(c,w,z),c.stroke())
    # cabin wall
    for i in range(-5,6):
        c.rectangle(i*96-34,-900,3,1800);col('1b1a3c');c.fill()
    for i in range(-3,6):
        rr(c,i*170-42,-250,84,124,32);c.set_source(lin(0,-250,0,-126,'2a7fb0','4a4a8c'));c.fill_preserve();col('343470');lw(c,5,z);c.stroke()
    c.rectangle(-900,230,1900,900);col('14122a');c.fill();c.rectangle(-900,230,1900,5);col('343470');c.fill()
    # engine
    c.save();c.translate(-292,0)
    c.rectangle(-200,-92,200,184);c.set_source(lin(0,-92,0,92,'a9a8d2','6a6aa6','343470'));c.fill_preserve();ink(2)
    c.save();c.scale(.42,1);c.arc(0,0,92,0,7);c.restore();col('cfcfe8');c.fill_preserve();ink(2)
    c.save();c.scale(.42,1);c.arc(0,0,80,0,7);c.restore();col('14122a');c.fill()
    sp=ph/6 if not fast else rng.uniform(0,7)
    for i in range(14):
        a=sp+i*math.tau/14;c.move_to(0,0);c.line_to(.42*78*math.cos(a),78*math.sin(a));c.line_to(.42*78*math.cos(a+.2),78*math.sin(a+.2));c.close_path();col('6a6aa6' if i%2 else '4a4a8c');c.fill()
    c.save();c.scale(.42,1);c.arc(0,0,20,0,7);c.restore();col('ff7a2b');c.fill_preserve();ink(1.5);c.restore()
    # pressure bands outside
    for x in range(-250,-96,4):
        p=float(po(x))
        if p>0 and not fast: c.rectangle(x,-170,4.2,340);col('ff7a2b',.30*p);c.fill()
    def parts(X,Y,SZ,disp,pr,A,calm):
        dx=A*disp;px=X+dx+np.sin(Y*1.7+t*1.3)*1.2;py=Y+np.cos(X*2.1+t*1.1)*1.2
        if fast: px=px+rng.normal(0,2.2,len(X))*A/9
        for x,y,s,p in zip(px,py,SZ,pr):
            s=s*1.05+.8*max(0,p)
            cc=('cfcfe8' if calm else ('ffe25a' if p>.85 else 'ffb52e' if p>.45 else 'ff7a2b' if p>0 else '6a6aa6' if p>-.5 else '4a4a8c'))
            c.rectangle(x-s/2,y-s/2,s,s);col(cc);c.fill_preserve() if s*z>2.6 else c.fill()
            if s*z>2.6:col('0b0a14');lw(c,.5,z);c.stroke()
    parts(OX,OY,OS,wo(OX),po(OX),9,False)
    if z<.6:parts(464-OX,OY,OS,-wo(OX),po(OX),9,False)
    # headband
    def band():
        for wd,cc in((34,'0b0a14'),(29,'d93b34'),(9,'e8938a')):
            c.move_to(-28,-120);c.curve_to(-44,-345,508,-345,492,-120);col(cc);lw(c,wd,z);c.stroke()
        for X in(-46,474):
            rr(c,X,-196,36,86,8);c.set_source(lin(X,0,X+36,0,'cfcfe8','8a89bd'));c.fill_preserve();ink(2)
    band()
    # depth + shell
    wob=float(wo(-95))*1.1
    rr(c,-85+wob,-148,110,284,58,14);c.set_source(lin(0,-148,0,136,'4a4a8c','262552'));c.fill_preserve();ink(2)
    rr(c,-97+wob,-137,112,274,60,10);c.set_source(lin(-97,-137,10,137,'efe2bd','efe2bd','d8c79c','b09a78'));c.fill_preserve();ink(2)
    rr(c,-74+wob,-114,86,228,44,4);c.set_source(lin(0,-114,0,114,'262552','343470','262552'));c.fill_preserve();ink(1.6)
    for a in (-100,-40,40,100):
        yy=a;c.arc(-86+wob if abs(a)<90 else -66+wob,yy if abs(a)<90 else math.copysign(122,a),3.6,0,7);col('343470');c.fill_preserve();ink(1)
    # shell edge lit by the noise
    e=max(0,float(po(-97)))
    if e>.2 or fast:
        rr(c,-97+wob,-137,112,274,60,10);c.save();c.clip_preserve();col('ffb52e' if e>.6 else 'ff7a2b',.9);lw(c,5*max(e,.4),z);c.stroke();c.restore()
    # cushions
    for s in(-1,1):
        y0=-136 if s<0 else 78
        rr(c,10,y0,54,58,16);c.set_source(lin(0,y0,0,y0+58,'d93b34','8f2438'));c.fill_preserve();ink(2)
        rr(c,17,y0+7,40,44,11);col('5a2d4a');c.fill_preserve();c.save();c.clip()
        for a,b,d in FOAM[:75]:
            c.rectangle(17+a*40,y0+7+b*44,1.6+d*2,1.6+d*2);col('c4666c');c.fill()
        c.restore()
    # front chamber
    c.rectangle(13,-78,49,156);c.set_source(lin(13,0,62,0,'343470','4a4a8c'));c.fill()
    if not fast:
        for x in range(13,62,4):
            p=float(pi_(x))
            if p>.05:c.rectangle(x,-78,4.2,156);col('ff7a2b' if p<1.2 else 'd93b34',min(.5,.30*p));c.fill()
    # head
    c.rectangle(160,180,144,130);col('c4666c');c.fill_preserve();ink(2)
    c.move_to(-76,1300);c.curve_to(-60,300,60,296,160,282);c.curve_to(190,320,274,320,304,282);c.curve_to(404,296,524,300,540,1300);c.close_path();c.set_source(lin(0,280,0,460,'3fc3e6','2a7fb0','262552'));c.fill_preserve();ink(2.4)
    c.move_to(62,-58)
    c.curve_to(50,-66,36,-52,40,-38);c.curve_to(42,-26,54,-30,60,-15);c.line_to(124,-15);c.line_to(124,15);c.line_to(60,15);c.curve_to(52,22,42,24,44,38);c.curve_to(46,52,56,60,62,56)
    c.line_to(62,100);c.curve_to(66,190,150,238,232,238);c.curve_to(314,238,398,190,402,100);c.line_to(402,-120);c.curve_to(398,-230,320,-262,232,-262);c.curve_to(144,-262,66,-230,62,-120);c.close_path()
    c.set_source(lin(40,0,420,0,'e8938a','e8938a','c4666c'));c.fill_preserve();ink(2.4)
    # hair
    c.move_to(60,-70);c.curve_to(56,-240,130,-276,232,-276);c.curve_to(334,-276,408,-240,404,-70);c.curve_to(384,-100,372,-130,340,-146);c.line_to(318,-112);c.line_to(286,-150);c.line_to(240,-116);c.line_to(206,-152);c.line_to(160,-118);c.line_to(136,-148);c.curve_to(96,-132,80,-100,60,-70);c.close_path()
    c.set_source(lin(0,-276,0,-70,'4e1a33','5a2d4a'));c.fill_preserve();ink(2.4)
    # face: hurts while noisy, relaxes when it is quiet
    hurt=r>.5;g=float(wo(150))*3*min(r,1.5)
    for s in(-1,1):
        X=250+s*62;Y=-62+(g if hurt else 0)
        if hurt:
            c.move_to(X-20*s-0,Y-13);c.line_to(X+0*s+12*s*-1+24*s*0,Y);c.line_to(X-20*s,Y+13) if False else None
            c.new_path();c.move_to(X+18*s,Y-14);c.line_to(X-16*s,Y);c.line_to(X+18*s,Y+14)
        else:
            c.new_path();c.arc(X,Y+6,19,math.pi,0)
        col('0b0a14');lw(c,8,z);c.stroke()
        c.move_to(X-22*s,-92+(6 if hurt else -8));c.line_to(X+22*s,-92+(-8 if hurt else -8));col('4e1a33');lw(c,9,z);c.stroke()
    c.move_to(252,20);c.curve_to(272,30,276,52,250,54);col('8f2438');lw(c,5,z);c.stroke()
    c.new_path()
    if hurt:
        for i in range(7):c.line_to(204+i*16,122+(9 if i%2 else -9)+g)
        col('0b0a14');lw(c,8,z);c.stroke()
    else:
        c.arc(252,98,46,.25,math.pi-.25);c.close_path();col('0b0a14');c.fill_preserve();lw(c,6,z);c.stroke()
        c.save();c.arc(252,98,42,.3,math.pi-.3);c.close_path();c.clip();c.rectangle(200,126,110,40);col('d93b34');c.fill();c.restore()
        for s in(-1,1):c.rectangle(250+s*92-16,40,32,12);col('d93b34',.6);c.fill()
    cu=cut(t)
    c.save();c.rectangle(30,-160,200,max(.01,cu*330));c.clip()
    c.move_to(60,-40);c.curve_to(48,-50,46,-36,56,-30);ink(1.2);c.move_to(60,38);c.curve_to(50,44,48,32,57,28);ink(1.2)
    c.rectangle(60,-14,64,28);c.set_source(lin(60,0,124,0,'4a4a8c','5a2d4a'));c.fill()
    # inner ear
    ed=float(wi(122))*5.5
    c.rectangle(125,-24,34,48);col('4e1a33');c.fill_preserve();ink(1.5)
    c.move_to(125+ed,0);c.line_to(140+ed*.7,-10);c.line_to(150+ed*.5,4);c.line_to(163+ed*.3,0);col('0b0a14');lw(c,7,z);c.stroke_preserve();col('efe2bd');lw(c,4,z);c.stroke()
    c.save();c.translate(186,4)
    c.arc(0,0,25,0,7);col('8f2438');c.fill_preserve();ink(1.5)
    for i in range(60):
        a=i*.24;rad=22-i*.33;c.line_to(rad*math.cos(a+3.2),rad*math.sin(a+3.2))
    col('efe2bd');lw(c,3.4,z);c.stroke();c.restore()
    c.restore()
    yc=-160+cu*330
    if yc<17:
        y=max(-18,yc);c.rectangle(58,y,70,18-y);col('e8938a');c.fill()
    # speaker
    d=-o*math.cos(de)*6.5*float(wo(8));d0=d
    c.rectangle(1,-136,11,74);c.rectangle(1,62,11,74);col('8a89bd');c.fill_preserve();ink(1.4)
    c.move_to(1,-62);c.line_to(-30,-32);c.line_to(-30,32);c.line_to(1,62);col('0b0a14');lw(c,5,z);c.stroke_preserve();col('6a6aa6');lw(c,3,z);c.stroke()
    c.rectangle(-58,-28,28,56);c.set_source(lin(0,-28,0,28,'8a89bd','343470'));c.fill_preserve();ink(1.6)
    c.rectangle(-36+d,-13,16,26);col('ff7a2b');c.fill_preserve();ink(1)
    for dd in ((-5,5,0) if fast and o>.5 else (0,)):
        c.move_to(9,-61);c.line_to(8+d+dd,-56);c.line_to(-18+d+dd,-13);c.line_to(-18+d+dd,13);c.line_to(8+d+dd,56);c.line_to(9,61);c.curve_to(2+d+dd,30,-4+d+dd,14,-4+d+dd,0);c.curve_to(-4+d+dd,-14,2+d+dd,-30,9,-61);c.close_path()
        col('3fc3e6' if o>.5 else 'a9a8d2',.4 if dd else 1);c.fill_preserve();ink(1.4)
    c.arc(-8+d,0,12,-1.2,1.2);col('8ff0ff' if o>.5 else 'cfcfe8');c.fill_preserve();ink(1.2)
    # inner air
    c.save();c.rectangle(-5,-160,240,max(.01,cu*330));c.clip()
    parts(IX,IY,IS,wi(IX),pi_(IX),8,r<.35)
    c.move_to(124,-15);c.curve_to(124+ed*1.6,-6,124+ed*1.6,6,124,15);col('0b0a14');lw(c,6,z);c.stroke_preserve();col('ffe25a' if r>.3 else '8ff0ff');lw(c,3,z);c.stroke()
    c.restore()
    # wires, chip, mic
    for w,cc in((WIRE1,'ff7a2b'),(WIRE2,'3fc3e6')):
        for j,(q1,q2) in enumerate((( '0b0a14',5),(cc,2.2))):
            c.move_to(*w[0]);[c.line_to(*p) for p in w[1:]];col(q1);lw(c,q2,z);c.stroke()
    c.rectangle(-62,-92,28,26);col('1b1a3c');c.fill_preserve();col('8cf07a');lw(c,1.4,z);c.stroke()
    for i in range(4):
        c.rectangle(-59+i*6.5,-96,2.6,4);c.rectangle(-59+i*6.5,-66,2.6,4)
    col('cfcfe8');c.fill()
    for i in range(13):
        a=i/12*20-10;yy=-79+4.5*math.sin(a*.5-ph);c.rectangle(-48+a-1,yy-1,2,2)
    col('8cf07a');c.fill()
    c.rectangle(-106+wob,-80,14,20);col('262552');c.fill_preserve();ink(1.6)
    for i in range(3):c.rectangle(-106+wob,-77+i*5.5,9,2.4);col('a9a8d2');c.fill()
    e=max(0,float(po(-106)));c.arc(-95+wob,-84,2.4,0,7);col('ff4fa8' if e>.5 or fast else '8f2438');c.fill()
    # signal dots
    if 21.4<t<56:
        for j in range(3):
            u=((ph/math.tau*1.0+j/3)%1);x,y=along(WIRE1,u);c.rectangle(x-2.2,y-2.2,4.4,4.4);col('ffe25a');c.fill_preserve();ink(.6)
            if t>27.2:
                x,y=along(WIRE2,u);c.rectangle(x-2.2,y-2.2,4.4,4.4);col('8ff0ff');c.fill_preserve();ink(.6)
    # high notes hitting the foam
    if 13.4<t<17.6:
        for j,yy in enumerate((-112,-84,-40,-8,28,62,100)):
            u=((t-13.4)*.75+j*.37)%1;edge=-98 if abs(yy)<100 else -84
            x=-235+u*1.25*(edge+235)
            if x<edge-14:
                for i in range(9):c.line_to(x-i*3,yy+(5 if i%2 else -5))
                col('0b0a14');lw(c,4.4,z);c.stroke_preserve();col('8ff0ff');lw(c,2,z);c.stroke()
            else:
                s=min(1,(u-.8)*5)*14
                for a in range(6):
                    c.rectangle(edge-4-abs(s*math.cos(a*1.05))-1.5,yy+s*math.sin(a*1.05)*1.3-1.5,3,3)
                col('8ff0ff',1);c.fill()
    # low rumble arrow
    if 17.0<t<20.2:
        u=((t-17)/1.5)%1;x=-150+u*255
        for yy in(-4,):
            c.move_to(x-60,yy-7);c.line_to(x,yy-7);c.line_to(x,yy-17);c.line_to(x+22,yy);c.line_to(x,yy+17);c.line_to(x,yy+7);c.line_to(x-60,yy+7);c.close_path();col('ffb52e');c.fill_preserve();ink(2.4)
    # whole cup: slides away when it is cut open
    def cup(flip):
        c.save()
        if flip:c.translate(464,0);c.scale(-1,1)
        rr(c,-98+wob,-139,114,278,62,12);c.set_source(lin(-98,-139,20,139,'efe2bd','efe2bd','d8c79c','b09a78'));c.fill_preserve();ink(2.4)
        rr(c,-74+wob,-96,70,192,34,8);c.set_source(lin(-74,-96,0,96,'d93b34','8f2438'));c.fill_preserve();ink(2)
        c.arc(-40+wob,0,24,0,7);col('efe2bd');c.fill_preserve();ink(2);c.arc(-40+wob,0,11,0,7);col('d93b34');c.fill()
        rr(c,12,-142,56,284,22);c.set_source(lin(12,0,68,0,'343470','6a6aa6','262552'));c.fill_preserve();ink(2.4)
        for y in(-92,-46,0,46,92):c.move_to(18,y);c.line_to(62,y);col('262552');lw(c,2.4,z);c.stroke()
        c.restore()
    if cu<.999:
        c.save();yc=-160+cu*330
        if cu>.001:c.rectangle(-130,yc,260,400);c.clip()
        cup(0);c.restore()
        if cu>.001:
            c.rectangle(-140,yc-3,240,6);col('ffe25a');c.fill_preserve();ink(1.2)
            for i in range(14):
                c.rectangle(rng.uniform(-120,90),yc-rng.uniform(0,60),6,6);col('ffb52e' if i%2 else 'ffe25a');c.fill()
    cup(1)
    # highlights
    def hi(a,b,fn):
        if a<t<b and int(t*5)%3: fn();col('ff4fa8');lw(c,2.6,z);c.stroke()
    hi(13.2,15.2,lambda:(rr(c,10,-136,54,58,16),rr(c,10,78,54,58,16)))
    hi(20.6,23.4,lambda:c.rectangle(-109,-88,20,32));hi(26.6,29.4,lambda:c.rectangle(-66,-100,36,42))
    hi(33.6,35.6,lambda:rr(c,-62,-66,76,132,8));hi(10.2,12,lambda:c.rectangle(114,-20,22,40))
    a=np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].astype(np.float32)
    v=np.clip(a+BAY,0,255).astype(np.int32)>>3
    a=LUT[v[...,0]*1024+v[...,1]*32+v[...,2]].copy()
    def scr(x,y):
        x,y=x-cx,y-cy;return W/2+q[0]+z*(x*math.cos(ro)-y*math.sin(ro)),198+q[1]+z*(x*math.sin(ro)+y*math.cos(ro))
    def label(t0,t1,s,w,at,cc='f7f6ff'):
        if not t0<t<t1:return
        x,y=scr(*w);n=len(s)*8+7;bx=min(max(at[0],4),W-n-5);by=at[1];m=(int(np.clip(x,bx+4,bx+n-4)),by+(14 if y>by else 0))
        for wd,c2 in((3,'0b0a14'),(1,cc)):cv2.line(a,m,(int(x),int(y)),RGB(c2),wd)
        cv2.circle(a,(int(x),int(y)),3,RGB(cc),-1);box(a,bx,by,n,14,cc);text(a,s[:int((t-t0)*40)+1],bx+4,by+3,cc)
    label(6.6,9.9,'ENGINE',(-290,-60),(6,92),'ffb52e')
    label(10.4,13.1,'EARDRUM',(125,-8),(150,108),'ffe25a')
    label(13.6,16.5,'FOAM',(40,-115),(190,86),'e8938a');label(13.9,16.5,'HIGH NOTES',(-150,40),(6,282),'8ff0ff')
    label(17.2,20.1,'LOW RUMBLE',(-125,14),(8,300),'ffb52e')
    label(20.8,26.1,'MIC',(-100,-82),(28,96),'ff4fa8');label(26.8,28.3,'CHIP',(-48,-94),(180,92),'8cf07a')
    pass
    label(34.0,37.4,'SPEAKER',(-6,-40),(10,92),'8ff0ff')
    label(38.2,42.1,'EARDRUM: STILL',(125,-8),(120,100),'8ff0ff');pass
    label(59.4,62.5,'NOISE',(-125,90),(8,268),'ffb52e');label(59.9,62.5,'ANTI-NOISE',(40,60),(92,290),'8ff0ff')
    # PUSH / PULL pops
    if f<3 and 6.6<t<50:
        loc=(-150,-60) if t<10 else (95,34);p=float(po(loc[0])) if t<10 else float(pi_(95));ok=(t<13.1) or (17.4<t<20.1) or (43.2<t<48.4)
        if ok and abs(p)>.55:
            s='PUSH!' if p>0 else 'PULL';s='PUSH+PUSH!' if t>43 and p>0 else s;b=16 if len(s)<6 else 16
            x,y=scr(*loc);x=np.clip(x-len(s)*8,3,W-len(s)*16-3)
            if t>43:y=292;x=(W-len(s)*16)/2
            for dx,dy in((-2,0),(2,0),(0,-2),(0,2),(2,2)):text(a,s,x+dx,y+dy,'0b0a14',16)
            text(a,s,x,y,'ffb52e' if p>0 else '8ff0ff',16)
        if 34.6<t<37.5:
            p=float(po(8));x1='PUSH' if p>0 else 'PULL';x2='PULL' if p>0 else 'PUSH'
            if abs(p)>.35:
                for s,x,cc in((x1,12,'ffb52e'),(x2,190,'8ff0ff')):
                    for dx,dy in((-2,0),(2,0),(0,-2),(0,2)):text(a,s,x+dx,286+dy,'0b0a14',16)
                    text(a,s,x,286,cc,16)
                text(a,'VS',126,290,'f7f6ff')
    # HUD: speed
    N=100/f;s='REAL SPEED' if N<1.15 else f'SLOW-MO 1/{N:.0f}';cc='ff7a2b' if N<1.15 else '8ff0ff'
    box(a,8,30,len(s)*8+7,13,cc);text(a,s,12,32,cc)
    s='NC:ON' if o>.5 else 'NC:OFF';cc='8cf07a' if o>.5 else 'd93b34'
    box(a,W-15-len(s)*8,30,len(s)*8+7,13,cc);text(a,s,W-11-len(s)*8,32,cc)
    if t<4.9 or t>62.62:
        tt=t if t<5 else 9
        box(a,24,50,222,46,'f7f6ff');text(a,'HOW DID THEY',39,56,'cfcfe8',16);text(a,'DELETE NOISE?',31,76,'ffe25a',16)
        if .2<t<4.9:
            s='JET ENGINE: 85 DB' if t<1.7 else 'NOISE CANCELLING: ON' if t<3.3 else "LET'S CUT THEM OPEN";cc='ffb52e' if t<1.7 else '8ff0ff' if t<3.3 else 'ffe25a'
            n=len(s)*8+7;box(a,(W-n)/2,100,n,14,cc);text(a,s[:int((t-.2)*45) if t<1.7 else int((t-1.7)*60)+1 if t<3.3 else int((t-3.3)*45)],(W-n)/2+4,103,cc)
    for t0,t1,l1,l2 in CAPS:
        if t0<t<t1:
            n=max(len(l1),len(l2))*8+9;m=int((t-t0)*38);hh=26 if l2 else 15;box(a,(W-n)/2,52,n,hh)
            text(a,l1[:m],(W-len(l1)*8)/2,56,'f7f6ff');text(a,l2[:max(0,m-len(l1))],(W-len(l2)*8)/2,67,'ffe25a')
    for t0,nm,s in STEPS:
        if t0<t<t0+2.2:
            u=float(sm(t0,t0+.25,t)-sm(t0+1.9,t0+2.2,t));x=-150+u*158;box(a,x,308,30+len(s)*16+6,21,'ffe25a');text(a,nm,x+5,311,'ffe25a',16);text(a,s,x+27,311,'f7f6ff',16)
    # scope
    X0,Y0,XW,XH=8,336,150,58
    if t>5.2 and t<62.6:
        box(a,X0,Y0,XW,XH,'6a6aa6');
        for x in range(X0+15,X0+XW,15):a[Y0+2:Y0+XH:4,x]=RGB('262552')
        xs=np.arange(X0+2,X0+XW-1);kk=(xs-X0)*.085-ph
        if fast:kk=(xs-X0)*.085*3+rng.uniform(0,6)
        my=Y0+XH/2+4;A=15
        def tr(v,cc,w=1):cv2.polylines(a,[np.stack([xs,np.round(my-v)],1).astype(np.int32)],False,RGB(cc),w)
        nz=np.sin(kk);an=-np.sin(kk-de)
        show=t>26.8
        tr(A*.8*nz,'ff7a2b')
        if show:
            w=float(sm(26.8,28.4,t));tr(A*.8*(nz*(1-w)+an*w),'3fc3e6')
        if o>.02:tr(A*.8*(np.exp(1j*kk)*R).imag,'f7f6ff',2)
        a[Y0+XH:Y0+XH+1]=a[Y0+XH:Y0+XH+1]
        text(a,'NOISE',X0+4,Y0+3,'ff7a2b')
        if show:text(a,'ANTI',X0+50,Y0+3,'3fc3e6')
        if o>.5:text(a,'SUM',X0+90,Y0+3,'f7f6ff')
    def big(s,x,y,cc):
        for dx,dy in((-2,0),(2,0),(0,-2),(0,2),(2,2),(-2,-2)):text(a,s,x+dx,y+dy,'0b0a14',16)
        text(a,s,x,y,cc,16)
    def wave(y,sc,cc,A=19,w=3):
        xs=np.arange(16,254);v=np.sin((xs-16)/238*4*np.pi);p=np.stack([xs,np.round(y-A*sc*v)],1).astype(np.int32)
        cv2.polylines(a,[p],False,RGB('0b0a14'),w+2);cv2.polylines(a,[p],False,RGB(cc),w)
    PK=[16+238*(i+.5)/4 for i in range(4)]
    # the idea, drawn big: copy it, flip it
    if 28.3<t<33.2:
        u=float(sm(28.3,28.7,t)-sm(32.9,33.2,t));top=int(480-u*(480-162));box(a,6,top,258,170,'8cf07a')
        if u>.98:
            y1,y2=top+48,top+122;fl=float(sm(29.5,30.5,t));g=float(sm(28.7,29.3,t))
            a[top+85,10:260:4]=RGB('343470')
            if t>30.6:
                for i,x in enumerate(PK):
                    x=int(x);a[y1-19:y2+20:3,x]=RGB('f7f6ff')
            wave(y1,1,'ff7a2b');text(a,'NOISE',12,top+5,'ff7a2b')
            wave(y1+(y2-y1)*g,1-2*fl,'3fc3e6' if fl>.5 else 'ffb52e')
            if t>29.2:
                s='COPY' if fl<.5 else 'ANTI-NOISE';text(a,s,12,top+158,'ffb52e' if fl<.5 else '8ff0ff')
            if 29.5<t<30.7:big('FLIP!',95,top+77,'ffe25a')
            if t>30.7:
                for i,x in enumerate(PK):
                    if t>30.7+i*.18:
                        up=i%2==0
                        text(a,'PUSH' if up else 'PULL',x-16,(y1+(-34 if up else 27)) if not(up and i==0) else y1-34,'ffb52e' if up else 'cfcfe8')
                        text(a,'PULL' if up else 'PUSH',x-16,y2+(26 if up else -32),'8ff0ff' if up else 'f7f6ff')
    # ...and add the two
    if 37.8<t<42.1:
        u=float(sm(37.8,38.2,t)-sm(41.8,42.1,t));top=int(480-u*(480-224));box(a,6,top,258,108,'8ff0ff')
        if u>.98:
            m=float(sm(38.7,39.7,t));k2=float(sm(39.7,40.2,t));yc2=top+54
            if k2<1:
                wave(yc2-21*(1-m),1-k2,'ff7a2b');wave(yc2+21*(1-m),-(1-k2),'3fc3e6')
                if m<.1:text(a,'NOISE',12,top+4,'ff7a2b');text(a,'ANTI-NOISE',12,top+97,'8ff0ff')
            if t>39.7:
                cv2.line(a,(16,yc2),(253,yc2),RGB('0b0a14'),5);cv2.line(a,(16,yc2),(253,yc2),RGB('f7f6ff'),3 if t>39.95 else 7)
            if t>40.0:big('PUSH + PULL = 0',15,top+18,'ffe25a');text(a,'FLAT LINE = QUIET',67,top+80,'f7f6ff')
    # gauge
    db=float(dB(t))+(rng.normal(0,.5) if fast else 0);gx,gy,gr=198,362,30;cv2.circle(a,(gx,gy),gr,RGB('0b0a14'),-1);cv2.circle(a,(gx,gy),gr,RGB('f7f6ff'),1)
    ang=lambda d:math.radians(150+(d-50)/50*240)
    for d in range(50,101,5):
        u=ang(d);p=[(int(gx+e*math.cos(u)),int(gy+e*math.sin(u))) for e in(gr-5,gr-2)];cv2.line(a,*p,RGB('d93b34' if d>=85 else 'f7f6ff'),1)
    cc='8cf07a' if db<70 else 'ffb52e' if db<87 else 'd93b34';u=ang(np.clip(db,50,100))
    cv2.line(a,(gx,gy),(int(gx+(gr-7)*math.cos(u)),int(gy+(gr-7)*math.sin(u))),RGB(cc),2);cv2.circle(a,(gx,gy),2,RGB('f7f6ff'),-1)
    text(a,f'{db:.0f}',gx-8,gy+9,cc);text(a,'DB',gx-8,gy+18,'8a89bd')
    text(a,'HOW DID THEY',8,322,'4a4a8c') if not any(a0<t<a0+2.2 for a0,_,_ in STEPS) and not 28.2<t<33.3 and not 37.7<t<42.2 else None
    return a
if __name__=='__main__':
    if sys.argv[1]=='s':
        fs=[cv2.resize(frame(float(x)),None,fx=2,fy=2,interpolation=0) for x in sys.argv[2:]]
        n=5;fs+= [fs[0]*0]*(-len(fs)%n);Image.fromarray(np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])).save('s.png')
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);o=sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=1080:1920:flags=neighbor,format=yuv420p -c:v libx264 -preset veryfast -crf 14 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}',shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/30).tobytes())
        p.stdin.close();sys.exit(p.wait())
