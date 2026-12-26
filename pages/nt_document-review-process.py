# Document Review Process: the header, a document with two changed lines under a magnifying glass, a green tick, and
# three reviewers, two with speech bubbles; the swimlanes and the changes panels; and the stages Explain the document,
# Feedback in parallel, Review the changes and Concrete actions. Icons from Material Design Icons (the parts of these
# names): user, chat-bubble-empty, search, check-circle-solid, calendar, presentation and timer. The documents, the
# list card and the decision diamond are drawn here. Orange arrows with the arrow head marker.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def cdoc(x,y,s=1,hl=(),n=5):
    # a document; lines in hl are changed (orange), the rest grey
    o=f'<g filter="url(#sh)"><path d="M{x} {y} H{x+70*s:.0f} L{x+94*s:.0f} {y+24*s:.0f} V{y+130*s:.0f} H{x}Z" fill="#fff"/></g><path d="M{x+70*s:.0f} {y} V{y+24*s:.0f} H{x+94*s:.0f}" fill="#e3e9f0"/>'
    for k in range(n):
        c=R if k in hl else "#b8c3cf"
        o+=f'<rect x="{x+12*s:.0f}" y="{y+(32+k*19)*s:.0f}" width="{[64,52,68,44,58][k%5]*s:.0f}" height="{9*s:.0f}" rx="{4*s:.0f}" fill="{c}"/>'
    return o
def cal(x,y,s=1,marks=(2,9)):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{120*s:.0f}" height="{110*s:.0f}" rx="{10*s:.0f}" fill="#fff"/></g><rect x="{x}" y="{y}" width="{120*s:.0f}" height="{26*s:.0f}" rx="{10*s:.0f}" fill="{B}"/><rect x="{x}" y="{y+14*s:.0f}" width="{120*s:.0f}" height="{12*s:.0f}" fill="{B}"/>'
    for k in range(12):
        cx,cy=x+(20+(k%4)*27)*s,y+(44+(k//4)*24)*s
        o+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{(10 if k in marks else 5)*s:.0f}" fill="{R if k in marks else "#c7d3df"}"/>'
    return o
BUB={BL:"#2b7bbf",LG:G,Y:"#f2b705",OR:R}   # the light colours of the earlier bubbles, as solid colours
def bubble(x,y,s=1,c=Y):
    """A speech bubble in the place of the earlier drawn one at x y, scale s: the chat-bubble-empty icon, solid."""
    return f'<g filter="url(#sh)">{icon("chat-bubble-empty",x,y+3*s,72*s,BUB.get(c,c))}</g>'
def cal(x,y,s=1,marks=None):
    """A calendar in the place of the earlier drawn one (120*s by 110*s, top left x y): the calendar icon."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x+60*s)}" cy="{_n(y+55*s)}" r="{_n(52*s)}" fill="#fff"/></g>'+icon('calendar',x+60*s,y+55*s,74*s,B)
def present(x,y,w,h):
    """A board with a document on it, in the box x y w h: the presentation icon, with a document on its board
    (the board is 14 by 8 of the icon's 24 units, its middle 3 units above the icon's centre)."""
    W=max(w,h)*1.05; u=W/24; ds=6*u/130   # the document, 6 units tall (cdoc is 130*s tall, 94*s wide)
    return icon('presentation',x+w/2,y+h/2,W,B)+cdoc(x+w/2-47*ds,y+h/2-3.6*u-65*ds,ds)

# ---------- header: document under review, three reviewers, sign-off ----------
o=cdoc(690,190,2.3,hl=(1,3))
o+=mag(980,330,62,B)
o+=ok(920,560,48)
for x,c in ((520,SKIN[0]),(800,P),(1080,SKIN[2])): o+=person(x,660,1.3,c)
o+=bubble(560,560,1.1,BL)+bubble(1120,560,1.1,LG)
header('document-review-process-illustration',o)

# ---------- swimlane panel ----------
o=''
LY=(150,370,590)            # lane centres: author, review manager, reviewers
for k,y in enumerate(LY):
    o+=f'<rect x="20" y="{y-100}" width="1160" height="200" rx="18" fill="{["#eef3f8","#fdf0e8","#f1f7ea"][k]}"/>'
o+=person(90,LY[0]-30,1.05,SKIN[0])+person(90,LY[1]-30,1.05,P)
o+=person(70,LY[2]-30,.85,SKIN[2])+person(115,LY[2]-20,.85,SKIN[1])
COL=(250,450,650,850,1040)
# 1 prepare
o+=cdoc(210,LY[0]-65,.95)+cal(195,LY[1]-55,.95)
# 2 first review: author presents, reviewers listen
o+=present(380,LY[0]-60,140,100)
o+=person(420,LY[2]-30,.75,SKIN[2])+person(480,LY[2]-30,.75,SKIN[1])
# 3 parallel feedback
for k,dx in enumerate((-70,0,70)): o+=cdoc(COL[2]+dx-28,LY[2]-55,.6)+bubble(COL[2]+dx+20,LY[2]-62,.55,[BL,LG,Y][k])
o+=cdoc(COL[2]-45,LY[0]-65,.95,hl=(1,3))
o+=arrow(COL[2],LY[2]-90,COL[2],LY[0]+80,R,ARROW_PN)
# 4 second review: only the changes
o+=cdoc(COL[3]-45,LY[0]-65,.95,hl=(1,3))+mag(COL[3]+40,LY[0]+5,26,B)
o+=plist(COL[3]-50,LY[1]-55,100,110)
o+=ok(COL[3],LY[2],34)
# 5 sign-off
o+=diamond(COL[4]-50,LY[1],50)+arrow(COL[4]+4,LY[1],COL[4]+40,LY[1],R,ARROW_PN)+ok(COL[4]+86,LY[1],36)
o+=f'<path d="M{COL[4]-50} {LY[1]-50} V{LY[0]}" {st(6,R)}/>'+arrow(COL[4]-50,LY[0],COL[4]+10,LY[0],R,ARROW_PN)+cdoc(COL[4]+25,LY[0]-60,.8,hl=(2,))
# timeline: short, long, short
for x1,x2,c in ((390,510,BL),(560,790,OR),(810,900,BL)):
    o+=f'<rect x="{x1}" y="722" width="{x2-x1}" height="34" rx="17" fill="{c}"/>'
o+=icon('timer',450,739,44,B)+icon('timer',855,739,44,B)+cal(650,700,.48)
panel('document-review-process-lanes',o)

# ---------- second-review panel ----------
o=cdoc(380,90,4.6,hl=(1,3))
o+=mag(840,320,90,B)+ok(880,620,50)
panel('document-review-process-changes',o)

# ---------- stages ----------
stage('document-review-process-present', present(150,45,170,140)+person(90,110,1.0,SKIN[0]))
stage('document-review-process-parallel', ''.join(cdoc(70+k*100,70,.75)+bubble(140+k*100,60,.55,[BL,LG,Y][k]) for k in range(3)))
stage('document-review-process-second', cdoc(140,55,1.15,hl=(1,3))+mag(290,150,36,B))
stage('document-review-process-signoff', plist(80,60,120,140)+arrow(220,130,262,130,R,ARROW_ST)+ok(310,130,44))

