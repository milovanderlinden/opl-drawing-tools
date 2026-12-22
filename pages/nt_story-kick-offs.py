import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def scard(x,y,w,h,c=Y,checks=3):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="{h*.16:.0f}" rx="8" fill="{c}"/><rect x="{x}" y="{y+h*.08:.0f}" width="{w}" height="{h*.08:.0f}" fill="{c}"/>'
    o+=f'<rect x="{x+w*.1:.0f}" y="{y+h*.26:.0f}" width="{w*.7:.0f}" height="{h*.06:.0f}" rx="4" fill="#9aa7b5"/><rect x="{x+w*.1:.0f}" y="{y+h*.36:.0f}" width="{w*.5:.0f}" height="{h*.06:.0f}" rx="4" fill="#9aa7b5"/>'
    for k in range(checks):
        yy=y+h*(.56+k*.13)
        o+=check(x+w*.16,yy,w/260,G,max(3,w/45))+f'<rect x="{x+w*.28:.0f}" y="{yy-h*.025:.0f}" width="{w*[.5,.4,.45][k]:.0f}" height="{h*.05:.0f}" rx="4" fill="#c7d3df"/>'
    return o
# header
o=f'<rect x="560" y="190" width="480" height="300" rx="14" fill="#fff" stroke="#c7d3df" stroke-width="6" filter="url(#sh)"/>'
o+=scard(600,220,180,240,Y)+f'<path d="M820 300 h60 v60 h-60z M900 300 l50 30 l-50 30z" fill="none" stroke="{B}" stroke-width="5" stroke-linejoin="round"/><path d="M820 420 C860 390 900 450 960 410" {st(5,R)}/>'
o+=person(470,520,1.6,SKIN[2])+f'<path d="M500 560 L590 450" {st(14,SKIN[2])}/>'
o+=person(700,640,1.4,SKIN[0])+person(840,640,1.4,SKIN[3])+laptop(710,720,B)
o+=person(1060,600,1.4,SKIN[1])+mag(1115,560,34,B)
header('story-kick-offs-illustration',safe(o,1.0,800,520))
# stages
s1=scard(140,30,120,190,Y)
s2=person(110,90,.9,SKIN[2])+person(200,110,.9,SKIN[0])+person(260,110,.9,SKIN[3])+person(320,90,.9,SKIN[1])
s3=ptimer(200,130,80,.25)
s4=f'<rect x="60" y="40" width="280" height="180" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="5"/><path d="M100 90 h60 v50 h-60z M200 115 h60" {st(5,B)}/><path d="M250 105 l14 10 l-14 10" {st(5,B)}/><path d="M270 90 h40 v50 h-40z" fill="none" stroke="{B}" stroke-width="5"/><path d="M100 180 C150 160 200 200 290 170" {st(5,R)}/>'
s5=scard(80,40,120,180,Y)+speech(270,90,1.0,"#fff",B)+qmark(270,80,.45,R)
s6=scard(150,40,110,170,"#c7d3df",2)+f'<circle cx="300" cy="80" r="40" fill="{BL}"/><rect x="284" y="62" width="10" height="36" rx="3" fill="#fff"/><rect x="306" y="62" width="10" height="36" rx="3" fill="#fff"/>'
for n,b in (('ready',s1),('people',s2),('timing',s3),('explain',s4),('questions',s5),('roadblocks',s6)): stage('story-kick-offs-'+n,b)
# panel: time lag
o=''
o+=f'<rect x="80" y="250" width="260" height="160" rx="12" fill="#c9a27a"/>'+''.join(scard(100+k*80,270,70,100,[Y,PK,LG][k],1) for k in range(3))+group(210,450,SKIN[1],1.2)
o+=f'<path d="M370 330 H820" stroke="{B}" stroke-width="8" stroke-dasharray="6 22" stroke-linecap="round"/>'
for k,x in enumerate((450,560,670)):
    o+=f'<g opacity="{.8-k*.25:.2f}">'+scard(x,200,70,100,Y,1)+'</g>'
o+=ptimer(560,420,46,.8)
o+=f'<rect x="840" y="180" width="300" height="230" rx="12" fill="#fff" stroke="#c7d3df" stroke-width="6"/>'+scard(880,200,110,170,Y)+f'<path d="M1010 260 h80 M1010 300 h60 M1010 340 h70" {st(6,"#9aa7b5")}/>'
o+=person(880,520,1.0,SKIN[2])+person(990,540,1.0,SKIN[0])+person(1080,540,1.0,SKIN[3])
panel('story-kick-offs-time-lag',o)
print('ok')
