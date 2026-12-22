import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; GR="#c7d3df"
def node(x,y,r,c,me=False):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#fff" stroke="{c}" stroke-width="{max(3,r*.12):.0f}"/>'+person(x,y-r*.3,r*.0135,c)
def envelope(x,y,s=1,c=B): return f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-40*s:.0f}" width="{120*s:.0f}" height="{80*s:.0f}" rx="{8*s:.0f}" fill="#fff"/></g><rect x="{x-60*s:.0f}" y="{y-40*s:.0f}" width="{120*s:.0f}" height="{80*s:.0f}" rx="{8*s:.0f}" fill="none" stroke="{c}" stroke-width="{6*s:.1f}"/><path d="M{x-60*s:.0f} {y-36*s:.0f} L{x} {y+6*s:.0f} L{x+60*s:.0f} {y-36*s:.0f}" {st(6*s,c)}/>'
def network(cx,cy,R,n1,n2,rnd,scale=1):
    o=''; pts=[(cx,cy)]
    a0=rnd.random()*6
    ring1=[(cx+R*math.cos(a0+k*2*math.pi/n1),cy+R*.85*math.sin(a0+k*2*math.pi/n1)) for k in range(n1)]
    ring2=[]
    for k,(x,y) in enumerate(ring1):
        for j in range(n2[k] if k<len(n2) else 0):
            a=math.atan2(y-cy,x-cx)+(j-(n2[k]-1)/2)*.55
            ring2.append(((x+R*.75*math.cos(a),y+R*.65*math.sin(a)),(x,y)))
    for x,y in ring1: o+=f'<path d="M{cx} {cy} L{x:.0f} {y:.0f}" {st(7*scale,"#ec6624")}/>'
    for (x,y),(px,py) in ring2: o+=f'<path d="M{px:.0f} {py:.0f} L{x:.0f} {y:.0f}" {st(5*scale,GR)}/>'
    for (x,y),_ in ring2: o+=node(x,y,30*scale,"#8aa0b8")
    for k,(x,y) in enumerate(ring1): o+=node(x,y,42*scale,[B,G,"#5b7fa6",B,G][k%5])
    o+=f'<circle cx="{cx}" cy="{cy}" r="{60*scale:.0f}" fill="{Y}"/>'+person(cx,cy-25*scale,1.2*scale,"#ec6624")
    return o
# header
o=network(800,500,200,5,[2,1,2,1,2],random.Random(2),1.0)
header('hello-world-event-illustration',safe(o,1.08,800,500))
# spark panel: meeting -> invite
o=card(60,120,640,560)
o+=f'<ellipse cx="380" cy="470" rx="230" ry="70" fill="{BR if False else "#e3e9f0"}"/>'
for k,(x,c) in enumerate(((210,SKIN[0]),(320,SKIN[1]),(440,SKIN[2]),(550,SKIN[0]))):
    o+=person(x,330,1.25,"#8aa0b8" if k!=2 else B)
o+=spark(0,0,0,0,[],B) if False else ''
o+=''.join(f'<path d="M{440+30*math.cos(math.radians(a)):.0f} {240+30*math.sin(math.radians(a)):.0f} L{440+60*math.cos(math.radians(a)):.0f} {240+60*math.sin(math.radians(a)):.0f}" {st(9,Y)}/>' for a in range(-170,0,30))
o+=arrow(740,400,830,400,"#ec6624",10)
o+=envelope(980,330,1.6,B)+f'<circle cx="1060" cy="260" r="30" fill="{G}"/>'+f'<path d="M1046 260 H1074 M1060 246 V274" {st(7,"#fff")}/>'
o+=person(940,470,1.0,SKIN[1])+person(1030,470,1.0,B)+f'<path d="M985 560 V560" />'
panel('hello-world-event-spark',o)
# network growth panel
rnd=random.Random(5)
o=''
for k,(x,n1,n2) in enumerate(((210,1,[]),(600,3,[]),(990,5,[1,2,1,1,2]))):
    o+=card(x-180,150,360,500)
    o+=network(x,400,110,n1,n2,random.Random(k+1),.6)
panel('hello-world-event-growth',o)
# stages
stage('hello-world-event-notice', person(170,70,1.0,B)+''.join(f'<path d="M{170+28*math.cos(math.radians(a)):.0f} {60+28*math.sin(math.radians(a)):.0f} L{170+52*math.cos(math.radians(a)):.0f} {60+52*math.sin(math.radians(a)):.0f}" {st(7,Y)}/>' for a in range(-170,0,30))+person(290,90,.8,"#8aa0b8"))
stage('hello-world-event-invite', envelope(200,130,1.2))
stage('hello-world-event-meet', person(140,70,1.0,SKIN[0])+person(260,70,1.0,B)+speech(200,50,.55,"#fff",G))
stage('hello-world-event-repeat', network(200,130,70,4,[],random.Random(3),.45))
print('ok')
