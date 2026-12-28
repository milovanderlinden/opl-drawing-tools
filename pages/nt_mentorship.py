import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; MP="#7c4dff"; MG="#2f9e44"; HT="#e8577a"
def sn(x,y,c,s=1,r=0): return sticky(x,y,c,r,0,48*s,48*s,shadow=False,border="#00000022")
def heart(x,y,s=1,c=HT): return f'<path d="M{x} {y+28*s:.0f} C{x-50*s:.0f} {y-6*s:.0f} {x-30*s:.0f} {y-42*s:.0f} {x} {y-18*s:.0f} C{x+30*s:.0f} {y-42*s:.0f} {x+50*s:.0f} {y-6*s:.0f} {x} {y+28*s:.0f}Z" fill="{c}"/>'
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y-8*s:.0f}" r="{24*s:.0f}" fill="{Y}" stroke="#d9a400" stroke-width="{4*s:.0f}"/><rect x="{x-11*s:.0f}" y="{y+14*s:.0f}" width="{22*s:.0f}" height="{14*s:.0f}" rx="{3*s:.0f}" fill="#9aa7b5"/>'
def book(x,y,s=1,c=B): return f'<path d="M{x} {y-22*s:.0f} Q{x-20*s:.0f} {y-32*s:.0f} {x-40*s:.0f} {y-24*s:.0f} V{y+26*s:.0f} Q{x-20*s:.0f} {y+18*s:.0f} {x} {y+28*s:.0f} Q{x+20*s:.0f} {y+18*s:.0f} {x+40*s:.0f} {y+26*s:.0f} V{y-24*s:.0f} Q{x+20*s:.0f} {y-32*s:.0f} {x} {y-22*s:.0f}Z M{x} {y-22*s:.0f} V{y+28*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/>'
def steps(x,y,n,w,h,c): return ''.join(f'<rect x="{x+i*w}" y="{y-(i+1)*h}" width="{w}" height="{(i+1)*h}" rx="6" fill="{c}" opacity="{.45+i*.18:.2f}"/>' for i in range(n))
# header: a mentor at a board of notes, a mentee climbing steps of growth
o=f'<g filter="url(#sh)"><rect x="640" y="330" width="300" height="220" rx="16" fill="#fff"/></g>'
for i,(c,r) in enumerate(((Y,-6),(PK,4),(LG,-3),("#9ec5ff",6),(Y,2),(PK,-5))): o+=sn(700+(i%3)*90,390+(i//3)*100,c,1.3,r)
o+=person(560,560,1.4,MP)
o+=steps(960,620,3,65,45,"#9ec5ff")+person(1123,440,1.0,MG)
o+=arrow(960,460,1050,410,G,8)
header('mentorship-illustration',safe(o,1.0,845,470))
# panel: mentor and mentee context cards side by side, feeding one agreement
def ctx(x,c):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="80" width="340" height="560" rx="22" fill="#fff"/></g><rect x="{x}" y="80" width="340" height="26" rx="12" fill="{c}"/>'
    o+=person(x+170,240,.8,c)
    for j in range(6): o+=f'<circle cx="{x+50+(j%3)*100}" cy="{320+(j//3)*44}" r="12" fill="{c}" opacity=".7"/><rect x="{x+68+(j%3)*100}" y="{314+(j//3)*44}" width="44" height="12" rx="6" fill="#c7d3df"/>'
    for j in range(3): o+=sn(x+90+j*80,440,(Y,LG,PK)[j],1.1,(-5,3,6)[j])
    o+=f'<rect x="{x+40}" y="510" width="260" height="100" rx="12" fill="none" stroke="{P}" stroke-width="6" stroke-dasharray="16 10"/>'+sn(x+120,560,"#c7d3df",.9)+sn(x+220,560,"#c7d3df",.9)
    return o
o=ctx(60,MP)+ctx(800,MG)
o+=f'<g filter="url(#sh)"><rect x="470" y="250" width="260" height="380" rx="18" fill="{Y}"/></g>'
for k,(xx,yy,ww,hh,c) in enumerate(((490,270,220,110,"#fff"),(490,395,105,100,"#fff"),(605,395,105,100,"#7c4dff"),(490,510,220,100,"#1f6fd1"))): o+=f'<rect x="{xx}" y="{yy}" width="{ww}" height="{hh}" rx="8" fill="{c}"/>'
o+=arrow(410,440,465,440,D,7)+arrow(795,440,740,440,D,7)
panel('mentorship-context',o)
# panel: timeline with three lanes from start to finish
o=f'<path d="M170 700 H1080" {st(10,D)}/>'+flag(170,660,.7,G)+flag(1080,660,.7,P)
for k,(icon,c) in enumerate(((heart(110,150,.7),PK),(bulb(110,330,1.1),Y),(book(110,510,.9),"#9ec5ff"))):
    y=150+k*180
    o+=f'<rect x="170" y="{y-65}" width="930" height="130" rx="16" fill="#eef2f6"/>'+icon
    for j,x in enumerate((260,430,560,760,900,1010)[:5-(k%2)]): o+=sn(x+(k*30),y,c,1.3,(-4,5,-2,3,-6)[j])
panel('mentorship-timeline',o)
# panel: session card, a workspace and actions
o=f'<g filter="url(#sh)"><rect x="100" y="90" width="1000" height="620" rx="22" fill="#fff"/></g>'
o+=f'<rect x="140" y="130" width="600" height="540" rx="14" fill="#eef2f6"/>'
o+=f'<circle cx="300" cy="300" r="80" fill="none" stroke="{B}" stroke-width="6"/><path d="M380 300 L520 230 M380 300 L540 400" {st(6,B)}/>'+sn(560,220,Y,1.2)+sn(580,410,LG,1.2)+sn(300,520,PK,1.3)+arrow(360,520,520,520,D,6)
for j in range(4):
    y=180+j*120
    o+=f'<rect x="790" y="{y-26}" width="52" height="52" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/><rect x="865" y="{y-8}" width="{190-j*25}" height="16" rx="8" fill="#c7d3df"/>'
    if j<2: o+=check(816,y,1.1,G,7)
panel('mentorship-session',o)
# stages for the three domains
fitstage('mentorship-alignment', person(110,200,1.0,MP)+person(290,200,1.0,MG)+f'<rect x="165" y="60" width="70" height="90" rx="8" fill="{Y}"/><path d="M180 90 H220 M180 110 H220 M180 130 H210" {st(5,"#fff")}/>')
stage('mentorship-sessions', ''.join(f'<rect x="{70+i*95}" y="70" width="70" height="80" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/><rect x="{70+i*95}" y="70" width="70" height="20" rx="8" fill="{B}"/>'+(check(105+i*95,125,.9,G,6) if i<2 else '') for i in range(3))+arrow(80,200,330,200,G,7))
stage('mentorship-reflection', carrow(160,130,72,-60,210)+flag(300,135,.9,P)+heart(160,135,.6))
print('ok')

# The mentorship agreement canvas of the Remote Agility Framework (CC BY-SA 4.0), redrawn in vector with its words
# and example notes (allowed_text, text_sticky), without the framework's logo; the dark notes in our dark blue
# (2026-12-28). Drawn at the original's 1600 wide, scaled to 1200.
MR,MB2,MV="#d81b60","#2a8fd0","#8e44ad"
def mpara(x,y,s,width,fs,col=B,bold=False,lh=1.4):
    return ''.join(allowed_text(x,y+i*fs*lh,l,fs,col,bold,"start") for i,l in enumerate(wrap(s,width,fs,bold)))
def msec(x0,y0,x1,y1,n,title,text):
    return (f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#fff" stroke="{B}" stroke-width="8"/>'
            +allowed_text(x0+32,y0+118,n,100,MR,True,"start")+allowed_text(x0+132,y0+104,title,64,B,True,"start")+mpara(x0+36,y0+172,text,x1-x0-80,28))
def mcol(x0,y0,x1,y1,c,q):
    return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{c}"/>'+mpara(x0+18,y0+40,q,x1-x0-36,21,"#fff",True,1.3)
def mn(cx,cy,dark,s,w,fs=None,r=0): return text_sticky(cx,cy,B if dark else Y,s,w,fs,r,"#fff" if dark else B)
o=f'<rect width="1600" height="2917" fill="{Y}"/>'+allowed_text(90,140,"mentorship agreement",104,B,True,"start")
o+=msec(88,216,1522,1010,"1","our boundaries","Create a shared view between the mentor and mentee of what is out of bounds for this mentorship. Seek to clarify and discuss any unclear items.")
o+=mn(330,690,False,"information about person lives",300,40,-2)+mn(830,660,True,"details about other work protected by confidentiality",300,32,2)
o+=msec(88,1090,766,1884,"2","outcomes","Set the shared goals of the mentorship. The goals should represent the needs of the mentee and the mentor.")
o+=mn(400,1580,True,"Get an interview for the job the mentee wants",300,34,-1)
o+=msec(844,1090,1522,1884,"3","cadence","Capture logistical details such as the overall duration, how often you will meet and how to engage asynchronously.")
o+=mcol(886,1384,1080,1840,MV,"When will the mentorship end?")+mcol(1092,1384,1284,1840,MB2,"How often will we meet?")+mcol(1296,1384,1484,1840,MR,"What tools will we use to stay in touch?")
o+=mn(983,1615,True,"on this date xx/xx/xx",160,26)+mn(1176,1570,True,"every two weeks",112,18,-3)+mn(1224,1680,False,"on a thursday",112,18,3)
o+=mn(1160,1785,False,"for an hour at 3pm",112,18,-2)+mn(1390,1610,False,"Email",112,22,2)+mn(1390,1745,True,"video calls",112,22,-2)
o+=msec(88,1972,1522,2760,"4","agreed behaviours","Describe the behaviors that are expected for this to be a productive and helpful mentorship. Consider the behaviors that will best serve the outcomes.")
o+=mcol(128,2250,568,2690,MV,"How will we communicate when things get difficult?")+mcol(592,2250,1030,2690,MB2,"What can we count on each other for?")+mcol(1056,2250,1496,2690,MR,"What do we need to keep confidential?")
o+=mn(260,2420,True,"take a breather before responding",160,22,-3)+mn(460,2400,False,"with respect, avoiding disparaging language",160,19,3)+mn(390,2590,False,"focus on the problem not the person",160,20,-1)
o+=mn(740,2440,True,"providing space for each other to speak",160,20,-2)+mn(910,2580,False,"listening attentively",160,24,2)
o+=mn(1190,2420,False,"anything discussed in the mentorship session",160,19,-2)+mn(1340,2570,True,"unless we feel unsafe because of something said in session",160,18,3)
o+=allowed_text(88,2830,"This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License",24,B,True,"start")
o+=allowed_text(88,2872,"Produced by © Remote Agility Framework Pty Ltd.",22,B,True,"start")
panel('mentorship-kick-off-open-pattern-mentorship-agreement',f'<g transform="scale(.75)">{o}</g>',1200,2188)
