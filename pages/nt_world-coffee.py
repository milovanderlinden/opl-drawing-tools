# World Café: the header, three café tables (paper tablecloths with doodles and coffee cups) with people round them and
# dashed arrows for people moving between tables; the rotation panel, each table's host marked with a yellow star; the
# stages Space, Question, Rounds and Harvest (our sticky notes on a board). Icons from Material Design Icons: coffee,
# star-solid, user, question-mark. Run from the website root. An SVG that already exists in svg/ is kept: delete it
# to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
rnd=random.Random(3)
def cup(x,y,s=1,c=B): return icon('coffee',round(x,1),round(y,1),round(44*s,1),c)
def table(x,y,r,s=1,n=4,host=None,skins=(0,1,2,3)):
    o=''
    for k in range(n):
        a=2*math.pi*k/n-math.pi/2+.4
        px=x+(r+30*s)*math.cos(a); py=y+(r+30*s)*math.sin(a)*.8
        if py<y: o+=person(px,py+18*s,.75*s,SKIN[skins[k%4]])
    o+=f'<ellipse cx="{x}" cy="{y}" rx="{r:.0f}" ry="{r*.62:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    o+=f'<path d="M{x-r*.45:.0f} {y-r*.18:.0f} q{r*.15:.0f} {-r*.15:.0f} {r*.3:.0f} 0 t{r*.3:.0f} 0" {st(4*s,R)}/><path d="M{x-r*.1:.0f} {y+r*.2:.0f} h{r*.4:.0f}" {st(4*s,BL)}/><circle cx="{x+r*.45:.0f}" cy="{y-r*.05:.0f}" r="{r*.1:.0f}" fill="none" stroke="{G}" stroke-width="{4*s:.0f}"/>'
    o+=cup(x-r*.55,y+r*.18,s)+cup(x+r*.35,y-r*.28,s*.9)
    for k in range(n):
        a=2*math.pi*k/n-math.pi/2+.4
        px=x+(r+30*s)*math.cos(a); py=y+(r+30*s)*math.sin(a)*.8
        if py>=y: o+=person(px,py+18*s,.75*s,SKIN[skins[k%4]])
    if host: o+=icon('star-solid',x,round(y-r*.62-70*s,1),round(44*s,1),Y)   # the table host, who stays
    return o
def harrow(x1,y1,x2,y2,s=1,c=R):
    """A dashed curved arrow from x1 y1 over to x2 y2, with the arrow head marker: people moving to another table."""
    mx=(x1+x2)/2; my=min(y1,y2)-60*s
    return curve(f'M{x1} {y1} Q{mx:.0f} {my:.0f} {x2} {y2}',c,round(6*s,1)).replace('/>',f' stroke-dasharray="{14*s:.0f} {10*s:.0f}"/>',1)
H=table(610,420,130,1.0)+table(990,420,130,1.0,skins=(2,3,0,1))+table(800,690,120,1.0,skins=(1,0,3,2))
H+=harrow(700,300,900,300,1.0)+harrow(1060,560,880,620,1.0,BL)
header('world-coffee-illustration',safe(H,1.3,800,500))
P_=table(260,300,140,1.1,host=True)+table(930,300,140,1.1,host=True,skins=(2,3,0,1))+table(600,540,130,1.1,host=True,skins=(1,0,3,2))
P_+=harrow(380,160,800,160,1.1)+harrow(1000,470,750,540,1.1,BL)+harrow(450,580,220,450,1.1,G)
panel('world-coffee-rotation',P_)
stage('world-coffee-space',table(200,120,90,.6))
stage('world-coffee-question',qmark(200,130,1.8,B)+cup(300,170,1.6))
stage('world-coffee-rounds',f'<ellipse cx="110" cy="190" rx="60" ry="30" fill="#fff" stroke="{B}" stroke-width="5"/><ellipse cx="290" cy="190" rx="60" ry="30" fill="#fff" stroke="{B}" stroke-width="5"/>'+harrow(110,160,290,160,1.4))   # the arrow over the tables
stage('world-coffee-harvest',f'<rect x="130" y="30" width="140" height="170" rx="8" fill="#fff" stroke="{B}" stroke-width="6"/><path d="M200 200 V240 M160 240 H240" {st(6,B)}/>'+''.join(sticky(round(168+(k%2)*60+rnd.uniform(-3,3),1),round(65+(k//2)*50+rnd.uniform(-3,3),1),[Y,PK,BL,G,OR,Y][k],round(rnd.uniform(-6,6),1),rnd.choice((2,3)),46,40) for k in range(6)))
