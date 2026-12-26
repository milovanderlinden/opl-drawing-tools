import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def jrow(x,y,n,cw,ch,gap,cols=None):
    o=f'<path d="M{x-20} {y+ch/2} H{x+n*(cw+gap)-gap+20}" stroke="#9aa7b5" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round"/>'
    for i in range(n): o+=f'<g filter="url(#sh)"><rect x="{x+i*(cw+gap)}" y="{y}" width="{cw}" height="{ch}" rx="6" fill="{(cols or [Y]*n)[i]}"/></g>'
    return o
o=card(440,250,720,190)+jrow(480,295,4,140,100,50)
o+=person(520,600,1.3,SKIN[0])+person(610,620,1.3,SKIN[2])
for i in range(3): o+=person(930+i*100,600+(i%2)*18,1.15,SKIN[(i+1)%4])
o+=thumb(930,520,True,1.0,G)+thumb(1130,525,False,1.0,R)+f'<circle cx="1030" cy="515" r="28" fill="#fff" stroke="#9aa7b5" stroke-width="5"/>'+qmark(1030,510,.6,B)
o+=arrow(690,660,860,660,"#9aa7b5",8)+arrow(860,690,690,690,"#9aa7b5",8)
header('design-retro-active-illustration',o)
# example board
o=jrow(60,40,5,190,120,45)+f'<g filter="url(#sh)"><rect x="60" y="185" width="190" height="80" rx="6" fill="{BL}"/><rect x="295" y="185" width="190" height="80" rx="6" fill="{BL}"/></g>'
o+=f'<path d="M40 300 H1160" stroke="#dbe3ec" stroke-width="5"/>'
o+=thumb(110,370,True,1.6,G)+thumb(700,370,False,1.6,R)
for k,(x0,c) in enumerate(((60,LG),(650,OR))):
    for i in range(8): o+=f'<g filter="url(#sh)"><rect x="{x0+(i%4)*125}" y="{440+(i//4)*150}" width="110" height="120" rx="5" fill="{c}" transform="rotate({[-2,1,-1,2][i%4]} {x0+(i%4)*125+55} {500+(i//4)*150})"/></g>'
panel('design-retro-active-board',o)
# before: four steps
o=''
ics=[doc(-50,-70,1.1)+marker(70,10,1.0),screen(-90,-55,130,100)+person(80,-20,.9,SKIN[2]),person(-50,-20,.9,SKIN[0])+person(50,-20,.9,SKIN[3])+f'<path d="M-20 -40 Q0 -60 20 -40" {st(5,"#9aa7b5")}/>',spark(-100,-50,110,100,[.2,.5,.4,.8],G)+f'<g filter="url(#sh)"><rect x="25" y="-55" width="85" height="75" rx="5" fill="{Y}"/></g>']
for i,ic in enumerate(ics):
    x=60+(i%2)*580; y=60+(i//2)*370
    o+=icard(x,y,500,320,None,f'<g transform="translate({x+250} {y+170})">{ic}</g>')+f'<circle cx="{x+40}" cy="{y+40}" r="22" fill="{B}"/>'+''.join(f'<circle cx="{x+40-12+k*12}" cy="{y+40}" r="0" fill="#fff"/>' for k in range(i+1))
o+=arrow(570,220,630,220,R,10)+f'<path d="M890 390 V405 Q890 415 880 415 H320 Q310 415 310 425 V420" {st(10,R)}/>'+arrow(570,590,630,590,R,10)
panel('design-retro-active-before',o)
print('ok')