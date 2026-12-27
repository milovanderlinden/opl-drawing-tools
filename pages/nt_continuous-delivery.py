# Continuous Delivery: the header, the four stages and three panels: the delivery pipeline, delivery or deployment,
# and package, sign and attest. As on Continuous Integration, a commit is a white disc with a shadow and a dot, and a
# passing step our check badge. Build is the MDI cog, the tests the MDI flask, the release artifact the MDI package in
# orange with the check as its seal, a server the MDI server in its own proportions (never stretched), the acceptance
# tests the MDI clipboard with a check, and releasing our push button (lib.button). The header, on our board: the
# commit line, then build, test and package, each with a check, and our arrow down to the button.
# Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LINE="#c7d3df"; SOFT="#8aa0b8"; COG="#5d7a99"; PKG="#ec6624"
def commit_(x,y,r,c=B):
    """A commit: a white disc with a shadow and a dot in colour c."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r*.5)}" fill="{c}"/>'
def commits(x,y,s=1,hi=None):
    """The commit line: three commits on a grey line, the last one in hi if given."""
    o=f'<path d="M{_n(x-90*s)} {y} H{_n(x+90*s)}" {st(14*s,LINE)}/>'
    return o+''.join(commit_(x+(k-1)*60*s,y,22*s,hi if (hi and k==2) else B) for k in range(3))
def check_(x,y,r): return disc_badge('check-circle-solid',x,y,r,G)
def tile(x,y,w,h,bar,body):
    """A step card w by h at x y, with a coloured bar on top and body, drawn for a box centred on the card."""
    return icard(x,y,w,h,bar,f'<g transform="translate({_n(x+w/2)} {_n(y+h/2+8)})">{body}</g>')
def pkg_(x,y,w): return icon('package-variant-closed',x,y,w,PKG)
def auto(x,y,r):
    """Automatic deployment: a green disc with a white cog."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{G}"/></g>'+icon('cog',x,y,r*1.3,'#fff')
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=commits(800,270,1.6)+f'<path d="M800 305 V345" {st(10,LINE)}/>'
for x,b in ((530,icon('cog',0,0,130,COG)),(800,icon('flask',0,0,130,G)),(1070,pkg_(0,0,140))):
    o+=tile(x-112,350,224,210,B if x<1070 else PKG,b)+check_(x+104,358,30)
o+=arrow(800,575,800,625,R,ARROW_HD)+button(800,690,95)
header('continuous-delivery-illustration',o)
# stages
stage('continuous-delivery-commit',commits(200,130,1.4,R))
stage('continuous-delivery-test',card(70,55,150,150,"#fff",14)+icon('cog',145,130,100,COG)+icon('flask',290,130,110,G)+check_(335,70,22))
stage('continuous-delivery-publish',pkg_(135,135,140)+check_(190,80,24)+arrow(220,135,262,135,R,ARROW_ST)+icon('server',320,135,100,B))
stage('continuous-delivery-release',button(200,120,95))
# the delivery pipeline
o=''
row1=[(B,commits(0,0,.85)),(B,icon('cog',0,0,110,COG)),(B,icon('flask',0,0,110,G)),(PKG,pkg_(0,0,120)+check_(48,-40,24))]
for k,(c,b) in enumerate(row1): o+=tile(60+k*285,90,230,220,c,b)
for k in range(3): o+=arrow(298+k*285,200,337+k*285,200,R,ARROW_PN)
o+=curve("M1020 318 V380 Q1020 400 1000 400 H195 Q175 400 175 420 V455",R,ARROW_PN)
row2=[(PKG,icon('server',0,0,110,B)),(PKG,icon('clipboard-check',0,0,110,B)),(G,button(0,-5,62))]
for k,(c,b) in enumerate(row2): o+=tile(60+k*285,470,230,220,c,b)
for k in range(2): o+=arrow(298+k*285,580,337+k*285,580,R,ARROW_PN)
o+=person(925,560,1.0,SKIN[2])+arrow(890,650,960,650,R,ARROW_PN)+icon('server',1065,600,190,B)
panel('continuous-delivery-pipeline',o)
# delivery or deployment
o=f'<rect x="40" y="60" width="1120" height="310" rx="24" fill="#eef2f6"/><rect x="40" y="430" width="1120" height="310" rx="24" fill="#eef2f6"/>'
for y,step in ((215,person(700,170,1.0,SKIN[2])+button(780,265,52)),(585,auto(760,585,80))):
    o+=commit_(130,y,34)+arrow(175,y,250,y,R,ARROW_PN)+tile(270,y-85,230,170,B,icon('cog',0,0,100,COG))+arrow(515,y,610,y,R,ARROW_PN)+step
    o+=arrow(875,y,960,y,R,ARROW_PN)+icon('server',1060,y,180,B)
panel('continuous-delivery-vs-deployment',o)
# package, sign and attest: what is in the package, and the six steps
o=f'<g filter="url(#sh)"><rect x="60" y="150" width="600" height="500" rx="28" fill="#ffb489"/></g><rect x="300" y="150" width="120" height="40" fill="#ffd9c4"/>'   # the package, with its tape
cells=[icon('train-car-container',0,0,150,BL),icon('file-document',0,0,110,SOFT),
       ''.join(ok(-70,-35+k*35,13)+f'<rect x="-45" y="{-41+k*35}" width="{[120,95,110][k]}" height="12" rx="6" fill="{LINE}"/>' for k in range(3)),
       icon('cog',-30,8,90,COG)+icon('cog',45,-20,60,B)]
for k,b in enumerate(cells):
    x=110+(k%2)*270; y=200+(k//2)*225
    o+=card(x,y,230,175,"#fff",16)+f'<g transform="translate({x+115} {y+88})">{b}</g>'
o+=check_(640,170,52)
o+=f'<path d="M880 120 V700" {st(10,LINE)}/>'
steps=[(B,commit_(0,0,30)),(B,icon('cog',0,0,72,COG)),(PKG,pkg_(0,0,76)),(G,icon('signature',0,0,72,B)),(G,icon('magnify',0,0,72,B)),(B,icon('server',0,0,72,B))]
for k,(c,b) in enumerate(steps):
    y=120+k*116
    o+=f'<g filter="url(#sh)"><circle cx="880" cy="{y}" r="22" fill="#fff"/></g><circle cx="880" cy="{y}" r="12" fill="{c}"/>'
    o+=card(970,y-50,140,100,"#fff",14)+f'<g transform="translate(1040 {y})">{b}</g>'
panel('continuous-delivery-package',o)
