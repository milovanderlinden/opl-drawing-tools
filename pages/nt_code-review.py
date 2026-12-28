# Code Review: the header and the seven stages, in the style of Continuous Integration: an editor card with removed
# lines (orange, an MDI minus) and added lines (green, an MDI plus), review comments as white cards with a shadow,
# reviewers as MDI people, our timers, our arrows, commits as white discs with a shadow and a dot, and check badges.
# The header, on our board: the change, two comments linked to the changed lines, two reviewers and a check. The
# stages: inspection (three people, one the moderator, and our timer of 60 minutes), walkthrough (one person points at
# the code with our arrow, another learns), short review (our timer of 10 minutes), open (a branch with the MDI
# pull request symbol), review (a comment on a changed line), discuss (two comments between two people) and merge (the
# branch merged into the main line, with a check). The comment and efficiency examples keep their images.
# Icons from Material Design Icons. Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LINE="#c7d3df"; SOFT="#8aa0b8"; DEL="#fde3d6"; ADD="#e3f2d0"
def editor(x,y,w,h,rows):
    """An editor: a white card with a dark blue top bar and three dots, and rows of code; each row is (indent, length,
    kind), kind 0 for a plain line, -1 for a removed one and 1 for an added one, both on a tinted band with a symbol."""
    o=card(x,y,w,h,"#fff",14)+f'<path d="M{_n(x+14)} {_n(y)} H{_n(x+w-14)} Q{_n(x+w)} {_n(y)} {_n(x+w)} {_n(y+14)} V{_n(y+h*.1)} H{_n(x)} V{_n(y+14)} Q{_n(x)} {_n(y)} {_n(x+14)} {_n(y)}Z" fill="{B}"/>'
    o+=''.join(f'<circle cx="{_n(x+22+k*20)}" cy="{_n(y+h*.05)}" r="{_n(h*.022)}" fill="#ffffff90"/>' for k in range(3))
    rh=h*.84/len(rows); lh=rh*.32
    for k,(ind,ln,kind) in enumerate(rows):
        ry=y+h*.14+k*rh
        if kind: o+=f'<rect x="{_n(x+4)}" y="{_n(ry)}" width="{_n(w-8)}" height="{_n(rh)}" fill="{DEL if kind<0 else ADD}"/>'+icon('minus' if kind<0 else 'plus',x+w*.07,ry+rh/2,rh*.7,R if kind<0 else G)
        o+=f'<rect x="{_n(x+w*(.14+ind*.05))}" y="{_n(ry+(rh-lh)/2)}" width="{_n(w*ln)}" height="{_n(lh)}" rx="{_n(lh/2)}" fill="{(R if kind<0 else G) if kind else LINE}"/>'
    return o
def comment(x,y,w,h,c="#fff",n=2):
    """A review comment: a card in colour c with n lines of writing."""
    return card(x,y,w,h,c,14)+''.join(f'<rect x="{_n(x+w*.1)}" y="{_n(y+h*(.28+k*.3))}" width="{_n(w*[.8,.55,.7][k])}" height="{_n(h*.13)}" rx="{_n(h*.065)}" fill="{SOFT}"/>' for k in range(n))
def disc(x,y,r,c="#fff"): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{c}"/></g>'
def commit_(x,y,r,c=B): return disc(x,y,r)+f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r*.5)}" fill="{c}"/>'
CHANGE=[(0,.4,0),(1,.55,0),(1,.5,-1),(2,.45,-1),(1,.6,1),(2,.55,1),(2,.4,1),(1,.35,0),(0,.5,0),(1,.4,0)]
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=editor(290,240,520,520,CHANGE)
o+=f'<path d="M790 370 L860 335 M790 500 L860 515" {st(6,LINE)}/>'   # from the changed lines to the comments
o+=comment(860,270,270,130)+comment(860,450,270,130,"#eaf5fc")
o+=icon('account',1205,680,150,SKIN[2])+icon('account',1300,690,130,SKIN[1])
o+=disc_badge('check-circle-solid',800,745,44,G)
header('code-review-illustration',o)
# the three kinds of review
SMALL=[(0,.5,0),(1,.6,-1),(1,.55,1),(0,.4,0)]
stage('code-review-inspection',editor(80,30,200,115,SMALL)+''.join(icon('account',x,200,85,c) for x,c in ((100,SKIN[2]),(200,SKIN[1]),(300,SKIN[3])))+timer(335,80,60,40))
stage('code-review-walkthrough',editor(50,30,200,140,[(0,.5,0),(1,.6,0),(1,.45,0),(0,.4,0)])+curve('M300 140 Q290 90 255 80',R,ARROW_ST)+icon('account',310,195,100,SKIN[1])+icon('account',205,210,75,SKIN[2]))
stage('code-review-short',editor(70,50,190,150,SMALL)+timer(320,125,10,46))
stage('code-review-open',f'<path d="M40 190 H360" {st(14,LINE)}/><path d="M110 190 C150 190 150 110 190 110 H290" {st(12,G)}/>'
      +commit_(60,190,18)+commit_(110,190,18)+commit_(330,190,18)+commit_(200,110,16,G)+commit_(250,110,16,G)+commit_(290,110,16,G)
      +disc(250,50,34)+icon('source-pull',250,50,44,G))
stage('code-review-review',editor(30,40,210,180,[(0,.5,0),(1,.6,-1),(1,.55,1),(0,.4,0)])+f'<path d="M240 105 L265 85" {st(4,LINE)}/>'+comment(265,40,115,80))
stage('code-review-discuss',comment(110,35,190,75)+comment(130,125,190,75,"#eaf5fc")+icon('account',60,195,90,SKIN[2])+icon('account',345,195,90,SKIN[1]))
stage('code-review-merge',f'<path d="M40 190 H360" {st(14,LINE)}/><path d="M110 190 C150 190 150 110 190 110 H260 C300 110 300 190 330 190" {st(12,G)}/>'
      +commit_(60,190,18)+commit_(110,190,18)+commit_(330,190,20,G)+commit_(200,110,16,G)+commit_(250,110,16,G)
      +disc_badge('check-circle-solid',330,70,32,G))

# The two examples, with their words (allowed_text), all in vector (2026-12-28).
# A review comment: the code with the nested ifs highlighted, the reviewer's suggestion and the author's answer.
CODE_=["function register(form) {","  if (form.name) {","    if (form.password.length > 5) {","      if (isValidEmail(form.email)) {",
       "        createUser(form);","      } else return 'Invalid email';","    } else return 'Password too short';","  } else return 'Empty name';","}"]
MONO='font-family="DejaVu Sans Mono"'
o=card(30,30,560,370,"#f4f6f9",rx=10)
for k,l in enumerate(CODE_):
    y=70+k*36
    if 1<=k<=3: o+=f'<rect x="34" y="{y-24}" width="552" height="36" fill="#fff3cc"/>'
    o+=allowed_text(56,y,str(k+1),15,"#9aabbd",font=MONO,anchor="end")+allowed_text(76+(len(l)-len(l.lstrip()))*10.2,y,l.strip(),17,B,font=MONO,anchor="start")
o+=f'<path d="M590 110 H636" {st(2.5,"#5b7290")}/>'
def bubble(x,y,w,h,who,txt,edge):
    return (card(x,y,w,h,rx=12).replace('<rect ',f'<rect stroke="{edge}" stroke-width="2.5" ',1)+f'<circle cx="{x+26}" cy="{y+28}" r="10" fill="#5b7290"/>'
            +allowed_text(x+44,y+34,who,17,B,True,anchor="start")+allowed_lines(x+22,y+52+len(wrap(txt,w-44,16))*10,wrap(txt,w-44,16),16,B,anchor="start",lh=1.35))
o+=bubble(640,40,500,160,'Reviewer',"Suggestion: could we return early here? With three nested ifs, each error message ends up far from the check it belongs to, which makes it easy to miss a case.","#5b7290")
o+=bubble(690,240,450,150,'Author',"Good point, changed it. That also makes it easier to add the username check we still need.","#5b7290")
o+=disc_badge('check-circle-solid',1122,376,BADGE*.7,G)
panel('code-review-comment',f'<g transform="scale(1.2)">{o}</g>',1400,490,white=False)
# Efficiency: the techniques from higher to lower, along a scale from green to grey.
TECH=[("Mob programming","reviewed as you write",False),("Pair programming","reviewed as you write",False),("Pull requests","reviewed after writing",True),
      ("Code review sessions","",False),("Over the shoulder","",False),("Code buddy","",False),("Via review tools","",False)]
o='<defs><linearGradient id="eff" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#76b82a"/><stop offset="1" stop-color="#c7d3df"/></linearGradient></defs>'
o+=allowed_text(84,52,'Higher',20,G,True)+allowed_text(84,612,'Lower',20,"#5b7290",True)
o+=f'<rect x="72" y="70" width="24" height="510" rx="12" fill="url(#eff)"/>'
for k,(name,note,hi) in enumerate(TECH):
    y=104+k*72
    fill=("#e3f2d1" if k<2 else "#ffe2d1" if hi else "#eef1f5")
    o+=f'<circle cx="84" cy="{y}" r="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+card(130,y-26,320,52,fill,rx=8)
    if hi: o+=f'<rect x="130" y="{y-26}" width="320" height="52" rx="8" fill="none" stroke="{R}" stroke-width="3"/>'
    o+=allowed_text(152,y+7,name,20,B,hi,anchor="start")
    if note: o+=allowed_text(470,y+6,note,16,P if hi else "#5b7290",hi,anchor="start")
panel('code-review-efficiency',o,900,640,white=False)
