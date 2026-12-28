# Chase the State: the header, on our board, the Essence state cards in three rows (green for the customer, yellow for the
# solution, blue for the endeavour), the achieved cards moved to the left and one card on its way there (a dotted arrow);
# the stages Lay out (three rows of cards), Walk the checklist (one card and its checklist, two items ticked), Move it
# left (two achieved cards with a tick, one moving left), Progress Poker (four poker cards showing 2, 3, 3 and 4 as pips,
# and a question badge: which state are we in?). No words in these. The example keeps its words (allowed_text), and
# so does the companion kit, four A4 pages (Progress Poker cards, row markers, facilitator sheet, results sheet) in
# svg/pr_chase-the-state-kit-<n>.svg, which make static/downloads/chase-the-state-kit.pdf and, from page 2, the
# preview static/images/chase-the-state-kit-printable.webp. All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,subprocess,textwrap
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

LIGHTS={LG:"#e3f2d1",Y:"#ffeab0",BL:"#d3edf9"}
def scard(x,y,w,c,lines=2,shadow=True):
    """A state card without words, w wide (4:5): a top bar in the alpha's colour, a bar for its name, lines for the
    checklist and a pill for its number."""
    h=w*1.25; u=w/100
    o=f'<g{" filter=\"url(#sh)\"" if shadow else ""}><rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(8*u)}" fill="#fff" stroke="{c}" stroke-width="{_n(3*u)}"/></g>'
    o+=f'<path d="M{_n(x)} {_n(y+16*u)} V{_n(y+8*u)} Q{_n(x)} {_n(y)} {_n(x+8*u)} {_n(y)} H{_n(x+w-8*u)} Q{_n(x+w)} {_n(y)} {_n(x+w)} {_n(y+8*u)} V{_n(y+16*u)}Z" fill="{c}"/>'
    o+=f'<rect x="{_n(x+16*u)}" y="{_n(y+30*u)}" width="{_n(68*u)}" height="{_n(10*u)}" rx="{_n(5*u)}" fill="{c}"/>'
    o+=''.join(f'<rect x="{_n(x+16*u)}" y="{_n(y+(52+k*16)*u)}" width="{_n((60,48,56)[k]*u)}" height="{_n(7*u)}" rx="{_n(3.5*u)}" fill="#a9b7c6"/>' for k in range(lines))
    o+=f'<rect x="{_n(x+20*u)}" y="{_n(y+h-22*u)}" width="{_n(60*u)}" height="{_n(10*u)}" rx="{_n(5*u)}" fill="{LIGHTS[c]}"/>'
    return o

# Header: on our board, three rows of state cards; achieved ones on the left, the rest on the right, one on its way.
o=card(240,200,1120,600,rx=20)
CW=118; GAP=136
for r,(c,done) in enumerate(((LG,3),(Y,2),(BL,2))):
    y=232+r*186
    for k in range(done): o+=scard(282+k*GAP,y,CW,c)
    for k in range(4): o+=scard(1318-CW-(3-k)*GAP,y,CW,c)
# the first yellow card on the right is next: the dotted arrow shows it moving to the left
o+=curve(f'M{1318-CW-3*GAP+20} 412 Q{(1318-CW-3*GAP+560+CW)/2} 382 {560+CW-14} 414',R,ARROW_HD*.75).replace('/>',' stroke-dasharray="2 22"/>',1)
header('chase-the-state-illustration',o)

# Lay out: three rows of six cards.
o=''
for r,c in enumerate((LG,Y,BL)):
    for k in range(6): o+=scard(32+k*58,18+r*80,50,c,shadow=True)
stage('chase-the-state-lay-out',o)

# Walk the checklist: one card, large, and its checklist; two items ticked.
o=f'<g filter="url(#sh)"><rect x="110" y="24" width="180" height="214" rx="16" fill="#fff" stroke="{BL}" stroke-width="6"/></g>'
o+=f'<path d="M110 60 V40 Q110 24 126 24 H274 Q290 24 290 40 V60Z" fill="{BL}"/>'+f'<rect x="138" y="80" width="124" height="18" rx="9" fill="{B}"/>'
for k,done in enumerate((True,True,False)):
    y=124+k*34
    o+=f'<rect x="138" y="{y}" width="22" height="22" rx="4" fill="#fff" stroke="{B}" stroke-width="3.5"/>'+(check(149,y+11,.7,G,5) if done else '')
    o+=f'<rect x="174" y="{y+7}" width="{(84,70,78)[k]}" height="9" rx="4.5" fill="#a9b7c6"/>'
stage('chase-the-state-checklist',o)

# Move it left: two achieved cards with a tick, the next one moving left over a dashed arrow, the rest waiting.
o=scard(34,120,54,BL)+scard(98,120,54,BL)+disc_badge('check-circle-solid',61,218,BADGE_ST,G)+disc_badge('check-circle-solid',125,218,BADGE_ST,G)
o+=scard(150,24,54,BL)+''.join(scard(206+k*60,120,52,BL) for k in range(3))
o+=curve('M232 112 C232 72 232 56 212 56',R,ARROW_ST*.8).replace('/>',' stroke-dasharray="8 7"/>',1)
stage('chase-the-state-move',o)

# Progress Poker: four cards with pips, 2, 3, 3 and 4, and the question which state we are in.
PIPS={2:[(0,-1),(0,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)]}
o=''
for k,(n,a) in enumerate(((2,-8),(3,-3),(3,3),(4,8))):
    cx,cy=86+k*76,146
    g=f'<g filter="url(#sh)"><rect x="{cx-31}" y="{cy-46}" width="62" height="92" rx="9" fill="#fff" stroke="{B}" stroke-width="4"/></g>'
    g+=''.join(f'<circle cx="{cx+dx*14}" cy="{cy+dy*22}" r="7" fill="{B}"/>' for dx,dy in PIPS[n])
    o+=f'<g transform="rotate({a} {cx} {cy})">{g}</g>'
o+=disc_badge('help-circle-solid',200,52,BADGE_ST*1.3,R)
stage('chase-the-state-poker',o)

# The example, with its words (allowed_text): seven alphas, the achieved states on the left, the rest on the right.
EXA=[("Stakeholders",LG,["Recognized","Represented","Involved"],["In Agreement","Satisfied for Deployment","Satisfied in Use"],None),
 ("Opportunity",LG,["Identified","Solution Needed"],["Value Established","Viable","Addressed","Benefit Accrued"],None),
 ("Requirements",Y,["Conceived","Bounded"],["Coherent","Acceptable","Addressed","Fulfilled"],None),
 ("Software System",Y,["Architecture Selected"],["Usable","Ready","Operational","Retired"],"Demonstrable"),
 ("Team",BL,["Seeded","Formed"],["Collaborating","Performing","Adjourned"],None),
 ("Way of Working",BL,["Principles Established","Foundation Established"],["In Use","In Place","Working Well","Retired"],None),
 ("Work",BL,["Initiated","Prepared"],["Started","Under Control","Concluded","Closed"],None)]
def ecard(x,y,c,name,k,n):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="118" height="76" rx="7" fill="#fff" stroke="{c}" stroke-width="2.5"/></g>'
    o+=f'<path d="M{x} {y+14} V{y+7} Q{x} {y} {x+7} {y} H{x+111} Q{x+118} {y} {x+118} {y+7} V{y+14}Z" fill="{c}"/>'
    o+=allowed_lines(x+59,y+34,wrap(name,104,12.5,True),12.5,B,True,lh=1.1)
    o+=f'<rect x="{x+14}" y="{y+60}" width="90" height="10" rx="5" fill="{LIGHTS[c]}"/>'+allowed_text(x+59,y+68.5,f'{k} / {n}',9,B,True)
    return o
o=''
for r,(alpha,c,done,todo,between) in enumerate(EXA):
    y=32+r*89; n=len(done)+len(todo)+(1 if between else 0)
    o+=allowed_lines(166,y+40,wrap(alpha,110,15,True),15,B,True,anchor="end")
    for k,s in enumerate(done): o+=ecard(180+k*125,y,c,s,k+1,n)
    if between: o+=ecard(447,y,c,between,len(done)+1,n)
    for j,s in enumerate(todo): o+=ecard(948-(len(todo)-1-j)*125,y,c,s,n-len(todo)+j+1,n)
o+=allowed_text(368,700,'Achieved',19,G,True)+allowed_text(814,700,'Not yet achieved',19,P,True)
panel('chase-the-state-example',f'<g transform="scale(1.275)">{o}</g>',1530,908,white=False)

# The companion kit: four A4 landscape pages, with their words (allowed_text), as first drawn on 2026-12-22.
W,H=842,595; K="#000"
def page(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>{body}</svg>'
def tx(x,y,s,fs,col=B,bold=False,anchor="middle"): return allowed_text(x,y,s,fs,col,bold,anchor)
def cuts(cols,rows):
    cw,ch=W/cols,H/rows; o=''
    for i in range(1,cols): o+=f'<line x1="{i*cw}" y1="0" x2="{i*cw}" y2="{H}" stroke="#9aa7b5" stroke-width=".8" stroke-dasharray="6 5"/>'
    for j in range(1,rows): o+=f'<line x1="0" y1="{j*ch}" x2="{W}" y2="{j*ch}" stroke="#9aa7b5" stroke-width=".8" stroke-dasharray="6 5"/>'
    return o
foot=lambda x,y: tx(x,y,"Chase the State · Open Practice Library",6.5,"#9aa7b5",False,"end")
cw,ch=W/4,H/2
pages=[]
# page 1: Progress Poker cards, one set per player
o=''
for k,(n,l) in enumerate([("0","Not started"),("1","State 1"),("2","State 2"),("3","State 3"),("4","State 4"),("5","State 5"),("6","State 6"),("?","Not sure")]):
    x,y=(k%4)*cw,(k//4)*ch; c=R if n=="?" else B
    o+=f'<rect x="{x+14}" y="{y+14}" width="{cw-28}" height="{ch-28}" rx="14" fill="none" stroke="{c}" stroke-width="3"/>'
    o+=tx(x+34,y+50,n,22,c,True,"start")+tx(x+cw-34,y+ch-34,n,22,c,True,"end")
    o+=tx(x+cw/2,y+ch*.58,n,110,c,True)+tx(x+cw/2,y+ch*.76,l,16,c,True)
    o+=tx(x+cw/2,y+36,"Progress Poker",9,"#5d7a99")+foot(x+cw-20,y+ch-6)
pages.append(page(o+cuts(4,2)))
# page 2: alpha row markers, own wording
AL=[("Stakeholders",LG,6,"The people, groups and organisations who affect the system, or are affected by it."),
    ("Opportunity",LG,6,"The reason for the work: a need, a problem or a chance to deliver value."),
    ("Requirements",Y,6,"What the system has to do to seize the opportunity and satisfy the stakeholders."),
    ("Software System",Y,6,"The software, hardware and data that deliver the value."),
    ("Team",BL,5,"The people who build, change and support the system together."),
    ("Way of Working",BL,6,"The practices, tools and agreements the team uses to do the work."),
    ("Work",BL,6,"The activity of building the system: planned, in progress and done.")]
o=''
for k,(a,c,n,d) in enumerate(AL):
    x,y=(k%4)*cw,(k//4)*ch
    o+=f'<rect x="{x+14}" y="{y+14}" width="{cw-28}" height="{ch-28}" rx="14" fill="#fff" stroke="{c}" stroke-width="3"/><path d="M{x+14} {y+80} V{y+28} a14 14 0 0 1 14 -14 H{x+cw-28} a14 14 0 0 1 14 14 V{y+80} Z" fill="{c}"/>'
    o+=''.join(tx(x+cw/2,y+52+(i-(len(ls)-1)/2)*22,l,19,B,True) for ls in [textwrap.wrap(a,12)] for i,l in enumerate(ls))
    o+=''.join(tx(x+cw/2,y+120+i*17,l,12.5,B) for i,l in enumerate(textwrap.wrap(d,24)))
    o+=f'<rect x="{x+40}" y="{y+ch-90}" width="{cw-80}" height="34" rx="8" fill="{c}" opacity=".5"/>'+tx(x+cw/2,y+ch-67,f"{n} states",14,B,True)
    o+=tx(x+cw/2,y+ch-36,"Row marker",9,"#5d7a99")+foot(x+cw-20,y+ch-6)
x,y=3*cw,ch
o+=f'<rect x="{x+14}" y="{y+14}" width="{cw-28}" height="{ch-28}" rx="14" fill="none" stroke="{B}" stroke-width="3" stroke-dasharray="8 6"/>'
o+=tx(x+cw/2,y+70,"Achieved",22,G,True)+f'<path d="M{x+cw/2+40} {y+100} H{x+cw/2-40} M{x+cw/2-26} {y+88} L{x+cw/2-42} {y+100} L{x+cw/2-26} {y+112}" fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
o+=f'<line x1="{x+40}" y1="{y+ch/2}" x2="{x+cw-40}" y2="{y+ch/2}" stroke="{B}" stroke-width="1.5"/>'
o+=f'<path d="M{x+cw/2-40} {y+ch-110} H{x+cw/2+40} M{x+cw/2+26} {y+ch-122} L{x+cw/2+42} {y+ch-110} L{x+cw/2+26} {y+ch-98}" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'+tx(x+cw/2,y+ch-60,"Not yet achieved",19,P,True)
o+=tx(x+cw/2,y+36,"Table divider",9,"#5d7a99")+foot(x+cw-20,y+ch-6)
pages.append(page(o+cuts(4,2)))
# page 3: facilitator sheet, black and white
o=tx(40,56,"Chase the State · facilitator sheet",22,K,True,"start")
o+=tx(40,80,"30 to 60 minutes · 1 to 9 people · you need the Essence alpha state cards, this kit, and a large table",12,"#444",False,"start")
steps=[("1 · Lay out","Put a row marker on the table for each alpha. Lay its state cards next to it, first state on the left, final state on the right. Put the divider card at the top of the table."),
 ("2 · Walk the checklist","Start with the first state card of Stakeholders. Read the checklist out loud and ask: has the team achieved this state?"),
 ("3 · Move it left","Achieved? Move the card to the left and continue with the next state. Stop at the first state the team hasn't achieved, or when you run out of states."),
 ("4 · Progress Poker","Not clear which state an alpha is in? Everyone picks a Progress Poker card (0 = not even the first state, ? = not sure) and all reveal at once. The highest and lowest explain their choice, then vote again."),
 ("5 · Repeat","Do the same for Opportunity, Requirements, Software System, Team, Way of Working and finally Work."),
 ("6 · Capture","Fill in the results sheet: the state each alpha reached, and the risks, issues and actions you found.")]
y=120
for h_,d in steps:
    o+=tx(40,y,h_,13,K,True,"start"); ls=textwrap.wrap(d,92)
    o+=''.join(tx(220,y+j*16,l,12,K,False,"start") for j,l in enumerate(ls)); y+=16*len(ls)+14
y+=6; o+=tx(40,y,"Two passes",13,K,True,"start")
for j,l in enumerate(textwrap.wrap("First pass: reflect on each card intuitively, without worrying about the details. Second pass: work backwards and check off the individual checklist items.",92)): o+=tx(220,y+j*16,l,12,K,False,"start")
y+=50; o+=tx(40,y,"What to look for",13,K,True,"start")
for j,l in enumerate(textwrap.wrap("Checklist items skipped in a state the team says it has passed. Alphas that lag far behind the others. Disagreement in Progress Poker: it often points to a risk nobody has named yet.",92)): o+=tx(220,y+j*16,l,12,K,False,"start")
o+=tx(40,H-44,"The Essence alpha state cards are not part of this kit. Download them for free from ivarjacobson.com/publications/cards/alpha-state-cards-pdf-version",10,"#444",False,"start")
o+=tx(40,H-30,"(Copyright © Ivar Jacobson International, not covered by the Creative Commons licence of this kit).",10,"#444",False,"start")
o+=tx(W-40,H-14,"Open Practice Library · openpracticelibrary.com/practice/chase-the-state",8,"#555",False,"end")
pages.append(page(o))
# page 4: results sheet
o=tx(40,50,"Chase the State · results",22,K,True,"start")+tx(W-40,50,"Team: ______________________   Date: ____________",12,K,False,"end")
cols=[("Alpha",120),("State reached",92),("Next state",120),("Risks and issues",220),("Actions",170),("Owner",40+40)]
x0,y0,rh=40,72,62; xs=[x0]
for _,w in cols: xs.append(xs[-1]+w)
o+=f'<rect x="{x0}" y="{y0}" width="{xs[-1]-x0}" height="30" fill="#eee" stroke="{K}"/>'
o+=''.join(tx(xs[i]+8,y0+20,c,11.5,K,True,"start") for i,(c,_) in enumerate(cols))
for r,(a,c,n,d) in enumerate(AL):
    y=y0+30+r*rh
    o+=f'<rect x="{x0}" y="{y}" width="{xs[-1]-x0}" height="{rh}" fill="#fff" stroke="{K}"/>'
    o+=tx(xs[0]+8,y+rh/2+4,a,12,K,True,"start")+tx(xs[1]+46,y+rh/2+4,f"___ / {n}",12,K)
for xx in xs[1:-1]: o+=f'<line x1="{xx}" y1="{y0}" x2="{xx}" y2="{y0+30+7*rh}" stroke="{K}"/>'
o+=tx(W-40,H-14,"Open Practice Library · openpracticelibrary.com/practice/chase-the-state",8,"#555",False,"end")
pages.append(page(o))
files=[]
for k,pg in enumerate(pages):
    name=f'pr_chase-the-state-kit-{k+1}'; files.append(SVG+name+'.svg')
    if not kept(name): open(SVG+name+'.svg','w').write(pg)
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/chase-the-state-kit.pdf']+files,check=True)
subprocess.run(['rsvg-convert','-w','1400',files[1],'-o',S+'chase-the-state-kit-printable.png'],check=True)
save_webp(S+'chase-the-state-kit-printable.png','static/images/chase-the-state-kit-printable.webp')
