import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def cloud(x,y,s=1,c="#7f8fa6"): return ''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{r*s:.0f}" fill="{c}"/>' for dx,dy,r in ((-70,10,50),(-10,-20,66),(60,0,54),(110,24,38),(-110,30,34)))+f'<rect x="{x-140*s:.0f}" y="{y+20*s:.0f}" width="{270*s:.0f}" height="{44*s:.0f}" rx="{22*s:.0f}" fill="{c}"/>'
def sad(x,y,r,c=PK): return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" rx="{r*.12:.0f}" fill="{c}"/><circle cx="{x-r*.3:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.1f}" fill="{D}"/><circle cx="{x+r*.3:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.1f}" fill="{D}"/><path d="M{x-r*.35:.0f} {y+r*.45:.0f} Q{x} {y+r*.15:.0f} {x+r*.35:.0f} {y+r*.45:.0f}" {st(max(2,r*.1),D)}/>'
o=cloud(800,300,1.6)+bolt2(800,470,1.0,Y,OR)
o+=''.join(f'<g transform="rotate({r} {x} {y})">'+sad(x,y,50,c)+'</g>' for x,y,r,c in ((560,500,-10,PK),(660,640,8,Y),(950,520,12,PK),(1050,650,-6,OR),(820,700,4,Y)))
o+=''.join(f'<path d="M{x} {y} l-10 30" {st(5,"#9ad3f0")}/>' for x,y in ((600,420),(700,440),(900,430),(1000,440),(760,560),(880,580)))
header('painstorming-illustration',safe(o,1.0,800,500))
# panel: pains grouped into themes
o=''
groups=[(220,320,[PK,Y,PK],lambda x,y:speech(x,y,1.1,"#fff",B)),(600,320,[Y,OR,PK,Y],lambda x,y:gear(x,y,34,B,9,"#fff")),(980,320,[PK,PK,Y],lambda x,y:f'<rect x="{x-30}" y="{y-6}" width="60" height="30" rx="6" fill="{P}"/><rect x="{x-10}" y="{y-40}" width="20" height="36" rx="6" fill="{P}"/><rect x="{x-40}" y="{y+28}" width="80" height="10" rx="5" fill="{D}"/>')]
for gx,gy,cs,ic in groups:
    o+=f'<ellipse cx="{gx}" cy="{gy+120}" rx="170" ry="230" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="14 10"/>'
    o+=f'<circle cx="{gx}" cy="{gy-60}" r="56" fill="#fff" stroke="#dbe3ec" stroke-width="4"/>'+ic(gx,gy-60)
    for j,c in enumerate(cs): o+=f'<g transform="rotate({(j*7)%11-5} {gx-55+(j%2)*110} {gy+70+(j//2)*130})">'+sad(gx-55+(j%2)*110,gy+70+(j//2)*130,46,c)+'</g>'
panel('painstorming-themes',o)
stage('painstorming-safe-space', shield(200,130,1.2,G))
stage('painstorming-silent', ''.join(f'<g transform="rotate({(k*7)%11-5} {90+k*70} {130})">'+sad(90+k*70,130,28,(PK,Y,OR)[k%3])+'</g>' for k in range(3))+ptimer(320,130,40,.6,B))
stage('painstorming-share', f'<rect x="200" y="40" width="170" height="160" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="5"/>'+''.join(sad(235+(k%3)*50,80+(k//3)*55,18,(PK,Y,OR)[k%3]) for k in range(5))+person(130,100,1.0,SKIN[2]))
stage('painstorming-group', ''.join(f'<ellipse cx="{x}" cy="130" rx="70" ry="85" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/>'+''.join(sad(x-20+(j%2)*40,100+(j//2)*55,18,c) for j,c in enumerate(cs)) for x,cs in ((120,[PK,PK,Y]),(280,[Y,OR,Y]))))
stage('painstorming-next', f'<path d="M110 40 V210 H330" {st(5,D)}/><path d="M220 50 V200 M120 125 H320" {st(3,"#c7d3df")}/>'+''.join(sad(x,y,16,c) for x,y,c in ((160,80,G),(270,90,Y),(160,170,Y),(280,160,PK))))
print('ok')
