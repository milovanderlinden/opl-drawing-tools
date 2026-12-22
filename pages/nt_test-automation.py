import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def eye(x,y,s): return f'<path d="M{x-34*s:.0f} {y} Q{x} {y-30*s:.0f} {x+34*s:.0f} {y} Q{x} {y+30*s:.0f} {x-34*s:.0f} {y}Z" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/><circle cx="{x}" cy="{y}" r="{11*s:.0f}" fill="{B}"/>'
def cloud(x,y,s,c=BL): return f'<path d="M{x-36*s:.0f} {y+16*s:.0f} Q{x-50*s:.0f} {y-6*s:.0f} {x-24*s:.0f} {y-10*s:.0f} Q{x-16*s:.0f} {y-34*s:.0f} {x+8*s:.0f} {y-22*s:.0f} Q{x+34*s:.0f} {y-30*s:.0f} {x+36*s:.0f} {y-4*s:.0f} Q{x+54*s:.0f} {y+6*s:.0f} {x+40*s:.0f} {y+16*s:.0f}Z" fill="{c}" stroke="{B}" stroke-width="{4*s:.0f}"/>'
def stagebox(x,y,r,inner,state=1):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{B}" stroke-width="{r*.1:.0f}" filter="url(#sh)"/>'+inner
    if state: o+=ok(x+r*.72,y-r*.72,r*.32)
    return o
# header
o=f'<path d="M700 420 C800 420 800 250 900 250 M700 420 H900 M700 420 C800 420 800 590 900 590 M960 250 C1020 250 1020 420 1060 420 M960 420 H1060 M960 590 C1020 590 1020 420 1060 420" {st(10,"#c7d3df")}/>'
o+=screen(470,320,240,200)+code(590,420,1.0,B)
o+=stagebox(920,250,62,gear(920,250,32,G,8,'#fff'))
o+=stagebox(920,420,62,cloud(920,424,.8))
o+=stagebox(920,590,62,eye(920,590,1.05))
o+=f'<circle cx="1120" cy="420" r="72" fill="{B}"/>'+rocket(1120,420,1.15,"#fff")
o+=person(590,580,1.0,SKIN[1])
header('test-automation-illustration',safe(o,1.0,800,450))
# pyramid panel
pz=f'<path d="M600 120 L860 640 H340Z" fill="#eef3f8" stroke="{B}" stroke-width="8" stroke-linejoin="round"/>'
pz+=f'<path d="M470 380 H730 M405 510 H795" stroke="{B}" stroke-width="6"/>'
pz+=eye(600,300,1.2)+cloud(600,450,1.1)+gear(600,580,40,G,8,'#eef3f8')
pz+=arrow(220,560,220,200,B,8)+arrow(220,200,220,560,B,8)+network(220,140,1.1,B)
pz+=''.join(f'<rect x="{186+k*40}" y="600" width="30" height="40" rx="5" fill="{BL}" stroke="{B}" stroke-width="4"/>' for k in range(2))
pz+=arrow(980,560,980,200,B,8)+arrow(980,200,980,560,B,8)+ptimer(980,140,40,.8)+f'<path d="M985 590 L960 640 H982 L972 680 L1004 626 H982 L996 590Z" fill="{Y}" stroke="{B}" stroke-width="4"/>'
pz+=f'<path d="M560 700 V660 M640 700 V660" {st(6,G)}/>' if False else ''
panel('test-automation-pyramid',pz)
# quality panel: scale balance few big stars outweigh many small tests
pz=f'<path d="M600 700 V230" {st(12,B)}/><path d="M520 710 H680" {st(14,B)}/>'
ang=math.radians(-9)
L=360; x1=600-L*math.cos(ang); y1=230-L*math.sin(ang); x2=600+L*math.cos(ang); y2=230+L*math.sin(ang)
pz+=f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" {st(12,B)}/><circle cx="600" cy="230" r="16" fill="{B}"/>'
for (px,py),items in (((x1,y1),'many'),((x2,y2),'few')):
    pz+=f'<path d="M{px:.0f} {py:.0f} L{px-90:.0f} {py+170:.0f} M{px:.0f} {py:.0f} L{px+90:.0f} {py+170:.0f}" {st(5,B)}/><path d="M{px-110:.0f} {py+170:.0f} H{px+110:.0f} Q{px+100:.0f} {py+220:.0f} {px:.0f} {py+220:.0f} Q{px-100:.0f} {py+220:.0f} {px-110:.0f} {py+170:.0f}Z" fill="{BL}" stroke="{B}" stroke-width="5"/>'
    if items=='many':
        for r in range(3):
            for c in range(6-r):
                pz+=f'<circle cx="{px-75+c*30+r*15:.0f}" cy="{py+155-r*24:.0f}" r="12" fill="#9aa7b5"/>'
    else:
        import math as m
        for k,dx in enumerate((-45,45,0)):
            cx=px+dx; cy=py+130-(k==2)*60; r=40
            pts=' '.join(f'{cx+(r if q%2==0 else r*.45)*m.sin(q*m.pi/5):.1f},{cy-(r if q%2==0 else r*.45)*m.cos(q*m.pi/5):.1f}' for q in range(10))
            pz+=f'<polygon points="{pts}" fill="{Y}" stroke="#d9a400" stroke-width="4"/>'
panel('test-automation-value',pz)
def stg(n,b): stage('test-automation-'+n,b)
stg('static',screen(100,40,200,150)+''.join(f'<rect x="125" y="{65+k*24}" width="{[120,90,140,70,110][k]}" height="10" rx="5" fill="{[BL,G,R,BL,Y][k]}"/>' for k in range(5))+mag(290,170,34))
stg('lint',screen(100,40,200,150)+''.join(f'<rect x="{125+(k%2)*20}" y="{65+k*24}" width="{[120,90,110,70,110][k]}" height="10" rx="5" fill="{[BL,G,BL,G,Y][k]}"/>' for k in range(5))+ok(300,60,26))
stg('unit',gear(200,130,70,G,9,'#e9eef4'))
stg('e2e',''.join(f'<rect x="{50+k*110}" y="95" width="80" height="70" rx="10" fill="{[BL,OR,LG][k]}" stroke="{B}" stroke-width="4"/>' for k in range(3))+arrow(132,130,158,130,B,6)+arrow(242,130,268,130,B,6)+ok(330,80,22))
stg('policy',f'<rect x="130" y="40" width="140" height="180" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/>'+''.join(check(160,80+k*40,.6,G,5)+f'<rect x="185" y="{74+k*40}" width="65" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4)))
stg('security',shield(200,130,2.0,G)+lock(300,180,.8,B))
print('ok')
