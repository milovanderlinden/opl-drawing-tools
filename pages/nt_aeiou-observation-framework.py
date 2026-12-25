# AEIOU Observation Framework: the header, a clipboard with five columns of notes (Activities, Environments,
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

o=clipboard(800,509)
cw=938/5
for i in range(1,5): o+=f'<path d="M{331+i*cw:.1f} 262 V786" stroke="#d5dde6" stroke-width="3"/>'
for i,(c,ns,rs,ls) in enumerate(zip(COLS,NOTES,ROT,LINES)):
    cx=331+cw*(i+.5)
    o+=f'<circle cx="{cx:.1f}" cy="286" r="36" fill="{c}"/>'
    o+=letter('AEIOU'[i],cx,286)
    for k,(nc,r,l) in enumerate(zip(ns,rs,ls)): o+=sticky(round(cx,1),420+k*98,nc,r,l)
o+=f'<g filter="url(#sh)">{mag(1255,640,80,B)}</g>'
header('aeiou-observation-framework-illustration',o)
