import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
# Dissent Cards: the header, a fan of cards (the cards-playing icon), with a person asking a question and a person in red who
# dissents; the deal and the curious panels; and the four stages. Icons from Material Design Icons (the parts of these
# names): user, cards-playing, chat-bubble-question (a question), comment-alert (the dissent, in red), light-bulb, and the playing
# cards cards-playing-diamond (dark), cards-playing-heart (the red card) and cards-playing (the fan in the header, and the deck); orange arrows.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
K=B; RED="#c2410c"
TILT=-22.6   # the tilt of the front card of the cards-playing fan: its long edge runs from 2 8 to 7 20
def card(x,y,w,h,c,rot=0):
    """A playing card in the box x y w h (the card is h tall), turned rot degrees: a diamond card, or a heart card when
    it is red, on a white card with a shadow, so it has a white edge and the suit shows white. The icon's card is 20 of its 24 units tall."""
    cx,cy=x+w/2,y+h/2; name='cards-playing-heart' if c==RED else 'cards-playing-diamond'
    u=h*1.2/24   # one icon unit; the card is 14 by 20 units around the centre. A white card behind it, .7 units larger
    back=f'<rect x="{_n(cx-7.7*u)}" y="{_n(cy-10.7*u)}" width="{_n(15.4*u)}" height="{_n(21.4*u)}" rx="{_n(2.4*u)}" fill="#fff"/>'
    return f'<g transform="rotate({rot} {_n(cx)} {_n(cy)})"><g filter="url(#sh)">{back}</g>{icon(name,cx,cy,h*1.2,c)}</g>'
def ask(x,y,s=1):
    """A speech bubble with a question mark, in the place of the earlier lib.speech bubble at x y, scale s."""
    return f'<g filter="url(#sh)">{icon("chat-bubble-question",x,y+3*s,86*s,B)}</g>'
def dissent(x,y,s=1):
    """A red speech bubble with an exclamation mark, in the place of the earlier lib.speech bubble at x y, scale s."""
    return f'<g filter="url(#sh)">{icon("comment-alert",x,y+3*s,86*s,RED)}</g>'
# header: a fan of six cards, one red, and people around
o=''
o+=f'<g filter="url(#sh)">{icon("cards-playing",800,420,330,K)}</g>'   # the fan of cards: the MDI cards-playing icon
o+=person(520,560,1.5,SKIN[0])+ask(520,390,1.4)
o+=person(1080,560,1.5,RED)+dissent(1080,390,1.4)
header('dissent-cards-illustration',o)
# the deal: face-down deck to six people, one red
o=''
o+=f'<g filter="url(#sh)">{icon("cards-playing",180,410,320,K)}</g>'   # the deck: the fan of cards of the header
for i in range(6):
    x=470+(i%3)*240; y=150+(i//3)*330
    red=(i==4)
    o+=arrow(300,410,400,410+(y+60-410)*.45,R,ARROW_PN) if i%3==0 else ""
    o+=person(x+50,y+40,1.3,SKIN[i%4])+card(x+100,y+60,70,100,RED if red else K,TILT)
panel('dissent-cards-deal',o)
# curious, not compelling: dissenter with ! and others asking questions
o=person(600,380,1.9,RED)+dissent(600,170,1.8)+card(680,430,80,115,RED,TILT)
for k,x in enumerate((130,320,880,1070)):
    o+=person(x,520,1.4,SKIN[k])+ask(x,380,1.1)
o+=f'<path d="M100 700 H1100" {st(8,"#dfe5ec")}/>'
panel('dissent-cards-curious',o)
stage('dissent-cards-deal-stage',f'<g filter="url(#sh)">{icon("cards-playing",200,130,230,K)}</g>')   # the fan of the header
stage('dissent-cards-option',icon('light-bulb',200,130,170,"#f2b705")+''.join(person(70+k*260,150,.8,SKIN[k]) for k in range(2)))
stage('dissent-cards-dissent',person(150,110,1.2,RED)+card(200,140,50,72,RED,TILT)+dissent(280,70,1.0))
stage('dissent-cards-curious-stage',person(110,120,1.0,SKIN[0])+ask(150,60,.8)+person(290,120,1.0,SKIN[2])+ask(330,60,.8))
