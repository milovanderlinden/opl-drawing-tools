import subprocess, math, textwrap, os, tempfile
from PIL import Image
HERE=os.path.dirname(os.path.abspath(globals().get('__lib') or __file__))
SVG=os.path.join(HERE,'svg')+os.sep          # kept: the source of every drawing
S=os.path.join(tempfile.gettempdir(),'opl-drawing')+os.sep  # disposable: PNGs and contact sheets
os.makedirs(SVG,exist_ok=True); os.makedirs(S,exist_ok=True)
B="#154273"; R="#ec6624"; G="#76b82a"; P="#c2410c"; Y="#ffd166"; BL="#8fd3f4"; PK="#f7a8b8"; LG="#b8e08a"; OR="#ffb489"; F='font-family="DejaVu Sans"'; M='font-family="DejaVu Sans Mono"'
SKIN=["#5d7a99","#8aa2bb","#3f5f80","#7d93ab"]
SH='<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#154273" flood-opacity=".2"/></filter>'
SK=["phone","list","grid","chart","map","card","flow","star"]
def st(w=7,c=B): return f'fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
def svg(w,h,body,bg=True,white=False):
    g='<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe8f1"/><stop offset="1" stop-color="#f5f7f9"/></linearGradient>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{SH}{g}</defs>'+(f'<rect width="{w}" height="{h}" fill="url(#bg)"/>' if bg else (f'<rect width="{w}" height="{h}" fill="#fff"/>' if white else ''))+body+'</svg>'
def render(name,s,out):
    open(SVG+name+'.svg','w').write(s); subprocess.run(['rsvg-convert',SVG+name+'.svg','-o',S+name+'.png'],check=True)
    Image.open(S+name+'.png').convert('RGB').save(out,quality=88,method=6)
def t(x,y,s,fs,col=B,bold=False,anchor="middle",font=F):
    return f'<text x="{x:.1f}" y="{y:.1f}" {font} font-size="{fs}"{" font-weight=\"bold\"" if bold else ""} fill="{col}" text-anchor="{anchor}">{s.replace("&","&amp;")}</text>'
def tl(x,y,lines,fs,col=B,bold=False,anchor="middle",lh=1.2):
    return ''.join(t(x,y+(i-(len(lines)-1)/2)*fs*lh+fs*.35,l,fs,col,bold,anchor) for i,l in enumerate(lines))
def box(x,y,w,h,c,label=None,fs=18,ribs=True,sh=True):
    """A shipping-container style box."""
    o=(f'<g filter="url(#sh)">' if sh else '<g>')+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)*.06:.0f}" fill="{c}"/></g>'
    if ribs: o+=''.join(f'<path d="M{x+w*k/7:.0f} {y+h*.12:.0f} V{y+h*.88:.0f}" stroke="#000" stroke-opacity=".12" stroke-width="{max(2,w*.012):.1f}"/>' for k in range(1,7))
    if label: o+=f'<rect x="{x+w*.18:.0f}" y="{y+h*.3:.0f}" width="{w*.64:.0f}" height="{h*.4:.0f}" rx="{h*.08:.0f}" fill="#fff" opacity=".9"/>'+tl(x+w/2,y+h/2,label.split("|"),fs,B,True)
    return o
def server(x,y,w,h):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#3f5f80"/></g>'
    for k in range(int(h//34)):
        yy=y+12+k*34; o+=f'<rect x="{x+14}" y="{yy}" width="{w-28}" height="24" rx="5" fill="#5d7a99"/><circle cx="{x+w-30}" cy="{yy+12}" r="5" fill="{G}"/>'
    return o
def card(x,y,w,h,c="#fff",rx=14): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/></g>'
def arrow(x1,y1,x2,y2,c=R,w=7):
    a=math.atan2(y2-y1,x2-x1); L=16
    p1=(x2-L*math.cos(a-.5),y2-L*math.sin(a-.5)); p2=(x2-L*math.cos(a+.5),y2-L*math.sin(a+.5))
    return f'<path d="M{x1} {y1} L{x2} {y2}" {st(w,c)}/><path d="M{p1[0]:.0f} {p1[1]:.0f} L{x2} {y2} L{p2[0]:.0f} {p2[1]:.0f}" {st(w,c)}/>'
def check(x,y,s=1,c=G,w=8): return f'<path d="M{x-14*s:.0f} {y:.0f} L{x-4*s:.0f} {y+10*s:.0f} L{x+16*s:.0f} {y-12*s:.0f}" {st(w,c)}/>'
def pkg(x,y,s,c=OR):
    w=s; h=s*.8
    return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{s*.06:.0f}" fill="{c}"/></g><path d="M{x+w*.4:.0f} {y} V{y+h*.35:.0f} H{x+w*.6:.0f} V{y}" fill="#fff" opacity=".6"/>'
def button(x,y,r,label=None,fs=20):
    o=f'<g filter="url(#sh)"><ellipse cx="{x}" cy="{y+r*.28:.0f}" rx="{r*1.25:.0f}" ry="{r*.45:.0f}" fill="#3f5f80"/><ellipse cx="{x}" cy="{y+r*.12:.0f}" rx="{r:.0f}" ry="{r*.4:.0f}" fill="#9b2f12"/><ellipse cx="{x}" cy="{y:.0f}" rx="{r:.0f}" ry="{r*.4:.0f}" fill="{R}"/></g>'
    return o+(t(x,y+r*.9+fs,label,fs,B,True) if label else '')
def commit(x,y,r=22,c=B): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="8"/>'
def doc(x,y,s=1):
    return f'<g filter="url(#sh)"><path d="M{x} {y} H{x+70*s:.0f} L{x+94*s:.0f} {y+24*s:.0f} V{y+120*s:.0f} H{x}Z" fill="#fff"/></g>'+''.join(f'<rect x="{x+12*s:.0f}" y="{y+(36+k*20)*s:.0f}" width="{[62,46,68,40][k]*s:.0f}" height="{8*s:.0f}" rx="4" fill="#9aa7b5"/>' for k in range(4))
def flask(x,y,s=1,c=G):
    return f'<path d="M{x-14*s:.0f} {y} V{y+36*s:.0f} L{x-44*s:.0f} {y+96*s:.0f} Q{x-50*s:.0f} {y+110*s:.0f} {x-34*s:.0f} {y+110*s:.0f} H{x+34*s:.0f} Q{x+50*s:.0f} {y+110*s:.0f} {x+44*s:.0f} {y+96*s:.0f} L{x+14*s:.0f} {y+36*s:.0f} V{y}" fill="#fff" stroke="{B}" stroke-width="{7*s:.1f}" stroke-linejoin="round"/><path d="M{x-30*s:.0f} {y+76*s:.0f} L{x-40*s:.0f} {y+98*s:.0f} H{x+40*s:.0f} L{x+30*s:.0f} {y+76*s:.0f}Z" fill="{c}"/><path d="M{x-24*s:.0f} {y} H{x+24*s:.0f}" {st(7*s,B)}/>'
def screen(x,y,w,h):
    return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{B}"/></g><rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" rx="6" fill="#fff"/>'
def person(x,y,s=1,c=SKIN[0]):
    return f'<circle cx="{x}" cy="{y}" r="{22*s:.0f}" fill="{c}"/><path d="M{x-36*s:.0f} {y+80*s:.0f} Q{x-36*s:.0f} {y+30*s:.0f} {x} {y+30*s:.0f} Q{x+36*s:.0f} {y+30*s:.0f} {x+36*s:.0f} {y+80*s:.0f}Z" fill="{c}"/>'
def spark(x,y,w,h,vals,c,mark=None):
    n=len(vals); pts=' '.join(f'{x+w*i/(n-1):.0f},{y+h-h*v:.0f}' for i,v in enumerate(vals))
    o=f'<polyline points="{pts}" {st(5,c)}/>'
    if mark is not None:
        mx=x+w*mark/(n-1); o=f'<path d="M{mx:.0f} {y-6} V{y+h+6}" stroke="{B}" stroke-width="3" stroke-dasharray="8 6"/>'+o
    return o
def cross(x,y,s=1,c="#fff",w=6): return f'<path d="M{x-10*s:.0f} {y-10*s:.0f} L{x+10*s:.0f} {y+10*s:.0f} M{x+10*s:.0f} {y-10*s:.0f} L{x-10*s:.0f} {y+10*s:.0f}" {st(w,c)}/>'
def ok(x,y,r=16): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{G}"/>'+check(x,y,r/28,"#fff",max(3,r/4))
def bad(x,y,r=16): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{P}"/>'+cross(x,y,r/24,"#fff",max(3,r/4))
def contract(x,y,s=1,seal=True):
    w,h=160*s,210*s
    o=f'<g filter="url(#sh)"><path d="M{x} {y} H{x+w-34*s:.0f} L{x+w:.0f} {y+34*s:.0f} V{y+h:.0f} H{x}Z" fill="#fff"/></g><path d="M{x+w-34*s:.0f} {y} V{y+34*s:.0f} H{x+w:.0f}" fill="#e3e9f0"/>'
    o+=t(x+w/2,y+58*s,"API",30*s,B,True)
    o+=''.join(f'<rect x="{x+22*s:.0f}" y="{y+(80+k*22)*s:.0f}" width="{[110,90,116,70][k]*s:.0f}" height="{9*s:.0f}" rx="4" fill="#9aa7b5"/>' for k in range(4))
    if seal: o+=f'<circle cx="{x+w-30*s:.0f}" cy="{y+h-30*s:.0f}" r="{24*s:.0f}" fill="{G}"/>'+check(x+w-30*s,y+h-30*s,.8*s,"#fff",5*s)
    return o
def badge(x,y,m,c,path,desc,fs=18):
    return f'<rect x="{x}" y="{y}" width="560" height="52" rx="8" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="2"/><rect x="{x+8}" y="{y+8}" width="100" height="36" rx="6" fill="{c}"/>'+t(x+58,y+33,m,fs,"#fff",True)+t(x+124,y+33,path,fs,B,True,"start",M)+t(x+548,y+33,desc,15,"#5d7a99",False,"end")
def laptop(x,y,c=B): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="120" height="80" rx="8" fill="{c}"/><rect x="{x-16}" y="{y+80}" width="152" height="14" rx="5" fill="#3f5f80"/></g><rect x="{x+10}" y="{y+10}" width="100" height="60" rx="4" fill="#e3e9f0"/>'
def sketch(kind,x,y,w,h,c=B,sw=3):
    s=f'fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    cx,cy=x+w/2,y+h/2
    if kind=="phone": return f'<rect x="{cx-w*.18:.0f}" y="{y+h*.12:.0f}" width="{w*.36:.0f}" height="{h*.76:.0f}" rx="6" {s}/><rect x="{cx-w*.12:.0f}" y="{y+h*.25:.0f}" width="{w*.24:.0f}" height="{h*.2:.0f}" {s}/><path d="M{cx-w*.12:.0f} {y+h*.55:.0f} H{cx+w*.12:.0f} M{cx-w*.12:.0f} {y+h*.65:.0f} H{cx+w*.06:.0f}" {s}/>'
    if kind=="list": return ''.join(f'<circle cx="{x+w*.22:.0f}" cy="{y+h*(.25+k*.22):.0f}" r="{h*.06:.0f}" {s}/><path d="M{x+w*.34:.0f} {y+h*(.25+k*.22):.0f} H{x+w*.8:.0f}" {s}/>' for k in range(3))
    if kind=="grid": return ''.join(f'<rect x="{x+w*(.15+(k%2)*.37):.0f}" y="{y+h*(.15+(k//2)*.37):.0f}" width="{w*.32:.0f}" height="{h*.3:.0f}" rx="3" {s}/>' for k in range(4))
    if kind=="chart": return f'<path d="M{x+w*.15:.0f} {y+h*.15:.0f} V{y+h*.85:.0f} H{x+w*.85:.0f}" {s}/><path d="M{x+w*.2:.0f} {y+h*.7:.0f} L{x+w*.4:.0f} {y+h*.5:.0f} L{x+w*.55:.0f} {y+h*.6:.0f} L{x+w*.8:.0f} {y+h*.25:.0f}" {s}/>'
    if kind=="map": return f'<path d="M{cx:.0f} {y+h*.8:.0f} C{cx-w*.25:.0f} {y+h*.45:.0f} {cx-w*.15:.0f} {y+h*.15:.0f} {cx:.0f} {y+h*.15:.0f} C{cx+w*.15:.0f} {y+h*.15:.0f} {cx+w*.25:.0f} {y+h*.45:.0f} {cx:.0f} {y+h*.8:.0f}Z" {s}/><circle cx="{cx:.0f}" cy="{y+h*.36:.0f}" r="{h*.08:.0f}" {s}/>'
    if kind=="card": return f'<rect x="{x+w*.15:.0f}" y="{y+h*.2:.0f}" width="{w*.7:.0f}" height="{h*.6:.0f}" rx="6" {s}/><circle cx="{x+w*.32:.0f}" cy="{cy-h*.05:.0f}" r="{h*.1:.0f}" {s}/><path d="M{x+w*.48:.0f} {cy-h*.1:.0f} H{x+w*.75:.0f} M{x+w*.48:.0f} {cy+h*.05:.0f} H{x+w*.68:.0f}" {s}/>'
    if kind=="flow": return f'<rect x="{x+w*.1:.0f}" y="{cy-h*.12:.0f}" width="{w*.22:.0f}" height="{h*.24:.0f}" rx="4" {s}/><rect x="{x+w*.68:.0f}" y="{y+h*.15:.0f}" width="{w*.22:.0f}" height="{h*.22:.0f}" rx="4" {s}/><rect x="{x+w*.68:.0f}" y="{y+h*.63:.0f}" width="{w*.22:.0f}" height="{h*.22:.0f}" rx="4" {s}/><path d="M{x+w*.32:.0f} {cy:.0f} L{x+w*.68:.0f} {y+h*.26:.0f} M{x+w*.32:.0f} {cy:.0f} L{x+w*.68:.0f} {y+h*.74:.0f}" {s}/>'
    if kind=="star":
        pts=' '.join(f'{cx+(h*.32 if k%2==0 else h*.14)*math.sin(k*math.pi/5):.0f},{cy-(h*.32 if k%2==0 else h*.14)*math.cos(k*math.pi/5):.0f}' for k in range(10))
        return f'<polygon points="{pts}" {s}/>'
def sheet(x,y,w,h,n=8,filled=8,folds=True):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff"/></g>'
    pw,ph=w/4,h/2
    if folds: o+=''.join(f'<path d="M{x+pw*k:.0f} {y+6} V{y+h-6}" stroke="#c7d3df" stroke-width="2" stroke-dasharray="6 6"/>' for k in (1,2,3))+f'<path d="M{x+6} {y+ph:.0f} H{x+w-6}" stroke="#c7d3df" stroke-width="2" stroke-dasharray="6 6"/>'
    for k in range(min(filled,8)):
        o+=sketch(SK[k],x+pw*(k%4)+pw*.1,y+ph*(k//4)+ph*.1,pw*.8,ph*.8,B,max(2,w/180))
    return o
def timer(x,y,r,label="8:00"):
    return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="{R}"/></g><rect x="{x-r*.15:.0f}" y="{y-r*1.3:.0f}" width="{r*.3:.0f}" height="{r*.3:.0f}" rx="4" fill="{R}"/><circle cx="{x}" cy="{y}" r="{r*.78:.0f}" fill="#fff"/>'+t(x,y+r*.15,label,r*.42,B,True)
def marker(x,y,s=1,a=-35):
    return f'<g transform="rotate({a} {x} {y})" filter="url(#sh)"><rect x="{x-12*s:.0f}" y="{y-110*s:.0f}" width="{24*s:.0f}" height="{100*s:.0f}" rx="{6*s:.0f}" fill="#1f2d3d"/><rect x="{x-12*s:.0f}" y="{y-150*s:.0f}" width="{24*s:.0f}" height="{44*s:.0f}" rx="{6*s:.0f}" fill="{B}"/><path d="M{x-8*s:.0f} {y-10*s:.0f} L{x} {y+10*s:.0f} L{x+8*s:.0f} {y-10*s:.0f}Z" fill="#1f2d3d"/></g>'
def ln(d,c=B,w=4): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def circ_idea(kind,x,y,r,c=B,w=4):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    if kind=="plain": return o
    if kind=="sun": return o+''.join(ln(f'M{x+r*1.2*math.cos(a):.0f} {y+r*1.2*math.sin(a):.0f} L{x+r*1.55*math.cos(a):.0f} {y+r*1.55*math.sin(a):.0f}',c,w) for a in [k*math.pi/4 for k in range(8)])
    if kind=="clock": return o+ln(f'M{x} {y} V{y-r*.6:.0f} M{x} {y} L{x+r*.45:.0f} {y+r*.2:.0f}',c,w)
    if kind=="face": return o+f'<circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.08:.0f}" fill="{c}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.08:.0f}" fill="{c}"/>'+ln(f'M{x-r*.4:.0f} {y+r*.25:.0f} Q{x} {y+r*.6:.0f} {x+r*.4:.0f} {y+r*.25:.0f}',c,w)
    if kind=="planet": return o+f'<ellipse cx="{x}" cy="{y}" rx="{r*1.6:.0f}" ry="{r*.4:.0f}" transform="rotate(-15 {x} {y})" fill="none" stroke="{R}" stroke-width="{w}"/>'
    if kind=="ladybug": return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{R}" stroke="{c}" stroke-width="{w}"/>'+ln(f'M{x} {y-r} V{y+r}',c,w)+''.join(f'<circle cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" r="{r*.12:.0f}" fill="{c}"/>' for dx,dy in ((-.45,-.3),(.45,-.3),(-.5,.3),(.5,.3)))+f'<circle cx="{x}" cy="{y-r*1.05:.0f}" r="{r*.3:.0f}" fill="{c}"/>'
    if kind=="button": return o+''.join(f'<circle cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" r="{r*.12:.0f}" fill="{c}"/>' for dx,dy in ((-.25,-.25),(.25,-.25),(-.25,.25),(.25,.25)))+f'<circle cx="{x}" cy="{y}" r="{r*.75:.0f}" fill="none" stroke="{c}" stroke-width="{w*.6:.1f}"/>'
    if kind=="glasses": return o+f'<circle cx="{x+r*2.3:.0f}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'+ln(f'M{x+r} {y} Q{x+r*1.15:.0f} {y-r*.3:.0f} {x+r*1.3:.0f} {y}',c,w)
    if kind=="pizza": return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}" stroke="{c}" stroke-width="{w}"/>'+ln(f'M{x-r} {y} H{x+r} M{x} {y-r} V{y+r}',c,w*.6)+''.join(f'<circle cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" r="{r*.12:.0f}" fill="{P}"/>' for dx,dy in ((-.5,-.4),(.4,-.5),(-.4,.5),(.5,.35)))
    if kind=="eye": return o+f'<circle cx="{x+r*.15:.0f}" cy="{y}" r="{r*.45:.0f}" fill="{BL}"/><circle cx="{x+r*.2:.0f}" cy="{y}" r="{r*.2:.0f}" fill="{c}"/>'
    if kind=="wheel": return o+''.join(ln(f'M{x} {y} L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}',c,w*.5) for a in [k*math.pi/4 for k in range(8)])+f'<circle cx="{x}" cy="{y}" r="{r*.15:.0f}" fill="{c}"/>'
    if kind=="lens": return o+f'<path d="M{x+r*.7:.0f} {y+r*.7:.0f} L{x+r*1.5:.0f} {y+r*1.5:.0f}" {st(w*2.2,c)}/>'
    return o
def cyn(cx,cy,R0,fill=True,labels=None,fs=30,center=True,op=.16):
    """Four domains around a centre, with blobby borders and a 'cliff' at the bottom between Chaotic and Clear."""
    o=''
    quads=[("Complex",-1,-1),("Complicated",1,-1),("Chaotic",-1,1),("Clear",1,1)]
    for n,sx,sy in quads:
        c=DOM[n]
        x=cx+sx*R0/2; y=cy+sy*R0/2
        o+=f'<rect x="{min(cx,cx+sx*R0):.0f}" y="{min(cy,cy+sy*R0):.0f}" width="{R0:.0f}" height="{R0:.0f}" rx="{R0*.12:.0f}" fill="{c}" fill-opacity="{op}"/>'
    # wavy borders
    o+=f'<path d="M{cx} {cy-R0} C{cx+R0*.15:.0f} {cy-R0*.6:.0f} {cx-R0*.15:.0f} {cy-R0*.3:.0f} {cx} {cy}" {st(5,"#5d7a99")}/>'
    o+=f'<path d="M{cx-R0} {cy} C{cx-R0*.6:.0f} {cy-R0*.12:.0f} {cx-R0*.3:.0f} {cy+R0*.12:.0f} {cx} {cy}" {st(5,"#5d7a99")}/>'
    o+=f'<path d="M{cx+R0} {cy} C{cx+R0*.6:.0f} {cy+R0*.12:.0f} {cx+R0*.3:.0f} {cy-R0*.12:.0f} {cx} {cy}" {st(5,"#5d7a99")}/>'
    # cliff: a fold at the bottom border
    o+=f'<path d="M{cx} {cy} C{cx+R0*.1:.0f} {cy+R0*.4:.0f} {cx-R0*.05:.0f} {cy+R0*.75:.0f} {cx+R0*.05:.0f} {cy+R0*.92:.0f} Q{cx+R0*.08:.0f} {cy+R0:.0f} {cx-R0*.04:.0f} {cy+R0*.98:.0f}" {st(7,"#1f2d3d")}/>'
    if center: o+=f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{R0*.2:.0f}" fill="#fff"/></g>'
    return o
def board(x,y,w,h,cols=("To do","Doing","Done"),notes=None,fs=18,blocked=None):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff"/></g>'
    cw=w/len(cols)
    for i,c in enumerate(cols):
        o+=t(x+cw*i+cw/2,y+fs+12,c,fs,B,True)
        if i: o+=f'<path d="M{x+cw*i:.0f} {y+10} V{y+h-10}" stroke="#c7d3df" stroke-width="3"/>'
    notes=notes or {}
    for i,n in notes.items():
        for j,c in enumerate(n):
            nw=cw*.62; nh=h*.16
            nx=x+cw*i+(cw-nw)/2; ny=y+fs+30+j*(nh+12)
            o+=f'<rect x="{nx:.0f}" y="{ny:.0f}" width="{nw:.0f}" height="{nh:.0f}" rx="3" fill="{c}"/>'
            if blocked==(i,j): o+=f'<circle cx="{nx+nw-4:.0f}" cy="{ny+4:.0f}" r="{nh*.32:.0f}" fill="{P}"/>'+t(nx+nw-4,ny+4+nh*.12,"!",nh*.4,"#fff",True)
    return o
def toggle(x,y,on,s=1):
    c=G if on else "#9aa7b5"
    return f'<rect x="{x}" y="{y}" width="{90*s:.0f}" height="{48*s:.0f}" rx="{24*s:.0f}" fill="{c if on else "#e3e9f0"}" stroke="{c}" stroke-width="4"/><circle cx="{x+(66 if on else 24)*s:.0f}" cy="{y+24*s:.0f}" r="{17*s:.0f}" fill="#fff" stroke="{c}" stroke-width="3"/>'
def group(x,y,c,s=1):
    return person(x-28*s,y+6*s,.62*s,c)+person(x+28*s,y+6*s,.62*s,c)+person(x,y+14*s,.72*s,c)
def window(x,y,w,h,star=True):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="{h*.16:.0f}" rx="12" fill="{B}"/><rect x="{x}" y="{y+h*.1:.0f}" width="{w}" height="{h*.06:.0f}" fill="{B}"/>'
    o+=''.join(f'<circle cx="{x+w-24-k*22:.0f}" cy="{y+h*.08:.0f}" r="6" fill="#fff"/>' for k in range(3))
    o+=''.join(f'<rect x="{x+w*.08:.0f}" y="{y+h*(.3+k*.14):.0f}" width="{w*[.4,.3,.36][k]:.0f}" height="{h*.06:.0f}" rx="4" fill="#c7d3df"/>' for k in range(3))
    if star:
        cx,cy,r=x+w*.72,y+h*.55,h*.2
        pts=' '.join(f'{cx+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{cy-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
        o+=f'<polygon points="{pts}" fill="{Y}" stroke="{R}" stroke-width="4" stroke-linejoin="round"/>'
    return o
def shield(x,y,s=1,c=G):
    return f'<g filter="url(#sh)"><path d="M{x} {y-40*s:.0f} L{x+34*s:.0f} {y-28*s:.0f} V{y+2*s:.0f} Q{x+34*s:.0f} {y+30*s:.0f} {x} {y+44*s:.0f} Q{x-34*s:.0f} {y+30*s:.0f} {x-34*s:.0f} {y+2*s:.0f} V{y-28*s:.0f}Z" fill="{c}"/></g>'+check(x,y+2*s,.9*s,"#fff",6*s)
def lock(x,y,s=1,c=B):
    return f'<path d="M{x-16*s:.0f} {y-6*s:.0f} V{y-22*s:.0f} A16 16 0 0 1 {x+16*s:.0f} {y-22*s:.0f} V{y-6*s:.0f}" fill="none" stroke="{c}" stroke-width="{7*s:.1f}"/><rect x="{x-26*s:.0f}" y="{y-8*s:.0f}" width="{52*s:.0f}" height="{42*s:.0f}" rx="{6*s:.0f}" fill="{c}"/><circle cx="{x}" cy="{y+10*s:.0f}" r="{5*s:.0f}" fill="#fff"/>'
def bolt(x1,y1,x2,y2,c=P,w=7):
    return arrow(x1,y1,x2,y2,c,w)
def clip(x,y,w,h,items,fs=18,title=None):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff"/></g><rect x="{x+w/2-50:.0f}" y="{y-14}" width="100" height="30" rx="8" fill="{B}"/>'
    if title: o+=t(x+w/2,y+48,title,fs+4,B,True)
    y0=y+(80 if title else 40)
    for i,l in enumerate(items):
        yy=y0+i*(fs*2.2)
        o+=ok(x+34,yy,fs*.75)+(t(x+62,yy+fs*.35,l,fs,B,False,"start") if l else f'<rect x="{x+62}" y="{yy-6}" width="{w*.55:.0f}" height="12" rx="6" fill="#c7d3df"/>')
    return o
def thumb(x,y,up=True,s=1,c=B):
    r=0 if up else 180
    return f'<g transform="rotate({r} {x} {y})"><rect x="{x-22*s:.0f}" y="{y-4*s:.0f}" width="{14*s:.0f}" height="{34*s:.0f}" rx="{4*s:.0f}" fill="{c}"/><path d="M{x-4*s:.0f} {y-2*s:.0f} L{x+2*s:.0f} {y-30*s:.0f} Q{x+14*s:.0f} {y-32*s:.0f} {x+12*s:.0f} {y-14*s:.0f} L{x+10*s:.0f} {y-4*s:.0f} H{x+24*s:.0f} Q{x+32*s:.0f} {y-2*s:.0f} {x+28*s:.0f} {y+8*s:.0f} L{x+22*s:.0f} {y+28*s:.0f} Q{x+20*s:.0f} {y+32*s:.0f} {x+14*s:.0f} {y+32*s:.0f} H{x-4*s:.0f}Z" fill="{c}"/></g>'
def note(x,y,w,h,c,r=0,lines=3):
    return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}" transform="rotate({r} {x+w/2} {y+h/2})"/></g>'+''.join(f'<rect x="{x+w*.12:.0f}" y="{y+h*(.28+k*.2):.0f}" width="{w*[.65,.48,.56][k]:.0f}" height="{h*.08:.0f}" rx="4" fill="#fff" fill-opacity=".7"/>' for k in range(lines))
def tube(x,y,s,c):
    return f'<rect x="{x-14*s:.0f}" y="{y}" width="{28*s:.0f}" height="{110*s:.0f}" rx="{14*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{6*s:.1f}"/><path d="M{x-11*s:.0f} {y+55*s:.0f} H{x+11*s:.0f} V{y+96*s:.0f} A{11*s:.0f} {11*s:.0f} 0 0 1 {x-11*s:.0f} {y+96*s:.0f}Z" fill="{c}"/>'
def snote(x,y,w,h,c,txt,fs=17,r=0):
    lines=textwrap.wrap(txt,max(6,int(w/(fs*.58))))
    return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}" transform="rotate({r} {x+w/2} {y+h/2})"/></g>'+tl(x+w/2,y+h/2-(len(lines)-1)*fs*.6+fs*.35,lines,fs,B)
def icard(x,y,w,h,bar=None,body=''):
    o=card(x,y,w,h)
    if bar: o+=f'<rect x="{x}" y="{y}" width="{w}" height="16" rx="8" fill="{bar}"/>'
    return o+body
def acc(x,y,s=1):  # clipboard with three ticks
    w,h=120*s,150*s
    o=f'<rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{10*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{7*s:.1f}"/><rect x="{x-30*s:.0f}" y="{y-h/2-12*s:.0f}" width="{60*s:.0f}" height="{24*s:.0f}" rx="{6*s:.0f}" fill="{B}"/>'
    for k in range(3):
        yy=y-h/2+42*s+k*36*s
        o+=check(x-28*s,yy,.8*s,G,7*s)+f'<rect x="{x-4*s:.0f}" y="{yy-5*s:.0f}" width="{40*s:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="#c7d3df"/>'
    return o
def seal(x,y,r=34): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{G}" stroke="#fff" stroke-width="{r*.15:.0f}"/>'+check(x,y,r/24,"#fff",r/5)
def gitline(x,y,s=1,c=B,hi=None):
    o=f'<path d="M{x-90*s:.0f} {y} H{x+90*s:.0f}" {st(14*s,"#c7d3df")}/>'
    for k,cx in enumerate((x-60*s,x,x+60*s)): o+=commit(cx,y,22*s,hi if (hi and k==2) else c)
    return o
def mag(x,y,r=40,c=B): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{r*.22:.0f}"/><path d="M{x+r*.72:.0f} {y+r*.72:.0f} L{x+r*1.5:.0f} {y+r*1.5:.0f}" {st(r*.3,c)}/>'
def bell(x,y,s=1,c=R): return f'<path d="M{x-30*s:.0f} {y+20*s:.0f} Q{x-30*s:.0f} {y-34*s:.0f} {x} {y-36*s:.0f} Q{x+30*s:.0f} {y-34*s:.0f} {x+30*s:.0f} {y+20*s:.0f} L{x+40*s:.0f} {y+30*s:.0f} H{x-40*s:.0f}Z" fill="{c}"/><circle cx="{x}" cy="{y+40*s:.0f}" r="{9*s:.0f}" fill="{c}"/>'
def code(x,y,s=1,c="#fff"): return f'<path d="M{x-20*s:.0f} {y-26*s:.0f} L{x-46*s:.0f} {y} L{x-20*s:.0f} {y+26*s:.0f} M{x+20*s:.0f} {y-26*s:.0f} L{x+46*s:.0f} {y} L{x+20*s:.0f} {y+26*s:.0f} M{x+8*s:.0f} {y-34*s:.0f} L{x-8*s:.0f} {y+34*s:.0f}" {st(9*s,c)}/>'
def rocket(x,y,s=1,c="#fff"): return f'<path d="M{x} {y-50*s:.0f} Q{x+26*s:.0f} {y-20*s:.0f} {x+20*s:.0f} {y+26*s:.0f} H{x-20*s:.0f} Q{x-26*s:.0f} {y-20*s:.0f} {x} {y-50*s:.0f}Z M{x-20*s:.0f} {y+6*s:.0f} L{x-38*s:.0f} {y+34*s:.0f} H{x-20*s:.0f} M{x+20*s:.0f} {y+6*s:.0f} L{x+38*s:.0f} {y+34*s:.0f} H{x+20*s:.0f}" fill="{c}"/><circle cx="{x}" cy="{y-12*s:.0f}" r="{9*s:.0f}" fill="#000" fill-opacity=".25"/>'
def chart(x,y,s=1,c="#fff"): return f'<path d="M{x-44*s:.0f} {y+30*s:.0f} L{x-14*s:.0f} {y} L{x+8*s:.0f} {y+16*s:.0f} L{x+44*s:.0f} {y-30*s:.0f}" {st(10*s,c)}/>'
def ptimer(x,y,r,frac=.25,c=R):
    a=math.radians(-90+360*frac); ex,ey=x+r*.7*math.cos(a),y+r*.7*math.sin(a); large=1 if frac>.5 else 0
    return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/></g><rect x="{x-r*.15:.0f}" y="{y-r*1.3:.0f}" width="{r*.3:.0f}" height="{r*.3:.0f}" rx="4" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r*.78:.0f}" fill="#fff"/><path d="M{x} {y} V{y-r*.7:.0f} A{r*.7:.0f} {r*.7:.0f} 0 {large} 1 {ex:.0f} {ey:.0f}Z" fill="{c}" opacity=".85"/>'
def sheet2(x,y,w,h,filled=8,sw=None,dots=None):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff"/></g>'
    pw,ph=w/4,h/2
    o+=''.join(f'<path d="M{x+pw*k:.0f} {y+8} V{y+h-8}" stroke="#c7d3df" stroke-width="{max(2,w/200):.0f}" stroke-dasharray="8 8"/>' for k in (1,2,3))+f'<path d="M{x+8} {y+ph:.0f} H{x+w-8}" stroke="#c7d3df" stroke-width="{max(2,w/200):.0f}" stroke-dasharray="8 8"/>'
    for k in range(min(filled,8)): o+=sketch(SK[k],x+pw*(k%4)+pw*.1,y+ph*(k//4)+ph*.1,pw*.8,ph*.8,B,sw or max(3,w/110))
    for k,n in (dots or {}).items():
        for j in range(n): o+=f'<circle cx="{x+pw*(k%4)+pw*(.75-j*.18):.0f}" cy="{y+ph*(k//4)+ph*.82:.0f}" r="{pw*.09:.0f}" fill="{R}"/>'
    return o
def qmark(x,y,s=1,c=B):
    return f'<path d="M{x-22*s:.0f} {y-22*s:.0f} Q{x-22*s:.0f} {y-50*s:.0f} {x} {y-50*s:.0f} Q{x+24*s:.0f} {y-50*s:.0f} {x+24*s:.0f} {y-26*s:.0f} Q{x+24*s:.0f} {y-10*s:.0f} {x+6*s:.0f} {y-2*s:.0f} Q{x} {y+2*s:.0f} {x} {y+14*s:.0f}" {st(11*s,c)}/><circle cx="{x}" cy="{y+38*s:.0f}" r="{7*s:.0f}" fill="{c}"/>'
def bolt2(x,y,s=1,c=Y,edge=P): return f'<path d="M{x+10*s:.0f} {y-70*s:.0f} L{x-36*s:.0f} {y+8*s:.0f} H{x-2*s:.0f} L{x-14*s:.0f} {y+70*s:.0f} L{x+36*s:.0f} {y-12*s:.0f} H{x+2*s:.0f}Z" fill="{c}" stroke="{edge}" stroke-width="{5*s:.1f}" stroke-linejoin="round"/>'
def cynicons(cx,cy,R0,s=1):
    q=R0/2
    o=f'<g transform="translate({cx-q:.0f} {cy-q:.0f})">'+flask(-38*s,-50*s,.6*s,G)+flask(38*s,-50*s,.6*s,BL)+'</g>'
    o+=f'<g transform="translate({cx+q:.0f} {cy-q:.0f})">'+mag(-20*s,-10*s,30*s,B)+gear(36*s,24*s,26*s,"#5d7a99")+'</g>'
    o+=f'<g transform="translate({cx-q:.0f} {cy+q:.0f})">'+bolt2(0,0,.85*s)+'</g>'
    o+=f'<g transform="translate({cx+q:.0f} {cy+q:.0f})">'+''.join(ok(-30*s,(-36+k*36)*s,14*s)+f'<rect x="{-8*s:.0f}" y="{(-42+k*36)*s:.0f}" width="{50*s:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="#9aa7b5"/>' for k in range(3))+'</g>'
    return o
def board2(x,y,w,h,cols,notes,blocked=None,bars=None):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff"/></g>'
    cw=w/cols
    for i in range(cols):
        o+=f'<rect x="{x+cw*i+cw*.18:.0f}" y="{y+22}" width="{cw*.64:.0f}" height="14" rx="7" fill="{(bars or {}).get(i,"#c7d3df")}"/>'
        if i: o+=f'<path d="M{x+cw*i:.0f} {y+16} V{y+h-16}" stroke="#c7d3df" stroke-width="4"/>'
    nw=cw*.62; nh=min(h*.17,nw*.6)
    for i,n in notes.items():
        for j,c in enumerate(n):
            nx=x+cw*i+(cw-nw)/2; ny=y+60+j*(nh+16)
            o+=f'<rect x="{nx:.0f}" y="{ny:.0f}" width="{nw:.0f}" height="{nh:.0f}" rx="4" fill="{c}"/>'
            if blocked==(i,j): o+=f'<circle cx="{nx+nw:.0f}" cy="{ny:.0f}" r="{nh*.42:.0f}" fill="{P}"/><path d="M{nx+nw:.0f} {ny-nh*.22:.0f} V{ny+nh*.06:.0f}" {st(nh*.12,"#fff")}/><circle cx="{nx+nw:.0f}" cy="{ny+nh*.22:.0f}" r="{nh*.06:.0f}" fill="#fff"/>'
    return o
def plist(x,y,w,h,cols=(Y,PK,LG)):
    o=card(x,y,w,h)
    for k,c in enumerate(cols):
        yy=y+h*(k+1)/(len(cols)+1)
        o+=f'<rect x="{x+w*.12:.0f}" y="{yy-w*.05:.0f}" width="{w*.1:.0f}" height="{w*.1:.0f}" rx="4" fill="{c}"/><rect x="{x+w*.3:.0f}" y="{yy-w*.03:.0f}" width="{w*.55:.0f}" height="{w*.06:.0f}" rx="{w*.03:.0f}" fill="#c7d3df"/>'
    return o
def excl(x,y,r,c=P): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><path d="M{x} {y-r*.55:.0f} V{y+r*.1:.0f}" {st(r*.24,"#fff")}/><circle cx="{x}" cy="{y+r*.45:.0f}" r="{r*.13:.0f}" fill="#fff"/>'
def building(x,y,s=1,c=B): return f'<rect x="{x-34*s:.0f}" y="{y-40*s:.0f}" width="{68*s:.0f}" height="{80*s:.0f}" rx="{4*s:.0f}" fill="{c}"/>'+''.join(f'<rect x="{x-24*s+(k%3)*18*s:.0f}" y="{y-30*s+(k//3)*20*s:.0f}" width="{11*s:.0f}" height="{12*s:.0f}" fill="#fff"/>' for k in range(9))
def network(x,y,s=1,c=B): return f'<path d="M{x} {y-28*s:.0f} L{x-30*s:.0f} {y+24*s:.0f} M{x} {y-28*s:.0f} L{x+30*s:.0f} {y+24*s:.0f} M{x-30*s:.0f} {y+24*s:.0f} H{x+30*s:.0f}" {st(7*s,c)}/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{14*s:.0f}" fill="{c}"/>' for dx,dy in ((0,-28),(-30,24),(30,24)))
def dbase(x,y,s=1,c=B): return f'<path d="M{x-32*s:.0f} {y-28*s:.0f} V{y+28*s:.0f} A{32*s:.0f} {12*s:.0f} 0 0 0 {x+32*s:.0f} {y+28*s:.0f} V{y-28*s:.0f}" fill="{c}"/><ellipse cx="{x}" cy="{y-28*s:.0f}" rx="{32*s:.0f}" ry="{12*s:.0f}" fill="#5d7a99"/><path d="M{x-32*s:.0f} {y} A{32*s:.0f} {12*s:.0f} 0 0 0 {x+32*s:.0f} {y}" {st(4*s,"#fff")}/>'
def cookie(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{36*s:.0f}" fill="#d9a35b"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{6*s:.0f}" fill="#6b4423"/>' for dx,dy in ((-12,-14),(14,-6),(-4,12),(16,16),(-18,6)))
def wall(x,y,s=1,c=P): return ''.join(f'<rect x="{x-40*s+(k%2)*20*s+(j%2)*0:.0f}" y="{y-36*s+j*24*s:.0f}" width="{36*s:.0f}" height="{20*s:.0f}" rx="{3*s:.0f}" fill="{c}"/>' for j in range(3) for k in range(2))+''.join(f'<rect x="{x-40*s+38*s+(j%2)*-18*s:.0f}" y="{y-36*s+j*24*s:.0f}" width="{36*s:.0f}" height="{20*s:.0f}" rx="{3*s:.0f}" fill="{c}"/>' for j in range(3))
def phone(x,y,s=1,c=B,star=False):
    o=f'<g filter="url(#sh)"><rect x="{x-45*s:.0f}" y="{y-80*s:.0f}" width="{90*s:.0f}" height="{160*s:.0f}" rx="{14*s:.0f}" fill="{c}"/></g><rect x="{x-36*s:.0f}" y="{y-66*s:.0f}" width="{72*s:.0f}" height="{124*s:.0f}" rx="{5*s:.0f}" fill="#fff"/>'
    o+=f'<rect x="{x-28*s:.0f}" y="{y-56*s:.0f}" width="{56*s:.0f}" height="{36*s:.0f}" rx="{4*s:.0f}" fill="{BL}"/>'+''.join(f'<rect x="{x-28*s:.0f}" y="{y+(-10+k*18)*s:.0f}" width="{[56,40,48][k]*s:.0f}" height="{8*s:.0f}" rx="{4*s:.0f}" fill="#c7d3df"/>' for k in range(3))
    o+=f'<rect x="{x-20*s:.0f}" y="{y+44*s:.0f}" width="{40*s:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="{R}"/>'
    return o
def hammer(x,y,s=1): return f'<g transform="rotate(-35 {x} {y})"><rect x="{x-7*s:.0f}" y="{y-20*s:.0f}" width="{14*s:.0f}" height="{90*s:.0f}" rx="{5*s:.0f}" fill="#b07a46"/><rect x="{x-40*s:.0f}" y="{y-44*s:.0f}" width="{80*s:.0f}" height="{30*s:.0f}" rx="{6*s:.0f}" fill="#5d7a99"/></g>'
def mapicon(x,y,s=1): return f'<rect x="{x-60*s:.0f}" y="{y-45*s:.0f}" width="{120*s:.0f}" height="{90*s:.0f}" rx="{8*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{6*s:.1f}"/>'+''.join(f'<rect x="{x-48*s:.0f}" y="{y+(-30+k*22)*s:.0f}" width="{20*s:.0f}" height="{14*s:.0f}" rx="{3*s:.0f}" fill="{[Y,PK,BL][k]}"/><path d="M{x-24*s:.0f} {y+(-23+k*22)*s:.0f} H{x+44*s:.0f}" {st(4*s,"#9aa7b5")}/>' for k in range(3))
def speech(x,y,s=1,c="#fff",edge=B): return f'<path d="M{x-40*s:.0f} {y-28*s:.0f} H{x+40*s:.0f} V{y+16*s:.0f} H{x-4*s:.0f} L{x-22*s:.0f} {y+34*s:.0f} V{y+16*s:.0f} H{x-40*s:.0f}Z" fill="{c}" stroke="{edge}" stroke-width="{6*s:.1f}" stroke-linejoin="round"/>'
def flag(x,y,s=1,c=G): return f'<path d="M{x} {y+60*s:.0f} V{y-60*s:.0f}" {st(8*s,B)}/><path d="M{x} {y-60*s:.0f} L{x+60*s:.0f} {y-42*s:.0f} L{x} {y-22*s:.0f}Z" fill="{c}"/>'
def diamond(x,y,r,c=Y): return f'<path d="M{x} {y-r} L{x+r} {y} L{x} {y+r} L{x-r} {y}Z" fill="{c}" stroke="#d9a400" stroke-width="{max(2,r/8):.0f}"/>'
def pbox(x,y,w,h,d,front=OR,side="#e8945c",top="#ffd2b3",star=True,feat=True):
    """3D product box: front w x h at (x,y), depth d up-right."""
    o=f'<g filter="url(#sh)"><path d="M{x} {y} L{x+d} {y-d*.6:.0f} H{x+w+d} L{x+w} {y}Z" fill="{top}"/><path d="M{x+w} {y} L{x+w+d} {y-d*.6:.0f} V{y+h-d*.6:.0f} L{x+w} {y+h}Z" fill="{side}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{front}"/></g>'
    o+=f'<rect x="{x+w*.12:.0f}" y="{y+h*.08:.0f}" width="{w*.76:.0f}" height="{h*.11:.0f}" rx="{h*.03:.0f}" fill="#fff"/><rect x="{x+w*.2:.0f}" y="{y+h*.24:.0f}" width="{w*.6:.0f}" height="{h*.05:.0f}" rx="{h*.025:.0f}" fill="#fff" opacity=".75"/>'
    o+=f'<rect x="{x+w*.15:.0f}" y="{y+h*.38:.0f}" width="{w*.7:.0f}" height="{h*.4:.0f}" rx="{w*.04:.0f}" fill="#fff" opacity=".9"/>'+sketch("phone",x+w*.15,y+h*.38,w*.7,h*.4,B,max(3,w/45))
    if star:
        cx,cy,r=x+w*.9,y+h*.3,w*.17
        pts=' '.join(f'{cx+(r if k%2==0 else r*.7)*math.cos(k*math.pi/8):.0f},{cy+(r if k%2==0 else r*.7)*math.sin(k*math.pi/8):.0f}' for k in range(16))
        o+=f'<polygon points="{pts}" fill="{Y}" stroke="#d9a400" stroke-width="{max(2,w/80):.0f}"/>'
    if feat:
        for k in range(3):
            yy=y-d*.6+h*(.3+k*.18)+d*.6*0.5
            o+=f'<circle cx="{x+w+d*.28:.0f}" cy="{yy+d*.1:.0f}" r="{d*.08:.0f}" fill="#fff"/><path d="M{x+w+d*.42:.0f} {yy:.0f} L{x+w+d*.85:.0f} {yy-d*.26:.0f}" {st(max(3,d/18),"#fff")}/>'
    o+=f'<rect x="{x+w*.15:.0f}" y="{y+h*.84:.0f}" width="{w*.45:.0f}" height="{h*.05:.0f}" rx="{h*.025:.0f}" fill="#fff" opacity=".75"/>'
    return o
def pcard(x,y,w,h,c,rot=0,back=False):
    cx,cy=x+w/2,y+h/2
    o=f'<g transform="rotate({rot} {cx:.0f} {cy:.0f})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.1:.0f}" fill="{"#fff" if not back else c}"/></g>'
    if back: o+=f'<rect x="{x+w*.1:.0f}" y="{y+w*.1:.0f}" width="{w*.8:.0f}" height="{h-w*.2:.0f}" rx="{w*.06:.0f}" fill="none" stroke="#fff" stroke-width="{max(2,w/30):.0f}" opacity=".6"/>'
    else: o+=f'<rect x="{x+w*.12:.0f}" y="{y+w*.12:.0f}" width="{w*.76:.0f}" height="{h-w*.24:.0f}" rx="{w*.06:.0f}" fill="{c}"/>'
    return o+'</g>'
def gear(x,y,r,c,n=9,hole='#fff'):
    pts=[]
    for k in range(n):
        a=2*math.pi*k/n; tw=math.pi/n*.55
        for aa,rr in ((a-tw*1.25,r*.8),(a-tw*.7,r),(a+tw*.7,r),(a+tw*1.25,r*.8)):
            pts.append(f'{x+rr*math.cos(aa):.1f},{y+rr*math.sin(aa):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/><circle cx="{x}" cy="{y}" r="{r*.3:.0f}" fill="{hole}"/>'

DOM={"Complex":G,"Complicated":BL,"Chaotic":P,"Clear":B}
# ---- no-text guard: any visible text raises
_t,_tl=t,tl
def t(x,y,s,*a,**k):
    if str(s).strip(): raise ValueError(f"text in drawing: {s!r}")
    return ''
def tl(x,y,lines,*a,**k):
    if any(str(l).strip() for l in lines): raise ValueError(f"text in drawing: {lines!r}")
    return ''
def stage(name,body): render('st_'+name,svg(400,260,body),f'static/images/{name}.webp')
def carrow(cx,cy,r,a0,a1,c=B,w=10):
    """A circular arrow, clockwise from angle a0 to a1 (degrees, 0 = right), with a filled head along the circle."""
    p=lambda a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
    (x0,y0),(x1,y1)=p(a0),p(a1-8)
    tx,ty=-math.sin(math.radians(a1)),math.cos(math.radians(a1))   # direction of travel at the end
    nx,ny=math.cos(math.radians(a1)),math.sin(math.radians(a1))    # outward from the centre
    ex,ey=p(a1)
    head=f'<path d="M{ex+tx*16:.0f} {ey+ty*16:.0f} L{ex-tx*8+nx*16:.0f} {ey-ty*8+ny*16:.0f} L{ex-tx*8-nx*16:.0f} {ey-ty*8-ny*16:.0f}Z" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
    big=1 if (a1-a0)%360>180 else 0
    return f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 {big} 1 {x1:.0f} {y1:.0f}" {st(w,c)}/>'+head
def fitstage(name,body,margin=16):
    """A stage drawing whose content is measured, including anything outside the canvas, and then
    centred in the canvas with a margin: scaled down if it doesn't fit, never scaled up."""
    big=svg(1200,1060,body,bg=False).replace('viewBox="0 0 1200 1060"','viewBox="-400 -400 1200 1060"')
    tmp=S+'fit_'+name; open(tmp+'.svg','w').write(big)
    subprocess.run(['rsvg-convert',tmp+'.svg','-o',tmp+'.png'],check=True)
    x0,y0,x1,y1=Image.open(tmp+'.png').getchannel('A').point(lambda a:255 if a>8 else 0).getbbox()
    x0-=400; x1-=400; y0-=400; y1-=400
    sc=min(1,(400-2*margin)/(x1-x0),(260-2*margin)/(y1-y0))
    cx,cy=(x0+x1)/2,(y0+y1)/2
    stage(name,f'<g transform="translate(200 130) scale({sc:.3f}) translate({-cx:.1f} {-cy:.1f})">{body}</g>')
def panel(name,body,w=1200,h=800,white=True): render('pn_'+name,svg(w,h,body,bg=not white,white=white),f'static/images/{name}.webp')
def header(name,body): render('hd_'+name,svg(1600,1000,body),f'static/images/{name}.webp')
def safe(body,s=1.0,cx=800,cy=500):
    return f'<g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">{body}</g>'

def pcard(x,y,w,h,c,rot=0,back=False):
    cx,cy=x+w/2,y+h/2
    o=f'<g transform="rotate({rot} {cx:.0f} {cy:.0f})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.1:.0f}" fill="{"#fff" if not back else c}"/></g>'
    if back: o+=f'<rect x="{x+w*.1:.0f}" y="{y+w*.1:.0f}" width="{w*.8:.0f}" height="{h-w*.2:.0f}" rx="{w*.06:.0f}" fill="none" stroke="#fff" stroke-width="{max(2,w/30):.0f}" opacity=".6"/>'
    else: o+=f'<rect x="{x+w*.12:.0f}" y="{y+w*.12:.0f}" width="{w*.76:.0f}" height="{h-w*.24:.0f}" rx="{w*.06:.0f}" fill="{c}"/>'
    return o+'</g>'
