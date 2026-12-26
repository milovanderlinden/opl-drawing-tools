# GitOps: the header, a Git repository, an arrow to the agent (a cog in the sync arrows) and lines to three clusters;
# the loops, flow and drift panels; and the stages Declarative, Versioned and immutable, Pulled automatically and
# Continuously reconciled. Icons from Material Design Icons (the parts of these names): source-branch (on the
# repository tile, not the Git logo), hexagon (a cluster), sync, settings-filled (the cog), code-tags, graph-up,
# check, bell, package-variant-closed and user. Orange arrows with the arrow head marker.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def repo(x,y,s=1,c=R):
    """A Git repository: a rounded tile in colour c, 120*s wide with a shadow, with the source-branch icon on it in white."""
    r=60*s
    return (f'<g filter="url(#sh)"><rect x="{x-r:.0f}" y="{y-r:.0f}" width="{2*r:.0f}" height="{2*r:.0f}" rx="{22*s:.0f}" fill="{c}"/></g>'
            +icon('source-branch',x,y,92*s,'#fff'))
def hexa(x,y,s=1,c=B):
    """A cluster: the hexagon icon, 100*s tall (its hexagon is 20 of its 24 units), with a dashed square in it."""
    return (f'<g filter="url(#sh)">{icon("hexagon",x,y,120*s,c)}</g><rect x="{x-18*s:.0f}" y="{y-18*s:.0f}" width="{36*s:.0f}" height="{36*s:.0f}" rx="3" '
            f'fill="none" stroke="#fff" stroke-width="{4*s:.1f}" stroke-dasharray="{8*s:.0f} {5*s:.0f}"/>')
def sync(x,y,r,c=G,w=None):
    """Keep in sync: the sync icon, its ring r in radius (the ring is 16 of the icon's 24 units)."""
    return icon('sync',x,y,3*r,c)
def agent(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{62*s:.0f}" fill="#fff"/>'+sync(x,y,58*s)+gear(x,y,26*s,B)
def code(x,y,s=1,c="#fff"): return icon('code-tags',x,y,110*s,c)
def chart(x,y,s=1,c="#fff"): return icon('graph-up',x,y,100*s,c)
def tick(x,y,s=1,c=G): return icon('check',x,y,46*s,c)
def bell(x,y,s=1,c=R): return icon('bell',x,y,90*s,c)
def pkg(x,y,s,c=R): return icon('package-variant-closed',x+s/2,y+s/2,s*1.2,c)
def dashed(d,c=R,w=ARROW_PN): return curve(d,c,w).replace('/>',' stroke-dasharray="14 12"/>',1)
# header: repo -> agent -> clusters
o=repo(530,500,1.5)+arrow(650,500,712,500,R,ARROW_HD)+agent(800,500,1.5)+f'<path d="M905 500 H960 M960 370 V630 M960 370 H990 M960 500 H990 M960 630 H990" {st(9,B)}/>'
o+=hexa(1070,370,1.25)+hexa(1070,500,1.25,"#5b7fa6")+hexa(1070,630,1.25)
header('gitops-illustration',o)
# loops panel
def loop(cx,cy,c):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="250" ry="200" fill="none" stroke="{c}" stroke-width="30" opacity=".9"/>'
o=loop(370,400,R)+loop(830,400,BL)
o+=f'<path d="M370 200 l30 -18 v36z" fill="{R}"/><path d="M830 600 l-30 18 v-36z" fill="{BL}"/>'
o+=card(130,330,130,130,"#fff")+code(195,395,.9,B)  # IDE
o+=card(305,140,130,130)+gear(370,205,34,R)          # build
o+=card(305,530,130,130)+tick(370,595,2.0)      # test
o+=repo(600,400,1.1,D)
o+=card(765,140,130,130)+hexa(830,205,.85)            # deploy
o+=card(940,330,130,130)+chart(1005,395,.9,B)          # observe
o+=card(765,530,130,130)+gear(830,595,34,B)           # operate
panel('gitops-loops',o)
# flow panel
o=person(90,170,1.0,SKIN[2])+arrow(150,230,220,230,R,ARROW_PN)+repo(300,230,.9)+arrow(380,230,450,230,R,ARROW_PN)
o+=card(470,170,120,120)+gear(530,230,34,R)+arrow(610,230,680,230,R,ARROW_PN)+pkg(700,180,110)
o+=dashed('M755 300 V420 H400 V512')
o+=repo(400,600,.9,D)+arrow(480,600,580,600,R,ARROW_PN)+agent(670,600,1.0)+arrow(760,600,850,600,R,ARROW_PN)
o+=hexa(950,540,.9)+hexa(950,680,.9,"#5b7fa6")+f'<path d="M1010 540 H1060 M1010 680 H1060" {st(6,GR)}/>'+ok(1090,540,22)+ok(1090,680,22)
panel('gitops-flow',o)
# drift panel
def blocks(x,y,cols):
    return ''.join(f'<rect x="{x+k*80}" y="{y}" width="64" height="64" rx="10" fill="{c}"/>' for k,c in enumerate(cols))
o=card(80,160,440,480)+repo(300,300,.9)+blocks(190,450,(G,G,G))
o+=card(680,160,440,480)+hexa(900,300,1.1)+blocks(790,450,(G,P,G))+f'<circle cx="902" cy="482" r="48" fill="none" stroke="{P}" stroke-width="6" stroke-dasharray="10 8"/>'
o+=bell(1060,230,.8,P)
o+=sync(600,400,46,G,9)
panel('gitops-drift',o)
# stages: four principles
stage('gitops-declarative', doc(110,70,1.0)+card(230,80,110,110,B)+code(285,135,.7,"#fff"))
stage('gitops-versioned', gitline(200,130,1.2,B,G))
stage('gitops-pulled', repo(130,130,.7)+hexa(290,130,.8)+arrow(270,85,170,85,G,7) if False else repo(120,130,.7)+hexa(290,130,.8)+curve('M260 90 Q205 40 160 85',R,ARROW_ST))
stage('gitops-reconciled', hexa(200,130,.62)+sync(200,130,78,G))
