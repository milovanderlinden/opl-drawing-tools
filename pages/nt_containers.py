# Containers: the header and the four stages, without words. A container is the MDI train car container in orange,
# blue or green, holding its app (the MDI application-brackets on a white disc). The header, on our board: three containers side by side, their wheels on the shared kernel (a dark blue bar with the MDI
# memory chip), on one server (the MDI server, in its own proportions: never stretched). The stages Build (a document,
# our arrow, a container), Scan (a container under the MDI magnifier, with a green check), Store (a registry: shelves
# of containers) and Run (the same container above a laptop, a server and a cloud). Icons from Material Design Icons.
# The analogy and the comparison with virtual machines on the page are not drawn here.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
SOFT="#8aa0b8"; LINE="#c7d3df"
def ctr(cx,cy,w,c,inside=True):
    """A container: the MDI train car container, w wide and centred at cx cy, in colour c. Its box spans 6 to 17 of
    the icon's 24 units, its wheels reach 19; a light tint of c fills it between the ribs. inside adds the app (the MDI application-brackets on a white disc with a shadow)."""
    u=w/24
    o=f'<rect x="{_n(cx-11*u)}" y="{_n(cy-6*u)}" width="{_n(22*u)}" height="{_n(11*u)}" fill="{c}" opacity=".35"/>'   # a light tint between the ribs
    o+=icon('train-car-container',cx,cy,w,c)
    if inside:
        by=cy+(11.5-12)*w/24; r=w*.14
        o+=f'<g filter="url(#sh)"><circle cx="{_n(cx)}" cy="{_n(by)}" r="{_n(r)}" fill="#fff"/></g>'+icon('application-brackets',cx,by,r*1.3,B)
    return o
def on(y,w):
    """The centre of a container w wide whose wheels stand on y."""
    return y-w*7/24
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
for x,c in ((480,R),(800,BL),(1120,G)): o+=ctr(x,on(500,300),300,c)
o+=f'<g filter="url(#sh)"><rect x="320" y="500" width="960" height="70" rx="12" fill="{B}"/></g>'+icon('memory',800,535,62,'#fff')
o+=icon('server',800,680,200,B)
header('containers-illustration',o)
# stages
stage('containers-build',icon('file-document',95,130,130,SOFT)+arrow(170,130,222,130,R,ARROW_ST)+ctr(300,130,140,BL))
stage('containers-scan',ctr(165,140,190,BL,False)+icon('magnify-scan',250,105,130,B)+disc_badge('check-circle-solid',315,195,24,G))
o=card(70,25,260,210,"#fff",14)
for k,yy in enumerate((95,165,225)):
    o+=f'<path d="M85 {yy} H315" {st(4,LINE)}/>'
for k,(x,yy,c) in enumerate(((120,95,R),(200,95,BL),(280,95,G),(120,165,PK),(200,165,OR),(280,165,Y),(120,225,R),(200,225,BL))):
    o+=ctr(x,on(yy-2,62),62,c,False)
stage('containers-store',o)
o=icon('laptop',80,175,110,B)+icon('server',200,170,100,B)+icon('cloud',320,175,110,SOFT)
o+=''.join(ctr(x,85,70,BL,False) for x in (80,200,320))
stage('containers-run',o)
# the example "Like a shipping container": before, a mixed load (MDI barrels, packages, sacks and cases) piled up
# piece by piece; after, six of the same containers in two rows on rails. Its headings and captions are kept
# (lib.allowed_text): the example names the two scenes.
CRATE="#c49a6c"; SACK="#d8c3a0"
def panel_(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#f4f6f8"/>'
o=panel_(30,30,700,500)+panel_(770,30,700,500)
o+=allowed_text(380,82,'Before: every load is different',26,B,True)+allowed_text(1120,82,'After: one standard box',26,B,True)
o+=allowed_text(380,502,'Loaded and unloaded piece by piece',19,SOFT)+allowed_text(1120,502,'Any content, the same handling everywhere',19,SOFT)
o+=f'<path d="M70 450 H690" {st(6,SOFT)}/>'
for n,x,yb,w,c,r in (('barrel',140,450,150,"#3f5f80",0),('sack',145,327,110,SACK,0),('package-variant-closed',270,450,140,CRATE,0),
                     ('package-variant-closed',272,342,110,CRATE,10),('sack',395,450,100,SACK,0),('barrel',480,450,120,"#3f5f80",0),
                     ('briefcase',480,352,100,B,0),('package-variant-closed',605,380,105,CRATE,-8),('briefcase',605,450,100,B,0)):
    cy=yb-w*.46
    o+=f'<g transform="rotate({r} {x} {_n(cy)})">'+icon(n,x,cy,w,c)+'</g>'
for row,(yy,cs) in enumerate(((330,(PK,OR,Y)),(450,(R,BL,G)))):
    o+=f'<path d="M810 {yy} H1430" {st(6,SOFT)}/>'
    o+=''.join(ctr(920+k*200,on(yy-3,190),190,c,False) for k,c in enumerate(cs))
render('ex_containers-analogy',svg(1500,560,o,bg=False,white=True),'static/images/containers-analogy.webp')

# The comparison, with its words (allowed_text), all in vector (2026-12-28): three virtual machines, each with an app,
# its libraries and a guest operating system, on a hypervisor and hardware; five containers, each with an app and its
# libraries only, on a container engine, the host operating system and hardware.
FR="#eef2f6"; ED="#9aabbd"; L1="#5d7a99"; L2="#3f5f80"
def bar(x,y,w,c,label,h=62): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>'+allowed_text(x+w/2,y+h/2+7,label,20,'#fff',True)
def app(x,y,w,h,c,label,fs):
    pw,ph=(114 if fs>16 else 84),(44 if fs>16 else 42)
    return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}"/></g><rect x="{x+(w-pw)/2}" y="{y+(h-ph)/2}" width="{pw}" height="{ph}" rx="7" fill="#fff" fill-opacity=".9"/>'+allowed_text(x+w/2,y+h/2+fs*.36,label,fs,B,True)
o=allowed_text(360,50,'Virtual machines',28,B,True)+allowed_text(1140,50,'Containers',28,B,True)
for k,(c,n) in enumerate(((R,'A'),(BL,'B'),(G,'C'))):
    x=40+k*216
    o+=f'<rect x="{x}" y="100" width="208" height="372" rx="10" fill="{FR}" stroke="{ED}" stroke-width="2"/>'
    o+=app(x+14,114,180,110,c,f'App {n}',18)+f'<rect x="{x+14}" y="234" width="180" height="60" rx="4" fill="#fff"/>'+allowed_text(x+104,270,'Libraries',17,B,True)
    o+=f'<rect x="{x+14}" y="304" width="180" height="154" rx="5" fill="{Y}"/>'+allowed_lines(x+104,381,['Guest OS','with its own','kernel'],17,B,True,lh=1.2)
o+=bar(40,480,640,L1,'Hypervisor')+bar(40,550,640,L2,'Hardware')
for k,(c,n) in enumerate(((R,'A'),(BL,'B'),(G,'C'),(PK,'D'),(OR,'E'))):
    x=820+k*130
    o+=f'<rect x="{x}" y="180" width="122" height="222" rx="10" fill="{FR}" stroke="{ED}" stroke-width="2"/>'
    o+=app(x+10,192,102,110,c,f'App {n}',15)+f'<rect x="{x+10}" y="312" width="102" height="78" rx="4" fill="#fff"/>'+allowed_text(x+61,356,'Libraries',14,B,True)
o+=bar(820,410,640,L1,'Container engine')+bar(820,480,640,B,'Host OS and Linux kernel')+bar(820,550,640,L2,'Hardware')
o+=allowed_text(360,690,'Each VM boots a full operating system',19,"#5b7290")+allowed_text(1140,690,"Containers share the host's kernel",19,"#5b7290")
panel('containers-vm-comparison',o,1500,720,white=False)
