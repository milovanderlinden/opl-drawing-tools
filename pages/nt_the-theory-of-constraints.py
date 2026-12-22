import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
def pipe(x0,x1,y,big,small,neck,s=1,balls=True,seed=3,c=B):
    # tube narrowing at neck
    n0=x0+(x1-x0)*neck; w=(x1-x0)
    top=f'M{x0} {y-big} C{n0-w*.15:.0f} {y-big} {n0-w*.1:.0f} {y-small} {n0:.0f} {y-small} H{x1}'
    bot=f'M{x0} {y+big} C{n0-w*.15:.0f} {y+big} {n0-w*.1:.0f} {y+small} {n0:.0f} {y+small} H{x1}'
    o=f'<path d="{top}" {st(9*s,c)}/><path d="{bot}" {st(9*s,c)}/>'
    if balls:
        random.seed(seed)
        r=small*.75
        for k in range(16):
            bx=x0+random.uniform(.1,.95)*(n0-x0-r*2); by=y+random.uniform(-.7,.7)*big*(1-(bx-x0)/(n0-x0)*.55)
            o+=f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{r:.0f}" fill="{random.choice([Y,OR,R,P])}"/>'
        o+=f'<circle cx="{n0+30*s:.0f}" cy="{y}" r="{r:.0f}" fill="{P}"/><circle cx="{x1+30*s:.0f}" cy="{y}" r="{r:.0f}" fill="{G}"/>'
    return o
def chain(x,y,n,s,weak):
    o=''
    for k in range(n):
        cx=x+k*70*s
        if k%2==0: o+=f'<ellipse cx="{cx:.0f}" cy="{y}" rx="{44*s:.0f}" ry="{22*s:.0f}" fill="none" stroke="{P if k==weak else "#5b6b7b"}" stroke-width="{(5 if k==weak else 11)*s:.0f}"/>'
        else: o+=f'<path d="M{cx-34*s:.0f} {y} H{cx+34*s:.0f}" {st(11*s,"#5b6b7b")}/>'
    return o
o=pipe(470,1100,420,140,36,.55,1.0)+chain(560,680,7,1.0,4)
header('the-theory-of-constraints-illustration',safe(o,1.0,790,470))
# panel: process stages with WIP pile before narrow stage
pz=''
xs=[150,390,630,870,1060]
widths=[1,1,.35,1,1]
for i,(x,wf) in enumerate(zip(xs[:4],widths)):
    h=300*wf
    pz+=f'<rect x="{x}" y="{400-h/2:.0f}" width="140" height="{h:.0f}" rx="14" fill="{P if wf<1 else BL}" stroke="{B}" stroke-width="6"/>'
    if i in (0,2): pz+=arrow(x+150,400,x+230,400,B,8)
for k in range(12): pz+=note(530+(k%3)*30-10,180+(k//3)*36+ (k%2)*4,70,60,[Y,PK,OR][k%3],(-4,3,-2)[k%3],0) if False else ''
for k in range(8): pz+=note(552+(k%2)*6, 180+k*48, 60,50,[Y,PK,OR][k%3],(-5,4,-3)[k%3],0)
pz+=mag(720,200,40,R)
pz+=f'<circle cx="1080" cy="400" r="50" fill="{G}"/>'+check(1080,400,1.4,"#fff",10)
panel('the-theory-of-constraints-bottleneck',f'<g transform="translate(40 0)">{pz}</g>')
def stg(n,b): stage('the-theory-of-constraints-'+n,b)
mini=lambda: pipe(60,320,130,70,20,.55,.5,True,3)
stg('identify',pipe(40,300,130,70,20,.55,.5,True,3)+mag(330,70,26,R))
stg('exploit',pipe(40,300,130,70,20,.55,.5,True,5)+f'<path d="M190 40 L210 80 L250 86 L220 112 L228 152" {st(0,"#fff")}/>'+bolt2(330,90,.7) if False else pipe(40,300,130,70,20,.55,.5,True,5)+f'<path d="M335 60 L310 110 H332 L318 160 L356 98 H334 L350 60Z" fill="{Y}" stroke="{B}" stroke-width="4"/>')
stg('subordinate',''.join(f'<rect x="{40+k*90}" y="{105 if k!=2 else 115}" width="70" height="{50 if k!=2 else 30}" rx="8" fill="{P if k==2 else BL}" stroke="{B}" stroke-width="4"/>' for k in range(4))+f'<path d="M110 90 Q160 40 210 100" {st(6,G)}/><path d="M196 86 L212 102 L218 80" {st(6,G)}/>')
stg('elevate',pipe(40,300,130,70,48,.55,.5,False,3)+''.join(f'<circle cx="{90+k*40}" cy="{130+(k%2)*20-10}" r="15" fill="{[Y,OR,R,P][k%4]}"/>' for k in range(6))+f'<path d="M200 50 V20 M190 34 L200 20 L210 34 M200 210 V240 M190 226 L200 240 L210 226" {st(6,G)}/>')
stg('repeat',f'<path d="M260 60 A80 80 0 1 1 140 60" {st(10,G)}/><path d="M246 36 L266 62 L236 72" {st(10,G)}/>'+mag(200,140,30,R))
print('ok')
