import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def scene(s=1,ox=0,oy=0):
    X=lambda v:ox+v*s; Y_=lambda v:oy+v*s
    o=f'<path d="M{X(0):.0f} {Y_(520):.0f} L{X(260):.0f} {Y_(200):.0f} L{X(380):.0f} {Y_(330):.0f} L{X(470):.0f} {Y_(250):.0f} L{X(700):.0f} {Y_(520):.0f}Z" fill="#8e9aa6"/>'
    o+=f'<path d="M{X(260):.0f} {Y_(200):.0f} L{X(310):.0f} {Y_(255):.0f} L{X(280):.0f} {Y_(250):.0f} L{X(255):.0f} {Y_(270):.0f} L{X(225):.0f} {Y_(245):.0f}Z" fill="#fff"/>'
    o+=f'<path d="M{X(260):.0f} {Y_(200):.0f} V{Y_(90):.0f}" {st(8*s,B)}/><path d="M{X(260):.0f} {Y_(90):.0f} L{X(350):.0f} {Y_(115):.0f} L{X(260):.0f} {Y_(140):.0f}Z" fill="{R}"/>'
    o+=f'<rect x="{X(0):.0f}" y="{Y_(520):.0f}" width="{700*s:.0f}" height="{140*s:.0f}" fill="{G}"/>'
    o+=f'<path d="M{X(300):.0f} {Y_(660):.0f} C{X(320):.0f} {Y_(600):.0f} {X(420):.0f} {Y_(590):.0f} {X(360):.0f} {Y_(540):.0f} C{X(330):.0f} {Y_(515):.0f} {X(300):.0f} {Y_(470):.0f} {X(290):.0f} {Y_(420):.0f}" stroke="#fff" stroke-width="{10*s:.0f}" stroke-dasharray="{18*s:.0f} {14*s:.0f}" fill="none"/>'
    o+=f'<circle cx="{X(600):.0f}" cy="{Y_(160):.0f}" r="{46*s:.0f}" fill="{Y}"/>'
    return o
def compass(x,y,r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{B}" stroke-width="{r*.14:.0f}" filter="url(#sh)"/>'
            f'<path d="M{x} {y-r*.75:.0f} L{x+r*.16:.0f} {y} L{x-r*.16:.0f} {y}Z" fill="{R}"/><path d="M{x} {y+r*.75:.0f} L{x+r*.16:.0f} {y} L{x-r*.16:.0f} {y}Z" fill="#9aa7b5"/><circle cx="{x}" cy="{y}" r="{r*.08:.0f}" fill="{B}"/>')
H=f'<g>{scene(1.0,450,170)}</g>'+compass(1070,700,95)
header('vision-statement-illustration',H)
def tshirt(x,y,s=1):
    return (f'<path d="M{x-90*s:.0f} {y-120*s:.0f} L{x-30*s:.0f} {y-140*s:.0f} Q{x} {y-110*s:.0f} {x+30*s:.0f} {y-140*s:.0f} L{x+90*s:.0f} {y-120*s:.0f} L{x+150*s:.0f} {y-60*s:.0f} L{x+105*s:.0f} {y-20*s:.0f} L{x+80*s:.0f} {y-45*s:.0f} V{y+140*s:.0f} H{x-80*s:.0f} V{y-45*s:.0f} L{x-105*s:.0f} {y-20*s:.0f} L{x-150*s:.0f} {y-60*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{7*s:.0f}" stroke-linejoin="round" filter="url(#sh)"/>'
            f'<path d="M{x-50*s:.0f} {y+40*s:.0f} L{x-5*s:.0f} {y-30*s:.0f} L{x+15*s:.0f} {y} L{x+30*s:.0f} {y-15*s:.0f} L{x+55*s:.0f} {y+40*s:.0f}Z" fill="#8e9aa6"/>'
            f'<path d="M{x-5*s:.0f} {y-30*s:.0f} V{y-70*s:.0f}" {st(5*s,B)}/><path d="M{x-5*s:.0f} {y-70*s:.0f} L{x+25*s:.0f} {y-62*s:.0f} L{x-5*s:.0f} {y-54*s:.0f}Z" fill="{R}"/>')
# litmus panel
P_=tshirt(380,420,1.9)
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
rows=[flag(800,200,.75,G), person(780,420,.75,SKIN[1])+person(840,430,.7,SKIN[2]), heart(810,620,1.2,R)]
for k,r in enumerate(rows):
    P_+=r+ok(980,[200,410,620][k],40)
panel('vision-statement-litmus-test',P_)
# stages
stage('vision-statement-niche',''.join(f'<circle cx="200" cy="130" r="{r}" fill="{c}"/>' for r,c in ((90,R),(64,"#fff"),(40,R),(16,"#fff"))))
stage('vision-statement-stretch-goal',f'<path d="M80 220 L200 60 L320 220Z" fill="#8e9aa6"/>'+f'<path d="M200 60 V10" {st(8,B)}/><path d="M200 10 L250 24 L200 38Z" fill="{R}"/>'+arrow(110,190,180,110,G,10))
stage('vision-statement-time-horizon',f'<rect x="120" y="50" width="160" height="150" rx="12" fill="#fff" stroke="{B}" stroke-width="8"/><rect x="120" y="50" width="160" height="40" rx="12" fill="{R}"/><rect x="120" y="76" width="160" height="14" fill="{R}"/>'+''.join(f'<rect x="{140+k*36}" y="{108+j*30}" width="22" height="18" rx="3" fill="{BL if (k,j)!=(3,2) else G}"/>' for k in range(4) for j in range(3)))
print('ok')
