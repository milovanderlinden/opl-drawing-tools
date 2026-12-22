import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; HT="#e8577a"; RD="#d6334a"
def sn(x,y,s=1,c=Y,r=0): return f'<rect x="{x-24*s:.0f}" y="{y-24*s:.0f}" width="{48*s:.0f}" height="{48*s:.0f}" rx="{4*s:.0f}" fill="{c}" stroke="#00000022" stroke-width="2" transform="rotate({r} {x} {y})"/>'
def heart(x,y,s=1,c=HT): return f'<path d="M{x} {y+28*s:.0f} C{x-50*s:.0f} {y-6*s:.0f} {x-30*s:.0f} {y-42*s:.0f} {x} {y-18*s:.0f} C{x+30*s:.0f} {y-42*s:.0f} {x+50*s:.0f} {y-6*s:.0f} {x} {y+28*s:.0f}Z" fill="{c}"/>'
def target(x,y,r,c=RD): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{c if k%2==0 else "#fff"}"/>' for k,f in enumerate((1,.7,.4)))
def globe(x,y,r,c=B): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{r*.12:.0f}"/><ellipse cx="{x}" cy="{y}" rx="{r*.45:.0f}" ry="{r}" fill="none" stroke="{c}" stroke-width="{r*.08:.0f}"/><path d="M{x-r} {y} H{x+r} M{x-r*.85:.0f} {y-r*.5:.0f} H{x+r*.85:.0f} M{x-r*.85:.0f} {y+r*.5:.0f} H{x+r*.85:.0f}" {st(r*.08,c)}/>'
def canvas(x,y,w,h,s=1,notes=True):
    th=h*.32; bw=w/3
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#eef6fb"/></g>'
    o+=f'<path d="M{x+w/2} {y} V{y+th} M{x} {y+th} H{x+w} M{x+bw} {y+th} V{y+h} M{x+2*bw} {y+th} V{y+h}" {st(4*s,"#9ec5e8")}/>'
    if not notes: # an empty canvas: one big icon in the middle of each section
        bh=h-th
        return o+person(x+w*.25,y+th*.55,.9*s,"#7c4dff")+globe(x+w*.75,y+th*.5,th*.3)+heart(x+bw*.5,y+th+bh*.5,1.6*s)+target(x+bw*1.5,y+th+bh*.5,bw*.25)+wall(x+bw*2.5,y+th+bh*.5,1.4*s,P)
    o+=person(x+w*.12,y+th*.82,.55*s,"#7c4dff")+globe(x+w*.58,y+th*.45,th*.28)
    o+=heart(x+bw*.18,y+th+h*.1,.45*s)+target(x+bw*1.18,y+th+h*.1,th*.2)+wall(x+bw*2.18,y+th+h*.1,.55*s,P)
    if notes:
        o+=sn(x+w*.28,y+th*.5,.8*s)+sn(x+w*.78,y+th*.4,.8*s)+sn(x+w*.9,y+th*.62,.8*s,r=6)
        for k in range(3):
            yy=y+th+h*(.27+.15*k)
            o+=sn(x+bw*.5,yy,.8*s)+sn(x+bw*1.5,yy,.8*s,c="#7fd1c8")+sn(x+bw*2.5,yy,.8*s,r=4)
            o+=arrow(x+bw*.5+24*s,yy,x+bw*1.5-26*s,yy,D,3*s)+f'<path d="M{x+bw*1.5+24*s:.0f} {yy:.0f} L{x+bw*2.5-24*s:.0f} {yy:.0f}" {st(3*s,RD)}/>'
    return o
o=canvas(470,290,660,430,1.0)
header('motivation-mapping-illustration',safe(o,1.08,800,505))
panel('motivation-mapping-canvas',canvas(160,90,880,620,1.0,notes=False))
stage('motivation-mapping-persona', person(200,185,1.0,"#7c4dff"))
stage('motivation-mapping-context', globe(200,130,70))
stage('motivation-mapping-outcomes', target(200,130,70))
stage('motivation-mapping-motivations', heart(200,130,2.0))
stage('motivation-mapping-obstacles', wall(200,140,1.5,P))
print('ok')
