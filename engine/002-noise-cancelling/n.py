exec(open('base.py').read())
OR=(.96,.40,.20);TE=(.10,.72,.72);YE=(1,.80,.22);CRM=(1,.96,.86)
ME=dict(shirt=(.10,.48,.50),cap=(.93,.70,.20))
def lo(x,t):return sin(2*pi*x/300-7*t)
def hi(x,t):return .65*sin(2*pi*x/44-23*t)+.35*sin(2*pi*x/29-31*t)
def wav(c,x0,x1,f,h,w,a=1,o=0,st_=6):
    P=[];x=x0
    while x<=x1:P.append((x,f(x)));x+=st_
    if len(P)>1:st(c,P,h,w,a,o)
def clouds(c,t,x0,x1,y0,y1,sp,col,seed,n=12,a=.8):
    g=random.Random(seed);span=3000
    for i in range(n):
        x=((g.uniform(0,span)-t*sp)%span)-span/2;y=g.uniform(y0,y1);s=g.uniform(.6,1.7)
        if x<x0-250 or x>x1+250:continue
        for j in range(7):
            c.save();c.translate(x+(j-3)*46*s,y+10*sin(j*2.1+i));c.scale(1,.55);c.new_path();c.arc(0,0,(38+20*sin(j*1.1+.6)**2)*s,0,7);c.restore();fill(c,col,a*.6)
def skyA(c,t,x0,x1,y0,y1,top,bot,n=0):
    c.rectangle(x0,y0,x1-x0,y1-y0);c.set_source(lg(0,-900,0,900,[(0,top),(1,bot)]));c.fill()
    if n:
        g=random.Random(3)
        for i in range(140):c.new_path();c.arc(g.uniform(x0,x1),g.uniform(y0,y1*.3),g.uniform(.8,2.2),0,7);fill(c,(1,1,.9),n*(.5+.5*sin(t*3+i)))
def rings(c,x,y,t,h,r0,r1,n,a0,a1,w=9,sp=1.3,al=1):
    for i in range(n):
        p=(t*sp+i/n)%1;c.new_path();c.arc(x,y,r0+(r1-r0)*p,a0,a1);c.set_source_rgba(*h,al*sin(pi*p));c.set_line_width(w);c.stroke()
def eng(c,x,y,t,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(-190,-70),(120,-92),(150,-80),(150,80),(120,92),(-190,60)]);c.close_path();F(c,(.80,.82,.86),5)
    poly(c,[(-190,-46),(-270,-22),(-270,20),(-190,40)]);c.close_path();F(c,(.42,.44,.50),4);R(c,112,-92,40,184,16);F(c,(.86,.30,.20),5)
    c.save();c.translate(152,0);c.scale(.28,1);c.new_path();c.arc(0,0,78,0,7);F(c,(.12,.13,.17),6)
    for j in range(14):a=j*2*pi/14+t*16;st(c,[(0,0),(72*cos(a),72*sin(a))],(.62,.65,.72),7)
    c.new_path();c.arc(0,0,20,0,7);F(c,(.9,.9,.92),3);c.restore()
    for i in range(9):
        p=(t*3+i/9)%1;st(c,[(-280-190*p,-8+30*sin(i*2)),(-330-210*p,-8+34*sin(i*2))],(1,.80,.55),7,.6*(1-p))
    c.restore()
def seat(c,x,y,col):
    R(c,x-52,y-112,24,96,10);F(c,col,3.5);R(c,x-50,y-52,74,24,9);F(c,tuple(v*.9 for v in col),3.5);R(c,x-54,y-128,26,26,9);F(c,(.92,.90,.84),3);st(c,[(x-20,y-28),(x-24,y)],(.3,.3,.34),7);st(c,[(x+10,y-28),(x+12,y)],(.3,.3,.34),7)
def jet(c,t,L,modern,u,mode):
    sh=3*sin(t*2.1)
    # wing behind, body
    c.new_path();c.move_to(-1250,-40);c.curve_to(-1000,-150,-900,-165,-700,-168);c.line_to(760,-168);c.curve_to(1010,-160,1160,-70,1180,0);c.curve_to(1150,90,960,168,700,172);c.line_to(-620,172);c.curve_to(-900,168,-1100,60,-1250,-10);c.close_path();F(c,(.93,.93,.91),7)
    poly(c,[(-1240,-40),(-1330,-330),(-1190,-330),(-960,-150)]);c.close_path();F(c,(.86,.30,.20) if not modern else (.14,.50,.55),6)
    c.rectangle(-1100,96,2250,14);fill(c,(.86,.30,.20) if not modern else (.14,.50,.55))
    # cabin
    R(c,-800,-132,1560,210,26);c.save();c.clip();c.set_source(lg(0,-132,0,78,[(0,(.80,.68,.50)),(1,(.62,.48,.36))]) if not modern else lg(0,-132,0,78,[(0,(.78,.86,.90)),(1,(.58,.68,.74))]));c.paint()
    for i in range(14):
        x=-770+i*112;R(c,x,-84,44,60,18);c.save();c.clip();c.set_source(lg(0,-84,0,-24,[(0,(.10,.16,.38)),(1,(.98,.60,.36))]) if not modern else lg(0,-84,0,-24,[(0,(.36,.66,.92)),(1,(.86,.95,1))]));c.paint();c.restore();R(c,x,-84,44,60,18);c.set_source_rgb(.95,.92,.85);c.set_line_width(6);c.stroke()
    c.rectangle(-800,-132,1560,30);fill(c,(.90,.86,.78));c.rectangle(-800,66,1560,14);fill(c,(.36,.24,.28))
    for i in range(8):
        x=-700+i*200
        if abs(x-0)<10:pass
        R(c,x-12,-104,24,7,3);fill(c,(1,.95,.75));L.append((x,-92,150,(1,.80,.52),.25))
    c.restore();R(c,-800,-132,1560,210,26);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    cols=[((.62,.28,.22),(.30,.20,.14)),((.42,.46,.28),(.80,.60,.30)),((.40,.34,.58),(.12,.10,.12)),((.75,.55,.30),(.50,.26,.14))]
    for i in range(-5,6):
        x=i*128;seat(c,x,66,(.24,.38,.56) if not modern else (.22,.30,.38))
        kw=dict(legs=((1.5,1.45),(1.35,1.3)),hip=47)
        if i==0:
            if modern:man(c,x-18,66,1,arms=((.5,.9),(.3,.9)),phones=(.15,.15,.18),look=-.12,**ME,**kw)
            elif mode=='cover':man(c,x-18,66,1,arms=((2.5,1.55),(2.35,1.6)),mood=1,phones=(.2,.2,.22),lean=.05*sin(t*30),**ME,**kw)
            elif mode=='phones':man(c,x-18,66,1,arms=((1.2,1.5),(.3,.9)),phones=(.2,.2,.22),**ME,**kw)
            else:man(c,x-18,66,1,arms=((1.0,1.2),(.3,.9)),**ME,**kw)
        elif i%3!=1:
            sh_,cp=cols[i%4];man(c,x-18,66,1,arms=((.5,.9),(.3,.9)),shirt=sh_,cap=cp,hat=False,phones=(.9,.9,.92) if modern and i%2 else None,**kw)
    # hold
    R(c,-700,104,1300,54,12);F(c,(.30,.31,.36),4)
    g=random.Random(5);x=-680
    while x<560:
        w=g.uniform(40,80);h=g.uniform(24,42);R(c,x,154-h,w,h,5);F(c,[(.70,.36,.22),(.28,.45,.48),(.55,.42,.28),(.75,.62,.30)][int(x)%4],3);x+=w+6
    # wing + engine
    poly(c,[(-330,120),(330,120),(120,210),(-420,230)]);c.close_path();F(c,(.74,.76,.80),6)
    st(c,[(70,180),(60,250)],(.6,.62,.68),34,1,6);eng(c,60,330,t)
    for i in range(6):
        p=(t*1.1+i/6)%1;c.new_path();c.arc(60,330,130+330*p,-pi*.80,-pi*.20);c.set_source_rgba(*OR,.75*sin(pi*p));c.set_line_width(10);c.stroke()
def prop(c,t,L,u,mode):
    """small endurance plane, invented shape"""
    for s_,y in((1,-20),):poly(c,[(-120,-58),(60,-58),(30,-98),(-150,-98)]);c.close_path();F(c,(.80,.82,.84),5)
    c.new_path();c.move_to(-330,-10);c.curve_to(-300,-110,-120,-125,60,-112);c.curve_to(200,-100,290,-60,300,0);c.curve_to(290,60,200,96,60,104);c.curve_to(-140,112,-300,80,-330,-10);c.close_path();F(c,(.95,.95,.93),7)
    c.save();c.new_path();c.move_to(-270,-10);c.curve_to(-250,-86,-110,-98,50,-90);c.curve_to(150,-80,200,-50,200,0);c.curve_to(200,50,150,76,50,80);c.curve_to(-120,86,-250,66,-270,-10);c.close_path();c.clip();c.set_source(lg(0,-90,0,90,[(0,(.30,.32,.40)),(1,(.16,.17,.22))]));c.paint()
    R(c,-40,-82,190,46,20);c.set_source(lg(0,-82,0,-36,[(0,(.16,.26,.50)),(1,(.95,.62,.42))]));c.fill()
    R(c,120,-34,60,110,8);F(c,(.26,.27,.32),4)
    al=mode=='alarm'
    for j in range(6):c.new_path();c.arc(136+(j%2)*26,-14+(j//2)*26,8,0,7);F(c,(1,.2,.15) if al and sin(t*18)>0 else (.35,.85,.6) if j%3 else (.95,.8,.3),2.5)
    kw=dict(legs=((1.45,1.2),(1.3,1.1)),hip=44)
    if mode=='hurt':man(c,40,76,1,.92,arms=((2.5,1.55),(2.35,1.6)),mood=1,lean=.06*sin(t*34),**ME,**kw)
    elif mode=='alarm':
        man(c,40,76,1,.92,arms=((1.0,1.0),(.8,.9)),phones=(.86,.30,.20),look=-.1,**ME,**kw)
    else:man(c,40,76,1,.92,arms=((1.3,.4),(1.1,.5)),phones=(.15,.15,.18),**ME,**kw)
    if mode!='hurt':man(c,-130,78,1,.92,arms=((.5,.9),(.3,.9)),phones=(.15,.15,.18) if mode=='nine' else (.86,.30,.20),shirt=(.62,.28,.22),cap=(.36,.22,.14),hat=False,legs=((1.5,1.45),(1.35,1.3)),hip=47)
    c.restore();c.new_path();c.move_to(-270,-10);c.curve_to(-250,-86,-110,-98,50,-90);c.curve_to(150,-80,200,-50,200,0);c.curve_to(200,50,150,76,50,80);c.curve_to(-120,86,-250,66,-270,-10);c.close_path();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    L.append((60,-40,260,(1,.80,.55) if not al else (1,.2,.12),0 if not al or sin(t*18)>0 else .6))
    R(c,228,-62,78,124,14);F(c,(.55,.58,.64),5)
    for j in range(5):st(c,[(240,-44+j*22),(294,-44+j*22)],(.3,.31,.36),4)
    for x,d in((318,1),(-342,-1)):
        c.new_path();c.arc(x,0,17,0,7);F(c,(.86,.30,.20),4);h=150*abs(cos(t*27))+14;c.save();c.translate(x+d*16,0);c.scale(.12,1);c.new_path();c.arc(0,0,150,0,7);c.restore();fill(c,(.85,.88,.92),.35);st(c,[(x+d*16,-h),(x+d*16,h)],(.25,.25,.28),9)
    poly(c,[(-200,68),(170,68),(120,108),(-260,112)]);c.close_path();F(c,(.82,.84,.87),5)
    rings(c,262,0,t,OR,60,430,6,pi*.78,pi*1.22,9,1.6,.5 if mode!='nine' else .4)
def P0(t):
    a={};S9=SUB(9);S11=SUB(11);S8=SUB(8);S12=SUB(12)
    a['foam']=es((t-T[3]-.5)/.7);a['hi']=1-es((t-T[3]-1.1)/.6)
    a['vol']=tr(t,[(T[1]+.9,.45),(T[2],.45),(T[2]+.6,1.5),(T[3]-.2,1.5),(T[3]+.2,.45),(T[4],.45),(T[4]+.4,0),(END,0)])
    a['mic']=es((t-T[6]-.1)/.6);a['cir']=es((t-T[7]-.05)/.5)
    a['anti']=es((t-T[7]-1.5)/.7)
    a['dl']=tr(t,[(T[7],2.3),(S8[0],2.3),(S8[1]-.1,1.6),(S8[1]+.45,0),(S9[0]+.1,0),(S9[0]+1.1,pi),(T[10]+.5,pi),(T[10]+1.5,0),(END,0)])
    a['howl']=bump(t,S11[1]-.05,T[12]+.25,.25);a['filt']=es((t-T[12]-.3)/.5)
    a['calm']=0
    if t>T[17]-.2:a.update(foam=1,hi=0,vol=0,mic=1,cir=1,anti=1,dl=0,howl=0,filt=1)
    return a
LOAMP=78
def cupw(c,t,L,a,who,x0,x1,y0,y1):
    skin=(.95,.72,.56)
    c.rectangle(x0,y0,x1-x0,y1-y0);c.set_source(lg(0,-700,0,800,[(0,(.36,.27,.36)),(.5,(.50,.35,.36)),(1,(.26,.19,.28))]));c.fill()
    # air dots outside
    X=int(x0//34)*34-34
    while X<-200:
        for j in range(int(y0//36)-1,int(y1//36)+2):
            xx=X+(17 if j%2 else 0);ph=2*pi*xx/300-7*t;dx=30*sin(ph)+a['hi_out']*5*sin(2*pi*xx/44-23*t);dn=-cos(ph);q=(.62,.52,.56)
            col=ml(q,OR,cl(dn)) if dn>0 else ml(q,(.34,.40,.62),cl(-dn));c.new_path();c.arc(xx+dx,j*36,7.5,0,7);fill(c,col,.85)
        X+=34
    # ---- head cross-section
    c.rectangle(290,y0,x1-290+5,y1-y0);fill(c,skin);c.rectangle(345,y0,x1-340,y1-y0);fill(c,(.90,.56,.48));c.rectangle(392,y0,x1-390,y1-y0);fill(c,(.97,.86,.68))
    g=random.Random(4)
    for i in range(120):c.new_path();c.arc(g.uniform(400,860),g.uniform(-900,1000),g.uniform(3,9),0,7);fill(c,(.78,.70,.56),.5)
    c.rectangle(860,y0,x1-850,y1-y0);fill(c,(.90,.52,.56))
    for i in range(int(y0//90)-1,int(y1//90)+2):
        c.new_path();c.move_to(868,i*90);c.curve_to(1000,i*90-40,960,i*90+80,1130,i*90+30);c.set_source_rgba(.66,.28,.36,.8);c.set_line_width(10);c.stroke()
    st(c,[(290,y0),(290,y1)],INK,6);st(c,[(860,y0),(860,y1)],(.55,.30,.32),7)
    # ear flap
    c.new_path();c.move_to(292,-170);c.curve_to(228,-190,206,-110,214,-70);c.curve_to(224,-30,262,-40,292,-58);c.close_path();F(c,skin,5)
    c.new_path();c.move_to(292,58);c.curve_to(256,50,236,74,240,112);c.curve_to(246,158,276,160,292,150);c.close_path();F(c,skin,5)
    # canal
    c.new_path();c.move_to(286,-56);c.curve_to(400,-44,480,-60,600,-74);c.line_to(600,74);c.curve_to(480,60,400,46,286,56);c.close_path();c.set_source(lg(286,0,600,0,[(0,(.62,.34,.32)),(1,(.36,.16,.20))]));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    R(c,604,-92,150,184,40);F(c,(.42,.22,.26),5)
    nL=a['lo'];resid=lambda x:nL*lo(x,t)-a['anti']*nL*sin(2*pi*x/300-7*t+a['dl'])
    ex=10*(resid(600)+.5*a['vol']*sin(t*25)+a['hi']*.5*hi(600,t)+a['howl']*1.6*sin(t*60))
    # ossicles + cochlea + nerve
    bad=cl((a['vol']-1)*2)+cl(abs(nL*(1 if a['dl']>2.6 else 0)))*a['anti']+a['howl'];bad=cl(bad)
    st(c,[(604+ex,0),(640+ex*.7,-34),(676+ex*.4,-6)],(.95,.92,.82),11,1,5)
    c.new_path()
    for i in range(0,130):
        q=i*.1;rr=62-4.4*q;c.line_to(770+rr*cos(q+pi),4+rr*sin(q+pi))
    c.set_source_rgb(*INK);c.set_line_width(27);c.stroke_preserve();c.set_source_rgb(*ml((.60,.50,.80),(1,.25,.2),bad*(.6+.4*sin(t*20))));c.set_line_width(20);c.stroke()
    c.new_path();c.move_to(600,-76);c.curve_to(616+ex*2.4,-30,616+ex*2.4,30,600,76);c.set_source_rgb(*INK);c.set_line_width(17);c.stroke_preserve();c.set_source_rgb(*ml((.98,.86,.80),(1,.2,.15),bad));c.set_line_width(10);c.stroke()
    if bad>.2:L.append((600,0,330,(1,.15,.08),1-bad*.9))
    # ---- shell
    def shell():
        c.new_path();c.move_to(214,-372);c.curve_to(-80,-392,-380,-330,-392,0);c.curve_to(-380,330,-80,392,214,372);c.close_path()
    shell();c.save();c.clip();c.set_source(lg(-390,0,214,0,[(0,(.17,.20,.28)),(1,(.28,.32,.42))]));c.paint()
    for i in range(-5,6):st(c,[(i*62,-400),(i*62,400)],(.13,.15,.21),3)
    for i in range(-6,7):st(c,[(-400,i*62),(230,i*62)],(.13,.15,.21),3)
    c.rectangle(-400,302,640,120);fill(c,(.12,.13,.18));st(c,[(-400,302),(230,302)],(.55,.60,.70),6)
    if a['foam']>0:
        c.save();c.translate(0,-820*(1-a['foam']))
        for i in range(9):
            y=-372+i*84;xw=-382+abs(i-4)**2*9;R(c,xw,y,118,80,16);F(c,(.93,.78,.36),4);g=random.Random(i)
            for _ in range(16):c.new_path();c.arc(xw+g.uniform(10,108),y+g.uniform(10,70),g.uniform(3,7),0,7);fill(c,(.72,.55,.20),.9)
        c.restore()
    c.restore();shell();c.set_source_rgb(*INK);c.set_line_width(40);c.stroke_preserve();c.set_source_rgb(.86,.30,.20);c.set_line_width(29);c.stroke_preserve();c.set_source_rgba(1,1,1,.22);c.set_line_width(6);c.stroke()
    for y in(-388,264):R(c,196,y,100,124,44);F(c,(.20,.20,.24),6);R(c,210,y+16,26,92,13);fill(c,(.34,.34,.40))
    # rig
    for x in(60,):st(c,[(x,-372),(x,-92)],(.55,.60,.70),9,1,5)
    if a['mic']>0:
        dy=-300*(1-a['mic']);st(c,[(170,-372),(170,-118+dy)],(.30,.32,.38),6,1,4)
        c.save();c.translate(170,-92+dy);k=1+.06*sin(t*20);c.scale(k,k);R(c,-21,-34,42,64,20);F(c,(.80,.83,.88),4.5)
        for j in range(4):st(c,[(-13,-20+j*13),(13,-20+j*13)],(.35,.37,.42),4)
        c.restore();c.new_path();c.arc(170,-50+dy,5,0,7);fill(c,(1,.25,.15))
    if a['cir']>0:
        c.save();c.translate(0,460*(1-a['cir']));st(c,[(170,-110),(120,-200),(-150,-200),(-150,130)],(.95,.65,.25),6,1,4);st(c,[(-70,210),(60,210),(60,70)],(.12,.72,.72),6,1,4)
        R(c,-236,120,172,182,12);F(c,(.30,.46,.52),6);R(c,-222,134,144,84,8);F(c,(.06,.10,.14),4);c.save();R(c,-220,136,140,80,7);c.clip()
        k=es((sin(t*2.4)+.55)/1.0);wav(c,-222,-78,lambda x:176+24*sin(x/13-t*7),OR,5,.55);wav(c,-222,-78,lambda x:176+24*sin(x/13-t*7)*(1-2*k),TE,7);c.restore()
        for j in range(3):c.new_path();c.arc(-206+j*26,240,8,0,7);F(c,[(1,.3,.2),(1,.8,.25),(.3,.85,.5)][j],2.5)
        st(c,[(-96,262),(-96+34*sin(t*2.4),226)],(.7,.72,.76),7,1,4);c.new_path();c.arc(-96+34*sin(t*2.4),222,9,0,7);F(c,(1,.3,.2),3);c.restore()
        L.append((-150,176,200,(.45,.95,1),1-a['cir']*.8))
    # waves
    foamx=-262
    out=lambda x:LOAMP*(nL*lo(x,t)+a['hi_out']*.34*hi(x,t))
    wav(c,x0-20,-400,out,OR,20,1,8,5)
    wav(c,-392,foamx,lambda x:LOAMP*(nL*lo(x,t)+a['hi_out']*.34*hi(x,t)*lerp(1,cl((foamx-x)/130),a['foam'])),OR,17,.95,7,5)
    res=lambda x:LOAMP*(resid(x)+a['hi']*.34*hi(x,t))*(1 if x<250 else lerp(1,.62,es((x-250)/90)))
    inn=lambda x:LOAMP*(nL*lo(x,t)+a['hi']*.34*hi(x,t))*(1 if x<250 else lerp(1,.62,es((x-250)/90)))
    if a['anti']>.02:
        wav(c,foamx,596,inn,OR,9,.42);wav(c,96,596,lambda x:-LOAMP*a['anti']*nL*sin(2*pi*x/300-7*t+a['dl'])*(1 if x<250 else lerp(1,.62,es((x-250)/90))),TE,11,.75)
        wav(c,foamx,96,inn,OR,17,1,7,5);wav(c,290,596,res,CRM if not bad>.4 else (1,.35,.22),17,1,8,5)
    else:wav(c,foamx,596,inn,OR,17,1,7,5)
    # speaker
    lit=max(a['anti'],cl(a['vol']));d=5*sin(t*40)*lit
    R(c,24,-96,44,192,12);F(c,(.30,.33,.40),5);poly(c,[(66,-30),(106+d,-84),(106+d,84),(66,30)]);c.close_path();F(c,ml((.50,.53,.60),TE,a['anti']),5);c.new_path();c.save();c.translate(72+d,0);c.scale(.5,1);c.arc(0,0,24,0,7);c.restore();F(c,(.16,.17,.22),4)
    if a['anti']>.1:L.append((120,0,230,(.35,1,1),1-.7*a['anti']))
    # music notes
    if a['vol']>.03:
        for i in range(8):
            p=(t*.75+i/8)%1;x=120+470*p;y=(58+26*sin(i*9))*(-1 if i%2 else 1)*(1-.45*p)+10*sin(t*5+i);s=(.8+.9*a['vol'])*(1-.25*p);al=sin(pi*p)
            c.save();c.translate(x,y);c.scale(s,s);st(c,[(8,0),(8,-34),(22,-28)],(1,.50,.72),5,al,4);c.new_path();c.arc(0,2,9.5,0,7);c.set_source_rgba(*INK,al);c.set_line_width(4);c.stroke_preserve();fill(c,(1,.50,.72),al);c.restore()
    if a['howl']>.02:
        for i in range(5):
            p=(t*2.6+i/5)%1;g=random.Random(int(t*24)+i);P=[(110+12*j+(60*p-10),-12*j+g.uniform(-15,15)) for j in range(6)];st(c,P,(1,.22,.16),9,a['howl'],4)
        rings(c,150,-40,t,(1,.2,.15),20,250,6,0,2*pi,9,2.6,a['howl']);L.append((150,-40,420,(1,.15,.1),1-a['howl']*.9))
    if a['filt']>0 and t<T[13]:
        pass
    # tiny you
    m=who(t)
    if m:
        x,y,d_,kw,wk=m
        if wk:walk(c,x,y,t,d_,s=1.05,**ME)
        else:man(c,x,y,d_,1.05,**{**ME,**kw})
    L.append((-40,-230,360,(1,.84,.60),.1));st(c,[(-100,-372),(-100,-262)],(.3,.3,.34),5);poly(c,[(-130,-236),(-70,-236),(-84,-264),(-116,-264)]);c.close_path();F(c,(.95,.75,.30),4)
def who(t):
    S9=SUB(9);b=.05*sin(t*2)
    if t<T[2]:return (-60,300,1,dict(arms=((.2+b,.2),(-.2,.2)),look=-.15),0)
    if t<T[3]:return (-60,300,1,dict(arms=((2.5,1.55),(2.35,1.6)),mood=1),0)
    if t<T[3]+1.3:return (tr(t,[(T[3],-60),(T[3]+.5,-200),(END,-200)]),300,-1,dict(arms=((2.2+.1*sin(t*14),.3),(1.9,.3))),0)
    if t<T[5]:return (-180,300,-1,dict(arms=((1.55,.1),(1.45,.1)),lean=.28,legs=((.1,.0),(-.7,.1)),mood=t>T[4]),0)
    if t<T[6]:
        k=(t-SUB(5)[2]);return (-180,300,-1,dict(arms=((1.5,.15),(-.2,.2)) if k<0 else ((1.2+.35*sin(t*9),.4),(1.3+.35*sin(t*9),.3)),lean=.15),0)
    if t<T[6]+.9:return (tr(t,[(T[6],-180),(T[6]+.8,120),(END,120)]),300,1,{},1)
    if t<T[7]:return (120,300,1,dict(arms=((2.8+.1*sin(t*8),.1),(2.6,.1)),look=-.4),0)
    if t<T[7]+.9:return (tr(t,[(T[7],120),(T[7]+.8,-18),(END,-18)]),300,-1,{},1)
    if SUB(8)[1]<t<S9[0]:q=abs(sin(t*8));return (-10,300-18*q,1,dict(arms=((2.7+.2*q,.1),(-2.7,-.1)),mood=1),0)
    if S9[0]+.8<t<T[10]+.4 or SUB(11)[1]-.1<t<T[12]+.2:return (-10+3*sin(t*50),300,1,dict(arms=((2.5,1.55),(2.35,1.6)),mood=1,lean=.12),0)
    return (-16,300,-1,dict(arms=((1.25+.45*sin(t*2.4),.2),(1.0,.5)),lean=.12),0)
# ---------- cameras / scenes
def camA(t):return tr(t,[(0,(120,40,.62)),(T[0]+1.1,(90,30,.70)),(SUB(0)[1]+.1,(60,60,1.0)),(T[1]-.1,(30,10,1.35)),(T[1]+.75,(-12,-35,4.2)),(END,(-12,-35,5))])
def camB(t):
    S=SUB;K=[(T[1]+.6,(150,0,.95)),(T[1]+1.3,(130,0,1.06)),(T[2]-.1,(180,0,1.1)),(T[2]+.4,(380,0,1.35)),(S(2)[1],(430,0,1.45)),(T[3]-.1,(450,0,1.6)),(T[3]+.4,(-110,10,1.15)),(T[4]-.1,(-130,10,1.25)),(T[4]+.4,(-90,0,1.2)),(T[4]+1.5,(330,0,1.25)),(T[5]-.15,(360,0,1.3)),
     (T[5]+.5,(-640,0,1.15)),(S(5)[2]-.1,(-600,0,1.25)),(S(5)[2]+.5,(-180,30,1.1)),(T[6]-.05,(-170,30,1.15)),(T[6]+.6,(60,30,1.25)),(T[7]-.05,(90,10,1.4)),(T[7]+.6,(-60,90,1.35)),(S(7)[1],(-60,90,1.45)),(S(7)[1]+.7,(160,20,1.15)),(T[8],(190,20,1.15)),(S(8)[1]-.1,(380,0,1.45)),(S(8)[1]+.8,(300,20,1.12)),(T[9]-.1,(240,30,1.08)),
     (T[9]+1.0,(300,10,1.25)),(S(9)[2],(400,0,1.4)),(T[10]-.1,(420,0,1.55)),(T[10]+.6,(40,90,1.3)),(T[11]-.1,(150,40,1.2)),(S(11)[1],(150,0,1.35)),(T[12]-.1,(150,-20,1.75)),(T[12]+.6,(60,30,1.15)),(S(12)[1]+.5,(-100,20,1.2)),(T[13],(-100,20,1.25)),
     (T[17]-.2,(430,0,1.3)),(T[17]+1.0,(400,0,1.25)),(END-1.6,(230,20,1.0)),(END,(200,20,.86))]
    x,y,z=tr(t,K)
    if SUB(9)[2]<t<T[10]+.2 or SUB(11)[1]<t<T[12]:x+=6*sin(t*71);y+=6*cos(t*83)
    return x,y,z
def camP(t):return tr(t,[(T[13]-.2,(40,0,.62)),(T[13]+1,(20,0,.72)),(T[14]-.1,(0,0,.8)),(T[14]+.6,(90,0,1.35)),(T[15]-.1,(60,0,1.45)),(T[15]+.4,(-10,0,1.6)),(T[16],(0,0,1.0))])
def camM(t):return tr(t,[(T[16]-.2,(40,20,.8)),(T[16]+.9,(0,-20,1.6)),(T[17]+.3,(-12,-35,4)),(END,(-12,-35,5))])
LW,LH=270,480
def compose(t,world,cv,am,tags,ct,cfg=None,rot=0):
    cx,cy,z=cv;sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_tolerance(.25);L=[]
    P=lambda x,y:((x-cx)*z+540,(y-cy)*z+860)
    m=2.0 if rot else 1.0;x0,x1=cx-560*m/z,cx+560*m/z;y0,y1=cy-880*m/z,cy+1080*m/z
    c.save();c.translate(540,860)
    if rot:c.rotate(rot)
    c.scale(z,z);c.translate(-cx,-cy);cfg=cfg or {}
    if world=='A':
        mod=cfg.get('modern');skyA(c,t,x0,x1,y0,y1,*( ((.08,.09,.24),(.98,.56,.36)) if not mod else ((.20,.48,.82),(.80,.92,.98))),n=0 if mod else .8)
        clouds(c,t,x0,x1,-900,-260,70,(.86,.62,.62) if not mod else (1,1,1),3);clouds(c,t,x0,x1,520,1300,160,(.98,.74,.62) if not mod else (1,1,1),5,16,.9)
        jet(c,t,L,mod,0,cfg.get('mode'))
    if world=='P':
        skyA(c,t,x0,x1,y0,y1,*cfg.get('sky',((.05,.08,.22),(.40,.42,.66))),n=1);clouds(c,t,x0,x1,-900,-230,120,(.40,.44,.62),3);clouds(c,t,x0,x1,330,1300,320,(.56,.58,.76),5,18,.9)
        prop(c,t,L,0,cfg['mode'])
    if world=='B':
        a=P0(t);a.setdefault('lo',1);a.setdefault('hi_out',1);a.update(cfg.get('a',{}));cupw(c,t,L,a,cfg.get('who',who),x0,x1,y0,y1)
    if 'draw' in cfg:cfg['draw'](c,L)
    c.restore()
    l=C.ImageSurface(C.FORMAT_RGB24,LW,LH);q=C.Context(l);q.set_source_rgb(*am);q.paint();q.scale(LW/W,LH/H);q.set_operator(C.OPERATOR_ADD);nt=1-min(1,sum(am)/3)
    for x,y,r,k,off in L:
        a=(1-off)*(.3+1.1*nt)*(1+.04*sin(t*17+x));X,Y=P(x,y);gr=C.RadialGradient(X,Y,0,X,Y,r*z);gr.add_color_stop_rgba(0,*k,cl(a));gr.add_color_stop_rgba(.35,*k,cl(a*.62));gr.add_color_stop_rgba(1,*k,0);q.set_source(gr);q.paint()
    c.save();c.set_operator(C.OPERATOR_MULTIPLY);c.scale(W/LW,H/LH);c.set_source_surface(l,0,0);c.get_source().set_filter(C.FILTER_BILINEAR);c.paint();c.restore()
    c.save();c.set_operator(C.OPERATOR_ADD)
    for x,y,r,k,off in L:
        X,Y=P(x,y);r2=min(r*.42*z,700);gr=C.RadialGradient(X,Y,0,X,Y,r2);gr.add_color_stop_rgba(0,*k,.34*(1-off)*(.3+nt));gr.add_color_stop_rgba(1,*k,0);c.set_source(gr);c.rectangle(X-r2,Y-r2,2*r2,2*r2);c.fill()
    c.restore()
    for i0,i1,A_,B_,wx,wy,X,Y in tags:
        k=pop(t-i0)*(1-es((t-i1)/.2))
        if k>.01:tag(c,A_,B_,X,Y,k,P(wx,wy) if wx is not None else None)
    return sf
def finish(sf,ct):
    c=C.Context(sf);c.set_line_join(C.LINE_JOIN_ROUND)
    v=C.RadialGradient(540,820,650,540,820,1250);v.add_color_stop_rgba(0,0,0,0,0);v.add_color_stop_rgba(1,0,0,.03,.55);c.set_source(v);c.paint()
    for a,b,w,hl in WORDS:
        if a<=ct<b+.06 and not any(a2<=ct and a2>a for a2,_,_,_ in WORDS):
            k=.8+.2*pop((ct-a)*1.6);c.save();c.translate(540,1385);c.scale(k,k);text(c,w,0,0,92,YE if hl else (1,1,1),20);c.restore()
    return sf
S=SUB
TG=[(T[0]+.1,S(0)[1]+.2,'1978','Zurich to Boston',None,0,540,300),(S(1)[0]+1.2,T[2]-.1,'MUSIC','buried in engine noise',330,60,540,300),(S(2)[1]+.1,T[3]-.1,'EARDRUM','taking a beating',604,-60,540,300),(S(3)[1]+.1,T[4]-.1,'FOAM','soaks up short, sharp waves',-300,-120,560,300),(T[4]+1.2,T[5]-.1,'LOW RUMBLE','long waves slip through',330,-50,540,300),
 (T[5]+.5,S(5)[2]-.1,'SOUND WAVE','air squeezing and stretching',-640,-120,540,300),(T[6]+.8,T[7]-.1,'MICROPHONE','next to the speaker',170,-92,480,300),(T[7]+.75,S(7)[1]+.2,'CIRCUIT','flips the wave',-150,140,560,300),(S(7)[1]+.6,T[8]+.2,'ANTI-NOISE','the exact opposite',140,40,540,300),(S(8)[1]+.4,T[9]-.15,'SILENCE','two waves, zero sound',470,0,540,300),
 (S(9)[0]+.8,T[10]-.05,'OUT OF SYNC','noise plus noise',470,-40,540,300),(T[10]+.5,T[11]-.1,'FASTER CIRCUIT','no time to fall behind',-150,140,540,300),(S(11)[1],T[12]-.05,'FEEDBACK','the mic hears itself',170,-92,540,300),(T[12]+.5,S(12)[1]+.1,'CIRCUIT','cancels the low notes',-150,140,540,300),(S(12)[1]+.35,T[13]-.15,'FOAM','blocks the high notes',-310,-120,540,300),
 (T[13]+.2,T[14]-.15,'1986','around the world, no stops',None,0,540,300),(T[14]+.5,T[15]-.1,'ENGINE','arm\'s length from your ears',262,-40,540,300),(T[15]+.2,T[16]-.2,'YOUR PROTOTYPE','an early anti-noise headset',38,-38,540,300),(S(17)[1]+.2,END-.7,'STILL THERE','noise and anti-noise',440,20,540,300)]
AMB=lambda t:tr(t,[(0,(.92,.78,.74)),(T[1],(.92,.80,.78))])
BAM=(.80,.72,.74)
def blend(a,b,k):
    c=C.Context(a);c.set_source_surface(b,0,0);c.paint_with_alpha(k);return a
def story(t,ct):
    def A():return compose(t,'A',camA(t),(.80,.70,.76),TG,ct,dict(mode='none' if t<T[1]-.05 else 'phones'))
    def B():return compose(t,'B',camB(t),BAM,TG,ct)
    def Pq():
        def glob(c,L):pass
        return compose(t,'P',camP(t),(.52,.54,.74),TG,ct,dict(mode='nine'))
    def M():return compose(t,'A',camM(t),(1,1,1),TG,ct,dict(modern=True))
    cuts=[(T[1]+.75,A,B),(T[13]-.1,B,Pq),(T[16]-.1,Pq,M),(T[17]+.55,M,B)]
    cur=A
    for x,f,g in cuts:
        if t>=x-.15 and t<x+.15:return finish(globe(blend(f(),g(),(t-x+.15)/.3),t),ct)
        if t>=x+.15:cur=g
    return finish(globe(cur(),t),ct)
def globe(sf,t):
    k=pop(t-T[13]-.6)*(1-es((t-T[14]-.0)/.2))
    if k>.01:
        c=C.Context(sf);c.set_line_cap(C.LINE_CAP_ROUND);c.translate(815,545);c.scale(k*.82,k*.82);c.new_path();c.arc(0,0,165,0,7);c.save();c.clip();c.set_source_rgb(.14,.42,.62);c.paint()
        for i in range(7):
            g=random.Random(i+2);x=((g.uniform(0,520)-t*70)%520)-260;y=g.uniform(-110,110)
            for j in range(6):c.new_path();c.arc(x+g.uniform(-46,46),y+g.uniform(-30,30),g.uniform(20,40),0,7);fill(c,(.42,.62,.34))
        c.restore();c.new_path();c.arc(0,0,165,0,7);c.set_source_rgb(*CRM);c.set_line_width(12);c.stroke()
        p=cl((t-T[13]-.7)/2.6);c.save();c.scale(1,.34);c.new_path();c.arc(0,0,200,pi*.5,pi*.5+2*pi*p+.01);c.restore();c.set_source_rgb(*YE);c.set_line_width(10);c.stroke();a=pi*.5+2*pi*p;c.new_path();c.arc(200*cos(a),68*sin(a),15,0,7);F(c,(.95,.35,.2),4,CRM)
    return sf
def qbox(u,t):
    def d(c,L):
        pass
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source(lg(0,0,0,H,[(0,(.10,.13,.24)),(1,(.05,.06,.12))]));c.paint()
    z=1.12+.03*u;c.translate(540,820);c.scale(z,z)
    X=-520
    while X<-190:
        for j in range(-22,34):
            xx=X+(17 if j%2 else 0);ph=2*pi*xx/300-7*t;dn=-cos(ph);c.new_path();c.arc(xx+30*sin(ph),j*36,7.5,0,7);fill(c,ml((.28,.30,.42),OR,cl(dn)),.9)
        X+=34
    wav(c,-520,-190,lambda x:95*lo(x,t)+26*hi(x,t),OR,24,1,9,5);wav(c,190,520,lambda x:2*sin(x/20-t*9),CRM,18,1,8)
    R(c,-190,-260,380,520,150);F(c,(.86,.30,.20),12);R(c,-140,-210,280,420,110);F(c,(.12,.13,.18),9)
    k=pop(u-.15)
    c.save();c.scale(max(k,.01)*(1+.04*sin(u*8)),max(k,.01)*(1+.04*sin(u*8)));text(c,'?',0,120,360,YE,30);c.restore()
    return sf
def full(t):
    if t>=HL:return story(t-HL,t)
    RW=HL-.62
    if t>=RW:
        k=(t-RW)/.62;sf=story(lerp(T[13]-.4,.02,es(k)),t);c=C.Context(sf);g=random.Random(int(t*30))
        for i in range(15):c.rectangle(0,g.uniform(0,H),W,g.uniform(2,16));c.set_source_rgba(1,1,1,g.uniform(.08,.3));c.fill()
        c.set_line_join(C.LINE_JOIN_ROUND)
        for dx in(-95,25):poly(c,[(540+dx+80,700),(540+dx,760),(540+dx+80,820)]);c.close_path();F(c,(1,1,1),8)
        return sf
    if t<K4[1]-.08:
        q=7;sf=compose(t,'P',tr(t,[(0,(130,-8,1.75)),(K4[1],(90,-12,2.15))]) if 0 else (lerp(150,62,es(t/1.6))+q*sin(t*61)/3,-4+q*cos(t*73)/3,lerp(2.0,3.3,es(t/1.6))),(.74,.58,.60),[],t,dict(mode='hurt',sky=((.12,.07,.16),(.86,.36,.22))))
        return finish(sf,t)
    if t<K4[2]-.08:
        u=t-K4[1];a=dict(foam=1,hi=0,vol=0,mic=0,cir=0,anti=0,dl=0,howl=0,filt=0,hi_out=1)
        wh=lambda tt:(-180,300,-1,dict(arms=((1.55,.1),(1.45,.1)),lean=.3,legs=((.1,0),(-.7,.1)),mood=1),0)
        sf=compose(t,'B',tr(u,[(0,(-160,0,1.2)),(1.2,(-60,0,1.2)),(2.3,(400,0,1.45)),(4,(430,0,1.6))]),BAM,[],t,dict(a=a,who=wh));c=C.Context(sf)
        k=es((u-1.7)/.5);v=C.RadialGradient(540,800,300,540,800,1200);v.add_color_stop_rgba(0,.9,0,.05,0);v.add_color_stop_rgba(1,.9,0,.05,.45*k*(.6+.4*sin(u*14)));c.set_source(v);c.paint();return finish(sf,t)
    if t<K4[3]-.08:
        u=t-K4[2];r=.12+.34*es(u/1.8);sf=compose(t,'P',(40+6*sin(t*50),-5+6*cos(t*43),1.15+.2*u),(.50,.46,.62),[],t,dict(mode='alarm'),rot=r);c=C.Context(sf)
        if sin(t*18)>0:c.set_source_rgba(1,.05,.02,.20);c.paint()
        return finish(sf,t)
    return finish(qbox(t-K4[3]+.08,t),t)
if sys.argv[1]=='s':
    from PIL import Image
    ts=list(map(float,sys.argv[3:]));k=5;o=Image.new('RGB',(400*k,711*-(-len(ts)//k)))
    for i,t in enumerate(ts):f=full(t);o.paste(Image.frombuffer('RGB',(W,H),bytes(f.get_data()),'raw','BGRX',0,1).resize((400,711)),(i%k*400,i//k*711))
    o.save(sys.argv[2],quality=90)
else:
    n,a,b=sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -profile:v high -level 4.0 -crf 17 -maxrate 9800k -bufsize 18000k -preset fast -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{n}.mp4',shell=True,stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(bytes(full(i/FPS).get_data()))
    p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{n}.mp4',f'p_{n}.mp4')
