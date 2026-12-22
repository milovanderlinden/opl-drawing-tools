import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
o=card(430,400,220,170)+''.join(f'<rect x="460" y="{430+k*40}" width="{[160,120,140][k]}" height="16" rx="8" fill="#c7d3df"/>' for k in range(3))
o+=f'<rect x="460" y="430" width="80" height="16" rx="8" fill="{B}"/>'
o+=arrow(665,485,710,485,"#9aa7b5",10)
for i,c in enumerate((BL,PK,Y)): o+=tube(750+i*58,420,1.15,c)
o+=flask(960,430,1.15,OR)+arrow(1030,485,1060,485,R,11)+f'<circle cx="1110" cy="485" r="62" fill="{Y}"/>'+check(1110,485,1.8,B,12)
header('design-of-experiments-illustration',o)
# experiment card: seven parts as coloured rows with icons
rows=[(Y,"bulb"),(BL,"now"),(LG,"target"),(PK,"obst"),(G,"pass"),(OR,"meas"),(Y,"learn")]
o=card(80,30,1040,740)
for i,(c,ic) in enumerate(rows):
    y=60+i*100; cy=y+40
    o+=f'<rect x="120" y="{y}" width="18" height="80" rx="9" fill="{c}"/>'
    ix=200
    if ic=="bulb": o+=f'<circle cx="{ix}" cy="{cy-6}" r="26" fill="{Y}"/><path d="M{ix-12} {cy+28} H{ix+12}" {st(7,B)}/>'
    if ic=="now": o+=f'<circle cx="{ix}" cy="{cy}" r="28" fill="none" stroke="{B}" stroke-width="8"/><path d="M{ix} {cy-16} V{cy} L{ix+12} {cy+8}" {st(7,B)}/>'
    if ic=="target": o+=f'<circle cx="{ix}" cy="{cy}" r="30" fill="none" stroke="{R}" stroke-width="8"/><circle cx="{ix}" cy="{cy}" r="10" fill="{R}"/>'
    if ic=="obst": o+=f'<path d="M{ix-32} {cy+26} L{ix} {cy-28} L{ix+32} {cy+26}Z" fill="{Y}" stroke="{P}" stroke-width="6" stroke-linejoin="round"/><path d="M{ix} {cy-8} V{cy+6}" {st(6,P)}/>'
    if ic=="pass": o+=ok(ix,cy,30)
    if ic=="meas": o+=chart(ix,cy,.75,B)
    if ic=="learn": o+=f'<path d="M{ix+20} {cy-22} A28 28 0 1 0 {ix+28} {cy+6}" {st(8,B)}/><path d="M{ix+6} {cy-36} L{ix+22} {cy-22} L{ix+6} {cy-8}" {st(8,B)}/>'
    o+=f'<rect x="280" y="{cy-10}" width="{[700,520,400,640,560,680,600][i]}" height="20" rx="10" fill="#dfe5ec"/>'
panel('design-of-experiments-card',o)
# build-measure-learn loop
o=''; cx,cy=600,420
pos=[(B,cx+300,cy-170,gear(0,0,50,"#fff",9,B)),(R,cx,cy+250,chart(0,0,1.2)),(G,cx-300,cy-170,f'<circle cy="-8" r="34" fill="#fff"/><path d="M-14 36 H14" {st(8,"#fff")}/>')]
arrs=[((cx+300,cy-70),(cx+300,cy+230),(cx+120,cy+250),B),((cx-120,cy+250),(cx-300,cy+230),(cx-300,cy-70),R),((cx-190,cy-170),(cx,cy-260),(cx+190,cy-170),G)]
for (x1,y1),(qx,qy),(x2,y2),c in arrs:
    a=math.atan2(y2-qy,x2-qx); ex,ey=x2-16*math.cos(a),y2-16*math.sin(a)
    o+=f'<path d="M{x1} {y1} Q{qx} {qy} {ex:.0f} {ey:.0f}" {st(14,c)}/><path d="M{x2+12*math.cos(a):.0f} {y2+12*math.sin(a):.0f} L{x2-26*math.cos(a)+22*math.sin(a):.0f} {y2-26*math.sin(a)-22*math.cos(a):.0f} L{x2-26*math.cos(a)-22*math.sin(a):.0f} {y2-26*math.sin(a)+22*math.cos(a):.0f}Z" fill="{c}"/>'
for c,x,y,ic in pos: o+=f'<circle cx="{x}" cy="{y}" r="95" fill="{c}"/><g transform="translate({x} {y})">{ic}</g>'
o+=f'<circle cx="{cx}" cy="{cy}" r="80" fill="{Y}"/>'+check(cx,cy,2.2,B,12)
panel('design-of-experiments-loop',o)
# results: three cards
def res(x,val,c,mark):
    return icard(x,80,350,640,None,spark(x+45,160,260,240,val,c,)+mark)
o=res(40,[.1,.25,.4,.55,.7,.85],G,ok(215,560,60))
o+=res(425,[.3,.32,.28,.3,.27,.3],R,bad(600,560,60))
o+=res(810,[.3,.9,.1,.75,.2,.6],"#9aa7b5",f'<circle cx="985" cy="560" r="60" fill="#9aa7b5"/>'+qmark(985,555,1.1,"#fff"))
panel('design-of-experiments-results',o)
stage('design-of-experiments-hypothesis',f'<circle cx="200" cy="118" r="72" fill="{Y}"/><path d="M180 202 H220 M184 218 H216" {st(8,B)}/>')
stage('design-of-experiments-learn',f'<circle cx="200" cy="130" r="80" fill="{G}"/>'+f'<path d="M220 100 A40 40 0 1 0 232 140" {st(12,"#fff")}/><path d="M200 80 L224 100 L200 120" {st(12,"#fff")}/>')
print('ok')