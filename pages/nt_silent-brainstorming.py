import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
NC=[Y,PK,LG,BL,OR]
def hush(x,y,s=1): return speech(x,y,s,"#fff",B)+f'<path d="M{x-56*s:.0f} {y+40*s:.0f} L{x+56*s:.0f} {y-44*s:.0f}" {st(8*s,P)}/>'
import random
def writer(x,y,c,s=1,seed=1):
    random.seed(seed)
    return person(x,y,s,c)+''.join(note(round(x-66*s+k*46*s),round(y+95*s+random.uniform(-6,6)*s),round(42*s),round(40*s),NC[(seed+k)%5],random.choice([-6,-3,3,6])) for k in range(3))
o=f'<ellipse cx="800" cy="640" rx="330" ry="110" fill="#d8c3a0"/>'
o+=writer(560,520,SKIN[2],1.0,1)+writer(720,480,R,1.0,2)+writer(880,480,SKIN[0],1.0,3)+writer(1040,520,OR,1.0,4)
o+=hush(800,300,1.3)+ptimer(1080,320,46,.35)
header('silent-brainstorming-illustration',safe(o,1.12,800,490))
stage('silent-brainstorming-question',card(70,60,260,120)+qmark(140,135,.8,B)+''.join(f'<rect x="190" y="{95+k*28}" width="{[110,80,100][k]}" height="12" rx="6" fill="#c7d3df"/>' for k in range(3)))
stage('silent-brainstorming-materials',''.join(f'<rect x="{80+k*20}" y="{70-k*8}" width="110" height="110" rx="6" fill="{NC[k]}"/>' for k in range(3))+marker(280,175,1.0))
stage('silent-brainstorming-write',writer(150,90,SKIN[2],.9,5)+hush(300,80,.7)+ptimer(320,190,28,.5))
stage('silent-brainstorming-quantity',''.join(note(40+(k%6)*55,40+(k//6)*62,46,44,NC[k%5],[-5,3,-2,4,-4,2][k%6]) for k in range(18)))
stage('silent-brainstorming-share',f'<rect x="60" y="20" width="280" height="200" rx="10" fill="#fff"/>'+''.join(note(80+(k%5)*52,40+(k//5)*54,42,40,NC[k%5],[-3,2,-2,3][k%4]) for k in range(15))+person(360,190,.6,SKIN[0]))
# panel: next steps
o=''
import random; random.seed(9)
for g,(gx,gy) in enumerate(((140,160),(460,160),(780,160))):
    o+=f'<ellipse cx="{gx+110}" cy="{gy+120}" rx="160" ry="140" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="14 10"/>'
    for k in range(4):
        o+=note(gx+(k%2)*110+20,gy+(k//2)*110+20,90,86,NC[g],random.choice([-4,-2,2,4]))
    for d in range([5,2,3][g]): o+=f'<circle cx="{gx+60+d*30}" cy="{gy-30}" r="13" fill="{R}"/>'
o+=group(600,640,SKIN[2],1.6)+speech(780,560,1.2,"#fff",B)+speech(430,580,1.0,"#fff",B)
panel('silent-brainstorming-next',o)
print('ok')
