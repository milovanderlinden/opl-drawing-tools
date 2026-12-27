# Kanban Picture: the header, a board with five columns of our sticky notes, WIP limits and the one-way arrow, on our
# board; the stages with the emojis of the Kanban Picture (Noto Emoji) and our arrows; the metrics panel, a cumulative
# flow diagram with lead time (calendar-clock) and throughput (package). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(10)
LINE="#c7d3df"; OR2="#ec6624"
def postit(x,y,c,w=70,h=50,lines=None):
    """Our sticky note w by h with its top left at x y, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(x+w/2,y+h/2,c,rnd.uniform(-3,3),lines or rnd.choice((2,3,4)),w,h)
# header, on our board: five columns of sticky notes, WIP limits (boom gates) above the middle columns, the one-way
# arrow along the bottom ending in a green tick
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
xs=[240+224*k for k in range(6)]
for x in xs[1:-1]: o+=f'<path d="M{x} 225 V775" {st(5,LINE)}/>'
o+=f'<path d="M265 300 H1335" {st(5,LINE)}/>'
o+=icon('boom-gate',xs[1]+112,258,110,B)+icon('boom-gate',xs[2]+112,258,110,B)
cols=[[Y,PK,BL,Y],[OR,BL],[G,Y],[PK],[LG,G,Y]]
for i,cs in enumerate(cols):
    for j,c in enumerate(cs): o+=postit(xs[i]+42,318+j*105,c,140,92)
o+=arrow(290,762,1270,762,R,ARROW_HD)+ok(1318,762,26)
header('kanban-picture-illustration',o)
# stages: the emojis of the Kanban Picture, from Noto Emoji (Apache 2.0, github.com/googlefonts/noto-emoji),
# fetched at a fixed commit into the scratch folder; arrows drawn here
import re,urllib.request
NOTO='https://raw.githubusercontent.com/googlefonts/noto-emoji/3f09871afd5de7289104b2feb6192f5c196af32a/2D/svg/emoji_u{}.svg'
_en=[0]
def emo(code,x,y,size,flip=False):   # flip mirrors it, so it faces the other way as in the Kanban Picture
    f=S+'noto/emoji_u'+code+'.svg'; os.makedirs(S+'noto',exist_ok=True)
    if not os.path.exists(f): urllib.request.urlretrieve(NOTO.format(code),f)
    t=open(f).read(); t=re.sub(r'<\?xml.*?\?>|<!--.*?-->','',t,flags=re.S)
    vb=re.search(r'viewBox="([^"]+)"',t).group(1)
    body=t[t.index('>',t.index('<svg'))+1:t.rindex('</svg>')]
    body=body.replace('xlink:href=','href=')   # SVG 2 href, so no xlink namespace is needed
    body=re.sub(r'<(\w+):(\w+)\b[^>]*/>|<(\w+):(\w+)\b[^>]*>.*?</\3:\4>','',body,flags=re.S)   # drop editor elements such as i:pgf
    body=re.sub(r'\s(?!xml:)[A-Za-z]+:[\w.-]+="[^"]*"','',body)   # drop editor attributes such as i:extraneous
    _en[0]+=1; px=f'e{_en[0]}_'
    body=re.sub(r'id="([^"]+)"',lambda m:f'id="{px}{m.group(1)}"',body)
    body=re.sub(r'url\(#([^)]+)\)',lambda m:f'url(#{px}{m.group(1)})',body)
    body=re.sub(r'href="#([^"]+)"',lambda m:f'href="#{px}{m.group(1)}"',body)
    o=f'<svg x="{x-size/2:.0f}" y="{y-size/2:.0f}" width="{size}" height="{size}" viewBox="{vb}">{body}</svg>'
    return f'<g transform="translate({2*x} 0) scale(-1 1)">{o}</g>' if flip else o
def arch(x0,x1,y,h,c=R,w=ARROW_ST):   # an arched arrow from x0 to x1, our arrow with the head marker
    return curve(f'M{x0} {y} Q{(x0+x1)/2} {y-h} {x1} {y}',c,w)
st_=lambda n,b: fitstage('kanban-picture-'+n,b)
st_('functional-item', emo('1f400',140,80,110,True)+emo('1f415',260,80,110,True)+emo('1f418',140,190,110,True)+emo('1f42b',260,190,110,True))
st_('replenishment', arch(110,290,175,170)+postit(70,185,Y,80,62,2)+postit(250,185,PK,80,62,2))
st_('commitment', emo('1f470',140,130,150)+emo('1f48d',270,130,130))
st_('class-of-service', emo('1f406',200,90,140,True)+emo('1f525',130,190,90)+emo('1f525',200,190,90)+emo('1f525',270,190,90))
st_('kanban-meeting', emo('1f3a4',290,120,130)+arrow(220,130,80,130,R,ARROW_ST))
st_('wip-limit', emo('1f6a7',200,120,150)+postit(120,195,Y,72,56,2)+postit(208,195,PK,72,56,2))
st_('one-way', arrow(60,130,340,130,R,ARROW_ST*2))
st_('lead-time', emo('23f0',80,130,110)+arrow(150,130,250,130,R,ARROW_ST)+emo('23f0',320,130,110))
st_('throughput', emo('1f4e6',200,130,170))
st_('demo', emo('1f4fa',200,130,170))
st_('retrospective', emo('1f504',200,130,170))
st_('explicit-policies', emo('1f4c4',200,130,170))
# metrics panel: a cumulative flow diagram, done (green) at the bottom, in progress (blue) and demand (yellow) on top,
# smooth bands with white edges on a light grid; the average lead time across the in-progress band as an orange-red line
# with end dots; lead time (calendar-clock) and throughput (package) beside it
o=''
base=640; X0=150; X1=770; n=7
xs_=[X0+i*(X1-X0)/(n-1) for i in range(n)]
for k in range(1,5): o+=f'<path d="M{X0} {base-k*100} H{X1}" {st(3,"#e3e9f0")}/>'
for x in xs_[1:]: o+=f'<path d="M{_n(x)} {base-430} V{base}" {st(3,"#e3e9f0")}/>'
def smooth(pts):   # a smooth path through the points (Catmull-Rom as cubic Béziers)
    d=f'M{_n(pts[0][0])} {_n(pts[0][1])}'
    for i in range(len(pts)-1):
        p0=pts[max(i-1,0)]; p1=pts[i]; p2=pts[i+1]; p3=pts[min(i+2,len(pts)-1)]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f' C{_n(c1[0])} {_n(c1[1])} {_n(c2[0])} {_n(c2[1])} {_n(p2[0])} {_n(p2[1])}'
    return d
bands=[(Y,[150,195,240,285,325,370,410]),(BL,[100,140,185,225,265,305,345]),(G,[40,75,120,160,200,240,280])]
for c,v in bands:   # drawn from the top band down, each filled to the base
    top=[(xs_[i],base-v[i]) for i in range(n)]
    o+=f'<path d="{smooth(top)} L{X1} {base} L{X0} {base}Z" fill="{c}" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>'
o+=arrow(X0,base,X0,170,"#8aa0b8",8)+arrow(X0,base,X1+60,base,"#8aa0b8",8)
# the average lead time: across the in-progress band, from where an item enters (blue top) to where it is done (green top)
ly=base-200; lx0=X0+(X1-X0)*(1/6)*((200-140)/(185-140)+1)-0; lx1=X0+(X1-X0)*(1/6)*5
o+=f'<path d="M{_n(lx0)} {ly} H{_n(lx1)}" {st(16,"#fff")}/><path d="M{_n(lx0)} {ly} H{_n(lx1)}" {st(9,R)}/>'
o+=''.join(f'<circle cx="{_n(x)}" cy="{ly}" r="15" fill="{R}" stroke="#fff" stroke-width="4"/>' for x in (lx0,lx1))
o+=icon('calendar-clock',990,300,200,OR2)   # lead time, in calendar days
o+=icon('package-variant-closed',990,530,180,OR2)   # throughput
panel('kanban-picture-metrics',o)
