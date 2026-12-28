# Business Priorities Exercise: the header and the five stages, without words. Each priority card is a standing white card
# (portrait, so it reads as a card and not as a sticky note) with a dark blue band, like the printed cards, and an MDI symbol for its priority: innovation (light bulb), revenue
# (cash), people (a group), efficiency (speedometer), brand perception (shooting star), business growth (trending up),
# culture change (people swapping places), customer satisfaction (happy face) and operational excellence (cog).
# Voting dots are our orange dots. The header, without a board: the standing cards in two rows, some with dots, the customer
# satisfaction card with three dots lifted from the table. The stages Lay out (the cards and an empty one with a
# plus), Discuss (a card with a question bubble and an answer bubble), Vote (cards with dots), Explore (a mind map of
# our sticky notes around the revenue card: green positives, pink challenges, blue hopes) and Weigh (three sliders, as
# in Priority Sliders). Icons from Material Design Icons. The examples on the page (a photo, the printable cards and a
# mind map) are not drawn here.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(3)
LINE="#c7d3df"; SOFT="#8aa0b8"
PRIO={'innovation':'lightbulb','revenue':'cash','people':'account-group','efficiency':'speedometer',
      'brand':'star-shooting','growth':'trending-up','culture':'account-convert','customer':'emoticon-happy',
      'operations':'cog'}
def pcard(cx,cy,w,prio,dots=0,rot=None,lift=False):
    """A standing priority card, w wide and 1.4 w high, centred at cx cy, like a printed or playing card, so it
    reads as a card and not as a sticky note: white, rounded corners, a dark blue band on top, the priority's symbol,
    and dots orange voting dots along the bottom. lift gives it a deeper shadow, as if picked up from the table."""
    h=w*1.4; r=rot if rot is not None else rnd.uniform(-3,3)
    band=max(6,w*.09); rx=w*.09
    o=f'<g transform="rotate({_n(r)} {_n(cx)} {_n(cy)})">'
    if lift: o+=f'<rect x="{_n(cx-w/2+w*.06)}" y="{_n(cy-h/2+w*.12)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(rx)}" fill="#154273" opacity=".14"/>'
    o+=card(cx-w/2,cy-h/2,w,h,"#fff",rx)
    o+=f'<path d="M{_n(cx-w/2)} {_n(cy-h/2+rx)} A{_n(rx)} {_n(rx)} 0 0 1 {_n(cx-w/2+rx)} {_n(cy-h/2)} H{_n(cx+w/2-rx)} A{_n(rx)} {_n(rx)} 0 0 1 {_n(cx+w/2)} {_n(cy-h/2+rx)} V{_n(cy-h/2+band+rx*.2)} H{_n(cx-w/2)} Z" fill="{B}"/>'
    o+=icon(PRIO[prio],cx,cy-h*.04,w*.6,B)
    dr=w*.075
    for k in range(dots):
        o+=f'<circle cx="{_n(cx-(dots-1)*dr*1.3+k*dr*2.6)}" cy="{_n(cy+h/2-dr*2.4)}" r="{_n(dr)}" fill="{R}"/>'
    return o+'</g>'
def empty(cx,cy,w):
    """An empty standing card for a priority of the group's own: dashed, with a plus."""
    h=w*1.4
    return (f'<rect x="{_n(cx-w/2)}" y="{_n(cy-h/2)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(w*.09)}" fill="#fff" '
            f'stroke="{SOFT}" stroke-width="3" stroke-dasharray="9 7"/>'+icon('plus',cx,cy,w*.5,SOFT))
def snote(cx,cy,c,w=100,h=84):
    """Our sticky note with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(cx,cy,c,rnd.uniform(-4,4),rnd.choice((2,3,4)),w,h)
def slider(x,y,w,pos,c,s=1):
    """A slider as in Priority Sliders: a grey track with end marks, a colour dot before it and a knob at pos."""
    o=f'<path d="M{x} {y} H{x+w}" {st(8*s,"#9aa9b8")}/><path d="M{x} {_n(y-14*s)} V{_n(y+14*s)} M{x+w} {_n(y-14*s)} V{_n(y+14*s)}" {st(5*s,"#9aa9b8")}/>'
    o+=f'<circle cx="{_n(x-30*s)}" cy="{y}" r="{_n(12*s)}" fill="{c}"/>'
    return o+f'<g filter="url(#sh)"><rect x="{_n(x+w*pos-22*s)}" y="{_n(y-22*s)}" width="{_n(44*s)}" height="{_n(44*s)}" rx="{_n(8*s)}" fill="{c}"/></g>'
# header, without a board: two rows of standing cards, the customer satisfaction card lifted from the middle
o=''
for x,p,d in ((400,'innovation',0),(600,'revenue',2),(800,'people',0),(1000,'efficiency',0),(1200,'brand',0)):
    o+=pcard(x,330,160,p,d)
for x,p,d in ((400,'growth',3),(600,'culture',1),(1000,'operations',0)):
    o+=pcard(x,630,160,p,d)
o+=empty(1200,630,160)
o+=pcard(800,620,190,'customer',3,-5)   # picked up: the customer satisfaction card, bigger and turned, three dots
header('business-priorities-exercise-illustration',o)
# stages
o=''
for k,p in enumerate(('innovation','culture','customer','growth','efficiency','operations','revenue','people','brand')):
    o+=pcard(50+(k%5)*75,70+(k//5)*120,60,p)
stage('business-priorities-exercise-lay-out',o+empty(350,190,60))
stage('business-priorities-exercise-discuss',
      pcard(200,160,110,'innovation',rot=0)+icon('message-question',85,70,90,B)+icon('message-text',315,70,90,SOFT))
o=''
for k,(p,d) in enumerate((('innovation',3),('culture',0),('customer',1),('growth',0),('efficiency',2))):
    o+=pcard(52+k*74,130,64,p,d)
stage('business-priorities-exercise-vote',o)
o=''
for x1,y1 in ((200,40),(200,220),(70,95),(70,165),(330,95),(330,165)):
    o+=f'<path d="M200 130 L{x1} {y1}" {st(5,SOFT)}/>'
o+=snote(200,35,BL,76,56)+snote(200,225,BL,76,56)+snote(65,85,LG,76,56)+snote(65,175,LG,76,56)+snote(335,85,PK,76,56)+snote(335,175,PK,76,56)
o+=pcard(200,130,76,'revenue',rot=0)
stage('business-priorities-exercise-map',o)
stage('business-priorities-exercise-sliders',slider(120,70,240,.75,R)+slider(120,130,240,.2,B)+slider(120,190,240,.55,G))
# the example "One priority, explored": a mind map around the standing customer satisfaction card, with its name as on
# the printed cards, and our sticky notes with their words: green positives, pink challenges and blue hopes, with a
# legend. Words are kept here (lib.allowed_text): the example is about what the notes say.
def words(x,y,ls,fs,bold=False):
    """Lines of text centred on x, the block centred on y."""
    return ''.join(allowed_text(x,y+fs*.35+(k-(len(ls)-1)/2)*fs*1.25,l,fs,B,bold) for k,l in enumerate(ls))
def wnote(cx,cy,c,ls):
    """Our sticky note, 200 by 168 (the 100 by 84 proportions), a little turned, with its words."""
    r=rnd.uniform(-3,3)
    return f'<g transform="rotate({_n(r)} {cx} {cy})">'+sticky(cx,cy,c,0,0,200,168)+words(cx,cy,ls,21)+'</g>'
NOTES=[(230,150,LG,['Loyal customers','in the region']),(230,355,LG,['Friendly','service desk']),
       (230,560,BL,['Answer every','question','within a day']),(970,150,PK,['Slow response','to complaints']),
       (970,355,PK,['No view of what','customers think']),(970,560,BL,['Ask for feedback','after each order'])]
o=''.join(f'<path d="M600 350 L{x} {y}" {st(6,SOFT)}/>' for x,y,c,l in NOTES)
o+=''.join(wnote(*n) for n in NOTES)
w=200; h=w*1.4; cx,cy=600,350
o+=pcard(cx,cy,w,'customer',rot=0).replace(f'<use href="icons/emoticon-happy.svg#emoticon-happy"','<use href="icons/emoticon-happy.svg#emoticon-happy" transform="translate(0 -30)"',1)
o+=words(cx,cy+78,['Customer','Satisfaction'],26,True)
for k,(c,l) in enumerate(((LG,'Positives today'),(PK,'Challenges today'),(BL,'Hopes for the future'))):
    x=170+k*330
    o+=sticky(x,712,c,0,0,46,39)+allowed_text(x+40,721,l,25,B,False,"start")
render('ex_business-priorities-exercise-example',svg(1200,760,o,bg=False,white=True),'static/images/business-priorities-exercise-example.webp')
