import cairocffi as C,math,json,random,sys,subprocess,os
from math import sin,cos,pi,exp,hypot
W,H,FPS=1080,1920,30
J=json.load(open('t.json'));T=J['T'];WORDS=J['words'];END=T[18];HL=J['H'];K4=J['K'];SUB=lambda n:[x for c,x in J['sub'] if c==n]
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
def paint(c,s,x,y,r,w=None,h=None,a=1):
    c.save()
    if w:c.rectangle(x,y,w,h);c.clip()
    c.translate(x,y);c.scale(1/r,1/r);c.set_source_surface(s,0,0);c.get_source().set_filter(C.FILTER_BILINEAR);c.paint_with_alpha(a) if a<1 else c.paint();c.restore()
# ---------- people
def man(c,x,y,d=1,s=1,legs=((.1,0),(-.1,0)),arms=((.15,.2),(-.15,.2)),lean=0,tool=None,look=0,shirt=(.10,.48,.50),cap=(.93,.70,.20),mood=0,hip=60,phones=None,hat=True):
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
    if hat:
        c.new_path();c.arc(0,-14,15.5,pi,0);c.close_path();F(c,cap,2.8);R(c,-17,-17,40,5.5,2.5);F(c,cap,2.4);R(c,-4,-31,8,5,2);fill(c,cap)
    else:c.new_path();c.move_to(-15,-2);c.curve_to(-19,-26,18,-28,17,-11);c.curve_to(6,-15,-2,-14,-7,-9);c.line_to(-8,0);c.close_path();F(c,cap,2.8)
    if phones:
        c.new_path();c.arc(-1,-8,19,pi*.95,pi*1.95);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke_preserve();c.set_source_rgb(*phones);c.set_line_width(4.5);c.stroke();R(c,-10,-12,13,19,6);F(c,phones,2.6)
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
def text(c,s,x,y,size,f,out=0,fam='Poppins',al=.5):
    c.select_font_face(fam,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);w=c.text_extents(s)[4];c.new_path();c.move_to(x-w*al,y);c.text_path(s)
    if out:c.set_source_rgba(.04,.03,.06,.95);c.set_line_width(out);c.stroke_preserve()
    c.set_source_rgb(*f);c.fill();return w
def tag(c,a,b,x,y,k,pt=None):
    if k<=0:return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(42);w1=c.text_extents(a)[4];c.set_font_size(27);w=max(w1,c.text_extents(b)[4])+56
    if pt:st(c,[(x,y+40),pt],(1,.96,.86),4,cl(k));c.new_path();c.arc(*pt,9,0,7);F(c,(.95,.36,.20),3,(1,.96,.86))
    c.save();c.translate(x,y);c.scale(k,k);R(c,-w/2,-58,w,112,16);F(c,(1,.96,.86),5);text(c,a,0,-8,42,(.80,.24,.12));text(c,b,0,32,27,INK);c.restore()
