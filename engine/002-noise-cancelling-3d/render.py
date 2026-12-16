from playwright.sync_api import sync_playwright
import sys,base64,subprocess,os
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
p=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -profile:v high -level 4.0 -crf 16 -maxrate 9800k -bufsize 18000k -preset fast -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{n}.mp4',shell=True,stdin=subprocess.PIPE)
with sync_playwright() as q:
    w=q.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=w.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True))
    g.goto('file:///home/claude/v5/s.html');g.wait_for_function('window.ok',timeout=60000)
    for i in range(a,b):
        p.stdin.write(base64.b64decode(g.evaluate(f'draw({i/30})').split(',')[1]))
        if i%50==0:print(i,flush=True)
p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{n}.mp4',f'p_{n}.mp4')
