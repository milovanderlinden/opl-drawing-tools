import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def star5(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.1f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def member(x,y,s,skin,shirt=R):
    # head skin, body shirt with team star
    return f'<circle cx="{x}" cy="{y}" r="{22*s:.0f}" fill="{skin}"/><path d="M{x-36*s:.0f} {y+80*s:.0f} Q{x-36*s:.0f} {y+30*s:.0f} {x} {y+30*s:.0f} Q{x+36*s:.0f} {y+30*s:.0f} {x+36*s:.0f} {y+80*s:.0f}Z" fill="{shirt}"/>'+star5(x,y+56*s,11*s,Y)
def shirt(x,y,s,c=R):
    return f'<path d="M{x-40*s:.0f} {y-50*s:.0f} L{x-15*s:.0f} {y-60*s:.0f} Q{x} {y-48*s:.0f} {x+15*s:.0f} {y-60*s:.0f} L{x+40*s:.0f} {y-50*s:.0f} L{x+62*s:.0f} {y-20*s:.0f} L{x+42*s:.0f} {y-8*s:.0f} L{x+36*s:.0f} {y-20*s:.0f} V{y+60*s:.0f} H{x-36*s:.0f} V{y-20*s:.0f} L{x-42*s:.0f} {y-8*s:.0f} L{x-62*s:.0f} {y-20*s:.0f}Z" fill="{c}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/>'+star5(x,y-12*s,18*s,Y)
def banner(x,y,s):
    return f'<path d="M{x} {y+90*s:.0f} V{y-80*s:.0f}" {st(8*s,B)}/><path d="M{x} {y-80*s:.0f} H{x+120*s:.0f} L{x+100*s:.0f} {y-48*s:.0f} L{x+120*s:.0f} {y-16*s:.0f} H{x}Z" fill="{R}"/>'+star5(x+50*s,y-48*s,20*s,Y)
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def target(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{R}"/>'
def team(cx,y,s):
    o=''
    xs=[-250,-150,-50,50,150,250]
    for i,dx in enumerate(xs): o+=member(cx+dx*s,y+(30 if i in (0,5) else 14 if i in (1,4) else 0)*s,1.4*s,SKIN[i%4])
    return o
o=banner(560,330,1.2)+team(800,470,1.1)+star5(980,250,30,Y)+star5(1060,320,18,Y)+star5(470,300,16,Y)
header('team-identity-illustration',safe(o,1.12,800,440))
stage('team-identity-name',banner(170,140,.9))
stage('team-identity-rituals',''.join(member(110+k*90,100,.9,SKIN[k]) for k in range(3))+star5(110,40,14,Y)+star5(290,40,14,Y)+star5(200,24,18,Y)+f'<path d="M80 230 H320" {st(6,B)}/>')
stage('team-identity-swag',shirt(200,140,1.3))
stage('team-identity-space',f'<rect x="80" y="40" width="240" height="190" rx="12" fill="#fff" stroke="{B}" stroke-width="5" filter="url(#sh)"/>'+banner(110,140,.55)+''.join(note(180+(k%3)*44,70+(k//3)*50,34,34,(Y,PK,LG,BL)[k%4],(-3,2,-2)[k%3],0) for k in range(6))+f'<rect x="170" y="180" width="130" height="30" rx="6" fill="{OR}"/>')
stage('team-identity-mission',target(200,130,80))
stage('team-identity-contract',doc(160,30,150,200) if False else f'<rect x="130" y="30" width="140" height="190" rx="10" fill="#fff" stroke="{B}" stroke-width="5" filter="url(#sh)"/>'+''.join(f'<rect x="155" y="{60+k*30}" width="{[90,70,80,60][k]}" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4))+seal(260,200,30))
pz=''
items=[(250,240,lambda x,y:banner(x-40,y+20,.75)),(600,240,lambda x,y:shirt(x,y+10,1.1)),(950,240,lambda x,y:target(x,y,70)),
       (250,560,lambda x,y:heart(x,y+10,2.0)),(600,560,lambda x,y:''.join(member(x-70+k*70,y-50,.9,SKIN[k]) for k in range(3))),(950,560,lambda x,y:f'<rect x="{x-60}" y="{y-80}" width="120" height="160" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/>'+''.join(f'<rect x="{x-40}" y="{y-55+k*28}" width="{[80,60,70,50][k]}" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4))+seal(x+50,y+70,30))]
for x,y,f in items: pz+=f'<circle cx="{x}" cy="{y}" r="135" fill="{BL}" opacity=".35"/>'+f(x,y)
panel('team-identity-ingredients',pz)
print('ok')
