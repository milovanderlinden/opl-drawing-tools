# Behavior-Driven Development: the header, the business side and a developer sharing one speech bubble with the
# three steps of a scenario (given, when, then: orange keywords, as bars, not words) and a green check; and the
# stages Discover, Formulate and Automate. Icons from Material Design Icons (the icons of these names): user-bag, learning, check-circle-solid and check.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

BIZ,DEV="#2c5a8c","#5b7fa6"

# Header
o=icon('user-bag',380,640,230,BIZ)+icon('learning',1220,640,230,DEV)
o+=('<g filter="url(#sh)"><path d="M584 250 H1016 Q1040 250 1040 274 V556 Q1040 580 1016 580 H900 L980 640 L820 580 '
    'H780 L620 640 L700 580 H584 Q560 580 560 556 V274 Q560 250 584 250Z" fill="#fff"/></g>')
for i,(kw,l) in enumerate(((70,220),(56,180),(58,240))):
    y=316+i*84
    o+=f'<path d="M610 {y} H{610+kw}" {st(16,R)}/><path d="M730 {y} H{730+l}" {st(12,"#b0bfd0")}/>'
o+=ok(1040,560,54)
header('behavior-driven-development-illustration',o)

# Discover: the business side and the developer explore examples on sticky notes.
o=icon('user-bag',80,200,96,BIZ)+icon('learning',320,200,96,DEV)
for i,row in enumerate(((Y,BL,BL),(LG,LG,PK))):
    for j,c in enumerate(row): o+=sticky(152+j*50,62+i*52,c,0,0,44,44)
stage('behavior-driven-development-discover',o)

# Formulate: the examples written down as a scenario.
o=card(70,30,260,200,rx=12)
for i,(kw,l) in enumerate(((40,110),(32,90),(34,120))):
    y=76+i*54
    o+=f'<path d="M96 {y} H{96+kw}" {st(12,R)}/><path d="M170 {y} H{170+l*.9:.0f}" {st(10,"#b0bfd0")}/>'
stage('behavior-driven-development-formulate',o)

# Automate: the scenarios run as tests, all passing.
o='<g filter="url(#sh)"><rect x="60" y="30" width="280" height="200" rx="12" fill="#2b3440"/></g>'
for i,c in enumerate(("#f7a8b8","#ffd166","#b8e08a")): o+=f'<circle cx="{86+i*20}" cy="52" r="6" fill="{c}"/>'
for y,l in ((96,150),(136,120),(176,170)): o+=icon('check',98,y,50,G)+f'<path d="M134 {y} H{134+l}" {st(9,"#9aa5b1")}/>'
stage('behavior-driven-development-automate',o)

# The example map, with its words (allowed_text): a story on top, three rules under it, the example scenarios under
# each rule and two questions on the side, on our sticky notes (2026-12-28).
RED="#f08a94"
NW=250; F_=40
o=text_sticky(560,150,Y,"Story",NW,F_,-1)
o+=text_sticky(1060,150,RED,"Questions",NW,F_,3)+text_sticky(1150,220,RED,"Questions",NW,F_,-2)
for k,n in enumerate((1,2,2)):
    x=270+k*290
    o+=text_sticky(x,400,BL,"Rule",NW,F_,(-1,1,-1.5)[k])
    for j in range(n): o+=text_sticky(x,630+j*230,LG,"Example scenario",NW,F_,(1,-1)[j])
panel('example-mapping',o,1400,1000,white=False)
