import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def env(x,y,s=1,ghost=False,broken=False):
    o=''
    for i in range(2):
        for j in range(3):
            xx=x+(j-1)*80*s; yy=y+(i-.5)*80*s
            if broken: xx+=((i*3+j)%3-1)*14*s; yy+=((i+j)%2)*20*s
            rot=((i*3+j)%3-1)*14 if broken else 0
            o+=f'<rect x="{xx-32*s:.0f}" y="{yy-32*s:.0f}" width="{64*s:.0f}" height="{64*s:.0f}" rx="{10*s:.0f}" fill="{"none" if ghost else (B,G,OR,B,OR,G)[i*3+j]}" stroke="{"#9aa7b5" if ghost else "none"}" stroke-width="{5*s:.0f}" stroke-dasharray="{"10 8" if ghost else "0"}" transform="rotate({rot} {xx:.0f} {yy:.0f})"/>'
    return o
def repo(x,y,s=1):
    return f'<g filter="url(#sh)"><rect x="{x-70*s:.0f}" y="{y-90*s:.0f}" width="{140*s:.0f}" height="{180*s:.0f}" rx="{12*s:.0f}" fill="#fff"/></g>'+code(x,y-30*s,.9*s,B)+''.join(f'<rect x="{x-46*s:.0f}" y="{y+(20+k*22)*s:.0f}" width="{(92-k*24)*s:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="#9aa7b5"/>' for k in range(3))
def bug(x,y,s=1,c=OR):
    legs=''.join(f'<path d="M{x-12*s:.0f} {y+dy*s:.0f} L{x-28*s:.0f} {y+(dy+ddy)*s:.0f} M{x+12*s:.0f} {y+dy*s:.0f} L{x+28*s:.0f} {y+(dy+ddy)*s:.0f}" {st(3.5*s,D)}/>' for dy,ddy in ((-6,-8),(4,0),(14,8)))
    return legs+f'<ellipse cx="{x}" cy="{y+4*s:.0f}" rx="{16*s:.0f}" ry="{21*s:.0f}" fill="{c}"/><circle cx="{x}" cy="{y-19*s:.0f}" r="{10*s:.0f}" fill="{D}"/>'
o=env(570,370,1.05,broken=True)+repo(800,600,1.15)+env(1030,370,1.05)
o+=f'<path d="M600 500 Q620 600 690 610" {st(7,"#c7d3df")} stroke-dasharray="12 10"/>'
o+=f'<path d="M910 610 Q990 600 1010 500" {st(8,G)}/><path d="M994 514 L1010 494 L1026 514" {st(8,G)}/>'
header('offboarding-illustration',safe(o,1.0,800,495))
# panel: cadence: each round finds fewer bugs
o=''
for k in range(4):
    x=170+k*290
    o+=env(x,300,.8,broken=(k%2==0) and False)+repo(x,560,.7) if False else ''
for k,n in enumerate((4,2,1,0)):
    x=170+k*290
    o+=f'<g filter="url(#sh)"><rect x="{x-120}" y="160" width="240" height="420" rx="18" fill="#fff"/></g>'
    o+=env(x,270,.75)
    for b in range(n): o+=bug(x-60+(b%2)*120,420+(b//2)*90,.9)
    if n==0: o+=ok(x,460,46)
    if k<3: o+=f'<path d="M{x+130} 370 H{x+160}" {st(7,"#c7d3df")}/><path d="M{x+150} 358 L{x+164} 370 L{x+150} 382" {st(7,"#c7d3df")}/>'
o+=f'<path d="M100 660 H1100" {st(6,"#dbe3ec")}/>'+''.join(f'<circle cx="{170+k*290}" cy="660" r="16" fill="{B}"/>' for k in range(4))
panel('offboarding-rounds',o)
stage('offboarding-code', repo(200,135,.85))
stage('offboarding-deploy', env(200,130,.85))
stage('offboarding-destroy', env(200,140,.85,broken=True))
stage('offboarding-recreate', env(150,130,.6,ghost=True)+arrow(230,130,265,130,G,6)+env(320,130,.45))
stage('offboarding-repeat', f'<path d="M260 130 A60 60 0 1 1 230 78" {st(10,B)}/><path d="M214 62 L234 78 L214 96" {st(10,B)}/>'+f'<rect x="170" y="110" width="60" height="44" rx="6" fill="#fff" stroke="{B}" stroke-width="5"/><rect x="170" y="110" width="60" height="12" fill="{P}"/>')
print('ok')
