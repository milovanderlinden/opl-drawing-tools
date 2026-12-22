import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
LAY=["#2e6fd8","#1fa3e0","#17b3c4","#f2b91a","#f29a2e"]
def gaugeC(x,y,r,frac,c=G,sw=None):
    sw=sw or r*.28
    a=math.pi*(1-frac); ex=x+r*math.cos(a); ey=y-r*math.sin(a)
    return (f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r} {y}" fill="none" stroke="#dbe3ec" stroke-width="{sw:.0f}" stroke-linecap="round"/>'
            f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {ex:.1f} {ey:.1f}" fill="none" stroke="{c}" stroke-width="{sw:.0f}" stroke-linecap="round"/>'
            f'<path d="M{x} {y} L{x+r*.7*math.cos(a):.1f} {y-r*.7*math.sin(a):.1f}" {st(max(3,sw*.35),D)}/><circle cx="{x}" cy="{y}" r="{sw*.45:.0f}" fill="{D}"/>')
def icon(k,x,y,s=1):
    c="#fff"; w=max(3,6*s)
    if k==0: return f'<path d="M{x} {y+18*s:.0f} C{x-34*s:.0f} {y-6*s:.0f} {x-20*s:.0f} {y-32*s:.0f} {x} {y-14*s:.0f} C{x+20*s:.0f} {y-32*s:.0f} {x+34*s:.0f} {y-6*s:.0f} {x} {y+18*s:.0f}Z" fill="{c}"/>'
    if k==1: return f'<circle cx="{x}" cy="{y}" r="{22*s:.0f}" fill="none" stroke="{c}" stroke-width="{w:.0f}"/><path d="M{x+10*s:.0f} {y-10*s:.0f} L{x-4*s:.0f} {y-4*s:.0f} L{x-10*s:.0f} {y+10*s:.0f} L{x+4*s:.0f} {y+4*s:.0f}Z" fill="{c}"/>'
    if k==2: return f'<path d="M{x-12*s:.0f} {y+24*s:.0f} V{y-24*s:.0f}" {st(w,c)}/><path d="M{x-12*s:.0f} {y-24*s:.0f} L{x+22*s:.0f} {y-14*s:.0f} L{x-12*s:.0f} {y-2*s:.0f}Z" fill="{c}"/>'
    if k==3: return f'<path d="M{x-24*s:.0f} {y+12*s:.0f} A{24*s:.0f} {24*s:.0f} 0 0 1 {x+24*s:.0f} {y+12*s:.0f}" {st(w,c)}/><path d="M{x} {y+12*s:.0f} L{x+12*s:.0f} {y-6*s:.0f}" {st(w,c)}/>'
    if k==4: return ''.join(f'<rect x="{x-24*s+j*18*s:.0f}" y="{y-12*s+(j%2)*6*s:.0f}" width="{14*s:.0f}" height="{14*s:.0f}" rx="{3*s:.0f}" fill="{c}"/>' for j in range(3))
def pyramid(cx,base,W,H,s=1):
    o=''; n=5; lh=H/n
    for k in range(n):
        yb=base-k*lh; yt=yb-lh+10*s
        wb=W*(1-k/n); wt=W*(1-(k+1)/n)+ (W/n)*(10*s/lh)
        o+=f'<path d="M{cx-wb/2:.0f} {yb:.0f} L{cx-wt/2:.0f} {yt:.0f} H{cx+wt/2:.0f} L{cx+wb/2:.0f} {yb:.0f}Z" fill="{LAY[k]}"/>'
        o+=icon(k,cx,round((yb+yt)/2),s*(1,.85,.7,.75,.5)[k])
    return o
header('okrs-illustration',safe(pyramid(800,800,760,600,1.9),1.0,800,500))
# panel: one objective, three key results with gauges
o=f'<g filter="url(#sh)"><rect x="80" y="250" width="300" height="300" rx="20" fill="#fff"/></g>'+f'<circle cx="230" cy="400" r="100" fill="{LAY[2]}"/>'+icon(2,230,400,2.4)
for k,(f,c) in enumerate(((.9,G),(.6,G),(.35,OR))):
    y=150+k*250
    o+=f'<path d="M380 400 C470 400 470 {y} 560 {y}" {st(6,"#c7d3df")}/>'
    o+=f'<g filter="url(#sh)"><rect x="560" y="{y-90}" width="560" height="180" rx="16" fill="#fff"/></g>'+gaugeC(690,y+40,80,f,c)
    o+=f'<rect x="810" y="{y-40}" width="260" height="18" rx="9" fill="{D}"/><rect x="810" y="{y}" width="200" height="14" rx="7" fill="#9aa7b5"/><rect x="810" y="{y+30}" width="230" height="14" rx="7" fill="#9aa7b5"/>'
panel('okrs-objective-key-results',o)
stage('okrs-ideas', group(110,100,SKIN[0],.9)+''.join(note(190+k*50,60+(k%2)*50,44,44,(Y,PK,LG,Y)[k],(-4,3,-2,5)[k]) for k in range(4)))
stage('okrs-prioritise', ''.join(note(80+k*90,90,70,70,(Y,PK,LG)[k],(-3,2,-2)[k])+''.join(f'<circle cx="{100+k*90+j*16}" cy="185" r="7" fill="{B}"/>' for j in range((3,1,2)[k])) for k in range(3)))
stage('okrs-objectives', f'<circle cx="200" cy="130" r="80" fill="{LAY[2]}"/>'+icon(2,200,130,2))
stage('okrs-key-results', ''.join(gaugeC(100+k*100,160,40,f,c) for k,(f,c) in enumerate(((.9,G),(.6,G),(.35,OR)))))
stage('okrs-share', f'<rect x="90" y="40" width="220" height="150" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="5"/>'+f'<circle cx="140" cy="115" r="36" fill="{LAY[2]}"/>'+icon(2,140,115,1)+''.join(gaugeC(225+0*k,85+k*50,22,(.8,.5)[k],G) for k in range(2))+person(330,190,.6,SKIN[2]))
print('ok')
