import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def table(x,y,w): return f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="8" fill="#c9a27a"/><path d="M{x+30} {y+26} V{y+130} M{x+w-30} {y+26} V{y+130}" {st(12,"#a8835e")}/>'
def pad(x,y,s=1): return f'<rect x="{x}" y="{y}" width="{70*s:.0f}" height="{90*s:.0f}" rx="{6*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{4*s:.0f}"/>'+''.join(f'<rect x="{x+12*s:.0f}" y="{y+(18+k*18)*s:.0f}" width="{[44,34,40][k]*s:.0f}" height="{6*s:.0f}" rx="3" fill="#9aa7b5"/>' for k in range(3))
# header
o=table(560,640,480)
o+=person(600,470,2.2,SKIN[1])+person(1000,470,2.2,SKIN[3])+person(800,430,1.5,SKIN[0])
o+=pad(780,590,.7)
o+=speech(600,290,2.0,"#fff",B)+qmark(600,290,.65,R)
o+=f'<g transform="translate(2000,0) scale(-1,1)">'+speech(1000,270,2.0,"#fff",B)+'</g>'+''.join(f'<rect x="{948}" y="{238+k*22}" width="{[100,70,86][k]}" height="11" rx="5" fill="#9aa7b5"/>' for k in range(3))
header('stakeholders-interview-illustration',safe(o,1.0,800,480))
# stages
def rings(cx,cy,R0): return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{R0*k/3:.0f}" fill="{["#f3d9a6","#d8ecc4","#d6e8f5"][k-1]}" stroke="#fff" stroke-width="4"/>' for k in (3,2,1))
s1=f'<circle cx="200" cy="130" r="90" fill="#fff" stroke="{R}" stroke-width="12"/><circle cx="200" cy="130" r="52" fill="none" stroke="{R}" stroke-width="12"/><circle cx="200" cy="130" r="16" fill="{R}"/>'+person(320,110,.9,SKIN[2])
s2=rings(200,130,100)+''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x,y,c in ((200,130,SKIN[2]),(160,100,SKIN[1]),(250,150,SKIN[1]),(130,190,SKIN[3]),(280,70,SKIN[3])))
s3=note(70,50,90,74,Y,-4,0)+qmark(115,80,.6,B)+note(170,60,90,74,PK,3,0)+qmark(215,92,.6,B)+note(120,140,90,74,LG,2,0)+qmark(165,172,.6,B)+note(240,140,90,74,BL,-3,0)+qmark(285,172,.6,B)
s4=f'<rect x="80" y="50" width="150" height="150" rx="12" fill="#fff" filter="url(#sh)"/><rect x="80" y="50" width="150" height="36" rx="12" fill="{R}"/><rect x="80" y="70" width="150" height="16" fill="{R}"/>'+''.join(f'<rect x="{96+(k%4)*32}" y="{100+(k//4)*30}" width="22" height="18" rx="4" fill="{G if k==5 else "#c7d3df"}"/>' for k in range(12))+ptimer(300,140,50,.75)
for n,b in (('outcome',s1),('map',s2),('questions',s3),('logistics',s4)): stage('stakeholders-interview-'+n,b)
# panel: three lenses
o=''
lens=[(220,180,SKIN[2],'user'),(220,400,G,'biz'),(220,620,BL,'tech')]
for x,y,c,k in lens:
    o+=f'<circle cx="{x}" cy="{y}" r="80" fill="#fff" filter="url(#sh)"/>'
    if k=='user': o+=person(x,y-30,1.0,SKIN[2])
    if k=='biz': o+=chart(x,y,1.0,G) if False else f'<path d="M{x-50} {y+40} H{x+50}" {st(6,B)}/>'+''.join(f'<rect x="{x-40+j*30}" y="{y+40-h}" width="20" height="{h}" rx="4" fill="{G}"/>' for j,h in enumerate((30,55,80)))
    if k=='tech': o+=gear(x,y,46,BL)
    o+=f'<path d="M{x+90} {y} Q{(x+600)/2} {y} 520 400" fill="none" stroke="#c7d3df" stroke-width="10" stroke-linecap="round"/>'
o+=person(560,370,1.3,SKIN[1])+person(700,370,1.3,SKIN[3])+speech(560,220,1.4,"#fff",B)+qmark(560,222,.45,R)
o+=f'<path d="M780 420 H880" {st(9,B)}/><path d="M862 400 L884 420 L862 440" {st(9,B)}/>'
o+=note(900,260,120,96,Y,-3,3)+note(1010,330,120,96,LG,4,3)+note(920,400,120,96,PK,2,3)
panel('stakeholders-interview-lenses',o)
print('ok')
