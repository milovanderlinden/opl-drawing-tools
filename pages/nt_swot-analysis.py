import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def up(x,y,s,c="#fff"): return f'<path d="M{x} {y-50*s:.0f} L{x+44*s:.0f} {y} H{x+18*s:.0f} V{y+46*s:.0f} H{x-18*s:.0f} V{y} H{x-44*s:.0f}Z" fill="{c}"/>'
def down(x,y,s,c="#fff"): return f'<g transform="rotate(180 {x} {y})">'+up(x,y,s,c)+'</g>'
def star(cx,cy,r,c="#fff"):
    pts=' '.join(f'{cx+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{cy-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def storm(x,y,s,c="#fff"): return f'<g fill="{c}"><circle cx="{x-24*s:.0f}" cy="{y-10*s:.0f}" r="{24*s:.0f}"/><circle cx="{x+8*s:.0f}" cy="{y-22*s:.0f}" r="{28*s:.0f}"/><circle cx="{x+34*s:.0f}" cy="{y-6*s:.0f}" r="{20*s:.0f}"/><rect x="{x-48*s:.0f}" y="{y-10*s:.0f}" width="{100*s:.0f}" height="{24*s:.0f}" rx="{12*s:.0f}"/></g><path d="M{x+2*s:.0f} {y+18*s:.0f} L{x-14*s:.0f} {y+44*s:.0f} H{x+4*s:.0f} L{x-8*s:.0f} {y+70*s:.0f} L{x+22*s:.0f} {y+36*s:.0f} H{x+4*s:.0f} L{x+14*s:.0f} {y+18*s:.0f}Z" fill="{Y}"/>'
import math
Q=[(G,'S'),(R,'W'),(BL,'O'),(B,'T')]
def icon(k,x,y,s):
    return [up,down,lambda x,y,s:star(x,y,52*s),storm][k](x,y,s)
def grid(x,y,cw,ch,gap,s,dots=None,lit=(0,1,2,3)):
    o=''
    for k,(c,_) in enumerate(Q):
        cx=x+(k%2)*(cw+gap); cy=y+(k//2)*(ch+gap)
        if k not in lit: c='#d5dde6'
        o+=f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="{14*s:.0f}" fill="{c}" filter="url(#sh)"/>'+icon(k,cx+cw/2,cy+ch/2,s)
    return o
# header
o=grid(560,200,230,230,24,1.3)
o+=f'<path d="M520 200 V684" {st(8,B)}/><path d="M560 724 H1044" {st(8,B)}/>'
header('swot-analysis-illustration',safe(o,1.0,800,470))
# stages
s1=f'<circle cx="200" cy="130" r="90" fill="#fff" stroke="{R}" stroke-width="12"/><circle cx="200" cy="130" r="52" fill="none" stroke="{R}" stroke-width="12"/><circle cx="200" cy="130" r="16" fill="{R}"/>'
s2=mag(180,120,60,B)+group(300,110,SKIN[1],.9)
s3=grid(120,20,104,104,12,.6)
s4=''.join(f'<rect x="{90+k*58}" y="{60+k*12}" width="40" height="{140-k*12}" rx="6" fill="{[G,R,BL,B][k]}"/>' for k in range(4))+''.join(f'<circle cx="{110+k*58}" cy="{40+k*12}" r="{12-k*2}" fill="{B}"/>' for k in range(4))
s5=grid(120,20,104,104,12,.6,lit=(0,2))+f'<path d="M110 72 C70 110 70 150 110 188" {st(8,B)}/><path d="M96 176 L112 192 L122 172" {st(8,B)}/>'
for n,b in (('objective',s1),('research',s2),('list',s3),('prioritise',s4),('strategy',s5)): stage('swot-analysis-'+n,b)
# panel: internal/external, helpful/harmful axes
o=grid(300,120,280,260,30,1.4)
o+=f'<path d="M250 120 V390" stroke="{B}" stroke-width="10" stroke-linecap="round"/><path d="M250 410 V680" stroke="#9aa7b5" stroke-width="10" stroke-linecap="round"/>'
o+=f'<rect x="196" y="230" width="36" height="50" rx="6" fill="{B}"/><path d="M190 236 L214 214 L238 236" fill="{B}"/>'  # house = internal
o+=f'<circle cx="214" cy="545" r="24" fill="none" stroke="#9aa7b5" stroke-width="6"/><path d="M190 545 H238 M214 521 C200 535 200 555 214 569 C228 555 228 535 214 521" fill="none" stroke="#9aa7b5" stroke-width="4"/>'  # globe = external
o+=f'<path d="M300 720 H580" stroke="{G}" stroke-width="10" stroke-linecap="round"/><path d="M610 720 H890" stroke="{R}" stroke-width="10" stroke-linecap="round"/>'
o+=thumb(440,760,True,1.0,G)+thumb(750,760,False,1.0,R)
panel('swot-analysis-axes',o,1200,820) if False else panel('swot-analysis-axes',f'<g transform="translate(60,-40) scale(.95)">'+o+'</g>')
# panel: TOWS strategies, four small grids each lighting one pair
o=''
for i,lit in enumerate(((0,2),(1,2),(0,3),(1,3))):
    gx=150+(i%2)*500; gy=60+(i//2)*370
    o+=grid(gx,gy,150,150,16,.75,lit=lit)
    a,b=lit
    ax=gx+(a%2)*166+75; ay=gy+75
    bx=gx+(b%2)*166+75; by=gy+166+75
    o+=f'<path d="M{ax} {ay+60} L{bx} {by-60}" stroke="#fff" stroke-width="18" stroke-linecap="round"/><path d="M{ax} {ay+60} L{bx} {by-60}" stroke="{B}" stroke-width="8" stroke-linecap="round"/>'
panel('swot-analysis-tows',o)
print('ok')
