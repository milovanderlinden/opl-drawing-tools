import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"; PU="#a7a3e8"
def grid(x,y,w,h,rows,cols,seed=1,s=1):
    rnd=random.Random(seed); o=''
    cw=(w-140*s)/cols; rh=h/rows
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff"/>'
    for r in range(rows):
        yy=y+r*rh
        o+=f'<rect x="{x+14*s:.0f}" y="{yy+rh*.18:.0f}" width="{110*s:.0f}" height="{rh*.64:.0f}" rx="{6*s:.0f}" fill="{PU}"/>'
        if r: o+=f'<path d="M{x} {yy:.0f} H{x+w}" {st(2*s,GR)}/>'
        for c in range(cols):
            cx=x+140*s+c*cw
            p=rnd.random()
            col=LG if p<[.8,.6,.45,.85][r%4] else (Y if p<.92 else "#f4a3a3")
            o+=f'<rect x="{cx+cw*.18:.0f}" y="{yy+rh*.25:.0f}" width="{cw*.64:.0f}" height="{rh*.5:.0f}" rx="{4*s:.0f}" fill="{col}"/>'
    for c in range(cols+1): o+=f'<path d="M{x+140*s+c*cw:.0f} {y} V{y+h}" {st(2*s,GR)}/>'
    return o
def cloud(x,y,s=1,c=BL): return f'<path d="M{x-70*s:.0f} {y+30*s:.0f} Q{x-100*s:.0f} {y+30*s:.0f} {x-95*s:.0f} {y:.0f} Q{x-90*s:.0f} {y-30*s:.0f} {x-55*s:.0f} {y-25*s:.0f} Q{x-40*s:.0f} {y-65*s:.0f} {x:.0f} {y-60*s:.0f} Q{x+40*s:.0f} {y-60*s:.0f} {x+50*s:.0f} {y-25*s:.0f} Q{x+95*s:.0f} {y-25*s:.0f} {x+95*s:.0f} {y+5*s:.0f} Q{x+95*s:.0f} {y+30*s:.0f} {x+65*s:.0f} {y+30*s:.0f}Z" fill="{c}"/>'
# header: grid
o=f'<g filter="url(#sh)"><rect x="430" y="250" width="740" height="500" rx="16" fill="#fff"/></g>'+grid(440,270,720,460,4,10,3,1.1)
header('independent-service-heuristics-ish-illustration',o)
# saas panel: a candidate thing in a cloud with customers and coins
o=cloud(600,360,3.6,BL)+pkg(530,250,140)+''.join(f'<ellipse cx="{760}" cy="{420-k*16}" rx="40" ry="14" fill="{Y}" stroke="#d9a400" stroke-width="3"/>' for k in range(4))
o+=''.join(person(x,560,1.1,c) for x,c in ((380,SKIN[0]),(520,SKIN[1]),(660,SKIN[2]),(800,SKIN[0])))
o+=ok(1000,250,40)
panel('independent-service-heuristics-ish-saas',o)
# answers panel
o=f'<g filter="url(#sh)"><rect x="50" y="130" width="1100" height="560" rx="16" fill="#fff"/></g>'+grid(60,150,1080,520,4,10,3,1.4)
o+=''.join(f'<rect x="{1050}" y="{150+r*130+40}" width="0" height="0"/>' for r in range(4))
panel('independent-service-heuristics-ish-answers',o)
# stages
rnd=random.Random(2)
stage('independent-service-heuristics-ish-candidates', ''.join(f'<g transform="rotate({rnd.randint(-8,8)} {110+(k%4)*60} {90+(k//4)*70})"><rect x="{85+(k%4)*60}" y="{65+(k//4)*70}" width="50" height="46" rx="4" fill="{PU}"/></g>' for k in range(8)))
stage('independent-service-heuristics-ish-cluster', f'<ellipse cx="140" cy="130" rx="80" ry="70" fill="none" stroke="{GR}" stroke-width="5" stroke-dasharray="10 8"/><ellipse cx="275" cy="130" rx="70" ry="60" fill="none" stroke="{GR}" stroke-width="5" stroke-dasharray="10 8"/>'+''.join(f'<rect x="{x}" y="{y}" width="50" height="46" rx="4" fill="{PU}"/>' for x,y in ((95,85),(145,120),(250,105))))
stage('independent-service-heuristics-ish-questions', acc(200,130,1.0))
stage('independent-service-heuristics-ish-count', grid(70,60,260,140,2,5,5,.6))
print('ok')
