# Creativity Warm-ups: the header, six cards in two rows: the first, outlined in orange, a plain circle; in the others
# the same circle has become a planet, a ladybug, a pizza, an eye and a button (lib.circ_idea). The stages Pick (three
# warm-ups, one ticked), Explain (a person and a chat bubble with two ideas), Work (ideas on a sheet, the five-minute
# timer: five minutes, from the page) and Share (three people and a trophy). The examples: nine circles and the ideas
# they become (the first ideas in a grey band), three unfinished figures and the pictures they become, and a paper clip
# (paperclip) with six uses on our sticky notes: bookmark, gesture-tap-button, a zip pull, cellphone, cable-data and
# ornament. No words. All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

GREYL="#9aabbd"
def tile(cx,cy,w,body,edge=None):
    o=card(cx-w/2,cy-w/2,w,w,rx=w*.08)
    if edge: o+=f'<rect x="{cx-w/2}" y="{cy-w/2}" width="{w}" height="{w}" rx="{w*.08}" fill="none" stroke="{edge}" stroke-width="{w*.035:.1f}"/>'
    return o+body

# Header: six cards, a plain circle and five things it became.
o=''
for k,kind in enumerate(("plain","planet","ladybug","pizza","eye","button")):
    cx=540+(k%3)*260; cy=380+(k//3)*260
    o+=tile(cx,cy,210,circ_idea(kind,cx,cy+(8 if kind=="ladybug" else 0),52,B,7),R if k==0 else None)
header('creativity-warmups-illustration',o)

# Pick: three warm-ups, one ticked.
o=''.join(card(50+i*110,64,90,130,rx=10)+circ_idea(("plain","sun","planet")[i],95+i*110,129,22,B,3.5) for i in range(3))+disc_badge('check-circle-solid',318,66,BADGE_ST,G)
stage('creativity-warmups-pick',o)

# Explain: a person explains the warm-up; two ideas in the chat bubble.
o=icon('account',120,170,160,SKIN[1])
o+=f'<g filter="url(#sh)"><path d="M200 48 H370 Q380 48 380 58 V138 Q380 148 370 148 H252 L222 176 V148 H210 Q200 148 200 138 V58 Q200 48 210 48Z" fill="#fff"/></g>'
o+=circ_idea('sun',248,98,20,R,4)+circ_idea('planet',326,98,20,B,4)
stage('creativity-warmups-explain',o)

# Work: five minutes, in silence: ideas on a sheet, the timer.
o=card(60,48,214,164,rx=10)+''.join(circ_idea(k,104+(i%3)*64,96+(i//3)*70,20,B,3.5) for i,k in enumerate(("sun","planet","ladybug","eye","plain","plain")))
o+=timer(330,130,5,50)
stage('creativity-warmups-work',o)

# Share: everyone shows their ideas; the most and the strangest win.
o=icon('trophy',200,64,92,"#f2b705")+icon('account',110,190,120,SKIN[0])+icon('account',200,180,130,SKIN[2])+icon('account',290,190,120,SKIN[1])
stage('creativity-warmups-share',o)

# Nine circles: the sheet, the first ideas everyone has (sun, clock, face) and the further ones.
o=f'<rect x="40" y="40" width="250" height="720" rx="18" fill="#eef1f5"/>'
o+=''.join(circ_idea('plain',95+(k%3)*70,110+(k//3)*100,28,GREYL,4) for k in range(9))
o=f'<rect x="40" y="60" width="250" height="560" rx="18" fill="#eef1f5"/>'+''.join(circ_idea('plain',95+(k%3)*70,180+(k//3)*120,28,GREYL,4) for k in range(9))
o+=arrow(310,340,360,340,GREYL,7)
o+=f'<rect x="380" y="30" width="780" height="190" rx="18" fill="#e3e9f0"/>'
for i,kind in enumerate(("sun","clock","face")): o+=tile(520+i*260,125,150,circ_idea(kind,520+i*260,125,40,GREYL,5))
for i,kind in enumerate(("planet","glasses","pizza","ladybug","lens","wheel")):
    cx=520+(i%3)*260; cy=360+(i//3)*230
    o+=tile(cx,cy,150,circ_idea(kind,cx-(30 if kind=="glasses" else 8 if kind=="lens" else 0),cy+(5 if kind=="ladybug" else 0),(26 if kind=="glasses" else 38),B,5))
panel('creativity-warmups-circles',o,white=False)

# Unfinished figures: an arch becomes an umbrella in the rain, a spiral the shell of a snail, a zigzag a mountain.
def ln_(d,c=B,w=5): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
PAIRS=[(ln_('M0 40 Q40 -30 80 40'),
        ln_('M0 40 Q40 -30 80 40')+ln_('M0 40 H80 M40 40 V95 Q40 108 28 104')+''.join(ln_(f'M{dx} {dy} l-4 10',BL) for dx,dy in ((-20,60),(100,50),(-10,100),(95,100),(10,130),(70,130)))),
       (ln_('M40 40 m-6 0 a6 6 0 1 1 12 0 a12 12 0 1 1 -24 0 a18 18 0 1 1 36 0'),
        ln_('M40 40 m-6 0 a6 6 0 1 1 12 0 a12 12 0 1 1 -24 0 a18 18 0 1 1 36 0')+ln_('M10 62 H110 Q125 62 122 45 M110 62 Q128 40 118 20 M118 20 l-4 -14 M118 20 l6 -12')+f'<circle cx="114" cy="4" r="3.5" fill="{B}"/><circle cx="125" cy="6" r="3.5" fill="{B}"/>'),
       (ln_('M0 70 L25 20 L45 50 L70 0 L95 70'),
        ln_('M0 70 L25 20 L45 50 L70 0 L95 70')+ln_('M70 0 V-34 M70 -34 L92 -26 L70 -18',R)+f'<circle cx="-5" cy="-20" r="14" fill="none" stroke="{Y}" stroke-width="5"/>'+ln_('M-20 100 H115'))]
o=''
for i,(stim,done) in enumerate(PAIRS):
    y=70+i*240
    o+=card(120,y,190,190,rx=12)+f'<g transform="translate(155 {y+50}) scale(1.5)">{stim}</g>'
    o+=arrow(340,y+95,430,y+95,GREYL,7)
    o+=card(460,y-10,420,210,rx=12)+f'<g transform="translate(600 {y+(16,60,74)[i]}) scale(1.2)">{done}</g>'
panel('creativity-warmups-unfinished',f'<g transform="translate(110 0)">{o}</g>',white=False)

# Unusual uses: a paper clip, and six uses on our notes.
def zip_pull(x,y,s):
    return f'<path d="M{x} {y-34*s} V{y+34*s}" {st(5*s,B)}/>'+''.join(f'<path d="M{x-12*s} {y+(-26+k*12)*s} H{x+12*s}" {st(5*s,B)}/>' for k in range(5))+f'<rect x="{x-9*s}" y="{y+30*s}" width="{18*s}" height="{26*s}" rx="{5*s}" fill="{R}"/>'
o=card(470,250,260,300,rx=14)+icon('paperclip',600,400,210,"#5d7a99")
for x,y,c,r,body in ((210,170,Y,-3,icon('bookmark',210,170,90,B)),(370,420,BL,2,icon('gesture-tap-button',370,420,96,P)),(210,620,PK,-2,zip_pull(210,612,1.1)),
                     (990,170,LG,3,icon('cellphone',990,170,90,B)),(860,420,OR,-2,icon('cable-data',860,420,90,B)),(990,620,Y,2,icon('ornament',990,620,96,R))):
    o+=sticky(x,y,c,r,0,180)+body
panel('creativity-warmups-uses',o,white=False)
