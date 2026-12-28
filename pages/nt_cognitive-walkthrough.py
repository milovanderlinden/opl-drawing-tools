# Cognitive Walkthrough: the header, four screens of a service along a dotted path, the first two with a tick badge
# (check-circle-solid), the third with a cross badge (xmark-circle-solid) and a yellow sticky note with the problem;
# below, a user with the accessibility symbol (human, on a disc) and three team members (account) who walk through it.
# The stages: Assess (a checklist with ticks and crosses), Share a link (a screen and a link, link-variant), Book the
# users (a calendar with one slot booked, the user and a team member), Walk through (three screens along a dotted
# arrow), Review each step (a screen under a magnifier with a question, help), Report (an action plan with tick boxes)
# and Celebrate (confetti over two people). No words or numbers in these. The walkthrough log keeps its words
# (allowed_text). All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

GREY="#a9b7c6"
def screen(x,y,w,kind='form',s=None):
    """A screen of the service, w wide (5:4): a dark top bar, a title bar, then two form fields or three lines of text,
    and a green button."""
    u=w/100; h=w*.8
    o=card(x,y,w,h,rx=8*u)+f'<path d="M{_n(x)} {_n(y+12*u)} V{_n(y+8*u)} Q{_n(x)} {_n(y)} {_n(x+8*u)} {_n(y)} H{_n(x+w-8*u)} Q{_n(x+w)} {_n(y)} {_n(x+w)} {_n(y+8*u)} V{_n(y+12*u)}Z" fill="{B}"/>'
    o+=f'<rect x="{_n(x+10*u)}" y="{_n(y+22*u)}" width="{_n(42*u)}" height="{_n(8*u)}" rx="{_n(2*u)}" fill="#4f6f96"/>'
    if kind=='form':
        o+=''.join(f'<rect x="{_n(x+10*u)}" y="{_n(y+(37+k*14)*u)}" width="{_n(80*u)}" height="{_n(9*u)}" rx="{_n(2*u)}" fill="#fff" stroke="#9aabbd" stroke-width="{_n(1.6*u)}"/>' for k in range(2))
    else:
        o+=''.join(f'<rect x="{_n(x+10*u)}" y="{_n(y+(38+k*11)*u)}" width="{_n((80,60,50)[k]*u)}" height="{_n(5*u)}" rx="{_n(2.5*u)}" fill="{GREY}"/>' for k in range(3))
    o+=f'<rect x="{_n(x+w-36*u)}" y="{_n(y+h-17*u)}" width="{_n(26*u)}" height="{_n(10*u)}" rx="{_n(5*u)}" fill="{G}"/>'
    return o
def a11y(x,y,r):
    """The accessibility symbol (human) on a dark blue disc."""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{B}"/>'+icon('human',x,y,r*1.5,'#fff')

# Header: four screens on a dotted path, the problem on step 3, the people who walk through it below.
o=f'<path d="M520 360 H1080" stroke="#a9b7c6" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>'
for k,kind in enumerate(('form','text','form','text')):
    x=430+k*200; o+=screen(x,276,170,kind)+f'<circle cx="{x+14}" cy="{278}" r="18" fill="{R}" stroke="#fff" stroke-width="4"/>'
for k in (0,1): o+=disc_badge('check-circle-solid',430+k*200+170,276+136,BADGE,G)
o+=disc_badge('xmark-circle-solid',830+170,276,BADGE,P)+sticky(990,470,Y,8,3,110)
o+=icon('account',620,700,170,B)+a11y(668,612,30)
o+=''.join(icon('account',x,712,150,c) for x,c in ((780,SKIN[0]),(920,SKIN[2]),(1060,SKIN[1])))
header('cognitive-walkthrough-illustration',o)

# Assess: a checklist, the title as a bar, ticks and crosses.
o=card(120,30,160,200,rx=14)+f'<rect x="148" y="54" width="104" height="20" rx="6" fill="{B}"/>'
for k,ok_ in enumerate((True,False,True,False)):
    y=100+k*36
    o+=disc_badge('check-circle-solid' if ok_ else 'xmark-circle-solid',150,y,13,G if ok_ else P)+f'<rect x="174" y="{y-5}" width="{(80,70,90,60)[k]}" height="10" rx="5" fill="{GREY}"/>'
stage('cognitive-walkthrough-assess',o)

# Share a link: a screen and a link to it.
stage('cognitive-walkthrough-link',screen(60,40,200,'text')+icon('link-variant',318,150,128,R))

# Book the users: a calendar with one slot booked, the user (with the accessibility symbol) and a team member.
o=card(40,40,190,180,rx=14)+'<path d="M40 82 V54 Q40 40 54 40 H216 Q230 40 230 54 V82Z" fill="#ee6725"/>'
for i in range(3):
    for j in range(4):
        o+=f'<rect x="{58+j*42}" y="{100+i*38}" width="30" height="26" rx="5" fill="{G if (i,j)==(1,2) else "#e3e9f0"}"/>'
o+=icon('account',290,190,110,B)+a11y(322,122,20)+icon('account',362,206,80,SKIN[0])
stage('cognitive-walkthrough-book',o)

# Walk through: three screens along a dotted arrow.
o=''.join(screen(24+k*126,66,100,('form','text','form')[k])+f'<circle cx="{32+k*126}" cy="68" r="12" fill="{R}" stroke="#fff" stroke-width="3"/>' for k in range(3))
o+=f'<path d="M58 206 H332" stroke="{R}" stroke-width="6" stroke-dasharray="2 12" stroke-linecap="round" marker-end="url(#ah)"/>'
stage('cognitive-walkthrough-walk',o)

# Review each step: a screen under a magnifier with a question in it.
o=screen(60,40,180,'form')+f'<circle cx="290" cy="110" r="52" fill="#fff" fill-opacity=".85" stroke="{B}" stroke-width="10"/>'
o+=f'<path d="M327 147 L372 192" {st(16,B)}/>'+icon('help',290,110,70,R)
stage('cognitive-walkthrough-review',o)

# Report: an action plan, the title as a bar, the first item ticked.
o=card(110,24,180,212,rx=14)+f'<rect x="136" y="48" width="128" height="20" rx="6" fill="{B}"/>'
for k in range(4):
    y=96+k*34
    o+=f'<rect x="134" y="{y-10}" width="20" height="20" rx="4" fill="#fff" stroke="{B}" stroke-width="3"/>'+(check(144,y,.6,G,4.5) if k==0 else '')
    o+=f'<rect x="166" y="{y-5}" width="{(96,76,88,68)[k]}" height="10" rx="5" fill="{GREY}"/>'
stage('cognitive-walkthrough-report',o)

# Celebrate: confetti over two people.
CONF=[(92,62,20,R),(160,36,-25,G),(204,30,8,PK),(286,44,-8,BL),(130,104,-30,Y),(208,72,35,Y),(330,82,30,PK),(304,122,10,G)]
o=''.join(f'<rect x="{x-6}" y="{y-11}" width="12" height="22" rx="3" fill="{c}" transform="rotate({a} {x} {y})"/>' for x,y,a,c in CONF)
o+=icon('account',140,200,120,SKIN[0])+icon('account',260,200,120,B)
stage('cognitive-walkthrough-celebrate',o)

# The walkthrough log, with its words (allowed_text): five steps, the four questions as ticks and crosses, the problem
# found and the action for the plan.
LOG=[("Open the start page",(1,1,1,1),"",""),
     ("Choose Register",(1,0,1,1),"The Register button is light grey on white, and can't be reached with the keyboard","Raise the contrast, make it a real button"),
     ("Fill in personal details",(1,1,0,1),"The field Personal ID has no example; people type it in the wrong format","Add a hint, and accept both formats"),
     ("Upload a CV",(1,1,1,0),"An upload error is only shown as a red border; a screen reader says nothing","Show the error in text, and announce it"),
     ("Confirm",(1,1,1,1),"","")]
W,H=1500,588; X=[40,100,330,400,470,540,610,1000,1460]
o=allowed_text(40,58,'Walkthrough log · register as a job seeker',30,B,True,anchor="start")
o+=f'<rect x="40" y="88" width="1420" height="44" rx="6" fill="#e3e9f0"/>'
for x,hd in zip(X,("Step","Action","Q1","Q2","Q3","Q4","Problem found","Action plan")):
    o+=allowed_text(x+(12 if hd[0]!='Q' else 35),117,hd,17,B,True,anchor="start" if hd[0]!='Q' else "middle")
for r,(act,qs,prob,plan) in enumerate(LOG):
    y=140+r*86; bad=bool(prob)
    o+=f'<rect x="40" y="{y}" width="1420" height="78" rx="6" fill="{"#fff1ea" if bad else "#f6f8fa"}"/>'
    o+=f'<circle cx="68" cy="{y+39}" r="16" fill="{R}"/>'+allowed_text(68,y+46,str(r+1),18,'#fff',True)
    o+=allowed_lines(112,y+39,wrap(act,200,18,True),18,B,True,anchor="start")
    for k,q in enumerate(qs): o+=disc_badge('check-circle-solid' if q else 'xmark-circle-solid',X[2+k]+35,y+39,15,G if q else P)
    if prob: o+=allowed_lines(622,y+39,wrap(prob,370,16),16,"#3a4a5c",anchor="start")+allowed_lines(1012,y+39,wrap(plan,430,17,True),17,P,True,anchor="start")
panel('cognitive-walkthrough-log',o,W,H,white=False)
