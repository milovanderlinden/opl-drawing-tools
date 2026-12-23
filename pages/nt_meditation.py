import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; HT="#e8577a"; GLOW="#ffd36b"
def heart(x,y,s=1,c=HT): return f'<path d="M{x} {y+28*s:.0f} C{x-50*s:.0f} {y-6*s:.0f} {x-30*s:.0f} {y-42*s:.0f} {x} {y-18*s:.0f} C{x+30*s:.0f} {y-42*s:.0f} {x+50*s:.0f} {y-6*s:.0f} {x} {y+28*s:.0f}Z" fill="{c}"/>'
def sitter(x,y,s=1,c="#7c4dff"):
    # seated cross-legged figure, y = seat line
    return (f'<ellipse cx="{x}" cy="{y:.0f}" rx="{95*s:.0f}" ry="{26*s:.0f}" fill="{c}" opacity=".85"/>'
      f'<path d="M{x-50*s:.0f} {y-10*s:.0f} Q{x-56*s:.0f} {y-110*s:.0f} {x} {y-118*s:.0f} Q{x+56*s:.0f} {y-110*s:.0f} {x+50*s:.0f} {y-10*s:.0f}Z" fill="{c}"/>'
      f'<path d="M{x-46*s:.0f} {y-96*s:.0f} Q{x-90*s:.0f} {y-50*s:.0f} {x-70*s:.0f} {y-12*s:.0f} M{x+46*s:.0f} {y-96*s:.0f} Q{x+90*s:.0f} {y-50*s:.0f} {x+70*s:.0f} {y-12*s:.0f}" {st(20*s,c)}/>'
      f'<circle cx="{x-70*s:.0f}" cy="{y-12*s:.0f}" r="{12*s:.0f}" fill="{c}"/><circle cx="{x+70*s:.0f}" cy="{y-12*s:.0f}" r="{12*s:.0f}" fill="{c}"/>'
      f'<circle cx="{x}" cy="{y-158*s:.0f}" r="{36*s:.0f}" fill="{c}"/>')
def rings(x,y,rs,c=GLOW): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="10" opacity="{.75-k*.18:.2f}"/>' for k,r in enumerate(rs))
def cloud(x,y,s=1,c="#9aa7b5"): return f'<path d="M{x-40*s:.0f} {y+14*s:.0f} a{22*s:.0f} {22*s:.0f} 0 0 1 {8*s:.0f} {-40*s:.0f} a{28*s:.0f} {28*s:.0f} 0 0 1 {52*s:.0f} {-8*s:.0f} a{20*s:.0f} {20*s:.0f} 0 0 1 {22*s:.0f} {48*s:.0f}Z" fill="{c}"/>'
# header: a seated person with warm rings spreading out to the team
o=rings(800,470,(150,220,290))
o+=sitter(800,560,1.15)+heart(800,455,.75)
for x,y,c in ((520,640,"#ec6624"),(1080,640,"#2f9e44"),(560,360,"#1f6fd1"),(1040,360,"#d6334a")): o+=person(x,y,.85,c)
header('meditation-illustration',safe(o,1.1,800,490))
# panel: choose three colleagues before you start
o=sitter(600,640,1.4)+f'<circle cx="600" cy="300" r="190" fill="#f3f0ff"/>'
o=f'<circle cx="600" cy="300" r="220" fill="#ebe5ff"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ebe5ff"/>' for x,y,r in ((700,548,28),(668,594,16)))
for x,c,extra in ((450,"#2f9e44",'heart'),(600,"#9aa7b5",''),(750,"#ec6624",'cloud')):
    o+=person(x,400,1.1,c)
    if extra=='heart': o+=heart(x,235,.7)
    if extra=='cloud': o+=cloud(x,240,.9)
    if not extra: o+=f'<circle cx="{x}" cy="235" r="20" fill="#c7d3df"/>'
o+=sitter(600,760,1.0)
panel('meditation-choose',o)
# stages: self, friend, neutral, difficult, everyone
fitstage('meditation-self', rings(200,140,(80,108))+person(200,195,1.0,"#7c4dff")+heart(200,62,.7))
fitstage('meditation-friend', person(150,200,1.0,"#7c4dff")+person(270,200,1.0,"#2f9e44")+heart(210,95,.8))
fitstage('meditation-neutral', person(150,200,1.0,"#7c4dff")+person(270,200,1.0,"#9aa7b5")+heart(210,95,.8))
fitstage('meditation-difficult', person(150,200,1.0,"#7c4dff")+person(270,200,1.0,"#ec6624")+cloud(300,85,.6)+heart(210,95,.8))
fitstage('meditation-everyone', rings(200,160,(84,114))+''.join(person(x,205,.7,c) for x,c in ((110,"#ec6624"),(160,"#2f9e44"),(210,"#7c4dff"),(260,"#9aa7b5"),(310,"#1f6fd1")))+heart(210,95,.8))
print('ok')
