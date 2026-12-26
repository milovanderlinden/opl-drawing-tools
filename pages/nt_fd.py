# Fire Drills: the header, servers on fire, a flashing alarm light and a team with laptops ready to respond; the loop
# (find, alert, talk, fixed) around a flame; the three roles; and the stages Replica, Scenarios, Schedule, Game days
# and Learn. Icons from Material Design Icons (the parts of these names): server, fire-flame, alarm-light (the alarm in the header), group, user, laptop, search, warning-circle-solid,
# chat-bubble, check-circle-solid, dice-five, calendar and clipboard-check.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

GR="#c7d3df"
def flame(x,y,w): return icon('fire-flame',x,y,w,R).replace('/>',f' fill="{Y}"/>',1)
def servers(x,bottom,w,n=3,c=B,light=LIGHT[1]):
    """n servers w wide stacked from bottom up, centred at x, one icon apart (their boxes evenly spaced)."""
    return ''.join(icon('server',x,bottom-w/2-k*w,w,c).replace('/>',f' fill="{light}"/>',1) for k in range(n))
def on_fire(x,bottom,w,n=2):
    """n servers w wide stacked from bottom up, centred at x, with the flame just above them: as in the Game days stage."""
    return servers(x,bottom,w,n)+flame(x,bottom-n*w-34*w/76,66*w/76)
def laptop(x,y,w,c=B): return icon('laptop',x,y,w,c).replace('/>',' fill="#e3e9f0"/>',1)
def die(x,y,w): return icon('dice-five',x,y,w,B).replace('/>',' fill="#fff"/>',1)
def white_card(x,y,w,h,rx=14): return card(x,y,w,h,rx=rx)

# Header: the servers on fire, the alarm light, and the team with their laptops.
o=on_fire(540,780,210)
o+=icon('alarm-light',800,300,170,R)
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
stage('fire-drills-scenarios',o+f'<g transform="rotate(12 200 214)">{flame(200,124,84)}</g>')   # on the top card, turned with it
def calendar_page(x,y,w):
    """The calendar icon w wide centred at x y, with its page white: the page is 5 to 19 by 8 to 19 of the icon's 24 units,
    scaled by 1.025 around 12 11 and moved to 12 11.5 in the part."""
    u=w/24; X=lambda v: x-w/2+(12+1.025*(v-12))*u; Y=lambda v: y-w/2+(11.5+1.025*(v-11))*u
    return f'<rect x="{_n(X(5))}" y="{_n(Y(8))}" width="{_n(X(19)-X(5))}" height="{_n(Y(19)-Y(8))}" fill="#fff"/>'+icon('calendar',x,y,w,B)
# Schedule: the drill on the calendar, the flame on the white page, left of the date the icon marks (12 to 17 units).
stage('fire-drills-schedule',calendar_page(200,130,180)+flame(110+8.4*7.5,40+14.1*7.5,56))   # the drill on the calendar
stage('fire-drills-game',on_fire(140,236,76)+die(290,140,96))
stage('fire-drills-learn',icon('group',140,130,130,SKIN[1])+icon('clipboard-check',290,130,120,B).replace('/>',' fill="#fff"/>',1))
