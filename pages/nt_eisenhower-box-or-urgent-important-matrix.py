# Eisenhower Box (Urgent-Important Matrix): the header, the example and four stages, with MDI symbols and our
# stickies. The four quadrants, each with a symbol on a white disc with a shadow: do (a flame, MDI fire-alert),
# schedule (MDI calendar), delegate (MDI account-arrow-right) and delete (MDI trash-can). The header, on our board: the
# matrix. The example: four of our stickies with a bug, a map, an envelope and a phone (MDI bug, map, email, phone),
# our arrow, and the same stickies sorted into the matrix. The stages: list (our stickies with writing), draw (the
# empty matrix and a marker), ask (two questions: urgent, MDI clock, and important, MDI bullseye) and act (the matrix).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
QC=("#fde0d6","#dbe8f6","#fff1c9","#e9edf2")   # do, schedule, delegate, delete
SYM=(('fire-alert',R),('calendar',B),('account-arrow-right',SKIN[2]),('trash-can',"#8aa0b8"))
def disc(x,y,r,c="#fff"): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{c}"/></g>'
def sym(k,x,y,r):
    """The symbol of quadrant k on a white disc of radius r with a shadow."""
    n,c=SYM[k]; return disc(x,y,r)+icon(n,x,y,r*1.25,c)
def matrix(x,y,w,h,g=16,r=None,icons=True):
    """The matrix as on 4Ls Retrospective: a white board w by h from x y, with four quadrants in their light colours,
    g apart, and each quadrant's symbol on a white disc of radius r at its top left. Returns the board and the top
    left corners and size of the quadrants."""
    o=card(x,y,w,h,"#fff",20); cw,ch=(w-3*g)/2,(h-3*g)/2; r=r or min(cw,ch)*.19; qs=[]
    for k in range(4):
        qx,qy=x+g+(k%2)*(cw+g),y+g+(k//2)*(ch+g); qs.append((qx,qy))
        o+=f'<rect x="{_n(qx)}" y="{_n(qy)}" width="{_n(cw)}" height="{_n(ch)}" rx="{_n(min(cw,ch)*.05)}" fill="{QC[k]}"/>'
        if icons: o+=sym(k,qx+r*1.4,qy+r*1.4,r)
    return o,qs,cw,ch
TASKS=(('bug',B),('map',G),('email',B),('phone',SKIN[2]))
def task(k,x,y,w=120,rot=0):
    """A task: one of our stickies, w wide (100:84), with a symbol on it."""
    n,c=TASKS[k]; return f'<g transform="rotate({rot} {_n(x)} {_n(y)})">'+sticky(x,y,Y,0,0,w,w*.84)+icon(n,x,y,w*.5,c)+'</g>'
# header: the matrix as the square board of 4Ls Retrospective, with our stickies in each quadrant
import random; rnd=random.Random(5)
o,qs,cw,ch=matrix(430,200,740,600,r=52)
for k,(qx,qy) in enumerate(qs):
    n=(3,3,2,2)[k]
    for j in range(n):
        nx=qx+cw/2+(j-(n-1)/2)*80+rnd.uniform(-5,5); ny=qy+188+rnd.uniform(-12,12)
        o+=sticky(nx,ny,Y,rnd.uniform(-7,7),rnd.choice((2,3,4)),NOTE,NOTE)
header('eisenhower-box-or-urgent-important-matrix-illustration',o)
# example: the tasks, sorted into the matrix
o=''.join(task(k,x,y,120,r) for k,(x,y,r) in enumerate(((120,250,-6),(215,330,5),(120,450,4),(215,540,-5))))
o+=arrow(300,400,400,400,R,ARROW_PN)
m,qs,cw,ch=matrix(430,80,720,640,r=40); o+=m
for k,(qx,qy) in enumerate(qs): o+=task(k,qx+cw/2+30,qy+ch/2+15,130,(k*5)%9-4)
panel('eisenhower-box-or-urgent-important-matrix-example',o)
# stages
S='eisenhower-box-or-urgent-important-matrix-'
stage(S+'list',''.join(sticky(130+(k%3)*70,85+(k//3)*90,Y,(-5,3,-2,4,-4,2)[k],(2,3,4,3,2,3)[k],62,52) for k in range(6)))
stage(S+'draw',matrix(105,30,200,200,g=8,icons=False)[0]+pencil(262,180,135,.5))
stage(S+'ask',disc(130,130,62)+icon('clock',130,130,80,R)+disc(275,130,62)+icon('bullseye',275,130,80,B))
stage(S+'act',matrix(100,25,210,210,g=8,r=21)[0])
