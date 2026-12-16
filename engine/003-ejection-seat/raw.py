import sys,base64,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
from tl import E
def start(q):
    w=q.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=w.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.on('console',lambda m:print(m.text[:600],flush=True) if m.type in('error',) else None)
    g.goto('file:///home/claude/v10/s.html');g.wait_for_function('window.ok',timeout=60000);return g
def shot(g,t):
    r=g.evaluate(f'draw({t},{float(E(t))})');return Image.open(io.BytesIO(base64.b64decode(r['im'].split(',')[1]))).convert('RGB'),r['p']
if __name__=='__main__':
    with sync_playwright() as q:
        g=start(q);ims=[];
        for x in sys.argv[1:]:
            t0=time.time();ims.append(shot(g,float(x))[0].resize((360,640),0));print(x,round(time.time()-t0,2))
        n=6;S=Image.new('RGB',(360*n,640*(-(-len(ims)//n))))
        for i,m in enumerate(ims):S.paste(m,(i%n*360,i//n*640))
        S.save('raw.png')
