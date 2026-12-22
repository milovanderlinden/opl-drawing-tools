import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def heart(x,y,s=1,c=PK): return f'<path d="M{x} {y+14*s:.0f} C{x-26*s:.0f} {y-4*s:.0f} {x-16*s:.0f} {y-24*s:.0f} {x} {y-10*s:.0f} C{x+16*s:.0f} {y-24*s:.0f} {x+26*s:.0f} {y-4*s:.0f} {x} {y+14*s:.0f}Z" fill="{c}"/>'
def star(x,y,r,c=Y):
    import math
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def pnote(x,y,c,r=0,s=1,sk=SKIN[0]):
    w=96*s
    return f'<g transform="rotate({r} {x} {y})"><g filter="url(#sh)"><rect x="{x-w/2:.0f}" y="{y-w/2:.0f}" width="{w:.0f}" height="{w:.0f}" rx="6" fill="{c}"/></g>'+person(x,y-10*s,.55*s,sk)+'</g>'
def icon(k,x,y,s=1):
    return [heart(x,y,1.1*s), star(x,y,18*s), f'<circle cx="{x}" cy="{y}" r="{14*s:.0f}" fill="{G}"/><path d="M{x-14*s:.0f} {y} H{x+14*s:.0f} M{x} {y-14*s:.0f} V{y+14*s:.0f}" {st(3*s,"#fff")}/>', f'<path d="M{x-14*s:.0f} {y+10*s:.0f} L{x} {y-14*s:.0f} L{x+14*s:.0f} {y+10*s:.0f}Z" fill="{B}"/>', f'<circle cx="{x}" cy="{y}" r="{13*s:.0f}" fill="{OR}"/>'][k%5]
def net(nodes,edges,s=1,lw=5):
    o=''
    for k,(a,b) in enumerate(edges):
        (x1,y1),(x2,y2)=nodes[a][:2],nodes[b][:2]; mx,my=(x1+x2)/2+(y2-y1)*.15,(y1+y2)/2-(x2-x1)*.15
        o+=f'<path d="M{x1} {y1} Q{mx:.0f} {my:.0f} {x2} {y2}" {st(lw*s,D)}/>'
        o+=f'<circle cx="{(x1+2*mx+x2)/4:.0f}" cy="{(y1+2*my+y2)/4:.0f}" r="{22*s:.0f}" fill="#fff"/>'+icon(k,round((x1+2*mx+x2)/4),round((y1+2*my+y2)/4),s)
    for i,(x,y,c,r) in enumerate(nodes): o+=pnote(x,y,c,r,s,SKIN[i%len(SKIN)])
    return o
CS=(Y,PK,LG,"#9ad3f0",OR)
nodes=[(500,330,Y,-4),(800,290,PK,3),(1110,360,LG,-3),(560,640,"#9ad3f0",4),(860,560,Y,-2),(1100,690,PK,3)]
edges=[(0,1),(1,2),(0,3),(3,4),(1,4),(4,5),(2,5)]
header('network-mapping-illustration',safe(net(nodes,edges,1.35,4.5),1.0,805,490))
# stages
stage('network-mapping-write', pnote(200,120,Y,-3,1.4)+marker(290,150,1))
stage('network-mapping-wall', f'<rect x="70" y="40" width="260" height="180" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="5"/>'+''.join(pnote(120+(k%3)*80,95+(k//3)*75,CS[k%5],(-4,3,-2,5,-3,2)[k],.55,SKIN[k%len(SKIN)]) for k in range(6)))
def lines2(shift=0):
    o=''
    for k in range(4):
        x=95+k*70
        o+=person(x,85,.6,SKIN[k%len(SKIN)])+person(x,175,.6,SKIN[(k+shift+2)%len(SKIN)])
    return o
stage('network-mapping-pairup', lines2()+''.join(f'<path d="M{95+k*70} 145 V160" {st(3,"#c7d3df")}/>' for k in range(4)))
stage('network-mapping-connect', net([(110,130,Y,-3),(290,130,PK,3)],[(0,1)],.8,6))
stage('network-mapping-rotate', lines2(1)+f'<path d="M330 70 C370 70 370 70 360 110" {st(5,B)}/>'+f'<path d="M70 70 H330" {st(5,B)} stroke-dasharray="1 0"/>'+f'<path d="M80 60 L64 70 L80 80" {st(5,B)}/>')
panel('network-mapping-map', net([(200,170,Y,-4),(520,120,PK,3),(860,170,LG,-3),(1040,420,"#9ad3f0",4),(240,480,OR,-2),(600,420,Y,2),(420,680,PK,-3),(800,660,LG,4)],[(0,1),(1,2),(2,3),(0,4),(1,5),(4,5),(5,3),(4,6),(6,7),(7,3),(5,7),(0,5)],1.25,6))
print('ok')
