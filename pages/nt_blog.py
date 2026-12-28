import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
lap=open_laptop
def clipboard(x,y,s,checks):
    o=f'<rect x="{x-90*s:.0f}" y="{y-120*s:.0f}" width="{180*s:.0f}" height="{240*s:.0f}" rx="{14*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{7*s:.0f}" filter="url(#sh)"/><rect x="{x-40*s:.0f}" y="{y-136*s:.0f}" width="{80*s:.0f}" height="{32*s:.0f}" rx="{8*s:.0f}" fill="{B}"/>'
    for k in range(checks):
        yy=y-60*s+k*62*s
        o+=ok(x-48*s,yy,18*s)+f'<rect x="{x-16*s:.0f}" y="{yy-7*s:.0f}" width="{86*s:.0f}" height="{14*s:.0f}" rx="{7*s:.0f}" fill="#d5dde6"/>'
    return o
def book(x,y,w,h,c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="{B}" stroke-width="5"/><rect x="{x+8}" y="{y+14}" width="{w-16}" height="8" rx="4" fill="#fff" opacity=".7"/>'
plus=plus_circle
def tile(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" filter="url(#sh)"/>'

# 1. rollouts: a laptop with a rocket taking off from it (rocket-launch), and a clipboard (clipboard-text) whose three
# lines (at 8, 12 and 16 of its 24 units, from 7) each start with a green check
def checklist(x,y,w):
    u=w/24; o=icon('clipboard-text',x,y,w,B)
    for ly in (8,12,16):
        cx,cy=x+(7.6-12)*u,y+(ly-12)*u
        o+=f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{1.5*u:.1f}" fill="#fff"/>'+icon('check-circle-solid',round(cx,1),round(cy,1),3.1*u,G)
    return o
H=lap(620,600,1.6)+icon('rocket-launch',640,330,250,R)+checklist(1030,470,380)
header('blog-software-rollouts-illustration',H)

# 2. contribute: a shelf of books (the MDI book, 16 of its 24 units wide and 20 tall, standing on its foot at 22),
# a new green book with a plus (book-plus) coming to the shelf, and three people below
SHELF=520
def shelf_book(x,h,c):
    """The book icon h tall standing on the shelf, its left edge at x; returns the drawing and its right edge."""
    S=h*24/20; return icon('book',x-4/24*S+S/2,SHELF-22/24*S+S/2,S,c),x+16/24*S
H=f'<rect x="440" y="{SHELF}" width="740" height="24" rx="8" fill="{B}"/>'
x=462
for h,c in ((190,R),(160,Y),(205,BL)):
    d,x=shelf_book(x,h,c); H+=d; x+=14
H+=f'<g transform="rotate(-12 1075 390)">{icon("book-plus",1075,390,170,G)}</g>'
H+=person(560,660,1.2,SKIN[0])+person(800,670,1.2,SKIN[2])+person(1040,660,1.2,SKIN[1])
header('blog-contribute-illustration',H)

# 3. DORA: four gauge tiles
H=''
for k,(fr,c) in enumerate(((.8,G),(.65,G),(.3,G),(.85,BL))):
    x=470+(k%2)*360; y=250+(k//2)*250
    H+=gauge_tile(x,y,fr,c)
header('blog-dora-metrics-illustration',safe(H,1.4,800,480))

# 4. DDD: three bounded contexts (dashed circles), each holding a few linked domain things on icon discs (lib.icon_disc):
# sales (account, cart, tag), shipping (package-variant-closed, truck), billing (receipt-text, credit-card);
# lines link things across the contexts
H=''
for cx,cy,r,c in ((620,430,190,"#e3f1fb"),(1000,380,150,"#dff0d0"),(940,660,120,"#fde6d8")):
    H+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="{B}" stroke-width="6" stroke-dasharray="18 12"/>'
nodes=[(545,365,'account',B),(700,355,'cart',R),(620,515,'tag',G),(965,330,'package-variant-closed',B),(1060,435,'truck',R),
       (888,640,'receipt-text',G),(992,680,'credit-card',B)]
for a,b in ((0,1),(0,2),(1,2),(3,4),(5,6),(1,3),(2,5)):
    H+=f'<path d="M{nodes[a][0]} {nodes[a][1]} L{nodes[b][0]} {nodes[b][1]}" {st(6,B)}/>'
H+=''.join(icon_disc(x,y,n,c) for x,y,n,c in nodes)
header('blog-domain-driven-design-illustration',safe(H,1.3,820,500))

# 5. remote facilitation: video call grid with sticky notes on the side
H=f'<rect x="420" y="230" width="560" height="400" rx="20" fill="{B}" filter="url(#sh)"/>'
for k in range(6):
    x=440+(k%3)*180; y=250+(k//3)*180
    H+=f'<rect x="{x}" y="{y}" width="160" height="160" rx="12" fill="{["#e3f1fb","#dff0d0","#fde6d8","#fff4cc","#fde3ea","#e3e9f0"][k]}"/>'+person(x+80,y+60,0.9,SKIN[k%4])
H+=f'<rect x="640" y="630" width="120" height="50" fill="{B}"/><rect x="560" y="680" width="280" height="22" rx="10" fill="#3f5f80"/>'
import random
rnd=random.Random(11)   # our sticky notes (lib.sticky), each placed, turned and written on at random
for k,c in enumerate((Y,PK,BL,LG)):
    H+=sticky(round(1078+(k%2)*110+rnd.uniform(-8,8),1),round(328+(k//2)*120+rnd.uniform(-8,8),1),c,round(rnd.uniform(-8,8),1),rnd.choice((2,3,4)),96,96)
H+=timer(1130,590,15,74)   # a 15-minute timebox (svg/icons/timer-15.svg)
header('blog-remote-facilitation-illustration',safe(H,1.25,800,470))

# 6. home working space: a desk with a laptop, a plant (sprout in a pot) and a desk lamp (desk-lamp-on), a window
# (window-closed-variant) with the sun (weather-sunny) in its top right pane, and an office chair (chair-rolling)
DESK=600; WOOD="#8a5a3c"
def window(x,y,S):
    """The window icon S wide centred at x y, its panes (5..19 by 4..20 of 24 units) light blue, the sun in the top
    right pane (13..19 by 4..11)."""
    u=S/24
    o=f'<rect x="{x-7*u:.0f}" y="{y-8*u:.0f}" width="{14*u:.0f}" height="{16*u:.0f}" fill="#e3f1fb"/>'
    o+=icon('weather-sunny',round(x+4*u,1),round(y-4.5*u,1),round(7*u,1),Y)
    return o+icon('window-closed-variant',x,y,S,B)
H=window(560,290,270)
H+=f'<rect x="430" y="{DESK}" width="740" height="26" rx="8" fill="{WOOD}"/><path d="M480 {DESK+26} V800 M1120 {DESK+26} V800" {st(14,WOOD)}/>'
H+=lap(800,DESK-90,1.15)
H+=f'<path d="M500 {DESK} L515 {DESK-55} H585 L600 {DESK}Z" fill="{OR}"/>'+icon('sprout',550,DESK-55-10*5,120,G)   # sprout: foot at 22 of 24
H+=icon('desk-lamp-on',1060,round(DESK-10*230/24,1),230,B)                                                  # lamp: foot at 22 of 24
H+=icon('chair-rolling',800,DESK+125,240,B)
header('blog-home-working-space-illustration',H)

# 7. open decision: people with speech bubbles (chat-bubble-empty) around a fork (call-split); the branch to the
# right, with the stem, in green and ending at a check, the one to the left in grey
def fork(x,y,S):
    """The call-split icon S wide centred at x y: grey, with the part right of 11 of its 24 units (the stem and the
    right branch) drawn again in green over it."""
    u=S/24; cx=x+(11-12)*u
    clip=f'<clipPath id="fork-right"><rect x="{cx:.0f}" y="{y-S/2:.0f}" width="{S/2+u:.0f}" height="{S:.0f}"/></clipPath>'
    return (f'<defs>{clip}</defs>'+icon('call-split',x,y,S,"#c7d3df")
            +f'<g clip-path="url(#fork-right)">'+icon('call-split',x,y,S,G)+'</g>')
FS=480; u=FS/24   # not S: lib uses S for its image folder
H=fork(800,500,FS)+ok(round(800+8*u+34,1),round(500-8*u-34,1),46)        # the check just past the right arrow's tip (20 4)
H+=person(560,560,1.0,SKIN[0])+person(1040,580,1.0,SKIN[1])+person(650,680,0.9,SKIN[2])+person(960,690,0.9,SKIN[3])
H+=icon('chat-bubble-empty',500,450,84,B)+icon('chat-bubble-empty',1110,470,84,B)
header('blog-open-decision-framework-illustration',safe(H,1.25,800,545))

# 8. multiplier: one leader (account-star, the star in yellow) in a yellow ring, orange arrows to many people
def leader(x,y,LS):
    """The account-star icon LS wide centred at x y, its star (left of 9.5 and above 15 of 24 units) drawn again in yellow."""
    u=LS/24
    clip=f'<clipPath id="leader-star"><rect x="{x-LS/2:.0f}" y="{y-LS/2:.0f}" width="{9.5*u:.0f}" height="{15*u:.0f}"/></clipPath>'   # the star ends at 14.8, the body starts below 15 there
    x0,y0=x-LS/2,y-LS/2   # the rest of the icon: right of 9.5, or below 15, so no dark edge shows round the star
    rest=(f'<clipPath id="leader-rest"><rect x="{x0+9.5*u:.0f}" y="{y0:.0f}" width="{14.5*u:.0f}" height="{LS:.0f}"/>'
          f'<rect x="{x0:.0f}" y="{y0+15*u:.0f}" width="{LS:.0f}" height="{9*u:.0f}"/></clipPath>')
    return (f'<defs>{clip}{rest}</defs><g clip-path="url(#leader-rest)">'+icon('account-star',x,y,LS,SKIN[2])+'</g>'
            +f'<g clip-path="url(#leader-star)">'+icon('account-star',x,y,LS,Y)+'</g>')
H=f'<circle cx="620" cy="490" r="150" fill="none" stroke="{Y}" stroke-width="10" opacity=".8"/>'+leader(620,490,240)
for k,(x,y,s_) in enumerate(((920,300,.8),(920,470,.8),(920,640,.8),(1080,230,.7),(1080,380,.7),(1080,530,.7),(1080,680,.7))):
    H+=person(x,y,s_,SKIN[k%4])
for y in (320,490,660): H+=arrow(784,490,870,y+10 if y!=490 else 490,R,ARROW_HD)
header('blog-multiplier-illustration',safe(H,1.3,830,470))

# 9. culture why: concentric circles with the question mark (help-circle-solid) at the centre, people around
H=''.join(f'<circle cx="800" cy="460" r="{r}" fill="{c}" stroke="{B}" stroke-width="6"/>' for r,c in ((250,"#e3f1fb"),(170,"#dff0d0"),(90,Y)))+icon('help-circle-solid',800,460,150,B)   # the MDI help-circle at the centre
for k,(x,y) in enumerate(((470,620),(1130,620),(460,330),(1140,330))): H+=person(x,y,0.9,SKIN[k])
header('blog-culture-why-illustration',safe(H,1.25,800,480))

# 10. open organization: an open door (door-open) with a person in the doorway, connected to people in a network around it
DW=480; du=DW/24   # the door-open icon, its doorway (12..19 by 5..19 of 24 units) centred on 800 470, lit yellow
dx,dy=800-3.5*du,470
H=f'<rect x="{dx:.0f}" y="{dy-7*du:.0f}" width="{7*du:.0f}" height="{14*du:.0f}" fill="#fff4cc"/>'+icon('door-open',round(dx,1),dy,DW,B)
pts=[(450,330),(420,560),(1150,320),(1180,560)]
H=''.join(f'<path d="M800 480 L{x} {y}" {st(5,BL)} stroke-dasharray="12 10"/>' for x,y in pts)+H   # the lines behind the door
H+=person(800,440,1.3,SKIN[2])
for k,(x,y) in enumerate(pts[:4]): H+=f'<circle cx="{x}" cy="{y+30}" r="60" fill="#fff" filter="url(#sh)"/>'+person(x,y,0.7,SKIN[k])
header('blog-open-organization-illustration',safe(H,1.2,800,520))
print('ok')
