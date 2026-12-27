# Dark Launches: the header, three panels and four stages, in the style of Feature Toggles: MDI people, switches
# (dark blue when on, grey when off), white cards and discs with a shadow, our arrows and our stickies. The header, on
# our board: an MDI ceiling lamp shines a beam on three people in colour, who look at a screen with a star, the new
# feature; around them, out of the light, stand grey people. Feature flag: the screen leads to three switches; the
# first is on and leads to a green group, the other two are off, their groups grey. Decide: the screen, a card with a
# rising line and feedback stickies, and three outcomes (a green check, a yellow loop, a red cross). Compare: three
# cards, a dark launch (two of four people see the feature), an A/B test (two screens, each seen by half) and a canary
# release (the MDI bird and a server with its top part in yellow). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LINE="#c7d3df"; SOFT="#8aa0b8"; TINT="#eef1f5"; GREY="#b8c4d0"
def sw(x,y,w,on=True): return icon('toggle-switch' if on else 'toggle-switch-off',x,y,w,B if on else SOFT)
def disc(x,y,r,c="#fff"): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{c}"/></g>'
def screen(x,y,w,h,c=Y):
    """The new feature: a white card with a banner in colour c and a red star at the top, and grey lines below."""
    o=card(x,y,w,h,"#fff",max(8,h*.06))+f'<rect x="{_n(x+w*.07)}" y="{_n(y+h*.09)}" width="{_n(w*.86)}" height="{_n(h*.28)}" rx="{_n(h*.04)}" fill="{c}"/>'
    o+=icon('star',x+w*.2,y+h*.23,h*.22,R)+''.join(f'<rect x="{_n(x+w*.36)}" y="{_n(y+h*(.15+k*.1))}" width="{_n(w*[.45,.32][k])}" height="{_n(h*.05)}" rx="{_n(h*.025)}" fill="#ffffffb0"/>' for k in range(2))
    return o+''.join(f'<rect x="{_n(x+w*.07)}" y="{_n(y+h*(.5+k*.14))}" width="{_n(w*[.86,.7,.78][k])}" height="{_n(h*.07)}" rx="{_n(h*.035)}" fill="{TINT}"/>' for k in range(3))
def watch(x,y,w,h):
    """Watching and listening: a card with a rising green line and three feedback stickies."""
    o=card(x,y,w,h,"#fff",16)
    vals=[.2,.3,.25,.5,.45,.75]; pts=[(x+w*.1+w*.8*k/5,y+h*(.12+.33*(1-v))) for k,v in enumerate(vals)]
    o+='<path d="M'+' L'.join(f'{_n(a)} {_n(b)}' for a,b in pts)+f'" {st(max(4,w*.02),G)}/>'
    nw=w*.24
    return o+''.join(sticky(x+w*(.2+k*.3),y+h*.72,c,[-4,3,-2][k],[2,3,2][k],nw,nw*.84) for k,c in enumerate((Y,PK,BL)))
def outcome(x,y,r,k):
    """The three outcomes: roll out (a green check), develop further (a yellow loop), stop (a red cross)."""
    if k==0: return disc_badge('check-circle-solid',x,y,r,G)
    if k==1: return disc(x,y,r+3)+f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{Y}"/>'+icon('refresh',x,y,r*1.4,'#fff')
    return disc_badge('xmark-circle-solid',x,y,r,P)
def server_slice(x,y,w):
    """A server, the MDI icon w wide, with its top part in yellow: the small share of traffic in a canary release."""
    u=w/24
    return (f'<clipPath id="slice"><rect x="{_n(x-12*u)}" y="{_n(y-12*u)}" width="{_n(w)}" height="{_n(8*u)}"/></clipPath>'
            +f'<clipPath id="rest"><rect x="{_n(x-12*u)}" y="{_n(y-4*u)}" width="{_n(w)}" height="{_n(16*u)}"/></clipPath>'
            +f'<g clip-path="url(#rest)">{icon("server",x,y,w,B)}</g><g clip-path="url(#slice)">{icon("server",x,y,w,Y)}</g>')
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=f'<path d="M760 300 H840 L1000 760 H600Z" fill="{Y}" opacity=".22"/>'   # the beam
o+=icon('ceiling-light',800,265,130,B)
o+=screen(690,400,220,160)
for k,(x,y) in enumerate([(380,430),(500,560),(370,690),(1220,430),(1100,560),(1230,690)]): o+=icon('account',x,y,140,GREY if k%2 else LINE)
for k,(x,y) in enumerate([(690,680),(800,650),(910,680)]): o+=icon('account',x,y,165,[R,BL,G][k])
header('dark-launches-illustration',o)
# feature flag: the feature, three switches, three groups
o=screen(40,290,300,210)
for k,on in enumerate((True,False,False)):
    y=180+k*220
    o+=arrow(360,395,510,y,R if on else LINE,ARROW_PN)+sw(610,y,170,on)+arrow(710,y,860,y,R if on else LINE,ARROW_PN)+icon('account-group',1000,y,190,G if on else GREY)
panel('dark-launches-feature-flag',o)
# decide: the feature, watching and listening, three outcomes
o=screen(40,300,260,190)+arrow(320,395,380,395,R,ARROW_PN)+watch(400,280,300,230)
for k in range(3):
    y=150+k*245
    o+=arrow(720,395,830,y,R,ARROW_PN)+card(850,y-90,300,180,"#fff",16)+outcome(1000,y,52,k)
panel('dark-launches-decide',o)
# compare: dark launch, A/B test, canary release
o=''
for k,c in enumerate((G,BL,Y)): o+=icard(40+k*390,60,350,680,c)
o+=screen(95,170,240,170)+''.join(icon('account',215+(j%2*2-1)*65,510+j//2*120,110,G if j in (0,3) else GREY) for j in range(4))
o+=screen(445,170,150,115)+screen(605,240,150,115,BL)+''.join(icon('account',605+(j%2*2-1)*65,510+j//2*120,110,Y if j%2==0 else BL) for j in range(4))
o+=icon('bird',1020,250,190,Y)+server_slice(1020,520,200)
panel('dark-launches-compare',o)
# stages
stage('dark-launches-toggle',screen(60,60,200,150)+sw(320,135,120,True))
stage('dark-launches-group',card(140,70,120,120,"#fff",16)+''.join(icon('account',x,130,72,G if 1<j<4 else GREY) for j,x in enumerate((50,105,170,230,295,350))))
stage('dark-launches-watch',watch(70,40,260,180))
stage('dark-launches-decide-stage',''.join(outcome(110+k*90,130,36,k) for k in range(3)))
