import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
PC=[Y,"#9b8cf2",BL,PK]
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+24*s:.0f} C{x-40*s:.0f} {y-4*s:.0f} {x-24*s:.0f} {y-34*s:.0f} {x} {y-14*s:.0f} C{x+24*s:.0f} {y-34*s:.0f} {x+40*s:.0f} {y-4*s:.0f} {x} {y+24*s:.0f}Z" fill="{c}"/>'
def doc2(x,y,s=1,c=B,lines=4):
    w,h=120*s,160*s
    o=f'<g filter="url(#sh)"><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{10*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{6*s:.1f}"/></g>'
    return o+''.join(f'<rect x="{x-w*.32:.0f}" y="{y-h*.34+k*h*.16:.0f}" width="{w*(.64 if k%2==0 else .46):.0f}" height="{h*.06:.0f}" rx="3" fill="{GR}"/>' for k in range(lines))
# header: parties around relational contract
o=''
for k in range(4):
    a=math.radians(-135+k*90); x=800+270*math.cos(a); y=500+230*math.sin(a)
    o+=f'<path d="M800 500 L{x:.0f} {y:.0f}" stroke="{GR}" stroke-width="8"/>'
for k in range(4):
    a=math.radians(-135+k*90); x=800+270*math.cos(a); y=500+230*math.sin(a)
    o+=f'<g filter="url(#sh)"><circle cx="{x:.0f}" cy="{y:.0f}" r="78" fill="{PC[k]}"/></g>'+group(x,y-22,"#fff",.85)
o+=doc2(800,500,1.3)+heart(800,520,1.1)+seal(850,570,30)
header('formal-relational-contract-illustration',o)
# transactional vs relational
o=card(60,120,500,560)+card(640,120,500,560)
o+=doc2(310,330,1.4)+''.join(f'<ellipse cx="{230+k*50}" cy="{560-0}" rx="30" ry="12" fill="{Y}" stroke="#d9a400" stroke-width="3"/>' for k in range(4))+person(150,500,1.0,SKIN[0])+person(470,500,1.0,SKIN[2])+f'<path d="M190 520 H430" stroke="{GR}" stroke-width="6" stroke-dasharray="12 10"/>'
for k in range(4):
    a=math.radians(-90+k*90); x=890+170*math.cos(a); y=420+170*math.sin(a)
    o+=f'<path d="M890 420 L{x:.0f} {y:.0f}" {st(6,GR)}/><circle cx="{x:.0f}" cy="{y:.0f}" r="52" fill="{PC[k]}"/>'+group(x,y-16,"#fff",.6)
o+=f'<path d="M{890-170} 420 A170 170 0 0 1 {890+170} 420 A170 170 0 0 1 {890-170} 420" fill="none" stroke="{GR}" stroke-width="5" stroke-dasharray="14 10"/>'
o+=f'<g filter="url(#sh)"><circle cx="890" cy="420" r="62" fill="#fff"/></g>'+heart(890,425,1.4)
panel('formal-relational-contract-relational',o)
# final canvas
o=f'<g filter="url(#sh)"><rect x="40" y="60" width="1120" height="680" rx="14" fill="#fff"/></g>'
rows=[("#3949ab",3),("#26c6da",3),("#12a38a",6),("#c0ca33",3),("#9ccc65",4)]
for k,(c,n) in enumerate(rows):
    y=90+k*128
    o+=f'<rect x="230" y="{y}" width="700" height="34" rx="6" fill="{c}"/>'+''.join(f'<rect x="{250+j*110}" y="{y+46}" width="88" height="62" rx="4" fill="{[Y,OR,Y,"#fff3a0",OR,Y][j]}"/>' for j in range(n))
o+=''.join(f'<rect x="{70+(j%2)*70}" y="{100+(j//2)*70}" width="58" height="58" rx="6" fill="{PC[j]}"/>' for j in range(4))
o+=f'<rect x="960" y="90" width="170" height="620" rx="10" fill="#eef1f5"/>'+doc2(1045,280,.8)+seal(1045,520,50)
panel('formal-relational-contract-canvas',o)
# stages
stage('formal-relational-contract-social', doc2(200,130,.9)+seal(250,180,26))
stage('formal-relational-contract-trust', person(130,90,1.0,SKIN[0])+person(270,90,1.0,SKIN[2])+heart(200,120,1.3))
stage('formal-relational-contract-vision', flag(200,130,.9,G)+f'<path d="M80 200 H320" {st(6,GR)}/>')
stage('formal-relational-contract-principles', ''.join(f'<circle cx="{110+(k%3)*90}" cy="{85+(k//3)*90}" r="34" fill="{[B,G,R,Y,BL,PK][k]}"/>' for k in range(6)))
stage('formal-relational-contract-terms', doc2(200,130,.9,B,5)+check(260,170,1.2,G,8))
stage('formal-relational-contract-governance', group(150,100,SKIN[1],1.1)+gear(280,140,42,B))
stage('formal-relational-contract-canvas-step', f'<rect x="90" y="40" width="220" height="180" rx="10" fill="#fff"/>'+''.join(f'<rect x="125" y="{55+k*32}" width="140" height="20" rx="4" fill="{c}"/>' for k,(c,_) in enumerate(rows))+f'<rect x="275" y="55" width="25" height="150" rx="4" fill="#eef1f5"/>')
print('ok')
