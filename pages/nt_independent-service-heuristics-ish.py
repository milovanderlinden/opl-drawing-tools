# Independent Service Heuristics (ISH): the header and the answers panel, a table on our board with a purple sticky
# note per candidate stream and a green, yellow or red note per question; the SaaS panel, a package and a hand with a coin in a
# cloud with customers; the stages Find candidates, Cluster, Ask the questions (clipboard with a help-circle) and Count.
# Our sticky notes, never stretched; icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
GR="#c7d3df"; OR2="#ec6624"; PU="#a7a3e8"; RD="#f4a3a3"
rnd=random.Random(12)
def snote(x,y,c,w,h,lines=None,turn=3):
    """Our sticky note w by h centred at x y, a little turned, with writing: random 2, 3 or 4 lines, or none when small."""
    if lines is None: lines=rnd.choice((2,3,4)) if w>=60 else 0
    return sticky(x,y,c,rnd.uniform(-turn,turn),lines,w,h)
def grid(x,y,w,h,rows,cols,seed=1,s=1,card_=False,lines=None):
    """The answers table at x y, w by h: a purple note for each stream (row), then a note per question (column),
    green when the answer is yes, yellow or red otherwise; the notes square, so they don't look stretched."""
    r_=random.Random(seed); o=card(x,y,w,h,"#fff",10*s) if card_ else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff"/>'
    cw=w/(cols+1.4); lw=w-cw*cols; rh=h/rows; n=min(cw,rh)*.72   # the stream column a little wider than a question column
    for r in range(rows):
        yy=y+r*rh
        if r: o+=f'<path d="M{x} {_n(yy)} H{x+w}" {st(2*s,GR)}/>'
        o+=snote(x+lw/2,yy+rh/2,PU,n,n,lines,turn=3)   # the stream: a regular note, as big as the answers
        for c in range(cols):
            p=r_.random()
            col=LG if p<[.8,.6,.45,.85][r%4] else (Y if p<.92 else RD)
            o+=snote(x+lw+c*cw+cw/2,yy+rh/2,col,n,n,lines,turn=4)
    for c in range(cols+1): o+=f'<path d="M{_n(x+lw+c*cw)} {y} V{y+h}" {st(2*s,GR)}/>'
    return o
# header, the table on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)+grid(265,225,1070,550,4,10,3,1.4)
header('independent-service-heuristics-ish-illustration',o)
# saas panel: a package and coins in a cloud, with customers below and a tick
o=icon('cloud',600,330,620,BL)+icon('package-variant-closed',540,350,170,OR2)+f'<circle cx="700" cy="360" r="72" fill="#fff"/>'+icon('hand-coin',700,360,110,"#d9a400")
o+=''.join(person(x,610,1.1,c) for x,c in ((380,SKIN[0]),(520,SKIN[1]),(660,SKIN[2]),(800,SKIN[0])))
o+=ok(1000,250,40)
panel('independent-service-heuristics-ish-saas',o)
# answers panel
panel('independent-service-heuristics-ish-answers',grid(60,140,1080,540,4,10,3,1.4,True))
# stages
stage('independent-service-heuristics-ish-candidates', ''.join(snote(110+(k%4)*60,90+(k//4)*72,PU,52,48,2,8) for k in range(8)))
stage('independent-service-heuristics-ish-cluster', f'<ellipse cx="140" cy="130" rx="80" ry="70" fill="none" stroke="{GR}" stroke-width="5" stroke-dasharray="10 8"/><ellipse cx="275" cy="130" rx="70" ry="60" fill="none" stroke="{GR}" stroke-width="5" stroke-dasharray="10 8"/>'+''.join(snote(x,y,PU,56,48,2,6) for x,y in ((118,108),(165,148),(275,130))))
stage('independent-service-heuristics-ish-questions', icon('clipboard-text',185,135,170,B)+f'<circle cx="262" cy="70" r="26" fill="#fff"/>'+icon('help-circle-solid',262,70,62,P))
stage('independent-service-heuristics-ish-count', grid(50,40,300,180,2,5,5,.6,True,2))
