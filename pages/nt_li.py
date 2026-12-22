import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; DT="#1f6fd1"; LS="#2f9e44"; MV="#ec6624"
def bulb(x,y,s=1,c=Y): return f'<circle cx="{x}" cy="{y}" r="{30*s:.0f}" fill="{c}" stroke="#d9a400" stroke-width="{5*s:.0f}"/><rect x="{x-12*s:.0f}" y="{y+26*s:.0f}" width="{24*s:.0f}" height="{16*s:.0f}" rx="4" fill="#9aa7b5"/>'
def flagi(x,y,s=1,c=MV): return f'<path d="M{x-20*s:.0f} {y+40*s:.0f} V{y-40*s:.0f}" {st(7*s,D)}/><path d="M{x-20*s:.0f} {y-40*s:.0f} H{x+30*s:.0f} L{x+18*s:.0f} {y-22*s:.0f} L{x+30*s:.0f} {y-4*s:.0f} H{x-20*s:.0f}Z" fill="{c}"/>'
def compass(x,y,r,c=DT): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{r*.16:.0f}"/><path d="M{x} {y-r*.7:.0f} L{x+r*.22:.0f} {y} L{x} {y+r*.7:.0f} L{x-r*.22:.0f} {y}Z" fill="{c}"/><path d="M{x} {y-r*.7:.0f} L{x+r*.22:.0f} {y} L{x-r*.22:.0f} {y}Z" fill="#d9342b"/>'
def journey(x,y,s=1,c=DT): return f'<path d="M{x-50*s:.0f} {y+30*s:.0f} Q{x-20*s:.0f} {y-40*s:.0f} {x} {y} T{x+50*s:.0f} {y-30*s:.0f}" fill="none" stroke="{c}" stroke-width="{7*s:.0f}" stroke-dasharray="{12*s:.0f} {8*s:.0f}"/>'+f'<circle cx="{x-50*s:.0f}" cy="{y+30*s:.0f}" r="{9*s:.0f}" fill="{c}"/><circle cx="{x+50*s:.0f}" cy="{y-30*s:.0f}" r="{9*s:.0f}" fill="{MV}"/>'
def grid4(x,y,s=1,c=D): return f'<rect x="{x-40*s:.0f}" y="{y-40*s:.0f}" width="{80*s:.0f}" height="{80*s:.0f}" fill="none" stroke="{c}" stroke-width="{6*s:.0f}"/><path d="M{x} {y-40*s:.0f} V{y+40*s:.0f} M{x-40*s:.0f} {y} H{x+40*s:.0f}" {st(6*s,c)}/>'+ok(x-20*s,y-20*s,11*s)+bad(x+20*s,y+20*s,11*s)
def heart(x,y,s=1,c="#e5484d"): return f'<path d="M{x} {y+20*s:.0f} C{x-36*s:.0f} {y-4*s:.0f} {x-20*s:.0f} {y-28*s:.0f} {x} {y-12*s:.0f} C{x+20*s:.0f} {y-28*s:.0f} {x+36*s:.0f} {y-4*s:.0f} {x} {y+20*s:.0f}Z" fill="{c}"/>'
def coinst(x,y,s=1,c="#e3a21a"): return ''.join(f'<ellipse cx="{x}" cy="{y+14*s-i*10*s:.0f}" rx="{18*s:.0f}" ry="{6*s:.0f}" fill="{c}" stroke="#b07b15" stroke-width="2"/>' for i in range(3))
def seq(x,y,s=1): return ''.join(f'<rect x="{x-40*s+i*12*s:.0f}" y="{y-36*s+i*22*s:.0f}" width="{60*s:.0f}" height="{18*s:.0f}" rx="4" fill="{c}"/>' for i,c in enumerate((MV,DT,LS,Y)))
def mvpcanvas(x,y,s=1): return ''.join(f'<rect x="{x-48*s+dx*s:.0f}" y="{y-36*s+dy*s:.0f}" width="{28*s:.0f}" height="{20*s:.0f}" rx="3" fill="{c}"/>' for dx,dy,c in ((0,0,DT),(34,0,LS),(68,0,MV),(0,26,Y),(34,26,DT),(68,26,LS),(0,52,MV),(34,52,Y),(68,52,DT)))
def screen(x,y,s=1): return f'<rect x="{x-50*s:.0f}" y="{y-36*s:.0f}" width="{100*s:.0f}" height="{64*s:.0f}" rx="6" fill="#fff" stroke="{D}" stroke-width="{6*s:.0f}"/>'+chart(x,y-4*s,.8*s,MV)+f'<path d="M{x} {y+28*s:.0f} V{y+46*s:.0f} M{x-20*s:.0f} {y+46*s:.0f} H{x+20*s:.0f}" {st(6*s,D)}/>'
# header: two arcs (design thinking blue, lean startup green) circling an MVP rocket
o=f'<path d="M560 470 A240 200 0 0 1 1040 470" fill="none" stroke="{DT}" stroke-width="22" stroke-linecap="round"/><path d="M1012 446 L1044 500 L1072 446z" fill="{DT}"/>'
o+=f'<path d="M1040 540 A240 200 0 0 1 560 540" fill="none" stroke="{LS}" stroke-width="22" stroke-linecap="round"/><path d="M588 564 L556 510 L528 564z" fill="{LS}"/>'
o+=bulb(800,290,1.4)+flask(800,730,1.0,LS)
o+=f'<g filter="url(#sh)"><rect x="700" y="420" width="200" height="170" rx="20" fill="{MV}"/></g>'+rocket(800,515,1.3)
header('lean-inception-illustration',o)
# agenda panel: 5 columns x 2 rows of icons
icons=[[lambda x,y: flagi(x,y,1.1)+compass(x+50,y+30,26), lambda x,y: person(x,y-10,1.2,SKIN[1]), lambda x,y: bulb(x,y-10,1.3), lambda x,y: journey(x,y-6,1.1)+bulb(x+46,y+34,.6), lambda x,y: mvpcanvas(x,y,1.4)],
       [lambda x,y: grid4(x,y,1.1), lambda x,y: journey(x,y,1.3)+person(x-50,y-20,.55,SKIN[2]), lambda x,y: gear(x-48,y,22,D)+heart(x,y,1.0)+coinst(x+48,y,1.0), lambda x,y: seq(x,y,1.3), lambda x,y: screen(x,y,1.2)]]
o=''
for i in range(5):
    o+=f'<rect x="{70+i*216}" y="70" width="196" height="18" rx="6" fill="{DT}"/>'
    for j in range(2):
        x=70+i*216; y=120+j*330
        bg='#1b1f24' if (i,j) in ((0,0),(4,1)) else '#fff'
        o+=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="196" height="270" rx="12" fill="#fff"/></g>'
        o+=f'<rect x="{x}" y="{y}" width="196" height="16" rx="6" fill="{D if (i,j) in ((0,0),(4,1)) else "#e7edf4"}"/>'
        o+=icons[j][i](x+98,y+145)
o+=f'<rect x="70" y="402" width="1060" height="36" rx="10" fill="{DT}" opacity=".85"/>'
panel('lean-inception-agenda',o)
print('ok')
