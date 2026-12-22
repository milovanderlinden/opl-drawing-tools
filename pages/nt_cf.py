import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def team(x,y,lc,s=1):
    return person(x-30*s,y,s,SKIN[1])+person(x+30*s,y+14*s,s,SKIN[2])+laptop(x-60*s,y+105*s,lc).replace('width="120"',f'width="{120*s:.0f}"') if s==1 else ''
def team2(x,y,lc):
    return person(x-34,y,1.15,SKIN[1])+person(x+34,y+16,1.15,SKIN[2])+f'<g transform="translate({x-60} {y+120})">{laptop(0,0,lc)}</g>'
o=team2(520,380,R)+team2(1080,380,BL)
o+=f'<path d="M620 500 H700 M900 500 H980" {st(9,"#9aa7b5")} stroke-dasharray="3 18"/>'+contract(720,360,1.0)
header('contract-first-development-illustration',safe(o,1.15,800,480))
# outputs
o=contract(520,280,1.0)
icons=[(BL,server(-34,-40,68,80)),(R,code(0,0,1,R)),(LG,server(-34,-40,68,80).replace('#3f5f80','#9aa7b5')),(G,flask(0,-48,.8,G)),(B,doc(-38,-52,.8)),(Y,acc(0,0,.62))]
pos=[(60,70),(60,330),(60,590),(900,70),(900,330),(900,590)]
for (x,y),(c,ic) in zip(pos,icons):
    o+=icard(x,y,240,150,None,f'<rect x="{x}" y="{y}" width="16" height="150" rx="8" fill="{c}"/><g transform="translate({x+128} {y+75})">{ic}</g>')
    tx= x+250 if x<500 else x-10; sx=510 if x<500 else 690
    o+=arrow(sx,385, tx, y+75,"#9aa7b5",8)
panel('contract-first-development-outputs',o)
# parallel
o=f'<rect x="40" y="40" width="1120" height="330" rx="24" fill="#eef2f6"/><rect x="40" y="430" width="1120" height="330" rx="24" fill="#eef2f6"/>'
o+=f'<rect x="100" y="110" width="480" height="70" rx="12" fill="{BL}"/><rect x="100" y="230" width="480" height="70" rx="12" fill="#dfe5ec"/><rect x="590" y="230" width="380" height="70" rx="12" fill="{R}"/>'+f'<circle cx="1060" cy="265" r="44" fill="{P}"/><path d="M1060 236 V272" {st(11,"#fff")}/><circle cx="1060" cy="290" r="7" fill="#fff"/>'
o+=contract(100,470,.5).replace('','')+f'<rect x="200" y="500" width="760" height="70" rx="12" fill="{BL}"/><rect x="200" y="620" width="760" height="70" rx="12" fill="{R}"/>'+ok(1040,535,34)+ok(1040,655,34)
panel('contract-first-development-parallel',o)
# openapi: code file -> docs
o=f'<rect x="40" y="80" width="500" height="640" rx="20" fill="#1e2b3a"/>'
cl=["#8fd3f4","#ffd166","#8fd3f4","#b8e08a","#ffd166","#8fd3f4","#b8e08a","#ffd166","#8fd3f4","#b8e08a","#ffd166","#8fd3f4","#b8e08a"]
o+=''.join(f'<rect x="{80+[0,0,30,30,0,30,60,90,60,90,30,60,90][k]}" y="{120+k*45}" width="{[180,120,200,150,140,170,130,190,120,160,150,140,170][k]}" height="18" rx="9" fill="{c}"/>' for k,c in enumerate(cl))
o+=arrow(570,400,650,400,R,12)+card(670,80,490,640)
for k,c in enumerate((BL,G,BL,P)):
    y=150+k*140
    o+=f'<rect x="700" y="{y}" width="430" height="100" rx="14" fill="#fff" stroke="{c}" stroke-width="6"/><rect x="725" y="{y+30}" width="100" height="40" rx="10" fill="{c}"/><rect x="850" y="{y+43}" width="{[160,140,200,180][k]}" height="14" rx="7" fill="#c7d3df"/>'
panel('contract-first-development-openapi',o)
# asyncapi
o=icard(40,320,220,160,None,f'<g transform="translate(150 400)">{pkg(-50,-40,100)}</g>')+arrow(270,400,350,400,R,12)
o+=f'<rect x="370" y="340" width="360" height="120" rx="60" fill="{B}"/>'+''.join(f'<rect x="{430+k*90}" y="385" width="60" height="30" rx="8" fill="#fff" opacity=".85"/>' for k in range(3))
o+=card(400,520,300,170)+''.join(f'<rect x="430" y="{555+k*44}" width="{[200,150,180][k]}" height="20" rx="10" fill="{c}"/>' for k,c in enumerate((B,BL,Y)))
o+=f'<path d="M550 460 V520" {st(7,"#9aa7b5")} stroke-dasharray="3 12"/>'
for k,ic in enumerate((doc(-38,-52,.8),box(-60,-34,120,68,OR),bell(0,-8,1.1,B))):
    y=110+k*290; o+=arrow(740,400,890,y+80,"#9aa7b5",9)+icard(910,y,240,160,None,f'<g transform="translate(1030 {y+80})">{ic}</g>')
panel('contract-first-development-asyncapi',o)
# stages
stage('contract-first-development-agree',person(70,90,1.1,SKIN[1])+contract(130,30,.95)+person(330,90,1.1,SKIN[2]))
stage('contract-first-development-mock',contract(70,30,.95)+arrow(245,130,290,130,R,10)+server(300,70,80,120).replace('#3f5f80','#9aa7b5'))
print('ok')