# Candy or Swag: the header, a Candy card with a sweet and a Swag card with a shirt (candy and shirt), with a
# pile of sweets and a stack of shirts below them, in many colours; the printable cards and the rules (these two keep their words,
# which are part of the game); and the stages Control, Collaboration and Transparency: four people at a table, each
# with a card in front of them. Icons from Material Design Icons (the parts of these names): candy, shirt, user, chat-bubble-xmark, chat-bubble, eye-solid and timer-1.
# It also makes the download static/downloads/candy-or-swag-cards.pdf: two A4 landscape pages, the cards and a
# facilitator sheet (svg/pdf_candy-or-swag-cards-1.svg and -2.svg).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

CANDY=R; SHIRT="#2b7bbf"                   # the colours of the sweet and the shirt on the cards
SWEETS=(R,"#e0559a",G,"#f2b705","#2b7bbf","#8e5bd0")   # the sweets in the pile
def candy(x,y,w,c=CANDY,a=0):
    """A sweet w wide centred at x y, in colour c, turned a degrees."""
    return f'<g transform="rotate({a} {_n(x)} {_n(y)})">'+icon('candy',x,y,w,c)+'</g>' if a else icon('candy',x,y,w,c)
def shirt(x,y,w,c=SHIRT): return icon('shirt',x,y,w,c)
def game_card(cx,cy,w,h,a,body,rx=18,line=5):
    """A playing card w by h centred at cx cy, turned a degrees, white with a shadow like the cards elsewhere, with body on it."""
    return (f'<g transform="rotate({a} {cx} {cy})"><g filter="url(#sh)"><rect x="{_n(cx-w/2)}" y="{_n(cy-h/2)}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="#fff"/></g>{body}</g>')

# Header: the two cards, and below them what they win: a pile of cookies and a stack of shirts.
o=game_card(580,400,280,360,-6,candy(580,400,200))+game_card(1020,400,280,360,6,shirt(1020,400,210))
for k,(x,y,a) in enumerate(((490,778,-20),(670,780,25),(540,724,-8),(624,726,18),(580,792,-14),(580,690,30))): o+=candy(x,y,112,SWEETS[k],a)
for x,y,a,c in ((944,770,-16,G),(1096,770,16,"#e0559a"),(990,744,-6,R),(1050,744,6,"#8e5bd0"),(1020,782,0,SHIRT)):   # a fan of shirts
    o+=f'<g transform="rotate({a} {x} {y})" filter="url(#sh)">{shirt(x,y,124,c)}</g>'
header('candy-or-swag-illustration',o)

# The printable cards: four on a page, with dashed cutting lines. Their words stay: the players read them.
CARDS=f'<path d="M700 0 V990 M0 495 H1400" fill="none" stroke="#aab6c3" stroke-width="2" stroke-dasharray="10 8"/>'
for (qx,qy),kind in zip(((0,0),(700,0),(0,495),(700,495)),('Candy','Swag','Candy','Swag')):
    cx=qx+350
    CARDS+=candy(cx,qy+180,230) if kind=='Candy' else shirt(cx,qy+180,240)
    CARDS+=allowed_text(cx,qy+400,kind,84,B,True)
    CARDS+=allowed_text(qx+640,qy+468,'Candy or Swag · Open Practice Library',13,"#9aa7b5",anchor="end")
panel('candy-or-swag-cards-printable',CARDS,1400,990)

# The rules: what they choose, and what they get. The words stay: they are the rules.
GREY="#5b6f86"
def small_card(x,y,kind):
    o=f'<g filter="url(#sh)"><rect x="{x-34}" y="{y-46}" width="68" height="92" rx="8" fill="#fff"/></g>'
    o+=candy(x,y-12,50) if kind=='C' else shirt(x,y-12,52)
    return o+allowed_text(x,y+32,'Candy' if kind=='C' else 'Swag',15,B,True)
def nothing(x,y,r=22): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#b8c2cc" stroke-width="3"/>'+cross(x,y,.8,"#b8c2cc",3)
ROWS=[("CCCCC","Everyone chooses Candy",["Everyone wins a","little"],G,"#f2f7ee"),
      ("CCSCC","Only one chooses Swag",["Everyone wins a","little, one wins a","lot"],G,"#f2f7ee"),
      ("CSCSC","More than one chooses Swag",["Everyone loses"],P,"#fbeeee")]
o=allowed_text(250,62,'What they choose',26,GREY,True)+allowed_text(760,62,'What they get',26,GREY,True)
for r,(choice,caption,result,rc,bg) in enumerate(ROWS):
    y0=96+r*222; cy=y0+80
    o+=f'<rect x="30" y="{y0}" width="1240" height="194" rx="16" fill="{bg}"/>'
    for k,kind in enumerate(choice): o+=small_card(102+k*82,cy,kind)
    o+=allowed_text(250,y0+170,caption,22,GREY)
    o+=f'<path d="M500 {cy} H566 M550 {cy-14} L566 {cy} L550 {cy+14}" {st(5,GREY)}/>'
    for k,kind in enumerate(choice):
        x=630+k*74
        if r==2: o+=nothing(x,cy)
        else: o+=candy(x,cy,48) if kind=='C' else shirt(x,cy,52)
    for i,line in enumerate(result): o+=allowed_text(1120,cy-(len(result)-1)*17+i*34+10,line,28,rc,True)
panel('candy-or-swag-rules',o,1300,760)

def seen(x,y,r,shadow=True):
    """Everyone sees the cards: the eye in blue on a white disc of radius r, as on 15/5 Reports."""
    d=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'
    return (f'<g filter="url(#sh)">{d}</g>' if shadow else d)+icon('eye-solid',x,y-r*.06,r*1.7,B)
# The stages: four people at a table, each with a card in front of them.
XS=(80,160,240,320)
def table(cards):
    o=''.join(icon('user',x,112,70,c) for x,c in zip(XS,(SKIN[0],B,SKIN[0],B)))
    o+='<g filter="url(#sh)"><path d="M40 150 H360 L372 164 H28Z" fill="#8a5a3d"/></g>'
    for x,kind in zip(XS,cards):
        if kind=='?':
            o+=f'<g filter="url(#sh)"><rect x="{x-24}" y="166" width="48" height="66" rx="6" fill="{B}"/></g>'+qmark(x,198,.36,'#fff')
        else:
            o+=f'<g filter="url(#sh)"><rect x="{x-24}" y="166" width="48" height="66" rx="6" fill="#fff"/></g>'
            o+=candy(x,199,38) if kind=='C' else shirt(x,199,40)
    return o
# Control: no talking: the speech bubble with a cross.
o=table('????')+''.join(icon('chat-bubble-xmark',x,44,62,B).replace('/>',' fill="#fff"/>',1) for x in (150,250))   # the bubbles of Collaboration, crossed
stage('candy-or-swag-control',o)
# Collaboration: a minute to talk, the cards stay hidden.
o=table('????')+icon('chat-bubble',150,44,62,B).replace('/>',' fill="#fff"/>',1)+icon('chat-bubble',250,44,62,B).replace('/>',' fill="#fff"/>',1)
o+=timer(354,44,1,30)
stage('candy-or-swag-collaboration',o)
# Transparency: then all the cards go face up at once.
o=table('CSCC')+seen(200,46,36)+timer(354,44,1,30)
stage('candy-or-swag-transparency',o)

# The download: the cards and a facilitator sheet, A4 landscape. The words are the game's instructions.
def lines(x,y,rows,fs,col=B,bold=False,lh=1.35):
    return ''.join(allowed_text(x,y+i*fs*lh,r,fs,col,bold,anchor="start") for i,r in enumerate(rows))
o=allowed_text(80,96,'Candy or Swag · facilitator sheet',40,B,True,anchor="start")
COLS=(80,470,760,1040)
o+=''.join(allowed_text(x,170,h,22,GREY,True,anchor="start") for x,h in zip(COLS,('Scenario','Who gets Candy?','Who gets Swag?','Summary')))
TABLE=[(["Everyone chooses Candy"],["Everyone"],["No one"],["Everyone wins a little."],G,"#f2f7ee"),
       (["Only 1 chooses Swag"],["Everyone but the Swag","chooser"],["The Swag chooser only"],["Everyone wins a little.","Someone wins a lot."],G,"#f2f7ee"),
       (["More than 1 chooses Swag"],["No one"],["No one"],["Everyone loses."],P,"#fbeeee")]
for r,(*cells,rc,bg) in enumerate(TABLE):
    y=196+r*92; o+=f'<rect x="56" y="{y}" width="1288" height="80" rx="12" fill="{bg}"/>'
    for k,(x,cell) in enumerate(zip(COLS,cells)):
        o+=lines(x,y+46-(len(cell)-1)*13,cell,22,rc if k==3 else B,k in (0,3))
PHASES=[("Phase 1 · Control",["No talking: if you talk, you get","neither Candy nor Swag.","Show your card only to the","facilitator. Run at least two","rounds, then reflect."]),
        ("Phase 2 · Collaboration",["From “go”, one minute to talk.","Hold up signs at 30 and 20","seconds, count down the last ten.","Cards stay hidden. Run two to","three rounds; a bad actor may","spoil the last one."]),
        ("Phase 3 · Transparency",["One minute to talk again. On","“go”, everyone puts their card","face up on the table at the same","time."])]
for k,(title,body) in enumerate(PHASES):
    x=56+k*436; o+=f'<rect x="{x}" y="490" width="416" height="330" rx="14" fill="none" stroke="#c9d3dd" stroke-width="2"/>'
    o+=allowed_text(x+28,544,title,26,B,True,anchor="start")+lines(x+28,590,body,21)
SY=772     # the signs sit at the bottom right of each box
o+=icon('chat-bubble-xmark',56+416-56,SY,60,B).replace('/>',' fill="#fff"/>',1)
o+=timer(492+416-56,SY,1,28)+seen(928+416-56,SY,28)
o+=allowed_text(80,880,'Afterwards',26,B,True,anchor="start")
o+=lines(80,920,["Reflect on how collaboration and transparency gave better outcomes for everyone. Then hand out swag to","everyone who hasn't had it yet."],21)
SHEET=o
def pdf_page(name,body):
    s=svg(1400,990,body,bg=False,white=True).replace('width="1400" height="990"','width="297mm" height="210mm"',1)
    if not kept(name): open(SVG+name+'.svg','w').write(s)
pdf_page('pdf_candy-or-swag-cards-1',CARDS); pdf_page('pdf_candy-or-swag-cards-2',SHEET)
import subprocess
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/candy-or-swag-cards.pdf',SVG+'pdf_candy-or-swag-cards-1.svg',SVG+'pdf_candy-or-swag-cards-2.svg'],check=True,cwd=None)
