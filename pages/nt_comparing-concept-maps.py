# Comparing Concept Maps: the header, three people (account), each below their own small concept map on a card; the
# maps look alike but differ in places marked in orange: in one a concept is missing (a dashed orange arrow to an
# empty spot), in another there is an extra connection and an extra concept. The stages Draw alone (a person, a map
# and the five-minute timer, from the page), Reveal (the three maps side by side, turned up) and Discuss (two maps, the
# difference ringed in orange, two people talking, chat-bubble). No words in these. The two examples keep their words
# (allowed_text). All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

EDGE="#5b7290"
def cmap(cx,cy,s=1,kind='base'):
    """A small concept map: four concepts (blue on top, yellow left, pink right, green below) joined by arrows.
    kind 'missing': the pink concept is an empty dashed orange spot with a dashed orange arrow to it; 'extra': an
    orange connection from yellow to pink and the green concept orange."""
    N={'t':(0,-62),'l':(-56,0),'r':(56,0),'b':(0,62)}
    P={k:(cx+x*s,cy+y*s) for k,(x,y) in N.items()}
    def edge(a,b,c=EDGE,dash=None):
        (x1,y1),(x2,y2)=P[a],P[b]; d=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/d,(y2-y1)/d
        return f'<path d="M{x1+ux*24*s:.1f} {y1+uy*18*s:.1f} L{x2-ux*30*s:.1f} {y2-uy*24*s:.1f}" {st(4*s,c)} marker-end="url(#ah)"'+(f' stroke-dasharray="{6*s:.0f} {5*s:.0f}"' if dash else '')+'/>'
    o=edge('t','l')+(edge('t','r',R,True) if kind=='missing' else edge('t','r'))+edge('l','b')
    if kind!='missing': o+=edge('r','b')
    if kind=='extra': o+=edge('l','r',R)
    cols={'t':BL,'l':Y,'r':PK,'b':LG}
    for k,(x,y) in P.items():
        if kind=='missing' and k=='r': o+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{24*s:.1f}" ry="{17*s:.1f}" fill="#fff" stroke="{R}" stroke-width="{4*s:.1f}" stroke-dasharray="{6*s:.0f} {5*s:.0f}"/>'
        else: o+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{24*s:.1f}" ry="{17*s:.1f}" fill="{OR if (kind=="extra" and k=="b") else cols[k]}" stroke="{R if (kind=="extra" and k=="b") else B}" stroke-width="{3.5*s:.1f}"/>'
    return o
def mapcard(x,y,w,kind,s,a=0):
    g=card(x,y,w,w*.92,rx=w*.07)+cmap(x+w/2,y+w*.46,s,kind)
    return f'<g transform="rotate({a} {x+w/2} {y+w*.46})">{g}</g>' if a else g

# Header: three maps on cards, the people who drew them below.
o=''
for k,kind in enumerate(('base','missing','extra')):
    x=420+k*265; o+=mapcard(x,220,230,kind,1.36)+icon('account',x+115,680,210,(SKIN[0],B,SKIN[1])[k])
header('comparing-concept-maps-illustration',o)

# Draw alone: one person, one map, five minutes.
stage('comparing-concept-maps-draw',icon('account',96,168,150,SKIN[0])+mapcard(168,40,140,'base',.78)+timer(352,72,5,40))

# Reveal: the three maps turned up at the same time.
stage('comparing-concept-maps-reveal',mapcard(28,46,112,'base',.62,-6)+mapcard(144,32,112,'missing',.62)+mapcard(260,46,112,'extra',.62,6))

# Discuss: two maps, the difference ringed in orange, two people talking about it.
o=mapcard(40,24,140,'base',.74)+mapcard(220,24,140,'missing',.74)
o+=f'<circle cx="331" cy="88" r="30" fill="none" stroke="{R}" stroke-width="5"/>'
o+=icon('account',160,214,86,SKIN[0])+icon('account',240,214,86,B)
stage('comparing-concept-maps-discuss',o)

# The two examples, with their words.
def node(x,y,label,rx=58,ry=24,edge=B,fill="#fff",fs=12,bw=2):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{edge}" stroke-width="{bw}"/>'+allowed_lines(x,y,label,fs,B,True,lh=1.15)
def link(d,lx,ly,label,fs=10,anchor="middle"):
    return f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="1.6" marker-end="url(#ah)"/>'+allowed_lines(lx,ly,label,fs,EDGE,anchor=anchor)
LO="#fff3eb"
# the web shop, drawn by a developer and by marketing, and the differences
o=allowed_text(16,26,'Two maps of the same web shop',13,B,True,anchor="start")
for x,who in ((8,'Developer'),(552-400,'Marketing')): pass
o+=f'<rect x="8" y="40" width="138" height="232" rx="8" fill="#f1f4f8"/><rect x="152" y="40" width="138" height="232" rx="8" fill="#f1f4f8"/>'
o+=icon('account',20,57,14,SKIN[2])+allowed_text(30,61,'Developer',9,B,True,anchor="start")+icon('account',164,57,14,SKIN[2])+allowed_text(174,61,'Marketing',9,B,True,anchor="start")
o+=node(77,82,['Customer'],30,11,fs=7)+node(77,138,['Cart'],26,11,fs=7)+node(42,200,['Payment','service'],30,13,R,LO,fs=6.5)+node(112,200,['Orders','database'],30,13,fs=6.5)
o+=link('M77 93 V125',73,111,['fills'],6,"end")+link('M66 148 L48 186',52,166,['calls'],6,"end")+link('M72 200 H80',77,222,['writes to'],5.5)
o+=link('M118 187 C140 150 120 100 90 92',122,140,['sends','email to'],6,"start")
o+=node(222,80,['Campaign'],30,11,R,LO,fs=7)+node(186,128,['Discount','code'],28,13,R,LO,fs=6.5)+node(256,128,['Customer'],29,11,fs=7)+node(222,186,['Cart'],26,11,fs=7)
o+=link('M210 90 L196 113',198,101,['gives'],6,"end")+link('M234 90 L248 116',245,101,['reaches'],6,"start")
o+=link('M190 141 L212 174',194,160,['applies to'],6,"end")+link('M252 140 L232 175',246,160,['fills'],6,"start")
o+=f'<rect x="298" y="40" width="96" height="232" rx="8" fill="#fff" stroke="{R}" stroke-width="1.5"/>'+allowed_text(306,56,'Differences',8,P,True,anchor="start")
for k,s in enumerate(("The payment service is missing from Marketing's map.","Campaigns and discount codes are missing from the Developer's map.","Who emails the customer? Only the Developer's map has an answer.")):
    y=74+k*40; o+=f'<circle cx="309" cy="{y}" r="4.5" fill="{R}"/>'+allowed_text(309,y+2.2,str(k+1),6,'#fff',True)+allowed_lines(318,y+7,wrap(s,72,5.6),5.6,B,anchor="start")
panel('comparing-concept-maps-compare',f'<g transform="scale(3.75)">{o}</g>',1500,1040,white=False)
# the library
o=node(160,40,['Building/','Branch'],55,24,"#2b8fd6")+node(66,97,['Books/','Materials'],55,24,"#2b8fd6")+node(325,97,['Story Time'],55,24,"#2b8fd6")
o+=node(200,153,['Staff/','Librarians'],55,24,"#2b8fd6")+node(200,240,['Patrons'],55,24,"#2b8fd6")
o+=link('M108 40 L78 70',101,52,['filled with'],9.5,"end")+link('M268 85 L215 48',262,58,['program at'],9.5,"start")
o+=link('M148 153 C120 150 110 130 112 114',150,128,['purchase'],9.5,"end")+link('M150 165 C120 170 105 150 100 120',142,182,['help','patrons find'],9.5,"end")
o+=link('M185 178 C178 200 182 215 190 216',178,200,['assess','fines'],9.5,"end")+link('M208 216 C214 200 214 190 210 178',220,200,['ask','questions'],9.5,"start")
o+=link('M148 240 C80 238 52 180 60 121',102,202,['check out'],9.5,"end")+link('M240 222 L302 120',282,180,['take','kids to'],9.5,"start")
panel('comparing-concept-maps-library',f'<g transform="scale(3.45) translate(27 6)">{o}</g>',1500,940,white=False)
