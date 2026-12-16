import numpy as np,cairocffi as C,cv2,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont
def sm(a,b,t):
    u=np.clip((np.asarray(t,float)-a)/(b-a),0,1);return u*u*(3-2*u)
W,H=270,480
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
PAL="0b0a14 14122a 1b1a3c 262552 343470 4a4a8c 6a6aa6 8a89bd a9a8d2 cfcfe8 f7f6ff efe2bd d8c79c b09a78 7a6858 ffe25a ffb52e ff7a2b d93b34 8f2438 4e1a33 e8938a c4666c 8ff0ff 3fc3e6 2a7fb0 ff4fa8 8cf07a 1f2f5e 5a2d4a 2a2f9a 4a48c8 7a3a9c b04aa0 e0508a ff6a5a ff9a5a ffc07a ffe6a8 141a5c".split()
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
def rr(c,x,y,w,h,r,rb=None):
    rb=r if rb is None else rb
    c.move_to(x+r,y);c.line_to(x+w-rb,y);c.arc(x+w-rb,y+rb,rb,-math.pi/2,0);c.line_to(x+w,y+h-rb);c.arc(x+w-rb,y+h-rb,rb,0,math.pi/2);c.line_to(x+r,y+h);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.line_to(x,y+r);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def lin(x0,y0,x1,y1,*s):
    g=C.LinearGradient(x0,y0,x1,y1)
    for i,c in enumerate(s):g.add_color_stop_rgb(i/(len(s)-1),*hx(c))
    return g
def lw(c,w,z):c.set_line_width(max(w,1.05/z))
