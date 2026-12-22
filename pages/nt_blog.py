import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def lap(x,y,s=1): return f'<rect x="{x-90*s:.0f}" y="{y-60*s:.0f}" width="{180*s:.0f}" height="{120*s:.0f}" rx="{10*s:.0f}" fill="{B}"/><rect x="{x-78*s:.0f}" y="{y-48*s:.0f}" width="{156*s:.0f}" height="{96*s:.0f}" rx="{4*s:.0f}" fill="#e3e9f0"/><rect x="{x-110*s:.0f}" y="{y+60*s:.0f}" width="{220*s:.0f}" height="{18*s:.0f}" rx="{7*s:.0f}" fill="#3f5f80"/>'
def clipboard(x,y,s,checks):
    o=f'<rect x="{x-90*s:.0f}" y="{y-120*s:.0f}" width="{180*s:.0f}" height="{240*s:.0f}" rx="{14*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{7*s:.0f}" filter="url(#sh)"/><rect x="{x-40*s:.0f}" y="{y-136*s:.0f}" width="{80*s:.0f}" height="{32*s:.0f}" rx="{8*s:.0f}" fill="{B}"/>'
    for k in range(checks):
        yy=y-60*s+k*62*s
        o+=ok(x-48*s,yy,18*s)+f'<rect x="{x-16*s:.0f}" y="{yy-7*s:.0f}" width="{86*s:.0f}" height="{14*s:.0f}" rx="{7*s:.0f}" fill="#d5dde6"/>'
    return o
def book(x,y,w,h,c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="{B}" stroke-width="5"/><rect x="{x+8}" y="{y+14}" width="{w-16}" height="8" rx="4" fill="#fff" opacity=".7"/>'
def plus(x,y,r,c=G): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><path d="M{x-r*.5:.0f} {y} H{x+r*.5:.0f} M{x} {y-r*.5:.0f} V{y+r*.5:.0f}" {st(r*.28,"#fff")}/>'
def gauge(x,y,r,frac,c):
    import math
    a=math.pi*(1-frac); ex=x+r*.75*math.cos(a); ey=y-r*.75*math.sin(a)
    return f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r} {y}" {st(r*.22,"#d5dde6")}/><path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r*math.cos(a):.0f} {y-r*math.sin(a):.0f}" {st(r*.22,c)}/><path d="M{x} {y} L{ex:.0f} {ey:.0f}" {st(r*.1,B)}/><circle cx="{x}" cy="{y}" r="{r*.12:.0f}" fill="{B}"/>'
def tile(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" filter="url(#sh)"/>'

# 1. rollouts: laptop, rocket launching, clipboard with three checks
H=lap(600,560,1.5)+f'<g transform="rotate(30 610 330)">{rocket(610,330,2.1,R)}</g>'+f'<path d="M560 420 Q540 470 500 480" {st(10,OR)}/><path d="M590 440 Q590 490 560 520" {st(8,Y)}/>'+clipboard(1020,470,1.3,3)
header('blog-software-rollouts-illustration',safe(H,1.3,800,470))

# 2. contribute: a shelf of books, three people adding to it
H=f'<rect x="440" y="560" width="720" height="22" rx="8" fill="{B}"/>'
for k,(w,h,c) in enumerate(((60,200,R),(50,170,Y),(70,220,BL),(56,180,G),(64,210,PK),(52,160,OR))):
    H+=book(470+sum(x for x,_,_ in ((60,0,0),(50,0,0),(70,0,0),(56,0,0),(64,0,0),(52,0,0))[:k])+k*14,560-h,w,h,c)
H+=f'<g transform="rotate(-14 1010 400)">{book(980,370,62,190,LG)}</g>'+plus(1060,330,34)
H+=person(560,680,1.0,SKIN[0])+person(800,690,1.0,SKIN[2])+person(1040,680,1.0,SKIN[1])
header('blog-contribute-illustration',safe(H,1.3,800,520))

# 3. DORA: four gauge tiles
H=''
for k,(fr,c) in enumerate(((.8,G),(.65,G),(.3,G),(.85,BL))):
    x=470+(k%2)*360; y=250+(k//2)*250
    H+=tile(x,y,300,210)+gauge(x+150,y+160,100,fr,c)
header('blog-dora-metrics-illustration',safe(H,1.4,800,480))

# 4. DDD: bounded contexts with linked models
H=''
for cx,cy,r,c in ((620,430,190,"#e3f1fb"),(1000,380,150,"#dff0d0"),(940,660,120,"#fde6d8")):
    H+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="{B}" stroke-width="6" stroke-dasharray="18 12"/>'
nodes=[(560,370,B),(680,360,R),(620,500,G),(980,330,B),(1060,430,Y),(920,640,P),(1000,700,BL)]
for a,b in ((0,1),(0,2),(1,2),(3,4),(5,6),(1,3),(2,5)):
    H+=f'<path d="M{nodes[a][0]} {nodes[a][1]} L{nodes[b][0]} {nodes[b][1]}" {st(6,B)}/>'
H+=''.join(f'<circle cx="{x}" cy="{y}" r="30" fill="{c}" stroke="#fff" stroke-width="6"/>' for x,y,c in nodes)
header('blog-domain-driven-design-illustration',safe(H,1.3,820,500))

# 5. remote facilitation: video call grid with sticky notes on the side
H=f'<rect x="420" y="230" width="560" height="400" rx="20" fill="{B}" filter="url(#sh)"/>'
for k in range(6):
    x=440+(k%3)*180; y=250+(k//3)*180
    H+=f'<rect x="{x}" y="{y}" width="160" height="160" rx="12" fill="{["#e3f1fb","#dff0d0","#fde6d8","#fff4cc","#fde3ea","#e3e9f0"][k]}"/>'+person(x+80,y+60,0.9,SKIN[k%4])
H+=f'<rect x="640" y="630" width="120" height="50" fill="{B}"/><rect x="560" y="680" width="280" height="22" rx="10" fill="#3f5f80"/>'
for k,c in enumerate((Y,PK,BL,LG)):
    H+=f'<rect x="{1030+(k%2)*110}" y="{280+(k//2)*120}" width="96" height="96" rx="6" fill="{c}" filter="url(#sh)" transform="rotate({(-4,3,2,-3)[k]} {1078+(k%2)*110} {328+(k//2)*120})"/>'
H+=timer(1130,560,70,"") if False else f'<circle cx="1130" cy="590" r="70" fill="#fff" stroke="{B}" stroke-width="8"/><path d="M1130 590 V545 M1130 590 L1160 605" {st(8,B)}/>'
header('blog-remote-facilitation-illustration',safe(H,1.25,800,470))

# 6. home working space: desk, laptop, lamp, plant, chair, window
H=f'<rect x="460" y="230" width="260" height="200" rx="10" fill="#e3f1fb" stroke="{B}" stroke-width="7"/><path d="M590 230 V430 M460 330 H720" {st(6,B)}/><circle cx="1080" cy="300" r="40" fill="{Y}"/>'
H+=f'<rect x="420" y="560" width="760" height="26" rx="8" fill="#8a5a3c"/><path d="M470 586 V720 M1130 586 V720" {st(14,"#8a5a3c")}/>'
H+=lap(800,480,1.2)
H+=f'<path d="M1000 556 V420 L1060 370" {st(10,B)}/><path d="M1030 340 L1110 340 L1090 400 L1040 380Z" fill="{Y}" stroke="{B}" stroke-width="6" stroke-linejoin="round"/><rect x="970" y="545" width="60" height="14" rx="6" fill="{B}"/>'
H+=f'<path d="M520 560 L540 490 H600 L620 560Z" fill="{OR}"/><path d="M570 490 Q530 420 500 410 M570 490 Q580 410 560 380 M570 490 Q620 430 650 420" {st(9,G)}/>'
H+=f'<rect x="740" y="610" width="140" height="30" rx="10" fill="{B}"/><path d="M810 640 V710 M770 720 H850" {st(10,B)}/>'
header('blog-home-working-space-illustration',safe(H,1.25,800,475))

# 7. open decision: people around a fork in the road, one path with a check
H=f'<path d="M800 740 V560 Q800 480 660 400 M800 560 Q800 480 940 400" {st(60,"#d5dde6")}/><path d="M800 740 V560 Q800 480 940 400" {st(60,LG)}/>'
H+=ok(980,350,52)+f'<circle cx="620" cy="360" r="40" fill="#d5dde6"/>'
H+=person(560,560,1.0,SKIN[0])+person(1040,580,1.0,SKIN[1])+person(650,680,0.9,SKIN[2])+person(960,690,0.9,SKIN[3])
H+=speech(500,450,0.9,"#fff")+speech(1110,470,0.9,"#fff")
header('blog-open-decision-framework-illustration',safe(H,1.25,800,545))

# 8. multiplier: one leader, arrows to many people
H=person(620,440,1.5,SKIN[2])+f'<circle cx="620" cy="490" r="150" fill="none" stroke="{Y}" stroke-width="10" opacity=".8"/>'
for k,(x,y,s_) in enumerate(((920,300,.8),(920,470,.8),(920,640,.8),(1080,230,.7),(1080,380,.7),(1080,530,.7),(1080,680,.7))):
    H+=person(x,y,s_,SKIN[k%4])
for y in (320,490,660): H+=arrow(720,470,860,y+10,G,8)
header('blog-multiplier-illustration',safe(H,1.3,830,470))

# 9. culture why: concentric circles with a question mark at the centre, people around
H=''.join(f'<circle cx="800" cy="460" r="{r}" fill="{c}" stroke="{B}" stroke-width="6"/>' for r,c in ((250,"#e3f1fb"),(170,"#dff0d0"),(90,Y)))+qmark(800,450,1.4,B)
for k,(x,y) in enumerate(((470,620),(1130,620),(460,330),(1140,330))): H+=person(x,y,0.9,SKIN[k])
header('blog-culture-why-illustration',safe(H,1.25,800,480))

# 10. open organization: an open door with connected people in a network around it
H=f'<rect x="680" y="260" width="240" height="440" rx="10" fill="#fff4cc" stroke="{B}" stroke-width="8"/><path d="M680 260 L600 300 V740 L680 700Z" fill="{OR}" stroke="{B}" stroke-width="8" stroke-linejoin="round"/><circle cx="625" cy="500" r="10" fill="{B}"/>'
pts=[(450,330),(420,560),(1150,320),(1180,560),(800,800)]
for x,y in pts: H+=f'<path d="M800 480 L{x} {y}" {st(5,BL)} stroke-dasharray="12 10"/>'
H+=person(800,440,1.3,SKIN[2])
for k,(x,y) in enumerate(pts[:4]): H+=f'<circle cx="{x}" cy="{y+30}" r="60" fill="#fff" filter="url(#sh)"/>'+person(x,y,0.7,SKIN[k])
header('blog-open-organization-illustration',safe(H,1.2,800,520))
print('ok')
