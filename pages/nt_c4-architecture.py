# C4 Architecture: the header, four nested frames for the four levels (context, containers, components, code) with
# a magnifying glass zooming in, without words; and the stages Context, Containers, Components and Code, with the
# names of their boxes. The example diagrams on the page are not drawn here.
# Icons from Material Design Icons (the icons of these names): user, computer, server, smartphone-device, data-transfer-both, database-solid, user-circle, list,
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
stage('c4-architecture-context',o.replace('href="icons/server.svg#server" ','href="icons/server.svg#server" fill="#9aa7b5" ',1))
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

# The container diagram of the Internet Banking System, with its words (allowed_text), all in vector (2026-12-28): the
# customer (account), the containers in the dashed boundary of the system, the database, the two other systems and the
# dashed relations between them, each with its label.
LN="#5b7290"; GR="#e3e9f0"
def ctr(x,y,w,h,title,kind,desc,c=BL):
    """A container or system: its title, its kind in brackets and its description, wrapped and centred in the box."""
    o=card(x,y,w,h,c,rx=12).replace('<rect ',f'<rect stroke="{B}" stroke-width="3" ',1)
    parts=[(wrap(title,w-24,19,True),19,True,5),(wrap(kind,w-24,12),12,False,9),(wrap(desc,w-24,14),14,False,0)]
    tot=sum(len(l)*fs*1.25+gap for l,fs,_,gap in parts); yy=y+(h-tot)/2
    for l,fs,bold,gap in parts:
        bh=len(l)*fs*1.25; o+=allowed_lines(x+w/2,yy+bh/2,l,fs,B,bold); yy+=bh+gap
    return o
def rel(d,lx,ly,label):
    return f'<path d="{d}" fill="none" stroke="{LN}" stroke-width="2.6" stroke-dasharray="9 6" marker-end="url(#ah)"/>'+allowed_lines(lx,ly,label,14,LN)
o='<rect width="1200" height="940" fill="#fff"/>'
o+=icon('account',540,58,120,B)+allowed_text(540,136,'Personal Banking Customer',20,B,True)+allowed_text(540,154,'[Person]',13,B)
o+=f'<rect x="42" y="237" width="896" height="540" rx="14" fill="none" stroke="{B}" stroke-width="3" stroke-dasharray="16 9"/>'
o+=allowed_text(62,759,'Internet Banking System',19,B,True,anchor="start")+allowed_text(62+text_width('Internet Banking System',19,True)+12,759,'[Software System]',13,B,anchor="start")
o+=ctr(67,279,212,152,'Web Application','[Container: Java and Spring MVC]','Delivers the static content and the single-page app.')
o+=ctr(380,279,212,152,'Single-Page Application','[Container: JavaScript and Angular]','All banking functions in the web browser.')
o+=ctr(693,279,212,152,'Mobile App','[Container: Xamarin]','A subset of the banking functions on a mobile device.')
o+=ctr(498,523,220,153,'API Application','[Container: Java and Spring MVC]','Banking functions through a JSON/HTTPS API.')
o+=ctr(972,523,203,153,'E-mail System','[Software System]','The internal Microsoft Exchange e-mail system.',GR)
o+=ctr(972,777,203,144,'Mainframe Banking System','[Software System]','All core banking information.',GR)
# the database, a cylinder
o+=f'<g filter="url(#sh)"><path d="M118 532 V675 A118 18 0 0 0 355 675 V532Z" fill="{LG}" stroke="{B}" stroke-width="3"/></g>'
o+=f'<ellipse cx="236.5" cy="532" rx="118.5" ry="18" fill="{LG}" stroke="{B}" stroke-width="3"/>'
o+=allowed_text(236,583,'Database',22,B,True)+allowed_lines(236,609,['[Container: Oracle Database','Schema]'],13,B)+allowed_lines(236,646,['Registrations, hashed','credentials, access logs.'],15,B)
o+=rel('M500 148 L178 274',304,205,['Visits the website','using'])
o+=rel('M530 165 L489 274',473,212,['Views balances and','makes payments using'])
o+=rel('M575 160 L793 274',727,212,['Views balances and','makes payments using'])
o+=rel('M282 354 H374',329,334,['Delivers to'])
o+=rel('M487 433 L572 518',498,484,['Makes API','calls to'])
o+=rel('M797 433 L664 518',760,484,['Makes API','calls to'])
o+=rel('M495 600 H362',426,568,['Reads from and','writes to'])
o+=rel('M720 592 H966',845,570,['Sends e-mail using'])
o+=rel('M659 678 V850 H966',810,828,['Makes API calls to'])
o+=rel('M1073 520 V93 H596',1073,213,['Sends','e-mails to'])
panel('c4-architecture-container-diagram',o,1200,940,white=False)
