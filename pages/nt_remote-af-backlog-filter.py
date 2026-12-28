# Backlog Filter (remote:af): the header, backlog items (our sticky notes with writing) dropping into a filter (MDI),
# which sorts them with our arrows into three trays of yellow notes, for proceed, plan and probe,
# each with its symbol (a green check mark, a blue calendar, a red cross), on our board. Icons from Material Design Icons. The canvas example on the page is remote:af's own and is not drawn here.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random, math
rnd=random.Random(7)
PROCEED=G; PLAN="#4aa3df"; PROBE="#e5484d"
def note(cx,cy,c,lines=None,rot=None):
    """Our sticky note, 100 by 84, centred at cx cy, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(cx,cy,c,rot if rot is not None else rnd.uniform(-6,6),lines or rnd.choice((2,3,4)),100,84)
def solid_arrow(p0,c1,c2,p1,c=R,w=ARROW_HD):
    """Our arrow (lib.curve): a curved line from p0 to p1 (a cubic with controls c1 c2), with the arrow head marker on
    the line itself, its tip at p1."""
    return curve(f'M{p0[0]} {p0[1]} C{c1[0]} {c1[1]} {c2[0]} {c2[1]} {p1[0]} {p1[1]}',c,w)
def badge(x,y,sym):
    """A white disc with a shadow at x y, holding the tray's symbol."""
    return f'<g><g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="40" fill="#fff"/></g>'+sym+'</g>'
def tray(cx,y,c,n,sym):
    """A white tray holding n neutral (yellow) notes, its symbol on the top right corner."""
    w=260; o=card(cx-w/2,y,w,130,"#fff",14)
    xs=[cx-60,cx+60] if n==2 else [cx]
    return o+''.join(note(x,y+65,Y,rot=rnd.uniform(-3,3)) for x in xs)+badge(cx+w/2-10,y+4,sym)
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
for cx,cy in ((620,290),(720,265),(820,295),(920,262),(1000,300)):   # the backlog items, falling in
    o+=note(cx,cy,Y)
o+=solid_arrow((800,480),(700,540),(470,520),(470,622))+solid_arrow((800,480),(800,540),(800,570),(800,622))+solid_arrow((800,480),(900,540),(1130,520),(1130,622))   # behind the filter
o+=icon('filter',800,445,230,B)
o+=tray(460,640,PROCEED,2,ok(580,644,31,PROCEED))+tray(800,640,PLAN,2,icon('calendar',920,644,52,PLAN))+tray(1140,640,PROBE,2,bad(1260,644,31,PROBE))
header('backlog-filter-illustration',o)

# The remote:af backlog filter canvas, redrawn in vector with its words (allowed_text, allowed_para), without the
# framework's logo, in our colours (2026-12-28). Drawn at 993 wide, scaled to 1200.
PRO,PLA,PRB="#2a8fd0","#c2259a",R
def bl(x,y,items,width,fs=13,lh=19.3):
    o=''
    for it in items:
        sub=isinstance(it,tuple)
        bx,tx_=(x+28,x+46) if sub else (x,x+12)
        lines=wrap(it[1] if sub else it,width-(46 if sub else 12),fs)
        o+=(allowed_text(bx,y,it[0],fs,B,False,"start") if sub else f'<circle cx="{bx+3}" cy="{y-4.5}" r="2.6" fill="{B}"/>')
        o+=''.join(allowed_text(tx_,y+i*lh,l,fs,B,False,"start") for i,l in enumerate(lines)); y+=len(lines)*lh
    return o
o=f'<rect width="993" height="1162" fill="#fff"/><rect y="118" width="993" height="1044" fill="{Y}"/>'
o+=allowed_text(40,74,"remote:af",52,B,True,"start")+allowed_text(40+text_width("remote:af ",52,True),74,"backlog filter",52,B,False,"start")
o+=f'<rect x="34" y="155" width="926" height="492" fill="#fff" stroke="{B}" stroke-width="4"/>'
o+=allowed_text(56,212,"1",52,"#d81b60",True,"start")+allowed_text(106,200,"filter work",22,B,True,"start")+allowed_para(243,188,"Map the backlog's work items on the matrix based on the criteria around the edges.",420,11.5,B,True,1.4)
XS=[220,457,694,932]; YS=[233,340,448,556]
GRID=[[(PRB,""),(PRB,""),(PRB,"probe")],[(PLA,""),(PLA,"plan"),(PRB,"")],[(PRO,"proceed"),(PLA,""),(PRB,"")]]
for r in range(3):
    for c in range(3):
        f,l=GRID[r][c]
        o+=f'<rect x="{XS[c]}" y="{YS[r]}" width="{XS[c+1]-XS[c]}" height="{YS[r+1]-YS[r]}" fill="{f}" stroke="{B}" stroke-width="2.5"/>'
        if l: o+=allowed_text((XS[c]+XS[c+1])/2,(YS[r]+YS[r+1])/2+7,l,20,"#fff",True)
for r,l in enumerate(("we are not sure what support we need","we need support from outside our team","we can complete this without support")):
    o+=allowed_para(57,(YS[r]+YS[r+1])/2-3,l,150,13,B,True,1.5)
for c,l in enumerate(("we know how to do this and roughly how long it will take","we will need to analyse and plan this","we need to learn to complete this")):
    o+=allowed_para(XS[c]+46,580,l,150,13,B,True,1.4)
o+=f'<rect x="34" y="688" width="926" height="440" fill="#fff" stroke="{B}" stroke-width="4"/>'
o+=allowed_text(54,752,"2",52,"#d81b60",True,"start")+allowed_text(102,740,"action logic",22,B,True,"start")+allowed_para(266,730,"Action the backlog based on which part of the matrix they were placed in by the team intended to deliver the work.",400,11.5,B,True,1.4)
for x,c,l in ((146,PRO,"proceed"),(424,PLA,"plan"),(718,PRB,"probe")):
    o+=f'<rect x="{x}" y="764" width="145" height="44" fill="{c}" stroke="{B}" stroke-width="3"/>'+allowed_text(x+72.5,793,l,18,"#fff",True)
o+=bl(110,836,["sequence these according to cost of delay","these items can be estimated to a reasonable degree of accuracy","estimation principles:",
               ("a.","never treat estimates as a higher class of service than value delivery"),("b.","estimates are for decision support, don't spend more on estimation than you will save if you prevent a bad decision")],232)
o+=bl(388,836,["where there is lead time to acquire expertise (i.e. we are dependent on another team or need external assistance), bring forward those activities",
               "bring items with dependencies forward in sequencing to de-risk delivery","bring experts together in collaborative design sessions to determine how to tackle these",
               "estimates are most likely to be accurate if the people who are doing the work are estimating the work"],250)
o+=bl(678,836,["bring items with dependencies forward in sequencing to de-risk delivery","slice into technical or functional experiments to buy information",
               "don't try to estimate, use timeboxing until you sufficient information","beware of these items, they can derail initiatives if left for the future - bring experiments forward to and aim to turn these into analysis / easy before you plan to execute them"],250)
o+=allowed_text(8,1150,"Inspired by \"A framework to manage uncertainty in early planning of projects\" by Kim Ballestrin and Dr Saeed Shalbafan",9.5,B,True,"start")
o+=allowed_text(985,1150,"© Remote Agility Framework Pty Ltd. Used under license.",9.5,B,True,"end")
panel('remoteaf-backlog-filter',f'<g transform="scale({1200/993:.4f})">{o}</g>',1200,1404)
