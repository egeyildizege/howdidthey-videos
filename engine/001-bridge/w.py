import cairocffi as C,math,json,random,sys,subprocess,os
from math import sin,cos,pi,exp,hypot
W,H,FPS=1080,1920,30
J=json.load(open('t.json'));T=J['T'];WORDS=J['words'];END=T[20];HL=J['H'];K4=J['K'];S21=[x for c,x in J['sub'] if c==21];S22=[x for c,x in J['sub'] if c==22];BOOM=S21[3]-.68;GEY=S22[1]+.25;HK=None;HU=0
INK=(.10,.09,.11)
def cl(x,a=0,b=1):return max(a,min(b,x))
def es(x):x=cl(x);return x*x*(3-2*x)
def lerp(a,b,k):return a+(b-a)*k
def ml(a,b,k):return tuple(lerp(x,y,k) for x,y in zip(a,b))
def pop(x):return 0 if x<=0 else 1-exp(-9*x)*cos(11*x)
def tr(t,keys):
    """keys [(t,v)] smooth"""
    if t<=keys[0][0]:return keys[0][1]
    for (a,u),(b,v) in zip(keys,keys[1:]):
        if t<b:
            k=es((t-a)/(b-a));return ml(u,v,k) if isinstance(u,tuple) else lerp(u,v,k)
    return keys[-1][1]
def bump(t,a,b,f=.3):return es((t-a)/f)*(1-es((t-b)/f))
def R(c,x,y,w,h,r=0):
    c.new_path()
    if r<=0:c.rectangle(x,y,w,h);return
    c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def F(c,f,w=3.5,s=INK,a=1):
    c.set_source_rgba(*f,a);c.fill_preserve();c.set_source_rgba(*s,a);c.set_line_width(w);c.stroke()
def fill(c,f,a=1):c.set_source_rgba(*f,a);c.fill()
def poly(c,p):
    c.new_path()
    for q in p:c.line_to(*q)
def st(c,p,f,w,a=1,o=0):
    poly(c,p)
    if o:c.set_source_rgba(*INK,a);c.set_line_width(w+o);c.stroke_preserve()
    c.set_source_rgba(*f,a);c.set_line_width(w);c.stroke()
def lg(x0,y0,x1,y1,stops):
    g=C.LinearGradient(x0,y0,x1,y1)
    for s,q in stops:g.add_color_stop_rgba(s,*(q if len(q)==4 else q+(1,)))
    return g
BED,ROCK=520,1050
# ---------- ground texture
def bedy(x):return BED+9*sin(x/70)+5*sin(x/23+1)
def rocky(x):return ROCK+(10*sin(x/90+2)+6*sin(x/31))*es((abs(x)-330)/80)
def ground(r):
    X0,X1,Y0,Y1=-1300,1300,490,2250
    s=C.ImageSurface(C.FORMAT_ARGB32,int((X1-X0)*r),int((Y1-Y0)*r));c=C.Context(s);c.scale(r,r);c.translate(-X0,-Y0)
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);g=random.Random(7)
    xs=range(X0,X1+1,8);poly(c,[(x,bedy(x)) for x in xs]+[(X1,Y1),(X0,Y1)]);c.clip()
    c.set_source(lg(0,500,0,1060,[(0,(.50,.37,.25)),(.2,(.42,.29,.20)),(1,(.30,.20,.16))]));c.paint()
    for i in range(16):
        y=560+i*32;poly(c,[(x,y+12*sin(x/110+i*1.7)+6*sin(x/37+i)) for x in xs]);c.set_source_rgba(0,0,0,.10 if i%2 else .05);c.set_line_width(7+i%3*5);c.stroke()
    for i in range(5200):
        x,y=g.uniform(X0,X1),g.uniform(505,1060);q=g.random();c.new_path();c.arc(x,y,g.uniform(.6,1.9),0,7);c.set_source_rgba(*((.75,.6,.45) if q<.5 else (.1,.06,.05)),.35);c.fill()
    for i in range(300):
        x,y=g.uniform(X0,X1),g.uniform(545,1035);a=g.uniform(4,15);c.save();c.translate(x,y);c.rotate(g.uniform(0,3));c.scale(1,g.uniform(.55,.85))
        c.new_path();c.arc(0,0,a,0,7);b=g.uniform(.42,.66);F(c,(b,b*.93,b*.86),1.6);c.new_path();c.arc(-a*.25,-a*.25,a*.4,0,7);fill(c,(1,1,1),.18);c.restore()
    # buried things
    for x,y,k in[(-470,700,0),(520,640,1),(470,900,0),(-560,930,1),(-820,610,1),(850,820,0)]:
        c.save();c.translate(x,y)
        if k:
            c.rotate(.5);R(c,-30,-8,60,16,8);F(c,(.86,.82,.70),2)
            for u in(-30,30):
                for v in(-7,7):c.new_path();c.arc(u,v,9,0,7);F(c,(.86,.82,.70),2)
        else:
            c.new_path();c.arc(0,0,24,0,7);c.set_source_rgba(.35,.24,.16,1);c.set_line_width(7);c.stroke()
            for j in range(6):st(c,[(0,0),(24*cos(j*pi/3),24*sin(j*pi/3))],(.35,.24,.16),4)
        c.restore()
    poly(c,[(x,rocky(x)) for x in xs]+[(X1,Y1),(X0,Y1)]);c.save();c.clip()
    c.set_source(lg(0,1040,0,1800,[(0,(.50,.52,.58)),(.4,(.36,.38,.45)),(1,(.2,.21,.27))]));c.paint()
    for i in range(1400):
        x,y=g.uniform(X0,X1),g.uniform(1040,2250);n=g.randint(5,7);a=g.uniform(14,46);b=g.uniform(-.05,.06)
        poly(c,[(x+a*cos(j*2*pi/n+g.uniform(-.3,.3)),y+a*.6*sin(j*2*pi/n+g.uniform(-.3,.3))) for j in range(n)]);c.close_path()
        c.set_source_rgba(.44+b-(y-1040)/5200,.46+b-(y-1040)/5200,.53+b-(y-1040)/5200,1);c.fill_preserve();c.set_source_rgba(.1,.1,.14,.55);c.set_line_width(1.8);c.stroke()
    c.restore();poly(c,[(x,rocky(x)) for x in xs]);c.set_source_rgb(.72,.75,.82);c.set_line_width(7);c.stroke()
    poly(c,[(x,bedy(x)+2) for x in xs]);c.set_source_rgb(.66,.52,.34);c.set_line_width(8);c.stroke()
    return s,X0,Y0,r
def brick(w,h,r,cols,bw,bh,seed):
    s=C.ImageSurface(C.FORMAT_RGB24,int(w*r),int(h*r));c=C.Context(s);c.scale(r,r);c.set_source_rgb(.2,.19,.2);c.paint();g=random.Random(seed)
    for j in range(int(h/bh)+1):
        for i in range(-1,int(w/bw)+2):
            x=i*bw+(bw/2 if j%2 else 0);q=g.uniform(-.05,.05);R(c,x+1.5,j*bh+1.5,bw-3,bh-3,4);k=tuple(cl(v+q) for v in cols);fill(c,k)
            c.set_source_rgba(1,1,1,.14);c.rectangle(x+4,j*bh+3,bw-8,3);c.fill()
            for _ in range(5):c.new_path();c.arc(x+g.uniform(6,bw-6),j*bh+g.uniform(6,bh-6),g.uniform(.6,1.6),0,7);fill(c,(0,0,0),.18)
    return s
def wood(w,h,r,col,pw,seed,vert=True):
    s=C.ImageSurface(C.FORMAT_RGB24,int(w*r),int(h*r));c=C.Context(s);c.scale(r,r);g=random.Random(seed);c.set_source_rgb(*col);c.paint()
    n=int((w if vert else h)/pw)+1
    for i in range(n):
        q=g.uniform(-.045,.045);k=tuple(cl(v+q) for v in col)
        if vert:c.rectangle(i*pw,0,pw,h)
        else:c.rectangle(0,i*pw,w,pw)
        fill(c,k)
        for _ in range(4):
            o=g.uniform(3,pw-3);c.new_path();L=h if vert else w
            for j in range(0,int(L)+20,20):
                d=i*pw+o+1.5*sin(j/40+o);c.line_to(*((d,j) if vert else (j,d)))
            c.set_source_rgba(0,0,0,.16);c.set_line_width(1);c.stroke()
        c.set_source_rgba(0,0,0,.6);c.set_line_width(2)
        if vert:c.move_to(i*pw,0);c.line_to(i*pw,h)
        else:c.move_to(0,i*pw);c.line_to(w,i*pw)
        c.stroke()
    return s
A={}
def assets():
    A['g2']=ground(2);A['g1']=ground(.8)
    A['pier']=brick(560,1400,2,(.66,.60,.52),70,38,3);A['tower']=brick(460,1000,1.4,(.70,.63,.54),66,38,5)
    A['back']=wood(600,236,2.4,(.36,.23,.15),30,2);A['beam']=wood(640,76,2.4,(.48,.31,.19),19,4,False)
def paint(c,s,x,y,r,w=None,h=None,a=1):
    c.save()
    if w:c.rectangle(x,y,w,h);c.clip()
    c.translate(x,y);c.scale(1/r,1/r);c.set_source_surface(s,0,0);c.get_source().set_filter(C.FILTER_BILINEAR);c.paint_with_alpha(a) if a<1 else c.paint();c.restore()
# ---------- people
def man(c,x,y,d=1,s=1,legs=((.1,0),(-.1,0)),arms=((.15,.2),(-.15,.2)),lean=0,tool=None,look=0,shirt=(.10,.48,.50),cap=(.93,.70,.20),mood=0,hip=60):
    c.save();c.translate(x,y);c.scale(d*s,s);c.translate(0,-hip)
    def leg(a,sh):
        th,kn=a;p=(30*sin(th),30*cos(th));q=(p[0]+30*sin(th-kn),p[1]+30*cos(th-kn));st(c,[(0,0),p,q],sh,13,1,5)
        c.save();c.translate(*q);R(c,-7,-5,21,10,4);F(c,(.22,.14,.10),2.2);c.restore()
    def arm(a,sh,t=None):
        th,el=a;o=(1,-41);p=(o[0]+22*sin(th),o[1]+22*cos(th));q=(p[0]+21*sin(th+el),p[1]+21*cos(th+el))
        st(c,[o,p],sh,11,1,4.5);st(c,[p,q],sh,9,1,4.5)
        if t:
            c.save();c.translate(*q);c.rotate(-(th+el))
            if t=='pick':
                st(c,[(0,-16),(0,42)],(.55,.36,.2),4.5,1,3);c.new_path();c.move_to(-26,52);c.curve_to(-10,38,10,38,26,52);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke_preserve();c.set_source_rgb(.72,.75,.8);c.set_line_width(6);c.stroke()
            if t=='shovel':
                st(c,[(0,-22),(0,44)],(.55,.36,.2),4.5,1,3);R(c,-10,42,20,24,7);F(c,(.66,.70,.75),2.5)
            if t=='lantern':
                c.rotate(th+el);st(c,[(0,2),(0,10)],(.3,.3,.3),2.5);R(c,-8,10,16,22,4);F(c,(1,.86,.42),2.8);R(c,-10,8,20,5,2);fill(c,INK)
            c.restore()
        c.new_path();c.arc(*q,5.5,0,7);F(c,(.93,.70,.54),2.2)
    tz=(.36,.27,.22)
    leg(legs[1],tuple(v*.75 for v in tz))
    c.save();c.rotate(lean);arm(arms[1],tuple(v*.72 for v in shirt));c.restore()
    leg(legs[0],tz)
    c.rotate(lean);c.new_path();c.move_to(-13,3);c.line_to(-14,-40);c.curve_to(-12,-52,12,-52,14,-40);c.line_to(12,3);c.close_path();F(c,shirt,2.8)
    st(c,[(-6,2),(-4,-48)],(.45,.20,.14),4);st(c,[(7,2),(8,-47)],(.45,.20,.14),4);R(c,-14,-2,27,9,3);F(c,tz,2.2)
    c.save();c.translate(3,-60);c.rotate(look);R(c,-5,2,9,12,3);F(c,(.85,.60,.45),2);R(c,-13,-19,27,28,12);F(c,(.95,.72,.56),2.8)
    c.new_path();c.arc(17,-3,4,0,7);F(c,(.95,.72,.56),2);c.new_path();c.arc(8,-7,2.3,0,7);fill(c,INK);c.new_path();c.arc(-4,-3,4,0,7);F(c,(.90,.64,.48),1.8)
    c.new_path()
    if mood:c.arc(9,5,3.6,0,7);fill(c,(.35,.08,.08))
    else:c.move_to(4,4);c.line_to(12,3.4);c.set_source_rgb(*INK);c.set_line_width(2.2);c.stroke()
    c.new_path();c.arc(0,-14,15.5,pi,0);c.close_path();F(c,cap,2.8);R(c,-17,-17,40,5.5,2.5);F(c,cap,2.4);R(c,-4,-31,8,5,2);fill(c,cap)
    c.restore();arm(arms[0],shirt,tool);c.restore()
def stand(c,x,y,t,d=1,**k):
    b=.04*sin(t*2.2);k.setdefault('arms',((.12+b,.25),(-.12,.2)));man(c,x,y,d,**k)
def dig(c,x,y,t,d,ph,tool,**k):
    p=(t*1.25+ph)%1;u=es(p/.55) if p<.55 else 1-es((p-.55)/.16) if p<.71 else 0
    a=lerp(.75,2.35,u);man(c,x,y,d,legs=((.45,.35),(-.4,.1)),arms=((a,.35),(a-.25,.45)),lean=lerp(.42,-.06,u),tool=tool,hip=56,**k);return .68<p<.76,p
def walk(c,x,y,t,d,**k):
    q=sin(t*9);man(c,x,y,d,legs=((.5*q,.35*(1-q)/2+.1),(-.5*q,.35*(1+q)/2+.1)),arms=((-.5*q,.4),(.5*q,.4)),**k)
def climb(c,x,y,t,sp=7,**k):
    q=sin(t*sp);man(c,x,y,1,legs=((.9+.35*q,1.2),(.9-.35*q,1.2)),arms=((2.4+.35*q,.3),(2.4-.35*q,.3)),hip=52,**k)
# ---------- state
def S(t):
    s={}
    s['yb']=tr(t,[(T[4],-120),(T[4]+1.1,70),(T[5]-.1,74),(T[6]-.1,300),(T[6]+.8,548),(T[11]+.8,548),(T[12],620),(T[12]+.6,640),(T[21]-.2,742),(T[21]+.1,742),(BOOM+.7,742),(T[13]+.2,766),(S22[2]+1.45,766),(T[16]+.3,ROCK),(END,ROCK)])
    if T[4]+1.1<t<T[6]:s['yb']+=5*sin(t*2.4)*(1-es((t-T[5]-.4)/.8))
    yb=s['yb'];roof=yb-290
    s['roof']=roof
    s['wl']=yb-tr(t,[(T[6],0),(T[6]+1.1,122),(T[7]+1.5,126),(T[8]-.2,0),(T[9]+.8,0),(T[10]-.1,128),(T[10]+.5,128),(T[10]+1.5,0),(GEY+.1,0),(GEY+.7,75),(S22[2]+1.3,70),(T[16]-.2,0),(END,0)])
    if HK=='flood':s['wl']=yb-lerp(80,212,es(HU/1.7))
    s['ptop']=roof-tr(t,[(T[11],76),(T[12]+.2,76),(T[21]-.2,380),(T[15],380),(T[16],roof-0 if 0 else 560),(T[17],720),(END,720)])
    s['ptop']=max(s['ptop'],-70) if t<T[17] else tr(t,[(T[17],max(s['ptop'],-70)),(T[17]+1,-70),(END,-70)])
    s['stop']=lerp(min(roof-90,-130),-66,es((t-T[18]+.15)/.5))
    s['lock']=es((t-T[10]-.05)/.4)*(1-es((t-T[18]+.15)/.35))
    s['cf']=es((t-T[17]-.75)/1.75)
    s['day']=es((t-T[18]+.15)/.7)
    return s
def ambient(t):
    return tr(t,[(0,(1,.84,.70)),(T[4],(1,.80,.68)),(T[5],(.62,.56,.72)),(T[7],(.40,.43,.66)),(T[16]-.4,(.40,.43,.66)),(T[17],(.74,.64,.74)),(T[18],(.95,.86,.80)),(T[18]+.6,(1,1,1)),(END,(1,1,1))])
def cam(t):
    D=T[18];y=S(t)
    K=[(0,(0,-20,.86)),(T[1]-.3,(0,60,.98)),(T[1]+.5,(0,190,1.08)),(T[2]+.1,(0,400,1.35)),(T[3]-.1,(0,470,1.4)),(T[3]+1.1,(0,960,1.05)),(T[4]-.35,(0,975,1.08)),(T[4]+.5,(0,-40,1.15)),(T[5]-.1,(0,-20,1.3)),
     (T[6]-.1,(0,250,1.25)),(T[6]+.6,(0,425,1.5)),(T[7]-.05,(0,435,1.6)),(T[7]+.45,(-330,-60,1.35)),(T[7]+.95,(-300,-40,1.35)),(T[7]+1.9,(-10,420,1.5)),(T[8],(0,430,1.5)),(T[8]+1.0,(60,400,.98)),(T[9]-.3,(30,440,1.45)),
     (T[9]+.35,(0,-60,1.5)),(T[9]+.95,(0,0,1.5)),(T[9]+1.7,(0,400,1.5)),(T[10]-.1,(0,425,1.55)),(T[10]+.45,(0,-190,1.8)),(T[11]-.2,(0,-205,2.1)),(T[11]+.5,(0,470,1.5)),(T[12]-.1,(0,540,1.55)),
     (T[12]+.6,(0,330,.86)),(T[21]-.15,(0,380,.86)),(T[21]+.45,(-30,640,1.75)),(BOOM-.3,(-30,650,1.85)),(BOOM+.25,(0,610,1.25)),(T[13]-.1,(0,620,1.35)),(T[13]+.7,(0,640,1.35)),(T[14]-.1,(0,650,1.4)),(T[14]+.6,(0,250,1.3)),(T[14]+1.3,(0,-190,1.75)),(T[15]-.1,(0,-200,1.9)),(T[15]+.5,(0,-205,2.2)),(T[22]-.25,(0,-205,2.35)),(T[22]+.4,(60,600,1.35)),(GEY+.1,(150,560,1.35)),(GEY+.9,(230,-60,.92)),(S22[2]+1.5,(230,-90,.95)),(T[16]+.35,(0,930,1.5)),
     (T[17]-.1,(0,945,1.6)),(T[17]+.6,(0,330,.80)),(T[17]+1.3,(0,700,1.0)),(D-.1,(0,880,1.35)),(D+.5,(0,-330,.60)),(D+1.35,(0,-280,.62)),(T[19]-.2,(0,900,1.35)),(T[19]+.7,(0,905,1.45)),(END,(0,330,.66))]
    x,yy,z=tr(t,K)
    if BOOM<t<BOOM+.8:q=26*exp(-5*(t-BOOM));x+=q*sin(t*71);yy+=q*cos(t*83)
    if GEY<t<GEY+1.6:q=7;x+=q*sin(t*61);yy+=q*cos(t*73)
    return x+3*sin(t*.9),yy+3*sin(t*.7),z
def blob(c,x,y,w,h,f,seed,dark=.8):
    g=random.Random(seed)
    P=[(x+g.uniform(-w,w)*.6,y+g.uniform(-h,h)*.55,g.uniform(.3,.5)*w) for _ in range(11)]
    for k,o,m in((f,0,dark),(f,-.16,1),(tuple(min(1,v*1.18) for v in f),-.3,1)):
        for px,py,r in P:
            q=r*(1 if o==0 else .86 if o>-.2 else .45);c.new_path();c.arc(px+o*r*.6,py+o*r,q,0,7);fill(c,tuple(v*m for v in k))
def sky(c,t,cx,cy,z,s):
    n=es((t-T[4])/2.5)*(1-es((t-T[16])/1.5));d=s['day']
    top=ml(ml((.30,.27,.48),(.03,.05,.14),n),(.36,.66,.90),d);bot=ml(ml((.98,.62,.36),(.16,.20,.36),n),(.86,.94,.96),d)
    hy=(0-cy)*z+820
    c.set_source(lg(0,hy-1300*max(z,.7),0,hy,[(0,top),(.75,ml(top,bot,.7)),(1,bot)]));c.paint()
    if hy<-50:return
    if n>.1:
        g=random.Random(3)
        for i in range(90):
            x,y=g.uniform(0,W),hy-g.uniform(150,1500)*z;c.new_path();c.arc(x,y,g.uniform(1,2.6),0,7);fill(c,(1,1,.9),n*(.5+.5*sin(t*3+i)))
    sx=760-cx*.1;sy=hy-(300 if n<.5 and d<.5 else 620)*z
    c.new_path();c.arc(sx,sy,62*max(z,.8),0,7);fill(c,(1,.88,.62) if n<.5 else (.93,.94,1),.95)
    g=random.Random(5)
    for i in range(5):
        x=(i*330+t*9-cx*.25*z)%1500-200;y=hy-(330+g.uniform(0,420))*z
        for j in range(7):
            c.new_path();c.save();c.translate(x+j*34,y+12*sin(j*2+i));c.scale(1,.62);c.arc(0,0,34+14*sin(j*1.3+i),0,7);c.restore();fill(c,ml(bot,(1,1,1),.45),.5)
def far(c,x0,x1,z):
    c.save()
    poly(c,[(x0,0)]+[(x,-70-34*sin(x/260+1)-16*sin(x/97)) for x in range(int(x0),int(x1)+20,20)]+[(x1,0)]);fill(c,(.50,.60,.46))
    poly(c,[(x0,0)]+[(x,-30-14*sin(x/140)) for x in range(int(x0),int(x1)+20,20)]+[(x1,0)]);fill(c,(.40,.50,.30))
    for i in range(int(x0//105)-1,int(x1//105)+2):
        g=random.Random(i*13+900);x=i*105+g.uniform(-30,30);h=g.uniform(60,105)
        R(c,x-5,-h*.7-16,10,h*.7+10);fill(c,(.34,.22,.15));blob(c,x,-h-22,g.uniform(38,52),40,(.36+g.uniform(-.05,.05),.52,.24),i+50,.72)
    c.restore()
def water(c,t,x0,x1,s):
    c.rectangle(x0,0,x1-x0,540);c.set_source(lg(0,0,0,530,[(0,(.22,.56,.64)),(.5,(.12,.38,.50)),(1,(.08,.24,.34))]));c.fill()
    for i in range(int(x0//190)-2,int(x1//190)+2):
        x=i*190+30*sin(t*.5+i);poly(c,[(x,0),(x+44,0),(x-60,500),(x-150,500)]);c.set_source(lg(0,0,0,480,[(0,(.8,1,1,.13+.05*sin(t+i))),(1,(.8,1,1,0))]));c.fill()
    for i in range(9):
        g=random.Random(i);d=1 if i%2 else -1;x=((g.uniform(0,2600)+d*t*g.uniform(26,60))%2600)-1300;y=g.uniform(110,440)
        if abs(x)<390 and t>T[4]:continue
        c.save();c.translate(x,y+5*sin(t*2+i));c.scale(d*g.uniform(.8,1.3),g.uniform(.8,1.2));k=[(.93,.55,.30),(.66,.74,.76),(.85,.78,.42)][i%3];w=6*sin(t*9+i)
        poly(c,[(-18,0),(-35,-11+w),(-35,11+w)]);c.close_path();F(c,k,2);c.save();c.scale(1,.48);c.new_path();c.arc(0,0,23,0,7);c.restore();F(c,k,2.2);c.new_path();c.arc(13,-2,2.2,0,7);fill(c,INK);c.restore()
    for i in range(int(x0//62)-1,int(x1//62)+2):
        g=random.Random(i+77);h=g.uniform(24,66);x=i*62+g.uniform(-20,20);poly(c,[(x+7*sin(t*1.6+i+j*.6)*j/6,bedy(x)+6-h*j/6) for j in range(7)]);c.set_source_rgb(.20,.42,.28);c.set_line_width(6);c.stroke()
def surface(c,t,x0,x1):
    f=lambda x:5*sin(x/38+t*2)+3*sin(x/17-t*2.7)
    xs=range(int(x0),int(x1)+12,12)
    poly(c,[(x,f(x)) for x in xs]+[(x1,22),(x0,22)]);fill(c,(.45,.78,.82),.55);poly(c,[(x,f(x)) for x in xs]);c.set_source_rgb(.88,.97,.97);c.set_line_width(4);c.stroke()
def barge(c,x,t,kind,ap):
    if ap<=0:return
    c.save();c.translate(x,4*sin(t*1.7+x));c.rotate(.008*sin(t*1.3+x))
    poly(c,[(-200,-24),(200,-24),(176,36),(-176,36)]);c.close_path();F(c,(.46,.29,.19),4)
    for y in(-6,12):st(c,[(-190+y*.3,y),(190-y*.3,y)],(.25,.15,.10),2.5)
    R(c,-206,-34,412,13,4);F(c,(.62,.42,.26),3)
    if kind=='pump':
        R(c,-120,-104,130,62,26);F(c,(.62,.24,.18),4)
        for k in(-85,-50,-15):st(c,[(k,-103),(k,-43)],(.40,.14,.12),4)
        R(c,-108,-168,26,66,3);F(c,(.28,.28,.32),3.5);R(c,-114,-176,38,12,3);F(c,(.28,.28,.32),3)
        a=t*7*ap;c.new_path();c.arc(62,-84,40,0,7);c.set_source_rgb(*INK);c.set_line_width(14);c.stroke_preserve();c.set_source_rgb(.82,.62,.22);c.set_line_width(8);c.stroke()
        for j in range(4):st(c,[(62,-84),(62+38*cos(a+j*pi/2),-84+38*sin(a+j*pi/2))],(.82,.62,.22),5,1,3)
        st(c,[(62+22*cos(a),-84+22*sin(a)),(-2,-74)],(.7,.72,.76),7,1,3)
        for j in range(7):
            p=(t*.55+j/7)%1;c.new_path();c.arc(-95+50*p*p+8*sin(j*3+p*5),-182-150*p,10+26*p,0,7);fill(c,(.85,.83,.84),.5*(1-p))
    if kind=='crane':
        st(c,[(60,-34),(60,-250)],(.55,.36,.22),13,1,5);st(c,[(60,-60),(-190,-330)],(.55,.36,.22),11,1,5);st(c,[(60,-250),(-190,-330)],(.2,.18,.18),3.5)
        R(c,84,-84,84,50,5);F(c,(.28,.40,.46),3.5);R(c,100,-118,44,36,4);F(c,(.34,.47,.52),3.5)
    c.restore()
def gl(c,x,t,b):
    k=es((t-GEY-.55)/.35)*(1-es((t-S22[2]-1.45)/.4));c.save();c.translate(x,-150*k+10*k*sin(t*14));c.rotate(.30*k);barge(c,0,t,'crane',b);c.restore()
def geyser(c,t,s):
    k=es((t-GEY)/.6)*(1-es((t-S22[2]-1.5)/.35))
    if k<=.01:return
    yb=s['yb'];X=420
    poly(c,[(318,yb+4),(350,yb+26),(392,yb-20),(380,BED-4),(X+42,BED-4),(438,yb-10),(392,yb+52),(310,yb+30)]);c.close_path();fill(c,(.62,.86,.92),.85*k)
    g=random.Random(4);front=lerp(yb,-470,es((t-GEY)/.95))
    if front<BED:
        y1=max(front,-470);w0=34;poly(c,[(X-w0,BED),(X-w0*1.3,0),(X-w0*1.5,y1+60),(X,y1),(X+w0*1.5,y1+60),(X+w0*1.3,0),(X+w0,BED)]);c.close_path();fill(c,(.70,.92,.97),.8*k)
    for i in range(150):
        p=(t*g.uniform(1.0,1.9)+g.random())%1;y=lerp(yb+10,-520,p);o=g.uniform(-1,1)
        if y<front:continue
        sp=38+(0 if y>0 else 70*(-y/470)**1.5);c.new_path();c.arc(X+o*sp+5*sin(t*20+i),y,g.uniform(4,15),0,7);fill(c,(.93,.99,1),.85*k)
    if front<-300:
        for i in range(46):
            p=(t*g.uniform(.7,1.2)+g.random())%1;o=g.uniform(-1,1);c.new_path();c.arc(X+o*(60+190*p),-470-110*p*(1-abs(o))+620*p*p,g.uniform(4,10),0,7);fill(c,(.85,.97,1),.9*k*(1-p*.5))
def air(c,pts,t,n,sp,col=(.85,.97,1)):
    L=[hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pts,pts[1:])];tot=sum(L)
    for i in range(n):
        d=((t*sp+i/n)%1)*tot
        for (a,b),l in zip(zip(pts,pts[1:]),L):
            if d<=l:
                k=d/l;dx,dy=(b[0]-a[0])/l,(b[1]-a[1])/l;x,y=lerp(a[0],b[0],k),lerp(a[1],b[1],k)
                st(c,[(x-dx*16,y-dy*16),(x,y)],col,5,.9);poly(c,[(x+dx*9,y+dy*9),(x-dy*8-dx*3,y+dx*8-dy*3),(x+dy*8-dx*3,y-dx*8-dy*3)]);fill(c,col,.95);break
            d-=l
def box(c,t,s,L):
    yb,roof,wl,ptop,stop=s['yb'],s['roof'],s['wl'],s['ptop'],s['stop']
    top=roof+74
    # masonry
    if roof-ptop>2:
        y0=roof;n=1400;paint(c,A['pier'],-280,roof-1400 if 0 else ptop,2,560,roof-ptop) if 0 else None
        c.save();c.rectangle(-280,ptop,560,roof-ptop);c.clip();paint(c,A['pier'],-280,roof-1368,2);c.set_source(lg(-280,0,280,0,[(0,(0,0,0,.35)),(.12,(0,0,0,0)),(.85,(0,0,0,0)),(1,(0,0,0,.42))]));c.paint();c.restore()
        R(c,-280,ptop,560,roof-ptop);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    # shaft
    R(c,-46,stop,92,top-stop);F(c,(.15,.14,.18),0.1);c.set_source(lg(-46,0,46,0,[(0,(.05,.05,.08)),(.5,(.24,.23,.28)),(1,(.05,.05,.08))]));R(c,-46,stop,92,top-stop);c.fill()
    for x in(8,30):st(c,[(x,stop+4),(x,yb-10)],(.62,.55,.45),4)
    y=yb-20
    while y>stop:
        st(c,[(8,y),(30,y)],(.62,.55,.45),3.5);y-=22
    for x in(-50,50):
        st(c,[(x,stop),(x,top)],(.45,.49,.56),9,1,5)
        y=top-20
        while y>stop:c.new_path();c.arc(x,y,2.6,0,7);fill(c,(.8,.84,.9));y-=26
    # air pipe
    if t>T[7]-.6:
        a=es((t-T[7]+.6)/.4);P=[(-232,-40),(-200,-40),(-170,-40),(-170,top+22)]
        c.push_group();st(c,P,(.80,.56,.20),13,1,5);air(c,P,t,9,.55);c.pop_group_to_source();c.paint_with_alpha(a*(1-es((t-T[17]-.4)/.4)))
    # chamber
    c.save();c.rectangle(-300,top,600,yb-top+1);c.clip();paint(c,A['back'],-300,top-18,2.4)
    c.set_source(lg(0,top,0,yb,[(0,(0,0,0,.45)),(.3,(0,0,0,.05)),(1,(0,0,0,.25))]));c.paint()
    for x in(-200,0,200):R(c,x-11,top,22,240);F(c,(.44,.28,.17),3)
    R(c,-300,top,600,16);F(c,(.40,.25,.15),3)
    c.rectangle(-46,top-2,92,20);fill(c,(.12,.11,.14))
    for x in(8,30):st(c,[(x,top),(x,yb-8)],(.62,.55,.45),4)
    for j in range(10):st(c,[(8,yb-18-j*22),(30,yb-18-j*22)],(.62,.55,.45),3.5)
    # lanterns hung
    if t>T[5]:
        for x in(-105,105):
            st(c,[(x,top+16),(x,top+36)],(.3,.3,.3),3);R(c,x-10,top+36,20,28,5);F(c,(1,.86,.42),3);L.append((x,top+50,360,(1.0,.74,.42),s['cf']))
    c.restore()
    # floor
    if yb>BED+5:
        rk=yb>ROCK-12
        if not rk:
            g=random.Random(1);poly(c,[(-300,yb+2)]+[(x,yb-12-5*sin(x/24)-3*sin(x/9+yb/9)) for x in range(-300,301,10)]+[(300,yb+2)]);F(c,(.36,.25,.18),2.5)
    inside(c,t,s,L)
    # inner water
    if wl<yb-1:
        c.save();c.rectangle(-300,top,600,yb-top);c.clip()
        xs=range(-300,301,10);f=lambda x:wl+5*sin(x/30+t*5)+3*sin(x/13-t*6)
        poly(c,[(x,f(x)) for x in xs]+[(300,yb),(-300,yb)]);fill(c,(.16,.50,.60),.62);poly(c,[(x,f(x)) for x in xs]);c.set_source_rgb(.85,.97,.97);c.set_line_width(4);c.stroke()
        for i in range(26):
            g=random.Random(i);p=(t*g.uniform(.5,1)+i/26)%1;x=g.uniform(-290,290);y=yb-(yb-wl)*p;c.new_path();c.arc(x,y,g.uniform(2,6),0,7);c.set_source_rgba(.9,1,1,.7);c.set_line_width(1.8);c.stroke()
        c.restore()
    if s['cf']>0:
        h=yb-(yb-top)*cl(s['cf']/.75);c.save();c.rectangle(-300,top,600,yb-top+4);c.clip();xs=range(-300,301,12)
        poly(c,[(x,h-16*exp(-(x/90)**2)*(1-cl(s['cf']/.75))+3*sin(x/20)) for x in xs]+[(300,yb+4),(-300,yb+4)]);F(c,(.66,.66,.64),4)
        g=random.Random(8)
        for i in range(260):
            x,y=g.uniform(-296,296),g.uniform(top,yb)
            if y>h+8:c.new_path();c.arc(x,y,g.uniform(1.5,6),0,7);q=g.uniform(.42,.8);fill(c,(q,q,q*.97),.8)
        c.restore()
        if s['cf']<.76:st(c,[(0,stop),(0,h-6)],(.68,.68,.66),34,1,5)
        k=cl((s['cf']-.75)/.25)
        if k>0:R(c,-44,top+3-(top-stop)*k,88,(top-stop)*k);fill(c,(.66,.66,.64))
    # roof & walls
    paint(c,A['beam'],-320,roof,2.4,640,74);R(c,-320,roof,640,74);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    c.rectangle(-46,roof-4,92,82);c.set_source(lg(-46,0,46,0,[(0,(.05,.05,.08)),(.5,(.24,.23,.28)),(1,(.05,.05,.08))]) if s['cf']<.98 else lg(0,0,1,0,[(0,(.66,.66,.64)),(1,(.66,.66,.64))]));c.fill()
    if s['cf']<.98:
        for x in(8,30):st(c,[(x,roof-5),(x,top+5)],(.62,.55,.45),4)
        for j in range(4):st(c,[(8,roof+8+j*20),(30,roof+8+j*20)],(.62,.55,.45),3.5)
    if t>T[7]-.6 and t<T[17]+.8:st(c,[(-170,roof-4),(-170,top+24)],(.80,.56,.20),13,1,5);air(c,[(-170,top+24),(-170,top+90)],t,2,1.4) if t<T[17] else None
    for sx in(-1,1):
        poly(c,[(sx*322,roof),(sx*296,roof+74),(sx*296,yb-42),(sx*318,yb+6),(sx*326,yb+6),(sx*326,roof)]);c.close_path();F(c,(.40,.43,.50),4.5)
        for j in range(9):c.new_path();c.arc(sx*311,roof+18+j*27,3.2,0,7);fill(c,(.75,.79,.86))
    # hatch / airlock
    if s['lock']<1 and t<T[11]:
        o=es((t-T[9]-.1)/.35)*(1-es((t-T[10])/.3));c.save();c.translate(-50,stop-4);c.rotate(-1.9*o);R(c,-4,-7,108,13,4);F(c,(.80,.30,.20),3.5);c.restore()
        if o>.3 and t<T[9]+2:
            for i in range(16):
                p=(t*2.2+i/16)%1;x=(-36+i*37%74)*(1+p);y=stop+70-240*p;st(c,[(x,y+34),(x,y)],(.88,.98,1),5,(1-p)*.9)
    if s['lock']>.01:
        k=s['lock'];c.save();c.translate(0,stop);c.scale(k,k)
        R(c,-92,-168,184,168,26);F(c,(.22,.24,.30),11,(.46,.50,.58));R(c,-92,-168,184,168,26);c.set_source_rgb(*INK);c.set_line_width(2.5);c.stroke()
        for j in range(6):c.new_path();c.arc(-80+j*32,-168,3.5,0,7);fill(c,(.82,.86,.92))
        lo=0;up=0
        if t<T[11]:
            q=t-T[10]-.7;up=bump(q,.15,.75,.18);lo=bump(q,1.35,2.2,.18)
        if t>T[14]:lo=bump(t,T[14]+.4,T[14]+1.4,.2)
        if t>T[17]:up=1
        for y,o in((-168,up),(-2,lo)):c.save();c.translate(-50,y);c.rotate((-1.35 if y<-9 else 1.35)*o);R(c,-2,-6,104,12,4);F(c,(.86,.32,.20) if o<.5 else (.35,.72,.38),3.2);c.restore()
        # gauge
        pr=tr(t,[(T[15],1),(T[22]-.4,0),(END,0)]);c.new_path();c.arc(64,-128,19,0,7);F(c,(.96,.94,.88),4);a=-2.4+pr*3.2-pi/2+1.2;st(c,[(64,-128),(64+13*cos(a),-128+13*sin(a))],(.85,.15,.1),3.5)
        if T[15]-.2<t<T[22]-.05:
            R(c,-84,-44,38,40,3);F(c,(.50,.33,.2),3);man(c,-58,-2,1,legs=((1.5,1.45),(1.35,1.3)),arms=((.5,.9),(.3,.9)),hip=47)
            for i in range(8):
                p=(t*.8+i/8)%1;c.new_path();c.arc(104+60*p,-60-40*p+6*sin(i*4),5+14*p,0,7);fill(c,(.9,.97,1),.55*(1-p))
        if t<T[11] and t>T[10]+.8:
            q=t-T[10]-.7;stand(c,-12,-4+es((q-1.6)/.8)*130,t,1) if q<2.4 else None
        c.restore();L.append((0,stop-100,230,(1.0,.80,.52),0))
        if T[14]+.75<t<T[15]-.2:man(c,-16,stop-4,1,legs=((.5,.9),(-.1,.5)),arms=((1.5,1.7),(1.2,1.9)),lean=.35+.04*sin(t*30),mood=1,hip=52,look=.2)
def inside(c,t,s,L):
    yb=s['yb'];fy=yb-12 if yb<ROCK-12 else yb
    if HK=='flood':
        for i,(x,d,sh,cp) in enumerate(((-190,1,(.62,.28,.22),(.36,.38,.44)),(-60,1,(.10,.48,.50),(.93,.70,.20)),(170,-1,(.42,.46,.28),(.48,.30,.20)))):
            y=min(fy,max(yb-58,s['wl']+104+7*sin(t*6+i*2))) ;q=sin(t*13+i*2)
            man(c,x+8*sin(t*4+i),y,d,legs=((.5*q,.6),(-.5*q,.6)),arms=((2.6+.45*q,.2),(-2.6+.45*q,-.2)),mood=1,look=-.35,shirt=sh,cap=cp,lean=.1*q)
        for j in range(3):
            g=random.Random(j);poly(c,[(-300+k*26,yb-170+j*9+k*k*(2.2+.4*j)+3*sin(t*30+k+j)) for k in range(8)]);c.set_source_rgba(.75,.95,1,.8);c.set_line_width(11-j*2);c.stroke()
        return
    if S21[0]-.1<t<T[13]+.05:
        # boulder, powder, blast
        if t<BOOM:
            c.save();c.translate(-20,fy+14);poly(c,[(-112,10),(-100,-52),(-58,-98),(8,-112),(66,-84),(104,-40),(112,10)]);c.close_path();F(c,(.52,.54,.60),5)
            poly(c,[(-58,-98),(-30,-50),(-100,-52)]);fill(c,(.62,.64,.70));poly(c,[(8,-112),(66,-84),(30,-40),(-30,-50)]);fill(c,(.58,.60,.66));st(c,[(-30,-50),(30,-40),(104,-40)],(.35,.36,.42),3)
            if t>S21[1]+.5:
                R(c,-9,-124,18,40,3);F(c,(.85,.22,.16),3);u=cl((BOOM-t)/(BOOM-S21[1]-.5));P=[(0,-124),(14,-146),(40,-150),(70,-132)];st(c,P,(.9,.85,.7),4,1,2)
                i=min(2,int((u)*3));k=u*3-i;fx,fyy=lerp(P[i][0],P[i+1][0],k),lerp(P[i][1],P[i+1][1],k)
                for j in range(8):a=j*pi/4+t*9;st(c,[(fx,fyy),(fx+(9+7*sin(t*40+j*2))*cos(a),fyy+(9+7*sin(t*40+j*2))*sin(a))],(1,.85,.3),3.5)
                L.append((-20+fx,fy+14+fyy,170,(1,.75,.35),0))
            c.restore()
        else:
            u=t-BOOM
            for j in range(26):
                g=random.Random(j+3);a=g.uniform(-pi,0);v=g.uniform(160,620);x=-20+v*cos(a)*min(u,.6);y=fy-40+v*sin(a)*u+900*u*u
                x=cl(x,-285,285);y=cl(y,yb-205,fy-4-g.uniform(0,14));rr=g.uniform(6,20);c.save();c.translate(x,y);c.rotate(g.uniform(0,6)+min(u,.7)*8);poly(c,[(rr*cos(q*1.26),rr*.8*sin(q*1.26)) for q in range(5)]);c.close_path();F(c,(.54,.56,.62),2.5);c.restore()
            for j in range(16):
                g=random.Random(j+70);c.new_path();a=g.uniform(-pi,0);d=g.uniform(40,230)*(1-exp(-4*u));c.arc(cl(-20+d*cos(a),-270,270),max(yb-180,fy-30+d*.6*sin(a)-20*u),30+70*(1-exp(-5*u)),0,7);f=ml((1,.72,.25),(.42,.38,.38),cl(u*4));fill(c,f,.55*(1-cl((u-.25)/1.1)))
            L.append((-20,fy-60,900,(1,.75,.4),cl(u/.5)))
        for x,d,sh,cp,ph in((-215,1,(.10,.48,.50),(.93,.70,.20),0),(215,-1,(.42,.46,.28),(.48,.30,.20),.6),(260,-1,(.62,.28,.22),(.36,.38,.44),.3)):
            if t<S21[1]-.1:
                if x==260:stand(c,x,fy,t,d,shirt=sh,cap=cp)
                else:dig(c,x+d*52,fy,t,d,ph,'pick',shirt=sh,cap=cp)
            elif t<BOOM+.55:man(c,x-d*12,fy,-d if t>S21[2]-.2 else d,legs=((1.5,2.2),(1.1,2.1)),arms=((2.5,1.5),(2.3,1.6)),lean=.35,hip=34,shirt=sh,cap=cp)
            else:
                q=abs(sin(t*9+ph*5));man(c,x,fy-14*q,d,arms=((2.7+.2*q,.1),(-2.7,-.1)),mood=1,shirt=sh,cap=cp)
        return
    if T[5]+.2<t<T[7]+1.9:
        up=es((t-T[6]-.3)/.5);q=.25*sin(t*13)*up;stand(c,-110,fy if yb>BED else yb-2,t,1,arms=((lerp(.2,2.7,up)+q,.2),(lerp(-.2,-2.7,up)+q,-.2)),mood=up>.5,shirt=(.10,.48,.50)) if yb>BED else None
    if T[7]+1.9<=t<T[9]+.9:
        x=tr(t,[(T[8],-110),(T[8]+1.2,-40),(END,-40)])
        (walk if T[8]<t<T[8]+1.15 else stand)(c,x,fy,t,1,tool='lantern');L.append((x+16,fy-60,300,(1,.8,.5),0))
        stand(c,190,fy,t+2,-1,shirt=(.62,.28,.22),cap=(.36,.38,.44),arms=((2.3+.2*sin(t*6),.5),(.1,.2)))
    if T[9]+.9<=t<T[10]+.9:
        for x,d,sh,cp in((-110,1,(.10,.48,.50),(.93,.70,.20)),(190,-1,(.62,.28,.22),(.36,.38,.44))):stand(c,x,fy,t,d,arms=((2.6+.3*sin(t*12),.2),(-2.6,-.2)),mood=1,shirt=sh,cap=cp)
    if T[11]-.1<t<T[17]+.25:
        rk=yb>ROCK-14
        W3=[(-215,1,0,'pick',(.10,.48,.50),(.93,.70,.20)),(-70,1,.4,'shovel',(.62,.28,.22),(.36,.38,.44)),(225,-1,.7,'pick',(.42,.46,.28),(.48,.30,.20))]
        for x,d,ph,tl,sh,cp in W3:
            if T[14]<=t<T[22]-.05 and x==-215:continue
            if GEY+.15<t<S22[2]+1.4:
                q=sin(t*13+ph*9);man(c,x*.8,fy-8*abs(q),d,arms=((2.6+.4*q,.2),(-2.6+.4*q,-.2)),mood=1,shirt=sh,cap=cp);continue
            hit,p=dig(c,x,fy,t,d,ph,'pick' if rk else tl,shirt=sh,cap=cp)
            if .7<p:
                for j in range(7):
                    u=(p-.7)/.3;g=random.Random(j+int(t*1.25+ph)*9);vx=g.uniform(-60,70)*d;hx=x+d*62+vx*u;hy=fy-4-90*u*g.uniform(.5,1)+95*u*u
                    c.new_path();c.arc(hx,hy,g.uniform(2,5)*(1-u*.5),0,7);fill(c,(1,.85,.4) if rk else (.45,.32,.22),1-u*.6)
                if rk and p<.8:L.append((x+d*62,fy-6,130,(1,.9,.6),0))
    if T[14]<=t<T[14]+.9:
        y=tr(t,[(T[14],fy),(T[14]+.85,s['stop']),(END,0)]);climb(c,4,y,t,16)
def bridge(c,t,s):
    d=es((t-T[18]+.1)/.5)
    if d<=0:return
    c.save();c.translate(0,(1-d)*0)
    top=-900;c.push_group()
    for sx in(-1,1):
        p=[(sx*x,-860+620*(1-((1400-x)/1400)**2)*1.0) for x in range(0,1401,40)]
        st(c,p,(.42,.46,.52),13,1,5)
        for x in range(260,1401,70):st(c,[(sx*x,-860+620*(1-((1400-x)/1400)**2)),(sx*x,-235)],(.42,.46,.52),3.5)
    R(c,-230,top,460,830);c.save();c.clip();paint(c,A['tower'],-230,top,1.4);c.set_source(lg(-230,0,230,0,[(0,(1,1,1,.12)),(.5,(0,0,0,0)),(1,(0,0,0,.38))]));c.paint();c.restore();R(c,-230,top,460,830);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    for x in(-105,105):
        c.new_path();c.move_to(x-62,-240);c.line_to(x-62,-560);c.curve_to(x-60,-640,x-20,-680,x,-710);c.curve_to(x+20,-680,x+60,-640,x+62,-560);c.line_to(x+62,-240);c.close_path();F(c,(.58,.76,.90),5)
    R(c,-250,top-26,500,34,4);F(c,(.74,.68,.58),5);R(c,-1400,-246,2800,34);F(c,(.50,.24,.18),4.5)
    for x in range(-1400,1400,56):st(c,[(x,-214),(x+28,-180),(x+56,-214)],(.50,.24,.18),5)
    st(c,[(-1400,-178),(1400,-178)],(.50,.24,.18),8,1,4)
    R(c,-230,-212,460,145);c.save();c.clip();paint(c,A['tower'],-230,-212-8,1.4);c.restore()
    for i in range(7):
        di=1 if i%2 else -1;x=((i*410+di*t*150)%2800)-1400;k=[(.90,.34,.24),(.95,.76,.25),(.24,.55,.62),(.93,.93,.9)][i%4];c.save();c.translate(x,-248);c.scale(di,1);R(c,-32,-22,64,17,6);F(c,k,3);R(c,-17,-37,32,17,6);F(c,(.75,.88,.94),3)
        for w in(-18,18):c.new_path();c.arc(w,-5,7.5,0,7);F(c,(.15,.15,.18),2)
        c.restore()
    c.pop_group_to_source();c.paint_with_alpha(d);c.restore()
def text(c,s,x,y,size,f,out=0,fam='Poppins',al=.5):
    c.select_font_face(fam,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);w=c.text_extents(s)[4];c.new_path();c.move_to(x-w*al,y);c.text_path(s)
    if out:c.set_source_rgba(.04,.03,.06,.95);c.set_line_width(out);c.stroke_preserve()
    c.set_source_rgb(*f);c.fill();return w
def tag(c,a,b,x,y,k,pt=None):
    if k<=0:return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(42);w1=c.text_extents(a)[4];c.set_font_size(27);w=max(w1,c.text_extents(b)[4])+56
    if pt:st(c,[(x,y+40),pt],(1,.96,.86),4,cl(k));c.new_path();c.arc(*pt,9,0,7);F(c,(.95,.36,.20),3,(1,.96,.86))
    c.save();c.translate(x,y);c.scale(k,k);R(c,-w/2,-58,w,112,16);F(c,(1,.96,.86),5);text(c,a,0,-8,42,(.80,.24,.12));text(c,b,0,32,27,INK);c.restore()
LW,LH=270,480
def frame(t,cv=None,ct=None):
    s=S(t);cx,cy,z=cv or cam(t);ct=t+HL if ct is None else ct;sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_tolerance(.25)
    L=[];sky(c,t,cx,cy,z,s)
    P=lambda x,y:((x-cx)*z+540,(y-cy)*z+820)
    x0,x1=cx-560/z,cx+560/z;y0,y1=cy-830/z,cy+1110/z
    c.save();c.translate(540,820);c.scale(z,z);c.translate(-cx,-cy)
    if y0<10:far(c,x0,x1,z)
    bridge(c,t,s)
    if y0<560:water(c,t,x0,x1,s)
    # falling stones
    if T[1]-.1<t<T[4]:
        for i in range(17):
            g=random.Random(i+40);a=T[1]+i*.095;u=t-a
            if u<0:continue
            x=g.uniform(-190,190);y=-230+620*u if u<.36 else -7+470*(u-.36)
            ld=505+g.uniform(-12,10);tl=(ld+7)/470+.36
            if u>tl:y=ld+max(0,t-T[2]-.1-i*.02)*62
            rr=g.uniform(24,42);c.save();c.translate(x,y);c.rotate(min(u,tl)*g.uniform(-2,2));poly(c,[(rr*cos(j*pi/3+g.uniform(-.2,.2)),rr*.8*sin(j*pi/3)) for j in range(6)]);c.close_path();F(c,(.62,.62,.64),3.5);c.restore()
            if .34<u<.75:
                for j in range(6):q=(u-.34)/.4;c.new_path();c.arc(x+(j-2.5)*24*q,-70*q*(1.3-abs(j-2.5)*.3)+70*q*q,6*(1-q)+1,0,7);fill(c,(.9,1,1),.9)
            if .36<u<tl:
                for j in range(4):c.new_path();c.arc(x+8*sin(j*3+t*8),y-30-j*22,5-j,0,7);fill(c,(.85,1,1),.6)
    g,gx,gy,r=A['g1'] if z<1.0 else A['g2'];paint(c,g,gx,gy,r)
    if T[2]<t<T[3]+.6:
        for i in range(12):
            q=random.Random(i+5);p=(t*1.3+i/12)%1;c.new_path();c.arc(q.uniform(-200,200),bedy(0)+2-30*p,(6+10*p),0,7);fill(c,(.46,.33,.23),.8*(1-p))
    if t>T[4]-.3 and HK!='bridge':
        c.save()
        box(c,t,s,L)
        if t<T[5]+.6:
            k=1-es((t-T[5])/.5);bx=s['roof'];st(c,[(140,-330),(0,bx-60)],(.2,.18,.18),5,k);st(c,[(-240,bx),(0,bx-60),(240,bx)],(.2,.18,.18),5,k)
        # swinging stones for tower stacking
        if T[12]+.1<t<T[21]-.1:
            for i in range(4):
                u=(t-T[12]-.1-i*.6)/.6
                if 0<u<1:
                    x=lerp(300,(-150,150,-60,90)[i],es(u*1.3));y=lerp(-300,s['ptop']-40,es(u));st(c,[(x,-600),(x,y)],(.2,.18,.18),4);R(c,x-70,y,140,38,5);F(c,(.70,.63,.54),4)
        c.restore()
    if HK is None:
        geyser(c,t,s);gk=bump(t,GEY+.5,S22[2]+1.5,.3)
        if gk>0:L.extend([(420,-300,420,(.62,.80,.95),1-gk),(420,60,380,(.5,.72,.9),1-gk),(400,480,330,(.5,.7,.85),1-gk)])
    if HK=='fall':hook_fall(c)
    if HK=='bridge':hook_q(c)
    if y0<60:
        surface(c,t,x0,x1)
        if t<T[18]+.2:
            b=1-es((t-T[18]+.2)/.4)
            barge(c,-440,t,'pump' if t>T[4] else 'plain',b);barge(c,720 if HK=='fall' else 330,t,'crane',b) if t<T[4]-.3 else gl(c,540,t,b)
            if t<T[4]-.3 and HK is None:stand(c,-330,-34,t,1,arms=((1.35+.1*sin(t*5),.1),(-.2,.3)));stand(c,-410,-34,t+1,1,shirt=(.62,.28,.22),cap=(.36,.38,.44));[ (R(c,-560+i*46,-34-34*(1+(i%2)*0),42,34,8),F(c,(.62,.62,.64),3)) for i in range(2)]
        if T[17]+.2<t<T[18]+.1:
            stand(c,-150,s['ptop'],t,1,arms=((2.5,.2),(-.2,.3)));stand(c,-215,s['ptop'],t+1,1,shirt=(.62,.28,.22),cap=(.36,.38,.44));stand(c,170,s['ptop'],t,-1,shirt=(.42,.46,.28),cap=(.48,.30,.20))
    if HK is None and t<T[1]+.2:
        k=bump(t,.5,T[1],.3)
        if k>0:c.set_dash([18,14],-t*40);R(c,-130,-420,260,940,10);c.set_source_rgba(1,.96,.8,k);c.set_line_width(6);c.stroke();c.set_dash([])
    c.restore()
    # ---- lighting
    am=ambient(t);l=C.ImageSurface(C.FORMAT_RGB24,LW,LH);q=C.Context(l);q.set_source_rgb(*am);q.paint();q.scale(LW/W,LH/H)
    dp=es((y1-560)/500)*.0
    # depth darkening
    sy=P(0,0)[1];q.set_source(lg(0,sy,0,sy+1500*z,[(0,(0,0,0,0)),(1,(0,0,0,.30))]));q.paint()
    q.set_operator(C.OPERATOR_ADD);nt=1-min(1,(am[0]+am[1]+am[2])/3)
    for x,y,r,k,off in L:
        a=(1-off)*(.25+1.1*nt)*(1+.05*sin(t*17+x));X,Y=P(x,y);gr=C.RadialGradient(X,Y,0,X,Y,r*z);gr.add_color_stop_rgba(0,*k,cl(a));gr.add_color_stop_rgba(.35,*k,cl(a*.62));gr.add_color_stop_rgba(1,*k,0);q.set_source(gr);q.paint()
    c.save();c.set_operator(C.OPERATOR_MULTIPLY);c.scale(W/LW,H/LH);c.set_source_surface(l,0,0);c.get_source().set_filter(C.FILTER_BILINEAR);c.paint();c.restore()
    c.save();c.set_operator(C.OPERATOR_ADD)
    for x,y,r,k,off in L:
        X,Y=P(x,y);r2=r*.42*z;gr=C.RadialGradient(X,Y,0,X,Y,r2);gr.add_color_stop_rgba(0,*k,.5*(1-off)*(.3+nt));gr.add_color_stop_rgba(1,*k,0);c.set_source(gr);c.rectangle(X-r2,Y-r2,2*r2,2*r2);c.fill()
    c.restore()
    # ---- blood inset
    k=pop(t-T[14]-1.15)*(1-es((t-T[15]+.15)/.2))
    if k>.01:
        c.save();c.translate(800,520);c.scale(k,k);c.new_path();c.arc(0,0,190,0,7);c.save();c.clip();c.set_source_rgb(.55,.07,.09);c.paint()
        R(c,-200,-105,400,210);fill(c,(.80,.16,.16))
        for i in range(12):
            g=random.Random(i);x=((g.uniform(0,460)+t*120)%460)-230;y=g.uniform(-85,85);c.save();c.translate(x,y);c.scale(1,.7);c.new_path();c.arc(0,0,24,0,7);c.restore();F(c,(.93,.28,.26),3,(.45,.05,.07))
        for i in range(22):
            g=random.Random(i+60);p=cl((t-T[14]-1.2-i*.045)/.6);x=((g.uniform(0,420)+t*60)%420)-210;c.new_path();c.arc(x,g.uniform(-92,92),(8+g.uniform(6,20))*p+.1,0,7);c.set_source_rgba(.95,1,1,.55);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(4);c.stroke()
        c.restore();c.new_path();c.arc(0,0,190,0,7);c.set_source_rgb(1,.96,.86);c.set_line_width(12);c.stroke();c.restore();(tag(c,'THE BENDS','gas bubbles in your blood',780,262,k) if HK is None else None)
    # ---- tags
    def tg(a,b,i0,i1,A_,B_,wx,wy,X,Y):
        k=pop(t-i0)*(1-es((t-i1)/.2)) if HK is None else 0
        if k>.01:tag(c,A_,B_,X,Y,k,P(wx,wy))
    tg(0,0,T[2]+.35,T[3]-.05,'RIVER MUD','like wet cake',-150,600,300,420)
    tg(0,0,T[3]+.85,T[4]-.35,'BEDROCK','the only thing that holds',60,1075,540,420)
    tg(0,0,T[4]+.95,T[5]-.05,'NO BOTTOM','open like an upside-down cup',0,s['yb']-6,540,1060)
    tg(0,0,T[7]+.3,T[7]+1.15,'AIR PUMP','steam powered',-390,-90,540,470)
    tg(0,0,T[8]+.9,T[9]-.15,'RIVER OUTSIDE','dry floor inside',-400,330,330,300)
    tg(0,0,T[10]+.35,T[11]-.15,'AIRLOCK','one door always shut',70,s['stop']-60,560,330)
    tg(0,0,T[13]+.2,T[14]-.05,'33 FT DOWN','2x the air pressure',150,s['yb']-40,540,330)
    tg(0,0,T[15]+.6,T[22]-.1,'DECOMPRESSION','let the pressure drop slowly',64,s['stop']-128,560,330)
    tg(0,0,T[16]+.5,T[17]-.1,'BEDROCK','finally',-40,1066,560,400)
    k=es((t-T[18]-1.5)/.3)*(1-es((t-END+.75)/.3)) if HK is None else 0
    tg(0,0,T[21]+.35,S21[1]-.05,'BOULDER','blocks the box',-20,s['yb']-90,540,330)
    tg(0,0,S21[1]+.3,BOOM-.1,'BLACK POWDER','everybody back',-20,s['yb']-120,540,330)
    tg(0,0,GEY+1.0,S22[2]+1.5,'BLOWOUT','the air escapes sideways',420,-330,360,330)
    if HK is None and BOOM<=t<BOOM+.35:c.set_source_rgba(1,.95,.82,.9*(1-(t-BOOM)/.35));c.paint()
    if k>0:
        c.save();c.translate(540,820);c.scale(z,z);c.translate(-cx,-cy);R(c,-326,s['roof'],652,296,6)
        for w,a in((30,.12),(18,.22),(7,1)):c.set_source_rgba(1,.82,.30,a*k*(.8+.2*sin(t*6)));c.set_line_width(w);c.stroke_preserve()
        c.new_path();c.restore()
    tg(0,0,T[18]+1.75,END-.8,'YOUR BOX','filled with concrete',150,s['roof']+150,540,330)
    # vignette
    v=C.RadialGradient(540,860,650,540,860,1250);v.add_color_stop_rgba(0,0,0,0,0);v.add_color_stop_rgba(1,0,0,.03,.55);c.set_source(v);c.paint()
    for a,b,w,hl in WORDS:
        if a<=ct<b+.06 and not any(a2<=ct and a2>a for a2,_,_,_ in WORDS):
            k=.8+.2*pop((ct-a)*1.6);c.save();c.translate(540,1290);c.scale(k,k);text(c,w,0,0,92,(1,.80,.22) if hl else (1,1,1),20);c.restore()
    return sf
FALL=.5
def hook_fall(c):
    u=HU
    paint(c,A['pier'],-230,-70,2,460,1125);R(c,-230,-70,460,1125);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    top=-560;pts=[(-230,-66),(-230,top),(-150,top),(-150,top+38),(-60,top+38),(-60,top),(230-(0 if u<FALL-.15 else 66),top),(230-(0 if u<FALL-.15 else 66),top+38),(230,top+38),(230,-66)]
    c.save();poly(c,pts);c.close_path();c.clip();paint(c,A['tower'],-230,top,1.4);c.restore();poly(c,pts);c.close_path();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    for y in(-470,-330,-190):st(c,[(-270,y),(275,y)],(.60,.42,.25),9,1,4)
    for x in(-262,262):st(c,[(x,-640),(x,-60)],(.60,.42,.25),10,1,4)
    st(c,[(262,-470),(-262,-330)],(.60,.42,.25),6,1,3)
    for sx in(-1,1):st(c,[(sx*(230+x),-520+300*(1-((700-x)/700)**2)) for x in range(0,701,50)],(.42,.46,.52),11,1,5)
    g=random.Random(11)
    for i in range(6):
        v=u-(FALL-.12)-i*.05
        x=205+i*14+g.uniform(-10,20)
        if v<0:y=top+18;x=180 if i==0 else x
        if v<0 and i:continue
        y=top+18+1500*v*v if v>0 else top+18
        if y>0:v0=(-(top+18)/1500)**.5;y=min(470,0+330*(v-v0));
        x+=70*min(max(v,0),.6);q=g.uniform(16,30);c.save();c.translate(x,y);c.rotate(max(v,0)*g.uniform(-6,6)) if y<469 else None;R(c,-q*1.2,-q*.7,q*2.4,q*1.4,5);F(c,(.70,.63,.54),4);c.restore()
    v=u-FALL;f=sin(u*26)
    if v<0:man(c,196,top-2,1,legs=((.5+.3*f,.5),(-.2,.1)),arms=((2.2+.7*f,.2),(-2.0+.7*f,-.2)),lean=.25+.12*f,mood=1)
    else:
        v0=(-top/1500)**.5;y=top+1500*v*v if v<v0 else 60+250*(1-exp(-(v-v0)*1.3));x=205+150*min(v,.75);ro=2.3*es(v/v0) if v<v0 else 2.3-2.0*es((v-v0)/.8)
        c.save();c.translate(x,y);c.rotate(ro);man(c,0,50,1,1.15,legs=((.8*f,.7),(-.8*f,.7)),arms=((2.4+.6*f,.2),(-2.4+.6*f,-.2)),mood=1,look=-.3);c.restore()
        w=v-v0
        if 0<w<1.1:
            for j in range(26):
                h=random.Random(j);c.new_path();c.arc(x+h.uniform(-190,190)*w,-h.uniform(260,620)*w+760*w*w,h.uniform(5,13)*(1-w*.6),0,7);fill(c,(.9,.99,1),.95)
        if w>0:
            for j in range(34):
                h=random.Random(j+9);p=(w*h.uniform(.7,1.3)+h.random())%1;yy=y-10-(y*.9)*p;c.new_path();c.arc(x+h.uniform(-34,34)+8*sin(w*9+j),yy,h.uniform(3,10),0,7);c.set_source_rgba(.9,1,1,.75);c.set_line_width(2.4);c.stroke()
def hook_q(c):
    c.set_dash([22,16],-HU*50);R(c,-280,-60,560,1112,8);c.set_source_rgba(1,.82,.25,1);c.set_line_width(9);c.stroke();c.set_dash([])
    k=pop(HU-.25)
    if k>0:c.save();c.translate(0,330);c.scale(k*(1+.04*sin(HU*8)),k*(1+.04*sin(HU*8)));text(c,'?',0,140,420,(1,.82,.25),34);c.restore()
def full(t):
    global HK,HU
    HK=None;HU=0
    if t>=HL:return frame(t-HL)
    RW=HL-.62
    if t>=RW:
        k=(t-RW)/.62;sf=frame(lerp(T[18]-.2,.02,es(k)),None,t);c=C.Context(sf);g=random.Random(int(t*30))
        for i in range(15):c.rectangle(0,g.uniform(0,H),W,g.uniform(2,16));c.set_source_rgba(1,1,1,g.uniform(.08,.3));c.fill()
        for dx in(-95,25):poly(c,[(540+dx+80,700),(540+dx,760),(540+dx+80,820)]);c.close_path();F(c,(1,1,1),8)
        return sf
    if t<K4[1]-.1:
        HK='fall';HU=t;return frame(.25+t*.6,tr(t,[(0,(150,-500,1.75)),(FALL,(165,-480,1.7)),(FALL+.62,(250,20,1.15)),(K4[1],(310,250,1.75))]),t)
    if t<K4[2]-.1:
        HK='flood';HU=t-K4[1]+.1;q=5*es(HU);z=tr(HU,[(0,(0,0,1.5)),(2.2,(0,0,1.95))])[2];return frame(T[13]+.75+HU*.5,(-40+q*sin(t*41),650+q*cos(t*47),z),t)
    if t<K4[3]-.08:
        HK='bends';HU=t-K4[2]+.1;sf=frame(T[14]+.8+HU,(45,-205,1.7+.12*HU),t);c=C.Context(sf);a=.28*(.5+.5*sin(HU*15));v=C.RadialGradient(540,860,300,540,860,1200);v.add_color_stop_rgba(0,.9,0,.05,0);v.add_color_stop_rgba(1,.9,0,.05,a+.2);c.set_source(v);c.paint();return sf
    HK='bridge';HU=t-K4[3]+.08;return frame(T[18]+.7+HU*.3,(0,-30-30*HU,.66+.02*HU),t)
assets()
if sys.argv[1]=='s':
    from PIL import Image
    ts=list(map(float,sys.argv[3:]));k=5;o=Image.new('RGB',(400*k,711*-(-len(ts)//k)))
    for i,t in enumerate(ts):
        f=full(t);o.paste(Image.frombuffer('RGB',(W,H),bytes(f.get_data()),'raw','BGRX',0,1).resize((400,711)),(i%k*400,i//k*711))
    o.save(sys.argv[2],quality=90)
elif sys.argv[1]=='r':
    n,a,b=sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -profile:v main -level 4.0 -crf 20 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{n}.mp4',shell=True,stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(bytes(full(i/FPS).get_data()))
    p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{n}.mp4',f'p_{n}.mp4')
