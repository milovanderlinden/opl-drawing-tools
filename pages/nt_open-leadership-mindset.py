import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def door(x,y,s=1):
    return f'<rect x="{x-50*s:.0f}" y="{y-80*s:.0f}" width="{100*s:.0f}" height="{160*s:.0f}" rx="{6*s:.0f}" fill="{Y}" opacity=".45"/><rect x="{x-50*s:.0f}" y="{y-80*s:.0f}" width="{100*s:.0f}" height="{160*s:.0f}" rx="{6*s:.0f}" fill="none" stroke="{D}" stroke-width="{7*s:.0f}"/><path d="M{x-50*s:.0f} {y-80*s:.0f} L{x-10*s:.0f} {y-66*s:.0f} V{y+94*s:.0f} L{x-50*s:.0f} {y+80*s:.0f}Z" fill="{B}"/><circle cx="{x-18*s:.0f}" cy="{y+8*s:.0f}" r="{5*s:.0f}" fill="{Y}"/>'
def sprout(x,y,s=1): return f'<path d="M{x} {y+26*s:.0f} V{y-10*s:.0f}" {st(6*s,"#fff")}/><path d="M{x} {y-4*s:.0f} C{x-26*s:.0f} {y-6*s:.0f} {x-26*s:.0f} {y-28*s:.0f} {x-24*s:.0f} {y-30*s:.0f} C{x-6*s:.0f} {y-28*s:.0f} {x} {y-16*s:.0f} {x} {y-4*s:.0f}Z M{x} {y-10*s:.0f} C{x+22*s:.0f} {y-14*s:.0f} {x+26*s:.0f} {y-30*s:.0f} {x+24*s:.0f} {y-34*s:.0f} C{x+6*s:.0f} {y-32*s:.0f} {x} {y-22*s:.0f} {x} {y-10*s:.0f}Z" fill="#fff"/>'
def hand(x,y,s=1): return person(x,y-6*s,.55*s,"#fff")+f'<path d="M{x+14*s:.0f} {y+14*s:.0f} L{x+26*s:.0f} {y-26*s:.0f}" {st(8*s,"#fff")}/>'
MIND=[("#6b3fa0",lambda x,y,s:group(x,y-12*s,"#fff",.7*s)),(OR,hand),(PK,sprout),(B,lambda x,y,s:f'<rect x="{x-20*s:.0f}" y="{y-26*s:.0f}" width="{40*s:.0f}" height="{52*s:.0f}" rx="{3*s:.0f}" fill="#fff"/>'+''.join(f'<rect x="{x-13*s+(j%2)*16*s:.0f}" y="{y-19*s+(j//2)*14*s:.0f}" width="{10*s:.0f}" height="{8*s:.0f}" fill="{B}"/>' for j in range(6)))]
def mindmap(cx,cy,R,s=1,Ry=None):
    Ry=Ry or R
    o=''.join(f'<path d="M{cx} {cy} L{cx+dx*R*.62:.0f} {cy+dy*Ry*.62:.0f}" {st(22*s,"#dbe3ec")}/>' for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)))
    o+=''.join(f'<path d="M{cx+dx*R*.62-dy*28*s+dx*0:.0f} {cy+dy*Ry*.62-dx*28*s:.0f} L{cx+dx*R*.78:.0f} {cy+dy*Ry*.78:.0f} L{cx+dx*R*.62+dy*28*s:.0f} {cy+dy*Ry*.62+dx*28*s:.0f}Z" fill="#dbe3ec"/>' for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)))
    o+=f'<circle cx="{cx}" cy="{cy}" r="{120*s:.0f}" fill="#fff"/>'+door(cx,cy,s)
    for k,(dx,dy) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
        x=cx+dx*R*.6; y=cy+dy*Ry*.6; c,ic=MIND[(0,1,2,3)[k]]
        o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{58*s:.0f}" fill="{c}"/>'+ic(round(x),round(y),1.2*s)
    return o
header('open-leadership-mindset-illustration',safe(mindmap(800,500,560,1.0,420),.9,800,500))
panel('open-leadership-mindset-map',mindmap(600,400,640,1.1,430))
print('ok')
