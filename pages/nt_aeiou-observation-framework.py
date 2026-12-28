# AEIOU Observation Framework: the header, a blank board with five columns of notes (Activities, Environments,
# Interactions, Objects, Users), each headed by a coloured circle with its letter, and a magnifier over the last column.
# The letters are drawn as white strokes, not as text; the column names are left out.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

COLS=["#ee6725","#76b829","#2b8fd6","#d7457b","#dea200"]          # A, E, I, O, U
NOTES=[[Y,BL,PK],[BL,PK],[PK,LG,OR,Y],[LG,OR,Y,BL],[OR,Y,BL]]
ROT=[[-3,2,-2],[4,-3],[-2,3,-1,2],[2,-3,1,-2],[-4,2,-3]]
LET={'A':'M-13 17 L0 -17 L13 17 M-8 6 H8','E':'M10 -17 H-10 V17 H10 M-10 0 H7','I':'M0 -17 V17',
     'O':None,'U':'M-12 -17 V5 Q-12 17 0 17 Q12 17 12 5 V-17'}
def letter(ch,cx,cy):
    """A white letter about 34 high centred at cx cy, as strokes."""
    if ch=='O': return f'<ellipse cx="{cx:.1f}" cy="{cy}" rx="13" ry="17" {st(7,"#fff")}/>'
    return f'<path d="{LET[ch]}" transform="translate({cx:.1f} {cy})" {st(7,"#fff")}/>'
LINES=[[3,2,4],[4,3],[3,2,4,3],[2,4,3,2],[4,3,2]]
def disc_letter(ch,cx,cy,c):
    """The letter in white on a circle of its colour."""
    return f'<circle cx="{cx:.1f}" cy="{cy}" r="38" fill="{c}"/>'+letter(ch,cx,cy)

# A blank board in five columns, one per letter, divided by lines: the letter in its coloured circle at the top of
# its column, the notes in a column below it, a magnifier over the last column.
BX,BY,BW,BH=240,200,1120,600           # the same board as 6 Dimensions of Discovery
o=card(BX,BY,BW,BH,rx=20)
cw=BW/5
for i in range(1,5): o+=f'<path d="M{BX+i*cw:.1f} {BY+36} V{BY+BH-36}" stroke="#d5dde6" stroke-width="3"/>'
o+=f'<path d="M{BX+36} {BY+150} H{BX+BW-36}" stroke="#d5dde6" stroke-width="3"/>'
for i,(c,ns,rs,ls) in enumerate(zip(COLS,NOTES,ROT,LINES)):
    cx=BX+cw*(i+.5)
    o+=disc_letter('AEIOU'[i],cx,BY+76,c)
    for k,(nc,r,l) in enumerate(zip(ns,rs,ls)): o+=sticky(round(cx,1),BY+226+k*84,nc,r,l,NOTE,NOTE)
o+=f'<g filter="url(#sh)">{mag(1262,668,80,B)}</g>'
header('aeiou-observation-framework-illustration',o)

# The five element icons of the Introduction: an icon on a light circle in the colour of its letter,
# with the letter in a small disc at the top right, in the standard size (lib.element_icon).
ICONS=[('activities','running',3),('environments','city',2),('interactions','multi-bubble',1),('objects','cube',4),('users','group',0)]
def badge(ch,c):
    return (f'<circle cx="190" cy="54" r="28" fill="{c}" stroke="#fff" stroke-width="4"/>'
            f'<g transform="translate(190 54) scale(.62) translate(-190 -54)">{letter(ch,190,54)}</g>')
for i,(name,part_,li) in enumerate(ICONS):
    element_icon('aeiou-'+name,LIGHT[li],body=icon(part_,120,124,ICON_W,B)+badge('AEIOU'[i],COLS[i]))

# The example, with its words (allowed_text): an observation of a food stand at a stadium, our notes under the five
# letters, two in a row (2026-12-28).
EX=[('A','Activities',Y,["Ordering food"]),('E','Environments',BL,["Evening","Outside","Crowded","Stadium lights"]),
    ('I','Interactions',PK,["Cashier gives the receipt to a worker","Worker prepares the food","Cashier calls out the order number",
                           "Food is handed over","Customer pays the cashier","People talk in the queue"]),
    ('O','Objects',LG,["Money"]),('U','Users',OR,["Customers","Cashier","Kitchen worker"])]
W,H,CW=1800,700,340
o=allowed_text(50,72,'Observation: a food stand at a stadium',40,B,True,anchor="start")+card(40,110,1720,560,rx=18)
for k,(letter,title,c,notes) in enumerate(EX):
    x=50+k*CW
    if k: o+=f'<path d="M{x} 130 V650" stroke="#dae0e4" stroke-width="3"/>'
    o+=f'<circle cx="{x+46}" cy="168" r="27" fill="{COLS[k]}"/>'+allowed_text(x+46,180,letter,32,'#fff',True)
    o+=allowed_text(x+86,180,title,30,B,True,anchor="start")
    for j,s in enumerate(notes): o+=text_sticky(x+92+(j%2)*156,286+(j//2)*140,c,s,140,19)
panel('aeiou-example-food-stand',o,W,H,white=False)
