import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
def heart(x,y,s=1,c=PK): return f'<path d="M{x} {y+14*s:.0f} C{x-26*s:.0f} {y-4*s:.0f} {x-16*s:.0f} {y-24*s:.0f} {x} {y-10*s:.0f} C{x+16*s:.0f} {y-24*s:.0f} {x+26*s:.0f} {y-4*s:.0f} {x} {y+14*s:.0f}Z" fill="{c}"/>'
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y-6*s:.0f}" r="{22*s:.0f}" fill="{Y}"/><rect x="{x-9*s:.0f}" y="{y+14*s:.0f}" width="{18*s:.0f}" height="{14*s:.0f}" rx="{3*s:.0f}" fill="#9aa7b5"/>'
def decision(x,y,r): return diamond(x,y,r,G)+check(x,y,r/40,"#fff",max(4,r/7))
# header: paths from people around converge on one decision
o=''
pts=[(470,320),(450,560),(560,740),(1130,330),(1150,580),(1040,750),(800,230)]
for k,(x,y) in enumerate(pts):
    mx=(x+800)/2+((k%2)*2-1)*60; my=(y+500)/2+((k%3)-1)*50
    o+=f'<path d="M{x} {y} Q{mx:.0f} {my:.0f} 800 500" {st(6,"#9aa7b5")} stroke-dasharray="14 10"/>'
for k,(x,y) in enumerate(pts): o+=person(x,y-30,.9,SKIN[k%len(SKIN)])
o+=decision(800,500,95)
header('open-decision-framework-illustration',safe(o,1.0,800,490))
# panel: transparent, inclusive, customer-centric
o=''
for k,x in enumerate((200,600,1000)):
    o+=f'<circle cx="{x}" cy="330" r="150" fill="{("#e6eef6","#e8f4dc","#fde6ea")[k]}"/>'
o+=f'<rect x="120" y="250" width="160" height="160" rx="10" fill="#fff" stroke="{B}" stroke-width="8"/><path d="M200 250 V410 M120 330 H280" {st(6,B)}/>'+doc(200,330,1.0) if False else f'<rect x="110" y="240" width="180" height="180" rx="12" fill="#fff" fill-opacity=".6" stroke="{B}" stroke-width="8"/><path d="M200 240 V420 M110 330 H290" {st(6,B)}/>'+qmark(160,290,.6,P)+bulb(245,290,.8)+check(160,380,1,G)+f'<path d="M225 380 H270" {st(8,"#9aa7b5")}/>'
o+=group(600,300,SKIN[0],2.2)+''.join(speech(x,y,.7,"#fff",c) for x,y,c in ((500,210,B),(700,200,G)))
o+=person(1000,300,2.0,SKIN[2])+heart(1080,220,2.2)
panel('open-decision-framework-open-decision',o,1200,560)
stage('open-decision-framework-ideation', bulb(150,140,2.2)+f'<path d="M230 60 H330 V200 H230Z" fill="#fff" stroke="{B}" stroke-width="5"/>'+''.join(f'<rect x="246" y="{84+j*26}" width="{68-j*12}" height="10" rx="5" fill="#9aa7b5"/>' for j in range(4)))
stage('open-decision-framework-research', mag(150,120,48,B)+speech(270,80,.8,"#fff",G)+speech(310,170,.7,"#fff",B))
stage('open-decision-framework-design', gear(150,130,52,B,9,"#e6eef6")+flask(290,135,1.0,G))
stage('open-decision-framework-launch', rocket(150,130,1.4,OR)+f'<path d="M320 130 A50 50 0 1 1 300 90" {st(8,B)}/><path d="M286 76 L302 92 L286 106" {st(8,B)}/>')
print('ok')
