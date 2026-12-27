# Example Mapping: the header, the map (the yellow story, blue rules, green examples and red questions), the
# feedback and three amigos panels, and the stages Story, Rules, Examples, Questions and Vote. The cards are our
# sticky notes, placed and turned at random; the icons are Material Design Icons (content-cut, thumbs-up,
# thumbs-down, user) and the timer is timer-25. Run from the website root. An SVG that already exists in svg/ is
# kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
YS="#ffe14d"; BR="#8fd3f4"; GE="#a8e6a1"; RQ="#f4a3a3"; D="#2b3a4a"
import random
rnd=random.Random(1)
def c(x,y,col,w=120,h=76,r=None):
    """A card on the map: our sticky note (lib.sticky) h tall and a little wider, its place, turn and writing at random."""
    j=h*.06
    return sticky(round(x+rnd.uniform(-j,j),1),round(y+rnd.uniform(-j,j),1),col,round(rnd.uniform(-5,5) if r is None else r,1),
                  rnd.choice((2,3,4)),round(h*1.12,1),h)
def emap(x0,y0,s,cols,q=0,qx=None):
    o=c(x0,y0,YS,130*s,80*s)
    n=len(cols); W=140*s
    for i,k in enumerate(cols):
        x=x0+(i-(n-1)/2)*W
        o+=c(x,y0+100*s,BR,124*s,80*s)
        for j in range(k): o+=c(x,y0+190*s+j*86*s,GE,116*s,72*s)
    for j in range(q): o+=c((qx if qx else x0+(n/2+.9)*W)+j*16*s,y0-20*s+j*58*s,RQ,120*s,72*s)
    return o
# header
o=emap(720,290,1.1,[2,1,2,1],3,qx=1085)
header('example-mapping-illustration',o)
# map panel (main, bigger)
o=emap(520,110,1.4,[2,1,2,1],0)+''.join(c(1030+j*22,150+j*95,RQ,150,90) for j in range(3))
panel('example-mapping-map',o)
# feedback panel: three cards
o=card(30,120,360,560)+card(420,120,360,560)+card(810,120,360,560)
o+=emap(210,200,.55,[1,1],0)+''.join(c(130+(j%3)*80,450+(j//3)*70,RQ,70,46,(j*7)%11-5) for j in range(9))
o+=emap(600,200,.42,[1,1,1,1,1,1],0)+f'<path d="M600 420 V640" stroke="{P}" stroke-width="6" stroke-dasharray="14 10"/>'+f'<g transform="rotate(90 600 530)">'+icon('content-cut',600,530,84,D)+'</g>'
o+=emap(990,190,.55,[1,6,1],0)
panel('example-mapping-feedback',o)
# timebox panel
o=f'<ellipse cx="600" cy="560" rx="380" ry="150" fill="#e9d8b8"/>'+emap(600,470,.55,[2,1,2],2,qx=760)
o+=person(330,300,1.4,SKIN[0])+person(600,230,1.4,SKIN[1])+person(870,300,1.4,SKIN[2])
o+=timer(1060,160,25,80)
panel('example-mapping-amigos',o)
# stages
stage('example-mapping-story', c(200,130,YS,150,96))
stage('example-mapping-rules', c(200,70,YS,90,56)+''.join(c(95+k*105,160,BR,90,56) for k in range(3)))
stage('example-mapping-examples', c(200,50,YS,80,46)+''.join(c(110+k*90,110,BR,78,46) for k in range(3))+c(110,170,GE,72,42)+c(110,220,GE,72,42)+c(200,170,GE,72,42)+c(290,170,GE,72,42))
stage('example-mapping-questions', emap(160,50,.45,[2,1,1],0)+c(320,90,RQ,80,50)+c(330,150,RQ,80,50))
stage('example-mapping-vote', icon('thumbs-up',120,130,96,G)+icon('thumbs-up',205,125,96,G)+icon('thumbs-down',290,135,96,P))
