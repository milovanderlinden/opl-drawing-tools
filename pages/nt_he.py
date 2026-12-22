import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def wire(x,y,w,h,s=1):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="{36*s:.0f}" rx="{14*s:.0f}" fill="{B}"/><rect x="{x}" y="{y+22*s:.0f}" width="{w}" height="{14*s:.0f}" fill="{B}"/>'
    o+=''.join(f'<circle cx="{x+(22+k*22)*s:.0f}" cy="{y+18*s:.0f}" r="{6*s:.0f}" fill="#fff"/>' for k in range(3))
    o+=f'<rect x="{x+24*s:.0f}" y="{y+60*s:.0f}" width="{w*.42:.0f}" height="{h*.42:.0f}" rx="{8*s:.0f}" fill="{BL}"/>'
    o+=''.join(f'<rect x="{x+w*.52:.0f}" y="{y+(64+k*30)*s:.0f}" width="{w*[.38,.3,.34,.24][k]:.0f}" height="{12*s:.0f}" rx="6" fill="{GR}"/>' for k in range(4))
    o+=f'<rect x="{x+24*s:.0f}" y="{y+h-70*s:.0f}" width="{140*s:.0f}" height="{44*s:.0f}" rx="{10*s:.0f}" fill="{OR2}"/>'
    return o
# header: wireframe with magnifier and findings
o=wire(470,260,560,440,1.3)
o+=f'<circle cx="930" cy="560" r="120" fill="#fff" fill-opacity=".35" stroke="{B}" stroke-width="22"/><path d="M1015 645 L1110 740" {st(34,B)}/>'
o+=ok(1040,300,42)+excl(470,640,42,P)
header('heuristic-evaluation-illustration',o)
# ten heuristics grid
def ic(k,x,y):
    if k==0: return f'<rect x="{x-26}" y="{y-60}" width="52" height="120" rx="14" fill="{D}"/>'+''.join(f'<circle cx="{x}" cy="{y-36+j*36}" r="14" fill="{c}"/>' for j,c in enumerate(("#8a3a2a","#8a7a2a",G)))
    if k==1: return f'<circle cx="{x}" cy="{y}" r="52" fill="{BL}"/><path d="M{x-40} {y-20} Q{x-10} {y-10} {x-20} {y+20} Q{x} {y+40} {x+10} {y+48} M{x+10} {y-48} Q{x+20} {y-20} {x+44} {y-10}" {st(9,G)}/>'
    if k==2: return f'<path d="M{x+44} {y+30} Q{x+44} {y-30} {x} {y-30} H{x-30}" {st(14,B)}/><path d="M{x-24} {y-58} L{x-56} {y-30} L{x-24} {y-2}Z" fill="{B}"/>'
    if k==3: return ''.join(f'<rect x="{x-50+(j%2)*58}" y="{y-50+(j//2)*58}" width="42" height="42" rx="8" fill="{B if j!=3 else B}"/>' for j in range(4))
    if k==4: return shield(x,y,1.3,G)
    if k==5: return f'<path d="M{x} {y+60} V{y-50}" {st(10,D)}/><path d="M{x} {y-50} H{x+52} L{x+68} {y-34} L{x+52} {y-18} H{x}Z" fill="{G}"/><path d="M{x} {y-6} H{x-52} L{x-68} {y+10} L{x-52} {y+26} H{x}Z" fill="{OR2}"/>'
    if k==6: return f'<circle cx="{x-46}" cy="{y}" r="18" fill="{B}"/><circle cx="{x+46}" cy="{y}" r="18" fill="{B}"/>'+bolt2(x,y,.5,Y,"#d9a400")
    if k==7: return f'<rect x="{x-56}" y="{y-40}" width="112" height="80" rx="8" fill="none" stroke="{D}" stroke-width="6"/><circle cx="{x-6}" cy="{y}" r="22" fill="{OR2}"/>'
    if k==8: return f'<circle cx="{x}" cy="{y}" r="52" fill="{OR2}"/><circle cx="{x}" cy="{y}" r="26" fill="#fff"/>'+''.join(f'<path d="M{x+26*math.cos(math.radians(a)):.0f} {y+26*math.sin(math.radians(a)):.0f} L{x+52*math.cos(math.radians(a)):.0f} {y+52*math.sin(math.radians(a)):.0f}" {st(14,"#fff")}/>' for a in (45,135,225,315))
    if k==9: return f'<g filter="url(#sh)"><rect x="{x-46}" y="{y-58}" width="92" height="116" rx="8" fill="{B}"/></g><rect x="{x-46}" y="{y+40}" width="92" height="18" rx="4" fill="#fff" opacity=".5"/>'+qmark(x,y-8,.7,"#fff")
o=''
for k in range(10):
    x=60+(k%5)*220; y=120+(k//5)*300
    o+=card(x,y,200,260)+ic(k,x+100,y+130)
panel('heuristic-evaluation-heuristics',o)
# stages
stage('heuristic-evaluation-prepare', acc(140,130,.9)+group(290,100,B,.9))
stage('heuristic-evaluation-explore', wire(90,60,170,140,.5)+person(310,80,.9,SKIN[1]))
stage('heuristic-evaluation-evaluate', wire(90,60,170,140,.5)+mag(270,120,40,B))
stage('heuristic-evaluation-debrief', group(200,80,B,1.1)+excl(110,80,24,P)+ok(290,80,24))
print('ok')
