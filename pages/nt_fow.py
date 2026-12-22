import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def fly(x,y,s=1):
    o=f'<ellipse cx="{x-22*s:.0f}" cy="{y-18*s:.0f}" rx="{26*s:.0f}" ry="{14*s:.0f}" fill="#dbeefa" stroke="{B}" stroke-width="{3*s:.1f}" transform="rotate(-30 {x-22*s:.0f} {y-18*s:.0f})" opacity=".9"/>'
    o+=f'<ellipse cx="{x+22*s:.0f}" cy="{y-18*s:.0f}" rx="{26*s:.0f}" ry="{14*s:.0f}" fill="#dbeefa" stroke="{B}" stroke-width="{3*s:.1f}" transform="rotate(30 {x+22*s:.0f} {y-18*s:.0f})" opacity=".9"/>'
    o+=''.join(f'<path d="M{x} {y+6*s:.0f} L{x+sg*34*s:.0f} {y+(k*14-6)*s:.0f}" {st(3*s,D)}/>' for k in range(3) for sg in (-1,1))
    o+=f'<ellipse cx="{x}" cy="{y+10*s:.0f}" rx="{14*s:.0f}" ry="{24*s:.0f}" fill="{D}"/><circle cx="{x}" cy="{y-16*s:.0f}" r="{13*s:.0f}" fill="{D}"/><circle cx="{x-7*s:.0f}" cy="{y-20*s:.0f}" r="{6*s:.0f}" fill="{P}"/><circle cx="{x+7*s:.0f}" cy="{y-20*s:.0f}" r="{6*s:.0f}" fill="{P}"/>'
    return o
def bulb(x,y,s=1,c=Y): return f'<circle cx="{x}" cy="{y}" r="{30*s:.0f}" fill="{c}"/><rect x="{x-14*s:.0f}" y="{y+24*s:.0f}" width="{28*s:.0f}" height="{22*s:.0f}" rx="{4*s:.0f}" fill="{GR}"/>'
def notebook(x,y,s=1): return f'<rect x="{x-30*s:.0f}" y="{y-40*s:.0f}" width="{60*s:.0f}" height="{80*s:.0f}" rx="{6*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{4*s:.1f}"/>'+''.join(f'<rect x="{x-20*s:.0f}" y="{y-24*s+k*16*s:.0f}" width="{40*s:.0f}" height="{6*s:.0f}" rx="3" fill="{GR}"/>' for k in range(4))
# header
o=f'<ellipse cx="760" cy="640" rx="300" ry="110" fill="#e9d8b8"/>'
for k,(x,y) in enumerate(((560,520),(700,470),(860,470),(980,540))): o+=person(x,y,1.25,SKIN[k%len(SKIN)])
o+=speech(640,330,1.0,"#fff",B)+f'<g filter="url(#sh)">'+bulb(900,320,1.2)+'</g>'
o+=fly(1110,330,1.4)+notebook(1110,470,.9)
header('fly-on-the-wall-illustration',o)
# idea killing panel: left - idea cut off; right - ideas grow
o=card(60,120,500,560)+card(640,120,500,560)
o+=group(310,420,SKIN[0],1.5)+f'<g filter="url(#sh)">'+bulb(310,250,1.4,"#e3e9ef")+'</g>'+person(160,470,1.2,SKIN[2])+f'<path d="M220 240 L400 160 M220 160 L400 240" {st(12,P)}/>'
o+=group(890,420,SKIN[1],1.5)+f'<g filter="url(#sh)">'+bulb(800,240,1.2)+bulb(890,200,1.4)+bulb(980,240,1.2)+'</g>'+fly(1060,520,1.0)
panel('fly-on-the-wall-ideas',o)
# stages
stage('fly-on-the-wall-outline', person(110,80,1.0,SKIN[1])+speech(190,70,.7,"#fff",B)+group(290,120,SKIN[0],1.0))
stage('fly-on-the-wall-questions', group(150,110,SKIN[0],1.1)+qmark(270,90,1.1,B)+qmark(320,110,.8,B))
stage('fly-on-the-wall-discuss', group(160,110,SKIN[2],1.1)+bulb(160,40,.7)+fly(300,90,.8)+notebook(300,185,.6))
stage('fly-on-the-wall-respond', fly(110,100,.8)+speech(200,80,.7,"#fff",B)+group(300,120,SKIN[1],1.0))
print('ok')
