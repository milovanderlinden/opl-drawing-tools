import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; RD="#d6334a"; HT="#e8577a"
def heart(x,y,s=1,c=HT): return f'<path d="M{x} {y+28*s:.0f} C{x-50*s:.0f} {y-6*s:.0f} {x-30*s:.0f} {y-42*s:.0f} {x} {y-18*s:.0f} C{x+30*s:.0f} {y-42*s:.0f} {x+50*s:.0f} {y-6*s:.0f} {x} {y+28*s:.0f}Z" fill="{c}"/>'
def compass(x,y,r,ang=-35):
    a=math.radians(ang); ux,uy=math.sin(a),-math.cos(a); px,py=-uy,ux
    tip=(x+ux*r*.78,y+uy*r*.78); tail=(x-ux*r*.78,y-uy*r*.78); w=r*.16
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{D}" stroke-width="{r*.1:.0f}"/>'
    o+=''.join(f'<path d="M{x+r*.8*math.cos(t):.0f} {y+r*.8*math.sin(t):.0f} L{x+r*.9*math.cos(t):.0f} {y+r*.9*math.sin(t):.0f}" {st(r*.04,"#9aa7b5")}/>' for t in [k*math.pi/4 for k in range(8)])
    o+=f'<path d="M{tip[0]:.0f} {tip[1]:.0f} L{x+px*w:.0f} {y+py*w:.0f} L{x-px*w:.0f} {y-py*w:.0f}Z" fill="{RD}"/><path d="M{tail[0]:.0f} {tail[1]:.0f} L{x+px*w:.0f} {y+py*w:.0f} L{x-px*w:.0f} {y-py*w:.0f}Z" fill="#9aa7b5"/><circle cx="{x}" cy="{y}" r="{r*.08:.0f}" fill="{D}"/>'
    return o
def tshirt(x,y,s=1,c=B): return f'<path d="M{x-40*s:.0f} {y-60*s:.0f} L{x-90*s:.0f} {y-35*s:.0f} L{x-70*s:.0f} {y+5*s:.0f} L{x-50*s:.0f} {y-5*s:.0f} V{y+70*s:.0f} H{x+50*s:.0f} V{y-5*s:.0f} L{x+70*s:.0f} {y+5*s:.0f} L{x+90*s:.0f} {y-35*s:.0f} L{x+40*s:.0f} {y-60*s:.0f} Q{x} {y-35*s:.0f} {x-40*s:.0f} {y-60*s:.0f}Z" fill="{c}"/>'
def card(x,y,w,h,c="#fff",lines=2,lc="#c7d3df"): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="#00000018" stroke-width="2"/>'+''.join(f'<rect x="{x+14}" y="{y+18+k*20}" width="{w-28-k*20}" height="9" rx="4" fill="{lc}"/>' for k in range(lines))
# header: a compass pointing to a flag on a hill, the team behind it
o=f'<path d="M880 650 Q1025 430 1175 650Z" fill="#cfe8c4"/>'+flag(1025,470,1.4,RD)
o+=compass(590,460,150,50)
o+=person(780,640,.85,"#ec6624")+person(850,650,.85,"#7c4dff")
o+=f'<path d="M760 545 Q860 470 960 520" fill="none" stroke="#9aa7b5" stroke-width="7" stroke-dasharray="14 10"/>'
header('mission-statements-illustration',safe(o,1.05,800,480))
# panel: the three questions
o=''
for k,(x,c) in enumerate(((210,B),(600,"#ec6624"),(990,HT))):
    o+=f'<g filter="url(#sh)"><rect x="{x-170}" y="140" width="340" height="520" rx="24" fill="#fff"/></g><rect x="{x-170}" y="140" width="340" height="24" rx="12" fill="{c}"/><circle cx="{x}" cy="250" r="44" fill="{c}"/>'
    o+=qmark(x,253,.55,"#fff")
o+=compass(210,470,110,30)+group(600,500,"#ec6624",2.0)+heart(990,470,2.4)
panel('mission-statements-questions',o)
# panel: the t-shirt test
o=tshirt(420,430,2.6,B)+card(330,340,180,100,"#fff",3)+person(860,620,1.6,"#ec6624")+heart(860,330,1.1)
panel('mission-statements-tshirt',o)
# stages
fitstage('mission-statements-interview', person(130,200,1.0,"#7c4dff")+speech(205,85,1.3,"#fff",B)+qmark(205,80,.4,B)+person(300,200,1.0,"#2f9e44"))
stage('mission-statements-silent', ''.join(f'<rect x="{70+(k%4)*70}" y="{50+(k//4)*80}" width="56" height="56" rx="5" fill="{(Y,PK,LG,"#9ec5ff")[k%4]}"/>' for k in range(8))+ptimer(330,200,40,.25,"#ec6624"))
fitstage('mission-statements-personal', ''.join(person(x,215,.8,c)+card(x-40,40,80,60,"#fff",2) for x,c in ((90,"#ec6624"),(200,"#7c4dff"),(310,"#2f9e44"))))
fitstage('mission-statements-share', person(200,215,1.0,"#7c4dff")+speech(120,90,.7,"#fff",B)+speech(280,90,.7,"#fff",B)+heart(280,86,.4))
stage('mission-statements-consensus', card(60,50,90,60)+card(70,140,90,60)+arrow(175,130,225,130,D,7)+card(240,85,110,80,Y,3,"#fff")+ok(345,85,22))
stage('mission-statements-test', tshirt(200,130,1.2,B)+card(160,110,80,50,"#fff",2)+heart(320,80,.6))
print('ok')
