import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
COLS=["#c9dc3c","#8bc94a","#25c3cf","#2e8fe0","#3f4fae","#6a35b0","#d0105f","#e84a2a","#f2b91a","#f4e04a"]
def ic(k,x,y,s=1):
    w=max(3,5*s); c="#fff"
    if k==0: return ''.join(f'<path d="M{x} {y} L{x+dx*24*s:.0f} {y+dy*24*s:.0f}" {st(w,c)}/>' for dx,dy in ((1,-1),(-1,-1),(1,1),(-1,1)))+''.join(f'<path d="M{x+dx*24*s:.0f} {y+dy*24*s:.0f} m{-dx*12*s:.0f} 0 h{dx*12*s:.0f} v{-dy*12*s:.0f}" {st(w,c)}/>' for dx,dy in ((1,-1),(-1,-1),(1,1),(-1,1)))
    if k==1: return f'<path d="M{x+6*s:.0f} {y-28*s:.0f} L{x-14*s:.0f} {y+4*s:.0f} H{x+2*s:.0f} L{x-6*s:.0f} {y+28*s:.0f} L{x+16*s:.0f} {y-6*s:.0f} H{x}Z" fill="{c}"/>'
    if k==2: return gear(x,y,20*s,c,8,COLS[2])
    if k==3: return f'<path d="M{x-28*s:.0f} {y} Q{x} {y-26*s:.0f} {x+28*s:.0f} {y} Q{x} {y+26*s:.0f} {x-28*s:.0f} {y}Z" fill="{c}"/><circle cx="{x}" cy="{y}" r="{9*s:.0f}" fill="{COLS[3]}"/>'
    if k==4: return lock(x,y-4*s,.5*s,c) if False else f'<rect x="{x-18*s:.0f}" y="{y-4*s:.0f}" width="{36*s:.0f}" height="{28*s:.0f}" rx="{4*s:.0f}" fill="{c}"/><path d="M{x-11*s:.0f} {y-4*s:.0f} V{y-14*s:.0f} A{11*s:.0f} {11*s:.0f} 0 0 1 {x+11*s:.0f} {y-14*s:.0f} V{y-4*s:.0f}" {st(w,c)}/>'
    if k==5: return f'<path d="M{x} {y-28*s:.0f} L{x+22*s:.0f} {y-18*s:.0f} V{y+2*s:.0f} Q{x+20*s:.0f} {y+22*s:.0f} {x} {y+30*s:.0f} Q{x-20*s:.0f} {y+22*s:.0f} {x-22*s:.0f} {y+2*s:.0f} V{y-18*s:.0f}Z" fill="{c}"/>'+check(x,y,.7*s,COLS[5],max(3,4*s))
    if k==6: return f'<path d="M{x-20*s:.0f} {y+4*s:.0f} A{20*s:.0f} {20*s:.0f} 0 0 1 {x+20*s:.0f} {y+4*s:.0f}" {st(w,c)}/><rect x="{x-26*s:.0f}" y="{y:.0f}" width="{11*s:.0f}" height="{18*s:.0f}" rx="{4*s:.0f}" fill="{c}"/><rect x="{x+15*s:.0f}" y="{y:.0f}" width="{11*s:.0f}" height="{18*s:.0f}" rx="{4*s:.0f}" fill="{c}"/><circle cx="{x}" cy="{y+8*s:.0f}" r="{7*s:.0f}" fill="{c}"/>'
    if k==7: return f'<path d="M{x-8*s:.0f} {y-26*s:.0f} V{y-6*s:.0f} L{x-22*s:.0f} {y+22*s:.0f} H{x+22*s:.0f} L{x+8*s:.0f} {y-6*s:.0f} V{y-26*s:.0f}" {st(w,c)}/><path d="M{x-16*s:.0f} {y+12*s:.0f} H{x+16*s:.0f}" {st(w*1.6,c)}/>'
    if k==8: return f'<path d="M{x-20*s:.0f} {y+6*s:.0f} A{20*s:.0f} {20*s:.0f} 0 1 1 {x+6*s:.0f} {y+20*s:.0f}" {st(w,c)}/><path d="M{x-28*s:.0f} {y-2*s:.0f} L{x-20*s:.0f} {y+10*s:.0f} L{x-10*s:.0f} {y-2*s:.0f}" {st(w,c)}/>'
    if k==9: return f'<circle cx="{x-4*s:.0f}" cy="{y-4*s:.0f}" r="{14*s:.0f}" fill="none" stroke="{c}" stroke-width="{w:.0f}"/><path d="M{x+6*s:.0f} {y+6*s:.0f} L{x+22*s:.0f} {y+22*s:.0f}" {st(w*1.4,c)}/>'
def wheel(cx,cy,R,s=1,notes=()):
    o=''
    for k in range(10):
        a0=math.radians(-90-18+k*36+2); a1=math.radians(-90+18+k*36-2)
        o+=f'<path d="M{cx} {cy} L{cx+R*math.cos(a0):.1f} {cy+R*math.sin(a0):.1f} A{R} {R} 0 0 1 {cx+R*math.cos(a1):.1f} {cy+R*math.sin(a1):.1f}Z" fill="{COLS[k]}"/>'
        am=math.radians(-90+k*36)
        o+=ic(k,round(cx+R*.72*math.cos(am)),round(cy+R*.72*math.sin(am)),s)
    for k,f,c in notes:
        am=math.radians(-90+k*36); x=cx+R*f*math.cos(am); y=cy+R*f*math.sin(am); w=R*.16
        o+=note(round(x-w/2),round(y-w/2),round(w),round(w),c,(k*7)%10-5)
    return o
header('non-functional-requirements-map-illustration',safe(wheel(800,500,320,1.3,[(1,.42,Y),(4,.45,PK),(6,.4,Y),(8,.44,LG),(9,.4,PK)]),1.0,800,500))
# panel: each sticky goes one of three ways
o=wheel(250,400,210,.85,[(1,.42,Y),(4,.45,PK),(7,.42,LG)])
o+=''.join(f'<path d="M500 400 Q560 {400+(k-1)*60} 620 {170+k*230}" {st(6,"#c7d3df")}/><path d="M604 {160+k*230} L622 {170+k*230} L606 {184+k*230}" {st(6,"#c7d3df")}/>' for k in range(3))
# backlog: a column of cards
o+=f'<g filter="url(#sh)"><rect x="660" y="80" width="460" height="180" rx="14" fill="#fff"/></g>'+''.join(f'<rect x="{690+k*140}" y="110" width="120" height="120" rx="8" fill="{(Y,"#e6eef6","#e6eef6")[k]}"/>' for k in range(3))+''.join(f'<rect x="{705+k*140}" y="{140+j*26}" width="{80-j*20}" height="12" rx="6" fill="#9aa7b5"/>' for k in range(3) for j in range(3))
# definition of done: checklist
o+=f'<g filter="url(#sh)"><rect x="660" y="310" width="460" height="180" rx="14" fill="#fff"/></g>'+''.join(ok(705,345+j*55,18)+f'<rect x="740" y="{339+j*55}" width="{300-j*60}" height="12" rx="6" fill="#9aa7b5"/>' for j in range(3))+f'<rect x="1000" y="380" width="80" height="80" rx="6" fill="{PK}"/>'
# acceptance criteria: a card with criteria
o+=f'<g filter="url(#sh)"><rect x="660" y="540" width="460" height="180" rx="14" fill="#fff"/></g><rect x="660" y="540" width="16" height="180" rx="8" fill="{B}"/>'+f'<rect x="700" y="570" width="220" height="16" rx="8" fill="{D}"/>'+''.join(f'<rect x="700" y="{610+j*30}" width="12" height="12" rx="3" fill="{G}"/><rect x="724" y="{610+j*30}" width="{220-j*40}" height="12" rx="6" fill="#9aa7b5"/>' for j in range(3))+f'<rect x="1000" y="600" width="80" height="80" rx="6" fill="{LG}"/>'
panel('non-functional-requirements-map-outcomes',o)
stage('non-functional-requirements-map-headings', wheel(200,130,105,.42))
stage('non-functional-requirements-map-capture', group(130,100,SKIN[0],1.0)+''.join(note(220+k*55,70+(k%2)*40,48,48,(Y,PK,LG)[k],(-4,3,-2)[k]) for k in range(3)))
stage('non-functional-requirements-map-playback', wheel(150,130,95,.38,[(1,.45,Y),(4,.45,PK)])+person(320,95,.9,SKIN[2])+speech(330,45,.6))
stage('non-functional-requirements-map-sort', note(80,95,70,70,Y,-4)+''.join(f'<path d="M160 130 L{240} {70+k*60}" {st(5,"#c7d3df")}/><rect x="250" y="{52+k*60}" width="90" height="36" rx="8" fill="{("#e6eef6",G,B)[k]}"/>' for k in range(3)))
print('ok')

# The map itself: the wheel of ten coloured wedges, clockwise from the top, with the name of each on a white label
# (allowed_text), in vector (2026-12-28).
NAMES=["Scalability","Performance","Maintainability","Observability","Security","Reliability","Supportability","Testability","Reusability","Auditability"]
cx,cy,Rw=550,525,480
o=''
for k,(n,c) in enumerate(zip(NAMES,COLS)):
    a0,a1=math.radians(-90-18+36*k),math.radians(-90+18+36*k)
    o+=f'<path d="M{cx} {cy} L{cx+Rw*math.cos(a0):.1f} {cy+Rw*math.sin(a0):.1f} L{cx+Rw*math.cos(a1):.1f} {cy+Rw*math.sin(a1):.1f}Z" fill="{c}" stroke="#fff" stroke-width="16" stroke-linejoin="round"/>'
for k,n in enumerate(NAMES):
    a=math.radians(-90+36*k); lx,ly=cx+Rw*.76*math.cos(a),cy+Rw*.76*math.sin(a)
    w=text_width(n,22)+32
    o+=card(lx-w/2,ly-24,w,48,rx=8)+allowed_text(lx,ly+8,n,22,B)
panel('non-functional-requirements-map',o,1100,1050)
