import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
AL='#8fd16a'
def alien(x,y,s=1):
    o=f'<path d="M{x-40*s:.0f} {y-80*s:.0f} L{x-60*s:.0f} {y-130*s:.0f} M{x+40*s:.0f} {y-80*s:.0f} L{x+60*s:.0f} {y-130*s:.0f}" {st(6*s,B)}/>'
    o+=f'<circle cx="{x-60*s:.0f}" cy="{y-134*s:.0f}" r="{10*s:.0f}" fill="{Y}"/><circle cx="{x+60*s:.0f}" cy="{y-134*s:.0f}" r="{10*s:.0f}" fill="{Y}"/>'
    o+=f'<path d="M{x-55*s:.0f} {y+140*s:.0f} Q{x-60*s:.0f} {y+40*s:.0f} {x} {y+40*s:.0f} Q{x+60*s:.0f} {y+40*s:.0f} {x+55*s:.0f} {y+140*s:.0f}Z" fill="{AL}" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    o+=f'<ellipse cx="{x}" cy="{y-20*s:.0f}" rx="{75*s:.0f}" ry="{70*s:.0f}" fill="{AL}" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    o+=''.join(f'<ellipse cx="{x+d*28*s:.0f}" cy="{y-25*s:.0f}" rx="{14*s:.0f}" ry="{20*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{4*s:.0f}"/><circle cx="{x+d*28*s+3*s:.0f}" cy="{y-20*s:.0f}" r="{8*s:.0f}" fill="{B}"/>' for d in (-1,1))
    o+=f'<path d="M{x-18*s:.0f} {y+12*s:.0f} Q{x} {y+26*s:.0f} {x+18*s:.0f} {y+12*s:.0f}" {st(4*s,B)}/>'
    return o
def planet(x,y,r,c=P):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r*1.7:.0f}" ry="{r*.4:.0f}" fill="none" stroke="{Y}" stroke-width="{r*.12:.0f}" transform="rotate(-15 {x} {y})"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def bubble(x,y,w,h,s=1):
    return f'<path d="M{x} {y} H{x+w} V{y+h} H{x+w*.35:.0f} L{x+w*.2:.0f} {y+h+40*s:.0f} L{x+w*.22:.0f} {y+h} H{x} Z" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}" stroke-linejoin="round" filter="url(#sh)"/>'
H=planet(1060,250,55,P)+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{Y}"/>' for x,y in ((480,220),(560,300),(1150,420),(960,180),(700,200)))
H+=alien(1010,600,1.3)+person(560,640,2.0,SKIN[1])
H+=bubble(520,250,340,170)+heart(590,330,.9,R)+building(690,330,.8,B)+person(790,320,.7,SKIN[2])
header('why-do-we-exist-illustration',H)
stage('why-do-we-exist-question',planet(170,130,50,P)+qmark(290,130,1.4,B))
stage('why-do-we-exist-reflect',person(150,160,1.1,SKIN[0])+note(230,60,60,60,Y,-5,0)+note(280,110,60,60,PK,4,0))
cards=''.join(f'<rect x="{110+k*65}" y="{60+(k%2)*14}" width="58" height="84" rx="8" fill="{c}" stroke="{B}" stroke-width="4" transform="rotate({[-8,-3,3,8][k]} {139+k*65} {102})"/>' for k,c in enumerate((BL,Y,PK,G)))
fitstage('why-do-we-exist-create',cards+person(150,200,.7,SKIN[1])+person(250,200,.7,SKIN[2]))
stage('why-do-we-exist-present',person(130,160,1.1,SKIN[3])+f'<rect x="200" y="50" width="140" height="110" rx="8" fill="#fff" stroke="{B}" stroke-width="6"/>'+heart(270,105,.6,R)+f'<path d="M270 160 V210 M240 210 H300" {st(6,B)}/>')
P_=''.join(f'<rect x="{200+k*170}" y="{110+(k%2)*30}" width="140" height="200" rx="14" fill="{c}" stroke="{B}" stroke-width="6" filter="url(#sh)" transform="rotate({[-6,-2,3,7,-4][k]} {270+k*170} 210)"/>' for k,c in enumerate((BL,Y,PK,G,"#c9b8f0")))
P_+=''.join(planet(270+k*170,210,30,"#fff") if k==0 else '' for k in range(5))+heart(440,230,.9,"#fff")+building(610,240,.8,"#fff")+person(780,230,.8,"#fff")+rocket(950,220,.8,"#fff")
P_+=person(330,560,1.5,SKIN[0])+person(520,580,1.5,SKIN[1])+person(720,570,1.5,SKIN[2])+person(900,560,1.5,SKIN[3])
panel('why-do-we-exist-story',P_)
print('ok')
