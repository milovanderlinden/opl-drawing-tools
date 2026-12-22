import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def face(x,y,r,m):
    c={1:G,0:Y,-1:P}[m]
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.12:.0f}" fill="{D}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.12:.0f}" fill="{D}"/>'
    if m==0: o+=f'<path d="M{x-r*.4:.0f} {y+r*.35:.0f} H{x+r*.4:.0f}" {st(r*.12,D)}/>'
    else: o+=f'<path d="M{x-r*.45:.0f} {y+r*.3:.0f} Q{x} {y+r*(.3+.4*m):.0f} {x+r*.45:.0f} {y+r*.3:.0f}" {st(r*.12,D)}/>'
    return o
def sn(x,y,c,w=70,h=56): return f'<g filter="url(#sh)"><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def curve(xs,vals,y0,amp,c=B,w=7):
    pts=[(x,y0-v*amp) for x,v in zip(xs,vals)]
    d=f'M{pts[0][0]} {pts[0][1]:.0f}'
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        mx=(x1+x2)/2; d+=f' C{mx:.0f} {y1:.0f} {mx:.0f} {y2:.0f} {x2} {y2:.0f}'
    return f'<path d="{d}" {st(w,c)}/>'+''.join(f'<circle cx="{x}" cy="{y:.0f}" r="{w*1.6:.0f}" fill="#fff" stroke="{c}" stroke-width="{w*.7:.0f}"/>' for x,y in pts)
vals=[.3,.7,-.2,-.8,.1,.6]
# header
xs=[480+k*128 for k in range(6)]
o=''.join(f'<rect x="{xs[a]-40}" y="215" width="{xs[b]-xs[a]+80}" height="26" rx="13" fill="{c}"/>' for a,b,c in ((0,1,B),(2,3,"#5b7fa6"),(4,5,B)))
o+=''.join(sn(x,300,Y,90,70) for x in xs)
o+=''.join(face(x,400,32,1 if v>.25 else (-1 if v<-.25 else 0)) for x,v in zip(xs,vals))
o+=f'<path d="M440 620 H1160" {st(5,GR)}/><path d="M440 480 V760" {st(5,GR)}/>'
o+=curve(xs,vals,620,130)
header('experience-mapping-illustration',o)
# steps and phases panel
xs=[110+k*140 for k in range(8)]
o=''.join(f'<rect x="{xs[a]-55}" y="200" width="{xs[b]-xs[a]+110}" height="40" rx="20" fill="{c}"/>' for a,b,c in ((0,2,B),(3,5,"#5b7fa6"),(6,7,B)))
o+=''.join(sn(x,330,Y,110,90) for x in xs)
o+=''.join(arrow(x+60,330,x+80,330,GR,5) for x in xs[:-1])
o+=person(110,520,1.4,SKIN[0])+f'<path d="M110 640 H1090" {st(6,GR)}/>'+arrow(150,640,1100,640,R,8)
panel('experience-mapping-steps',o)
# feedback formats
o=''
for k in range(4):
    x0=40+k*290; o+=card(x0,150,260,500)
    cx=x0+130
    if k==0: o+=''.join(f'<rect x="{cx-50}" y="{230+j*90}" width="100" height="24" rx="12" fill="{GR}"/>' for j in range(4))
    if k==1: o+=''.join(f'<rect x="{cx-100}" y="{230+j*90}" width="200" height="20" rx="10" fill="{GR}"/><rect x="{cx-100}" y="{260+j*90}" width="130" height="20" rx="10" fill="{GR}"/>' for j in range(4))
    if k==2: o+=''.join(face(cx-50+(j%2)*100,260+(j//2)*130,40,[1,0,-1,1][j]) for j in range(4))+face(cx,520,40,-1)
    if k==3: o+=''.join(''.join(f'<circle cx="{cx-75+i*50}" cy="{250+j*100}" r="18" fill="{B if i<=v else "#fff"}" stroke="{B}" stroke-width="5"/>' for i in range(4)) for j,v in enumerate((3,1,0,2)))
panel('experience-mapping-formats',o)
# graph panel
xs=[150+k*180 for k in range(6)]
o=f'<path d="M80 420 H1140" {st(6,GR)}/><path d="M80 90 V750" {st(6,GR)}/><path d="M66 110 L80 88 L94 110" {st(6,GR)}/>'
o+=f'<rect x="84" y="94" width="1056" height="322" fill="{G}" opacity=".07"/><rect x="84" y="424" width="1056" height="322" fill="{P}" opacity=".07"/>'
o+=curve(xs,vals,420,320,B,9)
o+=''.join(face(x,420-v*320-80 if v>=0 else 420-v*320+80,30,1 if v>.25 else (-1 if v<-.25 else 0)) for x,v in zip(xs,vals))
panel('experience-mapping-graph',o)
# safe space panel
o=f'<circle cx="600" cy="400" r="300" fill="{BL}" opacity=".25"/>'
for k in range(6):
    a=math.radians(k*60-90); o+=person(600+220*math.cos(a),400+220*math.sin(a)-30,1.1,SKIN[k%len(SKIN)])
o+=shield(600,400,2.2,G)
panel('experience-mapping-safe',o)
# stages
stage('experience-mapping-s-steps', ''.join(sn(80+k*80,130,Y,62,50) for k in range(4)))
stage('experience-mapping-s-phases', ''.join(f'<rect x="{50+a*80}" y="70" width="{(b-a)*80+60}" height="20" rx="10" fill="{c}"/>' for a,b,c in ((0,1,B),(2,3,"#5b7fa6")))+''.join(sn(80+k*80,140,Y,62,50) for k in range(4)))
stage('experience-mapping-s-feedback', person(130,90,1.0,SKIN[1])+sn(250,110,Y,90,70)+f'<rect x="215" y="95" width="70" height="10" rx="5" fill="#d9a400"/><rect x="215" y="115" width="50" height="10" rx="5" fill="#d9a400"/>')
stage('experience-mapping-s-break', f'<path d="M150 100 H250 V170 Q250 200 220 200 H180 Q150 200 150 170Z" fill="{B}"/><path d="M250 120 Q290 120 290 145 Q290 170 250 170" {st(10,B)}/><path d="M180 50 Q170 70 180 85 M210 45 Q200 65 210 80" {st(6,GR)}/>')
stage('experience-mapping-s-discuss', group(160,90,SKIN[0],1.0)+speech(280,90,.8,"#fff",B)+sn(220,200,OR,110,40))
stage('experience-mapping-s-graph', f'<path d="M50 130 H350 M50 40 V220" {st(4,GR)}/>'+curve([80,150,220,290,340],[.4,-.2,-.7,.2,.6],130,80,B,5))
print('ok')
