# Celebrating Failure: the header, the four stages and the example "One story, in three parts".
# The header, on our board: the fail wall, our sticky notes with writing (randomized), with the F minus of the
# fail wall in red on a white disc (lib.allowed_text), two party poppers (MDI) and confetti. The stages Gather (the team
# and a heart), Write (a sticky note with writing and our pencil), Share (a person, our arrow to the wall) and Keep (the
# wall with a new note and a plus badge). The example: one large orange sticky note with the story in three parts;
# its words are kept (lib.allowed_text), because the example is about what the note says.
# Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(9)
NOTES=[OR,Y,PK,LG]
def note(cx,cy,c,w=150,lines=None):
    """Our sticky note, w wide in the 100 by 84 proportions, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(cx,cy,c,rnd.uniform(-5,5),lines or rnd.choice((2,3,4)),w,w*.84)
def badge(x,y,r,sym):
    """A white disc with a shadow, holding a symbol."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g>'+sym
def confetti(n,box,s=1):
    """n pieces of confetti, small turned strips in the note colours and orange, inside box x0 y0 x1 y1."""
    x0,y0,x1,y1=box; o=''
    for _ in range(n):
        x,y=rnd.uniform(x0,x1),rnd.uniform(y0,y1); c=rnd.choice(NOTES+[R,BL])
        o+=f'<rect x="{_n(x-9*s)}" y="{_n(y-4*s)}" width="{_n(18*s)}" height="{_n(8*s)}" rx="{_n(2*s)}" fill="{c}" transform="rotate({rnd.randint(0,180)} {_n(x)} {_n(y)})"/>'
    return o
def popper(x,y,w,flip=False):
    """The MDI party popper, w wide at x y; flip turns it to shoot to the left."""
    i=icon('party-popper',x,y,w,R)
    return f'<g transform="translate({_n(2*x)} 0) scale(-1 1)">{i}</g>' if flip else i
def wall(x,y,cols,rows,w,gap,cs):
    """Notes in a grid with its top left corner at x y, w wide each, gap apart, colours from cs in turn."""
    return ''.join(note(x+w/2+(k%cols)*(w+gap),y+w*.42+(k//cols)*(w*.84+gap),cs[k%len(cs)],w) for k in range(cols*rows))
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=confetti(26,(280,225,1320,330))+confetti(10,(280,330,380,560))+confetti(10,(1220,420,1320,560))
cs=[OR,Y,PK,LG,PK,OR,LG,Y,Y,LG,OR,PK]
for k in range(12):
    if k==3: continue                                   # the badge takes the top right place
    o+=note(515+(k%4)*190,330+(k//4)*170,cs[k],160)
o+=badge(1085,330,80,allowed_text(1068,362,'F',92,P,True)+f'<rect x="1098" y="318" width="34" height="13" rx="4" fill="{P}"/>')   # the F minus of the fail wall (asked for on 2026-12-27)
o+=popper(330,700,150)+popper(1270,700,150,True)
header('celebrating-failure-illustration',o)
# stages
stage('celebrating-failure-gather',group(200,85,B,1.15)+icon('heart-solid',200,205,50,PK))
stage('celebrating-failure-write',sticky(170,120,OR,-3,3,160,134)+pencil(222,160,135,.5))
o=card(220,40,160,180,"#fff",12)+wall(237,72,2,2,60,10,[OR,Y,PK,LG])
stage('celebrating-failure-share',o+person(80,140,.9,SKIN[2])+curve("M120 150 C150 200 190 200 215 170",R,ARROW_ST))
o=card(70,30,260,200,"#fff",12)+wall(90,48,4,2,48,14,[OR,Y,PK,LG,PK,OR,LG,Y])+note(114,180,PK,48,2)
stage('celebrating-failure-keep',o+note(290,195,LG,56,2)+badge(318,170,20,part('plus-circle-solid',300,152,36,36,G)))
# example: one story in three parts, on one large orange sticky note
def words(x,y,ls,fs,c=B,bold=False):
    return ''.join(allowed_text(x,y+k*fs*1.3,l,fs,c,bold,"start") for k,l in enumerate(ls))
o=f'<g transform="rotate(-2 500 380)">'+sticky(500,380,OR,0,0,640,538)
x=215; y=170
for head,ls in (('Context',['A mobile app for a large retailer,','launched before the holiday season.']),
                ('Root cause',['No load test before going live:','"we\'ll scale it when we need to".']),
                ('Impact',['The app went down on the busiest','shopping day. Two days to recover,','and many bad reviews.'])):
    o+=words(x,y,[head],26,P,True)+words(x,y+42,ls,26)
    y+=42+len(ls)*34+46
o+='</g>'
render('ex_celebrating-failure-story',svg(1000,760,o,bg=False,white=True),'static/images/celebrating-failure-story.webp')
