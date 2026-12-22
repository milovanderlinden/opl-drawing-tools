import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def target(x,y,r): return ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*f:.0f}" fill="{c}"/>' for f,c in ((1,P),(.7,"#fff"),(.42,P),(.16,"#fff")))
def impact(x,y,s=1,c=G): return f'<circle cx="{x}" cy="{y}" r="{38*s:.0f}" fill="{c}"/><path d="M{x-16*s:.0f} {y+14*s:.0f} L{x+14*s:.0f} {y-14*s:.0f} M{x-4*s:.0f} {y-16*s:.0f} H{x+16*s:.0f} V{y+4*s:.0f}" {st(7*s,"#fff")}/>'
def deliv(x,y,s=1): return pkg(x-34*s,y-28*s,68*s)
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
    o+=f'<circle cx="{gx}" cy="{y0}" r="{70*s:.0f}" fill="#fff"/>'+target(gx,y0,62*s)
    for k,ay in enumerate(actors): o+=f'<circle cx="{ax}" cy="{ay:.0f}" r="{54*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}"/>'+person(ax,ay-24*s,.75*s,[B,"#5b7fa6",B][k])
    for k,(a,iy) in enumerate(impacts): o+=impact(ix,iy,1.0*s,G if (hl is None or k==1) else "#a9c98a")
    for k,(i,dy) in enumerate(delivs): o+=deliv(dx,dy,1.0*s) if (hl is None or k==1) else f'<g opacity=".45">{deliv(dx,dy,1.0*s)}</g>'
    return o
header('impact-mapping-illustration',tree(470,500,.95))
panel('impact-mapping-map',tree(140,400,1.25))
panel('impact-mapping-shortest-path',tree(140,400,1.25,hl=True))
stage('impact-mapping-goal', target(200,130,70))
stage('impact-mapping-actors', person(130,70,1.0,B)+person(200,60,1.1,"#5b7fa6")+person(270,70,1.0,B))
stage('impact-mapping-impacts', person(150,70,1.0,B)+impact(270,130,1.4))
stage('impact-mapping-deliverables', deliv(160,130,1.3)+deliv(260,130,1.3))
stage('impact-mapping-prioritise', tree(68,130,.4,hl=True))
print('ok')
