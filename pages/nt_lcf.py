import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; LINE="#c7d3df"; BR="#7a4a2a"; DOT="#d6177a"
def note(x,y,c,w=70,h=52): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def cup(x,y,s=1,c="#fff"):
    o=f'<path d="M{x-60*s} {y-50*s} H{x+60*s} L{x+50*s} {y+50*s} Q{x+46*s} {y+70*s} {x+26*s} {y+70*s} H{x-26*s} Q{x-46*s} {y+70*s} {x-50*s} {y+50*s}Z" fill="{c}" stroke="{D}" stroke-width="{6*s}"/>'
    o+=f'<path d="M{x+56*s} {y-20*s} q44 0 40 34 q-4 30 -46 30" fill="none" stroke="{D}" stroke-width="{8*s}"/>'
    o+=f'<ellipse cx="{x}" cy="{y-44*s}" rx="{54*s}" ry="{10*s}" fill="{BR}"/>'
    o+=f'<ellipse cx="{x}" cy="{y+76*s}" rx="{90*s}" ry="{16*s}" fill="#e7edf4" stroke="{D}" stroke-width="{4*s}"/>'
    o+=''.join(f'<path d="M{x+dx*s} {y-70*s} q{14*s} {-22*s} 0 {-44*s} q{-14*s} {-22*s} 0 {-44*s}" fill="none" stroke="#9aa7b5" stroke-width="{6*s}" stroke-linecap="round"/>' for dx in (-26,0,26))
    return o
def board(x,y,w,h,cards):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/></g>'
    cw=w/3
    for i in (1,2): o+=f'<path d="M{x+i*cw:.0f} {y+20} V{y+h-20}" {st(5,LINE)}/>'
    for (i,j,c) in cards: o+=note(x+i*cw+(cw-80)/2,y+30+j*72,c,80,56)
    return o
def thumb(x,y,s=1,c=B,rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-40" y="-6" width="22" height="56" rx="6" fill="{c}"/><path d="M-14 -6 L6 -50 Q14 -64 24 -54 Q30 -46 24 -24 H52 Q66 -24 62 -8 L52 42 Q48 52 36 52 H-14Z" fill="{c}"/></g>'
# header
o=board(640,230,520,420,((0,0,Y),(0,1,PK),(0,2,BL),(0,3,LG),(1,0,OR),(2,0,G),(2,1,Y)))
o+=cup(530,560,1.0)
o+=ptimer(900,720,44,.3,"#ec6624")
header('lean-coffee-illustration',safe(o,.95,830,500))
# stages
stage('lean-coffee-write', person(110,100,1.0,SKIN[1])+note(200,60,Y,70,52)+note(280,100,PK,70,52)+note(220,140,BL,70,52))
stage('lean-coffee-group', note(60,70,Y,60,44)+note(70,150,Y,60,44)+arrow(160,130,220,130,G,9)+note(250,90,Y,70,52)+note(262,104,Y,70,52))
stage('lean-coffee-vote', note(130,60,Y,90,66)+note(240,60,PK,90,66)+''.join(f'<circle cx="{150+k*24}" cy="160" r="10" fill="{DOT}"/>' for k in range(3))+f'<circle cx="285" cy="160" r="10" fill="{DOT}"/>')
stage('lean-coffee-discuss', group(130,140,B,1.0)+note(230,60,OR,80,60)+ptimer(320,170,36,.3,"#ec6624"))
stage('lean-coffee-thumbs', thumb(80,140,.75,G,0)+thumb(200,110,.75,"#9aa7b5",90)+thumb(320,120,.75,"#d9342b",180))
# board panel
o=board(150,120,900,560,((0,0,Y),(0,1,PK),(0,2,BL),(0,3,LG),(1,0,OR),(2,0,G),(2,1,Y),(2,2,PK)))
o+=''.join(f'<circle cx="{270+k*24}" cy="{462}" r="11" fill="{DOT}"/>' for k in range(3))
o+=ptimer(600,600,50,.3,"#ec6624")+arrow(410,250,500,250,"#ec6624",9)+arrow(710,250,800,250,"#ec6624",9)
panel('lean-coffee-board',o)
print('ok')
