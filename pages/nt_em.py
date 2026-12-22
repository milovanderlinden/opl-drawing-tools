import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#1f2d3d"
def head(cx,cy,r,s=1,w=10,fill="#fff",face=True):
    # profile head facing right: circle with nose/mouth notch, ear on the left, eye
    o=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{D}" stroke-width="{w}"/>'
    if face:
        a1,a2=math.radians(-8),math.radians(18)
        p1=(cx+r*math.cos(a1),cy+r*math.sin(a1)); p2=(cx+r*math.cos(a2),cy+r*math.sin(a2))
        o+=f'<path d="M{p1[0]:.0f} {p1[1]:.0f} L{cx+r*1.2:.0f} {cy+r*.2:.0f} L{p2[0]:.0f} {p2[1]:.0f}Z" fill="{fill}" stroke="{D}" stroke-width="{w}" stroke-linejoin="round"/>'
        o+=f'<path d="M{p1[0]+2:.0f} {p1[1]+w*.8:.0f} L{p2[0]+2:.0f} {p2[1]-w*.8:.0f}" stroke="{fill}" stroke-width="{w*1.1:.0f}"/>'
        o+=f'<path d="M{cx+r*.86:.0f} {cy+r*.48:.0f} L{cx+r*.62:.0f} {cy+r*.48:.0f}" {st(w,D)}/>'
        o+=f'<ellipse cx="{cx+r*.6:.0f}" cy="{cy-r*.38:.0f}" rx="{r*.06:.0f}" ry="{r*.13:.0f}" fill="{D}"/>'
        o+=f'<path d="M{cx-r*.92:.0f} {cy-r*.22:.0f} A{r*.24:.0f} {r*.24:.0f} 0 1 0 {cx-r*.92:.0f} {cy+r*.22:.0f}" fill="{fill}" stroke="{D}" stroke-width="{w}"/>'
    return o
def sn(x,y,c,s=1,r=0): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{50*s:.0f}" height="{50*s:.0f}" rx="3" fill="{c}" transform="rotate({r} {x+25*s:.0f} {y+25*s:.0f})"/></g>'
def eye(x,y,s=1): return f'<path d="M{x-40*s:.0f} {y} Q{x} {y-34*s:.0f} {x+40*s:.0f} {y} Q{x} {y+34*s:.0f} {x-40*s:.0f} {y}Z" fill="#fff" stroke="{D}" stroke-width="{7*s:.0f}"/><circle cx="{x}" cy="{y}" r="{12*s:.0f}" fill="{D}"/>'
def ear(x,y,s=1): return f'<path d="M{x+14*s:.0f} {y+34*s:.0f} C{x-30*s:.0f} {y+40*s:.0f} {x-30*s:.0f} {y-40*s:.0f} {x+6*s:.0f} {y-40*s:.0f} C{x+40*s:.0f} {y-40*s:.0f} {x+40*s:.0f} {y-6*s:.0f} {x+18*s:.0f} {y+4*s:.0f}" fill="none" stroke="{D}" stroke-width="{8*s:.0f}" stroke-linecap="round"/>'
def hand(x,y,s=1): return f'<rect x="{x-24*s:.0f}" y="{y-4*s:.0f}" width="{48*s:.0f}" height="{40*s:.0f}" rx="{12*s:.0f}" fill="{D}"/>'+''.join(f'<rect x="{x+(-24+k*13)*s:.0f}" y="{y-34*s:.0f}" width="{10*s:.0f}" height="{36*s:.0f}" rx="{5*s:.0f}" fill="{D}"/>' for k in range(4))+f'<rect x="{x+20*s:.0f}" y="{y-6*s:.0f}" width="{26*s:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="{D}" transform="rotate(-35 {x+22*s:.0f} {y})"/>'
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+24*s:.0f} C{x-40*s:.0f} {y-4*s:.0f} {x-24*s:.0f} {y-34*s:.0f} {x} {y-14*s:.0f} C{x+24*s:.0f} {y-34*s:.0f} {x+40*s:.0f} {y-4*s:.0f} {x} {y+24*s:.0f}Z" fill="{c}"/>'
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="#d9a400" stroke-width="3" stroke-linejoin="round"/>'

# ---------- header ----------
o=head(800,520,230,1,12)
o+=f'<path d="M800 330 V700" stroke="#c7d3df" stroke-width="6"/>'
o+=heart(720,470,1.6)+star(880,470,46)
for x,y,c,r in ((450,200,Y,-6),(1060,200,BL,5),(440,700,PK,4),(1070,700,LG,-4),(555,180,OR,3),(960,170,PK,-3)):
    o+=sn(x,y,c,2.0,r)
header('empathy-mapping-illustration',o)

# ---------- canvas panel ----------
o=f'<rect x="40" y="40" width="1120" height="720" fill="#fff" stroke="{D}" stroke-width="8"/>'
o+=f'<path d="M40 40 L470 300 M1160 40 L730 300 M40 760 L470 520 M1160 760 L730 520 M600 40 V170 M890 400 H1160" stroke="{D}" stroke-width="4"/>'
o+=f'<path d="M40 40 H1160 L770 270 Q600 150 430 270Z" fill="#e3e7ec"/>'
o+=head(600,410,230,1,9)
o+=f'<path d="M600 260 V560 M450 560 H760" stroke="#9aa7b5" stroke-width="5"/>'
o+=f'<path d="M520 350 L500 400 L530 400 L505 460" fill="none" stroke="{R}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'+star(690,400,40)
o+=person(430,120,.9,SKIN[0])+flag(790,120,.8,G)
o+=eye(1010,330,1.1)+speech(1010,610,1.2)+hand(600,690,1.1)+ear(220,400,1.2)
panel('empathy-mapping-canvas',o)

# ---------- stages ----------
stage('empathy-mapping-paper', f'<g filter="url(#sh)"><rect x="80" y="40" width="200" height="180" rx="6" fill="#fff"/></g>'+head(180,130,55,1,5)+marker(330,215,.75,-25))
stage('empathy-mapping-notes', head(200,130,60,1,5)+''.join(sn(x,y,c,.9,r) for x,y,c,r in ((60,40,Y,-5),(300,40,Y,4),(60,170,Y,3),(300,170,Y,-4))))
stage('empathy-mapping-colours', ''.join(sn(80+k*62,95,c,1.0,(k*5)%9-4) for k,c in enumerate((Y,PK,BL,LG,OR))))
stage('empathy-mapping-face', head(200,130,85,1,7,face=False)+f'<circle cx="170" cy="115" r="8" fill="{D}"/><circle cx="230" cy="115" r="8" fill="{D}"/><path d="M165 165 H235" {st(7,D)}/>')
stage('empathy-mapping-name', head(150,120,60,1,5)+f'<g filter="url(#sh)"><rect x="230" y="150" width="120" height="70" rx="8" fill="{R}"/></g><rect x="244" y="178" width="92" height="30" rx="4" fill="#fff"/><rect x="252" y="188" width="60" height="10" rx="5" fill="#9aa7b5"/>')
print('ok')
