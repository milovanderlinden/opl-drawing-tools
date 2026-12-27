# Applying cricket strategies to software development (blog): the header, a cricket bat and ball, an arrow and a
# laptop with code; the stages The team, The game plan and Getting better. Icons from Material Design Icons (the
# parts of these names): cricket, laptop, code-tags, group, chat-bubble-empty, triangle-flag, check-circle-solid
# and refresh. Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; WOOD="#e7b765"; BALL="#c8323c"
def lap(x,y,s=1):
    """A laptop (lib.open_laptop) with the code-tags icon on its screen."""
    ls=220/180*s; u=.82*180*ls/17.6; top=y-5*s+78*ls-22*u   # the laptop part's box, as lib.open_laptop places it
    sy=top+(12+(11-12)*.925)*u                              # the middle of its screen: 11 of 24 units, scaled .925 about 12
    return open_laptop(x,y-5*s,ls,B,shadow=True)+icon('code-tags',x,round(sy,1),96*s,B)
# header: the cricket bat and ball, an arrow, and a laptop with code: cricket strategies applied to software
o=icon('cricket',590,500,360,B)+f'<circle cx="687.5" cy="402.5" r="52.5" fill="#c8323c"/>'  # the ball (18.5 5.5 r 3.5 of 24) in red
o+=arrow(800,500,900,500,R,ARROW_HD)+lap(1070,540,1.25)
header('cricket-strategies-illustration',o)
stage('cricket-strategies-team', group(200,100,SKIN[0],1.6)+icon('chat-bubble-empty',110,60,80,B)+icon('chat-bubble-empty',295,55,80,G))
stage('cricket-strategies-plan', flag_pole(130,205,130,R,R)+f'<path d="M180 200 C240 200 220 110 300 110" {st(5,"#9aa7b5")} stroke-dasharray="10 8"/>'
      +f'<circle cx="300" cy="110" r="24" fill="#fff"/>'+icon('check-circle-solid',300,110,72,G))
stage('cricket-strategies-improve', ''.join(f'<rect x="{90+j*50}" y="{200-h}" width="36" height="{h}" rx="5" fill="{B if j<4 else G}"/>' for j,h in enumerate((40,60,70,95,125)))
      +f'<path d="M80 205 H340" {st(4,"#2b3a4a")}/>'+icon('refresh',120,100,84,R))
