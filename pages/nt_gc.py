import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def cloud(x,y,s=1,c=BL): return f'<path d="M{x-70*s:.0f} {y+30*s:.0f} Q{x-100*s:.0f} {y+30*s:.0f} {x-95*s:.0f} {y:.0f} Q{x-90*s:.0f} {y-30*s:.0f} {x-55*s:.0f} {y-25*s:.0f} Q{x-40*s:.0f} {y-65*s:.0f} {x:.0f} {y-60*s:.0f} Q{x+40*s:.0f} {y-60*s:.0f} {x+50*s:.0f} {y-25*s:.0f} Q{x+95*s:.0f} {y-25*s:.0f} {x+95*s:.0f} {y+5*s:.0f} Q{x+95*s:.0f} {y+30*s:.0f} {x+65*s:.0f} {y+30*s:.0f}Z" fill="{c}"/>'
def hourglass(x,y,s=1,c=B): return f'<path d="M{x-30*s:.0f} {y-45*s:.0f} H{x+30*s:.0f} M{x-30*s:.0f} {y+45*s:.0f} H{x+30*s:.0f}" {st(8*s,c)}/><path d="M{x-24*s:.0f} {y-45*s:.0f} L{x+24*s:.0f} {y-45*s:.0f} L{x} {y} L{x+24*s:.0f} {y+45*s:.0f} L{x-24*s:.0f} {y+45*s:.0f} L{x} {y}Z" fill="#fff" stroke="{c}" stroke-width="{5*s:.1f}"/><path d="M{x-14*s:.0f} {y+40*s:.0f} L{x} {y+16*s:.0f} L{x+14*s:.0f} {y+40*s:.0f}Z" fill="{Y}"/>'
def warn(x,y,s=1): return f'<path d="M{x} {y-60*s:.0f} L{x+66*s:.0f} {y+50*s:.0f} H{x-66*s:.0f}Z" fill="{Y}" stroke="{P}" stroke-width="{8*s:.1f}" stroke-linejoin="round"/><path d="M{x} {y-20*s:.0f} V{y+14*s:.0f}" {st(10*s,D)}/><circle cx="{x}" cy="{y+32*s:.0f}" r="{6*s:.0f}" fill="{D}"/>'
def blocks(x,y,s=1):
    o=''
    for k,(c,ic) in enumerate(((B,'cloud'),("#5b7fa6",'gear'),("#8aa0b8",'mag'))):
        yy=y-k*70*s
        o+=f'<g filter="url(#sh)"><rect x="{x-70*s:.0f}" y="{yy-60*s:.0f}" width="{140*s:.0f}" height="{64*s:.0f}" rx="{10*s:.0f}" fill="{c}"/></g>'
        if ic=='cloud': o+=cloud(x,yy-26*s,.4*s,"#fff")
        if ic=='gear': o+=gear(x,yy-28*s,20*s,"#fff",hole=c)
        if ic=='mag': o+=mag(x-6*s,yy-34*s,14*s,"#fff")
    return o
def scale(cx,cy,s,tilt,left,right):
    a=math.radians(tilt); L=300*s
    lx,ly=cx-L*math.cos(a),cy-L*math.sin(a); rx,ry=cx+L*math.cos(a),cy+L*math.sin(a)
    o=f'<path d="M{cx} {cy} L{cx-60*s:.0f} {cy+260*s:.0f} H{cx+60*s:.0f}Z" fill="{D}"/>'
    o+=f'<path d="M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}" {st(14*s,D)}/><circle cx="{cx}" cy="{cy}" r="{16*s:.0f}" fill="{Y}"/>'
    o+=f'<rect x="{lx-110*s:.0f}" y="{ly-10*s:.0f}" width="{220*s:.0f}" height="{20*s:.0f}" rx="8" fill="#8aa0b8"/><rect x="{rx-110*s:.0f}" y="{ry-10*s:.0f}" width="{220*s:.0f}" height="{20*s:.0f}" rx="8" fill="#8aa0b8"/>'
    return o+left(lx,ly-10*s)+right(rx,ry-10*s)
def manual(x,y,s=1): return person(x-40*s,y-140*s,1.2*s,SKIN[1])+hourglass(x+60*s,y-50*s,.9*s)+''.join(f'<rect x="{x-100*s:.0f}" y="{y-(18+k*14)*s:.0f}" width="{100*s:.0f}" height="{12*s:.0f}" rx="2" fill="#fff" stroke="{GR}" stroke-width="2"/>' for k in range(3))
# header
o=scale(800,520,1.0,10,lambda x,y:blocks(x,y,1.0),lambda x,y:manual(x,y,.95))+warn(800,300,.9)
header('generative-ai-cost-equation-illustration',o)
# panel balance (wider)
o=scale(600,430,1.25,9,lambda x,y:blocks(x,y,1.3),lambda x,y:manual(x,y,1.2))
panel('generative-ai-cost-equation-balance',o)
# risk panel
o=card(60,120,500,560)+card(640,120,500,560)
o+=f'<rect x="200" y="260" width="220" height="150" rx="12" fill="#fff" stroke="{B}" stroke-width="8"/><path d="M200 270 L310 350 L420 270" {st(8,B)}/>'+ok(310,540,60)
o+=f'<rect x="830" y="230" width="120" height="200" rx="14" fill="{P}"/><rect x="790" y="270" width="200" height="120" rx="14" fill="{P}"/><path d="M890 280 V380 M840 330 H940" {st(26,"#fff")}/>'+bad(890,540,60)
panel('generative-ai-cost-equation-risk',o)
# stages
stage('generative-ai-cost-equation-manual', person(150,80,1.0,SKIN[1])+hourglass(270,130,.9))
stage('generative-ai-cost-equation-usage', cloud(180,120,.9,BL)+''.join(f'<ellipse cx="290" cy="{190-k*14}" rx="30" ry="12" fill="{Y}" stroke="#d9a400" stroke-width="3"/>' for k in range(4)))
stage('generative-ai-cost-equation-adapt', gear(170,130,50,B)+person(290,80,.9,SKIN[0]))
stage('generative-ai-cost-equation-errors', mag(180,110,44,B)+person(300,80,.9,SKIN[2]))
stage('generative-ai-cost-equation-error-risk', warn(200,140,1.1))
stage('generative-ai-cost-equation-compare', scale(200,90,.42,9,lambda x,y:blocks(x,y,.42),lambda x,y:manual(x,y,.42)))
print('ok')
