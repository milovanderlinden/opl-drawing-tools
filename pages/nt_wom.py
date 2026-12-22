import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def wheel(x,y,r,s=1):
    cols=[BL,R,B,G,PK,BL,R,G]
    o=f'<circle cx="{x}" cy="{y}" r="{r+10*s:.0f}" fill="{B}" filter="url(#sh)"/>'
    n=len(cols)
    for k,c in enumerate(cols):
        a1=2*math.pi*k/n-math.pi/2; a2=2*math.pi*(k+1)/n-math.pi/2
        o+=f'<path d="M{x} {y} L{x+r*math.cos(a1):.0f} {y+r*math.sin(a1):.0f} A{r} {r} 0 0 1 {x+r*math.cos(a2):.0f} {y+r*math.sin(a2):.0f}Z" fill="{c}" stroke="#fff" stroke-width="{4*s:.0f}"/>'
    o+=f'<circle cx="{x}" cy="{y}" r="{r*.18:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    o+=f'<path d="M{x+r+70*s:.0f} {y-34*s:.0f} L{x+r-10*s:.0f} {y} L{x+r+70*s:.0f} {y+34*s:.0f}Z" fill="{Y}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/>'
    o+=f'<path d="M{x-r*.55:.0f} {y-r-30*s:.0f} A{r+30*s:.0f} {r+30*s:.0f} 0 0 1 {x+r*.55:.0f} {y-r-30*s:.0f}" {st(6*s,"#9aa7b5")}/>' if False else ''
    return o
def spin_arrow(x,y,r,s=1):
    a1=math.radians(-150); a2=math.radians(-60)
    return f'<path d="M{x+r*math.cos(a1):.0f} {y+r*math.sin(a1):.0f} A{r} {r} 0 0 1 {x+r*math.cos(a2):.0f} {y+r*math.sin(a2):.0f}" {st(8*s,"#9aa7b5")}/><path d="M{x+r*math.cos(a2)-22*s:.0f} {y+r*math.sin(a2)-8*s:.0f} L{x+r*math.cos(a2):.0f} {y+r*math.sin(a2):.0f} L{x+r*math.cos(a2)-14*s:.0f} {y+r*math.sin(a2)+18*s:.0f}" {st(8*s,"#9aa7b5")}/>'
H=wheel(720,500,230)+spin_arrow(720,500,290)+bell(1080,330,1.3,R) if 'bell' in globals() else wheel(720,500,230)
H+=person(1070,640,1.4,SKIN[1])
header('wheel-of-misfortune-illustration',H)
# panel
P_=screen(330,50,540,320)+''.join(f'<rect x="{380+k*115}" y="{330-h}" width="80" height="{h}" rx="8" fill="{c}"/>' for k,(h,c) in enumerate(((110,G),(150,G),(240,R),(90,G))))
P_+=f'<g transform="translate(510 450) scale(1.5)">'+laptop(0,0,BL)+'</g>'+person(600,630,1.6,SKIN[1])
P_+=person(210,600,1.5,SKIN[3])+speech(270,450,1.5)
P_+=person(900,620,1.3,SKIN[0])+person(1010,640,1.3,SKIN[2])+person(1110,620,1.3,SKIN[1])
panel('wheel-of-misfortune-session',P_)
stage('wheel-of-misfortune-spin',wheel(200,130,90,.5))
stage('wheel-of-misfortune-investigate',chart(170,150,1.6,B)+mag(250,100,42,B))
stage('wheel-of-misfortune-communicate',person(120,170,1.0,SKIN[1])+person(280,170,1.0,SKIN[2])+speech(200,70,1.2))
stage('wheel-of-misfortune-debrief',person(130,160,.9,SKIN[0])+person(200,175,.9,SKIN[1])+person(270,160,.9,SKIN[2])+ok(320,70,34))
print('ok')
