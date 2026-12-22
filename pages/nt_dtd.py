import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#1f2d3d"
def cyc(x,y,r,c=B,w=8):
    o=''
    for a0 in (200,20):
        a1=a0+130
        x0,y0=x+r*math.cos(math.radians(a0)),y+r*math.sin(math.radians(a0))
        x1,y1=x+r*math.cos(math.radians(a1)),y+r*math.sin(math.radians(a1))
        o+=f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" {st(w,c)}/>'
        t=math.radians(a1+90); hx,hy=math.cos(t),math.sin(t)
        nx,ny=-hy,hx
        o+=f'<path d="M{x1-hx*16+nx*10:.0f} {y1-hy*16+ny*10:.0f} L{x1+hx*4:.0f} {y1+hy*4:.0f} L{x1-hx*16-nx*10:.0f} {y1-hy*16-ny*10:.0f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
    return o
def bin_(x,y,s=1): return f'<path d="M{x-26*s:.0f} {y-20*s:.0f} L{x-20*s:.0f} {y+34*s:.0f} H{x+20*s:.0f} L{x+26*s:.0f} {y-20*s:.0f}Z" fill="#fff" stroke="{D}" stroke-width="{6*s:.0f}" stroke-linejoin="round"/><path d="M{x-34*s:.0f} {y-22*s:.0f} H{x+34*s:.0f}" {st(7*s,D)}/>'
def card(x,y,c,s=1): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{70*s:.0f}" height="{50*s:.0f}" rx="5" fill="{c}"/></g><rect x="{x+10*s:.0f}" y="{y+14*s:.0f}" width="{44*s:.0f}" height="{7*s:.0f}" rx="3" fill="#00000030"/>'

# ---------- header ----------
o=f'<path d="M430 500 H1170" {st(8,"#9aa7b5")}/>'
for k,x in enumerate((520,700,880,1060)):
    o+=flask(x,280,.85,G) if k%2==0 else cyc(x,330,48,B,9)
    o+=pkg(x-55,620,110)
for x in (560,740,920):
    o+=arrow(x,420,x+80,580,D,7)
o+=bin_(610,230,1.1)+arrow(580,300,602,262,R,6)
o+=card(990,520,Y,1.1)
header('dual-track-delivery-illustration',o)

# ---------- tracks panel (redrawn from @kristysachse) ----------
o=f'<path d="M30 400 H1170" {st(8,D)}/>'
for k,x in enumerate((330,630,930)): o+=f'<path d="M{x} 370 V430" {st(8,D)}/>'
for k in range(4):
    x=180+k*300
    o+=flask(x-20,150,.9,G)
    if k>0: o+=cyc(x-150,215,42,B,8)
    o+=pkg(x-55,520,110)
    if k<3:
        o+=f'<path d="M{x+60} 440 Q{x+150} 560 {x+230} 500" {st(8,D)}/>'+arrow(x+225,505,x+238,496,D,8)
        o+=f'<path d="M{x+70} 520 Q{x+160} 520 {x+220} 440" {st(8,D)}/>'+arrow(x+214,450,x+224,432,D,8)
panel('dual-track-delivery-tracks',o)

# ---------- team panel ----------
o=f'<g filter="url(#sh)"><rect x="300" y="80" width="600" height="380" rx="14" fill="#fff"/></g>'
for c in range(3): o+=f'<rect x="{325+c*195}" y="105" width="180" height="16" rx="8" fill="#c7d3df"/>'
cards=[(0,0,PK),(0,1,Y),(0,2,PK),(1,0,Y),(1,1,PK),(2,0,Y),(2,1,Y)]
for c,r,col in cards: o+=card(350+c*195,145+r*95,col,1.6)
for x,col in ((180,SKIN[0]),(300,PK.replace('#f7a8b8','#d9708a')),(900,SKIN[2]),(1020,SKIN[1])): o+=person(x,560,1.3,col)
o+=f'<path d="M190 720 H1010" {st(10,"#c7d3df")}/>'
panel('dual-track-delivery-team',o)

# ---------- stages ----------
stage('dual-track-delivery-one-team', person(150,110,1.0,"#d9708a")+person(250,110,1.0,SKIN[2])+f'<path d="M90 225 H310" {st(8,"#c7d3df")}/>')
stage('dual-track-delivery-backlog', f'<g filter="url(#sh)"><rect x="130" y="30" width="140" height="200" rx="10" fill="#fff"/></g>'+''.join(card(165,45+k*45,[PK,Y,Y,PK][k],1.0) for k in range(4)))
stage('dual-track-delivery-designops', gear(150,130,52,B,9,"#e3e9f0")+marker(280,200,.9,-25)+f'<rect x="200" y="160" width="130" height="24" rx="4" fill="{Y}" transform="rotate(-20 265 172)"/>')
stage('dual-track-delivery-storymap', ''.join(f'<rect x="{90+c*62}" y="50" width="52" height="34" rx="4" fill="{OR}"/>' for c in range(4))+''.join(f'<rect x="{90+c*62}" y="{100+r*42}" width="52" height="32" rx="4" fill="{Y}"/>' for c in range(4) for r in range(3) if (c+r)%3!=2))
stage('dual-track-delivery-time', ptimer(200,135,70,.1,R))
stage('dual-track-delivery-start', flag(180,135,1.1,G)+arrow(240,190,320,190,R,8))
print('ok')
