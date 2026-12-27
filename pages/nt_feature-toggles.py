# Feature Toggles: the header, three panels and six stages, in the style of the Continuous Integration, Delivery and
# Deployment pages: MDI switches (toggle-switch, on in the default dark blue; toggle-switch-off, off in grey), white discs with a
# shadow, our arrows and MDI symbols. The header, on our board: a path splits at a green switch that is on; a solid
# green path leads to a star, a dashed grey path to a closed box. Config: a configuration file with a switch that is
# on, our arrow, and a screen with a yellow banner and a star. Release: a timeline with the deployment (a rocket, its
# switch off) and three releases with switches on, for one, two and a whole group of people. Kinds: two axes with four
# areas (rocket, cog, lock, flask). The stages: canary (a group, the yellow canary of Dark Launches and Canary Release, a switch), dark (a moon), experiments
# (a group split between two variants), kill (a power symbol), migrations (an old and a new database) and trunk (short
# branches merged into the main line, switched off). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LINE="#c7d3df"; SOFT="#8aa0b8"; TINT="#eef1f5"
def sw(x,y,w,on=True):
    """A switch w wide at x y: the MDI toggle-switch in the default dark blue, or toggle-switch-off in grey."""
    return icon('toggle-switch' if on else 'toggle-switch-off',x,y,w,B if on else SOFT)
def disc(x,y,r,c="#fff"):
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{c}"/></g>'
def commit_(x,y,r,c=B):
    return disc(x,y,r)+f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r*.5)}" fill="{c}"/>'
def screen(x,y,w,h):
    """A screen: a white card with a yellow banner and a red star at the top, and grey lines below."""
    o=card(x,y,w,h,"#fff",18)+f'<rect x="{_n(x+w*.07)}" y="{_n(y+h*.09)}" width="{_n(w*.86)}" height="{_n(h*.26)}" rx="12" fill="{Y}"/>'
    o+=icon('star',x+w*.2,y+h*.22,h*.2,R)+''.join(f'<rect x="{_n(x+w*.36)}" y="{_n(y+h*(.15+k*.09))}" width="{_n(w*[.45,.32][k])}" height="{_n(h*.045)}" rx="6" fill="#ffffffb0"/>' for k in range(2))
    return o+''.join(f'<rect x="{_n(x+w*.07)}" y="{_n(y+h*(.47+k*.14))}" width="{_n(w*[.86,.7,.78][k])}" height="{_n(h*.07)}" rx="8" fill="{TINT}"/>' for k in range(3))
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=f'<path d="M380 500 H640" {st(22,B)}/>'
o+=f'<path d="M640 500 C820 500 800 360 900 360 H1120" {st(22,G)}/>'
o+=f'<path d="M640 500 C820 500 800 640 900 640 H1120" {st(12,LINE)} stroke-dasharray="20 22"/>'
o+=disc(640,500,115)+icon('toggle-switch',640,500,170)   # in the default colour
o+=disc(1160,360,72)+icon('star',1160,360,90,Y)
o+=disc(1160,640,72)+icon('package-variant-closed',1160,640,96,SOFT)
header('feature-toggles-illustration',o)
# config: a configuration file with a switch on, and the screen it changes
o=card(80,200,300,400,"#fff",18)+''.join(f'<rect x="120" y="{250+k*56}" width="{[210,150,190,130][k]}" height="22" rx="11" fill="{LINE}"/>' for k in range(4))+sw(230,515,140,True)
o+=arrow(410,400,520,400,R,ARROW_PN)
o+=screen(560,170,560,460)
panel('feature-toggles-config',o)
# release: the deployment, then the release to more and more people
o=arrow(80,420,1130,420,LINE,8)
o+=disc(200,420,72,R)+icon('rocket-launch',200,420,80,'#fff')+sw(200,580,110,False)
for x,who in ((520,'account'),(780,'account-multiple'),(1030,'account-group')):
    o+=commit_(x,420,28,G)+sw(x,580,110,True)+icon(who,x,250,130,SKIN[2])
panel('feature-toggles-release',o)
# kinds: how dynamic the decision is (across) and how long the flag lives (up)
o=arrow(150,700,1130,700,SOFT,7)+arrow(150,700,150,80,SOFT,7)
for x,y,rx,ry,n,c in ((380,560,200,110,'rocket-launch',R),(620,260,120,190,'cog',B),(950,170,120,90,'lock',B),(950,480,110,110,'flask',G)):
    o+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity=".12"/>'+disc(x,y,58)+icon(n,x,y,72,c)
panel('feature-toggles-kinds',o)
# stages
stage('feature-toggles-canary',icon('account-group',135,110,150,SKIN[2])+icon('bird',295,105,110,Y)+sw(210,205,90,True))
stage('feature-toggles-dark',disc(200,130,75,B)+icon('weather-night',200,130,95,Y))
stage('feature-toggles-ab',icon('account-group',90,130,110,SKIN[2])
      +curve('M150 120 Q190 70 240 70',R,ARROW_ST)+curve('M150 140 Q190 190 240 190',R,ARROW_ST)
      +disc(290,70,45,B)+icon('star',290,70,50,'#fff')+disc(290,190,45,R)+icon('star',290,190,50,'#fff'))
stage('feature-toggles-kill',disc(200,130,75,P)+icon('power',200,130,95,'#fff'))
stage('feature-toggles-migrate',icon('database-solid',115,130,120,SOFT)+arrow(180,130,232,130,R,ARROW_ST)+icon('database-solid',290,130,120,B))
stage('feature-toggles-trunk',f'<path d="M50 160 H350" {st(14,LINE)}/>'+''.join(f'<path d="M{x} 160 C{x+25} 160 {x+25} 95 {x+55} 95 C{x+85} 95 {x+85} 160 {x+110} 160" {st(10,G)}/>' for x in (60,215))
      +''.join(commit_(x,160,20) for x in (60,170,215,325))+sw(115,60,70,False)+sw(270,60,70,False))
