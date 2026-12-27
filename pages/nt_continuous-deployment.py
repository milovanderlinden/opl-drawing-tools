# Continuous Deployment: the header, the four stages and two panels, the deployment loop and monitoring, in the style
# of Continuous Integration and Continuous Delivery: commits as white discs with a shadow and a dot, our check badges,
# our arrows, and MDI symbols. The header, on our board: the team (MDI group) sends a change through the checks and the
# green automatic cog (MDI cog on a green disc) straight into production (the MDI monitor with a rising green line),
# and a dashed arrow runs back to the team. The stages Merge (a short branch merged into the main line), Check (three
# checks), Deploy (the automatic cog, our arrow, the monitor with a check) and Monitor (a dashboard with two lines and
# the deployment marked). The loop: five discs with a shadow (MDI code tags, cog, flask, rocket, line chart) linked by
# our arrows. Monitoring: response time and errors rise after the deployment and drop at the rollback; on the right
# the MDI bell, our arrow and the MDI rollback symbol. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LINE="#c7d3df"; SOFT="#8aa0b8"; COG="#5d7a99"
def commit_(x,y,r,c=B):
    """A commit: a white disc with a shadow and a dot in colour c."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r*.5)}" fill="{c}"/>'
def check_(x,y,r): return disc_badge('check-circle-solid',x,y,r,G)
def auto(x,y,r):
    """Automatic deployment: a green disc with a shadow and a white cog."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{G}"/></g>'+icon('cog',x,y,r*1.3,'#fff')
def checks(x,y,w,h):
    """A card with three checks and lines."""
    s=h/160
    return card(x,y,w,h,"#fff",14)+''.join(ok(x+40*s,y+40*s+k*40*s,15*s)+f'<rect x="{_n(x+68*s)}" y="{_n(y+34*s+k*40*s)}" width="{_n([130,105,150][k]*s*w/(240*s))}" height="{_n(12*s)}" rx="{_n(6*s)}" fill="{LINE}"/>' for k in range(3))
def prod(x,y,w,rise=True):
    """Production: the MDI monitor, w wide, with a green line in its screen (rising, or a check)."""
    u=w/24; o=icon('monitor',x,y,w,B)
    if rise:
        pts=[(x-7*u,y+1.5*u),(x-3.5*u,y-.5*u),(x-.5*u,y+.5*u),(x+3*u,y-3*u),(x+7*u,y-4*u)]
        o+='<path d="M'+' L'.join(f'{_n(a)} {_n(b)}' for a,b in pts)+f'" {st(u*.9,G)}/>'
    return o
def lines(x,y,w,h,vals,c,sw):
    """A line through vals (0 to 1, bottom to top) across the box x y w h."""
    pts=[(x+w*k/(len(vals)-1),y+h*(1-v)) for k,v in enumerate(vals)]
    return '<path d="M'+' L'.join(f'{_n(a)} {_n(b)}' for a,b in pts)+f'" {st(sw,c)}/>'
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
Y0=440
o+=icon('account-group',395,Y0,170,SKIN[2])
o+=arrow(490,Y0,545,Y0,R,ARROW_HD)+checks(565,Y0-80,200,160)
o+=arrow(785,Y0,840,Y0,R,ARROW_HD)+auto(920,Y0,70)
o+=arrow(1000,Y0,1055,Y0,R,ARROW_HD)+prod(1180,Y0-5,230)
o+=f'<path d="M1180 570 Q1180 740 800 740 Q395 740 395 545" {st(ARROW_HD,R)} stroke-dasharray="1 30" {HEAD}/>'   # feedback, back to the team
header('continuous-deployment-illustration',o)
# stages
stage('continuous-deployment-merge',f'<path d="M50 150 H350" {st(14,LINE)}/><path d="M90 150 C140 150 150 70 210 70 C270 70 280 150 300 150" {st(12,BL)}/>'
      +commit_(90,150,24)+commit_(210,70,22,BL)+commit_(300,150,26,R))
stage('continuous-deployment-checks',checks(80,50,240,160))
stage('continuous-deployment-deploy',auto(110,130,58)+arrow(180,130,232,130,R,ARROW_ST)+prod(305,125,130,False)+check_(305,118,30))
o=card(70,40,260,180,"#fff",14)
o+=lines(95,70,210,60,[.3,.32,.3,.85,.9,.35,.3,.32],P,6)+lines(95,150,210,50,[.3,.3,.32,.3,.3,.32,.3,.3],BL,6)
o+=f'<path d="M185 60 V205" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/>'
stage('continuous-deployment-monitor',o)
# the deployment loop
o=''; cx,cy,r=600,400,270
ics=[(R,'code-tags'),(B,'cog'),(G,'flask'),(B,'rocket-launch'),(COG,'chart-line')]
pts=[(cx+r*math.cos(math.radians(-90+k*72)),cy+r*math.sin(math.radians(-90+k*72))) for k in range(5)]
for k in range(5):
    (x1,y1),(x2,y2)=pts[k],pts[(k+1)%5]
    a1=math.atan2(y2-y1,x2-x1); sx,sy=x1+100*math.cos(a1),y1+100*math.sin(a1); ex,ey=x2-106*math.cos(a1),y2-106*math.sin(a1)
    mx,my=(sx+ex)/2+((sx+ex)/2-cx)*.25,(sy+ey)/2+((sy+ey)/2-cy)*.25   # bowed outwards, along the circle
    o+=curve(f'M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}',R,ARROW_PN)
for (x,y),(c,n) in zip(pts,ics):
    o+=f'<g filter="url(#sh)"><circle cx="{x:.0f}" cy="{y:.0f}" r="82" fill="{c}"/></g>'+icon(n,x,y,92,'#fff')
panel('continuous-deployment-loop',o,1200,800)
# monitoring
o=card(40,60,1120,680,"#fff",24)
o+=lines(90,130,770,200,[.1,.1,.12,.1,.1,.85,.9,.88,.1,.1,.12,.1],BL,8)
o+=lines(90,430,770,200,[.05,.05,.08,.05,.05,.8,.85,.82,.08,.05,.05,.05],P,8)
o+=f'<path d="M420 100 V700" stroke="{B}" stroke-width="7" stroke-dasharray="18 14"/><path d="M650 100 V700" stroke="{R}" stroke-width="7" stroke-dasharray="18 14"/>'
o+=f'<rect x="900" y="100" width="230" height="600" rx="16" fill="#f3f5f8"/>'+icon('bell',1015,240,150,R)+arrow(1015,340,1015,450,R,ARROW_PN)+icon('backup-restore',1015,560,150,G)
panel('continuous-deployment-monitoring',o)
