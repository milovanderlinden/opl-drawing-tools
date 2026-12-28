# Check-ins: the header, eight people (account) in a circle around a clock face, the hand pointing at the one who is
# speaking (a chat bubble, chat-bubble), the three before them with a tick badge (check-circle-solid), and an arrow
# going clockwise; the stages Agree the time (the one-minute timer: one minute per person, from the page), Speak in
# turn (one speaks, the others listen), Pass it on (a tick, an arrow to the next person, who speaks) and Everyone heard
# (everyone with a tick). The Check-in Clock example keeps its words (allowed_text). All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def face(cx,cy,r,hand):
    """A clock face: a white disc with a shadow, twelve ticks and one orange hand at angle hand (degrees, 0 = up)."""
    o=f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/></g>'
    for k in range(12):
        a=math.radians(k*30); r0=r*(.78 if k%3 else .7)
        o+=f'<path d="M{cx+r0*math.sin(a):.1f} {cy-r0*math.cos(a):.1f} L{cx+r*.88*math.sin(a):.1f} {cy-r*.88*math.cos(a):.1f}" {st(r*.045,SOFT)}/>'
    a=math.radians(hand)
    o+=f'<path d="M{cx} {cy} L{cx+r*.62*math.sin(a):.1f} {cy-r*.62*math.cos(a):.1f}" {st(r*.07,R)}/><circle cx="{cx}" cy="{cy}" r="{r*.07:.1f}" fill="{R}"/>'
    return o
def talk(x,y,w):
    """A white chat bubble (chat-bubble) with three dots: someone is speaking."""
    u=w/24   # the icon's three dots are holes: a dark bar behind them shows them in dark blue
    return f'<rect x="{x-5.5*u:.1f}" y="{y-3.5*u:.1f}" width="{11*u:.1f}" height="{3*u:.1f}" fill="{B}"/><g filter="url(#sh)">'+part('chat-bubble',x-w/2,y-w/2,w,w,'#fff')+'</g>'
SOFT="#8aa0b8"

# Header: eight people around the clock; the hand at the speaker (bottom right), the three before them ticked.
CX,CY,RR=800,500,300
o=face(CX,CY,172,135)
for k in range(8):
    a=math.radians(k*45); x=CX+RR*math.sin(a); y=CY-RR*math.cos(a)
    c=B if k==3 else SKIN[k%4]
    o+=icon('account',x,y,140,c)
    if k in (0,1,2): o+=disc_badge('check-circle-solid',x+52,y-50,BADGE,G)
    if k==3: o+=talk(x+112,y-70,120)
o+=curve(f'M{CX+228*math.sin(math.radians(60)):.0f} {CY-228*math.cos(math.radians(60)):.0f} A228 228 0 0 1 {CX+228*math.sin(math.radians(112)):.0f} {CY-228*math.cos(math.radians(112)):.0f}',R,ARROW_HD*.6)
header('check-ins-illustration',o)

# Agree the time: one minute each.
stage('check-ins-time',timer(200,132,1,104))

# Speak in turn: one person speaks, the others listen.
o=''.join(icon('account',x,176,100,B if k==1 else SKIN[(k+1)%4]) for k,x in enumerate((71,157,243,329)))
o+=talk(206,74,92)
stage('check-ins-speak',o)

# Pass it on: the one who spoke has a tick, the turn goes to the next person, who speaks.
o=icon('account',110,178,140,SKIN[0])+disc_badge('check-circle-solid',150,116,BADGE_ST,G)+icon('account',290,178,140,B)+talk(340,64,84)
o+=curve('M126 92 C170 44 236 44 266 82',R,ARROW_ST)
stage('check-ins-pass',o)

# Everyone heard: five people, each with a tick.
o=''.join(icon('account',x,182,104,SKIN[k%4] if k!=2 else B)+disc_badge('check-circle-solid',x,92,BADGE_ST,G) for k,x in enumerate((60,130,200,270,340)))
stage('check-ins-heard',o)

# The Check-in Clock, with its words (allowed_text): ten names on our sticky notes in a circle, li at twelve o'clock,
# the six who checked in with a tick next to them, the four ticks still to give in the centre.
NAMES=[("li",Y),("pat",BL),("ros",PK),("ash",LG),("jo",OR),("sue",Y),("tim",BL),("ann",PK),("sam",LG),("max",OR)]
CX,CY,RR=550,500,380
o='<rect width="1100" height="1000" fill="#fff"/>'
for k,(n,c) in enumerate(NAMES):
    a=math.radians(k*36); x=CX+RR*math.sin(a); y=CY-RR*math.cos(a)
    o+=sticky(x,y,c,0,0,150)+icon('account',x,y-16,62,SKIN[2])+allowed_text(x,y+44,n,28,B)
    if k<=5: o+=disc_badge('check-circle-solid',CX+(RR-130)*math.sin(a+.3),CY-(RR-130)*math.cos(a+.3),26,G)
for x,y in ((500,530),(570,486),(540,580),(612,556)): o+=disc_badge('check-circle-solid',x,y,26,G)
o+=f'<path d="M430 380 Q550 320 670 380" fill="none" stroke="#9aabbd" stroke-width="3" stroke-dasharray="9 7" marker-end="url(#ah)"/>'+allowed_text(550,404,'start at 12',22,"#7a8ca0")
panel('check-ins-clock',o,1100,1000,white=False)
