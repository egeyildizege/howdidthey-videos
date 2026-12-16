import sys,subprocess
from raw import *
from post import *
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 270x480 -r 30 -i - -vf scale=1080:1920:flags=neighbor:out_color_matrix=bt709,format=yuv420p -c:v libx264 -preset veryfast -crf 12 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}',shell=True,stdin=subprocess.PIPE)
with sync_playwright() as q:
    g=start(q)
    for i in range(a,b):
        t=i/30;p.stdin.write(full(*shot(g,t),t).tobytes())
        if i%200==0:print(i,flush=True)
p.stdin.close();sys.exit(p.wait())
