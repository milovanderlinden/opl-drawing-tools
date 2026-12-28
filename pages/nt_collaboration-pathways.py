# Collaboration Pathways: the header, three groups of people (account-group) in pink, yellow and green circles, each
# with an arrow its own way, joined by dotted lines to a shared circle with the joint objective (bullseye), and a big
# orange arrow leading out of it; the stages Social contract (a document with a signature), Foundation (a note per
# party and per question), Joint vision (vision, outcomes and objectives as eye-solid, triangle-flag and bullseye on
# notes) and Revisit (a calendar in a circular arrow). No words in these. The two options (team and ecosystem), the two
# step canvases and the example board keep their words (allowed_text). All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

LIL="#dccff2"; GREYC="#e3e9f0"; AR="#3f5f80"
def out_arrow(x,y,a,l,c=AR,w=ARROW_HD*.7):
    """A straight arrow from x y, l long, at angle a (degrees, 0 = right, counter-clockwise)."""
    r=math.radians(a); return arrow(x,y,x+l*math.cos(r),y-l*math.sin(r),c,w)

# Header: the three groups around the joint objective, the big arrow out.
CX,CY=760,520
o=f'<circle cx="{CX}" cy="{CY}" r="290" fill="#f1f4f8"/>'
for (x,y,c,a) in ((560,330,PK,120),(560,700,Y,210),(980,720,LG,-40)):
    o+=f'<path d="M{CX} {CY} L{x} {y}" stroke="#7d93ab" stroke-width="5" stroke-dasharray="2 14" stroke-linecap="round"/>'
    rr=math.radians(a); o+=out_arrow(x+92*math.cos(rr),y-92*math.sin(rr),a,110)
    o+=f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="86" fill="{c}"/></g>'+icon('account-group',x,y+4,112,SKIN[2])
o+=f'<g filter="url(#sh)"><circle cx="{CX}" cy="{CY}" r="104" fill="{LIL}"/></g>'+icon('bullseye',CX,CY,120,B)
o+=big_arrow(CX+70,CY-70,1190,220,R)
header('collaboration-pathways-illustration',o)

# Social contract: a document with lines and a signature.
o=card(110,30,180,200,rx=12)+''.join(f'<rect x="136" y="{58+k*30}" width="{(128,98,118,88)[k]}" height="11" rx="5.5" fill="#a9b7c6"/>' for k in range(4))
o+=icon('signature',200,196,86,B)
stage('collaboration-pathways-contract',o)

# Foundation: a note for each party (pink, yellow, green) for each of the four questions.
o=''.join(sticky(110+k*90+(j%2)*3,46+j*56,c,(-2,1,-1,2)[j],2,60) for k,c in enumerate((PK,Y,LG)) for j in range(4))
stage('collaboration-pathways-foundation',o)

# Joint vision: from the vision to the outcomes to the objectives.
o=''
for k,(name,x) in enumerate((('eye-solid',72),('triangle-flag',200),('bullseye',328))):
    o+=sticky(x,130,Y,(-2,1,-1)[k],0,90)+icon(name,x,130,54,B)
    if k<2: o+=arrow(x+50,130,x+80,130,B,6)
stage('collaboration-pathways-vision',o)

# Revisit: a calendar inside a circular arrow.
o=carrow(200,136,96,250,560,R,10)
o+=card(140,92,120,86,rx=10)+'<path d="M140 112 V102 Q140 92 150 92 H250 Q260 92 260 102 V112Z" fill="#154273"/>'
o+=''.join(f'<rect x="{152+j*26}" y="{124+i*22}" width="20" height="14" rx="3" fill="{G if (i,j)==(0,3) else GREYC}"/>' for i in range(2) for j in range(4))
stage('collaboration-pathways-revisit',o)

# The two options, with their words: a team, and an ecosystem.
def person(x,y,c,r=37):
    return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/></g>'+icon('account',x,y+2,r*1.1,SKIN[0])
o=f'<circle cx="320" cy="288" r="216" fill="{GREYC}"/>'
for x,y,c,lab,a in ((200,200,BL,'Person A',18),(184,376,LG,'Person B',90),(472,312,OR,'Person C',98),(344,120,"#cfe0f5",'Person D',60),(360,464,Y,'Person E',225)):
    rr=math.radians(a); o+=out_arrow(x+40*math.cos(rr),y-40*math.sin(rr),a,52,AR,5)
    o+=person(x,y,c)+allowed_text(x,y+56,lab,13,B,True)
o+=f'<g filter="url(#sh)"><circle cx="320" cy="288" r="76" fill="{LIL}"/></g>'+allowed_lines(320,288,['Team','objective'],19,B,True)
o+=big_arrow(374,234,578,46,R,14)+allowed_text(682,88,'Customer success',19,P,True)
panel('collaboration-pathways-team',f'<g transform="scale(1.25)">{o}</g>',1000,700,white=False)
o=f'<circle cx="352" cy="296" r="232" fill="{GREYC}"/>'
for x,y,c,a in ((240,216,PK,130),(464,224,Y,15),(344,424,LG,80)):
    o+=f'<circle cx="{x}" cy="{y}" r="76" fill="none" stroke="#9aabbd" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>'
    for k in range(7):
        t_=math.radians(90+k*360/7); o+=f'<rect x="{x+76*math.cos(t_)-14:.0f}" y="{y-76*math.sin(t_)-9:.0f}" width="28" height="18" rx="4" fill="#fff" stroke="{B}" stroke-width="2"/>'
    rr=math.radians(a); o+=out_arrow(x+50*math.cos(rr)*(1 if a!=80 else .6),y-50*math.sin(rr)*(1 if a!=80 else 1.5),a,52,"#4a86e8",7)
    o+=person(x,y,c)
o+=big_arrow(476,112,612,44,R,14)+allowed_text(702,88,'Ecosystem success',17,P,True)+allowed_text(352,560,'Ecosystem',21,B,True)
panel('collaboration-pathways-ecosystem',f'<g transform="scale(1.25)">{o}</g>',1000,720,white=False)

# Step 1, with its words: the parties in columns, the four questions in rows, the goals row outlined, to joint goals.
def qcell(x,y,w,h,head,q,fs=7.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{GREYC}"/>'+allowed_text(x+10,y+19,head,13,B,True,anchor="start")+allowed_lines(x+10,y+h-22,wrap(q,w-16,fs),fs,"#5b7290",anchor="start",lh=1.3)
PAR=((PK,'Party A'),(Y,'Party B'),(LG,'Party C'))
o=allowed_text(16,26,'Step 1 · Build a foundation based on trust',15,B,True,anchor="start")
for k,(c,p) in enumerate(PAR): o+=f'<rect x="{154+k*165}" y="38" width="156" height="17" rx="4" fill="{c}"/>'+allowed_text(232+k*165,51,p,10.5,B,True)
ROWS1=[('Motivation','Why do I want to work together, and with this customer? Incentives drive behaviour!',(2,1,2)),
       ('Aspiration','What does MY dream with this customer look like?',(1,2,2)),
       ('Goals','What are MY measurable outcomes? Make them SMART.',(3,2,1)),
       ('Concerns','What concerns do I have about achieving this success, towards the customer and the other parties?',(2,1,2))]
for r,(head,q,ns) in enumerate(ROWS1):
    y=64+r*69; o+=qcell(16,y,128,62,head,q)
    for k,(c,_) in enumerate(PAR):
        o+=f'<rect x="{154+k*165}" y="{y}" width="156" height="62" rx="6" fill="#fff" stroke="#d5dde6" stroke-width="1.5"/>'
        o+=''.join(sticky(178+k*165+j*38,y+29,c,(-2,1,-1)[j],0,32) for j in range(ns[k]))
o+=f'<rect x="148" y="199" width="500" height="72" rx="10" fill="none" stroke="{R}" stroke-width="2.2" stroke-dasharray="7 5"/>'
o+=arrow(650,234,690,234,R,3)+f'<rect x="696" y="210" width="90" height="48" rx="8" fill="#fff" stroke="{R}" stroke-width="2.2"/>'+allowed_lines(741,234,['Joint','goals'],12,P,True)
panel('collaboration-pathways-step-1',f'<g transform="scale(1.875)">{o}</g>',1500,660,white=False)

# Step 2, with its words: the three rows for the parties together, and the governance to agree on.
o=allowed_text(16,26,'Step 2 · Set a joint vision and goals',15,B,True,anchor="start")
o+=card(160,38,340,22,'#fff',rx=6)
for k,(c,p) in enumerate(PAR):
    o+=f'<rect x="{168+k*110}" y="42" width="94" height="14" rx="4" fill="{c}"/>'+allowed_text(215+k*110,53,p,10,B,True)
    if k<2: o+=allowed_text(268+k*110,54,'+',13,B,True)
ROWS2=[('Vision','What is our joint vision for our customer?',BL,1),('Desired outcomes','What does success look like for our team, the ecosystem?',BL,3),
       ('Measurable objectives','The goal for the team, in the context of the target customer. Our SMART measurable objectives.',OR,4)]
for r,(head,q,c,n) in enumerate(ROWS2):
    y=72+r*69
    o+=f'<rect x="16" y="{y}" width="134" height="62" rx="5" fill="{GREYC}"/>'+allowed_lines(26,y+(14 if len(head)<10 else 20),wrap(head,120,12,True),12,B,True,anchor="start",lh=1.1)
    o+=allowed_lines(26,y+(44 if len(head)<10 else 50),wrap(q,124,7),7,"#5b7290",anchor="start",lh=1.25)
    o+=f'<rect x="160" y="{y}" width="340" height="62" rx="6" fill="#fff" stroke="#d5dde6" stroke-width="1.5"/>'
    o+=''.join(sticky(188+j*44,y+30,c,(-1,1,-1.5,1)[j],0,36) for j in range(n))
    if r<2: o+=f'<path d="M330 {y+63} V{y+70}" {st(1.5,"#9aabbd")} marker-end="url(#ah)"/>'
o+=arrow(503,241,538,241,R,3)+f'<rect x="544" y="168" width="234" height="132" rx="10" fill="#fff" stroke="{R}" stroke-width="2.2"/>'
o+=allowed_text(558,190,'Agree on governance',13,P,True,anchor="start")
o+=''.join(allowed_text(566,214+k*19,'· '+s,11,B,anchor="start") for k,s in enumerate(('Iterations: how often do we revisit?','Communication','Meetings','Tracking progress')))
panel('collaboration-pathways-step-2',f'<g transform="scale(1.875)">{o}</g>',1500,585,white=False)

# The example board, with its words: the social contract, the foundation and the joint vision.
o=allowed_text(16,24,'Collaborative Pathways board',15,B,True,anchor="start")
o+=f'<rect x="16" y="38" width="768" height="174" rx="8" fill="#eef1f5"/><path d="M16 58 V46 Q16 38 24 38 H776 Q784 38 784 46 V58Z" fill="#5b7a99"/>'
o+=allowed_text(400,53,'1 · Social contract: how we want to work together, including what we value',11.5,'#fff',True)
for x,y,c,s,r in ((114,122,PK,'Be open about incentives',-3),(252,154,Y,'Assume good intent',2),(392,118,PK,'Decide together, not by size',-2),(530,158,Y,'No surprises',3),(668,122,PK,'Customer first',-1)):
    o+=text_sticky(x,y,c,s,96,10,r)
o+=f'<rect x="16" y="224" width="372" height="28" rx="6" fill="#e3f2c0"/>'+allowed_text(202,243,'2 · Foundation based on trust',12,B,True)
o+=f'<rect x="410" y="224" width="374" height="28" rx="6" fill="{LG}"/>'+allowed_text(597,243,'3 · Set joint vision and goals',12,B,True)
for r,head in enumerate(('Motivation','Aspiration','Goals','Concerns')):
    y=294+r*72
    o+=f'<rect x="16" y="{y-29}" width="86" height="60" rx="6" fill="{GREYC}"/>'+allowed_text(59,y+4,head,10,B,True)
    o+=text_sticky(141,y,PK,'Party A',58,8)+text_sticky(210,y,Y,'Party B',58,8)
o+=arrow(256,437,296,437,R,4)+text_sticky(341,437,LG,'Common goals',74,10.5)
for k,(x,s) in enumerate(((474,'Vision'),(594,'Desired outcomes'),(714,'Measurable objectives'))):
    o+=text_sticky(x,334,Y,s,96,10.5)
    if k<2: o+=arrow(x+50,334,x+70,334,B,3)
o+=text_sticky(474,428,Y,'Plan to come to a plan',84,9.5)+text_sticky(598,430,OR,'Multiple iterations',104,12.5)
o+=curve('M676 372 C708 384 704 430 656 432',R,2.4).replace('/>',' stroke-dasharray="6 4"/>',1).replace(' marker-end="url(#ah)"','')
panel('collaboration-pathways-board',f'<g transform="scale(1.875)">{o}</g>',1500,1060,white=False)
