import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RED="#d9483b"; AMB="#f6c25b"; GRN="#a8d88a"
HEAT=[[GRN,GRN,AMB],[GRN,AMB,"#f29a7a"],[AMB,"#f29a7a",RED]]
def matrix(x,y,size,s=1,op=.55):
    c=size/3; o=''
    for i in range(3):
        for j in range(3):
            o+=f'<rect x="{x+j*c:.0f}" y="{y+(2-i)*c:.0f}" width="{c-6*s:.0f}" height="{c-6*s:.0f}" rx="{8*s:.0f}" fill="{HEAT[i][j]}" opacity="{op}"/>'
    o+=f'<path d="M{x-14*s:.0f} {y-10*s:.0f} V{y+size+8*s:.0f} H{x+size+14*s:.0f}" {st(6*s,B)}/><path d="M{x-26*s:.0f} {y+4*s:.0f} L{x-14*s:.0f} {y-14*s:.0f} L{x-2*s:.0f} {y+4*s:.0f} M{x+size:.0f} {y+size-4*s:.0f} L{x+size+18*s:.0f} {y+size+8*s:.0f} L{x+size:.0f} {y+size+20*s:.0f}" {st(6*s,B)}/>'
    return o
def warn(x,y,s=1,c=AMB): return f'<path d="M{x} {y-34*s:.0f} L{x+38*s:.0f} {y+30*s:.0f} H{x-38*s:.0f}Z" fill="{c}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/><path d="M{x} {y-10*s:.0f} V{y+10*s:.0f}" {st(6*s,B)}/><circle cx="{x}" cy="{y+21*s:.0f}" r="{4*s:.0f}" fill="{B}"/>'
# header
o=matrix(520,220,480,1.2)
for (cx,cy,c,r) in ((600,630,Y,-3),(760,470,BL,4),(900,300,Y,-4),(880,560,PK,3),(640,400,Y,2)): o+=note(cx,cy,80,72,c,r)
o+=shield(1130,560,1.3,G)+group(1110,760,SKIN[2],1.0)
header('risk-management-illustration',safe(o,0.95,820,500))
# stages
stage('risk-management-brainstorm',group(200,150,SKIN[2],1.2)+''.join(note(60+k*90,30,60,54,[Y,PK,BL,LG][k],[-4,3,-2,4][k]) for k in range(4)))
stage('risk-management-identify',''.join(note(60+k*100,90,80,72,Y,[-3,2,-2][k])+warn(100+k*100,60,.45) for k in range(3)))
stage('risk-management-rate',matrix(130,30,180,.5,.7)+note(250,40,40,36,Y,3)+note(150,150,40,36,Y,-3)+note(200,90,40,36,PK,2))
stage('risk-management-mitigate',note(80,70,90,80,Y,-3)+warn(125,50,.5)+f'<path d="M190 110 H250" {st(7,B)}/><path d="M234 94 L252 110 L234 126" {st(7,B)}/>'+shield(310,120,1.0,G))
stage('risk-management-review',f'<rect x="60" y="30" width="200" height="150" rx="10" fill="#fff"/>'+matrix(90,45,120,.35,.7)+''.join(person(290+k*50,150+(k%2)*20,.55,SKIN[k]) for k in range(2))+ptimer(330,60,26,.9))
# panel: mitigation moves risks down/left
o=matrix(260,100,560,1.4)
moves=[((700,180),(520,430),Y),((560,180),(330,330),PK),((700,330),(560,560),BL)]
for (a,b,c) in moves:
    o+=note(a[0]-45,a[1]-40,90,80,c,0).replace('opacity','op')+f'<rect x="{a[0]-45}" y="{a[1]-40}" width="90" height="80" rx="5" fill="#fff" opacity=".55"/>'
    o+=note(b[0]-45,b[1]-40,90,80,c,-3)
    o+=f'<path d="M{a[0]-20} {a[1]+44} L{b[0]+20} {b[1]-48}" {st(6,B)} stroke-dasharray="12 8"/>'
o+=shield(1000,360,1.8,G)
panel('risk-management-mitigation',o)
print('ok')
