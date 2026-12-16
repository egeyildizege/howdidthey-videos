import json,sys
J=json.load(open('t.json'));W=J['words']
def mk(fn,font,size,bold,sp=0,italic=0,hl='&H8CD9FF&',low=0):
    f=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
    o=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,{font},{size},&H28100A14,&H0,&H28100A14,&H0,{bold},{italic},0,0,100,100,{sp},0,1,13,0,5,0,0,0,1
Style: T,{font},{size},&H00F6FBFF,&H0,&H00201820,&H0,{bold},{italic},0,0,100,100,{sp},0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    for i,(a,b,w,h) in enumerate(W):
        e=min(b+.08,W[i+1][0]) if i+1<len(W) else b+.3
        w=w.lower() if low else w;an=r"\fscx94\fscy94\t(0,110,\fscx100\fscy100)"
        o+=f"Dialogue: 0,{f(a)},{f(e)},S,,0,0,0,,{{\\pos(540,1388)\\blur14{an}}}{w}\n"
        o+=f"Dialogue: 1,{f(a)},{f(e)},T,,0,0,0,,{{\\pos(540,1384)\\blur0.4{an}{'\\\\c'.replace(chr(92)*2,chr(92))+hl if h else ''}}}{w}\n"
    open(fn,'w').write(o)
mk('cap.ass','Montserrat SemiBold',96,0,0,0,'&H55CFFF&')
