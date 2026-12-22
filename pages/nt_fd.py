import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def flame(x,y,s=1):
    return f'<path d="M{x} {y-70*s:.0f} C{x+30*s:.0f} {y-30*s:.0f} {x+50*s:.0f} {y-20*s:.0f} {x+45*s:.0f} {y+15*s:.0f} C{x+40*s:.0f} {y+45*s:.0f} {x-40*s:.0f} {y+45*s:.0f} {x-45*s:.0f} {y+15*s:.0f} C{x-48*s:.0f} {y-10*s:.0f} {x-25*s:.0f} {y-20*s:.0f} {x-20*s:.0f} {y-40*s:.0f} C{x-8*s:.0f} {y-25*s:.0f} {x-5*s:.0f} {y-50*s:.0f} {x} {y-70*s:.0f}Z" fill="{R}"/><path d="M{x} {y-20*s:.0f} C{x+18*s:.0f} {y} {x+22*s:.0f} {y+10*s:.0f} {x+18*s:.0f} {y+25*s:.0f} C{x+12*s:.0f} {y+38*s:.0f} {x-14*s:.0f} {y+38*s:.0f} {x-18*s:.0f} {y+25*s:.0f} C{x-20*s:.0f} {y+8*s:.0f} {x-6*s:.0f} {y} {x} {y-20*s:.0f}Z" fill="{Y}"/>'
def rack(x,y,s=1,c=B,n=3):
    o=f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-n*24*s:.0f}" width="{120*s:.0f}" height="{n*48*s:.0f}" rx="{8*s:.0f}" fill="{c}"/></g>'
    for k in range(n):
        yy=y-n*24*s+k*48*s
        o+=f'<rect x="{x-48*s:.0f}" y="{yy+10*s:.0f}" width="{96*s:.0f}" height="{28*s:.0f}" rx="{4*s:.0f}" fill="#ffffff22"/><circle cx="{x+34*s:.0f}" cy="{yy+24*s:.0f}" r="{5*s:.0f}" fill="{G}"/>'
    return o
def die(x,y,s=1):
    o=f'<g filter="url(#sh)"><rect x="{x-34*s:.0f}" y="{y-34*s:.0f}" width="{68*s:.0f}" height="{68*s:.0f}" rx="{12*s:.0f}" fill="#fff" stroke="{D}" stroke-width="{5*s:.1f}"/></g>'
    return o+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{6*s:.0f}" fill="{D}"/>' for dx,dy in ((-16,-16),(16,-16),(0,0),(-16,16),(16,16)))
# header
o=rack(560,520,1.5,B,4)+flame(600,330,1.3)
o+=bell(800,300,1.1,R)
o+=''.join(laptop(830+k*150-60,560,B) for k in range(2))+group(900,400,SKIN[0],1.3)+person(1100,420,1.0,SKIN[2])
o+=f'<path d="M760 250 Q740 230 750 205 M840 250 Q860 230 850 205" {st(6,R)}/>'
header('fire-drills-illustration',o)
# loop panel
cx,cy,R0=600,400,260
o=f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="none" stroke="{GR}" stroke-width="12" stroke-dasharray="30 18"/>'
pts=[(cx,cy-R0),(cx+R0,cy),(cx,cy+R0),(cx-R0,cy)]
for x,y in pts: o+=f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="100" fill="#fff"/></g>'
o+=mag(pts[0][0]-12,pts[0][1]-12,38,B)+excl(pts[1][0],pts[1][1],50,P)+speech(pts[2][0],pts[2][1]-6,1.1,"#fff",B)+ok(pts[3][0],pts[3][1],52)
for a in (45,135,225,315):
    r=math.radians(a); x=cx+R0*math.cos(r); y=cy+R0*math.sin(r); t2=math.radians(a+90)
    o+=f'<path d="M{x-24*math.cos(t2)+14*math.cos(r):.0f} {y-24*math.sin(t2)+14*math.sin(r):.0f} L{x+10*math.cos(t2):.0f} {y+10*math.sin(t2):.0f} L{x-24*math.cos(t2)-14*math.cos(r):.0f} {y-24*math.sin(t2)-14*math.sin(r):.0f}" {st(9,R)}/>'
o+=flame(cx,cy+20,1.2)
panel('fire-drills-loop',o)
# roles panel
o=card(40,120,340,560)+card(430,120,340,560)+card(820,120,340,560)
o+=group(210,280,SKIN[1],1.4)+seal(210,520,60)
o+=person(600,250,1.4,SKIN[0])+die(560,520,1.2)+flame(660,520,.7)
o+=group(990,280,SKIN[2],1.4)+laptop(930,470,B)
panel('fire-drills-roles',o)
# stages
stage('fire-drills-replica', rack(140,140,.8,"#9aa7b5",3)+arrow(195,140,245,140,R,6)+rack(290,140,.8,B,3))
stage('fire-drills-scenarios', ''.join(f'<g transform="rotate({-12+k*12} 200 200)"><rect x="{150}" y="50" width="100" height="140" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/></g>' for k in range(3))+flame(200,125,.55))
stage('fire-drills-schedule', f'<rect x="120" y="50" width="160" height="150" rx="12" fill="#fff" stroke="{B}" stroke-width="7"/><rect x="120" y="50" width="160" height="34" rx="10" fill="{B}"/>'+''.join(f'<rect x="{138+(k%4)*34}" y="{100+(k//4)*32}" width="24" height="22" fill="{R if k in (5,6,7) else GR}"/>' for k in range(12)))
stage('fire-drills-game', rack(150,150,.75,B,3)+flame(170,70,.55)+die(290,140,1.0))
stage('fire-drills-learn', group(150,90,SKIN[1],1.0)+acc(290,130,.55))
print('ok')
