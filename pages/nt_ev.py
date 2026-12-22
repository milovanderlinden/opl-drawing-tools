import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
GR="#c7d3df"
def gauge(x,y,r,frac,c=G,w=None):
    w=w or r*.28
    def pt(f,rr): a=math.pi*(1-f); return x+rr*math.cos(a), y-rr*math.sin(a)
    x0,y0=pt(0,r); x1,y1=pt(1,r); xf,yf=pt(frac,r)
    o=f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" {st(w,"#e3e9ef")}/>'
    o+=f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {xf:.0f} {yf:.0f}" {st(w,c)}/>'
    nx,ny=pt(frac,r*.72)
    o+=f'<path d="M{x} {y} L{nx:.0f} {ny:.0f}" {st(w*.45,B)}/><circle cx="{x}" cy="{y}" r="{w*.6:.0f}" fill="{B}"/>'
    return o
def bubble(x,y,w,h,lens,c="#fff",edge=B,sw=6):
    o=f'<g filter="url(#sh)"><path d="M{x} {y} H{x+w} V{y+h} H{x+w*.3:.0f} L{x+w*.12:.0f} {y+h+h*.28:.0f} V{y+h} H{x}Z" fill="{c}" stroke="{edge}" stroke-width="{sw}" stroke-linejoin="round"/></g>'
    lh=h/(len(lens)+1)
    for i,f in enumerate(lens): o+=f'<rect x="{x+w*.1:.0f}" y="{y+lh*(i+1)-lh*.18:.0f}" width="{w*.8*f:.0f}" height="{lh*.36:.0f}" rx="{lh*.18:.0f}" fill="{GR}"/>'
    return o
def chip(x,y,s=1,c=B):
    o=''.join(f'<path d="M{x-30*s+k*20*s:.0f} {y-46*s:.0f} V{y+46*s:.0f} M{x-46*s:.0f} {y-30*s+k*20*s:.0f} H{x+46*s:.0f}" {st(6*s,c)}/>' for k in range(4))
    o+=f'<rect x="{x-36*s:.0f}" y="{y-36*s:.0f}" width="{72*s:.0f}" height="{72*s:.0f}" rx="{10*s:.0f}" fill="{c}"/>'
    o+=spark_star(x,y,16*s)
    return o
def spark_star(x,y,r,c="#fff"):
    return f'<path d="M{x} {y-r} Q{x+r*.15:.0f} {y-r*.15:.0f} {x+r} {y} Q{x+r*.15:.0f} {y+r*.15:.0f} {x} {y+r} Q{x-r*.15:.0f} {y+r*.15:.0f} {x-r} {y} Q{x-r*.15:.0f} {y-r*.15:.0f} {x} {y-r}Z" fill="{c}"/>'
def coin(x,y,n,r=18):
    return ''.join(f'<ellipse cx="{x}" cy="{y-k*12}" rx="{r}" ry="{r*.45:.0f}" fill="{Y}" stroke="#d9a400" stroke-width="3"/>' for k in range(n))
def bracket(x1,x2,y,c,w=7): return f'<path d="M{x1} {y-16} V{y} H{x2} V{y-16}" {st(w,c)}/>'
def codeic(x,y,s=1,c=B): return f'<path d="M{x-14*s:.0f} {y-18*s:.0f} L{x-32*s:.0f} {y} L{x-14*s:.0f} {y+18*s:.0f} M{x+14*s:.0f} {y-18*s:.0f} L{x+32*s:.0f} {y} L{x+14*s:.0f} {y+18*s:.0f}" {st(7*s,c)}/>'

# ---------- header ----------
o=bubble(430,200,360,250,(1,.8,.95,.6),sw=8)
o+=f'<path d="M560 560 V600" {st(10,GR)}/>'
o+=chip(560,690,1.4)
o+=arrow(800,330,850,330,R,10)
o+=card(860,190,320,300)+gauge(1020,420,125,.85)
for r,row in enumerate(((1,1,1,0),(1,1,0,1))):
    for k,g in enumerate(row): o+=(ok if g else bad)(890+k*80,600+r*90,32)
header('evals-illustration',o)

# ---------- certainty vs confidence ----------
o=card(60,120,500,560)
o+=f'<circle cx="190" cy="300" r="44" fill="{BL}"/>'+arrow(250,300,360,300,R,8)+f'<circle cx="430" cy="300" r="44" fill="{BL}"/>'
o+=ok(310,500,70)
o+=f'<path d="M600 140 V660" stroke="{GR}" stroke-width="6" stroke-dasharray="18 14"/>'
o+=card(640,120,500,560)
for i,(xx,yy,l) in enumerate(((680,170,(1,.6)),(900,160,(.8,1,.5)),(700,330,(.9,.7,1)),(920,320,(.5,.9)))):
    o+=bubble(xx,yy,180,100,l,sw=5)
o+=gauge(890,620,110,.85)
panel('evals-confidence',o)

# ---------- scope ----------
xs=[150,370,600,830,1050]
o=f'<path d="M150 300 H1050" {st(10,GR)}/>'
o+=person(xs[0],250,1.3,SKIN[1])
o+=f'<g filter="url(#sh)"><circle cx="{xs[1]}" cy="300" r="70" fill="#fff"/></g>'+dbase(xs[1],300,1.2,B)
o+=f'<g filter="url(#sh)"><circle cx="{xs[2]}" cy="300" r="70" fill="#fff"/></g>'+doc(xs[2]-48,246,1.1)
o+=f'<g filter="url(#sh)"><circle cx="{xs[3]}" cy="300" r="70" fill="#fff"/></g>'+chip(xs[3],300,.9)
o+=bubble(xs[4]-80,230,160,110,(1,.7,.9),sw=5)
o+=bracket(760,900,460,P,12)+bracket(290,900,560,R,12)+bracket(80,1120,660,B,12)
o+=mag(830,450-60,0,P) if False else ''
panel('evals-scope',o)

# ---------- pyramid ----------
o=f'<polygon points="600,90 300,690 900,690" fill="#fff"/>'
o+=f'<polygon points="600,90 700,290 500,290" fill="{P}"/>'
o+=f'<polygon points="500,290 700,290 800,490 400,490" fill="{B}"/>'
o+=f'<polygon points="400,490 800,490 900,690 300,690" fill="{G}"/>'
o+=person(600,190,.9,"#fff")
o+=chip(600,395,.85,"#fff").replace(f'fill="#fff"/>',f'fill="{B}"/>',1) if False else f'<rect x="566" y="361" width="68" height="68" rx="10" fill="#fff"/>'+spark_star(600,395,18,B)
o+=codeic(530,590,1.2,"#fff")+check(680,590,1.6,"#fff",12)
o+=coin(1020,240,5,34)+coin(1020,440,3,34)+coin(1020,640,1,34)
o+=f'<path d="M200 140 V690" stroke="{GR}" stroke-width="6" stroke-dasharray="18 14"/>'
o+=shield(110,400,2.0,R)
panel('evals-pyramid',o)

# ---------- offline vs online ----------
o=card(60,120,500,560)+dbase(200,330,1.8,B)+arrow(290,330,380,330,R,8)+ok(450,330,50)
o+=f'<path d="M140 520 H480" {st(10,GR)}/>'+''.join(f'<rect x="{150+k*70}" y="480" width="50" height="40" rx="6" fill="{[Y,PK,LG,BL,OR][k]}"/>' for k in range(5))
o+=card(640,120,500,560)
o+=group(760,230,SKIN[0],1.1)+group(890,230,SKIN[2],1.1)+group(1020,230,SKIN[1],1.1)
o+=f'<path d="M700 470 H1100 M700 470 V620 H1100" {st(5,GR)}/>'
o+=spark(700,470,400,150,[.9,.9,.88,.89,.75,.6,.45,.3],R)
panel('evals-offline-online',o)

# ---------- feedback loop ----------
cx,cy,R0=600,400,250
o=f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="none" stroke="{GR}" stroke-width="10" stroke-dasharray="30 18"/>'
pts=[(cx,cy-R0),(cx+R0,cy),(cx,cy+R0),(cx-R0,cy)]
for x,y in pts: o+=f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="95" fill="#fff"/></g>'
o+=group(pts[0][0],pts[0][1]-30,SKIN[1],1.0)
o+=thumb(pts[1][0]-28,pts[1][1],True,1.1,G)+thumb(pts[1][0]+30,pts[1][1]+6,False,1.1,P)
x,y=pts[2]
o+=''.join(f'<rect x="{x-60+dx}" y="{y-50+dy}" width="34" height="34" rx="4" fill="{c}"/>' for dx,dy,c in ((0,0,PK),(14,22,PK),(0,46,PK),(70,8,BL),(84,40,BL)))
x,y=pts[3]
o+=dbase(x,y,1.3,B)+f'<circle cx="{x+50}" cy="{y-50}" r="24" fill="{G}"/><path d="M{x+50} {y-62} V{y-38} M{x+38} {y-50} H{x+62}" {st(6,"#fff")}/>'
for a in (45,135,225,315):
    r=math.radians(a); x=cx+R0*math.cos(r); y=cy+R0*math.sin(r); t2=math.radians(a+90)
    o+=f'<path d="M{x-24*math.cos(t2)+14*math.cos(r):.0f} {y-24*math.sin(t2)+14*math.sin(r):.0f} L{x+10*math.cos(t2):.0f} {y+10*math.sin(t2):.0f} L{x-24*math.cos(t2)-14*math.cos(r):.0f} {y-24*math.sin(t2)-14*math.sin(r):.0f}" {st(9,R)}/>'
o+=chip(cx,cy,1.1)
panel('evals-feedback',o)

# ---------- step stages ----------
stage('evals-rubric', acc(200,135,.95))
stage('evals-dataset', dbase(200,130,1.6,B)+f'<circle cx="250" cy="80" r="22" fill="{G}"/><path d="M250 68 V92 M238 80 H262" {st(6,"#fff")}/>')
stage('evals-layers', '<polygon points="200,40 120,210 280,210" fill="#fff"/>'+f'<polygon points="200,40 228,100 172,100" fill="{P}"/><polygon points="172,100 228,100 254,155 146,155" fill="{B}"/><polygon points="146,155 254,155 280,210 120,210" fill="{G}"/>')
stage('evals-pipeline', ''.join(f'<g filter="url(#sh)"><circle cx="{100+k*100}" cy="130" r="38" fill="#fff"/></g>' for k in range(3))+f'<path d="M138 130 H162 M238 130 H262" {st(6,GR)}/>'+codeic(100,130,.8)+gear(200,130,26,B)+ok(300,130,30))
stage('evals-monitor', f'<path d="M90 70 V200 H320" {st(5,GR)}/>'+spark(100,70,210,120,[.8,.82,.79,.81,.7,.62],R)+f'<circle cx="300" cy="80" r="26" fill="{P}"/><path d="M300 66 V84" {st(6,"#fff")}/><circle cx="300" cy="94" r="4" fill="#fff"/>')
stage('evals-feedback-step', thumb(160,130,True,1.4,G)+thumb(250,140,False,1.4,P))
stage('evals-trend', f'<path d="M90 60 V200 H320" {st(5,GR)}/>'+''.join(f'<rect x="{110+k*42}" y="{200-h}" width="30" height="{h}" rx="4" fill="{G if k==4 else B}"/>' for k,h in enumerate((50,65,72,95,120))))
print('ok')
