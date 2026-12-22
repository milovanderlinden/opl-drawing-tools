import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def repo(x,y,s=1,c=R):
    r=60*s
    o=f'<g filter="url(#sh)"><rect x="{x-r:.0f}" y="{y-r:.0f}" width="{2*r:.0f}" height="{2*r:.0f}" rx="{16*s:.0f}" fill="{c}" transform="rotate(45 {x} {y})"/></g>'
    o+=f'<path d="M{x-14*s:.0f} {y-34*s:.0f} V{y+34*s:.0f} M{x-14*s:.0f} {y-14*s:.0f} Q{x+18*s:.0f} {y-14*s:.0f} {x+18*s:.0f} {y+12*s:.0f}" {st(9*s,"#fff")}/>'
    return o+''.join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{10*s:.0f}" fill="#fff"/>' for a,b in ((x-14*s,y-34*s),(x-14*s,y+34*s),(x+18*s,y+16*s)))
def hexa(x,y,s=1,c=B):
    pts=' '.join(f'{x+50*s*math.cos(math.radians(a-90)):.0f},{y+50*s*math.sin(math.radians(a-90)):.0f}' for a in range(0,360,60))
    return f'<g filter="url(#sh)"><polygon points="{pts}" fill="{c}"/></g><rect x="{x-18*s:.0f}" y="{y-18*s:.0f}" width="{36*s:.0f}" height="{36*s:.0f}" rx="3" fill="none" stroke="#fff" stroke-width="{4*s:.1f}" stroke-dasharray="{8*s:.0f} {5*s:.0f}"/>'
def sync(x,y,r,c=G,w=10):
    o=''
    for a0 in (0,180):
        a1,a2=math.radians(a0+20),math.radians(a0+150)
        x1,y1=x+r*math.cos(a1),y+r*math.sin(a1); x2,y2=x+r*math.cos(a2),y+r*math.sin(a2)
        o+=f'<path d="M{x1:.0f} {y1:.0f} A{r} {r} 0 0 1 {x2:.0f} {y2:.0f}" {st(w,c)}/>'
        tx,ty=-math.sin(a2),math.cos(a2)
        o+=f'<path d="M{x2+tx*w*1.6:.0f} {y2+ty*w*1.6:.0f} L{x2-ty*w*1.4-tx*w*.4:.0f} {y2+tx*w*1.4-ty*w*.4:.0f} L{x2+ty*w*1.4-tx*w*.4:.0f} {y2-tx*w*1.4-ty*w*.4:.0f}Z" fill="{c}"/>'
    return o
def agent(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{62*s:.0f}" fill="#fff"/>'+sync(x,y,62*s,G,10*s)+gear(x,y,30*s,B)
# header: repo -> agent -> clusters
o=repo(530,500,1.5)+arrow(660,500,700,500,B,10)+agent(800,500,1.5)+f'<path d="M905 500 H960 M960 370 V630 M960 370 H990 M960 500 H990 M960 630 H990" {st(9,B)}/>'
o+=hexa(1070,370,1.25)+hexa(1070,500,1.25,"#5b7fa6")+hexa(1070,630,1.25)
header('gitops-illustration',o)
# loops panel
def loop(cx,cy,c):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="250" ry="200" fill="none" stroke="{c}" stroke-width="30" opacity=".9"/>'
o=loop(370,400,R)+loop(830,400,BL)
o+=f'<path d="M370 200 l30 -18 v36z" fill="{R}"/><path d="M830 600 l-30 18 v-36z" fill="{BL}"/>'
o+=card(130,330,130,130,"#fff")+code(195,395,.9,B)  # IDE
o+=card(305,140,130,130)+gear(370,205,34,R)          # build
o+=card(305,530,130,130)+check(370,595,2.0,G,12)      # test
o+=repo(600,400,1.1,D)
o+=card(765,140,130,130)+hexa(830,205,.85)            # deploy
o+=card(940,330,130,130)+chart(1005,395,.9,B)          # observe
o+=card(765,530,130,130)+gear(830,595,34,B)           # operate
panel('gitops-loops',o)
# flow panel
o=person(90,170,1.0,SKIN[2])+arrow(150,230,220,230,B,7)+repo(300,230,.9)+arrow(380,230,450,230,B,7)
o+=card(470,170,120,120)+gear(530,230,34,R)+arrow(610,230,680,230,B,7)+pkg(700,180,110)
o+=f'<path d="M755 290 V420 H400 V500" {st(7,B)} stroke-dasharray="14 12"/><path d="M386 496 L400 520 L414 496Z" fill="{B}"/>'
o+=repo(400,600,.9,D)+arrow(480,600,580,600,B,7)+agent(670,600,1.0)+arrow(760,600,850,600,B,7)
o+=hexa(950,540,.9)+hexa(950,680,.9,"#5b7fa6")+f'<path d="M1010 540 H1060 M1010 680 H1060" {st(6,GR)}/>'+ok(1090,540,22)+ok(1090,680,22)
panel('gitops-flow',o)
# drift panel
def blocks(x,y,cols):
    return ''.join(f'<rect x="{x+k*80}" y="{y}" width="64" height="64" rx="10" fill="{c}"/>' for k,c in enumerate(cols))
o=card(80,160,440,480)+repo(300,300,.9)+blocks(190,450,(G,G,G))
o+=card(680,160,440,480)+hexa(900,300,1.1)+blocks(790,450,(G,P,G))+f'<circle cx="902" cy="482" r="48" fill="none" stroke="{P}" stroke-width="6" stroke-dasharray="10 8"/>'
o+=bell(1060,230,.8,P)
o+=sync(600,400,46,G,9)
panel('gitops-drift',o)
# stages: four principles
stage('gitops-declarative', doc(110,70,1.0)+card(230,80,110,110,B)+code(285,135,.7,"#fff"))
stage('gitops-versioned', gitline(200,130,1.2,B,G))
stage('gitops-pulled', repo(130,130,.7)+hexa(290,130,.8)+arrow(270,85,170,85,G,7) if False else repo(120,130,.7)+hexa(290,130,.8)+f'<path d="M260 90 Q205 40 160 85" {st(7,G)}/><path d="M150 72 L158 96 L176 80Z" fill="{G}"/>')
stage('gitops-reconciled', hexa(200,130,.9)+sync(200,130,85,G,9))
print('ok')
