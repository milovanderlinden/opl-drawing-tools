import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; BR="#8a5a2b"
def cup(x,y,s=1,c="#fff",edge=BR):
    o=f'<path d="M{x-40*s:.0f} {y-30*s:.0f} H{x+40*s:.0f} V{y+20*s:.0f} Q{x+40*s:.0f} {y+50*s:.0f} {x+10*s:.0f} {y+50*s:.0f} H{x-10*s:.0f} Q{x-40*s:.0f} {y+50*s:.0f} {x-40*s:.0f} {y+20*s:.0f}Z" fill="{c}" stroke="{edge}" stroke-width="{7*s:.1f}"/>'
    o+=f'<path d="M{x+40*s:.0f} {y-14*s:.0f} Q{x+68*s:.0f} {y-14*s:.0f} {x+64*s:.0f} {y+8*s:.0f} Q{x+60*s:.0f} {y+26*s:.0f} {x+40*s:.0f} {y+24*s:.0f}" {st(7*s,edge)}/>'
    o+=f'<ellipse cx="{x}" cy="{y-30*s:.0f}" rx="{36*s:.0f}" ry="{8*s:.0f}" fill="#c69060"/>'
    o+=''.join(f'<path d="M{x+dx*s:.0f} {y-48*s:.0f} q{-8*s:.0f} {-12*s:.0f} 0 {-24*s:.0f} q{8*s:.0f} {-12*s:.0f} 0 {-24*s:.0f}" {st(5*s,GR)}/>' for dx in (-14,14))
    return o
def bubble(x,y,s=1,c=B):
    return f'<ellipse cx="{x}" cy="{y}" rx="{80*s:.0f}" ry="{58*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{6*s:.1f}"/><circle cx="{x-60*s:.0f}" cy="{y+72*s:.0f}" r="{12*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{5*s:.1f}"/><circle cx="{x-80*s:.0f}" cy="{y+100*s:.0f}" r="{7*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{4*s:.1f}"/>'
def table(x,y,w,s=1): return f'<rect x="{x-w/2:.0f}" y="{y:.0f}" width="{w:.0f}" height="{18*s:.0f}" rx="{6*s:.0f}" fill="{BR}"/><path d="M{x} {y+18*s:.0f} V{y+150*s:.0f} M{x-60*s:.0f} {y+150*s:.0f} H{x+60*s:.0f}" {st(12*s,BR)}/>'
def notepad(x,y,s=1): return f'<g filter="url(#sh)"><rect x="{x-40*s:.0f}" y="{y-52*s:.0f}" width="{80*s:.0f}" height="{104*s:.0f}" rx="{6*s:.0f}" fill="{Y}"/></g>'+''.join(f'<rect x="{x-28*s:.0f}" y="{y+(-34+k*20)*s:.0f}" width="{[56,44,52,36][k]*s:.0f}" height="{7*s:.0f}" rx="3" fill="#b08a00"/>' for k in range(4))+marker(x+46*s,y-10*s,.7*s)
# header: café scene: participant with phone at a table, tester with notepad, coffee cup
o=table(800,600,420,1.0)
o+=person(650,420,2.1,SKIN[2])+phone(720,500,.75)
o+=person(960,420,2.1,SKIN[0])+notepad(900,520,.9)
o+=cup(820,555,.7)
o+=bubble(580,300,.9,G)+qmark(580,298,.65,G)
header('guerilla-testing-illustration',safe(o,1.15,800,500))
# think aloud panel
o=person(380,360,2.6,SKIN[2])+phone(470,520,1.0)
o+=bubble(330,180,1.2,G)+f'<circle cx="300" cy="176" r="26" fill="{Y}"/><path d="M288 206 H312" {st(8,"#d9a400")}/>'+qmark(370,178,.7,B)
o+=person(840,360,2.6,SKIN[1])+notepad(760,540,1.1)
o+=f'<rect x="900" y="470" width="150" height="100" rx="14" fill="{D}"/><circle cx="975" cy="520" r="32" fill="#fff"/><circle cx="975" cy="520" r="18" fill="{BL}"/><rect x="930" y="452" width="40" height="22" rx="4" fill="{D}"/><circle cx="1030" cy="490" r="7" fill="{P}"/>'
panel('guerilla-testing-think-aloud',o)
# results grid
o=''
res=[[G,G,Y,G,P],[Y,P,G,Y,G],[G,G,G,Y,G]]
for c in range(3):
    x=180+c*300
    o+=f'<rect x="{x}" y="110" width="240" height="70" rx="12" fill="{["#5b7fa6",B,"#8aa0b8"][c]}"/>'+''.join(f'<circle cx="{x+90+k*30}" cy="145" r="10" fill="#fff"/>' for k in range(c+1))
    for r in range(5):
        col=res[c][r]
        o+=f'<g filter="url(#sh)"><rect x="{x}" y="{210+r*100}" width="240" height="80" rx="10" fill="#fff"/></g>'
        o+=(ok(x+50,250+r*100,26) if col==G else (bad(x+50,250+r*100,26) if col==P else f'<circle cx="{x+50}" cy="{250+r*100}" r="26" fill="{Y}"/><path d="M{x+50} {236+r*100} V{252+r*100}" {st(7,D)}/><circle cx="{x+50}" cy="{264+r*100}" r="4" fill="{D}"/>'))
        o+=f'<rect x="{x+94}" y="{238+r*100}" width="{[110,80,120,90,100][(r+c)%5]}" height="10" rx="5" fill="{GR}"/><rect x="{x+94}" y="{256+r*100}" width="{[70,96,60,84,74][(r+c)%5]}" height="10" rx="5" fill="{GR}"/>'
panel('guerilla-testing-results',o)
# stages
stage('guerilla-testing-prepare', doc(100,70,1.0)+phone(280,130,.8))
stage('guerilla-testing-location', cup(170,150,1.0)+building(290,130,1.0,"#5b7fa6"))
stage('guerilla-testing-approach', person(140,70,1.0,SKIN[0])+person(270,70,1.0,SKIN[2])+speech(205,60,.6,"#fff",G))
stage('guerilla-testing-observe', person(170,80,1.0,SKIN[2])+phone(225,160,.5)+bubble(290,80,.5,G)+qmark(290,78,.5,G))
stage('guerilla-testing-capture', ''.join((ok if c==G else bad)(130+k*70,90+j*70,22) if c!=Y else f'<circle cx="{130+k*70}" cy="{90+j*70}" r="22" fill="{Y}"/>' for k in range(3) for j,c in enumerate([[G,Y],[G,P],[Y,G]][k]))+notepad(330,130,.8))
stage('guerilla-testing-thank', person(140,70,1.0,SKIN[2])+cup(260,140,.9)+thumb(340,110,True,.6,G))
print('ok')
