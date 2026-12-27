# Evals: the header, five panels and seven stages, in the style of the other pages: speech bubbles (MDI message-text), the AI as the MDI chip, our gauge (lib.gauge), check and cross badges, our stickies, our arrows and MDI
# symbols; the AI symbol in the pyramid is MDI creation. The header, on our board: a speech bubble made by the AI, our arrow to a gauge at about 85 percent, and two
# rows of checks with a few crosses. Confidence: one input to one output with one check, against four different
# answers and a gauge. Scope: a pipeline (a person, a database, a document, the AI and a bubble) with three brackets
# below it. Pyramid: three layers (code and a check at the base, AI in the middle, a person at the top), coins for the
# cost of each layer (MDI cash), and a shield. Offline and online: a database to a check above a fixed row of stickies, against
# three groups above a falling line. Feedback: a loop of four discs around the AI (users, thumbs, stickies, a database
# with a plus) with our arrows. The stages: rubric, dataset, layers, pipeline, monitor, feedback and trend.
# Icons from Material Design Icons. Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
GR="#c7d3df"; SOFT="#8aa0b8"
def disc(x,y,r,c="#fff"): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{c}"/></g>'
def ai(x,y,w,c=B):
    """The AI: the MDI chip, w wide."""
    return icon('chip',x,y,w,c)
def bracket(x1,x2,y,c,w=7): return f'<path d="M{x1} {y-16} V{y} H{x2} V{y-16}" {st(w,c)}/>'
def check_(x,y,r): return disc_badge('check-circle-solid',x,y,r,G)
def cross_(x,y,r): return disc_badge('xmark-circle-solid',x,y,r,P)
def plus_(x,y,r): return disc_badge('plus-circle-solid',x,y,r,G)

# ---------- header, on our board ----------
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=icon('message-text',520,400,300,SKIN[2])
o+=f'<path d="M400 590 V615" {st(10,GR)}/>'+ai(400,690,150)
o+=arrow(740,390,820,390,R,ARROW_HD)
o+=card(850,270,380,250,"#fff",18)+gauge(1040,460,140,.85)
for r,row in enumerate(((1,1,1,0),(1,1,0,1))):
    for k,g in enumerate(row): o+=(check_ if g else cross_)(905+k*90,610+r*95,34)
header('evals-illustration',o)

# ---------- certainty vs confidence ----------
o=card(60,120,500,560)
o+=disc(190,300,48,BL)+arrow(255,300,360,300,R,ARROW_PN)+disc(430,300,48,BL)
o+=check_(310,500,66)
o+=f'<path d="M600 140 V660" stroke="{GR}" stroke-width="6" stroke-dasharray="18 14" stroke-linecap="round"/>'
o+=card(640,120,500,560)
for xx,yy,c in ((770,230,SKIN[2]),(1000,220,B),(780,400,SOFT),(1010,390,SKIN[1])): o+=icon('message-text',xx,yy,170,c)
o+=gauge(890,620,110,.85)
panel('evals-confidence',o)

# ---------- scope ----------
xs=[150,370,600,830,1050]
o=f'<path d="M150 300 H1050" {st(10,GR)}/>'
o+=disc(xs[0],300,70)+icon('account',xs[0],300,100,SKIN[1])
o+=disc(xs[1],300,70)+icon('database-solid',xs[1],300,90,B)
o+=disc(xs[2],300,70)+icon('file-document',xs[2],300,90,SOFT)
o+=disc(xs[3],300,70)+ai(xs[3],300,100)
o+=disc(xs[4],300,70)+icon('message-text',xs[4],300,90,SKIN[2])
o+=bracket(760,900,460,P,12)+bracket(290,900,560,R,12)+bracket(80,1120,660,B,12)
panel('evals-scope',o)

# ---------- pyramid ----------
o=f'<g filter="url(#sh)"><polygon points="600,90 900,690 300,690" fill="#fff"/></g>'
o+=f'<polygon points="600,90 700,290 500,290" fill="{P}"/>'
o+=f'<polygon points="500,290 700,290 800,490 400,490" fill="{B}"/>'
o+=f'<polygon points="400,490 800,490 900,690 300,690" fill="{G}"/>'
o+=icon('account',600,215,90,'#fff')+icon('creation',600,395,100,'#fff')
o+=icon('code-tags',530,600,100,'#fff')+icon('check',680,600,90,'#fff')
o+=''.join(icon('cash',930+k*54,y,52,G) for y,n in ((210,5),(400,3),(600,1)) for k in range(n))   # the cost of each layer: notes of money (MDI cash), five, three and one
o+=f'<path d="M200 140 V690" stroke="{GR}" stroke-width="6" stroke-dasharray="18 14" stroke-linecap="round"/>'
o+=icon('shield-check',110,400,150,R)
panel('evals-pyramid',o)

# ---------- offline vs online ----------
o=card(60,120,500,560)+icon('database-solid',200,330,150,B)+arrow(285,330,375,330,R,ARROW_PN)+check_(450,330,48)
o+=f'<path d="M130 530 H490" {st(8,GR)}/>'+''.join(sticky(166+k*72,500,c,(-3,2,-2,3,-1)[k],(2,3,2,3,2)[k],62,52) for k,c in enumerate((Y,PK,LG,BL,OR)))
o+=card(640,120,500,560)
o+=icon('account-group',760,250,120,SKIN[0])+icon('account-group',890,250,120,SKIN[2])+icon('account-group',1020,250,120,SKIN[1])
o+=f'<path d="M700 470 V620 H1100" {st(5,GR)}/>'
o+=spark(700,470,400,150,[.9,.9,.88,.89,.75,.6,.45,.3],R)
panel('evals-offline-online',o)

# ---------- feedback loop ----------
cx,cy,R0=600,400,250
pts=[(cx,cy-R0),(cx+R0,cy),(cx,cy+R0),(cx-R0,cy)]
o=''.join(cycle_arrow(cx,cy,R0,-90+k*90+24,-90+(k+1)*90-24,R,ARROW_PN) for k in range(4))
for x,y in pts: o+=disc(x,y,95)
o+=icon('account-group',pts[0][0],pts[0][1],120,SKIN[1])
o+=icon('thumbs-up',pts[1][0]-30,pts[1][1]-6,70,G)+icon('thumbs-down',pts[1][0]+30,pts[1][1]+8,70,P)
x,y=pts[2]; o+=''.join(sticky(x+dx,y+dy,c,r,n,52,44) for dx,dy,c,r,n in ((-28,-24,PK,-5,2),(-26,26,PK,4,3),(30,-22,BL,4,3),(28,28,BL,-3,2)))
x,y=pts[3]; o+=icon('database-solid',x,y,100,B)+plus_(x+48,y-48,22)
o+=ai(cx,cy,150)
panel('evals-feedback',o)

# ---------- step stages ----------
stage('evals-rubric', icon('clipboard-check',200,130,190,B))
stage('evals-dataset', icon('database-solid',200,130,170,B)+plus_(265,70,26))
stage('evals-layers', f'<g filter="url(#sh)"><polygon points="200,40 280,210 120,210" fill="#fff"/></g>'+f'<polygon points="200,40 228,100 172,100" fill="{P}"/><polygon points="172,100 228,100 254,155 146,155" fill="{B}"/><polygon points="146,155 254,155 280,210 120,210" fill="{G}"/>')
stage('evals-pipeline', f'<path d="M100 130 H300" {st(6,GR)}/>'+disc(100,130,40)+icon('code-tags',100,130,52,B)+disc(200,130,40)+icon('cog',200,130,54,B)+check_(300,130,38))
stage('evals-monitor', f'<path d="M90 70 V200 H320" {st(5,GR)}/>'+spark(100,70,210,120,[.8,.82,.79,.81,.7,.62],R)+disc_badge('warning-circle-solid',300,80,24,P))
stage('evals-feedback-step', icon('thumbs-up',150,125,120,G)+icon('thumbs-down',255,140,120,P))
stage('evals-trend', f'<path d="M90 60 V200 H320" {st(5,GR)}/>'+''.join(f'<rect x="{110+k*42}" y="{200-h}" width="30" height="{h}" rx="4" fill="{G if k==4 else B}"/>' for k,h in enumerate((50,65,72,95,120))))
