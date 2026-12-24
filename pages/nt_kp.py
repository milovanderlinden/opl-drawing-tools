import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; BOARD="#33414f"; LINE="#6d7f92"
def postit(x,y,c,w=70,h=50): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def barrier(x,y,s=1):
    o=f'<rect x="{x-6*s}" y="{y}" width="{12*s}" height="{70*s}" fill="{D}"/><rect x="{x+94*s}" y="{y}" width="{12*s}" height="{70*s}" fill="{D}"/>'
    o+=f'<rect x="{x-14*s}" y="{y+8*s}" width="{128*s}" height="{26*s}" rx="{4*s}" fill="{Y}"/>'
    for i in range(4): o+=f'<path d="M{x+(i*32)*s-4*s} {y+34*s} l{20*s} {-26*s} h{14*s} l{-20*s} {26*s}z" fill="{D}"/>'
    return o
# header: dark board, columns, cards flowing right, WIP barrier, done tick
o=f'<rect x="430" y="210" width="740" height="580" rx="18" fill="{BOARD}"/>'
xs=[430,578,726,874,1022,1170]
for x in xs[1:-1]: o+=f'<path d="M{x} 230 V770" {st(4,LINE)}/>'
o+=f'<path d="M450 300 H1150" {st(4,LINE)}/>'
o+=barrier(612,225,.75)+barrier(760,225,.75)
cols=[[Y,PK,BL,Y],[OR,BL],[G,Y],[PK],[LG,G,Y]]
for i,cs in enumerate(cols):
    for j,c in enumerate(cs): o+=postit(xs[i]+34,330+j*90,c,80,62)
o+=ok(1096,720,26)
o+=arrow(520,750,1050,750,"#ffffff",8)
header('kanban-picture-illustration',safe(o,1.0,800,500))
# stages: the emojis of the Kanban Picture, from Noto Emoji (Apache 2.0, github.com/googlefonts/noto-emoji),
# fetched at a fixed commit into the scratch folder; arrows drawn here
import re,urllib.request
NOTO='https://raw.githubusercontent.com/googlefonts/noto-emoji/3f09871afd5de7289104b2feb6192f5c196af32a/2D/svg/emoji_u{}.svg'
_n=[0]
def emo(code,x,y,size,flip=False):   # flip mirrors it, so it faces the other way as in the Kanban Picture
    f=S+'noto/emoji_u'+code+'.svg'; os.makedirs(S+'noto',exist_ok=True)
    if not os.path.exists(f): urllib.request.urlretrieve(NOTO.format(code),f)
    t=open(f).read(); t=re.sub(r'<\?xml.*?\?>|<!--.*?-->','',t,flags=re.S)
    vb=re.search(r'viewBox="([^"]+)"',t).group(1)
    body=t[t.index('>',t.index('<svg'))+1:t.rindex('</svg>')]
    body=body.replace('xlink:href=','href=')   # SVG 2 href, so no xlink namespace is needed
    body=re.sub(r'<(\w+):(\w+)\b[^>]*/>|<(\w+):(\w+)\b[^>]*>.*?</\3:\4>','',body,flags=re.S)   # drop editor elements such as i:pgf
    body=re.sub(r'\s(?!xml:)[A-Za-z]+:[\w.-]+="[^"]*"','',body)   # drop editor attributes such as i:extraneous
    _n[0]+=1; px=f'e{_n[0]}_'
    body=re.sub(r'id="([^"]+)"',lambda m:f'id="{px}{m.group(1)}"',body)
    body=re.sub(r'url\(#([^)]+)\)',lambda m:f'url(#{px}{m.group(1)})',body)
    body=re.sub(r'href="#([^"]+)"',lambda m:f'href="#{px}{m.group(1)}"',body)
    o=f'<svg x="{x-size/2:.0f}" y="{y-size/2:.0f}" width="{size}" height="{size}" viewBox="{vb}">{body}</svg>'
    return f'<g transform="translate({2*x} 0) scale(-1 1)">{o}</g>' if flip else o
def curve(x0,x1,y,h,c=D,w=9):   # an arched arrow from x0 to x1
    a=f'<path d="M{x0} {y} Q{(x0+x1)/2} {y-h} {x1} {y}" {st(w,c)}/>'
    return a+f'<path d="M{x1-22} {y-14} L{x1} {y} L{x1+6} {y-24}" {st(w,c)}/>'
st_=lambda n,b: fitstage('kanban-picture-'+n,b)
st_('functional-item', emo('1f400',140,80,110,True)+emo('1f415',260,80,110,True)+emo('1f418',140,190,110,True)+emo('1f42b',260,190,110,True))
st_('replenishment', curve(110,290,180,170)+postit(80,190,Y,60,45)+postit(260,190,PK,60,45))
st_('commitment', emo('1f470',140,130,150)+emo('1f48d',270,130,130))
st_('class-of-service', emo('1f406',200,90,140,True)+emo('1f525',130,190,90)+emo('1f525',200,190,90)+emo('1f525',270,190,90))
st_('kanban-meeting', emo('1f3a4',290,120,130)+arrow(220,130,80,130,D,10))
st_('wip-limit', emo('1f6a7',200,120,150)+postit(130,200,Y,60,45)+postit(210,200,PK,60,45))
st_('one-way', arrow(60,130,340,130,D,14))
st_('lead-time', emo('23f0',80,130,110)+arrow(150,130,250,130,D,10)+emo('23f0',320,130,110))
st_('throughput', emo('1f4e6',200,130,170))
st_('demo', emo('1f4fa',200,130,170))
st_('retrospective', emo('1f504',200,130,170))
st_('explicit-policies', emo('1f4c4',200,130,170))
# metrics panel: cumulative flow + lead time clock
o=''
base=640; X0=140; X1=760
bands=[(G,[60,90,130,170,210,250,290]),(B,[100,140,180,220,260,300,340]),(Y,[150,190,240,280,320,370,410])]
n=7
prev=[0]*n
for c,v in bands:
    top=' '.join(f'{X0+i*(X1-X0)/(n-1):.0f},{base-v[i]}' for i in range(n))
    bot=' '.join(f'{X0+i*(X1-X0)/(n-1):.0f},{base-prev[i]}' for i in reversed(range(n)))
    o+=f'<polygon points="{top} {bot}" fill="{c}" opacity=".9"/>'; prev=v
o+=f'<path d="M{X0} 180 V{base} H{X1+20}" {st(8,D)}/>'
o+=f'<path d="M{X0+180} {base-245} H{X0+380}" {st(6,"#fff")}/><circle cx="{X0+180}" cy="{base-245}" r="9" fill="#fff"/><circle cx="{X0+380}" cy="{base-245}" r="9" fill="#fff"/>'
o+=ptimer(960,300,110,.3,"#ec6624")
o+=pkg(880,500,150,"#c98a4b")
panel('kanban-picture-metrics',o)
print('ok')
