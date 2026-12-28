# Start at the End: the header, a person with a map pin at the start of a dotted path to a flag and a star at the end,
# and an arrow back from the end to the start, on our board; the stages Success (flag and star), Failure (alert),
# Questions and Assumptions (our sticky notes with writing and a help-circle or alert-circle in the corner) and
# Prioritise (sticky notes with voting dots); the board panel in four parts. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
rnd=random.Random(8)
def star(x,y,w,c="#f2b705"): return icon('star-solid',x,y,w,c)
_fc=[0]
def flag2(x,y,w,c=B,fill=G):
    """The triangle-flag (MDI flag-triangle) w wide with the foot of its pole at x y: the pole in c, the flag in fill,
    split by two clip paths at 10 of its 24 units."""
    _fc[0]+=1; k=_fc[0]; cx,cy=x+w/6,y-w*.375; sx=cx-w/2+10*w/24; t=cy-w/2-10; b=cy+w/2+10
    return (f'<clipPath id="fp{k}"><rect x="{_n(cx-w/2-10)}" y="{_n(t)}" width="{_n(sx-cx+w/2+10)}" height="{_n(b-t)}"/></clipPath>'
            f'<clipPath id="ff{k}"><rect x="{_n(sx)}" y="{_n(t)}" width="{_n(cx+w/2+10-sx)}" height="{_n(b-t)}"/></clipPath>'
            f'<g clip-path="url(#fp{k})">'+icon('triangle-flag',cx,cy,w,c)+f'</g><g clip-path="url(#ff{k})">'+icon('triangle-flag',cx,cy,w,fill)+'</g>')
def alert(x,y,w,c=R): return icon('warning-triangle',x,y,w,c)
def cnote(x,y,w,c,rot,ic,icc,lines=None):
    """Our sticky note w square centred at x y, with writing (random 2, 3 or 4 lines) and the icon ic in its top right
    corner, on a small white disc."""
    cx,cy=x+w*.38,y-w*.38
    return (sticky(x,y,c,rot,lines or rnd.choice((2,3,4)),w,w)+f'<g transform="rotate({_n(rot)} {_n(x)} {_n(y)})"><circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(w*.15)}" fill="#fff"/>'
            +icon(ic,cx,cy,round(w*.36,1),icc)+'</g>')
def vdots(x,y,n,r=9,c=R):
    """n voting dots in a row centred at x y."""
    return ''.join(f'<circle cx="{_n(x+(k-(n-1)/2)*r*2.3)}" cy="{_n(y)}" r="{r}" fill="{c}"/>' for k in range(n))
def rnote(x,y,w,h,c):
    """A sticky note with random writing, a little turned."""
    return sticky(x,y,c,rnd.uniform(-4,4),rnd.choice((2,3,4)),w,h)
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=f'<path d="M520 690 C700 690 720 560 860 560 S1000 650 1070 650" fill="none" stroke="{B}" stroke-width="12" stroke-dasharray="4 28" stroke-linecap="round"/>'
o+=person(440,560,1.7,SKIN[1])+icon('map-pin',440,410,110,G)
o+=flag2(1100,690,280,B,G)+star(1240,330,120)
o+=curve("M1040 380 C900 260 680 280 560 400",R,ARROW_HD)
header('start-at-the-end-illustration',o)
# stages
stage('start-at-the-end-success', flag2(170,235,200,B,G)+star(300,95,90))
stage('start-at-the-end-failure', alert(200,135,200))
stage('start-at-the-end-questions', cnote(135,125,105,BL,-4,'help-circle-solid',B)+cnote(265,140,105,BL,3,'help-circle-solid',B))
stage('start-at-the-end-assumptions', cnote(135,125,105,Y,-4,'warning-circle-solid',P)+cnote(265,140,105,Y,3,'warning-circle-solid',P))
stage('start-at-the-end-prioritise', ''.join(sticky(105+k*95,130,[BL,Y,BL][k],[-3,2,4][k],2,84,84)+vdots(105+k*95,158,n,7) for k,n in enumerate((3,1,2))))
# panel: the board in four parts
o=''
Q=[(100,90,G,'s'),(620,90,R,'f'),(100,430,BL,'q'),(620,430,Y,'a')]
for x,y,c,k in Q:
    o+=f'<rect x="{x}" y="{y}" width="480" height="300" rx="16" fill="#fff" filter="url(#sh)"/><rect x="{x}" y="{y}" width="480" height="20" rx="10" fill="{c}"/>'
    nc={'s':LG,'f':PK,'q':BL,'a':Y}[k]; n=4 if k in 'sf' else 3
    if k=='s': o+=flag2(x+60,y+235,110,B,G)+star(x+130,y+95,52)
    if k=='f': o+=alert(x+85,y+160,110)
    if k=='q': o+=icon('help-circle-solid',x+85,y+160,100,B)
    if k=='a': o+=icon('warning-circle-solid',x+85,y+160,100,P)
    for j in range(n):
        nx,ny=x+235+(j%2)*140,y+100+(j//2)*120
        if k in 'qa':   # voting dots on the notes, below two lines of writing
            o+=sticky(nx,ny,nc,rnd.uniform(-4,4),2,110,96)+vdots(nx,ny+26,{('q',0):1,('q',1):0,('q',2):3,('a',0):2,('a',1):1,('a',2):0}[k,j],10)
        else: o+=rnote(nx,ny,110,96,nc)
panel('start-at-the-end-board-drawing',o)

# The digital Start at the End board: steps, hints and tips, materials and the practice's picture on the left, the
# areas for success, failure, questions and assumptions, with their prompts (allowed_text, allowed_para), in vector,
# without the logo; the picture redrawn with map-marker pins and a dashed path (2026-12-28). Drawn at 800 wide, scaled 2.
IT_='font-family="DejaVu Sans" font-style="italic"'; BAR="#eef1f5"
def bar(x0,y0,x1,y1,l,fs=7.5): return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{BAR}"/>'+allowed_text((x0+x1)/2,(y0+y1)/2+fs*.36,l,fs,B,True)
o=card(8,22,784,626,rx=4)+f'<rect x="8" y="32" width="784" height="32" fill="{BAR}"/>'+allowed_text(400,53,"Discovery - Start at the end",14,B,True)
o+=bar(40,76,186,96,"Steps")
y=114
for k,s in enumerate(("Start At The End is a simple exercise to identify a set of assumptions which must be tested in order achieve a long term goal.",
                      "Add sticky notes to visualise, imagine or even sketch what success looks like for the project, and use this to define the goal of the effort. We default to 6 months",
                      "Step 3 is to imagine all the ways the project can fail and using the results, enumerate key questions and assumptions which must be examined at the start of the work")):
    o+=f'<circle cx="46" cy="{y-2}" r="4.6" fill="{B}"/>'+allowed_text(46,y,str(k+1),6,"#fff",True)+allowed_para(56,y,s,134,6.2,B,lh=1.3); y+=len(wrap(s,134,6.2))*8.06+7
o+=bar(36,y+4,190,y+26,"Hints & Tips")+icon('lightbulb',52,y+15,12,"#f2b705")
y+=42
for k,s in enumerate(("When defining what success looks like, focus on goal setting from the business perspective and identify what value or success looks like.",
                      "Think about failure and share your fears",
                      "At the end of the exercise you can review the Target outcomes of the initiative and write SMART GOALs that can become the starting point of an Impact Map or Open Decision Tree if needed.")):
    o+=allowed_text(40,y,f"{k+1}.",6.2,B,False,"start")+allowed_para(48,y,s,140,6.2,B,lh=1.3); y+=len(wrap(s,140,6.2))*8.06
o+=bar(32,392,188,416,"Materials",9)
for k,c in enumerate(("#c3a6e8",PK,"#9ec5ff","#fff3a6","#f4f6f9",OR,"#7fdcd0",LG,Y,"#d9f2b4","#f29a9a",BL)):
    o+=sticky(46+(k%6)*28,436+(k//6)*30,c,(k%3-1)*3,0,24)
o+=f'<rect x="24" y="500" width="172" height="116" rx="8" fill="#e3e9f0"/>'
o+=f'<path d="M66 540 Q130 534 120 554 Q96 574 146 580" fill="none" stroke="{B}" stroke-width="3" stroke-dasharray="7 5"/>'
o+=icon('map-marker',62,528,24,G)+icon('map-marker',152,568,24,"#d9363e")+allowed_text(110,606,"START AT THE END",15,B,True)
o+=bar(237,76,495,96,"Success")+bar(510,76,772,96,"Failure")+bar(237,324,497,344,"Questions")+bar(512,324,782,344,"Assumptions")
for i,l in enumerate(("In 6 months what does","\u201cWildly Successful\u201d mean","for this initiative ?")): o+=allowed_text(232,112+i*14,l,8.5,B,False,"start",IT_)
for i,l in enumerate(("In 6 months what does","\u201cTotal Failure\u201d mean","for this initiative ?")): o+=allowed_text(768,112+i*14,l,8.5,B,False,"end",IT_)
o+=allowed_text(245,552,"Based on the Success and Failure stories, think about: What do we need to know to ensure our success?",9.2,B,False,"start",IT_)
o+=allowed_text(245,572,"Surface assumptions to verify and validate.  Raise questions to uncover unknowns and uncertainties.",9.2,B,False,"start",IT_)
panel('start-at-the-end-board-template',f'<g transform="scale(2)">{o}</g>',1600,1308,white=False)
