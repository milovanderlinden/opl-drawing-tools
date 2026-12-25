import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
pin=map_marker; bulb=lightbulb
# header journey
xs=[500,700,900,1100]; cols=[BL,G,Y,P]
o=f'<path d="M500 560 H1100" {st(12,R)} stroke-dasharray="26 18"/>'
for x,c in zip(xs,cols): o+=pin(x,560,1.25,c)
o+=question_circle(500,360,58,B)
o+=cogs(700,365)
o+=bulb(900,350,1.3)
o+=excl(1100,360,58,P)
header('hackathon-illustration',o)
# lifecycle panel: seven diamond tiles in a zigzag
def tile(x,y,c,ic):
    o=f'<g filter="url(#sh)"><rect x="{x-80}" y="{y-80}" width="160" height="160" rx="18" fill="{c}" transform="rotate(45 {x} {y})"/></g>'
    return o+ic
blues=[B,"#285f99","#3a78b5","#4d91cc",BL,"#7fc3e8","#a8dbf3"]
pts=[(170+k*145,300 if k%2==0 else 500) for k in range(7)]
o=f'<path d="M{" L".join(f"{x} {y}" for x,y in pts)}" {st(8,GR)}/>'
icons=[bulb(0,-8,.8),
       person(-26,-30,.7,"#fff")+person(26,-30,.7,"#fff"),
       f'<rect x="-40" y="-34" width="80" height="62" rx="6" fill="none" stroke="#fff" stroke-width="7"/>'+f'<path d="M-20 14 L20 -18" {st(7,"#fff")}/>',
       f'<path d="M0 -40 L38 -20 V22 L0 42 L-38 22 V-20Z M0 -40 V0 M-38 -20 L0 0 L38 -20" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>',
       check(0,0,2.0,"#fff",10),
       gear(0,0,34,"#fff",hole=blues[5]),
       speech(0,-4,.9,"#fff",D)]
for (x,y),c,ic in zip(pts,blues,icons):
    o+=tile(x,y,c,f'<g transform="translate({x} {y})">{ic}</g>')
panel('hackathon-lifecycle',o)
# agenda panel: a day as blocks
blocks=[(1,B,'bolt'),(1,"#5b7fa6",'doc'),(1.4,R,'cup'),(1,G,'pair'),(1.2,"#d9a400",'lunch'),(2.2,B,'laptop'),(.6,"#8aa0b8",'brk'),(2.2,B,'laptop'),(1.2,P,'speech'),(.9,G,'flag')]
tot=sum(b[0] for b in blocks); W=1080; x=60; o=''
for w,c,ic in blocks:
    ww=W*w/tot-8
    o+=f'<rect x="{x:.0f}" y="300" width="{ww:.0f}" height="200" rx="14" fill="{c}"/>'
    cx=x+ww/2; cy=400
    if ic=='bolt': o+=bolt2(cx,cy,.5,Y,"#fff")
    if ic=='doc': o+=doc(cx-28,cy-42,.6)
    if ic=='cup': o+=f'<path d="M{cx-26:.0f} {cy-20} H{cx+26:.0f} V{cy+14} Q{cx+26:.0f} {cy+34} {cx+6:.0f} {cy+34} H{cx-6:.0f} Q{cx-26:.0f} {cy+34} {cx-26:.0f} {cy+14}Z" fill="#fff"/><path d="M{cx+26:.0f} {cy-8} Q{cx+46:.0f} {cy-8} {cx+42:.0f} {cy+6} Q{cx+38:.0f} {cy+18} {cx+26:.0f} {cy+16}" {st(6,"#fff")}/>'
    if ic=='pair': o+=person(cx-20,cy-36,.6,"#fff")+person(cx+20,cy-36,.6,"#fff")
    if ic=='lunch': o+=f'<circle cx="{cx:.0f}" cy="{cy}" r="34" fill="#fff"/><circle cx="{cx:.0f}" cy="{cy}" r="20" fill="none" stroke="{Y}" stroke-width="5"/>'
    if ic=='laptop': o+=f'<rect x="{cx-50:.0f}" y="{cy-36}" width="100" height="64" rx="8" fill="#fff"/><rect x="{cx-64:.0f}" y="{cy+28}" width="128" height="12" rx="6" fill="#fff"/>'+code(cx,cy-4,.55,c)
    if ic=='brk': o+=f'<path d="M{cx-10:.0f} {cy-26} V{cy+26} M{cx+10:.0f} {cy-26} V{cy+26}" {st(10,"#fff")}/>'
    if ic=='speech': o+=speech(cx,cy-4,.8,"#fff",c)+chart(cx,cy-6,.45,c)
    if ic=='flag': o+=flag(cx-12,cy,.5,"#fff")
    x+=ww+8
o+=f'<circle cx="60" cy="230" r="0"/>'
# sun arc across the day
o+=f'<path d="M80 240 Q600 60 1120 240" {st(6,GR)} stroke-dasharray="4 16"/><circle cx="600" cy="150" r="40" fill="{Y}"/>'
o+=f'<path d="M60 560 H1140" {st(6,GR)}/>'+''.join(f'<path d="M{60+k*1080/8:.0f} 548 V572" {st(6,GR)}/>' for k in range(9))
panel('hackathon-agenda',o)
print('ok')
