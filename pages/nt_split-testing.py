# Split Testing (A/B Testing): the header, six stages and the one-change panel, in the style of Feature Toggles and
# Dark Launches: white pages with a shadow, our arrows, discs with a shadow and MDI symbols. Version A has a green
# square button, version B a blue rounded one. The header, on our board: a group of people (MDI account-group) split
# by two curved arrows towards the two versions, and a bar chart where the blue bar is tallest, with a green check.
# The stages: variants (the two pages), split (a group and two arrows to a green and a blue disc), run (the two pages
# with a clock between them: at the same time), measure (the bar chart), choose (the blue page with a check, the green
# one faded behind it) and repeat (the MDI refresh symbol around a rocket). The one-change panel: two pages that differ
# only in their button, each button on a light orange disc, a not-equal sign between them and a pointer on the blue
# button. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
CA,CB=G,BL; LINE="#c7d3df"; SOFT="#8aa0b8"; TINT="#e3e9f0"
def disc(x,y,r,c="#fff"): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{c}"/></g>'
def page(x,y,w,h,c,shape=0,mark=False):
    """A web page: a white card with a grey top bar, three lines and a button in colour c, square (0) or rounded (1).
    mark puts a light orange disc behind the button, to point it out."""
    o=card(x,y,w,h,"#fff",12)+f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h*.14)}" rx="12" fill="{LINE}"/><rect x="{_n(x)}" y="{_n(y+h*.08)}" width="{_n(w)}" height="{_n(h*.06)}" fill="{LINE}"/>'
    o+=''.join(f'<rect x="{_n(x+w*.1)}" y="{_n(y+h*(.26+k*.12))}" width="{_n(w*[.7,.55,.62][k])}" height="{_n(h*.06)}" rx="{_n(h*.03)}" fill="{TINT}"/>' for k in range(3))
    bx,by,bw,bh=x+w*.25,y+h*.7,w*.5,h*.16
    if mark: o+=f'<circle cx="{_n(bx+bw/2)}" cy="{_n(by+bh/2)}" r="{_n(bw*.72)}" fill="{R}" opacity=".16"/>'
    return o+f'<rect x="{_n(bx)}" y="{_n(by)}" width="{_n(bw)}" height="{_n(bh)}" rx="{_n(bh/2 if shape else h*.03)}" fill="{c}"/>'
def bars(x,y,w,h,hA,hB,win=True):
    """A bar chart on a white card: A green, B blue (hA and hB as a share of the height), with a check on B."""
    o=card(x,y,w,h,"#fff",14)+f'<path d="M{_n(x+w*.12)} {_n(y+h*.84)} H{_n(x+w*.88)}" {st(max(4,w*.02),SOFT)}/>'
    bw=w*.22; base=y+h*.84; top=h*.62
    for k,(v,c) in enumerate(((hA,CA),(hB,CB))):
        bx=x+w*(.24+k*.32)
        o+=f'<rect x="{_n(bx)}" y="{_n(base-top*v)}" width="{_n(bw)}" height="{_n(top*v)}" rx="{_n(bw*.12)}" fill="{c}"/>'
    if win: o+=disc_badge('check-circle-solid',x+w*.56+bw/2,base-top*hB-w*.14,w*.08,G)
    return o
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=icon('account-group',385,500,210,SKIN[2])
o+=curve('M490 465 Q540 335 610 335',R,ARROW_HD)+curve('M490 535 Q540 665 610 665',R,ARROW_HD)
o+=page(630,235,250,200,CA,0)+page(630,565,250,200,CB,1)
o+=curve('M900 335 Q950 335 975 410',R,ARROW_PN)+curve('M900 665 Q950 665 975 590',R,ARROW_PN)
o+=bars(990,350,300,300,.35,.8)
header('split-testing-illustration',o)
# stages
stage('split-testing-variants',page(70,45,120,165,CA,0)+page(210,45,120,165,CB,1))
stage('split-testing-split',icon('account-group',100,130,140,SKIN[2])
      +curve('M170 115 Q210 70 250 70',R,ARROW_ST)+curve('M170 145 Q210 190 250 190',R,ARROW_ST)
      +disc(290,70,32,CA)+disc(290,190,32,CB))
stage('split-testing-run',page(40,55,110,150,CA,0)+disc(200,130,42)+icon('clock',200,130,66,B)+page(250,55,110,150,CB,1))
stage('split-testing-measure',bars(90,30,220,200,.35,.8))
stage('split-testing-choose',f'<g opacity=".4">'+page(50,85,100,130,CA,0)+'</g>'+page(120,40,160,190,CB,1)+disc_badge('check-circle-solid',285,55,28,G))
stage('split-testing-repeat',icon('refresh',200,130,210,B)+icon('rocket-launch',198,132,60,G))
# panel: one change only
o=page(130,140,380,440,CA,0,True)+page(690,140,380,440,CB,1,True)
o+=icon('not-equal-variant',600,470,110,B)
o+=icon('cursor-default',960,620,90,B)
panel('split-testing-one-change',o)
