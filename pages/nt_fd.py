# Fire Drills: the header, servers on fire, a ringing alarm bell and a team with laptops ready to respond; the loop
# (find, alert, talk, fixed) around a flame; the three roles; and the stages Replica, Scenarios, Schedule, Game days
# and Learn. Icons from Iconoir: server, fire-flame, bell, group, user, laptop, search, warning-circle-solid,
# chat-bubble, check-circle-solid, dice-five, calendar and clipboard-check.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

GR="#c7d3df"
def flame(x,y,w): return icon('fire-flame',x,y,w,R).replace('/>',f' fill="{Y}"/>',1)
def servers(x,bottom,w,n=3,c=B,light=LIGHT[1]):
    """n Iconoir servers w wide stacked from bottom up, centred at x, one icon apart (their boxes evenly spaced)."""
    return ''.join(icon('server',x,bottom-w/2-k*w,w,c).replace('/>',f' fill="{light}"/>',1) for k in range(n))
def laptop(x,y,w,c=B): return icon('laptop',x,y,w,c).replace('/>',' fill="#e3e9f0"/>',1)
def die(x,y,w): return icon('dice-five',x,y,w,B).replace('/>',' fill="#fff"/>',1)
def white_card(x,y,w,h,rx=14): return card(x,y,w,h,rx=rx)

# Header: the servers on fire, the ringing bell, and the team with their laptops.
o=servers(540,780,210,2)+flame(540,300,180)
o+=icon('bell',800,300,150,R)
o+=f'<path d="M722 252 Q704 222 716 190 M878 252 Q896 222 884 190" {st(9,R)}/>'
o+=icon('group',890,520,220,SKIN[0])+icon('user',1110,530,170,SKIN[2])
o+=laptop(840,700,160)+laptop(1020,700,160)
header('fire-drills-illustration',o)

# The loop: find it, raise the alarm, talk it through, fix it, around the flame.
cx,cy,R0=600,400,260
o=f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="none" stroke="{GR}" stroke-width="12" stroke-dasharray="30 18"/>'
pts=[(cx,cy-R0),(cx+R0,cy),(cx,cy+R0),(cx-R0,cy)]
for x,y in pts: o+=f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="100" fill="#fff"/></g>'
o+=icon('search',pts[0][0],pts[0][1],110,B)
o+=f'<circle cx="{pts[1][0]}" cy="{pts[1][1]}" r="50" fill="#fff"/>'+part('warning-circle-solid',pts[1][0]-58,pts[1][1]-58,116,116,P)
o+=icon('chat-bubble',pts[2][0],pts[2][1],110,B).replace('/>',' fill="#fff"/>',1)
o+=f'<circle cx="{pts[3][0]}" cy="{pts[3][1]}" r="50" fill="#fff"/>'+part('check-circle-solid',pts[3][0]-58,pts[3][1]-58,116,116,G)
for a in (45,135,225,315):
    r=math.radians(a); x=cx+R0*math.cos(r); y=cy+R0*math.sin(r); t2=math.radians(a+90)
    o+=f'<path d="M{x-24*math.cos(t2)+14*math.cos(r):.0f} {y-24*math.sin(t2)+14*math.sin(r):.0f} L{x+10*math.cos(t2):.0f} {y+10*math.sin(t2):.0f} L{x-24*math.cos(t2)-14*math.cos(r):.0f} {y-24*math.sin(t2)-14*math.sin(r):.0f}" {st(9,R)}/>'
o+=flame(cx,cy,210)
panel('fire-drills-loop',o)

# The roles: the game council (a group and a green check), the moderator (one person, a die and a flame),
# and the responders (a team with a laptop).
o=white_card(40,120,340,560)+white_card(430,120,340,560)+white_card(820,120,340,560)
o+=icon('group',210,290,190,SKIN[1])+f'<circle cx="210" cy="520" r="56" fill="#fff"/>'+part('check-circle-solid',144,454,132,132,G)
o+=icon('user',600,280,180,SKIN[0])+die(545,520,120)+flame(665,515,110)
o+=icon('group',990,290,190,SKIN[2])+laptop(990,520,170)
panel('fire-drills-roles',o)

# The stages.
stage('fire-drills-replica',servers(115,214,84,2,"#9aa7b5","#e3e9f0")+arrow(172,130,228,130,R,6)+servers(285,214,84,2))
o=''.join(f'<g transform="rotate({-12+k*12} 200 214)"><g filter="url(#sh)"><rect x="150" y="54" width="100" height="140" rx="10" fill="#fff"/></g></g>' for k in range(3))
stage('fire-drills-scenarios',o+flame(200,124,84))
stage('fire-drills-schedule',icon('calendar',200,130,180,B)+flame(200,148,64))   # the drill on the calendar
stage('fire-drills-game',servers(140,236,76,2)+flame(140,50,66)+die(290,140,96))
stage('fire-drills-learn',icon('group',140,130,130,SKIN[1])+icon('clipboard-check',290,130,120,B).replace('/>',' fill="#fff"/>',1))
