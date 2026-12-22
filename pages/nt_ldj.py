import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; GN="#8bd17c"; RD="#f4a3a3"; YE="#ffe27a"; DOT="#d6177a"
def note(x,y,c,w=90,h=70,rot=0): return f'<g transform="rotate({rot} {x+w/2} {y+h/2})" filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}"/></g>'
# header: bolt in centre, green notes left (working), pink notes right (problems), dots on two
o=''
for (x,y,r) in ((470,260,-6),(560,330,4),(470,420,3),(560,500,-5),(480,590,6)): o+=note(x,y,GN,100,78,r)
for (x,y,r) in ((1030,250,5),(940,330,-4),(1040,420,-3),(950,510,6),(1040,600,-6)): o+=note(x,y,RD,100,78,r)
o+=f'<circle cx="1010" cy="360" r="11" fill="{DOT}"/><circle cx="1036" cy="360" r="11" fill="{DOT}"/><circle cx="1110" cy="455" r="11" fill="{DOT}"/>'
o+=bolt2(800,480,2.6,Y,"#d99a00")
header('decision-jam-illustration',o)
# reframe panel: pink problem note -> arrow -> yellow note with question mark
o=note(130,240,RD,320,260)+excl(290,370,70,"#c2410c")
o+=arrow(500,370,690,370,G,14)
o+=note(750,240,YE,320,260)+qmark(910,360,1.3,B)
panel('decision-jam-reframe',o)
# effort / impact matrix with quick-win quadrant highlighted
o=f'<rect x="250" y="80" width="320" height="300" fill="#dff3d8"/>'
o+=f'<path d="M250 680 V80 M250 680 H1000" {st(10,D)}/><path d="M236 100 L250 70 L264 100z" fill="{D}"/><path d="M980 666 L1010 680 L980 694z" fill="{D}"/>'
o+=f'<path d="M250 380 H990 M620 80 V680" stroke="#9aa7b5" stroke-width="5" stroke-dasharray="16 12"/>'
o+=note(300,140,YE,110,80)+note(430,240,YE,110,80)+note(700,150,YE,110,80)+note(330,460,YE,110,80)+note(760,500,YE,110,80)
o+=ok(355,120,26)+''.join(f'<circle cx="{340+k*24}" cy="238" r="9" fill="{DOT}"/>' for k in range(3))
panel('decision-jam-matrix',o)
print('ok')
