import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
PC=["#f6d860","#8fca6a","#3fb6e6","#8a86c8","#e56b7a","#f0a05a"]
def capitol(x,y,s): return f'<path d="M{x-30*s:.0f} {y-6*s:.0f} L{x} {y-30*s:.0f} L{x+30*s:.0f} {y-6*s:.0f}Z" fill="#fff"/>'+''.join(f'<rect x="{x-24*s+j*16*s:.0f}" y="{y-2*s:.0f}" width="{8*s:.0f}" height="{24*s:.0f}" fill="#fff"/>' for j in range(4))+f'<rect x="{x-32*s:.0f}" y="{y+22*s:.0f}" width="{64*s:.0f}" height="{6*s:.0f}" fill="#fff"/>'
def coins(x,y,s): return ''.join(f'<ellipse cx="{x}" cy="{y+18*s-k*12*s:.0f}" rx="{24*s:.0f}" ry="{8*s:.0f}" fill="#fff" stroke="{PC[1]}" stroke-width="{2*s:.0f}"/>' for k in range(4))
def chip(x,y,s): return f'<rect x="{x-20*s:.0f}" y="{y-20*s:.0f}" width="{40*s:.0f}" height="{40*s:.0f}" rx="{5*s:.0f}" fill="#fff"/>'+''.join(f'<path d="M{x-12*s+j*12*s:.0f} {y-28*s:.0f} V{y-20*s:.0f} M{x-12*s+j*12*s:.0f} {y+20*s:.0f} V{y+28*s:.0f} M{x-28*s:.0f} {y-12*s+j*12*s:.0f} H{x-20*s:.0f} M{x+20*s:.0f} {y-12*s+j*12*s:.0f} H{x+28*s:.0f}" {st(4*s,"#fff")}/>' for j in range(3))
def leaf(x,y,s): return f'<path d="M{x-22*s:.0f} {y+22*s:.0f} C{x-26*s:.0f} {y-14*s:.0f} {x+4*s:.0f} {y-30*s:.0f} {x+26*s:.0f} {y-26*s:.0f} C{x+28*s:.0f} {y+4*s:.0f} {x+4*s:.0f} {y+26*s:.0f} {x-22*s:.0f} {y+22*s:.0f}Z" fill="#fff"/><path d="M{x-22*s:.0f} {y+22*s:.0f} L{x+14*s:.0f} {y-14*s:.0f}" {st(3*s,PC[4])}/>'
def scales(x,y,s): return f'<path d="M{x} {y-28*s:.0f} V{y+24*s:.0f} M{x-16*s:.0f} {y+26*s:.0f} H{x+16*s:.0f} M{x-28*s:.0f} {y-18*s:.0f} H{x+28*s:.0f}" {st(5*s,"#fff")}/><path d="M{x-38*s:.0f} {y+2*s:.0f} A{10*s:.0f} {10*s:.0f} 0 0 0 {x-18*s:.0f} {y+2*s:.0f}Z M{x+18*s:.0f} {y+2*s:.0f} A{10*s:.0f} {10*s:.0f} 0 0 0 {x+38*s:.0f} {y+2*s:.0f}Z" fill="#fff"/><path d="M{x-28*s:.0f} {y-18*s:.0f} L{x-36*s:.0f} {y+2*s:.0f} M{x-28*s:.0f} {y-18*s:.0f} L{x-20*s:.0f} {y+2*s:.0f} M{x+28*s:.0f} {y-18*s:.0f} L{x+20*s:.0f} {y+2*s:.0f} M{x+28*s:.0f} {y-18*s:.0f} L{x+36*s:.0f} {y+2*s:.0f}" {st(2*s,"#fff")}/>'
ICONS=[capitol,coins,lambda x,y,s:group(x,y-12*s,"#fff",.75*s),chip,leaf,scales]
def flower(cx,cy,R,r,s=1):
    o=f'<circle cx="{cx}" cy="{cy}" r="{R*.78:.0f}" fill="#e6eef6"/>'
    for k in range(6):
        a=math.radians(-90+k*60); x=cx+R*math.cos(a); y=cy+R*math.sin(a)
        o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{PC[k]}"/>'+ICONS[k](round(x),round(y),s)
    o+=building(cx,cy,s*1.0,B)
    return o
header('pestel-analysis-illustration',safe(flower(800,500,230,82,1.25),1.0,800,500))
panel('pestel-analysis-lenses',flower(600,400,270,96,1.5))
stage('pestel-analysis-scope', building(200,130,1.4,B)+f'<rect x="120" y="40" width="160" height="180" rx="14" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="12 8"/>')
stage('pestel-analysis-experts', ''.join(person(80+k*80,110,.75,SKIN[k%len(SKIN)]) for k in range(4)))
stage('pestel-analysis-brainstorm', flower(200,130,80,30,.45))
stage('pestel-analysis-group', ''.join(f'<ellipse cx="{x}" cy="130" rx="70" ry="80" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/>'+''.join(note(x-46+(j%2)*48,90+(j//2)*46,40,40,c) for j,c in enumerate(cs)) for x,cs in ((120,[PC[0],PC[0],PC[1]]),(280,[PC[3],PC[5],PC[3]]))))
stage('pestel-analysis-vote', ''.join(note(80+k*90,70,70,70,PC[k*2])+''.join(f'<circle cx="{95+k*90+d*16}" cy="175" r="7" fill="{P}"/>' for d in range((3,1,2)[k])) for k in range(3)))
print('ok')
