import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; MP="#7c4dff"; MG="#2f9e44"; HT="#e8577a"
def sn(x,y,c,s=1,r=0): return f'<rect x="{x-24*s:.0f}" y="{y-24*s:.0f}" width="{48*s:.0f}" height="{48*s:.0f}" rx="{5*s:.0f}" fill="{c}" stroke="#00000022" stroke-width="2" transform="rotate({r} {x} {y})"/>'
def heart(x,y,s=1,c=HT): return f'<path d="M{x} {y+28*s:.0f} C{x-50*s:.0f} {y-6*s:.0f} {x-30*s:.0f} {y-42*s:.0f} {x} {y-18*s:.0f} C{x+30*s:.0f} {y-42*s:.0f} {x+50*s:.0f} {y-6*s:.0f} {x} {y+28*s:.0f}Z" fill="{c}"/>'
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y-8*s:.0f}" r="{24*s:.0f}" fill="{Y}" stroke="#d9a400" stroke-width="{4*s:.0f}"/><rect x="{x-11*s:.0f}" y="{y+14*s:.0f}" width="{22*s:.0f}" height="{14*s:.0f}" rx="{3*s:.0f}" fill="#9aa7b5"/>'
def book(x,y,s=1,c=B): return f'<path d="M{x} {y-22*s:.0f} Q{x-20*s:.0f} {y-32*s:.0f} {x-40*s:.0f} {y-24*s:.0f} V{y+26*s:.0f} Q{x-20*s:.0f} {y+18*s:.0f} {x} {y+28*s:.0f} Q{x+20*s:.0f} {y+18*s:.0f} {x+40*s:.0f} {y+26*s:.0f} V{y-24*s:.0f} Q{x+20*s:.0f} {y-32*s:.0f} {x} {y-22*s:.0f}Z M{x} {y-22*s:.0f} V{y+28*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/>'
def steps(x,y,n,w,h,c): return ''.join(f'<rect x="{x+i*w}" y="{y-(i+1)*h}" width="{w}" height="{(i+1)*h}" rx="6" fill="{c}" opacity="{.45+i*.18:.2f}"/>' for i in range(n))
# header: a mentor at a board of notes, a mentee climbing steps of growth
o=f'<g filter="url(#sh)"><rect x="640" y="330" width="300" height="220" rx="16" fill="#fff"/></g>'
for i,(c,r) in enumerate(((Y,-6),(PK,4),(LG,-3),("#9ec5ff",6),(Y,2),(PK,-5))): o+=sn(700+(i%3)*90,390+(i//3)*100,c,1.3,r)
o+=person(560,560,1.4,MP)
o+=steps(960,620,3,65,45,"#9ec5ff")+person(1123,440,1.0,MG)
o+=arrow(960,460,1050,410,G,8)
header('mentorship-illustration',safe(o,1.0,845,470))
# panel: mentor and mentee context cards side by side, feeding one agreement
def ctx(x,c):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="80" width="340" height="560" rx="22" fill="#fff"/></g><rect x="{x}" y="80" width="340" height="26" rx="12" fill="{c}"/>'
    o+=person(x+170,240,.8,c)
    for j in range(6): o+=f'<circle cx="{x+50+(j%3)*100}" cy="{320+(j//3)*44}" r="12" fill="{c}" opacity=".7"/><rect x="{x+68+(j%3)*100}" y="{314+(j//3)*44}" width="44" height="12" rx="6" fill="#c7d3df"/>'
    for j in range(3): o+=sn(x+90+j*80,440,(Y,LG,PK)[j],1.1,(-5,3,6)[j])
    o+=f'<rect x="{x+40}" y="510" width="260" height="100" rx="12" fill="none" stroke="{P}" stroke-width="6" stroke-dasharray="16 10"/>'+sn(x+120,560,"#c7d3df",.9)+sn(x+220,560,"#c7d3df",.9)
    return o
o=ctx(60,MP)+ctx(800,MG)
o+=f'<g filter="url(#sh)"><rect x="470" y="250" width="260" height="380" rx="18" fill="{Y}"/></g>'
for k,(xx,yy,ww,hh,c) in enumerate(((490,270,220,110,"#fff"),(490,395,105,100,"#fff"),(605,395,105,100,"#7c4dff"),(490,510,220,100,"#1f6fd1"))): o+=f'<rect x="{xx}" y="{yy}" width="{ww}" height="{hh}" rx="8" fill="{c}"/>'
o+=arrow(410,440,465,440,D,7)+arrow(795,440,740,440,D,7)
panel('mentorship-context',o)
# panel: timeline with three lanes from start to finish
o=f'<path d="M170 700 H1080" {st(10,D)}/>'+flag(170,660,.7,G)+flag(1080,660,.7,P)
for k,(icon,c) in enumerate(((heart(110,150,.7),PK),(bulb(110,330,1.1),Y),(book(110,510,.9),"#9ec5ff"))):
    y=150+k*180
    o+=f'<rect x="170" y="{y-65}" width="930" height="130" rx="16" fill="#eef2f6"/>'+icon
    for j,x in enumerate((260,430,560,760,900,1010)[:5-(k%2)]): o+=sn(x+(k*30),y,c,1.3,(-4,5,-2,3,-6)[j])
panel('mentorship-timeline',o)
# panel: session card, a workspace and actions
o=f'<g filter="url(#sh)"><rect x="100" y="90" width="1000" height="620" rx="22" fill="#fff"/></g>'
o+=f'<rect x="140" y="130" width="600" height="540" rx="14" fill="#eef2f6"/>'
o+=f'<circle cx="300" cy="300" r="80" fill="none" stroke="{B}" stroke-width="6"/><path d="M380 300 L520 230 M380 300 L540 400" {st(6,B)}/>'+sn(560,220,Y,1.2)+sn(580,410,LG,1.2)+sn(300,520,PK,1.3)+arrow(360,520,520,520,D,6)
for j in range(4):
    y=180+j*120
    o+=f'<rect x="790" y="{y-26}" width="52" height="52" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/><rect x="865" y="{y-8}" width="{190-j*25}" height="16" rx="8" fill="#c7d3df"/>'
    if j<2: o+=check(816,y,1.1,G,7)
panel('mentorship-session',o)
# stages for the three domains
fitstage('mentorship-alignment', person(110,200,1.0,MP)+person(290,200,1.0,MG)+f'<rect x="165" y="60" width="70" height="90" rx="8" fill="{Y}"/><path d="M180 90 H220 M180 110 H220 M180 130 H210" {st(5,"#fff")}/>')
stage('mentorship-sessions', ''.join(f'<rect x="{70+i*95}" y="70" width="70" height="80" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/><rect x="{70+i*95}" y="70" width="70" height="20" rx="8" fill="{B}"/>'+(check(105+i*95,125,.9,G,6) if i<2 else '') for i in range(3))+arrow(80,200,330,200,G,7))
stage('mentorship-reflection', f'<path d="M150 70 A70 70 0 1 1 90 160" {st(10,B)}/><path d="M78 140 L90 172 L118 152" {st(10,B)}/>'+flag(300,135,.9,P)+heart(150,140,.6))
print('ok')
