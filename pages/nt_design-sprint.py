import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
# header: a week of five days, ending with a user test
o=''
for i in range(5):
    o+=f'<circle cx="{560+i*120}" cy="250" r="26" fill="{[BL,Y,G,OR,R][i]}"/>'
o+=f'<path d="M586 250 H654 M706 250 H774 M826 250 H894 M946 250 H1014" {st(6,"#9aa7b5")}/>'
for k,c in enumerate((Y,PK,BL,LG)): o+=f'<g filter="url(#sh)"><rect x="{450+(k%2)*95}" y="{370+(k//2)*95}" width="80" height="80" rx="4" fill="{c}" transform="rotate({(k%3)-1} {490+(k%2)*95} {410+(k//2)*95})"/></g>'
o+=arrow(650,460,710,460,"#9aa7b5",10)+phone(800,460,1.5)+arrow(890,460,950,460,R,11)
o+=person(1040,450,1.3,SKIN[2])+speech(1110,360,1.0)+check(1110,355,1.1,G,8)
header('design-sprint-illustration',o)
# five phases (redraw of the GV sketch)
o=''
cols=[BL,Y,G,OR,R]
for i in range(5):
    x=30+i*232
    o+=f'<g filter="url(#sh)"><path d="M{x} 150 H{x+190} L{x+225} 400 L{x+190} 650 H{x} L{x+35} 400Z" fill="#fff"/></g><path d="M{x+10} 150 H{x+180}" {st(16,cols[i])}/>'
    cx=x+112
    ic=[mapicon(cx,400,1.15),
        f'<g transform="translate({cx-60} 340)"><rect width="120" height="120" rx="6" fill="#fff" stroke="{B}" stroke-width="6"/>'+''.join(f'<rect x="{12+(k%2)*54}" y="{12+(k//2)*54}" width="42" height="42" rx="3" fill="none" stroke="#9aa7b5" stroke-width="4"/>' for k in range(4))+f'</g>'+marker(cx+60,470,.7),
        ''.join(f'<rect x="{cx-70+k*50}" y="360" width="40" height="80" rx="4" fill="#fff" stroke="{B}" stroke-width="5"/>' for k in range(3))+ok(cx-50,345,20),
        hammer(cx,410,1.3),
        person(cx-25,380,1.0,SKIN[2])+speech(cx+40,330,.8)]
    o+=ic[i]
panel('design-sprint-phases',o)
# remote sprint: board with notes + video grid
o=f'<rect x="20" y="80" width="1160" height="640" rx="24" fill="#1e2b3a"/><rect x="50" y="110" width="680" height="520" rx="12" fill="#eef4fb"/>'
for k,(x,y,c,r) in enumerate([(90,150,Y,-4),(300,130,BL,3),(510,160,Y,-2),(120,380,LG,2),(330,360,Y,-3),(540,390,BL,4)]):
    o+=f'<g transform="rotate({r} {x+85} {y+85})"><rect x="{x}" y="{y}" width="170" height="170" fill="{c}" stroke="#1e2b3a" stroke-width="5"/><rect x="{x+20}" y="{y+25}" width="70" height="18" rx="9" fill="#1e2b3a" opacity=".7"/>'+''.join(f'<rect x="{x+20}" y="{y+65+j*28}" width="{[130,110,120][j]}" height="14" rx="7" fill="#1e2b3a" opacity=".35"/>' for j in range(3))+'</g>'
for k in range(6):
    x=760+(k%2)*200; y=110+(k//2)*175
    o+=f'<rect x="{x}" y="{y}" width="185" height="160" rx="10" fill="{["#5d7a99","#8fd3f4","#b8e08a","#ffb489","#f7a8b8","#ffd166"][k]}"/>'+person(x+92,y+55,.95,"#fff")
o+=''.join(f'<circle cx="{330+k*100}" cy="680" r="28" fill="{"#c2410c" if k==1 else "#fff"}"/>' for k in range(3))
panel('design-sprint-remote',o)
# stages per day
stage('design-sprint-monday',mapicon(140,130,1.2)+f'<g transform="translate(240 70)"><rect width="120" height="120" rx="6" fill="#fff" stroke="{B}" stroke-width="6"/>'+''.join(f'<rect x="{12+(k%2)*54}" y="{12+(k//2)*54}" width="42" height="42" rx="3" fill="none" stroke="#9aa7b5" stroke-width="4"/>' for k in range(4))+'</g>')
stage('design-sprint-tuesday',''.join(f'<rect x="{70+k*95}" y="70" width="80" height="130" rx="6" fill="#fff" stroke="{B}" stroke-width="6"/>' for k in range(3))+''.join(f'<circle cx="{110+k*95}" cy="{110+j*30}" r="11" fill="{R}"/>' for k,n in enumerate((1,3,1)) for j in range(n))+ok(300,70,22))
stage('design-sprint-wednesday',phone(170,130,1.2)+hammer(290,120,1.0))
stage('design-sprint-thursday',person(130,110,1.1,SKIN[1])+phone(220,140,.7)+person(300,110,1.1,SKIN[2])+speech(330,50,.6))
stage('design-sprint-friday',screen(140,50,200,140)+spark(165,75,150,90,[.2,.4,.35,.8],G)+person(90,120,1.0,SKIN[0])+''.join(person(180+k*80,210,.55,SKIN[k+1]) for k in range(3)))
print('ok')