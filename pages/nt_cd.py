import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
# header: commit -> build -> test -> package+seal -> button (compact, centre)
o=gitline(560,420,1.3)
o+=icard(470,520,180,180,B,gear(560,610,52,"#5d7a99",9))+ok(640,520,26)
o+=icard(710,520,180,180,B,flask(800,555,.95,G))+ok(880,520,26)
o+=pkg(940,520,190)+seal(1120,520,34)
o+=arrow(700,420,900,420,"#9aa7b5",10)+button(1000,420,70)
header('continuous-delivery-illustration',safe(o,1.15,800,520))
# pipeline
o=''
row1=[(B,gitline(0,0,.9)),(B,gear(0,0,50,"#5d7a99")),(B,flask(0,-55,.9,G)),(R,pkg(-70,-56,140)+seal(62,-50,26))]
row2=[(R,server(-60,-60,120,120)),(R,acc(0,0,.85)),(G,button(0,0,58))]
for i,(c,b) in enumerate(row1):
    x=60+i*285; o+=icard(x,90,230,220,c,f'<g transform="translate({x+115} 210)">{b}</g>')
    if i<3: o+=arrow(x+238,200,x+278,200,"#9aa7b5",9)
o+=f'<path d="M1020 320 V380 Q1020 400 1000 400 H195 Q175 400 175 420 V440" {st(9,"#9aa7b5")}/><path d="M160 432 L175 458 L190 432Z" fill="#9aa7b5"/>'
for i,(c,b) in enumerate(row2):
    x=60+i*285; o+=icard(x,470,230,220,c,f'<g transform="translate({x+115} 590)">{b}</g>')
    if i<2: o+=arrow(x+238,580,x+278,580,"#9aa7b5",9)
o+=person(925,560,1.3,SKIN[2])+f'<path d="M960 610 L855 600" {st(12,SKIN[2])}/>'
o+=arrow(895,680,960,680,R,10)+server(990,520,160,210)
panel('continuous-delivery-pipeline',o)
# delivery vs deployment
o=''
for k,y in enumerate((60,430)):
    o+=f'<rect x="40" y="{y}" width="1120" height="310" rx="24" fill="#eef2f6"/>'
    o+=commit(130,y+155,30)+arrow(170,y+155,250,y+155,"#9aa7b5",10)
    o+=icard(270,y+70,230,170,B,gear(385,y+155,48,"#5d7a99"))+arrow(515,y+155,610,y+155,"#9aa7b5",10)
    if k==0: o+=person(700,y+110,1.2,SKIN[2])+button(800,y+210,52)
    else: o+=f'<circle cx="760" cy="{y+155}" r="80" fill="{G}"/>'+gear(760,y+155,52,"#fff",9,G)
    o+=arrow(880,y+155,960,y+155,R,12)+server(990,y+60,140,190)
panel('continuous-delivery-vs-deployment',o)
# package and audit trail
o=f'<g filter="url(#sh)"><rect x="60" y="150" width="600" height="500" rx="30" fill="{OR}"/></g><path d="M300 150 V260 H420 V150" fill="#fff" opacity=".55"/>'
o+=icard(110,300,230,150,None,box(150,335,150,80,BL,None))
o+=icard(380,300,230,150,None,doc(450,310,1.05))
o+=icard(110,475,230,150,None,''.join(ok(170,510+k*36,12)+f'<rect x="192" y="{504+k*36}" width="110" height="12" rx="6" fill="#c7d3df"/>' for k in range(3)))
o+=icard(380,475,230,150,None,gear(460,550,40,"#5d7a99")+gear(540,535,26,B,8))
o+=seal(640,170,60)
icons=[commit(0,0,26),gear(0,0,30,"#5d7a99"),pkg(-34,-27,68),f'<path d="M-30 20 Q-10 -30 0 0 T30 -10" {st(9,B)}/>',mag(-8,-8,24),server(-30,-36,60,72)]
cols=[B,B,R,G,G,B]
o+=f'<path d="M880 120 V700" {st(10,"#c7d3df")}/>'
for i,(ic,c) in enumerate(zip(icons,cols)):
    y=120+i*116
    o+=f'<circle cx="880" cy="{y}" r="22" fill="{c}"/>'+f'<g transform="translate(1040 {y})">{icard(-70,-50,140,100,None,"")}{ic}</g>'
panel('continuous-delivery-package',o)
# stages
stage('continuous-delivery-commit',gitline(200,130,1.4,B,R))
stage('continuous-delivery-test',icard(90,60,130,140,None,gear(155,130,42,"#5d7a99"))+flask(290,70,1,G)+ok(330,70,24))
stage('continuous-delivery-publish',pkg(70,80,130)+seal(195,85,24)+arrow(220,130,270,130,R,9)+f'<rect x="285" y="60" width="70" height="140" rx="10" fill="#fff" stroke="{B}" stroke-width="6"/>'+''.join(f'<rect x="297" y="{74+k*42}" width="46" height="30" rx="6" fill="{c}"/>' for k,c in enumerate((OR,BL,LG))))
stage('continuous-delivery-release',button(200,120,95))
print('ok')