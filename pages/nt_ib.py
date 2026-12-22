import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"; ICE="#bfe6f7"; ICE2="#8fd3f4"
def ice(x,y,w,h,crack=True):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{ICE}"/></g><path d="M{x+20} {y+30} L{x+w*.35:.0f} {y+30}" {st(10,"#fff")} opacity=".8"/><path d="M{x+20} {y+56} L{x+w*.2:.0f} {y+56}" {st(10,"#fff")} opacity=".8"/>'
    if crack: o+=f'<path d="M{x+w*.5:.0f} {y-4} L{x+w*.44:.0f} {y+h*.3:.0f} L{x+w*.56:.0f} {y+h*.5:.0f} L{x+w*.46:.0f} {y+h*.72:.0f} L{x+w*.54:.0f} {y+h+4:.0f}" fill="none" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
    return o
def face_note(x,y,s=1,c=PK):
    return f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-70*s:.0f}" width="{120*s:.0f}" height="{140*s:.0f}" rx="{5*s:.0f}" fill="{c}"/></g><ellipse cx="{x}" cy="{y+4*s:.0f}" rx="{36*s:.0f}" ry="{46*s:.0f}" fill="none" stroke="{D}" stroke-width="{4*s:.1f}"/><circle cx="{x-14*s:.0f}" cy="{y-8*s:.0f}" r="{4*s:.0f}" fill="{D}"/><circle cx="{x+14*s:.0f}" cy="{y-8*s:.0f}" r="{4*s:.0f}" fill="{D}"/><path d="M{x-14*s:.0f} {y+22*s:.0f} Q{x} {y+34*s:.0f} {x+14*s:.0f} {y+22*s:.0f}" {st(4*s,D)}/><path d="M{x-30*s:.0f} {y-30*s:.0f} Q{x} {y-56*s:.0f} {x+30*s:.0f} {y-30*s:.0f}" {st(6*s,D)}/>'
def animal(x,y,s=1,c=OR2):
    return f'<path d="M{x-46*s:.0f} {y-20*s:.0f} L{x-40*s:.0f} {y-70*s:.0f} L{x-10*s:.0f} {y-42*s:.0f} Z M{x+46*s:.0f} {y-20*s:.0f} L{x+40*s:.0f} {y-70*s:.0f} L{x+10*s:.0f} {y-42*s:.0f}Z" fill="{c}"/><circle cx="{x}" cy="{y}" r="{52*s:.0f}" fill="{c}"/><circle cx="{x-18*s:.0f}" cy="{y-8*s:.0f}" r="{7*s:.0f}" fill="#fff"/><circle cx="{x+18*s:.0f}" cy="{y-8*s:.0f}" r="{7*s:.0f}" fill="#fff"/><path d="M{x-8*s:.0f} {y+12*s:.0f} L{x+8*s:.0f} {y+12*s:.0f} L{x} {y+22*s:.0f}Z" fill="{D}"/>'
def cape(x,y,s=1): return f'<path d="M{x-30*s:.0f} {y-40*s:.0f} Q{x-70*s:.0f} {y+40*s:.0f} {x-60*s:.0f} {y+70*s:.0f} L{x+60*s:.0f} {y+70*s:.0f} Q{x+70*s:.0f} {y+40*s:.0f} {x+30*s:.0f} {y-40*s:.0f}Z" fill="{P}"/>'+person(x,y-70*s,1.0*s,B)+bolt2(x,y+30*s,.35*s,Y,"#d9a400")
def worldmap(x,y,w,h,pins=()):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{BL}"/></g>'
    blobs=[(.2,.35,.13,.18),(.27,.72,.07,.16),(.5,.32,.08,.12),(.53,.65,.08,.2),(.72,.38,.17,.17),(.84,.78,.07,.08)]
    for bx,by,rx,ry in blobs: o+=f'<ellipse cx="{x+bx*w:.0f}" cy="{y+by*h:.0f}" rx="{rx*w:.0f}" ry="{ry*h:.0f}" fill="{LG}"/>'
    for px,py,c in pins: o+=f'<path d="M{x+px*w:.0f} {y+py*h:.0f} l-14 -26 a16 16 0 1 1 28 0z" fill="{c}"/><circle cx="{x+px*w:.0f}" cy="{y+py*h-32:.0f}" r="6" fill="#fff"/>'
    return o
# header: cracked ice between two people with speech bubbles
def half(x,y,w,h,left=True):
    pts=f'{x},{y} {x+w},{y} {x+w-20},{y+h*.3:.0f} {x+w+10},{y+h*.5:.0f} {x+w-14},{y+h*.72:.0f} {x+w},{y+h} {x},{y+h}' if left else f'{x},{y} {x+w},{y} {x+w},{y+h} {x+6},{y+h} {x-20},{y+h*.72:.0f} {x+4},{y+h*.5:.0f} {x-26},{y+h*.3:.0f}'
    return f'<g filter="url(#sh)"><polygon points="{pts}" fill="{ICE2}" stroke="#5aa9cf" stroke-width="8" stroke-linejoin="round"/></g><path d="M{x+24} {y+34} H{x+80}" {st(10,"#fff")}/><path d="M{x+24} {y+62} H{x+54}" {st(10,"#fff")}/>'
o=half(650,340,140,320,True)+half(830,340,140,320,False)
o+=person(500,400,2.3,SKIN[1])+person(1100,400,2.3,SKIN[2])
o+=speech(560,270,1.4,G,G)+speech(1040,270,1.4,OR2,OR2)
o+=''.join(f'<path d="M{800+60*math.cos(math.radians(a)):.0f} {290+60*math.sin(math.radians(a)):.0f} L{800+95*math.cos(math.radians(a)):.0f} {290+95*math.sin(math.radians(a)):.0f}" {st(9,Y)}/>' for a in (-150,-120,-90,-60,-30))
header('ice-breakers-illustration',o)
# activities panel
o=''
for k,(x,y) in enumerate(((60,60),(630,60),(60,420),(630,420))): o+=card(x,y,510,320)
o+=face_note(315,220,1.6,PK)
o+=animal(885,240,1.8,OR2)
o+=cape(315,610,1.5)
o+=worldmap(720,480,330,200,((.22,.4,OR2),(.55,.35,P),(.75,.45,G)))
panel('ice-breakers-activities',o)
# world map panel
o=worldmap(80,100,1040,600,((.2,.33,OR2),(.28,.7,P),(.52,.3,G),(.55,.62,B),(.7,.35,OR2),(.85,.75,P)))
for k,(px,py,c) in enumerate(((.2,.33,Y),(.52,.3,PK),(.7,.35,LG))):
    o+=f'<g filter="url(#sh)"><rect x="{80+px*1040+30:.0f}" y="{100+py*600-110:.0f}" width="70" height="64" rx="5" fill="{c}"/></g>'
panel('ice-breakers-world-map',o)
# stages
stage('ice-breakers-introduce', person(160,80,1.1,SKIN[1])+speech(270,80,.7,"#fff",G))
stage('ice-breakers-activity', face_note(150,130,.75,Y)+animal(280,140,.8,OR2))
stage('ice-breakers-share', group(200,80,B,1.2)+speech(320,70,.6,"#fff",OR2))
print('ok')
