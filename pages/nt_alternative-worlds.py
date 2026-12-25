# Alternative Worlds: the header, six worlds as planets with a ring, each with the icon of a kind of inspiration
# (charities, people, customer experience, business models, creative organisations, global reach), joined by
# dotted lines to the question card in the middle: a question mark and the notes with the ideas. No words.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

PU="#c9b8ef"
CX,CY=800,500
WORLDS=[(630,290,OR,'heart'),(970,290,Y,'user'),(520,500,PK,'shop'),
        (1080,500,LG,'star'),(630,710,BL,'rocket'),(970,710,PU,'globe')]
RING='#6f8fb0'

o=''
for x,y,c,k in WORLDS:
    o+=f'<line x1="{CX}" y1="{CY}" x2="{x}" y2="{y}" stroke="{RING}" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>'
for x,y,c,k in WORLDS:
    ring=f'<ellipse cx="{x}" cy="{y}" rx="94" ry="28" transform="rotate(-14 {x} {y})" fill="none" stroke="{RING}" stroke-width="6" stroke-opacity=".75"/>'
    # The back of the ring behind the planet, the front half over it.
    o+=ring+f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="70" fill="{c}"/></g>'
    o+=f'<clipPath id="f{x}{y}"><rect x="{x-110}" y="{y-6}" width="220" height="60" transform="rotate(-14 {x} {y})"/></clipPath>'
    o+=f'<g clip-path="url(#f{x}{y})">{ring}</g>'
    o+=icon(k,x,y,70)
o+=card(660,395,280,210,rx=16)
o+=f'<path d="M660 411 a16 16 0 0 1 16 -16 h248 a16 16 0 0 1 16 16 v30 h-280 z" fill="{R}"/>'
o+=qmark(CX,486,.62,B)
for i,(c,r,l) in enumerate([(BL,-5,3),(PK,2,2),(LG,4,3)]):
    o+=sticky(CX-78+i*78,566,c,r,l,56,56)
header('alternative-worlds-illustration',o)

# Stuck for inspiration: six cards, one per kind of inspiration, each with its world's icon on its colour,
# three rows for examples and a dashed row to write your own. The categories and examples are on the page.
CATS=[(BL,'rocket'),(OR,'heart'),(LG,'star'),(Y,'user'),(PK,'shop'),(PU,'globe')]
o=''
cw,ch,gx,gy=340,320,30,40
x00,y00=(1200-3*cw-2*gx)/2,(800-2*ch-gy)/2
for i,(c,k) in enumerate(CATS):
    x0,y0=x00+(i%3)*(cw+gx),y00+(i//3)*(ch+gy)
    cx=x0+cw/2
    o+=card(x0,y0,cw,ch,rx=18)
    o+=f'<circle cx="{cx}" cy="{y0+80}" r="56" fill="{c}"/>'+icon(k,cx,y0+80,84)
    for j in range(3):
        o+=f'<rect x="{x0+30}" y="{y0+160+j*36}" width="{cw-60}" height="26" rx="8" fill="#eef1f5"/>'
    o+=f'<rect x="{x0+30}" y="{y0+268}" width="{cw-60}" height="28" rx="8" fill="none" stroke="#9aa9bb" stroke-width="3" stroke-dasharray="8 7"/>'
panel('alternative-worlds-inspiration',o,white=False)
