# Contract-First Development: the header, the UI team (two people, account, with an orange laptop) and the service
# team (two people with a blue laptop) on either side of the contract (a document with code-tags and a tick badge),
# joined by dotted lines; the stages Agree (two people and the contract), Write (the contract as code), Mock and
# generate (the contract, an arrow, a server) and Build (both laptops, a tick). The panels: OpenAPI (the code and the
# documentation generated from it), AsyncAPI (a publisher, package-variant-closed, a channel, its payload and three
# subscribers: a document, a box and a bell), the outputs (the contract and six cards: server stub, client code
# code-tags, mock server, contract tests flask, documentation and the definition of done clipboard-check) and
# parallel work (a wait without a contract, warning-circle-solid; side by side with one, two ticks). No words.
# All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

CODE="#1f2d3d"; GREY="#a9b7c6"; UI=R; SV="#8fd3f4"
def contract_doc(x,y,w,badge=True):
    """The contract: a white document w wide (3:4) with a folded corner, code brackets, lines and a tick badge."""
    h=w*1.33; f=w*.2; u=w/100
    o=f'<g filter="url(#sh)"><path d="M{_n(x)} {_n(y)} H{_n(x+w-f)} L{_n(x+w)} {_n(y+f)} V{_n(y+h)} H{_n(x)}Z" fill="#fff"/></g>'
    o+=f'<path d="M{_n(x+w-f)} {_n(y)} V{_n(y+f)} H{_n(x+w)}" fill="#e3e9f0"/>'+icon('code-tags',x+w*.45,y+h*.24,w*.56,B)
    o+=''.join(f'<rect x="{_n(x+16*u)}" y="{_n(y+(58+k*15)*u)}" width="{_n((72,58,72,46)[k]*u)}" height="{_n(6*u)}" rx="{_n(3*u)}" fill="{GREY}"/>' for k in range(4))
    if badge: o+=disc_badge('check-circle-solid',x+w*.84,y+h*.86,max(BADGE_ST,w*.17),G)
    return o
def laptop_(x,y,w,c):
    """A laptop w wide in colour c: the lid with a light screen, and a dark base."""
    h=w*.62; return f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(w*.06)}" fill="{c}"/><rect x="{_n(x+w*.08)}" y="{_n(y+w*.08)}" width="{_n(w*.84)}" height="{_n(h-w*.16)}" rx="{_n(w*.03)}" fill="#e3e9f0"/><rect x="{_n(x-w*.1)}" y="{_n(y+h+w*.02)}" width="{_n(w*1.2)}" height="{_n(w*.08)}" rx="{_n(w*.04)}" fill="#4f6f96"/>'
def server_(x,y,w):
    h=w*1.35; o=f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(w*.12)}" fill="#8aa0b8"/>'
    for k in range(3): o+=f'<rect x="{_n(x+w*.14)}" y="{_n(y+w*.14+k*w*.38)}" width="{_n(w*.72)}" height="{_n(w*.28)}" rx="{_n(w*.05)}" fill="#4f6f96"/><circle cx="{_n(x+w*.72)}" cy="{_n(y+w*.28+k*w*.38)}" r="{_n(w*.05)}" fill="{G}"/>'
    return o
def code_block(x,y,w,h,rows):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.04:.0f}" fill="{CODE}"/></g>'
    for k,(ind,l,c) in enumerate(rows): o+=f'<rect x="{x+w*(.1+ind*.05):.0f}" y="{y+h*.1+k*h*.8/len(rows):.0f}" width="{w*l:.0f}" height="{h*.035:.0f}" rx="{h*.0175:.1f}" fill="{c}"/>'
    return o

# Header: the two teams with their laptops, the contract between them.
o=f'<path d="M680 540 H716 M884 540 H920" stroke="#9aabbd" stroke-width="8" stroke-dasharray="2 18" stroke-linecap="round"/>'
o+=icon('account',520,400,170,SKIN[1])+icon('account',600,420,170,SKIN[2])+laptop_(497,540,140,UI)
o+=icon('account',1000,400,170,SKIN[1])+icon('account',1080,420,170,SKIN[2])+laptop_(977,540,140,SV)
o+=contract_doc(725,400,150)
header('contract-first-development-illustration',o)

# Agree: two people and the contract between them.
stage('contract-first-development-agree',icon('account',80,150,150,SKIN[1])+contract_doc(130,26,150)+icon('account',330,150,150,SKIN[2]))

# Write: the contract, written as code.
stage('contract-first-development-write',code_block(60,40,280,180,[(0,.42,SV),(1,.52,Y),(2,.36,SV),(0,.6,Y),(1,.32,SV),(2,.46,Y)]))

# Mock and generate: from the contract, a mock server.
stage('contract-first-development-mock',contract_doc(70,30,150)+big_arrow(244,130,300,130,R,ARROW_ST*1.5)+server_(300,70,80))

# Build: the two teams build at the same time, against the contract.
stage('contract-first-development-build',laptop_(62,90,124,UI)+laptop_(232,90,124,SV)+disc_badge('check-circle-solid',200,60,BADGE_ST,G))

# OpenAPI: the contract as code, and the documentation generated from it: four operations, each with its method badge.
o=code_block(80,60,320,620,[(0,.4,SV),(0,.3,Y),(1,.46,SV),(1,.36,LG),(0,.28,Y),(1,.42,SV),(2,.34,LG),(2,.48,Y),(1,.3,SV),(2,.38,LG),(0,.32,Y),(1,.44,SV),(2,.4,LG)])
o+=big_arrow(440,370,500,370,R,ARROW_PN)
o+=card(530,90,600,560,rx=10)
for k,(c,l) in enumerate(((SV,.5),(G,.45),(SV,.55),(P,.48))):
    y=124+k*130
    o+=f'<rect x="560" y="{y}" width="540" height="96" rx="10" fill="#fff" stroke="{c}" stroke-width="4"/><rect x="584" y="{y+33}" width="96" height="30" rx="7" fill="{c}"/><rect x="702" y="{y+41}" width="{540*l*.6:.0f}" height="14" rx="7" fill="#c7d3df"/>'
panel('contract-first-development-openapi',o,white=False)

# AsyncAPI: a publisher, the channel and its payload, three subscribers.
o=card(40,320,140,140,rx=10)+icon('package-variant-closed',110,390,84,OR)
o+=big_arrow(196,390,282,390,R,ARROW_PN)
o+=f'<g filter="url(#sh)"><rect x="300" y="340" width="350" height="100" rx="50" fill="{B}"/></g>'+''.join(f'<rect x="{372+k*80}" y="376" width="48" height="28" rx="6" fill="#d5dde6"/>' for k in range(3))
o+=f'<path d="M475 446 V510" stroke="#9aabbd" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round"/>'
o+=card(380,520,200,120,rx=10)+''.join(f'<rect x="404" y="{548+k*30}" width="{(150,110,124)[k]}" height="12" rx="6" fill="{(B,SV,Y)[k]}"/>' for k in range(3))
for y,name,c in ((140,'file-document',"#8aa0b8"),(390,'package-variant-closed',B),(640,'bell',B)):
    o+=f'<path d="M660 390 L870 {y}" {st(5,"#9aabbd")} marker-end="url(#ah)"/>'+card(890,y-70,240,140,rx=10)+icon(name,1010,y,84,c)
panel('contract-first-development-asyncapi',o,white=False)

# The outputs: from the contract, six cards.
o=contract_doc(530,300,140)
for k,(x,y,c,body) in enumerate(((80,90,SV,server_(205,100,56)),(80,330,R,icon('code-tags',230,410,92,R)),(80,570,LG,server_(205,580,56)),
                                 (850,90,G,icon('flask',1000,170,92,G)),(850,330,B,icon('file-document',1000,410,92,"#8aa0b8")),(850,570,Y,icon('clipboard-check',1000,650,92,B)))):
    o+=card(x,y,270,160,rx=10)+f'<rect x="{x}" y="{y}" width="10" height="160" rx="4" fill="{c}"/>'+body
    o+=f'<path d="M{520 if x<500 else 680} 400 L{x+280 if x<500 else x-10} {y+80}" {st(5,"#9aabbd")} marker-end="url(#ah)"/>'
panel('contract-first-development-outputs',o,white=False)

# Parallel work: without a contract the UI waits for the service, late; with one, both run side by side, on time.
o=f'<rect x="40" y="60" width="1120" height="320" rx="20" fill="#eef1f5"/><rect x="40" y="420" width="1120" height="320" rx="20" fill="#eef1f5"/>'
o+=f'<rect x="100" y="130" width="470" height="70" rx="10" fill="{SV}"/><rect x="100" y="250" width="470" height="70" rx="10" fill="#dde3ea"/><rect x="580" y="250" width="380" height="70" rx="10" fill="{R}"/>'
o+=disc_badge('warning-circle-solid',1060,285,BADGE*1.3,P)
o+=contract_doc(60,450,72,False)+f'<rect x="170" y="480" width="780" height="70" rx="10" fill="{SV}"/><rect x="170" y="600" width="780" height="70" rx="10" fill="{R}"/>'
o+=disc_badge('check-circle-solid',1040,515,BADGE,G)+disc_badge('check-circle-solid',1040,635,BADGE,G)
panel('contract-first-development-parallel',o,white=False)
