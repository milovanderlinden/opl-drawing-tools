import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; RD="#d6334a"; AR="#f5b800"
LAY=("#7c4dff","#1f6fd1","#2f9e44")
def target(x,y,r,c=RD): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{c if k%2==0 else "#fff"}"/>' for k,f in enumerate((1,.78,.56,.34)))
def compass(x,y,r,c): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{r*.14:.0f}"/><path d="M{x} {y-r*.7:.0f} L{x+r*.22:.0f} {y} L{x} {y+r*.7:.0f} L{x-r*.22:.0f} {y}Z" fill="{c}"/><path d="M{x} {y-r*.7:.0f} L{x+r*.22:.0f} {y} L{x-r*.22:.0f} {y}Z" fill="{RD}"/>'
def eye(x,y,r,c): return f'<path d="M{x-r} {y} Q{x} {y-r*.9:.0f} {x+r} {y} Q{x} {y+r*.9:.0f} {x-r} {y}Z" fill="#fff" stroke="{c}" stroke-width="{r*.12:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.32:.0f}" fill="{c}"/>'
def harrow(x,y,s=1): return f'<path d="M{x-50*s:.0f} {y-18*s:.0f} H{x+10*s:.0f} V{y-40*s:.0f} L{x+55*s:.0f} {y} L{x+10*s:.0f} {y+40*s:.0f} V{y+18*s:.0f} H{x-50*s:.0f}Z" fill="{AR}"/>'
def varrow(x,y,s=1): return f'<path d="M{x-70*s:.0f} {y-18*s:.0f} H{x+70*s:.0f} L{x} {y+22*s:.0f}Z" fill="{AR}"/>'
MEANS=(lambda x,y,s: compass(x,y,48*s,LAY[0]), lambda x,y,s: mapicon(x,y,.9*s), lambda x,y,s: gear(x,y,46*s,LAY[2]))
ENDS=(lambda x,y,s: eye(x,y,60*s,LAY[0]), lambda x,y,s: flag(x-10*s,y+6*s,.85*s,LAY[1]), lambda x,y,s: target(x,y,48*s))
def grid(x0,y0,cw,ch,gap,s=1):
    o=''
    for i in range(3):
        y=y0+i*(ch+gap)
        o+=f'<g filter="url(#sh)"><rect x="{x0-30}" y="{y-14}" width="{cw*2+260}" height="{ch+28}" rx="22" fill="#fff"/></g><rect x="{x0-30}" y="{y-14}" width="18" height="{ch+28}" rx="9" fill="{LAY[i]}"/>'
        for j,f in enumerate((MEANS,ENDS)):
            cx=x0+j*(cw+200)
            o+=f'<rect x="{cx}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="#eef2f6"/>'+f[i](cx+cw/2,y+ch/2,s)
        o+=harrow(x0+cw+100,y+ch/2,.9)
        if i<2:
            for j in range(2): o+=varrow(x0+j*(cw+200)+cw/2,y+ch+gap/2,.8)
    return o
# panel: the full means-to-end grid
panel('means-to-end-layers',grid(200,90,300,150,90))
# header: a path from a compass to an eye (means to end), with the layers as stripes
o=''.join(f'<rect x="440" y="{330+i*120}" width="720" height="90" rx="20" fill="#fff" opacity=".85"/><rect x="440" y="{330+i*120}" width="16" height="90" rx="8" fill="{LAY[i]}"/>' for i in range(3))
o+=compass(560,375,38,LAY[0])+harrow(800,375,.8)+eye(1040,375,50,LAY[0])
o+=mapicon(560,495,.75)+harrow(800,495,.8)+flag(1032,500,.7,LAY[1])
o+=gear(560,615,38,LAY[2])+harrow(800,615,.8)+target(1040,615,40)
header('means-to-end-illustration',safe(o,1.1,800,495))
# stages for the three layers
stage('means-to-end-visionary', compass(100,130,50,LAY[0])+harrow(200,130,.6)+eye(305,130,58,LAY[0]))
stage('means-to-end-strategic', mapicon(100,130,.85)+harrow(200,130,.6)+flag(290,135,.9,LAY[1]))
stage('means-to-end-tactical', gear(100,130,50,LAY[2])+harrow(200,130,.6)+target(305,130,54))
print('ok')
