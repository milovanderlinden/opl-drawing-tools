# Chaos Engineering: the header, the four stages of the experiment cycle and the three kinds of disruption, without
# words or numbers. The header, on our board: the router (lib.router) sends traffic to three servers (lib.environment);
# lightning (MDI flash) strikes the middle one, which is faded with our red cross badge and an idle link, and a dashboard
# shows the steady state, a green line well below an orange dashed limit. The stages Hypothesis (the dashboard with
# our question badge), Testing (lightning on a server), Blast radius (dashed rings around one small server), Insights
# (a light bulb inside the MDI refresh symbol), Server shutdown (a faded server with the cross), Latency injection (the network
# line with the MDI slow speedometer) and Resource exhaustion (our gauge at full over a chip). Icons from Material
# Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(2)
BOLT="#f59e0b"; SOFT="#8aa0b8"
def dashboard(x,y,w,h):
    """A dashboard card: a steady green line, well below an orange dashed limit."""
    pts=[(x+w*.07+k*(w*.86/9),y+h*.66+rnd.uniform(-h*.04,h*.04)) for k in range(10)]
    return (card(x,y,w,h,"#fff",12)+f'<path d="M{_n(x+w*.07)} {_n(y+h*.3)} H{_n(x+w*.93)}" {st(max(3,h*.04),R)} stroke-dasharray="{_n(h*.08)} {_n(h*.07)}"/>'
            +f'<path d="M'+' L'.join(f'{_n(a)} {_n(b)}' for a,b in pts)+f'" {st(max(4,h*.06),G)}/>')
def down(x,y,s):
    """A server that is down: the environment faded, with our red cross badge on its bottom right corner."""
    return f'<g opacity=".45">'+environment(x,y,ENV_BLUE,s)+'</g>'+disc_badge('xmark-circle-solid',x+60*s,y+42*s,24*s,P)
def bolt(x,y,w): return icon('flash',x,y,w,BOLT)
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
RX,RY=800,280; SY=460
for x in (500,1100): o+=link(RX,RY+40,x,SY-90,B,10)
o+=link_idle(RX,RY+50,800,SY-90,8)
o+=router(RX,RY,1.5)
o+=environment(500,SY,ENV_BLUE,1.6)+environment(1100,SY,ENV_BLUE,1.6)+bolt(935,350,140)+down(800,SY,1.6)
o+=dashboard(540,590,520,180)
header('chaos-engineering-illustration',o)
# the experiment cycle
stage('chaos-engineering-hypothesis',dashboard(80,55,240,150)+disc_badge('help-circle-solid',318,62,26,B))
stage('chaos-engineering-testing',environment(125,140,ENV_BLUE,.85)+environment(265,140,ENV_BLUE,.85)+bolt(325,80,80))
rings=''.join(f'<circle cx="200" cy="130" r="{r}" fill="none" stroke="{SOFT}" stroke-width="3" stroke-dasharray="8 7"/>' for r in (110,80,50))
stage('chaos-engineering-blast-radius',rings+f'<circle cx="200" cy="130" r="26" fill="{R}"/>'+icon('server',200,130,32,'#fff'))
stage('chaos-engineering-insights',icon('refresh',200,130,215,R)+icon('lightbulb',196,134,88,Y))
# kinds of disruption
stage('chaos-engineering-shutdown',environment(125,135,ENV_BLUE,.85)+down(265,135,.85))
o=f'<path d="M50 130 H350" {st(8,BL)}/>'+''.join(f'<circle cx="{x}" cy="130" r="11" fill="{B}"/>' for x in (80,115,150))
stage('chaos-engineering-latency',o+f'<g filter="url(#sh)"><circle cx="260" cy="130" r="58" fill="#fff"/></g>'+icon('speedometer-slow',260,130,80,R))
stage('chaos-engineering-exhaustion',gauge(200,175,115,1.0,R)+icon('chip',200,118,64,B))
