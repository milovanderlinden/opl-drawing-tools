import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def star5(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.1f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def bolt(x,y,s,c=Y): return f'<path d="M{x+8*s:.0f} {y-36*s:.0f} L{x-18*s:.0f} {y+4*s:.0f} H{x-2*s:.0f} L{x-10*s:.0f} {y+36*s:.0f} L{x+18*s:.0f} {y-6*s:.0f} H{x+2*s:.0f}Z" fill="{c}" stroke="{B}" stroke-width="{3*s:.0f}" stroke-linejoin="round"/>'
def wave(x,y,s): return f'<path d="M{x-30*s:.0f} {y+30*s:.0f} V{y-30*s:.0f}" {st(5*s,B)}/><path d="M{x-30*s:.0f} {y-30*s:.0f} Q{x-10*s:.0f} {y-44*s:.0f} {x+5*s:.0f} {y-30*s:.0f} Q{x+20*s:.0f} {y-16*s:.0f} {x+38*s:.0f} {y-30*s:.0f} V{y} Q{x+20*s:.0f} {y+14*s:.0f} {x+5*s:.0f} {y} Q{x-10*s:.0f} {y-14*s:.0f} {x-30*s:.0f} {y}Z" fill="{P}"/>'
def icon(k,x,y,s):
    if k==0: return star5(x,y,30*s,Y)
    if k==1: return ''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{11*s:.0f}" fill="{B}"/>' for dx,dy in ((-24,-14),(22,-20),(-14,20),(24,16)))
    if k==2: return bolt(x,y,1.1*s)
    if k==3: return gear(x,y,int(28*s),G,8,'#fff')
    if k==4: return rocket(x,y+6*s,.8*s,R)
    return wave(x-4*s,y+4*s,.9*s)
def timeline(x0,x1,y,s,notes=True,n=6):
    o=f'<path d="M{x0} {y} H{x1}" {st(7*s,B)}/><path d="M{x1-4*s:.0f} {y-14*s:.0f} L{x1+14*s:.0f} {y} L{x1-4*s:.0f} {y+14*s:.0f}" {st(7*s,B)}/>'
    step=(x1-x0)/n
    for k in range(n):
        cx=x0+step*(k+.5)
        if k: o+=f'<path d="M{x0+step*k:.0f} {y-200*s:.0f} V{y+200*s:.0f}" stroke="#9aa7b5" stroke-width="{3*s:.0f}" stroke-dasharray="{8*s:.0f} {8*s:.0f}"/>'
        o+=f'<circle cx="{cx:.0f}" cy="{y}" r="{40*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'+icon(k,cx,y,.95*s)
        if notes:
            nw=step*.36
            for j in range(2):
                for r in range(2):
                    o+=note(cx-nw-3+j*(nw+6),y-80*s-(r+1)*(nw+8),nw,nw,LG,(-3,3)[(j+r)%2],0)
                    o+=note(cx-nw-3+j*(nw+6),y+80*s+r*(nw+8),nw,nw,PK,(2,-2)[(j+r)%2],0)
    return o
o=timeline(470,1130,480,1.0)+ok(445,340,22)+bad(445,620,22)
header('team-story-illustration',safe(o,1.0,800,480))
stage('team-story-setup',f'<rect x="50" y="40" width="300" height="180" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+timeline(70,320,130,.45,False))
stage('team-story-reflect',person(140,120,1.1,SKIN[1])+note(250,60,60,60,LG,-4,0)+note(250,150,60,60,PK,3,0)+marker(330,110,.8) if False else person(140,120,1.1,SKIN[1])+note(230,50,60,60,LG,-4,0)+note(230,140,60,60,PK,3,0))
stage('team-story-share',f'<rect x="40" y="30" width="230" height="160" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+timeline(55,250,110,.36,True)+person(320,130,1.0,P))
stage('team-story-discuss',group(200,110,SKIN[1],1.4)+speech(110,60,.8,"#fff",B)+speech(290,60,.8,"#fff",B))
# panel: the six stages as a journey path with highs and lows
pz=f'<path d="M110 520 C260 520 280 300 400 330 C520 360 520 600 640 560 C760 520 760 330 880 300 C980 280 1020 400 1100 420" {st(10,"#c7d3df")}/>'
pts=[(130,520),(330,330),(560,560),(720,470),(880,300),(1080,410)]
for k,(x,y) in enumerate(pts): pz+=f'<circle cx="{x}" cy="{y}" r="66" fill="#fff" stroke="{B}" stroke-width="6" filter="url(#sh)"/>'+icon(k,x,y,1.6)
panel('team-story-stages',pz)
print('ok')
