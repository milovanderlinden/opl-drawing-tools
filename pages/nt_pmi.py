import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RED="#d9483b"
def plus(x,y,r=34): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{G}"/><path d="M{x-r*.5:.0f} {y} H{x+r*.5:.0f} M{x} {y-r*.5:.0f} V{y+r*.5:.0f}" {st(r/4,"#fff")}/>'
def minus(x,y,r=34): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}"/><path d="M{x-r*.5:.0f} {y} H{x+r*.5:.0f}" {st(r/4,"#fff")}/>'
def intr(x,y,r=34): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}"/>'+mag(x-r*.08,y-r*.08,r*.36,B)
# header: three columns
o=''
cols=[(560,plus,LG,3),(800,intr,Y,5),(1040,minus,PK,3)]
for x,ic,c,n in cols:
    o+=f'<rect x="{x-100}" y="230" width="200" height="560" rx="18" fill="#fff" opacity=".7"/>'+ic(x,290,40)
    o+=''.join(note(x-60+(k%2)*0-0,350+k*85,120,70,c,[-3,2,-2,3,-1][k]) for k in range(n))
header('pmi-retro-illustration',safe(o,1.15,800,510))
# stages
stage('pmi-retro-reflect',person(140,110,1,SKIN[2])+note(230,80,90,70,Y,4)+f'<path d="M190 70 Q210 40 240 50" {st(4,B)} stroke-dasharray="6 6"/>')
stage('pmi-retro-sort',plus(90,60,24)+intr(200,60,24)+minus(310,60,24)+note(55,110,70,56,LG,-3)+note(165,110,70,56,Y,2)+note(165,176,70,56,Y,-2)+note(275,110,70,56,PK,3))
stage('pmi-retro-compare',person(80,120,.9,SKIN[2])+person(320,120,.9,R)+note(165,150,70,60,"#dfe7f0")+plus(110,50,22)+intr(290,50,22)+f'<path d="M130 70 L175 140 M270 70 L225 140" {st(4,B)} stroke-dasharray="6 6"/>')
# panel: peace board
cx,cy,r=600,400,300
o=f'<circle cx="{cx}" cy="{cy}" r="{r+30}" fill="none" stroke="{R}" stroke-width="40"/>'
a=math.radians(45); bx=r*math.sin(a); by=r*math.cos(a)
o+=f'<path d="M{cx} {cy-r} V{cy+r} M{cx} {cy} L{cx-bx:.0f} {cy+by:.0f} M{cx} {cy} L{cx+bx:.0f} {cy+by:.0f}" {st(36,R)}/>'
import random; random.seed(4)
def scatter(pts,c,w=64):
    return ''.join(note(x-w//2,y-w//2,w,w,c,random.choice([-4,-2,2,4])) for x,y in pts)
o+=scatter([(420,230),(500,250),(380,320),(470,330),(400,410)],LG)
o+=scatter([(700,230),(780,260),(730,330),(810,350)],PK)
o+=scatter([(532,550),(548,640),(668,550),(652,640)],Y,56)
o+=plus(140,180,44)+minus(1060,180,44)+intr(600,30+0,0) if False else plus(170,200,44)+minus(1030,200,44)+intr(600,760-0,0)
o+=f'<circle cx="980" cy="700" r="56" fill="{Y}"/>'+mag(976,696,20,B)
o+=f'<path d="M920 690 Q820 690 690 650" {st(5,B)} stroke-dasharray="10 8"/>'
panel('pmi-retro-peace-board',o)
print('ok')
