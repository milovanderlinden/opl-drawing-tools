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
