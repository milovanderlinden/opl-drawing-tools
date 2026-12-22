import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; PIPE="#8fa1b3"
CC=(Y,PK,LG,"#9ec5ff",Y,PK)
def pipe(x1,x2,y,h):
    return f'<rect x="{x1}" y="{y-h/2}" width="{x2-x1}" height="{h}" fill="#dfe6ee" stroke="{PIPE}" stroke-width="10"/>'+''.join(f'<rect x="{x-14}" y="{y-h/2-14}" width="28" height="{h+28}" rx="6" fill="{PIPE}"/>' for x in (x1,x2))
def valve(x,y,r,c=R):
    sp=''.join(f'<path d="M{x} {y} L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}" {st(r*.14,c)}/>' for a in [k*math.pi/3 for k in range(6)])
    return f'<path d="M{x} {y} V{y+r*1.5}" {st(r*.22,D)}/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{r*.18}"/>'+sp+f'<circle cx="{x}" cy="{y}" r="{r*.2}" fill="{D}"/>'
import math
def sn(x,y,c,s=1,r=0): return f'<rect x="{x-24*s:.0f}" y="{y-24*s:.0f}" width="{48*s:.0f}" height="{48*s:.0f}" rx="{5*s:.0f}" fill="{c}" stroke="#00000022" stroke-width="2" transform="rotate({r} {x} {y})"/>'
# header: a pipe with a valve; cards flow through evenly and come out to a check
o=pipe(500,1060,560,130)+valve(780,370,90)
o+=f'<rect x="750" y="480" width="60" height="30" fill="{D}"/>'
for i,x in enumerate((570,690,870,990)): o+=sn(x,560,CC[i],1.5)
o+=ok(1135,560,44)
header('limit-work-in-progress-illustration',safe(o,1.05,840,465))
# panel: overloaded vs limited
o=f'<path d="M600 90 V710" {st(4,"#d5dde6")}/>'
o+=person(300,560,2.0,"#ec6624")
import random; random.seed(4)
for k in range(9):
    o+=sn(150+ (k%5)*75+random.randint(-10,10), 330+(k//5)*80+random.randint(-15,15), CC[k%6], 1.2, random.randint(-25,25))
o+=excl(470,200,36,P)
# right: a column with 3 slots, 3 cards in, more waiting above a bar
o+=f'<rect x="800" y="300" width="200" height="380" rx="16" fill="#eef2f6" stroke="{PIPE}" stroke-width="6"/>'
for j in range(3): o+=sn(900,370+j*115,CC[j],1.6)
o+=f'<path d="M770 270 H1030" {st(12,D)}/>'
for k,x in enumerate((840,900,960)): o+=sn(x,200,CC[k+3],1.1)
o+=person(1090,560,1.4,"#1f6fd1")+ok(1100,410,28)
panel('limit-work-in-progress-overload',o)
# stages
def col(x,y,n,fill):
    s=f'<rect x="{x-50}" y="{y-90}" width="100" height="180" rx="10" fill="#eef2f6" stroke="{PIPE}" stroke-width="4"/>'
    for j in range(n):
        s+=sn(x,y-55+j*55,CC[j],.85) if j<fill else f'<rect x="{x-20}" y="{y-75+j*55}" width="40" height="40" rx="5" fill="none" stroke="{PIPE}" stroke-width="3" stroke-dasharray="6 5"/>'
    return s
stage('limit-work-in-progress-set', group(120,150,B,.8)+col(280,130,3,1))
stage('limit-work-in-progress-keep', col(200,140,3,3)+f'<path d="M140 40 H260" {st(8,D)}/>'+sn(320,40,PK,.8)+bad(320,100,20))
stage('limit-work-in-progress-review', f'<path d="M150 70 A70 70 0 1 1 90 160" {st(10,B)}/><path d="M78 140 L90 172 L118 152" {st(10,B)}/>'+col(300,130,3,2))
print('ok')
