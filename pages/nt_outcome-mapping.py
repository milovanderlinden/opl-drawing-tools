import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
def target(x,y,r,c=R): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{cc}"/>' for f,cc in ((1,c),(.66,"#fff"),(.33,c)))
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def rock(x,y,s=1): return f'<path d="M{x-30*s:.0f} {y+18*s:.0f} L{x-22*s:.0f} {y-10*s:.0f} L{x-4*s:.0f} {y-22*s:.0f} L{x+20*s:.0f} {y-14*s:.0f} L{x+30*s:.0f} {y+18*s:.0f}Z" fill="#9aa7b5"/>'
def steps(x,y,s=1): return ''.join(f'<ellipse cx="{x-18*s+k*14*s:.0f}" cy="{y+(10 if k%2 else -6)*s-k*4*s:.0f}" rx="{6*s:.0f}" ry="{10*s:.0f}" fill="{B}" transform="rotate(30 {x-18*s+k*14*s:.0f} {y})"/>' for k in range(4))
COLS=[("#b5dc8a",lambda x,y,s:target(x,y,28*s)),("#c6e8a0",lambda x,y,s:star(x,y,28*s,OR)),("#8fd8d2",lambda x,y,s:rock(x,y,s)),("#9ad3f0",lambda x,y,s:steps(x,y,s))]
def omap(x0,y0,dx,s=1,n=(1,4,3,3)):
    o=''
    for k,(c,ic) in enumerate(COLS):
        x=x0+k*dx
        o+=f'<circle cx="{x}" cy="{y0}" r="{52*s:.0f}" fill="#fff"/>'+ic(x,y0,1.35*s)
        for j in range(n[k]): o+=note(round(x-42*s),round(y0+70*s+j*96*s),round(84*s),round(84*s),c,(j*5+k*3)%9-4)
        if k<3: o+=arrow(round(x+62*s),y0,round(x+dx-62*s),y0,"#9aa7b5",round(6*s))
    return o
header('outcome-mapping-illustration',safe(omap(485,270,210,1.25,(1,3,3,2)),1.0,800,500))
# discovery panel: five kinds of notes, then grouped by theme
KC=[LG,PK,Y,"#9ad3f0","#c3a6e8"]
o=''
for k,c in enumerate(KC):
    x=90+k*110
    o+=f'<rect x="{x-40}" y="80" width="80" height="18" rx="9" fill="{c}"/>'
    for j in range((3,2,2,3,2)[k]): o+=note(x-34,130+j*110+(k%2)*30,68,68,c,(j*7+k)%9-4)
o+=f'<path d="M640 100 V700" {st(4,"#dbe3ec")}/>'+arrow(660,400,720,400,"#9aa7b5",7)
clusters=[(860,220,[LG,LG,"#9ad3f0"]),(1060,230,[PK,PK,Y]),(880,560,[Y,"#c3a6e8","#c3a6e8"]),(1070,560,[PK,"#9ad3f0"])]
for cx,cy,cs in clusters:
    o+=f'<ellipse cx="{cx}" cy="{cy}" rx="110" ry="120" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="12 10"/>'
    for j,c in enumerate(cs): o+=note(cx-70+(j%2)*72,cy-80+(j//2)*80,64,64,c,(j*5)%7-3)
panel('outcome-mapping-discovery',o)
stage('outcome-mapping-discover', ''.join(note(60+k*62,60+(k%2)*60,54,54,KC[k],(k*5)%9-4) for k in range(5)))
stage('outcome-mapping-target', target(200,130,70))
stage('outcome-mapping-benefits', star(200,130,70,OR))
stage('outcome-mapping-obstacles', rock(200,140,2.6))
stage('outcome-mapping-next-steps', steps(200,130,2.6))
print('ok')

# The example outcome map: four columns of our sticky notes with their words (text_sticky), outcome, benefits,
# obstacles and next steps, with arrows between the headings, in vector (2026-12-28).
COLS_=[("Outcome",LG,["Deliver 2x faster","Maintain quality"]),
       ("Benefits","#d9f2b4",["Faster Feedback","Faster Response","Faster Pivots","Customer Sat","Better data"]),
       ("Obstacles","#7fdcd0",["Context switching","Technical Debt","Maintenance / Ops Obligations","Lack of visibility"]),
       ("Next Steps",BL,["Value Stream Mapping","IC survey","Stakeholder interviews","Cross-Team Pairing"])]
o=''
for k,(h,c,notes) in enumerate(COLS_):
    x=230+k*380
    o+=allowed_text(x,120,h,34,B,True)
    if k<3: o+=arrow(x+120,108,x+260,108,"#8aa0b8",ARROW_PN)
    o+=''.join(text_sticky(x,230+i*150,c,n,160,24,(-2,1,-1,2,0)[i]) for i,n in enumerate(notes))
panel('outcome-mapping-example',o,1600,1000)
