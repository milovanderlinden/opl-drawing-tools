import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; CV="#d6177a"; CG="#1fa2b8"; CB="#ec8a24"; CI="#6b7a8c"
def node(x,y,w,h,c): return f'<g filter="url(#sh)"><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="{h*.22:.0f}" fill="{c}"/></g>'
def mountain(x,y,s=1,c="#fff"): return f'<path d="M{x-40*s:.0f} {y+22*s:.0f} L{x-8*s:.0f} {y-22*s:.0f} L{x+8*s:.0f} {y} L{x+18*s:.0f} {y-12*s:.0f} L{x+40*s:.0f} {y+22*s:.0f}Z" fill="{c}"/><path d="M{x-8*s:.0f} {y-22*s:.0f} V{y-46*s:.0f}" {st(4*s,c)}/><path d="M{x-8*s:.0f} {y-46*s:.0f} H{x+14*s:.0f} L{x+8*s:.0f} {y-38*s:.0f} L{x+14*s:.0f} {y-30*s:.0f} H{x-8*s:.0f}" fill="{c}"/>'
def target(x,y,s=1,c="#fff"): return f'<circle cx="{x}" cy="{y}" r="{24*s:.0f}" fill="none" stroke="{c}" stroke-width="{6*s:.0f}"/><circle cx="{x}" cy="{y}" r="{12*s:.0f}" fill="none" stroke="{c}" stroke-width="{6*s:.0f}"/><circle cx="{x}" cy="{y}" r="{4*s:.0f}" fill="{c}"/>'
def dice(x,y,s=1,c="#fff",f=CB): return f'<rect x="{x-20*s:.0f}" y="{y-20*s:.0f}" width="{40*s:.0f}" height="{40*s:.0f}" rx="{8*s:.0f}" fill="{c}"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{4*s:.0f}" fill="{f}"/>' for dx,dy in ((-10,-10),(0,0),(10,10)))
def flaski(x,y,s=1,c="#fff"): return f'<path d="M{x-8*s:.0f} {y-22*s:.0f} V{y-6*s:.0f} L{x-22*s:.0f} {y+20*s:.0f} H{x+22*s:.0f} L{x+8*s:.0f} {y-6*s:.0f} V{y-22*s:.0f}Z" fill="none" stroke="{c}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/><path d="M{x-14*s:.0f} {y+8*s:.0f} H{x+14*s:.0f} L{x+20*s:.0f} {y+18*s:.0f} H{x-20*s:.0f}Z" fill="{c}"/>'
def tree(cx,top,s=1):
    L=[top+0, top+150*s, top+300*s, top+450*s]
    W,H=150*s,90*s
    g=[cx-210*s,cx,cx+210*s]; b=[cx-90*s,cx+90*s]; i=[cx-150*s,cx-30*s,cx+90*s]
    o=''
    for x in g: o+=f'<path d="M{cx} {L[0]+H/2:.0f} V{(L[0]+L[1])/2:.0f} H{x} V{L[1]-H/2:.0f}" {st(5*s,"#9aa7b5")}/>'
    for x in b: o+=f'<path d="M{cx} {L[1]+H/2:.0f} V{(L[1]+L[2])/2:.0f} H{x} V{L[2]-H/2:.0f}" {st(5*s,"#9aa7b5")}/>'
    I=[cx-165*s,cx-15*s,cx+120*s]
    for x in I[:2]: o+=f'<path d="M{b[0]} {L[2]+H/2:.0f} V{(L[2]+L[3])/2:.0f} H{x} V{L[3]-H/2:.0f}" {st(5*s,"#9aa7b5")}/>'
    o+=f'<path d="M{b[1]} {L[2]+H/2:.0f} V{(L[2]+L[3])/2:.0f} H{I[2]} V{L[3]-H/2:.0f}" {st(5*s,"#9aa7b5")}/>'
    o+=node(cx,L[0],W*1.3,H,CV)+mountain(cx,L[0]+14*s,.85*s)
    for x in g: o+=node(x,L[1],W,H,CG)+target(x,L[1],1.2*s)
    for x in b: o+=node(x,L[2],W,H,CB)+dice(x,L[2],1.2*s)
    for x in I: o+=node(x,L[3],W*.78,H*.9,CI)+flaski(x,L[3],1.1*s)
    return o
header('lean-value-tree-illustration',safe(tree(800,250,1.0),1.12,800,475))
panel('lean-value-tree-tree',tree(600,130,1.2))
stage('lean-value-tree-vision',node(200,130,200,120,CV)+mountain(200,146,1.15))
stage('lean-value-tree-goals',node(200,130,200,120,CG)+target(200,130,1.6))
stage('lean-value-tree-bets',node(200,130,200,120,CB)+dice(200,130,1.6))
stage('lean-value-tree-initiatives',node(200,130,200,120,CI)+flaski(200,130,1.6))
# strategic vs BAU: donut with small strategic slice
import math
def arc(cx,cy,r,a0,a1,c,w):
    x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0); x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
    return f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 {1 if a1-a0>math.pi else 0} 1 {x1:.0f} {y1:.0f}" fill="none" stroke="{c}" stroke-width="{w}"/>'
o=arc(420,400,220,-math.pi/2,-math.pi/2+2*math.pi*.85,"#c7d3df",110)+arc(420,400,220,-math.pi/2+2*math.pi*.85+.03,-math.pi/2+2*math.pi-.03,CV,110)
o+=gear(420,400,70,"#9aa7b5")
o+=mountain(890,300,2.4,CV)+gear(890,560,60,"#9aa7b5")+f'<path d="M820 430 H960" {st(8,"#c7d3df")}/>'
panel('lean-value-tree-bau',o)
print('ok')
