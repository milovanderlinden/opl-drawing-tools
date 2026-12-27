# Defence in Depth: the header, three panels and four stages, in the style of the deployment pages: rings as discs with
# a shadow around an MDI lock, our arrows, check and cross badges, our stickies and MDI symbols. The header, on our
# board: five rings around a lock; an attack (our red arrow) gets through the outermost ring and is stopped at the
# second, with a red cross. Layers: six rings around the lock, and beside them a disc for each layer, from outside to
# inside: a policy document, a building, a network, a server, an application window and a database. Swiss cheese: four
# slices with holes in different places; the attack passes a hole in the first and is stopped by the second. Web app:
# an attacker (MDI incognito) and our arrows through four cards, each with a green shield: a wall on fire (the web
# application firewall), code tags (the application), a cookie (session cookies) and an application window (the
# browser). The stages: model (a threat model of stickies with a warning), layer (the rings), assume breach (an
# attacker inside the boundary, stopped before the lock) and test (checks and a magnifier). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LINE="#c7d3df"; SOFT="#8aa0b8"; ATT=P
RING=["#3f5f82","#52739a","#6a88ad","#88a2c2","#a9bdd5","#ccd8e6"]   # outside to inside
def rings(x,y,r,n,lock=True):
    """n rings around x y, the outermost r, from dark (outside) to light (inside), each a disc with a shadow, and the
    MDI lock on a white disc in the middle."""
    o=''; step=r/(n+1)
    for k in range(n):
        rr=r-k*step
        o+=f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(rr)}" fill="{RING[k+len(RING)-n]}"/></g>'
    if lock: o+=f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(max(step*1.25,r*.25))}" fill="#fff"/></g>'+icon('lock',x,y,max(step*1.4,r*.27),B)
    return o
def stop(x,y,r): return disc_badge('xmark-circle-solid',x,y,r,ATT)
def shield(x,y,r): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g>'+icon('shield-check',x,y,r*1.4,G)
def slice_(x,y,w,h,holes):
    """A slice of Swiss cheese, w by h, with holes (as fractions of its height) in different places."""
    r=w*.2; d=f'M{_n(x+r)} {_n(y)} H{_n(x+w-r)} A{_n(r)} {_n(r)} 0 0 1 {_n(x+w)} {_n(y+r)} V{_n(y+h-r)} A{_n(r)} {_n(r)} 0 0 1 {_n(x+w-r)} {_n(y+h)} H{_n(x+r)} A{_n(r)} {_n(r)} 0 0 1 {_n(x)} {_n(y+h-r)} V{_n(y+r)} A{_n(r)} {_n(r)} 0 0 1 {_n(x+r)} {_n(y)}Z'
    for hx,hy,hr in holes:   # the holes are cut out, so what is behind the slice shows through
        cx,cy,rx,ry=x+w*hx,y+h*hy,w*hr,w*hr*1.3
        d+=f' M{_n(cx-rx)} {_n(cy)} A{_n(rx)} {_n(ry)} 0 1 0 {_n(cx+rx)} {_n(cy)} A{_n(rx)} {_n(ry)} 0 1 0 {_n(cx-rx)} {_n(cy)}Z'
    return f'<g filter="url(#sh)"><path d="{d}" fill="{Y}" fill-rule="evenodd"/></g>'
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=rings(900,500,250,5)
# the attack: through the outermost ring (r 250) to the second (r 208)
o+=arrow(470,300,735,410,ATT,ARROW_HD)+stop(752,418,34)
header('defence-in-depth-illustration',o)
# layers: six rings, and a disc for each layer
o=rings(420,400,330,6)
for k,n in enumerate(('file-document','office-building','lan','server','application','database-solid')):
    y=110+k*116
    o+=f'<circle cx="840" cy="{y}" r="22" fill="{RING[k]}"/>'+f'<g filter="url(#sh)"><circle cx="960" cy="{y}" r="50" fill="#fff"/></g>'+icon(n,960,y,62,B)
panel('defence-in-depth-layers',o)
# swiss cheese
o=''
holes=[[(.45,.2,.16),(.5,.52,.24),(.55,.84,.14)],[(.5,.28,.2),(.42,.72,.16),(.6,.92,.08)],[(.5,.16,.14),(.55,.44,.2),(.45,.76,.18)],[(.48,.3,.18),(.55,.6,.14),(.5,.84,.2)]]
o+=arrow(90,409,535,409,ATT,ARROW_PN)                     # behind the first slice: seen through its hole
for k,h in enumerate(holes): o+=slice_(330+k*200,180,130,440,h)
o+=f'<path d="M330 409 H90" stroke="{ATT}" stroke-width="{ARROW_PN}" stroke-linecap="round"/>'+f'<path d="M470 409 H520" stroke="{ATT}" stroke-width="{ARROW_PN}" stroke-linecap="round" {HEAD}/>'+stop(530,409,36)
# the first slice's hole at .52 of 440 from 180 is y 409: the arrow passes it
panel('defence-in-depth-swiss-cheese',o)
# web app: an attacker and four controls, each with a green shield, clockwise: the firewall and the application on
# top, the session cookies and the browser below; our straight arrows between them
W,H=300,200; XL,XR,YT,YB=370,790,150,450
o=f'<g filter="url(#sh)"><circle cx="180" cy="{YT+H/2}" r="80" fill="#fff"/></g>'+icon("incognito",180,YT+H/2,100,ATT)
for x,y,n,c in ((XL,YT,'wall-fire',R),(XR,YT,'code-tags',B),(XR,YB,'cookie',OR),(XL,YB,'application',B)):
    o+=card(x,y,W,H,"#fff",16)+icon(n,x+W/2,y+H/2,110,c)+shield(x+W-25,y+25,32)
o+=arrow(285,YT+H/2,XL-25,YT+H/2,R,ARROW_PN)+arrow(XL+W+25,YT+H/2,XR-25,YT+H/2,R,ARROW_PN)
o+=arrow(XR+W/2,YT+H+25,XR+W/2,YB-25,R,ARROW_PN)+arrow(XR-25,YB+H/2,XL+W+25,YB+H/2,R,ARROW_PN)
panel('defence-in-depth-web-app',o)
# stages
o=card(60,30,280,200,"#fff",16)+f'<path d="M140 90 H260 M140 90 L200 175 M260 90 L200 175" {st(6,LINE)}/>'
o+=sticky(130,90,BL,-3,2,80,67)+sticky(270,90,G,3,2,80,67)+sticky(200,175,Y,-2,2,80,67)+disc_badge('warning-circle-solid',200,90,18,ATT)
stage('defence-in-depth-model',o)
stage('defence-in-depth-layer',rings(200,130,110,4))
o=card(50,30,300,200,"#fff",18)+f'<g filter="url(#sh)"><circle cx="120" cy="130" r="46" fill="#fff"/></g>'+icon('incognito',120,130,62,ATT)
o+=arrow(175,130,225,130,ATT,ARROW_ST)+stop(240,130,16)+f'<g filter="url(#sh)"><circle cx="295" cy="130" r="36" fill="#fff"/></g>'+icon('lock',295,130,46,B)
stage('defence-in-depth-assume',o)
o=card(70,40,190,180,"#fff",16)+''.join(ok(102,80+k*50,15)+f'<rect x="128" y="{74+k*50}" width="{[100,80,110][k]}" height="12" rx="6" fill="{LINE}"/>' for k in range(3))
o+=icon('magnify',285,160,140,B)
stage('defence-in-depth-test',o)
