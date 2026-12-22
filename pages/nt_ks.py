import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; SH="#f5a524"; LE="#7cc4f2"; DONE="#8bc34a"; NEXT="#2196f3"; DIS="#f0532d"; NAVY="#26355e"; DOT="#d6177a"
def note(x,y,c,w=60,h=44): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def book(x,y,s=1,c=B): return f'<path d="M{x} {y} Q{x-60*s} {y-24*s} {x-120*s} {y-6*s} V{y+90*s} Q{x-60*s} {y+70*s} {x} {y+96*s}Z" fill="{c}"/><path d="M{x} {y} Q{x+60*s} {y-24*s} {x+120*s} {y-6*s} V{y+90*s} Q{x+60*s} {y+70*s} {x} {y+96*s}Z" fill="{c}" opacity=".8"/>'
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{34*s}" fill="{Y}" stroke="#d9a400" stroke-width="{5*s}"/><rect x="{x-13*s}" y="{y+30*s}" width="{26*s}" height="{18*s}" rx="4" fill="#9aa7b5"/>'
# header: two people exchanging, book with arrow to bulb, circle of exchange
o=person(540,520,1.8,SKIN[1])+person(1060,520,1.8,SKIN[2])
o+=book(800,230,1.0,B)
o+=f'<path d="M620 430 Q800 300 980 430" fill="none" stroke="{G}" stroke-width="12" stroke-linecap="round"/><path d="M966 404 L990 444 L944 440z" fill="{G}"/>'
o+=f'<path d="M960 640 Q800 780 640 640" fill="none" stroke="#ec6624" stroke-width="12" stroke-linecap="round"/><path d="M652 668 L628 628 L674 632z" fill="#ec6624"/>'
o+=bulb(800,700,1.4)
header('knowledge-sharing-illustration',o)
# board panel
o=f'<rect x="40" y="60" width="1120" height="680" rx="16" fill="#f4f6f9"/>'
cols=6; cw=120; x0=80
for i in range(cols):
    x=x0+i*cw
    o+=f'<circle cx="{x+cw/2:.0f}" cy="105" r="24" fill="{SKIN[i%4]}"/>'
    o+=f'<rect x="{x}" y="140" width="{cw-6}" height="160" fill="{SH if i%2==0 else "#f7c46a"}"/><rect x="{x}" y="300" width="{cw-6}" height="160" fill="{LE if i%2==0 else "#a9d8f6"}"/>'
for (i,j,c) in ((0,0,Y),(0,1,Y),(1,0,Y),(2,0,Y),(3,1,Y),(4,0,Y),(5,0,Y)): o+=note(x0+i*cw+22,160+j*62,c,70,46)
for (i,j) in ((0,0),(1,0),(1,1),(2,0),(3,0),(4,1),(5,0)): o+=note(x0+i*cw+22,320+j*62,"#fff",70,46)
for (i,j,n) in ((1,0,3),(1,1,2),(3,0,4),(4,1,1)):
    for k in range(n): o+=f'<circle cx="{x0+i*cw+30+k*16}" cy="{360+j*62}" r="7" fill="{DOT}"/>'
o+=''.join(f'<circle cx="{x0+40+k*30}" cy="495" r="12" fill="{DOT}"/>' for k in range(4))
# lanes
o+=f'<rect x="80" y="530" width="230" height="150" rx="6" fill="{DONE}"/><rect x="320" y="530" width="476" height="150" rx="6" fill="{NEXT}"/>'
o+=note(110,560,"#fff",70,46)+note(200,600,"#fff",70,46)+note(350,570,"#fff",70,46)+note(560,580,"#fff",70,46)
o+=f'<path d="M80 710 H790" {st(6,DIS)}/><path d="M780 696 L804 710 L780 724z" fill="{DIS}"/>'
o+=f'<rect x="850" y="140" width="270" height="540" rx="6" fill="{DIS}"/>'
for k in range(4): o+=note(880+(k%2)*110,180+k*110,"#fff",80,52)
panel('knowledge-sharing-board',o)
# stages
stage('knowledge-sharing-share', person(110,90,1.0,SKIN[1])+f'<rect x="200" y="40" width="150" height="90" fill="{SH}"/>'+note(230,60,Y,80,50))
stage('knowledge-sharing-learn', person(110,90,1.0,SKIN[1])+f'<rect x="200" y="120" width="150" height="90" fill="{LE}"/>'+note(230,140,"#fff",80,50)+qmark(300,70,.6,B))
stage('knowledge-sharing-match', note(150,80,"#fff",120,90)+f'<circle cx="250" cy="90" r="22" fill="{SKIN[2]}"/>'+person(320,130,.8,SKIN[2]))
stage('knowledge-sharing-group', note(70,60,"#fff",70,50)+note(90,140,"#fff",70,50)+arrow(180,130,230,130,G,9)+note(260,70,"#fff",70,50)+note(270,90,"#fff",70,50)+note(280,110,"#fff",70,50))
stage('knowledge-sharing-vote', note(150,70,"#fff",110,90)+''.join(f'<circle cx="{175+k*30}" cy="190" r="12" fill="{DOT}"/>' for k in range(4)))
stage('knowledge-sharing-next', f'<rect x="60" y="150" width="120" height="80" rx="6" fill="{DONE}"/><rect x="190" y="150" width="150" height="80" rx="6" fill="{NEXT}"/>'+note(230,40,"#fff",70,50)+arrow(265,100,265,165,D,8))
print('ok')
