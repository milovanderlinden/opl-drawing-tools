import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y-6*s:.0f}" r="{18*s:.0f}" fill="{Y}"/><rect x="{x-8*s:.0f}" y="{y+10*s:.0f}" width="{16*s:.0f}" height="{12*s:.0f}" rx="{3*s:.0f}" fill="#9aa7b5"/>'
def target(x,y,r,c=R): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{cc}"/>' for f,cc in ((1,c),(.66,"#fff"),(.33,c)))
def cal(x,y,s=1): return f'<rect x="{x-20*s:.0f}" y="{y-18*s:.0f}" width="{40*s:.0f}" height="{38*s:.0f}" rx="{5*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{3*s:.0f}"/><rect x="{x-20*s:.0f}" y="{y-18*s:.0f}" width="{40*s:.0f}" height="{10*s:.0f}" fill="{P}"/>'
ICONS=[lambda x,y,s:qmark(x,y,.7*s,P), lambda x,y,s:target(x,y,22*s), lambda x,y,s:bulb(x,y,s), lambda x,y,s:group(x,y-14*s,SKIN[0],.55*s),
       lambda x,y,s:star(x,y,22*s), lambda x,y,s:excl(x,y,18*s,OR), lambda x,y,s:cal(x,y,s), lambda x,y,s:person(x,y-16*s,.5*s,SKIN[2]), lambda x,y,s:f'<path d="M{x-20*s:.0f} {y} H{x+18*s:.0f}" {st(6*s,G)}/><path d="M{x+6*s:.0f} {y-12*s:.0f} L{x+20*s:.0f} {y} L{x+6*s:.0f} {y+12*s:.0f}" {st(6*s,G)}/>']
def page(x,y,w,h,s=1,lines=True):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#fff"/></g><rect x="{x+w*.08:.0f}" y="{y+h*.05:.0f}" width="{w*.5:.0f}" height="{h*.04:.0f}" rx="{h*.02:.0f}" fill="{D}"/>'
    cw=(w*.84)/3; ch=(h*.8)/3
    for k in range(9):
        cx=x+w*.08+(k%3)*cw; cy=y+h*.14+(k//3)*ch
        o+=f'<rect x="{cx+4:.0f}" y="{cy+4:.0f}" width="{cw-8:.0f}" height="{ch-8:.0f}" rx="{8*s:.0f}" fill="#f2f5f8"/>'
        o+=ICONS[k](round(cx+cw*.28),round(cy+ch*.4),s)
        if lines: o+=''.join(f'<rect x="{cx+cw*.5:.0f}" y="{cy+ch*(.25+j*.18):.0f}" width="{cw*(.38-j*.08):.0f}" height="{max(4,ch*.06):.0f}" rx="3" fill="#c7d3df"/>' for j in range(3))
    return o
o=page(610,200,380,500,.9)+group(500,600,SKIN[0],1.5)+group(1100,600,SKIN[2],1.5)+thumb(500,430,True,1.5,G)+thumb(1100,430,True,1.5,G)
header('one-pager-illustration',safe(o,1.0,800,480))
panel('one-pager-template',page(150,40,900,720,1.6))
stage('one-pager-purpose', target(200,130,70))
stage('one-pager-audience', group(200,100,SKIN[1],1.5))
stage('one-pager-content', page(130,20,140,220,.35,False))
stage('one-pager-visuals', ''.join(f'<rect x="{110+j*46}" y="{200-h}" width="34" height="{h}" rx="5" fill="{(B,G,OR,B)[j]}"/>' for j,h in enumerate((60,100,80,130)))+f'<circle cx="320" cy="110" r="40" fill="{Y}"/><path d="M320 110 V70 A40 40 0 0 1 356 128Z" fill="{OR}"/>')
stage('one-pager-review', page(70,30,120,190,.3,False)+speech(260,100,.9,"#fff",G)+person(300,180,.6,SKIN[3]))
stage('one-pager-update', page(140,30,120,190,.3,False)+f'<path d="M310 130 A50 50 0 1 1 290 90" {st(8,B)}/><path d="M276 76 L292 92 L276 106" {st(8,B)}/>')
print('ok')
