import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
RED="#e2463b"
def wrench(x,y,s,c=B):
    return f'<g transform="rotate(-45 {x} {y})"><rect x="{x-8*s:.0f}" y="{y-10*s:.0f}" width="{16*s:.0f}" height="{60*s:.0f}" rx="{6*s:.0f}" fill="{c}"/><path d="M{x-24*s:.0f} {y-30*s:.0f} A{26*s:.0f} {26*s:.0f} 0 1 0 {x+24*s:.0f} {y-30*s:.0f} L{x+12*s:.0f} {y-18*s:.0f} H{x-12*s:.0f}Z" fill="{c}"/></g>'
def node(x,y,r,k):
    c=[RED,G,BL][k]
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" filter="url(#sh)"/>'
    if k==0: o+=cross(x,y,r/24*.9,"#fff",r/5)
    if k==1: o+=check(x,y,r/24*.9,"#fff",r/5)
    if k==2: o+=wrench(x,y+4*r/60,r/60*1.0,"#fff")
    return o
def cycle(cx,cy,R0,r,s=1):
    o=''
    angs=[-90,30,150]
    for i in range(3):
        a1=math.radians(angs[i]+28); a2=math.radians(angs[(i+1)%3]-28)
        x1=cx+R0*math.cos(a1); y1=cy+R0*math.sin(a1); x2=cx+R0*math.cos(a2); y2=cy+R0*math.sin(a2)
        o+=f'<path d="M{x1:.0f} {y1:.0f} A{R0} {R0} 0 0 1 {x2:.0f} {y2:.0f}" {st(12*s,B)}/>'
        tx=-math.sin(a2); ty=math.cos(a2); L=26*s
        o+=f'<path d="M{x2-tx*L+math.cos(a2)*L*.7:.0f} {y2-ty*L+math.sin(a2)*L*.7:.0f} L{x2:.0f} {y2:.0f} L{x2-tx*L-math.cos(a2)*L*.7:.0f} {y2-ty*L-math.sin(a2)*L*.7:.0f}" {st(12*s,B)}/>'
    for i,a in enumerate(angs):
        o+=node(cx+R0*math.cos(math.radians(a)),cy+R0*math.sin(math.radians(a)),r,i)
    return o
o=cycle(800,480,230,90)+screen(720,420,160,120)+code(800,480,.65,B)
header('test-driven-development-illustration',safe(o,1.0,800,480))
panel('test-driven-development-cycle',cycle(600,420,260,100)+screen(510,350,180,140)+code(600,420,.75,B))
def stg(n,b): stage('test-driven-development-'+n,b)
stg('red',screen(70,50,170,140)+''.join(f'<rect x="95" y="{80+k*26}" width="{[100,70,90][k]}" height="10" rx="5" fill="#9aa7b5"/>' for k in range(3))+node(300,120,52,0))
stg('green',screen(70,50,170,140)+''.join(f'<rect x="95" y="{80+k*26}" width="{[100,70,90][k]}" height="10" rx="5" fill="{[G,BL,G][k]}"/>' for k in range(3))+node(300,120,52,1))
stg('refactor',screen(70,50,170,140)+''.join(f'<rect x="95" y="{80+k*30}" width="{[110,110,110][k]}" height="10" rx="5" fill="{BL}"/>' for k in range(3))+node(300,120,52,2))
stg('repeat',cycle(200,135,80,30,.55))
print('ok')
