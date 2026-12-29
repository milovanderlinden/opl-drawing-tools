# Confidence Voting: the header, a person calling the count and six hands voting; the stages Choose a goal, State the question,
# 1, 2, 3, vote! and Act on the result; the three goals (check in, gain consensus, move forward); the scale; and the
# example vote. Hands only, without people, except the person calling the count in the header and the first two
# stages.
# Words kept, as asked (2026-12-25): the count, the questions, the goals, the average and the tally, and all the words
# and numbers of the scale and the example vote.
# The hands are svg/icons/hand-solid-0.svg to hand-solid-5.svg: the hand-front-left icon from Material Design Icons.
# On 0 to 4 the thumb lies across the palm, pointing in, and each finger that is not raised is a short knuckle. On 5 the hand is open.
# hands.py draws them.
# Icons from Material Design Icons (the icons of these names): user, comment-question, community and rhombus-arrow-right-solid.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

STRONG={OR:R,LG:G}    # a light fill of the earlier line hands becomes its strong colour on a solid hand
def solid(c,f): return c if f=="#fff" else STRONG.get(f,f)
def hand(n,x,y,w,c=B,f="#fff"):
    """The hand that votes n (0, a fist, to 5, an open hand), w wide, with its wrist at x y, solid in colour f, or in c
    when f is white (the fill of the earlier line hands)."""
    return part(f'hand-solid-{n}',x-w*11.25/24,y-w*23/24,w,w,solid(c,f))   # the wrist: the middle of the palm's foot
def handc(n,cx,cy,w,c=B,f="#fff"):
    """The hand that votes n, w wide, with the middle of the hand at cx cy, coloured as in hand."""
    return part(f'hand-solid-{n}',cx-w*11.25/24,cy-w*12/24,w,w,solid(c,f))
def bubble(x,y,w,h,words,fs,c=B,tail="left"):
    """A speech bubble w by h, its top left at x y, with words in it and a tail down at the left or right."""
    tx=x+w*.22 if tail=="left" else x+w*.78
    o=(f'<g filter="url(#sh)"><path d="M{_n(x+14)} {_n(y)} H{_n(x+w-14)} Q{_n(x+w)} {_n(y)} {_n(x+w)} {_n(y+14)} V{_n(y+h-14)} Q{_n(x+w)} {_n(y+h)} {_n(x+w-14)} {_n(y+h)}'
       f' H{_n(tx+14)} L{_n(tx-8)} {_n(y+h+24)} L{_n(tx-4)} {_n(y+h)} H{_n(x+14)} Q{_n(x)} {_n(y+h)} {_n(x)} {_n(y+h-14)} V{_n(y+14)} Q{_n(x)} {_n(y)} {_n(x+14)} {_n(y)}Z" fill="#fff"/></g>')
    lines=words if isinstance(words,list) else [words]
    for i,l in enumerate(lines): o+=allowed_text(x+w/2,y+h/2+fs*.36+(i-(len(lines)-1)/2)*fs*1.2,l,fs,c,True)
    return o
COUNT='1 · 2 · 3!'

# Header: a person calls the count, and six hands go up at once, from a fist to an open hand.
o=icon('user',520,505,230,B)+bubble(465,250,250,96,COUNT,40,R)   # the person under the bubble's tail
for k,(n,cx,cy) in enumerate(((3,790,420),(5,950,410),(1,1100,420),(4,790,650),(0,950,660),(4,1100,650))):
    o+=handc(n,cx,cy,170)
header('confidence-voting-illustration',o)

# 1 · Choose a goal: check in, gain consensus or move forward.
def goal(cx,name,words,on=False):
    o=card(cx-52,62,104,140,rx=12)+(f'<rect x="{cx-52}" y="62" width="104" height="140" rx="12" fill="none" stroke="{OR}" stroke-width="5"/>' if on else '')
    o+=icon(name,cx,104,46,OR if on else B).replace('/>',' fill="#fff"/>',1) if name=='comment-question' else icon(name,cx,104,46,OR if on else B)
    return o+''.join(allowed_text(cx,152+i*20,l,15,B,True) for i,l in enumerate(words))
stage('confidence-voting-goal',goal(86,'comment-question',['Check','in'])+goal(200,'community',['Gain','consensus'],True)
      +goal(314,'rhombus-arrow-right-solid',['Move','forward']))
# 2 · State the question.
stage('confidence-voting-question',icon('user',80,190,100,B)+bubble(140,40,220,96,['Should we do','this?'],22))
# 3 · 1, 2, 3, vote!
o=allowed_text(200,46,COUNT,30,R,True)
for k,n in enumerate((4,5,0,4)): o+=handc(n,62+k*92,160,84)
stage('confidence-voting-vote',o)
# 4 · Act on the result: the average, and the votes behind it.
o=card(96,44,208,172,rx=12)+allowed_text(200,86,'Average',20,"#5b6b7c",True)+allowed_text(200,146,'3.2',52,B,True)
o+=''.join(f'<rect x="{117+k*28}" y="176" width="20" height="16" rx="3" fill="{c}"/>' for k,c in enumerate((Y,LG,OR,LG,Y,G)))
stage('confidence-voting-act',o)

# The three goals.
o=''.join(handc(n,90+k*110,170,96) for k,n in enumerate((3,4,3)))+bubble(230,22,150,52,'How are we?',18,tail="right")
stage('confidence-voting-checkin',o)
o=bubble(22,22,160,52,'Why the fist?',18)
for k,n in enumerate((4,4,0,5)): o+=handc(n,60+k*92,176,82,B,OR if n==0 else "#fff")
o+=f'<circle cx="{_n(244+1.2/24*82)}" cy="{_n(176+1.95/24*82)}" r="48" fill="none" stroke="{R}" stroke-width="4" stroke-dasharray="10 7"/>'
stage('confidence-voting-consensus',o)
o=card(62,40,124,180,rx=12)+hand(0,124+8,150,110,B,OR)+allowed_text(124,200,'2 fists',20,R,True)
o+=card(214,40,124,180,rx=12)+f'<rect x="214" y="40" width="124" height="180" rx="12" fill="none" stroke="{G}" stroke-width="5"/>'
o+=hand(5,276+8,150,110,B,G)+allowed_text(276,200,'5 hands',20,G,True)
stage('confidence-voting-forward',o)

# The scale, from a fist to five (an example: its words stay as they were).
VOTE=("#c2410c","#ee6a2b","#f7943f","#fbbf2f","#9bc53d","#4cae4f")
SAY=(("No way. I block","this decision."),("Serious reservations;","resolve them first."),("Some concerns, but","I'll go along."),
     ("I will support","the idea."),("I like this idea,","sounds good."),("Absolutely! I'll","champion it."))
KIND=("Fist: block","Fingers up","Fingers up","Fingers up","Fingers up","Open hand")
o=''
for n in range(6):
    x=40+n*240
    o+=card(x,30,220,500,rx=16)+f'<path d="M{x+16} 30 H{x+204} Q{x+220} 30 {x+220} 46 V94 H{x} V46 Q{x} 30 {x+16} 30Z" fill="{VOTE[n]}"/>'
    o+=allowed_text(x+110,78,str(n),40,"#fff",True)+handc(n,x+110,250,230)
    o+=''.join(allowed_text(x+110,440+i*21,l,17,B) for i,l in enumerate(SAY[n]))+allowed_text(x+110,505,KIND[n],14,"#5b7fa6",True)
panel('confidence-voting-scale',o,1500,560)

# The example vote (an example: its words and numbers stay as they were), with hands only.
o=allowed_text(40,60,"“Should we release on Friday?”",30,B,True,"start")
for k,(name,n) in enumerate((("Ana",4),("Ben",4),("Chen",5),("Dev",3),("Eva",1),("Femi",4),("Gus",0))):
    cx=110+k*180; odd=name in ("Eva","Gus")
    if odd: o+=f'<rect x="{cx-80}" y="110" width="160" height="470" rx="20" fill="none" stroke="{OR}" stroke-width="4" stroke-dasharray="14 9"/>'
    o+=handc(n,cx,330,150,B,VOTE[1] if n==1 else (VOTE[0] if n==0 else "#fff"))
    o+=allowed_text(cx,510,name,20,B,True)+f'<circle cx="{cx}" cy="550" r="22" fill="{VOTE[n]}"/>'+allowed_text(cx,557,str(n),18,"#fff",True)
o+=card(1320,150,160,90,rx=12)+allowed_text(1400,184,"Average",16,"#5b7fa6",True)+allowed_text(1400,226,"3.0",34,B,True)
panel('confidence-voting-example',o,1500,620)
