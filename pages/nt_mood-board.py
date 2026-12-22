import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; SW=("#7c4dff","#e8577a","#3bb3c3","#ffb547","#2f9e44")
def pic(x,y,w,h,c1,c2,kind=0):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c1}"/>'
    if kind==0: o+=f'<circle cx="{x+w*.3:.0f}" cy="{y+h*.35:.0f}" r="{min(w,h)*.14:.0f}" fill="#fff" opacity=".8"/><path d="M{x+8} {y+h-8} L{x+w*.4:.0f} {y+h*.5:.0f} L{x+w*.65:.0f} {y+h*.75:.0f} L{x+w*.8:.0f} {y+h*.6:.0f} L{x+w-8} {y+h-8}Z" fill="{c2}"/>'
    elif kind==1: o+=''.join(f'<rect x="{x+w*(.15+.25*k):.0f}" y="{y+h*(.6-.15*k):.0f}" width="{w*.18:.0f}" height="{h*(.25+.15*k):.0f}" rx="4" fill="{c2}"/>' for k in range(3))
    else: o+=f'<rect x="{x+w*.25:.0f}" y="{y+h*.12:.0f}" width="{w*.5:.0f}" height="{h*.76:.0f}" rx="10" fill="#fff"/><rect x="{x+w*.32:.0f}" y="{y+h*.25:.0f}" width="{w*.36:.0f}" height="{h*.3:.0f}" rx="4" fill="{c2}"/>'
    return o
def swatches(x,y,w,h): return ''.join(f'<rect x="{x+k*w/5:.0f}" y="{y}" width="{w/5-6:.0f}" height="{h}" rx="6" fill="{c}"/>' for k,c in enumerate(SW))
def dots(x,y,n,c=P): return ''.join(f'<circle cx="{x+k*26}" cy="{y}" r="11" fill="{c}"/>' for k in range(n))
def boardbody(x,y,s=1):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{720*s:.0f}" height="{440*s:.0f}" rx="{18*s:.0f}" fill="#fff"/></g>'
    o+=pic(x+30*s,y+30*s,240*s,170*s,"#c9b6ff","#7c4dff",0)+pic(x+290*s,y+30*s,190*s,250*s,"#2b3a7a","#7fd1ff",1)+pic(x+500*s,y+30*s,190*s,170*s,"#fde2ea","#e8577a",2)
    o+=pic(x+30*s,y+220*s,240*s,190*s,"#dff3d8","#2f9e44",2)+swatches(x+500*s,y+220*s,190*s,190*s)
    o+=f'<rect x="{x+290*s:.0f}" y="{y+300*s:.0f}" width="{190*s:.0f}" height="{110*s:.0f}" rx="6" fill="{Y}"/>'+''.join(f'<rect x="{x+305*s:.0f}" y="{y+(320+k*26)*s:.0f}" width="{(150-k*30)*s:.0f}" height="{10*s:.0f}" rx="5" fill="#fff"/>' for k in range(3))
    return o
# header: a mood board with pictures, colour swatches, a note and votes
o=boardbody(440,290,1.0)+dots(500,295,3)+dots(860,295,2)+dots(1060,490,1)
header('mood-board-illustration',safe(o,1.0,800,510))
o=boardbody(470,200,.95)
for k,(y,c) in enumerate(((170,"#ec6624"),(400,"#7c4dff"),(630,"#2f9e44"))):
    o+=person(110,y+90,.9,c)+f'<rect x="170" y="{y-10}" width="130" height="90" rx="8" fill="{D}"/>'+pic(180,y,110,70,("#c9b6ff","#2b3a7a","#dff3d8")[k],("#7c4dff","#7fd1ff","#2f9e44")[k],k)
    o+=arrow(315,y+35,455,(300,420,560)[k],"#9aa7b5",6)
panel('mood-board-example',o)
stage('mood-board-research', f'<rect x="80" y="50" width="170" height="120" rx="10" fill="{D}"/><rect x="92" y="62" width="146" height="96" rx="4" fill="#fff"/>'+pic(104,72,120,76,"#c9b6ff","#7c4dff",0)+mag(300,150,40,B)+ptimer(320,60,30,.4,"#ec6624"))
stage('mood-board-paste', boardbody(80,25,.33)+boardbody(160,120,.25))
stage('mood-board-watch', boardbody(60,40,.33)+f'<path d="M260 130 Q310 90 360 130 Q310 170 260 130Z" fill="#fff" stroke="{B}" stroke-width="6"/><circle cx="310" cy="130" r="14" fill="{B}"/>')
stage('mood-board-playback', group(130,170,B,.9)+speech(270,90,.9,"#fff",B)+bolt2(270,92,.35))
stage('mood-board-vote', pic(70,50,120,90,"#c9b6ff","#7c4dff",0)+pic(210,50,120,90,"#fde2ea","#e8577a",2)+dots(90,170,3)+dots(250,170,1))
print('ok')
