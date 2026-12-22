import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def reach(x,y,s): return group(x,y-14*s,SKIN[1],1.1*s)
def impact(x,y,s): return f'<path d="M{x+8*s:.0f} {y-44*s:.0f} L{x-22*s:.0f} {y+4*s:.0f} H{x-2*s:.0f} L{x-10*s:.0f} {y+44*s:.0f} L{x+24*s:.0f} {y-8*s:.0f} H{x+4*s:.0f}Z" fill="{Y}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/>'
def confid(x,y,s):
    o=f'<path d="M{x-44*s:.0f} {y+16*s:.0f} A{44*s:.0f} {44*s:.0f} 0 0 1 {x+44*s:.0f} {y+16*s:.0f}" {st(14*s,"#e3e9f0")}/><path d="M{x-44*s:.0f} {y+16*s:.0f} A{44*s:.0f} {44*s:.0f} 0 0 1 {x+31*s:.0f} {y-15*s:.0f}" {st(14*s,G)}/>'
    a=math.radians(-40); return o+f'<path d="M{x} {y+16*s:.0f} L{x+34*s*math.cos(a):.0f} {y+16*s+34*s*math.sin(a):.0f}" {st(6*s,B)}/><circle cx="{x}" cy="{y+16*s:.0f}" r="{7*s:.0f}" fill="{B}"/>'
def effort(x,y,s): return f'<path d="M{x-40*s:.0f} {y+36*s:.0f} L{x-28*s:.0f} {y-20*s:.0f} H{x+28*s:.0f} L{x+40*s:.0f} {y+36*s:.0f}Z" fill="#3b4a5a"/><circle cx="{x}" cy="{y-30*s:.0f}" r="{12*s:.0f}" fill="none" stroke="#3b4a5a" stroke-width="{6*s:.0f}"/>'
ICONS=[reach,impact,confid,effort]
def tile(k,x,y,r,s):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'+ICONS[k](x,y,s)
def times(x,y,s): return f'<path d="M{x-14*s:.0f} {y-14*s:.0f} L{x+14*s:.0f} {y+14*s:.0f} M{x+14*s:.0f} {y-14*s:.0f} L{x-14*s:.0f} {y+14*s:.0f}" {st(7*s,B)}/>'
def formula(cx,cy,s):
    o=''
    xs=[cx-260*s,cx,cx+260*s]
    for i,x in enumerate(xs): o+=tile(i,x,cy-110*s,80*s,s)
    o+=times(cx-130*s,cy-110*s,s)+times(cx+130*s,cy-110*s,s)
    o+=f'<path d="M{cx-370*s:.0f} {cy} H{cx+370*s:.0f}" {st(10*s,B)}/>'+tile(3,cx,cy+110*s,80*s,s)
    return o
def bars(x,y,w,s,vals=(1,.75,.5,.3)):
    return ''.join(f'<rect x="{x}" y="{y+k*46*s:.0f}" width="{w*v:.0f}" height="{32*s:.0f}" rx="{6*s:.0f}" fill="{[G,BL,BL,"#c7d3df"][k]}"/>' for k,v in enumerate(vals))
o=formula(690,450,.7)+bars(1010,350,150,1.0)+arrow(965,420,995,420,G,8)
header('the-rice-scoring-model-illustration',safe(o,1.0,790,450))
panel('the-rice-scoring-model-formula',formula(600,400,1.1))
def stg(n,b): stage('the-rice-scoring-model-'+n,b)
stg('list',''.join(note(70+k*70,70+(k%2)*30,60,60,[Y,PK,LG,BL][k],(-3,2,-2,3)[k],0) for k in range(4)))
stg('scale',''.join(f'<rect x="{80+k*50}" y="{170-k*26}" width="36" height="{26+k*26}" rx="5" fill="{[BL,BL,G,G,G][k]}"/>' for k in range(5))+f'<path d="M70 200 H330" {st(5,B)}/>')
stg('score',''.join(tile(k,70+k*87,130,36,.4) for k in range(4)))
stg('calculate',formula(200,140,.32))
stg('compare',bars(110,50,190,1.0)+ok(330,70,22))
print('ok')
