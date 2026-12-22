import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def ball(x,y,r,inner=''):
    return f'<path d="M{x-r*.7:.0f} {y+r*.85:.0f} H{x+r*.7:.0f} L{x+r*.9:.0f} {y+r*1.15:.0f} H{x-r*.9:.0f}Z" fill="#8a5a3b"/><circle cx="{x}" cy="{y}" r="{r}" fill="#d9e4f5" stroke="{P}" stroke-width="{r*.05:.0f}" filter="url(#sh)"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.4:.0f}" r="{r*.15:.0f}" fill="#fff" opacity=".8"/>'+inner
def falling(x,y,s):
    return f'<path d="M{x-80*s:.0f} {y+50*s:.0f} V{y-60*s:.0f} M{x-80*s:.0f} {y+50*s:.0f} H{x+80*s:.0f}" {st(6*s,B)}/><polyline points="{x-70*s:.0f},{y+10*s:.0f} {x-35*s:.0f},{y-30*s:.0f} {x},{y-10*s:.0f} {x+30*s:.0f},{y-45*s:.0f} {x+70*s:.0f},{y+40*s:.0f}" {st(8*s,R)}/><path d="M{x+52*s:.0f} {y+38*s:.0f} L{x+72*s:.0f} {y+44*s:.0f} L{x+74*s:.0f} {y+22*s:.0f}" {st(8*s,R)}/>'
def hexa(x,y,r,c):
    pts=' '.join(f'{x+r*math.cos(math.radians(60*k+30)):.0f},{y+r*math.sin(math.radians(60*k+30)):.0f}' for k in range(6))
    return f'<polygon points="{pts}" fill="{c}"/>'
# header
o=ball(800,440,190,falling(800,440,1.3))
o+=person(520,620,1.6,SKIN[0])+person(1080,620,1.6,SKIN[3])+person(620,700,1.2,SKIN[2])+person(980,700,1.2,SKIN[1])
header('strategic-pre-mortem-illustration',safe(o,1.0,800,480))
# stages
s1=f'<circle cx="200" cy="130" r="90" fill="#fff" stroke="{R}" stroke-width="12"/><circle cx="200" cy="130" r="52" fill="none" stroke="{R}" stroke-width="12"/><circle cx="200" cy="130" r="16" fill="{R}"/>'
s2=doc(110,40,1.5)+''.join(f'<rect x="{250}" y="{60+k*44}" width="{[90,70,80][k]}" height="28" rx="6" fill="{[BL,LG,Y][k]}"/>' for k in range(3))
s3=f'<circle cx="200" cy="130" r="80" fill="#fff" stroke="{B}" stroke-width="8"/><path d="M200 80 V130 L240 150" {st(8,B)}/><path d="M110 70 A100 100 0 0 0 110 190" {st(8,OR)}/><path d="M96 92 L110 66 L130 88" {st(8,OR)}/>'
s4=ball(200,120,80,falling(200,120,.6))
s5=f'<path d="M110 220 V40 M110 220 H330" {st(6,B)}/>'+''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x,y,c in ((160,180,Y),(220,150,OR),(290,70,R),(270,110,R),(150,100,OR),(310,190,Y)))+f'<rect x="240" y="44" width="80" height="90" rx="10" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="10 7"/>'
s6=f'<rect x="90" y="50" width="170" height="170" rx="12" fill="#fff" filter="url(#sh)"/>'+''.join(check(120,90+k*44,.8,G,7)+f'<rect x="146" y="{82+k*44}" width="{[60,48,56][k]}" height="14" rx="7" fill="#c7d3df"/>'+f'<circle cx="230" cy="{90+k*44}" r="12" fill="{[SKIN[0],SKIN[2],SKIN[3]][k]}"/>' for k in range(3))+ptimer(320,120,40,.6)
for n,b in (('goal',s1),('plan',s2),('history',s3),('failure',s4),('prioritise',s5),('actions',s6)): stage('strategic-pre-mortem-'+n,b)
# panel: failure categories hexagons
o=''
cells=[(420,200),(600,200),(330,355),(510,355),(690,355),(420,510),(600,510),(780,510)]
cols=[BL,LG,PK,Y,OR,BL,LG,"#c7d3df"]
for (x,y),c in zip(cells,cols): o+=hexa(x,y,96,c)
x,y=cells[0]; o+=person(x,y-30,.9,B)
x,y=cells[1]; o+=speech(x,y,1.0,"#fff",B)
x,y=cells[2]; o+=f'<path d="M{x-44} {y+24} L{x-50} {y-24} L{x-22} {y} L{x} {y-34} L{x+22} {y} L{x+50} {y-24} L{x+44} {y+24}Z" fill="{Y}" stroke="{B}" stroke-width="5" stroke-linejoin="round"/>'
x,y=cells[3]; o+=gear(x,y,40,B)
x,y=cells[4]; o+=ptimer(x,y,40,.85)
x,y=cells[5]; o+=f'<rect x="{x-56}" y="{y-16}" width="32" height="32" rx="5" fill="{B}"/><rect x="{x-16}" y="{y-16}" width="32" height="32" rx="5" fill="{B}"/><rect x="{x+24}" y="{y-16}" width="32" height="32" rx="5" fill="{B}"/>'
x,y=cells[6]; o+=''.join(f'<ellipse cx="{x}" cy="{y+20-k*14}" rx="36" ry="12" fill="{Y}" stroke="#d9a400" stroke-width="4"/>' for k in range(4))
x,y=cells[7]; o+=qmark(x,y,.9,B)
o+=f'<path d="M880 355 H960" {st(9,B)}/><path d="M940 335 L962 355 L940 375" {st(9,B)}/>'
o+=f'<path d="M990 560 V200 M990 560 H1140" {st(6,B)}/>'+''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}"/>' for x,y,c in ((1030,500,Y),(1080,420,OR),(1120,260,R),(1040,330,OR),(1100,520,Y)))
panel('strategic-pre-mortem-categories',o)
print('ok')
