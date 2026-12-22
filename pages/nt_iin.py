import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def gearx(x,y,r,bad=False):
    o=gear(x,y,r,B)
    o+=(f'<circle cx="{x+r*.8:.0f}" cy="{y+r*.8:.0f}" r="{r*.42:.0f}" fill="{P}"/>'+cross(x+r*.8,y+r*.8,r/60,"#fff",max(3,r/10))) if bad else (f'<circle cx="{x+r*.8:.0f}" cy="{y+r*.8:.0f}" r="{r*.42:.0f}" fill="{G}"/>'+check(x+r*.8,y+r*.8,r/70,"#fff",max(3,r/10)))
    return o
def quad(x,y,w,h,s=1,notes=True,seed=1):
    rnd=random.Random(seed)
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{16*s:.0f}" fill="#fff"/></g><path d="M{x+w/2:.0f} {y+20*s:.0f} V{y+h-20*s:.0f} M{x+20*s:.0f} {y+h/2:.0f} H{x+w-20*s:.0f}" {st(8*s,D)}/>'
    cells=[(x,y,'is'),(x+w/2,y,'does'),(x,y+h/2,'isnot'),(x+w/2,y+h/2,'doesnot')]
    for cx,cy,k in cells:
        ix,iy=cx+60*s,cy+60*s
        if k=='is': o+=ok(ix,iy,34*s)
        if k=='isnot': o+=bad(ix,iy,34*s)
        if k=='does': o+=gearx(ix,iy,30*s)
        if k=='doesnot': o+=gearx(ix,iy,30*s,True)
        if notes:
            for j in range(rnd.randint(2,4)):
                nx=cx+120*s+(j%2)*90*s; ny=cy+40*s+(j//2)*80*s
                if nx+70*s<cx+w/2-10*s:
                    o+=f'<g transform="rotate({rnd.randint(-5,5)} {nx+35*s:.0f} {ny+30*s:.0f})"><rect x="{nx:.0f}" y="{ny:.0f}" width="{70*s:.0f}" height="{62*s:.0f}" rx="{4*s:.0f}" fill="{[LG,Y,PK,"#ffe7a3"][["is","does","isnot","doesnot"].index(k)] if True else Y}"/></g>'
    return o
header('is-is-not-does-does-not-illustration',quad(440,220,720,560,1.2))
panel('is-is-not-does-does-not-quadrants',quad(80,60,1040,680,1.6,seed=3))
# boundary panel: scope circle, notes inside and outside
rnd=random.Random(8)
o=f'<circle cx="600" cy="400" r="260" fill="{G}" opacity=".12"/><circle cx="600" cy="400" r="260" fill="none" stroke="{G}" stroke-width="10"/>'
for k in range(6):
    a=math.radians(k*60+15); r=140 if k%2 else 90
    o+=f'<g filter="url(#sh)"><rect x="{600+r*math.cos(a)-40:.0f}" y="{400+r*math.sin(a)-36:.0f}" width="80" height="72" rx="5" fill="{LG}"/></g>'
for k in range(7):
    a=math.radians(k*52+5); r=380
    x=600+r*math.cos(a)*1.25; y=400+r*math.sin(a)*.85
    if 60<x<1140 and 60<y<740: o+=f'<g filter="url(#sh)"><rect x="{x-40:.0f}" y="{y-36:.0f}" width="80" height="72" rx="5" fill="{PK}"/></g>'
panel('is-is-not-does-does-not-boundary',o)
# stages
stage('is-is-not-does-does-not-prepare', doc(110,60,1.0)+group(290,90,B,.9))
stage('is-is-not-does-does-not-is', ok(200,130,60))
stage('is-is-not-does-does-not-is-not', bad(200,130,60))
stage('is-is-not-does-does-not-does', gearx(190,120,62))
stage('is-is-not-does-does-not-does-not', gearx(190,120,62,True))
stage('is-is-not-does-does-not-synthesise', quad(110,50,180,160,.3,notes=False)+seal(310,180,28))
print('ok')
