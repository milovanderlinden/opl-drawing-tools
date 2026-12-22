import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math,random
def star5(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.1f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
GM="#8fd16a"; RM="#e2463b"; YM="#ffe066"
def target(x,y,r,dots=True,seed=1):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RM}"/><circle cx="{x}" cy="{y}" r="{r*.8:.0f}" fill="{YM}"/><circle cx="{x}" cy="{y}" r="{r*.6:.0f}" fill="{GM}"/>'
    if dots:
        random.seed(seed)
        for k in range(9):
            a=random.uniform(0,6.28); d=random.choice([.15,.3,.42,.45,.5,.7,.25,.35,.9])*r
            o+=f'<circle cx="{x+d*math.cos(a):.0f}" cy="{y+d*math.sin(a):.0f}" r="{r*.09:.0f}" fill="{B}"/>'
    return o
def survey(x,y,w,h,s,seed=2):
    random.seed(seed)
    o=f'<path d="M{x} {y} H{x+w}" {st(4*s,B)}/><path d="M{x+10*s:.0f} {y-10*s:.0f} L{x} {y} L{x+10*s:.0f} {y+10*s:.0f} M{x+w-10*s:.0f} {y-10*s:.0f} L{x+w} {y} L{x+w-10*s:.0f} {y+10*s:.0f}" {st(4*s,B)}/>'
    o+=f'<path d="M{x+w/2:.0f} {y+20*s:.0f} V{y+h:.0f}" stroke="#c7d3df" stroke-width="{4*s:.0f}"/>'
    for row in range(2):
        ry=y+h*(.3+row*.45)
        o+=f'<rect x="{x+w*.15:.0f}" y="{ry-h*.12:.0f}" width="{w*.7:.0f}" height="{8*s:.0f}" rx="{4*s:.0f}" fill="#9aa7b5"/>'
        for k in range(6):
            o+=star5(x+random.uniform(.08,.95)*w,ry+random.uniform(0,.12)*h,10*s,random.choice([G,R,PK,BL,"#9b59b6"]))
    return o
def beacon(x,y,w,h,s=1):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    o+=f'<path d="M{x+w*.48:.0f} {y+14*s:.0f} V{y+h-14*s:.0f}" stroke="#c7d3df" stroke-width="{3*s:.0f}"/>'
    r=min(w*.2,h*.4)
    o+=target(x+w*.24,y+h/2,r)
    o+=survey(x+w*.54,y+h*.1,w*.42,h*.48,s)
    o+=f'<rect x="{x+w*.54:.0f}" y="{y+h*.62:.0f}" width="{w*.42:.0f}" height="{h*.06:.0f}" fill="{B}"/>'
    for k in range(5): o+=note(x+w*.56+k*w*.08,y+h*.74+(k%2)*h*.05,w*.06,w*.06,(Y,PK,Y,LG,Y)[k],(-3,2,-2,3,0)[k],0)
    return o
o=beacon(440,230,720,420,1.1)+group(620,700,SKIN[1],1.2)+group(980,700,SKIN[3],1.2)
header('team-success-beacon-illustration',safe(o,1.0,800,480))
panel('team-success-beacon-canvas',beacon(80,100,1040,600,1.5))
stage('team-success-beacon-prepare',person(110,120,1.0,P)+f'<rect x="170" y="40" width="190" height="170" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+target(225,125,40,False)+f'<rect x="285" y="80" width="55" height="8" rx="4" fill="#9aa7b5"/><rect x="285" y="120" width="55" height="8" rx="4" fill="#9aa7b5"/><rect x="285" y="160" width="55" height="8" rx="4" fill="#9aa7b5"/>')
stage('team-success-beacon-silent',ptimer(110,120,60,.35)+target(270,90,52,True,3)+star5(250,200,14,G)+star5(300,190,14,R))
stage('team-success-beacon-discuss',group(200,110,SKIN[1],1.4)+speech(110,60,.8,"#fff",B)+speech(290,60,.8,"#fff",B))
stage('team-success-beacon-actions',f'<rect x="100" y="30" width="200" height="200" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+''.join(check(130,72+k*50,.7,G,6)+f'<rect x="160" y="{66+k*50}" width="{[110,90,100][k]}" height="10" rx="5" fill="#9aa7b5"/>' for k in range(3)))
print('ok')
