import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; SOIL="#c9a27a"; BR="#8a5a3c"
def qbub(x,y,r,c=B): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'+qmark(x,y,r/40,"#fff")
# header: plant with roots
o=f'<rect x="420" y="420" width="760" height="410" rx="24" fill="{SOIL}" opacity=".45"/>'
o+=f'<path d="M800 420 V250" {st(12,G)}/><path d="M800 320 Q740 280 720 330 Q760 350 800 320Z" fill="{G}"/><path d="M800 280 Q870 240 890 290 Q850 310 800 280Z" fill="#a7a7a7"/>'
o+=f'<path d="M800 420 C800 500 760 540 700 590 M800 420 C810 520 860 560 900 640 C920 690 880 740 800 780" {st(10,BR)}/>'
for k,(x,y) in enumerate(((800,460),(860,560),(905,650),(880,730))):
    o+=qbub(x,y,40,B)
o+=f'<circle cx="800" cy="775" r="52" fill="{R}"/>'+f'<circle cx="800" cy="780" r="16" fill="#fff"/>'
header('five-whys-5-whys-illustration',o)
# car example stages
stage('five-whys-5-whys-car', f'<path d="M90 160 L110 110 Q120 90 145 90 H255 Q280 90 290 110 L310 160 V190 H90Z" fill="{B}"/><circle cx="140" cy="195" r="24" fill="{D}"/><circle cx="260" cy="195" r="24" fill="{D}"/><rect x="130" y="102" width="60" height="40" rx="6" fill="#dbe6f0"/><rect x="210" y="102" width="60" height="40" rx="6" fill="#dbe6f0"/>'+bad(320,70,24))
stage('five-whys-5-whys-battery', f'<rect x="120" y="80" width="160" height="110" rx="12" fill="{D}"/><rect x="145" y="62" width="30" height="20" fill="{D}"/><rect x="225" y="62" width="30" height="20" fill="{D}"/><rect x="140" y="160" width="30" height="16" rx="3" fill="{P}"/>'+''.join(f'<rect x="{180+k*34}" y="160" width="26" height="16" rx="3" fill="#4b5a6b"/>' for k in range(3)))
stage('five-whys-5-whys-alternator', gear(200,130,70,"#9aa7b5")+bad(270,70,24))
stage('five-whys-5-whys-belt', f'<path d="M110 130 A50 50 0 0 1 200 100" {st(14,D)}/><path d="M220 105 A50 50 0 0 1 290 130 A50 50 0 0 1 200 180 H180" {st(14,D)}/><path d="M196 90 L206 112 L214 96" {st(5,P)}/>')
stage('five-whys-5-whys-maintenance', f'<rect x="110" y="60" width="150" height="140" rx="12" fill="#fff" stroke="{B}" stroke-width="7"/><rect x="110" y="60" width="150" height="32" rx="10" fill="{B}"/>'+''.join(f'<rect x="{126+(k%4)*32}" y="{104+(k//4)*30}" width="22" height="20" fill="{GR}"/>' for k in range(12))+f'<circle cx="290" cy="170" r="40" fill="{R}"/><circle cx="290" cy="170" r="14" fill="#fff"/>')
# hardware store chain panel
xs=[130,365,600,835,1070]
o=''.join(f'<g filter="url(#sh)"><circle cx="{x}" cy="400" r="100" fill="#fff"/></g>' for x in xs)
o+=''.join(arrow(x+105,400,x+130,400,R,8) for x in xs[:-1])
x=xs[0]; o+=f'<rect x="{x-60}" y="{370}" width="90" height="50" rx="10" fill="{R}"/><rect x="{x+30}" y="388" width="40" height="14" fill="{D}"/><rect x="{x-50}" y="420" width="34" height="50" rx="6" fill="{D}"/>'
x=xs[1]; o+=''.join(f'<rect x="{x-60+(j%2)*30}" y="{340+j*30}" width="56" height="26" fill="#d9a35b" stroke="#fff" stroke-width="3"/>' for j in range(4))+''.join(f'<rect x="{x-4+(j%2)*30}" y="{340+j*30}" width="56" height="26" fill="#d9a35b" stroke="#fff" stroke-width="3"/>' for j in range(4))+f'<circle cx="{x}" cy="400" r="20" fill="{D}"/>'
x=xs[2]; o+=f'<path d="M{x-70} 360 C{x-20} 360 {x-40} 440 {x+10} 440 S{x+50} 360 {x+70} 360" {st(10,B)}/><rect x="{x+60}" y="350" width="24" height="20" rx="4" fill="{D}"/>'
x=xs[3]; o+=f'<circle cx="{x}" cy="400" r="58" fill="{BL}"/><ellipse cx="{x}" cy="400" rx="24" ry="58" fill="none" stroke="{B}" stroke-width="6"/><path d="M{x-58} 400 H{x+58} M{x-48} 370 H{x+48} M{x-48} 430 H{x+48}" {st(6,B)}/>'
x=xs[4]; o+=''.join(f'<path d="M{x-r} {420-r*.4:.0f} A{r} {r} 0 0 1 {x+r} {420-r*.4:.0f}" {st(10,B)}/>' for r in (30,55,80))+f'<circle cx="{x}" cy="440" r="10" fill="{B}"/>'+bad(x+60,470,28)
o+=''.join(qbub(x,230,30,B) for x in xs[1:])
o+=f'<circle cx="{xs[4]}" cy="600" r="44" fill="{R}"/><circle cx="{xs[4]}" cy="600" r="16" fill="#fff"/>'
panel('five-whys-5-whys-hardware',o)
# process not people
o=card(80,150,460,500)+card(660,150,460,500)
o+=person(310,330,1.8,SKIN[1])+f'<path d="M190 560 L430 300" {st(16,P)}/>'
o+=gear(890,380,110,B)+f'<circle cx="890" cy="380" r="150" fill="none" stroke="{G}" stroke-width="10" stroke-dasharray="20 14"/>'+mag(980,520,44,B)
panel('five-whys-5-whys-process',o)
print('ok')
