# Impact mapping: the header and the map panel, a goal (bullseye) branching to actors, impacts (arrows) and
# deliverables (packages); the shortest-path panel with one path in green; the stages Goal, Actors, Impacts,
# Deliverables and Prioritise. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def impact(x,y,s=1,c=G): return f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(38*s)}" fill="{c}"/>'+icon('arrow-top-right-thick',x,y,round(62*s,1),"#fff")   # an impact
def disc(x,y,r): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g>'   # a white circle with a shadow
def target(x,y,r): return disc(x,y,r*1.1)+icon('bullseye',x,y,round(r*1.7,1),P)   # the goal, in a white circle with a shadow
def deliv(x,y,s=1,op=1): return disc(x,y,40*s)+f'<g opacity="{op}">'+icon('package-variant-closed',x,y,round(56*s,1),OR2)+'</g>'   # a deliverable; op fades the package, not its circle
def tree(x0,y0,s=1,hl=None,dim=False):
    # columns
    gx,ax,ix,dx=x0,x0+230*s,x0+460*s,x0+690*s
    actors=[y0-180*s,y0,y0+180*s]
    impacts=[(0,y0-230*s),(0,y0-120*s),(1,y0),(2,y0+180*s)]
    delivs=[(1,y0-215*s),(1,y0-135*s),(1,y0-55*s),(2,y0+30*s),(3,y0+140*s),(3,y0+220*s)]
    o=''
    def col(on): return (G if on else GR) if hl is not None else "#8aa0b8"
    path_a,path_i,path_d=(1 if hl else None),(1 if hl else None),(1 if hl else None)
    for k,ay in enumerate(actors): o+=f'<path d="M{gx} {y0} C{gx+110*s:.0f} {y0} {ax-110*s:.0f} {ay} {ax} {ay}" {st(8*s,col(hl and k==0))}/>'
    for k,(a,iy) in enumerate(impacts): o+=f'<path d="M{ax} {actors[a]:.0f} C{ax+110*s:.0f} {actors[a]:.0f} {ix-110*s:.0f} {iy:.0f} {ix} {iy:.0f}" {st(8*s,col(hl and k==1))}/>'
    for k,(i,dy) in enumerate(delivs): o+=f'<path d="M{ix} {impacts[i][1]:.0f} C{ix+110*s:.0f} {impacts[i][1]:.0f} {dx-110*s:.0f} {dy:.0f} {dx} {dy:.0f}" {st(8*s,col(hl and k==1))}/>'
    o+=target(gx,y0,62*s)
    for k,ay in enumerate(actors): o+=disc(ax,ay,54*s)+person(ax,ay-24*s,.75*s,[B,"#5b7fa6",B][k])
    for k,(a,iy) in enumerate(impacts): o+=impact(ix,iy,1.0*s,G if (hl is None or k==1) else "#a9c98a")
    for k,(i,dy) in enumerate(delivs): o+=deliv(dx,dy,1.0*s,1 if (hl is None or k==1) else .45)
    return o
# The header on our board.
BX,BY,BW,BH=240,200,1120,600
header('impact-mapping-illustration',card(BX,BY,BW,BH,rx=20)+tree(455,500,1.0))
panel('impact-mapping-map',tree(140,400,1.25))
panel('impact-mapping-shortest-path',tree(140,400,1.25,hl=True))
stage('impact-mapping-goal', target(200,130,70))
stage('impact-mapping-actors', person(130,70,1.0,B)+person(200,60,1.1,"#5b7fa6")+person(270,70,1.0,B))
stage('impact-mapping-impacts', person(150,70,1.0,B)+impact(270,130,1.4))
stage('impact-mapping-deliverables', deliv(140,130,1.3)+deliv(260,130,1.3))
stage('impact-mapping-prioritise', tree(68,130,.4,hl=True))
