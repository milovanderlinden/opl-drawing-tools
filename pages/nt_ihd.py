import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.cos(math.radians(-90+k*36)):.0f},{y+(r if k%2==0 else r*.45)*math.sin(math.radians(-90+k*36)):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="#d9a400" stroke-width="{max(2,r/10):.0f}" stroke-linejoin="round"/>'
def thought(x,y,s=1,c="#fff",edge=B):
    o=''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{r*s:.0f}" fill="{c}" stroke="{edge}" stroke-width="{6*s:.1f}"/>' for dx,dy,r in ((-70,0,60),(0,-30,75),(75,0,62),(0,30,64)))
    o+=''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{r*s:.0f}" fill="{c}"/>' for dx,dy,r in ((-70,0,54),(0,-30,69),(75,0,56),(0,30,58),(0,0,70)))
    o+=f'<circle cx="{x-90*s:.0f}" cy="{y+105*s:.0f}" r="{16*s:.0f}" fill="{c}" stroke="{edge}" stroke-width="{5*s:.1f}"/><circle cx="{x-120*s:.0f}" cy="{y+140*s:.0f}" r="{9*s:.0f}" fill="{c}" stroke="{edge}" stroke-width="{4*s:.1f}"/>'
    return o
def stairs(x,y,s=1,c=B): return f'<path d="M{x-50*s:.0f} {y+40*s:.0f} H{x-20*s:.0f} V{y+10*s:.0f} H{x+10*s:.0f} V{y-20*s:.0f} H{x+40*s:.0f} V{y-50*s:.0f}" {st(10*s,c)}/>'+flag(x+40*s,y-80*s,.4*s,G)
def note(x,y,w,h,c=LG,r=0): return f'<g transform="rotate({r} {x+w/2:.0f} {y+h/2:.0f})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/></g></g>'
# header
o=person(600,460,2.6,SKIN[2])+thought(900,370,1.3)+star(900,360,70)+''.join(star(900+dx,360+dy,16) for dx,dy in ((-110,-40),(110,-50),(-90,70),(100,60)))
o+=person(1040,560,1.4,SKIN[0])+person(470,600,1.3,SKIN[1])
header('i-have-a-dream-illustration',o)
# notes panel
o=note(110,180,440,380,LG,-2)+star(330,370,120)
o+=note(650,180,440,380,LG,2)+stairs(860,440,2.0)
panel('i-have-a-dream-notes',o)
# stages
stage('i-have-a-dream-explain', person(150,70,1.1,SKIN[1])+speech(270,80,.7,"#fff",G))
stage('i-have-a-dream-write', note(110,60,130,130,LG,-3)+star(175,125,40)+marker(270,150,1.0))
stage('i-have-a-dream-share', group(170,90,B,1.2)+star(300,90,34))
print('ok')
