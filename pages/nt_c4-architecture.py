# C4 Architecture: the header, four nested frames for the four levels (context, containers, components, code) with
# a magnifying glass zooming in, without words; and the stages Context, Containers, Components and Code, with the
# names of their boxes. The example diagrams on the page are not drawn here.
# Icons from Material Design Icons (the parts of these names): user, computer, server, smartphone-device, data-transfer-both, database-solid, user-circle, list,
# shield-check, bank, code-brackets and search.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

LINE="#5b7fa6"; FRAME="#e3f1fb"; GREY="#9aa7b5"
def box(cx,cy,w,h,c,name=None,ic="#fff",iw=None,stroke=None):
    """A rounded box w by h centred at cx cy in colour c, with an icon in it."""
    o=f'<g filter="url(#sh)"><rect x="{_n(cx-w/2)}" y="{_n(cy-h/2)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(min(w,h)*.16)}" fill="{c}"'+(f' stroke="{stroke}" stroke-width="4"' if stroke else '')+'/></g>'
    return o+(icon(name,cx,cy,iw or min(w,h)*.68,ic) if name else '')
def frame(x,y,w,h,c="none",s=1):
    """A dashed frame: the edge of a system or a container."""
    return f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(16*s)}" fill="{c}" stroke="{B}" stroke-width="{_n(4*s)}" stroke-dasharray="{_n(14*s)} {_n(9*s)}"/>'
def rel(x1,y1,x2,y2,w=4):
    """A relationship: a dashed line with an arrow head, stopping at the box it points to."""
    return curve(f'M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}',LINE,w).replace('<path ','<path stroke-dasharray="10 7" ',1)
def uml(cx,cy,w,h,s=1):
    """A class without words: a box with a band at the top and two compartments."""
    x,y=cx-w/2,cy-h/2
    o=f'<g filter="url(#sh)"><rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(6*s)}" fill="#fff" stroke="{B}" stroke-width="{_n(4*s)}"/></g>'
    o+=f'<path d="M{_n(x)} {_n(y+h*.42)} H{_n(x+w)} M{_n(x)} {_n(y+h*.7)} H{_n(x+w)}" stroke="{B}" stroke-width="{_n(3*s)}"/>'
    return o+f'<rect x="{_n(x+w*.2)}" y="{_n(y+h*.16)}" width="{_n(w*.6)}" height="{_n(h*.12)}" rx="{_n(h*.06)}" fill="{B}"/>'

# Header: four nested frames, and a magnifying glass on the innermost.
o=card(430,180,730,640)+icon('user',520,290,120,B)
o+=frame(590,230,545,565,FRAME)+icon('database-solid',665,690,96,G)
o+=frame(730,265,385,505,"#fff")
o+=box(815,345,120,84,BL,'shield-check',B)+box(1015,345,120,84,BL,'list',B)
o+=frame(755,430,335,320,"#f1ecfa")+icon('code-brackets',785,465,44,P)
o+=uml(922,500,130,84)+uml(830,670,120,80)+uml(1015,670,120,80)
o+=rel(895,544,850,624)+rel(950,544,995,624)
o+=f'<circle cx="1052" cy="690" r="62" fill="#ffffff66"/>'+icon('search',1070,710,210,B)
header('c4-architecture-illustration',o)

# The four levels keep their words, as asked (2026-12-25): the names of the boxes and classes, with the icons.
def L(x,y,s,fs=17,c=B): return allowed_text(x,y,s,fs,c,True)
def named(cx,cy,w,h,c,name,label,ic=B,fs=17,stroke=None):
    """A box with an icon at the top and its name under it."""
    return box(cx,cy,w,h,c,stroke=stroke)+icon(name,cx,cy-h*.17,h*.42,ic)+L(cx,cy+h*.33,label,fs,ic)
def named_row(cx,cy,w,h,name,label):
    """A white box with an outline, an icon on the left and its name on the right."""
    return box(cx,cy,w,h,"#fff",stroke=B)+icon(name,cx-w*.34,cy,h*.56,B)+allowed_text(cx-w*.18,cy+6,label,16,B,True,"start")
def uml_named(cx,cy,w,h,label,fs=18):
    """A class: a box with its name at the top and two compartments."""
    x,y=cx-w/2,cy-h/2
    o=f'<g filter="url(#sh)"><rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="6" fill="#fff" stroke="{B}" stroke-width="4"/></g>'
    o+=f'<path d="M{_n(x)} {_n(y+h*.42)} H{_n(x+w)} M{_n(x)} {_n(y+h*.7)} H{_n(x+w)}" stroke="{B}" stroke-width="3"/>'
    return o+L(cx,y+h*.31,label,fs)

# 1 · Context: a person uses the system, which uses another system.
o=icon('user',62,130,110,B)+named(200,130,124,112,B,'computer','System','#fff',20)+named(338,130,96,96,GREY,'server','Other','#fff',17)
o+=rel(108,130,135,130,5)+rel(264,130,287,130,5)
stage('c4-architecture-context',o.replace('href="parts/server.svg#server" ','href="parts/server.svg#server" fill="#9aa7b5" ',1))
# 2 · Containers: a web app and a mobile app call the API, which uses the database.
o=frame(30,24,340,212,"none",.9)+named(110,80,110,80,BL,'computer','Web app')+named(110,182,110,80,BL,'smartphone-device','Mobile')
o+=named(290,80,110,80,BL,'data-transfer-both','API')+icon('database-solid',290,186,84,G)
o+=rel(167,80,232,80)+rel(167,168,236,112)+rel(290,122,290,142)
stage('c4-architecture-containers',o)
# 3 · Components: inside the API application, sign in and accounts use security and the mainframe facade.
o=frame(22,16,356,232,"none",.9)+L(44,48,'API application',19).replace('text-anchor="middle"','text-anchor="start"')
o+=named_row(112,104,164,60,'user-circle','Sign in')+named_row(288,104,164,60,'list','Accounts')
o+=named_row(112,196,164,60,'shield-check','Security')+named_row(288,196,164,60,'bank','Mainframe')
o+=rel(112,136,112,163)+rel(288,136,288,163)
stage('c4-architecture-components',o)
# 4 · Code: a class that uses two others.
o=icon('code-brackets',52,52,48,P)+uml_named(200,62,150,78,'Facade')+uml_named(100,192,140,74,'Request')+uml_named(300,192,140,74,'Response')
o+=rel(168,103,122,153)+rel(232,103,278,153)
stage('c4-architecture-code',o)
