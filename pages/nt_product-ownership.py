# Product ownership (blog): the header, the product owner between the team and the users; the backlog panel, ordered by
# value; the stages Discover, Choose, Deliver and Learn. Icons from Material Design Icons (the parts of these names):
# package-variant-closed (the product), group, user, code-tags, heart-solid, search, question-mark, check-circle-solid.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def heart(x,y,s=1,c=PK): return icon('heart-solid',x,y,round(56*s,1),c)
def product(x,y,w,c=R): return icon('package-variant-closed',x,y,w,c)
# header: the product at the top; below it the product owner between the team (with code) and the users and
# stakeholders (with a heart)
o=product(800,300,190)+f'<path d="M800 410 V470" {st(8,"#c7d3df")}/>'
o+=group(500,580,SKIN[0],2.3)+group(1100,580,SKIN[2],2.3)+person(800,560,2.0,SKIN[1])
o+=f'<path d="M640 650 H720" {st(8,"#c7d3df")}/><path d="M880 650 H960" {st(8,"#c7d3df")}/>'
o+=heart(1100,470,1.6)+icon('code-tags',500,470,96,B)
header('product-ownership-illustration',o)
# panel: backlog ordered by value
o=person(170,330,2.2,SKIN[1])
for k in range(6):
    y=110+k*105; v=1-k*.15
    o+=f'<g filter="url(#sh)"><rect x="380" y="{y}" width="520" height="80" rx="12" fill="#fff"/></g><rect x="400" y="{y+20}" width="{200-k*14}" height="14" rx="7" fill="{D}"/><rect x="400" y="{y+46}" width="{150+(k%2)*40}" height="12" rx="6" fill="#9aa7b5"/>'
    o+=f'<rect x="700" y="{y+26}" width="{180*v:.0f}" height="28" rx="14" fill="{G if k<2 else Y if k<4 else "#c7d3df"}"/>'
o+=arrow(960,720,960,128,"#9aa7b5",ARROW_PN)+heart(1040,150,1.6)+f'<circle cx="1040" cy="690" r="14" fill="#c7d3df"/>'
panel('product-ownership-backlog',o)
stage('product-ownership-discover', mag(190,120,50,B)+qmark(290,110,.9,G))
stage('product-ownership-options', ''.join(f'<path d="M90 {70+k*55} H310" {st(8,"#dbe3ec")}/><circle cx="{(250,140,200)[k]}" cy="{70+k*55}" r="18" fill="{(G,OR,B)[k]}"/>' for k in range(3)))
stage('product-ownership-deliver', product(165,130,150)+ok(290,130,34))
stage('product-ownership-measure', ''.join(f'<rect x="{90+j*50}" y="{200-h}" width="36" height="{h}" rx="5" fill="{B if j<4 else G}"/>' for j,h in enumerate((40,60,70,95,125)))+f'<path d="M80 205 H340" {st(4,D)}/>')
