from playwright.sync_api import sync_playwright
import sys,base64,io,time
from PIL import Image
A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']
ts=list(map(float,sys.argv[2:]));k=5;o=Image.new('RGB',(400*k,711*-(-len(ts)//k)))
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.text[:300]) if 'GPU stall' not in m.text else None)
    g.goto('file:///home/claude/v5/s.html');g.wait_for_function('window.ok',timeout=60000);a=time.time()
    for i,t in enumerate(ts):o.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f'draw({t})').split(',')[1]))).resize((400,711)),(i%k*400,i//k*711))
    print('s/frame',(time.time()-a)/len(ts))
o.save(sys.argv[1],quality=92)
