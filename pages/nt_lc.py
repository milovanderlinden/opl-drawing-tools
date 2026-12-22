import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
CP="#8e44ad"; CS="#f39c12"; CU="#27ae60"; CA="#8bc34a"; CC="#1fa2b8"; CK="#e67e22"; CCH="#16a085"; CCO="#2c5fd1"; CR="#2a7fb8"
def warn(x,y,s=1,c="#fff"): return f'<path d="M{x} {y-34*s:.0f} L{x+36*s:.0f} {y+28*s:.0f} H{x-36*s:.0f}Z" fill="none" stroke="{c}" stroke-width="{7*s:.0f}" stroke-linejoin="round"/><path d="M{x} {y-10*s:.0f} V{y+8*s:.0f}" {st(7*s,c)}/><circle cx="{x}" cy="{y+18*s:.0f}" r="{4*s:.0f}" fill="{c}"/>'
def bulb(x,y,s=1,c="#fff"): return f'<circle cx="{x}" cy="{y-8*s:.0f}" r="{24*s:.0f}" fill="none" stroke="{c}" stroke-width="{7*s:.0f}"/><path d="M{x-10*s:.0f} {y+24*s:.0f} H{x+10*s:.0f} M{x-8*s:.0f} {y+34*s:.0f} H{x+8*s:.0f}" {st(6*s,c)}/>'
def gift(x,y,s=1,c="#fff"): return f'<rect x="{x-30*s:.0f}" y="{y-10*s:.0f}" width="{60*s:.0f}" height="{40*s:.0f}" fill="none" stroke="{c}" stroke-width="{6*s:.0f}"/><rect x="{x-36*s:.0f}" y="{y-24*s:.0f}" width="{72*s:.0f}" height="{14*s:.0f}" fill="{c}"/><path d="M{x} {y-24*s:.0f} V{y+30*s:.0f}" {st(6*s,c)}/><path d="M{x} {y-24*s:.0f} q-22 -20 -24 0 M{x} {y-24*s:.0f} q22 -20 24 0" fill="none" stroke="{c}" stroke-width="{5*s:.0f}"/>'
def bars(x,y,s=1,c="#fff"): return ''.join(f'<rect x="{x-30*s+i*22*s:.0f}" y="{y+20*s-h*s:.0f}" width="{14*s:.0f}" height="{h*s:.0f}" fill="{c}"/>' for i,h in enumerate((20,34,48)))
def mega(x,y,s=1,c="#fff"): return f'<path d="M{x-30*s:.0f} {y-12*s:.0f} L{x+24*s:.0f} {y-34*s:.0f} V{y+34*s:.0f} L{x-30*s:.0f} {y+12*s:.0f}Z" fill="{c}"/><rect x="{x-42*s:.0f}" y="{y-12*s:.0f}" width="{14*s:.0f}" height="{24*s:.0f}" fill="{c}"/>'
def ppl(x,y,s=1,c="#fff"): return f'<circle cx="{x}" cy="{y-16*s:.0f}" r="{14*s:.0f}" fill="{c}"/><path d="M{x-24*s:.0f} {y+26*s:.0f} Q{x-24*s:.0f} {y+2*s:.0f} {x} {y+2*s:.0f} Q{x+24*s:.0f} {y+2*s:.0f} {x+24*s:.0f} {y+26*s:.0f}Z" fill="{c}"/>'
def coins(x,y,s=1,c="#fff",up=True):
    o=''.join(f'<ellipse cx="{x-14*s:.0f}" cy="{y+20*s-i*12*s:.0f}" rx="{22*s:.0f}" ry="{8*s:.0f}" fill="{c}" stroke="{c}"/>' for i in range(3))
    o+=f'<path d="M{x+26*s:.0f} {(y+24*s) if up else (y-20*s):.0f} V{(y-20*s) if up else (y+24*s):.0f}" {st(7*s,c)}/>'
    ay=(y-30*s) if up else (y+34*s); d=-1 if up else 1
    o+=f'<path d="M{x+14*s:.0f} {ay-d*12*s:.0f} L{x+26*s:.0f} {ay:.0f} L{x+38*s:.0f} {ay-d*12*s:.0f}" {st(7*s,c)}/>'
    return o
def shieldi(x,y,s=1,c="#fff"): return f'<path d="M{x} {y-34*s:.0f} L{x+30*s:.0f} {y-22*s:.0f} V{y+2*s:.0f} Q{x+30*s:.0f} {y+28*s:.0f} {x} {y+38*s:.0f} Q{x-30*s:.0f} {y+28*s:.0f} {x-30*s:.0f} {y+2*s:.0f} V{y-22*s:.0f}Z" fill="{c}"/>'
def canvas(x0,y0,W,H,s=1,gap=10):
    cw=(W-4*gap)/5; th=H*.72; bh=H-th-gap; hh=(th-gap)/2
    o=''
    def box(x,y,w,h,c,icon):
        return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{10*s:.0f}" fill="{c}"/>'+icon(x+w/2,y+min(h,hh)/2,s)
    o+=box(x0,y0,cw,th,CP,warn)
    o+=box(x0+cw+gap,y0,cw,hh,CS,bulb)+box(x0+cw+gap,y0+hh+gap,cw,hh,CK,bars)
    o+=box(x0+2*(cw+gap),y0,cw,th,CU,gift)
    o+=box(x0+3*(cw+gap),y0,cw,hh,CA,shieldi)+box(x0+3*(cw+gap),y0+hh+gap,cw,hh,CCH,mega)
    o+=box(x0+4*(cw+gap),y0,cw,th,CC,ppl)
    hw=(W-gap)/2
    o+=box(x0,y0+th+gap,hw,bh,CCO,lambda x,y,s: coins(x,y,s,up=False))+box(x0+hw+gap,y0+th+gap,hw,bh,CR,coins)
    return o
# header: canvas on a page with a pencil
o=f'<g filter="url(#sh)"><rect x="450" y="200" width="700" height="600" rx="18" fill="#fff"/></g>'
o+=canvas(480,230,640,540,.9,8)
header('lean-canvas-illustration',o)
o=canvas(60,60,1080,680,1.4,14)
panel('lean-canvas-canvas',o)
print('ok')
