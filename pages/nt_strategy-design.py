import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
TR="#8a5a3b"; DG="#4f8a3c"; MG="#6fae4a"
def oak(x,y,s):  # y = ground
    return f'<rect x="{x-14*s:.0f}" y="{y-110*s:.0f}" width="{28*s:.0f}" height="{110*s:.0f}" fill="{TR}"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{r*s:.0f}" fill="{DG}"/>' for dx,dy,r in ((-60,-140,55),(60,-140,55),(0,-180,70),(-30,-120,50),(30,-120,50)))
def redwood(x,y,s): return f'<rect x="{x-8*s:.0f}" y="{y-60*s:.0f}" width="{16*s:.0f}" height="{60*s:.0f}" fill="{TR}"/><path d="M{x} {y-260*s:.0f} L{x+44*s:.0f} {y-50*s:.0f} H{x-44*s:.0f}Z" fill="#2f6b3a"/>'
def maple(x,y,s): return f'<rect x="{x-8*s:.0f}" y="{y-70*s:.0f}" width="{16*s:.0f}" height="{70*s:.0f}" fill="{TR}"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{r*s:.0f}" fill="{c}"/>' for dx,dy,r,c in ((-30,-100,36,R),(30,-100,36,OR),(0,-130,42,R)))
def dogwood(x,y,s): return f'<rect x="{x-6*s:.0f}" y="{y-50*s:.0f}" width="{12*s:.0f}" height="{50*s:.0f}" fill="{TR}"/><circle cx="{x}" cy="{y-80*s:.0f}" r="{40*s:.0f}" fill="{MG}"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{7*s:.0f}" fill="{PK}"/>' for dx,dy in ((-20,-90),(10,-100),(25,-75),(-10,-65),(0,-82)))
def flower(x,y,s,c): return f'<path d="M{x} {y} V{y-34*s:.0f}" {st(4*s,MG)}/><circle cx="{x}" cy="{y-40*s:.0f}" r="{10*s:.0f}" fill="{c}"/><circle cx="{x}" cy="{y-40*s:.0f}" r="{4*s:.0f}" fill="{Y}"/>'
def fern(x,y,s): return ''.join(f'<path d="M{x} {y} Q{x+a*s:.0f} {y-50*s:.0f} {x+a*1.6*s:.0f} {y-40*s:.0f}" {st(6*s,MG)}/>' for a in (-30,-12,12,30))
def mush(x,y,s): return f'<rect x="{x-5*s:.0f}" y="{y-18*s:.0f}" width="{10*s:.0f}" height="{18*s:.0f}" fill="#f3e6d0"/><path d="M{x-20*s:.0f} {y-16*s:.0f} Q{x} {y-44*s:.0f} {x+20*s:.0f} {y-16*s:.0f}Z" fill="{R}"/>'
def bee(x,y,s): return f'<ellipse cx="{x}" cy="{y}" rx="{12*s:.0f}" ry="{8*s:.0f}" fill="{Y}" stroke="{B}" stroke-width="{2*s:.0f}"/><path d="M{x-3*s:.0f} {y-8*s:.0f} V{y+8*s:.0f} M{x+4*s:.0f} {y-8*s:.0f} V{y+8*s:.0f}" stroke="{B}" stroke-width="{3*s:.0f}"/><ellipse cx="{x}" cy="{y-11*s:.0f}" rx="{7*s:.0f}" ry="{5*s:.0f}" fill="#fff" opacity=".85"/>'
def bird(x,y,s): return f'<path d="M{x-24*s:.0f} {y} Q{x-12*s:.0f} {y-14*s:.0f} {x} {y} Q{x+12*s:.0f} {y-14*s:.0f} {x+24*s:.0f} {y}" {st(5*s,B)}/>'
def sun(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}"/>'+''.join(f'<path d="M{x+r*1.3*math.cos(a):.0f} {y+r*1.3*math.sin(a):.0f} L{x+r*1.6*math.cos(a):.0f} {y+r*1.6*math.sin(a):.0f}" {st(r*.12,Y)}/>' for a in [k*math.pi/4 for k in range(8)])
def cloud(x,y,s): return f'<g fill="#c7d3df"><circle cx="{x-24*s:.0f}" cy="{y}" r="{26*s:.0f}"/><circle cx="{x+10*s:.0f}" cy="{y-12*s:.0f}" r="{30*s:.0f}"/><circle cx="{x+38*s:.0f}" cy="{y+4*s:.0f}" r="{22*s:.0f}"/><rect x="{x-50*s:.0f}" y="{y}" width="{110*s:.0f}" height="{26*s:.0f}" rx="{13*s:.0f}"/></g>'+''.join(f'<path d="M{x+dx*s:.0f} {y+36*s:.0f} l{-6*s:.0f} {16*s:.0f}" {st(4*s,BL)}/>' for dx in (-30,-6,18,42))
def fire(x,y,s): return fire_alert(x,y-60*s,y)   # the fire-alert icon
def vine(x,y,s): return f'<path d="M{x-14*s:.0f} {y} C{x+20*s:.0f} {y-30*s:.0f} {x-20*s:.0f} {y-60*s:.0f} {x+14*s:.0f} {y-90*s:.0f}" {st(6*s,"#9bc23c")}/>'+''.join(f'<ellipse cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" rx="{9*s:.0f}" ry="{5*s:.0f}" fill="#9bc23c"/>' for dx,dy in ((8,-20),(-8,-48),(8,-74)))
def pin(x,y,s,c): return f'<path d="M{x} {y} C{x-30*s:.0f} {y-38*s:.0f} {x-30*s:.0f} {y-72*s:.0f} {x} {y-72*s:.0f} C{x+30*s:.0f} {y-72*s:.0f} {x+30*s:.0f} {y-38*s:.0f} {x} {y}Z" fill="{c}" filter="url(#sh)"/><circle cx="{x}" cy="{y-48*s:.0f}" r="{10*s:.0f}" fill="#fff"/>'
import math
# header: forest scene with a map pin
o=f'<rect x="420" y="700" width="760" height="40" rx="20" fill="#c9a27a"/>'
o+=sun(1100,260,40)+cloud(560,260,1.0)
o+=oak(720,710,1.3)+redwood(930,710,1.2)+maple(1060,710,1.1)+dogwood(500,710,1.0)
o+=fern(610,708,1.0)+fern(1150,708,.8)+mush(820,708,1.2)+mush(850,708,.9)+flower(1000,708,.9,PK)+flower(560,708,.8,BL)
o+=bee(800,420,1.3)+bird(1000,330,1.2)
o+=pin(930,470,1.3,B)
header('strategy-design-illustration',safe(o,1.0,800,480))
# stages
stage('strategy-design-beliefs',f'<circle cx="200" cy="130" r="90" fill="#fff" stroke="{B}" stroke-width="8"/><path d="M200 60 L222 130 L200 200 L178 130Z" fill="{R}"/><path d="M200 130 L222 130 L200 200 L178 130Z" fill="#c7d3df"/><circle cx="200" cy="130" r="10" fill="{B}"/>')
stage('strategy-design-ecosystem',f'<rect x="60" y="214" width="280" height="14" rx="7" fill="#c9a27a"/>'+oak(140,220,.7)+redwood(240,220,.65)+maple(310,220,.6)+fern(80,218,.7)+mush(200,218,.8))
stage('strategy-design-position',f'<rect x="60" y="214" width="280" height="14" rx="7" fill="#c9a27a"/>'+redwood(130,220,.6)+oak(290,220,.6)+pin(210,200,1.6,B))
stage('strategy-design-cadence',''.join(f'<circle cx="200" cy="130" r="{r}" fill="none" stroke="{c}" stroke-width="9" stroke-dasharray="{r*5.2:.0f} 60"/>' for r,c in ((100,B),(72,G),(46,OR),(22,R))))
# panel: the corporate forest
o=f'<rect x="40" y="640" width="1120" height="120" rx="20" fill="#a07a55"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8a6644"/>' for x,y,r in ((120,700,10),(300,720,14),(520,690,9),(760,720,12),(980,700,10),(1100,730,8)))
o+=sun(1060,130,46)+cloud(250,140,1.1)+cloud(700,110,.8)
o+=oak(330,650,1.6)+redwood(560,650,1.4)+maple(720,650,1.2)+dogwood(140,650,1.2)+oak(980,650,1.0)+vine(940,650,1.2)
o+=''.join(flower(x,646,.9,c) for x,c in ((820,PK),(850,BL),(880,Y),(900,PK)))
o+=fern(440,646,1.2)+fern(1100,646,1.0)+mush(640,646,1.3)+mush(670,646,1.0)
o+=bee(260,420,1.4)+bee(180,480,1.1)+bird(820,260,1.5)+bird(880,230,1.1)+fire(1110,646,1.4)
panel('strategy-design-forest',o)
# panel: cadence rings
o=''
for r,c in ((330,B),(240,G),(150,OR),(70,R)):
    o+=f'<circle cx="600" cy="400" r="{r}" fill="none" stroke="{c}" stroke-width="22" stroke-dasharray="{r*5.6:.0f} {r*.7:.0f}" stroke-linecap="round" transform="rotate(-80 600 400)"/>'
    a=math.radians(-80+ (r*5.6)/(2*math.pi*r)*360)
    x=600+r*math.cos(a); y=400+r*math.sin(a)
o+=f'<circle cx="600" cy="400" r="26" fill="{R}"/>'
panel('strategy-design-cadence-rings',o)
print('ok')

# The Strategy Design canvas, with its words (allowed_text), in vector, on our dark blue (2026-12-28): articulate
# beliefs (aims, expeditions, objectives), cadence (every 5 years to monthly) and the ecosystem map.
T2_,T3_,T4_,T5_="#c7d3df","#a9bbcf","#8aa0b8","#5b7290"
o=f'<rect width="800" height="565" fill="{B}"/>'
o+=allowed_text(18,40,"articulate beliefs",30,"#fff",True,"start")+allowed_text(574,40,"cadence",30,"#fff",True,"start")+allowed_text(18,284,"ecosystem map",30,"#fff",True,"start")
o+=''.join(f'<rect x="{x}" y="54" width="156" height="183" rx="3" fill="#fff"/>'+allowed_text(x+6,72,l,11,B,True,"start") for x,l in ((20,"aims"),(200,"expeditions"),(380,"objectives")))
for k,(l,c) in enumerate((("every 5 years",T5_),("annually",T4_),("quarterly",T3_),("monthly",T2_))):
    o+=f'<rect x="574" y="{54+k*46}" width="206" height="45" fill="{c}"/>'+allowed_text(580,{0:66,1:112,2:158,3:204}[k],l,10.5,"#fff" if k==0 else B,True,"start")
o+=f'<rect x="20" y="302" width="760" height="242" rx="3" fill="#fff"/>'
panel('strategy-design-canvas',f'<g transform="scale(2)">{o}</g>',1600,1130)
