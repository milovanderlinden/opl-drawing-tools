import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#1f2d3d"; ICE1="#cfe8f7"; ICE2="#a9d4ee"; SEA="#2e8fc6"; DEEP="#1f6fa3"
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+24*s:.0f} C{x-40*s:.0f} {y-4*s:.0f} {x-24*s:.0f} {y-34*s:.0f} {x} {y-14*s:.0f} C{x+24*s:.0f} {y-34*s:.0f} {x+40*s:.0f} {y-4*s:.0f} {x} {y+24*s:.0f}Z" fill="{c}"/>'
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="#d9a400" stroke-width="{max(2,r/12):.0f}" stroke-linejoin="round"/>'
def compass(x,y,r,c="#fff"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{r*.14:.0f}"/><path d="M{x} {y-r*.75:.0f} L{x+r*.22:.0f} {y} L{x} {y+r*.75:.0f} L{x-r*.22:.0f} {y}Z" fill="{c}"/><path d="M{x} {y-r*.75:.0f} L{x+r*.22:.0f} {y} L{x-r*.22:.0f} {y}Z" fill="{R}"/>'
def notes(x,y,s=1): return ''.join(f'<rect x="{x+(k%3)*30*s:.0f}" y="{y+(k//3)*30*s:.0f}" width="{24*s:.0f}" height="{24*s:.0f}" rx="3" fill="{[Y,PK,LG,OR,BL,Y][k]}"/>' for k in range(6))
def iceberg(cx,wl,s=1,full=True):
    # tip above waterline wl, big body below
    P=lambda pts:' '.join(f'{cx+a*s:.0f},{wl+b*s:.0f}' for a,b in pts)
    o=f'<polygon points="{P([(-150,0),(-110,-80),(-40,-100),(10,-170),(80,-110),(150,0)])}" fill="{ICE1}"/>'
    o+=f'<polygon points="{P([(10,-170),(80,-110),(150,0),(40,0)])}" fill="#e6f3fb"/>'
    if full:
        o+=f'<polygon points="{P([(-150,0),(150,0),(220,160),(170,330),(60,430),(-80,390),(-200,240)])}" fill="{SEA}" opacity=".9"/>'
        o+=f'<polygon points="{P([(-150,0),(-60,0),(-90,200),(-80,390),(-200,240)])}" fill="{DEEP}" opacity=".8"/>'
    return o

# ---------- header ----------
o=f'<rect x="420" y="450" width="760" height="380" rx="30" fill="#d5ebf7"/>'
o+=f'<path d="M435 450 H1165" {st(10,"#7cc0e6")}/>'
o+=iceberg(800,450,.85)
o+=notes(770,370,1.1)
o+=compass(790,520,34)+heart(790,615,1.1,"#fff")+star(798,710,34,"#fff")
o=o.replace('stroke="#d9a400"','stroke="#fff"')
header('establish-shared-principles-illustration',o)

# ---------- iceberg panel with layers ----------
o=f'<rect x="0" y="300" width="1200" height="500" fill="#d5ebf7"/>'+f'<path d="M0 300 H1200" {st(10,"#7cc0e6")}/>'
o+=iceberg(600,300,1.1)
o+=notes(560,200,1.2)
for k,(y,ic) in enumerate(((380,compass(600,380,36)),(500,heart(600,500,1.2,"#fff")),(620,star(610,620,38,"#fff").replace('stroke="#d9a400"','stroke="#fff"')))): o+=ic
for y in (440,560): o+=f'<path d="M470 {y} H760" stroke="#ffffff70" stroke-width="5" stroke-dasharray="16 12"/>'
panel('establish-shared-principles-iceberg',o)

# ---------- copying practices panel ----------
o=f'<rect x="0" y="380" width="1200" height="420" fill="#d5ebf7"/>'+f'<path d="M0 380 H1200" {st(10,"#7cc0e6")}/>'
o+=iceberg(320,380,.85)+notes(285,295,1.0)
o+=f'<g transform="rotate(28 880 380)">'+iceberg(880,380,.85,False)+notes(845,295,1.0)+'</g>'
o+=arrow(500,250,700,250,R,9)
o+=f'<path d="M820 470 Q860 520 900 470 M940 520 Q980 570 1020 520" fill="none" stroke="#7cc0e6" stroke-width="8"/>'
panel('establish-shared-principles-copying',o)

# ---------- one principle, many practices ----------
def eye(x,y,s=1): return f'<path d="M{x-60*s:.0f} {y} Q{x} {y-52*s:.0f} {x+60*s:.0f} {y} Q{x} {y+52*s:.0f} {x-60*s:.0f} {y}Z" fill="#fff" stroke="{D}" stroke-width="{8*s:.0f}"/><circle cx="{x}" cy="{y}" r="{18*s:.0f}" fill="{D}"/>'
o=f'<circle cx="600" cy="400" r="120" fill="{B}"/>'+eye(600,400,1.3).replace('fill="#fff" stroke="#1f2d3d"','fill="#fff" stroke="#fff"')
sats=[(250,180),(950,180),(220,620),(980,620)]
for k,(x,y) in enumerate(sats):
    o+=f'<path d="M600 400 L{x} {y}" stroke="#c7d3df" stroke-width="8"/>'
for k,(x,y) in enumerate(sats):
    o+=f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="100" fill="#fff"/></g>'
    if k==0: o+=''.join(f'<rect x="{x-60+c*42}" y="{y-50}" width="34" height="100" rx="4" fill="#eef1f5"/>' for c in range(3))+''.join(f'<rect x="{x-56+c*42}" y="{y-44+r*32}" width="26" height="24" rx="3" fill="{[Y,PK,LG][c]}"/>' for c in range(3) for r in range(3-c))
    if k==1: o+=''.join(f'<rect x="{x-55+i*28}" y="{y+40-h}" width="20" height="{h}" rx="3" fill="{G if i==3 else B}"/>' for i,h in enumerate((40,60,50,85)))
    if k==2: o+=screen(x-60,y-45,120,90)+f'<path d="M{x-14} {y-18} L{x+18} {y} L{x-14} {y+18}Z" fill="{R}"/>'
    if k==3: o+=''.join(f'<rect x="{x-60+(i%4)*30}" y="{y-40+(i//4)*30}" width="24" height="24" rx="3" fill="{[Y,PK,BL,LG,OR][i%5]}"/>' for i in range(12))
panel('establish-shared-principles-transparency',o)

# ---------- stages ----------
stage('establish-shared-principles-purpose', f'<circle cx="200" cy="130" r="80" fill="{DEEP}"/>'+star(200,132,52,Y))
stage('establish-shared-principles-values', f'<circle cx="200" cy="130" r="80" fill="{SEA}"/>'+heart(200,135,2.0,"#fff"))
stage('establish-shared-principles-principles', f'<circle cx="200" cy="130" r="80" fill="#5aaee0"/>'+compass(200,130,50))
stage('establish-shared-principles-practices', f'<circle cx="200" cy="130" r="80" fill="{ICE1}"/>'+notes(158,90,1.2))
print('ok')
