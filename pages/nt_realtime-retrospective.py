import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RED="#d9483b"
def face(x,y,r,kind,c=B):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{r*.12:.0f}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.0f}" fill="{c}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.0f}" fill="{c}"/>'
    if kind=='happy': o+=f'<path d="M{x-r*.4:.0f} {y+r*.2:.0f} Q{x} {y+r*.65:.0f} {x+r*.4:.0f} {y+r*.2:.0f}" {st(r*.12,c)}/>'
    if kind=='sad': o+=f'<path d="M{x-r*.4:.0f} {y+r*.5:.0f} Q{x} {y+r*.1:.0f} {x+r*.4:.0f} {y+r*.5:.0f}" {st(r*.12,c)}/>'
    if kind=='wow': o+=f'<circle cx="{x}" cy="{y+r*.35:.0f}" r="{r*.18:.0f}" fill="none" stroke="{c}" stroke-width="{r*.1:.0f}"/>'
    return o
def wallmap(x,y,w,h,s=1,notes=True,seed=3):
    import random; random.seed(seed)
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff"/>'
    my=y+h/2
    o+=f'<path d="M{x+90*s:.0f} {my:.0f} H{x+w-30*s:.0f}" {st(8*s,PK)}/><path d="M{x+w-50*s:.0f} {my-16*s:.0f} L{x+w-28*s:.0f} {my:.0f} L{x+w-50*s:.0f} {my+16*s:.0f}" {st(8*s,PK)}/>'
    o+=face(x+45*s,y+h*.22,26*s,'happy',G)+face(x+45*s,my,26*s,'wow',OR)+face(x+45*s,y+h*.78,26*s,'sad',RED)
    if notes:
        n=int((w-160*s)/(70*s))
        for k in range(n):
            nx=x+110*s+k*70*s
            for zone,c in ((y+h*.12,LG),(my-22*s,Y),(y+h*.66,PK)):
                if random.random()<.6: o+=note(round(nx),round(zone+random.uniform(0,20)*s),round(48*s),round(44*s),c,random.choice([-5,-2,3,6]))
    return o
o=wallmap(430,250,740,480,1.5,True,11)
header('realtime-retrospective-illustration',safe(o,1.0,800,480))
stage('realtime-retrospective-setup',wallmap(40,30,320,200,.55,False))
stage('realtime-retrospective-explain',wallmap(130,30,250,200,.5,False)+person(70,120,1,SKIN[2])+f'<path d="M100 150 L140 120" {st(7,SKIN[2])}/>')
stage('realtime-retrospective-add',wallmap(30,30,260,200,.5,True,5)+person(330,120,1,R)+note(270,100,40,36,Y,-5)+ptimer(350,50,22,.6))
stage('realtime-retrospective-review',wallmap(30,30,250,200,.5,True,9)+mag(320,100,36,B)+f'<path d="M300 200 Q340 240 370 190" {st(6,G)}/><path d="M356 192 L372 188 L374 204" {st(6,G)}/>')
print('ok')
