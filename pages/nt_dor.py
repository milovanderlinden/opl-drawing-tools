import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
o=note(430,440,180,130,Y,-3)+arrow(625,505,675,505,"#9aa7b5",10)+clip(695,340,190,300,["","","","",""],22)+arrow(900,505,950,505,R,11)
o+=person(1030,470,1.15,SKIN[0])+person(1120,490,1.15,SKIN[2])+note(1000,330,120,80,Y,3,2)+ok(1115,335,24)
header('definition-of-ready-illustration',o)
# INVEST: six icon cards
inv=[(BL,"link"),(G,"bubble"),(Y,"gem"),(OR,"calc"),(PK,"small"),(LG,"tube")]
o=''
for i,(c,ic) in enumerate(inv):
    x=50+(i%3)*375; y=50+(i//3)*360
    o+=icard(x,y,345,330,c)
    ix,iy=x+172,y+180; s=2.0
    if ic=="link": o+=f'<rect x="{ix-75}" y="{iy-26}" width="80" height="52" rx="26" fill="none" stroke="{B}" stroke-width="12"/><rect x="{ix-5}" y="{iy-26}" width="80" height="52" rx="26" fill="none" stroke="{B}" stroke-width="12"/>'
    if ic=="bubble": o+=f'<path d="M{ix-75} {iy-55} H{ix+70} V{iy+25} H{ix-15} L{ix-45} {iy+60} V{iy+25} H{ix-75}Z" fill="none" stroke="{B}" stroke-width="11" stroke-linejoin="round"/>'
    if ic=="gem": o+=f'<path d="M{ix-65} {iy-22} L{ix-36} {iy-60} H{ix+36} L{ix+65} {iy-22} L{ix} {iy+60}Z M{ix-65} {iy-22} H{ix+65}" fill="{Y}" fill-opacity=".35" stroke="{B}" stroke-width="10" stroke-linejoin="round"/>'
    if ic=="calc": o+=f'<rect x="{ix-55}" y="{iy-70}" width="110" height="135" rx="12" fill="none" stroke="{B}" stroke-width="10"/><rect x="{ix-36}" y="{iy-50}" width="72" height="28" rx="4" fill="{B}"/>'+''.join(f'<circle cx="{ix-24+(k%3)*24}" cy="{iy+4+(k//3)*28}" r="7" fill="{B}"/>' for k in range(6))
    if ic=="small": o+=f'<rect x="{ix-85}" y="{iy-60}" width="110" height="110" rx="12" fill="none" stroke="#9aa7b5" stroke-width="9" stroke-dasharray="14 10"/><rect x="{ix+40}" y="{iy}" width="50" height="50" rx="8" fill="{B}"/>'
    if ic=="tube": o+=flask(ix,iy-70,1.25,G)
panel('definition-of-ready-invest',o)
# flow: board with ready and done
o=''
for k,(ns,x) in enumerate((([Y,PK,BL],40),([OR,LG],440),([LG,BL],840))):
    o+=card(x,120,320,560)+f'<rect x="{x+60}" y="150" width="200" height="18" rx="9" fill="#c7d3df"/>'+''.join(f'<rect x="{x+50}" y="{200+j*130}" width="220" height="100" rx="6" fill="{c}"/>' for j,c in enumerate(ns))
for x,c in ((375,B),(775,R)):
    o+=clip(x-5,260,60,190,["","",""],12).replace('width="100" height="30"','width="40" height="20"').replace(f'x="{x-5+30-50}"',f'x="{x+5}"')
    o+=arrow(x-20,720,x+80,720,c,12)
panel('definition-of-ready-flow',o)
print('ok')