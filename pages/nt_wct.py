import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def patho(x,y,s=1):
    o=''
    for k,(dx,dy) in enumerate(((-60,-40),(60,-40),(0,60))):
        o+=person(x+dx*s,y+dy*s,.7*s,SKIN[k])
    o+=f'<path d="M{x-30*s:.0f} {y-40*s:.0f} H{x+30*s:.0f}" stroke="{R}" stroke-width="{5*s:.0f}" stroke-dasharray="{8*s:.0f} {8*s:.0f}"/>'+cross(x,y-40*s,.6*s,R,6*s)
    o+=f'<path d="M{x-40*s:.0f} {y+10*s:.0f} L{x-15*s:.0f} {y+40*s:.0f}" stroke="{R}" stroke-width="{5*s:.0f}" stroke-dasharray="{8*s:.0f} {8*s:.0f}"/>'
    return o
def bureau(x,y,s=1):
    o=''
    for k,dx in enumerate((-70,0,70)):
        o+=f'<rect x="{x+dx*s-30*s:.0f}" y="{y-70*s:.0f}" width="{60*s:.0f}" height="{140*s:.0f}" rx="{6*s:.0f}" fill="none" stroke="{B}" stroke-width="{5*s:.0f}"/>'+person(x+dx*s,y-10*s,.55*s,SKIN[k])
    o+=f'<path d="M{x-35*s:.0f} {y+40*s:.0f} H{x+35*s:.0f}" stroke="{Y}" stroke-width="{6*s:.0f}" stroke-dasharray="{6*s:.0f} {8*s:.0f}"/>'
    return o
def gener(x,y,s=1):
    pts=((-60,-40),(60,-40),(0,60))
    o=''
    for i in range(3):
        for j in range(i+1,3):
            (a,b),(c,d)=pts[i],pts[j]
            o+=f'<path d="M{x+a*s:.0f} {y+b*s:.0f} L{x+c*s:.0f} {y+d*s:.0f}" {st(6*s,G)}/>'
    for k,(dx,dy) in enumerate(pts): o+=person(x+dx*s,y+dy*s,.7*s,SKIN[k])
    return o
H=patho(540,480,1.3)+bureau(800,480,1.1)+gener(1060,480,1.3)
H+=f'<path d="M470 730 H1130" {st(10,"#9aa7b5")}/><path d="M1110 715 L1132 730 L1110 745" {st(10,"#9aa7b5")}/>'
H+=''.join(f'<circle cx="{x}" cy="730" r="16" fill="{c}"/>' for x,c in ((540,R),(800,Y),(1060,G)))
header('westrums-cultural-typology-assessment-illustration',H)
stage('westrums-cultural-typology-assessment-pathological',patho(200,105,1.1))
stage('westrums-cultural-typology-assessment-bureaucratic',bureau(200,130,1.0))
stage('westrums-cultural-typology-assessment-generative',gener(200,105,1.1))
# survey panel
P_=f'<rect x="150" y="70" width="900" height="660" rx="16" fill="#fff" stroke="{B}" stroke-width="6" filter="url(#sh)"/>'
cols=[R,OR,Y,'#a8d08d',G]
import random; random.seed(7)
for r in range(6):
    y=140+r*100
    P_+=f'<rect x="200" y="{y-12}" width="{260+random.randint(-40,60)}" height="22" rx="6" fill="#c7d3df"/>'
    pick=random.choice([2,3,3,4,4,1])
    for c in range(5):
        cx=620+c*90
        P_+=f'<circle cx="{cx}" cy="{y}" r="26" fill="{cols[c] if c==pick else "#fff"}" stroke="{cols[c]}" stroke-width="6"/>'
panel('westrums-cultural-typology-assessment-survey',P_)
print('ok')
