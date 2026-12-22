import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
BR="#8a5a34"
def grape(x,y,s=1): return ''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{11*s:.0f}" fill="#9ccf5a" stroke="#6fa23a" stroke-width="{2*s:.0f}"/>' for dx,dy in ((-10,-8),(10,-8),(0,8)))+f'<path d="M{x} {y-18*s:.0f} V{y-30*s:.0f}" {st(3*s,BR)}/>'
def apple(x,y,s=1): return f'<path d="M{x} {y-30*s:.0f} Q{x-40*s:.0f} {y-48*s:.0f} {x-40*s:.0f} {y} Q{x-36*s:.0f} {y+40*s:.0f} {x} {y+34*s:.0f} Q{x+36*s:.0f} {y+40*s:.0f} {x+40*s:.0f} {y} Q{x+40*s:.0f} {y-48*s:.0f} {x} {y-30*s:.0f}Z" fill="#d9483b"/><path d="M{x} {y-30*s:.0f} V{y-48*s:.0f}" {st(5*s,BR)}/><path d="M{x+2*s:.0f} {y-44*s:.0f} Q{x+20*s:.0f} {y-60*s:.0f} {x+28*s:.0f} {y-44*s:.0f} Q{x+14*s:.0f} {y-36*s:.0f} {x+2*s:.0f} {y-44*s:.0f}Z" fill="{G}"/>'
def orange(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{40*s:.0f}" fill="#f7931e"/><circle cx="{x-12*s:.0f}" cy="{y-12*s:.0f}" r="{8*s:.0f}" fill="#fff" opacity=".35"/><path d="M{x} {y-40*s:.0f} l{6*s:.0f} {-8*s:.0f}" {st(4*s,G)}/>'
def banana(x,y,s=1): return f'<path d="M{x-60*s:.0f} {y-20*s:.0f} Q{x-50*s:.0f} {y+40*s:.0f} {x+10*s:.0f} {y+36*s:.0f} Q{x+56*s:.0f} {y+30*s:.0f} {x+66*s:.0f} {y-14*s:.0f} Q{x+40*s:.0f} {y+14*s:.0f} {x} {y+12*s:.0f} Q{x-36*s:.0f} {y+10*s:.0f} {x-46*s:.0f} {y-26*s:.0f}Z" fill="{Y}" stroke="#e0a800" stroke-width="{3*s:.0f}"/><path d="M{x-58*s:.0f} {y-22*s:.0f} l{-6*s:.0f} {-10*s:.0f}" {st(5*s,BR)}/>'
def coconut(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{56*s:.0f}" fill="{BR}"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{7*s:.0f}" fill="#4a2f1a"/>' for dx,dy in ((-14,-14),(14,-14),(0,6)))+''.join(f'<path d="M{x+dx*s:.0f} {y+dy*s:.0f} l{8*s:.0f} {-6*s:.0f}" {st(3*s,"#6b4426")}/>' for dx,dy in ((-36,20),(24,30),(30,-30),(-30,-36)))
def mystery(x,y,s=1): return f'<path d="M{x} {y-66*s:.0f} Q{x+70*s:.0f} {y-40*s:.0f} {x+60*s:.0f} {y+20*s:.0f} Q{x+40*s:.0f} {y+70*s:.0f} {x-10*s:.0f} {y+60*s:.0f} Q{x-70*s:.0f} {y+40*s:.0f} {x-60*s:.0f} {y-10*s:.0f} Q{x-50*s:.0f} {y-60*s:.0f} {x} {y-66*s:.0f}Z" fill="#c3a6e8"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{9*s:.0f}" fill="#9b6fc0"/>' for dx,dy in ((-30,-20),(20,-34),(30,20),(-20,30)))+qmark(x,y+6*s,.9*s,"#fff")
def dots(x,y,n,r=9,c=B,per=4):
    return ''.join(f'<circle cx="{x-(min(n,per)-1)*r*1.3+(k%per)*r*2.6:.0f}" cy="{y+(k//per)*r*2.6:.0f}" r="{r}" fill="{c}"/>' for k in range(n))
FR=[(grape,1),(apple,2),(orange,3),(banana,3),(coconut,8)]
# header: fruits on a line with growing gaps
o=f'<path d="M430 640 H1170" {st(8,B)}/>'
xs=[470,590,730,890,1100]
for (f,n),x in zip(FR,xs): o+=f(x,550 if f!=coconut else 530,1.55 if f!=grape else 2.0)+f'<path d="M{x} 625 V655" {st(6,B)}/>'+dots(x,700,n,8)
header('relative-sizing-illustration',safe(o,1.0,800,520))
# panel: fruit points
o=''
xs=[140,330,520,730,1000]
for (f,n),x in zip(FR,xs): o+=f(x,330,1.6 if f!=grape else 2.2)+dots(x,520,n,11)
o+=f'<rect x="90" y="470" width="100" height="160" rx="16" fill="none" stroke="{G}" stroke-width="6" stroke-dasharray="12 8"/>'
panel('relative-sizing-fruit',o)
# panel: estimation line with reference cards
o=f'<path d="M80 560 H1120" {st(8,B)}/>'
ticks=[(140,1),(240,2),(360,3),(520,5),(740,8),(1000,13)]
for x,n in ticks:
    o+=f'<path d="M{x} 540 V580" {st(6,B)}/>'+dots(x,620,n,7,B,4 if n<=8 else 5)
    stack={1:3,2:2,3:3,5:2,8:2,13:1}[n]
    o+=''.join(note(x-34,470-k*80,68,64,[LG,Y,BL][k%3],[-3,2,-2][k%3]) for k in range(stack))
o+=note(560,120,90,84,PK,6)+qmark(605,165,.7,B)+f'<path d="M560 210 Q480 280 520 390" {st(6,R)} stroke-dasharray="12 8"/><path d="M650 210 Q740 300 740 380" {st(6,R)} stroke-dasharray="12 8"/>'
panel('relative-sizing-estimation-line',o)
# panel: t-shirt sizes
def tee(x,y,s,c=BL): return f'<path d="M{x-30*s:.0f} {y-60*s:.0f} L{x-70*s:.0f} {y-40*s:.0f} L{x-60*s:.0f} {y-10*s:.0f} L{x-42*s:.0f} {y-16*s:.0f} V{y+60*s:.0f} H{x+42*s:.0f} V{y-16*s:.0f} L{x+60*s:.0f} {y-10*s:.0f} L{x+70*s:.0f} {y-40*s:.0f} L{x+30*s:.0f} {y-60*s:.0f} Q{x} {y-40*s:.0f} {x-30*s:.0f} {y-60*s:.0f}Z" fill="{c}"/>'
o=''
for k,(x,s) in enumerate(((180,.8),(450,1.1),(740,1.45),(1030,1.8))):
    o+=tee(x,260+(1.8-s)*40,s,[LG,Y,OR,PK][k])
    o+=''.join(note(x-75+(j%3)*52,470+(j//3)*54,46,44,Y,[-3,2,-2][j%3]) for j in range(k+2))
o+=f'<path d="M80 420 H1120" {st(5,"#c7d3df")}/>'+''.join(f'<path d="M{x} 140 V700" {st(5,"#c7d3df")}/>' for x in (315,595,885))
panel('relative-sizing-t-shirts',o)
# panel: unknowns
o=coconut(330,400,2.2)+mystery(870,400,2.3)+f'<path d="M500 400 H690" {st(8,B)}/><path d="M670 380 L692 400 L670 420" {st(8,B)}/>'+dots(330,620,8,12)+dots(870,620,13,12,R,5)
panel('relative-sizing-unknown',o)
print('ok')
