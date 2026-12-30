import subprocess, math, textwrap, os, tempfile, re
from PIL import Image
HERE=os.path.dirname(os.path.abspath(globals().get('__lib') or __file__))
SVG=os.path.join(HERE,'svg')+os.sep          # kept: the source of every drawing
S=os.path.join(tempfile.gettempdir(),'opl-drawing')+os.sep  # disposable: PNGs and contact sheets
os.makedirs(SVG,exist_ok=True); os.makedirs(S,exist_ok=True)
B="#154273"; R="#ec6624"; G="#76b82a"; P="#c2410c"; Y="#ffd166"; BL="#8fd3f4"; PK="#f7a8b8"; LG="#b8e08a"; OR="#ffb489"; F='font-family="DejaVu Sans"'; M='font-family="DejaVu Sans Mono"'

# Standard sizes for icons and notes, so that every page looks the same (as the 4Ls Retrospective, 2026-12-25):
# use these, not sizes of your own.
ICON_R=92; ICON_W=104   # an element icon image: a light circle of radius 92, the icon 104 wide, in a 240 canvas
DISC_R=52; DISC_W=76    # an icon in a drawing: a white disc of radius 52 with a shadow, the icon 76 wide
BADGE=31; BADGE_ST=21   # a badge (lib.disc_badge: a round solid icon on a white rim with a shadow): 31, 34 with its rim,
                        # in a header or panel; 21, 24 with its rim, in a stage (2026-12-28). Pass it as disc_badge's r.
NOTE=72                 # a sticky note in a drawing: 72 wide, in our shape of 100:84 (lib.sticky makes the height)
PENCIL=1                # the pencil (lib.pencil) at scale 1, about 200 long: the size of the 10 for 10 header
ARROW_HD=12; ARROW_PN=10; ARROW_ST=6   # the line width of an arrow (lib.arrow, big_arrow, curve) in a header, a panel and a stage;
                        # the head marker grows with it. Arrows inside a drawn diagram (a story on a board) match its icons.
LIGHT=["#fff3cc","#ddeffa","#e6f4d9","#ffe6d6","#fde0e6","#ece6fa"]  # light colours: yellow, blue, green, orange, pink, lilac

SKIN=["#5d7a99","#8aa2bb","#3f5f80","#7d93ab"]
SH='<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#154273" flood-opacity=".2"/></filter>'
# An arrow head that SVG places at the end of a line, turned to the line's direction and in its colour and width:
# add marker-end="url(#ah)" (lib.HEAD) to a path, or marker-start for a head at the start (auto-start-reverse turns
# it round there). svg() puts it in every drawing's defs.
AH='<marker id="ah" viewBox="-3 -2.5 4 5" refX="0" refY="0" markerWidth="4" markerHeight="5" orient="auto-start-reverse" overflow="visible"><path d="M-2 -1.6 L0 0 L-2 1.6" fill="none" stroke="context-stroke" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/></marker>'
HEAD='marker-end="url(#ah)"'
SK=["phone","list","grid","chart","map","card","flow","star"]
ICONS=os.path.join(SVG,'icons')+os.sep  # icons and shapes, one <symbol> each (a few hold variants), that drawings link to
PARTS=os.path.join(SVG,'parts')+os.sep  # our own compositions of icons and shapes (idea-pile), that drawings link to too
MDI=os.path.join(HERE,'vendor','mdi-svg')  # Material Design Icons, @mdi/svg 7.4.47, as the submodule vendor/mdi-svg
MDI_HREF='../vendor/mdi-svg/svg/'  # from svg/ and from a part: rsvg-convert reads part links from the drawing folder
def _n(v): return f"{v:.2f}".rstrip('0').rstrip('.')
def mdi_names():
    """Every icon name in the MDI submodule, or none if the submodule is not checked out."""
    folder=os.path.join(MDI,'svg')
    if not os.path.isdir(folder): return []
    return sorted(f[:-4] for f in os.listdir(folder) if f.endswith('.svg') and re.fullmatch(r'[\w-]+', f[:-4]))
def mdi_file(name):
    """The MDI SVG for name, or None."""
    if not re.fullmatch(r'[\w-]+', name or ''): return None
    path=os.path.join(MDI,'svg',name+'.svg')
    return path if os.path.isfile(path) else None
def house_icon(name):
    """True if svg/icons/<name>.svg is one of our own icons."""
    return bool(re.fullmatch(r'[\w-]+', name or '')) and os.path.isfile(os.path.join(ICONS, name+'.svg'))
# Older drawings and page scripts still name some icons as they were when each was a file in svg/icons/.
MDI_ALIAS={
    'apple-swift':'language-swift','chat-bubble':'comment-processing','chat-bubble-check':'comment-check',
    'chat-bubble-empty':'comment','chat-bubble-xmark':'comment-remove','check':'check-bold',
    'check-circle-solid':'check-circle','code-brackets':'code-braces','community':'account-group',
    'compress':'arrow-collapse-vertical','computer':'monitor','copy':'content-copy','cycling':'bike',
    'data-transfer-both':'swap-vertical','database-solid':'database','dice-five':'dice-5',
    'download-circle-solid':'download-circle','edit-pencil':'pencil','emoji':'emoticon-happy',
    'emoji-grin':'emoticon','emoji-grin-wide':'emoticon-excited','emoji-quite':'emoticon-neutral',
    'emoji-really':'emoticon-confused','emoji-sad':'emoticon-sad','emoji-satisfied':'emoticon-happy',
    'emoji-smile-small':'emoticon-happy','eye-solid':'eye','fire-flame':'fire','globe':'earth',
    'graph-up':'chart-line','group':'account-multiple','half-cookie':'cookie','half-moon':'moon-waning-crescent',
    'head-profile':'head','heart-solid':'heart','help-circle-solid':'help-circle','info-circle':'information',
    'journal':'notebook','kick-scooter':'scooter','learning':'head-cog','light-bulb':'lightbulb',
    'list':'format-list-bulleted','map-pin':'map-marker','minus-circle-solid':'minus-circle',
    'motorcycle':'motorbike','multi-bubble':'forum','network':'lan','open-select-hand-gesture':'hand-pointing-up',
    'page':'file-document','pause-solid':'pause','phone-xmark':'phone-off','plus-circle-solid':'plus-circle',
    'profile-circle':'account-circle','question-mark':'help','refresh-double':'sync',
    'rhombus-arrow-right-solid':'directions','rhombus':'rhombus-outline','running':'run','search':'magnify',
    'send-diagonal':'send','settings':'cog','settings-filled':'cog','shirt':'tshirt-crew','shop':'store',
    'smartphone-device':'cellphone','square-dashed':'selection','star-fill':'star','star-solid':'star',
    'thumbs-down':'thumb-down','thumbs-up':'thumb-up','triangle-flag':'flag-triangle','user':'account',
    'user-bag':'account-tie','user-circle':'account-circle','user-star':'account-star','video-camera':'video',
    'warning-circle-solid':'alert-circle','warning-triangle':'alert','xmark-circle-solid':'close-circle',
    'undo-circle-solid':'undo',
}
def mdi_name(name):
    """The MDI icon name for a house name or an MDI name, or None."""
    if mdi_file(name): return name
    alias=MDI_ALIAS.get(name)
    return alias if alias and mdi_file(alias) else None
def icon_href(name, sid=None):
    """The href a drawing uses for an icon, or None. A house icon keeps icons/…; an MDI icon links to the submodule."""
    sid = sid or name
    if house_icon(name): return f'icons/{name}.svg#{sid}'
    mdi=mdi_name(name)
    if mdi: return f'{MDI_HREF}{mdi}.svg#mdi-{mdi}'
    return None
def mdi_symbol(name):
    """The MDI icon as a <symbol id="mdi-NAME">, so a drawing can be rendered with its icons copied in."""
    src=mdi_file(name)
    if not src: return None
    m=re.search(r'<svg\b[^>]*>(.*)</svg>', open(src).read(), re.S)
    if not m: return None
    return f'<symbol id="mdi-{name}" viewBox="0 0 24 24" overflow="visible">{m.group(1).strip()}</symbol>'
# MDI icons whose mark is a cut-out. The old house files put a white disc behind the cut-out, so the mark stays white.
CUTOUT={'help-circle','alert-circle','check-circle','close-circle','plus-circle','minus-circle',
        'information','account-circle','download-circle','refresh-circle',
        'emoticon','emoticon-excited','emoticon-neutral','emoticon-confused','emoticon-sad','emoticon-happy'}
CUTOUT_R=0.40   # disc radius as a fraction of the icon box; inside the MDI circle, covering the cut-out
def cutout_disc(name,x,y,w,h):
    """A white disc behind a cut-out MDI icon, or ''."""
    mdi=mdi_name(name) or name
    if mdi not in CUTOUT: return ''
    return f'<circle cx="{_n(x+w/2)}" cy="{_n(y+h/2)}" r="{_n(min(w,h)*CUTOUT_R)}" fill="#fff"/>'
def part(name,x,y,w,h,color,fill=None,stroke=None):
    """A link to an icon, placed in the box x y w h. A house icon is drawn in currentColor, so color sets its
    main colour and fill and stroke set more colours where the icon has them. An MDI icon has no currentColor,
    so fill sets its colour. A cut-out circle gets a white disc behind it. undo-circle-solid is a filled circle
    with the undo icon in white."""
    if name=='undo-circle-solid':
        href=icon_href('undo')
        if not href: raise FileNotFoundError('No icon undo in vendor/mdi-svg.')
        cx,cy,side=x+w/2,y+h/2,min(w,h)
        uw=side*0.7189
        return (f'<circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(side*0.49814)}" fill="{color}"/>'
                f'<use href="{href}" x="{_n(cx-uw/2)}" y="{_n(cy-uw/2)}" width="{_n(uw)}" height="{_n(uw)}" fill="#fff"/>')
    href=icon_href(name)
    if not href: raise FileNotFoundError(f'No icon {name}: not in svg/icons/ and not in vendor/mdi-svg.')
    extra=(f' stroke="{stroke}"' if stroke else '')
    if house_icon(name):
        f=(f' fill="{fill}"' if fill else '')+extra
        return f'<use href="{href}" x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" color="{color}"{f}/>'
    pose=''
    if name=='head-profile':   # the MDI head faces left; the drawings face it right
        pose=f' transform="translate({_n(x+w)} {_n(y)}) scale(-1 1) translate({_n(-x)} {_n(-y)})"'
    elif name=='send-diagonal':   # the MDI send points right; the drawings point it up and right
        pose=f' transform="rotate(-45 {_n(x+w/2)} {_n(y+h/2)})"'
    return cutout_disc(name,x,y,w,h)+f'<use href="{href}" x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" fill="{color}"{extra}{pose}/>'
_HOUSE=re.compile(r'href="(icons|parts)/([\w-]+)\.svg#([\w-]+)"')
_MDI=re.compile(r'href="(?:\.\./)+vendor/mdi-svg/svg/([\w-]+)\.svg#mdi-\1"')
def _linked(s):
    """The icons, parts and MDI icons that s links to."""
    out=[(d,n,i) for d,n,i in _HOUSE.findall(s)]
    out += [('mdi', n, 'mdi-'+n) for n in _MDI.findall(s)]
    return out
def _local(s):
    """The same links, pointing at symbols copied into the drawing."""
    return _MDI.sub(r'href="#mdi-\1"', _HOUSE.sub(r'href="#\3"', s))
def embed_parts(s):
    """The drawing with its linked icons, parts and MDI icons copied in, for rendering it outside svg/
    or when a link leaves svg/: rsvg-convert only follows links to files in the drawing's own folder or below.
    A part links to icons (idea-pile): those are copied in too."""
    done,todo,syms=set(),{(d,n):i for d,n,i in _linked(s)},[]
    while todo:
        (d,n),i=todo.popitem()
        if (d,n) in done: continue
        done.add((d,n))
        if d=='mdi':
            sym=mdi_symbol(n)
            if not sym: raise FileNotFoundError(f'No MDI icon vendor/mdi-svg/svg/{n}.svg')
        else:
            raw=open(os.path.join(SVG,d,n+'.svg')).read()
            found=re.search(rf'<symbol id="{i}".*?</symbol>', raw, re.S)
            if not found: raise FileNotFoundError(f'No symbol {i} in svg/{d}/{n}.svg')
            sym=found.group(0)
            todo.update({(d2,n2):i2 for d2,n2,i2 in _linked(sym) if (d2,n2) not in done})
        syms.append(_local(sym))
    if not done: return s
    if '<defs>' not in s: s=re.sub(r'(<svg\b[^>]*>)', r'\1<defs></defs>', s, count=1)
    return _local(s).replace('<defs>','<defs>'+''.join(syms),1)
def st(w=7,c=B): return f'fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
def svg(w,h,body,bg=True,white=False):
    g='<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe8f1"/><stop offset="1" stop-color="#f5f7f9"/></linearGradient>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{SH}{AH}{g}</defs>'+(f'<rect width="{w}" height="{h}" fill="url(#bg)"/>' if bg else (f'<rect width="{w}" height="{h}" fill="#fff"/>' if white else ''))+body+'</svg>'
def save_webp(png,out):
    """Save a rendered PNG as WebP: with its transparency if it has any (icon images), otherwise as RGB."""
    im=Image.open(png)
    if 'A' in im.getbands() and im.getchannel('A').getextrema()[0]<255: im.save(out,'WEBP',quality=88,method=6)
    else: im.convert('RGB').save(out,'WEBP',quality=88,method=6)
def svg_to_png(src,dst):
    """Render an SVG file to PNG. Uses rsvg-convert when it is installed, otherwise librsvg through Python.
    Linked icons, parts and MDI icons are copied in first: rsvg-convert does not follow a link outside svg/."""
    import shutil
    raw=open(src).read()
    tmp=None
    if _HOUSE.search(raw) or _MDI.search(raw):
        tmp=dst+'.embed.svg'
        open(tmp,'w').write(embed_parts(raw))
        src=tmp
    try:
        if shutil.which('rsvg-convert'):
            subprocess.run(['rsvg-convert',src,'-o',dst],check=True); return
        try:
            import gi, cairo
            gi.require_version('Rsvg','2.0')
            from gi.repository import Rsvg
        except (ImportError, ValueError) as e:
            raise FileNotFoundError('Rendering needs rsvg-convert (package librsvg2-bin), or Python with gi, cairo and gir1.2-rsvg-2.0.') from e
        handle=Rsvg.Handle.new_from_file(src)
        ok,w,h=handle.get_intrinsic_size_in_pixels()
        if not ok or w<=0 or h<=0:
            dim=handle.get_dimensions(); w,h=dim.width,dim.height
        w,h=max(1,int(round(w))),max(1,int(round(h)))
        surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h)
        ctx=cairo.Context(surface)
        vp=Rsvg.Rectangle(); vp.x=0; vp.y=0; vp.width=w; vp.height=h
        handle.render_document(ctx,vp)
        surface.write_to_png(dst)
    finally:
        if tmp and os.path.isfile(tmp): os.remove(tmp)
def kept(name):
    """True if svg/<name>.svg exists. A page script never overwrites a drawing: its SVG may have been edited
    by hand. To draw it again from code, delete the SVG first; to render an edited SVG, use render-svg.py."""
    if os.path.exists(SVG+name+'.svg'):
        print(f'kept svg/{name}.svg (exists; delete it to draw it again from code)'); return True
    return False
def render(name,s,out):
    if kept(name): return
    open(SVG+name+'.svg','w').write(s); svg_to_png(SVG+name+'.svg',S+name+'.png')
    save_webp(S+name+'.png',out)
def t(x,y,s,fs,col=B,bold=False,anchor="middle",font=F):
    return f'<text x="{x:.1f}" y="{y:.1f}" {font} font-size="{fs}"{" font-weight=\"bold\"" if bold else ""} fill="{col}" text-anchor="{anchor}">{s.replace("&","&amp;")}</text>'
def lines_text(x,ys,lines,fs,col=B,bold=False,anchor="middle",font=F,_t=t):
    """Several lines as one <text>, a <tspan> per line with its own x and y (the baselines ys): one text to edit,
    in the editor's text box. One line is a plain <text>."""
    if len(lines)==1: return _t(x,ys[0],lines[0],fs,col,bold,anchor,font)
    spans=''.join(f'<tspan x="{x:.1f}" y="{y:.1f}">{l.replace("&","&amp;")}</tspan>' for y,l in zip(ys,lines))
    return _t(x,ys[0],'',fs,col,bold,anchor,font).replace('></text>','>'+spans+'</text>')
def tl(x,y,lines,fs,col=B,bold=False,anchor="middle",lh=1.2):
    return lines_text(x,[y+(i-(len(lines)-1)/2)*fs*lh+fs*.35 for i in range(len(lines))],lines,fs,col,bold,anchor)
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
    """A straight arrow from x1 y1 to x2 y2, with the arrow head marker."""
    return curve(f'M{x1} {y1} L{x2} {y2}',c,w)
def big_arrow(x1,y1,x2,y2,c=R,w=ARROW_HD,hl=None,hw=None):
    """A bold arrow from x1 y1 to its tip at x2 y2: a round-ended line w wide with the arrow head marker (lib.HEAD),
    like lib.arrow and without a shadow (a filter on a straight line would hide it). The marker is 2*w long; the line stops w/2 short of x2 y2, so that the head's round end
    reaches the tip. hl and hw (the size of an earlier solid head) change nothing."""
    L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L
    return f'<path d="M{_n(x1)} {_n(y1)} L{_n(x2-ux*w/2)} {_n(y2-uy*w/2)}" {st(w,c)} {HEAD}/>'
def cycle_arrow(cx,cy,r,a0,a1,c=R,w=ARROW_ST):
    """A circular arrow, clockwise from angle a0 to a1 (degrees, 0 = right, 90 = down), with the arrow head marker at
    its end. The Feedback stage of Minimum Viable Product and the Revisit stages of Definition of Done and Ready."""
    pt=lambda a:f'{_n(cx+r*math.cos(math.radians(a)))} {_n(cy+r*math.sin(math.radians(a)))}'
    return curve(f'M{pt(a0)} A{r} {r} 0 {int((a1-a0)%360>180)} 1 {pt(a1)}',c,w)
def curve(d,c=B,w=7):
    """A line along the path d (curves too) with the arrow head marker at its end, turned to the line's direction."""
    return f'<path d="{d}" {st(w,c)} {HEAD}/>'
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
    """A person with the head's centre at x y (the MDI account icon)."""
    return part('account',x-36*s,y-36*s,72*s,72*s,c)
def spark(x,y,w,h,vals,c,mark=None):
    n=len(vals); pts=' '.join(f'{x+w*i/(n-1):.0f},{y+h-h*v:.0f}' for i,v in enumerate(vals))
    o=f'<polyline points="{pts}" {st(5,c)}/>'
    if mark is not None:
        mx=x+w*mark/(n-1); o=f'<path d="M{mx:.0f} {y-6} V{y+h+6}" stroke="{B}" stroke-width="3" stroke-dasharray="8 6"/>'+o
    return o
def cross(x,y,s=1,c="#fff",w=6): return f'<path d="M{x-10*s:.0f} {y-10*s:.0f} L{x+10*s:.0f} {y+10*s:.0f} M{x+10*s:.0f} {y-10*s:.0f} L{x-10*s:.0f} {y+10*s:.0f}" {st(w,c)}/>'
def ok(x,y,r=16,c=G):
    """A circle with a white check mark, centre x y, radius r (the MDI check-circle icon)."""
    if r<12: return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'+check(x,y,r/28,"#fff",3)  # too small: keep the mark 3 wide
    return part('check-circle-solid',x-r,y-r,2*r,2*r,c)
def bad(x,y,r=16,c=P):
    """A circle with a white cross, centre x y, radius r (the MDI close-circle icon)."""
    if r<12: return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'+cross(x,y,r/24,"#fff",3)  # too small: keep the cross 3 wide
    return part('xmark-circle-solid',x-r,y-r,2*r,2*r,c)
def contract(x,y,s=1,seal=True):
    w,h=160*s,210*s
    o=f'<g filter="url(#sh)"><path d="M{x} {y} H{x+w-34*s:.0f} L{x+w:.0f} {y+34*s:.0f} V{y+h:.0f} H{x}Z" fill="#fff"/></g><path d="M{x+w-34*s:.0f} {y} V{y+34*s:.0f} H{x+w:.0f}" fill="#e3e9f0"/>'
    o+=t(x+w/2,y+58*s,"API",30*s,B,True)
    o+=''.join(f'<rect x="{x+22*s:.0f}" y="{y+(80+k*22)*s:.0f}" width="{[110,90,116,70][k]*s:.0f}" height="{9*s:.0f}" rx="4" fill="#9aa7b5"/>' for k in range(4))
    if seal: o+=f'<circle cx="{x+w-30*s:.0f}" cy="{y+h-30*s:.0f}" r="{24*s:.0f}" fill="{G}"/>'+check(x+w-30*s,y+h-30*s,.8*s,"#fff",5*s)
    return o
def badge(x,y,m,c,path,desc,fs=18):
    return f'<rect x="{x}" y="{y}" width="560" height="52" rx="8" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="2"/><rect x="{x+8}" y="{y+8}" width="100" height="36" rx="6" fill="{c}"/>'+t(x+58,y+33,m,fs,"#fff",True)+t(x+124,y+33,path,fs,B,True,"start",M)+t(x+548,y+33,desc,15,"#5d7a99",False,"end")
def laptop(x,y,c=B):
    """A laptop whose screen is 120 wide with its top left corner at x y: the laptop (lib.open_laptop)."""
    return open_laptop(x+60,y+40,2/3,c)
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
def paper(x,y,w=120,c="#4f6f96"):
    """A sheet of paper with a report on it (svg/icons/paper-sheet.svg), w wide and w*4/3 high with its top left corner
    at x y, with a shadow; c is the colour of its title."""
    return f'<g filter="url(#sh)">'+part('paper-sheet',x,y,w,w*4/3,c)+'</g>'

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
    """A group of people in colour c, where three overlapping people used to stand around x y
    (the MDI account-multiple icon)."""
    return part('group',x-50.3*s,y-7.6*s,100.6*s,79.2*s,c)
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
    """A sticky note w by h at x y, turned r degrees, with 0, 2 or 3 white lines (the sticky-note icons)."""
    if lines==1: lines=2
    return sticky(x+w/2,y+h/2,c,r,lines,w,h,ink="#fff",ink_op=.7)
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
def mag(x,y,r=40,c=B):
    """A magnifying glass with the lens centre at x y and lens radius r (the MDI magnify icon).
    The lens has no fill."""
    u=r/8
    return part('search',x-11*u,y-11*u,24*u,24*u,c)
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
    """A question mark without a circle, with x y on its stem and the dot at y+38*s (the MDI help icon)."""
    return part('question-mark',x-27.5*s,y-55.5*s,57*s,100.5*s,c)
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
def fire(x,y,s=1,c=R,core=Y):
    """A flame, the MDI fire icon, about 100*s wide with the tip at y-70*s:
    the outer flame and lines in colour c, the inner flame in core."""
    u=6.4*s
    return part('fire-flame',x-12*u,y-70*s-3*u,24*u,24*u,c,core)
def gauge(x,y,r,frac,c=G,track="#d5dde6",needle=B):
    """A gauge, as on the Accelerate metrics blog header: a half ring of radius r with its centre at x y (the flat side
    down), filled in c from the left up to frac (0 to 1) over a grey track, the fill round at the start and flat at frac, and a needle in needle pointing at frac,
    .75 of r long, with a round hub. The ring is .22*r thick. It reaches r above y and .11*r below it."""
    a=math.pi*(1-frac); ex=x+r*.75*math.cos(a); ey=y-r*.75*math.sin(a)
    return (f'<path d="M{_n(x-r)} {_n(y)} A{_n(r)} {_n(r)} 0 0 1 {_n(x+r)} {_n(y)}" {st(r*.22,track)}/>'
            f'<path d="M{_n(x-r)} {_n(y)} A{_n(r)} {_n(r)} 0 0 1 {x+r*math.cos(a):.0f} {y-r*math.sin(a):.0f}" fill="none" stroke="{c}" stroke-width="{_n(r*.22)}"/>'
            f'<circle cx="{_n(x-r)}" cy="{_n(y)}" r="{_n(r*.11)}" fill="{c}"/>'   # a round start, and a flat end at frac
            +(f'<circle cx="{_n(x+r)}" cy="{_n(y)}" r="{_n(r*.11)}" fill="{c}"/>' if frac>=.999 else '')+   # round when full
            f'<path d="M{_n(x)} {_n(y)} L{ex:.0f} {ey:.0f}" {st(r*.1,needle)}/><circle cx="{_n(x)}" cy="{_n(y)}" r="{r*.12:.0f}" fill="{needle}"/>')
def gauge_tile(x,y,frac,c=G,w=300,h=210):
    """A gauge on a white tile with a shadow, as on the Accelerate metrics blog header: the tile w by h with its top
    left at x y, the gauge (lib.gauge) of radius w/3 centred across it, its hub at 160/210 of the tile's height."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" filter="url(#sh)"/>'
            +gauge(x+w/2,y+h*160/210,w/3,frac,c))
def fire_alert(x,top,bottom,c=R):
    """A flame with an exclamation mark (the MDI fire-alert icon): the flame from top to bottom, centred on x, the mark
    to its right. The flame is 18 of the icon's 24 units tall, its middle 2 units left of the icon's centre."""
    u=(bottom-top)/18
    return icon('fire-alert',x+2*u,(top+bottom)/2,24*u,c)
def map_marker(x,y,s=1,c=B):
    """The MDI map-marker, 120*s wide, with a drop shadow and the tip at y+80*s."""
    w=120*s
    tip=y+80*s
    return '<g filter="url(#sh)">'+part('map-marker',x-w/2,tip-w*22/24,w,w,c)+'</g>'
def lightbulb(x,y,s=1,c="#d9a400"):
    """A light bulb, the MDI lightbulb icon, in colour c, with the centre of its glass at x y
    and the glass about 65*s wide."""
    u=5.4*s
    return part('light-bulb',x-12*u,y-8.6*u,24*u,24*u,c)
def _cog(cx,cy,scale,c):
    w=24*scale
    return part('cog',cx-w/2,cy-w/2,w,w,c)
def cogs(x,y,s=1):
    """Three cogs in their own colours, orange, green and blue, around x y (the MDI cog icon)."""
    return _cog(x-20*s,y+5*s,3.96*s,R)+_cog(x+35*s,y-35*s,2.97*s,G)+_cog(x+28*s,y+35*s,2.38*s,B)
def cogs_mono(x,y,s=1,c=B):
    """Two cogs in colour c, the large one (radius 50*s) centred at x y and a small one up to its right
    (the MDI cog icon). cogs() draws three in fixed colours."""
    return _cog(x,y,50*s/10.5,c)+_cog(x+62*s,y-48*s,28*s/10.5,c)

def sticky(cx,cy,c=Y,r=0,lines=3,w=100,h=84,op=None,ink="#000",ink_op=.28,shadow=True,border=None,bw=2):
    """A sticky note w wide centred at cx cy, turned r degrees, with 0, 2, 3 or 4 lines of writing and a shadow
    (svg/icons/sticky-note.svg, sticky-note-two, sticky-note-four, sticky-note-blank). The lines are ink at
    ink_op (a dark shade by default; lib.note uses white at .7). op makes the whole note see-through.
    shadow=False leaves the shadow out; border gives it an outline bw wide in that colour.
    Every sticky has our shape, 100:84 (2026-12-27): its height is always .84 of w, and h is ignored, so a
    note is never square or stretched."""
    h=w*.84
    name={0:'sticky-note-blank',2:'sticky-note-two',3:'sticky-note',4:'sticky-note-four'}[lines]
    o=(f' opacity="{op}"' if op is not None else '')+(' filter="url(#sh)"' if shadow else '')
    b=f' stroke="{border}" stroke-width="{bw}"' if border else ''
    u=part(name,cx-w/2,cy-h/2,w,h,c,ink)[:-2]+f' fill-opacity="{ink_op}"{b}/>'
    return f'<g transform="rotate({_n(r)} {_n(cx)} {_n(cy)})"{o}>'+u+'</g>'
def idea_pile(cx=490,cy=500):
    """A pile of ideas, the part svg/parts/idea-pile.svg: sticky notes in the standard size heaped in a light circle of
    radius 315 centred at cx cy, with the standard pencil on top. The header of 10 for 10, Affinity Mapping and Backlog
    Refinement. A part of its own (2026-12-28), so that one edit changes it in all three."""
    return f'<use href="parts/idea-pile.svg#idea-pile" x="{_n(cx-320)}" y="{_n(cy-320)}" width="640" height="640"/>'
SEATS=(470,640,800,960,1130)            # the seats at the meeting table (lib.team_table), from left to right
def team_table(people,y=712,w=150,back=None):
    """People at a meeting table, as on Blameless Postmortem: people is a list of (seat, colour), seat an index in
    SEATS; each is the user icon w wide, centred at y, behind a brown table. back fills each person's shape
    in that colour, to hide what stands behind them."""
    o=''
    for k,c in people:
        x=SEATS[k]
        if back: o+=(f'<g transform="translate({_n(x-w/2)} {_n(y-w/2)}) scale({w/24:.4f})" fill="{back}">'
                     '<circle cx="12" cy="8" r="4.6"/><rect x="8.4" y="8" width="7.2" height="5"/><path d="M4.4 20.6V19C4.4 14.8 7.8 11.4 12 11.4C16.2 11.4 19.6 14.8 19.6 19V20.6Z"/></g>')
        o+=icon('user',x,y,w,c)
    return o+'<g filter="url(#sh)"><path d="M370 792 H1230 L1290 832 H310Z" fill="#8a5a3d"/></g>'
def votes(x,y,n,r=6,gap=15,per=4,c=R):
    """n voting dots in rows of per, the first row starting at x y and further rows above it."""
    return ''.join(f'<circle cx="{_n(x+(k%per)*gap)}" cy="{_n(y-(k//per)*gap)}" r="{r}" fill="{c}" stroke="#fff" stroke-width="{r/3:.1f}"/>' for k in range(n))
def pencil(x,y,a=0,s=PENCIL,c=B,f='#fff'):
    """A pencil about 200*s long with its point at x y, pointing at angle a (degrees, 0 = right, 90 = down), in colour c, filled with f
    (the MDI pencil icon, which points down to the left at 135 degrees: it is turned by a-135
    around its point)."""
    u=9*s
    return (f'<g transform="rotate({_n(a-135)} {_n(x)} {_n(y)})">'+part('edit-pencil',x-4.1*u,y-20.2*u,24*u,24*u,c,f)+'</g>')

def timer(x,y,minutes,r=40):
    """A timer for 1, 2, 5, 8, 10, 15, 25, 30 or 60 minutes (svg/icons/timer-<minutes>.svg), centred at x y with radius r, with a shadow."""
    return f'<g filter="url(#sh)">'+part(f'timer-{minutes}',x-r,y-r,2*r,2*r,B)+'</g>'

def icon(name,x,y,w=72,c=B):
    """An icon, w wide and centred at x y, in colour c: a house icon from svg/icons/<name>.svg, or an
    MDI icon from vendor/mdi-svg."""
    return part(name,x-w/2,y-w/2,w,w,c)

def rocket_part(x,y,s=1,c=R):
    """A rocket in lines, pointing up, in a box 76*s by 84*s centred at x y with the nose at y-50*s
    (the MDI rocket icon). c is its colour. lib.rocket draws a filled one."""
    return part('rocket',x-38*s,y-42*s,76*s,76*s,c)
def open_laptop(x,y,s=1,c=B,screen="#e3e9f0",base=None,shadow=False):
    """An open laptop in the box of an earlier laptop part: its lid was 180*s wide, centred at x y, and its base ended
    78*s below that. It is now the laptop (the MDI laptop icon), its screen .82 times as wide as that lid and
    its base ending at the same place; lines in c, the screen filled with screen. base and shadow change nothing."""
    u=.82*180*s/17.6   # the part keeps the box of the earlier Iconoir laptop: its screen is 17.6 of 24 units wide, centred on x, the base at 22 units
    return part('laptop',x-12*u,y+78*s-22*u,24*u,24*u,c,screen)
def question_circle(x,y,r,c=B):
    """A circle with a white question mark, centre x y, radius r (the MDI help-circle icon)."""
    return part('help-circle-solid',x-r,y-r,2*r,2*r,c)
def plus_circle(x,y,r,c=G):
    """A circle with a white plus, centre x y, radius r (the MDI plus-circle icon)."""
    return part('plus-circle-solid',x-r,y-r,2*r,2*r,c)
def excl(x,y,r,c=P):
    """A circle with a white exclamation mark, centre x y, radius r (the MDI alert-circle icon)."""
    return part('warning-circle-solid',x-r,y-r,2*r,2*r,c)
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
def pbox(x,y,w,h,d,front=OR,side="#e8945c",top="#ffd2b3",star=True,feat=True,art="sketch"):
    """3D product box: front w x h at (x,y), depth d up-right. art="icon" shows the smartphone-device on the
    front instead of the sketched phone."""
    o=f'<g filter="url(#sh)"><path d="M{x} {y} L{x+d} {y-d*.6:.0f} H{x+w+d} L{x+w} {y}Z" fill="{top}"/><path d="M{x+w} {y} L{x+w+d} {y-d*.6:.0f} V{y+h-d*.6:.0f} L{x+w} {y+h}Z" fill="{side}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{front}"/></g>'
    o+=f'<rect x="{x+w*.12:.0f}" y="{y+h*.08:.0f}" width="{w*.76:.0f}" height="{h*.11:.0f}" rx="{h*.03:.0f}" fill="#fff"/><rect x="{x+w*.2:.0f}" y="{y+h*.24:.0f}" width="{w*.6:.0f}" height="{h*.05:.0f}" rx="{h*.025:.0f}" fill="#fff" opacity=".75"/>'
    o+=f'<rect x="{x+w*.15:.0f}" y="{y+h*.38:.0f}" width="{w*.7:.0f}" height="{h*.4:.0f}" rx="{w*.04:.0f}" fill="#fff" opacity=".9"/>'+(icon('smartphone-device',x+w/2,y+h*.58,h*.5,B) if art=="icon" else sketch("phone",x+w*.15,y+h*.38,w*.7,h*.4,B,max(3,w/45)))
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
    """A cog of radius r in colour c, centred at x y. With 9 teeth it links to the MDI cog icon,
    whose hole is cut out; other numbers of teeth are drawn in place, with a hole
    in colour hole."""
    if n==9: return part('settings-filled',x-1.03*r,y-1.03*r,2.06*r,2.06*r,c)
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
def allowed_text(x,y,s,*a,**k):
    """The one way past the guard: text the user asked for in a drawing, such as the percentages and version numbers
    of Canary Release (asked for on 2026-12-25). Same arguments as t."""
    return _t(x,y,s,*a,**k)
_FONTS={}
def text_width(s,fs,bold=False):
    """The width of s in DejaVu Sans at size fs, measured with the font itself."""
    if bold not in _FONTS:
        from PIL import ImageFont
        f=subprocess.run(['fc-match','-f','%{file}','DejaVu Sans:bold' if bold else 'DejaVu Sans'],capture_output=True,text=True).stdout
        _FONTS[bold]=ImageFont.truetype(f,100)
    return _FONTS[bold].getlength(s)*fs/100
def wrap(s,width,fs,bold=False):
    """Split s into lines that fit width at font size fs (DejaVu Sans, measured: lib.text_width)."""
    out=[]; cur=''
    for w in s.split():
        if cur and text_width(cur+' '+w,fs,bold)>width: out.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    return out+([cur] if cur else [])
def allowed_lines(x,y,lines,fs,col=B,bold=False,anchor="middle",lh=1.25):
    """Several lines of allowed text (see allowed_text), centred as a block on y."""
    return lines_text(x,[y+(i-(len(lines)-1)/2)*fs*lh+fs*.35 for i in range(len(lines))],lines,fs,col,bold,anchor)
def allowed_para(x,y,s,width,fs,col=B,bold=False,lh=1.3,font=None,anchor="start"):
    """Allowed text (see allowed_text) wrapped to width, from baseline y down: for the paragraphs of templates."""
    ls=wrap(s,width,fs,bold)
    return lines_text(x,[y+i*fs*lh for i in range(len(ls))],ls,fs,col,bold,anchor,font or F) if ls else ''
def text_sticky(cx,cy,c,s,w=NOTE,fs=None,r=0,col="#1f2d3d",shadow=True):
    """One of our sticky notes (100:84, no lines) with the words s written on it, wrapped to fit: for the examples and
    templates whose words are their content."""
    fs=fs or w*.13
    words=allowed_lines(cx,cy,wrap(s,w*.84,fs),fs,col)
    return sticky(cx,cy,c,r,0,w,shadow=shadow)+(f'<g transform="rotate({_n(r)} {_n(cx)} {_n(cy)})">{words}</g>' if r else words)
def fit_sticky(cx,cy,c,s,w=NOTE,fs=None,r=0,col="#1f2d3d",shadow=True):
    """text_sticky with the largest font size, up to fs (default w*.13), at which the words fit on the note."""
    fs=fs or w*.13
    while fs>3 and (len(wrap(s,w*.84,fs))*fs*1.25>w*.84*.84 or max(text_width(l,fs) for l in wrap(s,w*.84,fs))>w*.88): fs*=.94
    return text_sticky(cx,cy,c,s,w,fs,r,col,shadow)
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
    if kept('st_'+name): return
    big=svg(1200,1060,body,bg=False).replace('viewBox="0 0 1200 1060"','viewBox="-400 -400 1200 1060"')
    tmp=S+'fit_'+name; open(tmp+'.svg','w').write(embed_parts(big))
    svg_to_png(tmp+'.svg',tmp+'.png')
    x0,y0,x1,y1=Image.open(tmp+'.png').getchannel('A').point(lambda a:255 if a>8 else 0).getbbox()
    x0-=400; x1-=400; y0-=400; y1-=400
    sc=min(1,(400-2*margin)/(x1-x0),(260-2*margin)/(y1-y0))
    cx,cy=(x0+x1)/2,(y0+y1)/2
    stage(name,f'<g transform="translate(200 130) scale({sc:.3f}) translate({-cx:.1f} {-cy:.1f})">{body}</g>')
def panel(name,body,w=1200,h=800,white=True): render('pn_'+name,svg(w,h,body,bg=not white,white=white),f'static/images/{name}.webp')
def header(name,body): render('hd_'+name,svg(1600,1000,body),f'static/images/{name}.webp')
def icon_disc(x,y,name=None,c=B,body=None):
    """An icon on a white disc with a shadow, centred at x y, in the standard size: the part name in colour c, or body,
    a drawing made for a box DISC_W wide centred at x y."""
    return (f'<g><g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{DISC_R}" fill="#fff"/></g>'
            +(body if body is not None else icon(name,x,y,DISC_W,c))+'</g>')   # one group: the disc and its icon move together
def element_icon(image,light,name=None,c=B,body=None):
    """An element icon image (svg/ic_<image>.svg): the part name in colour c, or body, a drawing made for a box ICON_W
    wide centred at 120 120, on a light circle, on a transparent background, in the standard size."""
    icon_image(image,f'<circle cx="120" cy="120" r="{ICON_R}" fill="{light}"/>'+(body if body is not None else icon(name,120,120,ICON_W,c)))
def icon_image(name,body,size=240):
    """A square icon image on a transparent background (svg/ic_<name>.svg), such as the element icons of a page."""
    render('ic_'+name,svg(size,size,body,bg=False),f'static/images/{name}.webp')
def safe(body,s=1.0,cx=800,cy=500):
    return f'<g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">{body}</g>'

def pcard(x,y,w,h,c,rot=0,back=False):
    cx,cy=x+w/2,y+h/2
    o=f'<g transform="rotate({rot} {cx:.0f} {cy:.0f})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.1:.0f}" fill="{"#fff" if not back else c}"/></g>'
    if back: o+=f'<rect x="{x+w*.1:.0f}" y="{y+w*.1:.0f}" width="{w*.8:.0f}" height="{h-w*.2:.0f}" rx="{w*.06:.0f}" fill="none" stroke="#fff" stroke-width="{max(2,w/30):.0f}" opacity=".6"/>'
    else: o+=f'<rect x="{x+w*.12:.0f}" y="{y+w*.12:.0f}" width="{w*.76:.0f}" height="{h-w*.24:.0f}" rx="{w*.06:.0f}" fill="{c}"/>'
    return o+'</g>'

def flag_pole(x,y,w=120,c=B,fill=G):
    """The triangle flag (the MDI flag-triangle icon), w wide, with the foot of its pole at x y and the flag in fill
    (fill="none" for lines only)."""
    return icon('triangle-flag',x+w/6,y-w*.375,w,c)
def chart_area(x0,y0,x1,y1,cols=10,rows=5,w=8,ticks=False):
    """The empty chart of Burndown and Burnup Chart: a light grid of cols by rows and the two axes, from x0 y0 (top left)
    to x1 y1 (bottom right). ticks adds short bars in place of the numbers: at the top and bottom of the y axis and at each
    column on the x axis."""
    o=''.join(f'<path d="M{_n(x0+(x1-x0)*k/cols)} {y0} V{y1}" stroke="#e3e9f0" stroke-width="{w/3:.1f}"/>' for k in range(1,cols+1))
    o+=''.join(f'<path d="M{x0} {_n(y0+(y1-y0)*k/rows)} H{x1}" stroke="#e3e9f0" stroke-width="{w/3:.1f}"/>' for k in range(rows))
    if ticks:
        o+=''.join(f'<path d="M{x0-w*2.6:.0f} {yy} H{x0-w*1.2:.0f}" {st(w*.8,"#9fb0c3")}/>' for yy in (y0,y1))
        o+=''.join(f'<path d="M{_n(x0+(x1-x0)*(k+.5)/cols)} {y1+w*1.4:.0f} V{y1+w*2.8:.0f}" {st(w*.8,"#9fb0c3")}/>' for k in range(cols))
    return o+f'<path d="M{x0} {y0-w} V{y1} H{x1+w}" {st(w,B)}/>'
def chart_line(pts,c=R,w=8,dots=True,dash=None):
    """A line through pts in colour c, with white dots at the points, or dashed (dash, such as "16 12") without dots."""
    d='M'+' L'.join(f'{_n(x)} {_n(y)}' for x,y in pts)
    o=f'<path d="{d}" {st(w,c)}'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
    if dots and not dash: o+=''.join(f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{w*1.05:.1f}" fill="#fff" stroke="{c}" stroke-width="{w*.6:.1f}"/>' for x,y in pts)
    return o

# Deployments (Blue Green Deployments, Canary Release): a router that sends traffic to environments.
ENV_BLUE,ENV_GREEN,ENV_RED="#2b8fd6",G,"#c2410c"
ENV_LIGHT={ENV_BLUE:"#ddeffa",ENV_GREEN:"#e6f4d9",ENV_RED:"#fde0d6"}
def router(x,y,s=1):
    """The router: white arrows left and right on a dark rounded square."""
    w=96*s
    return (f'<g filter="url(#sh)"><rect x="{_n(x-w/2)}" y="{_n(y-w*.42)}" width="{_n(w)}" height="{_n(w*.84)}" rx="{_n(12*s)}" fill="{B}"/></g>'
            f'<g transform="rotate(90 {_n(x)} {_n(y)})">'+icon('data-transfer-both',x,y,64*s,'#fff')+'</g>')
def environment(x,y,c,s=1,label=None):
    """An environment: a white card with a border in its colour and the server in it. label (a version number,
    on Canary Release) puts the server higher and the label under it."""
    w,h=150*s,112*s
    card_=f'<g filter="url(#sh)"><rect x="{_n(x-w/2)}" y="{_n(y-h/2)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(12*s)}" fill="#fff" stroke="{c}" stroke-width="{_n(6*s)}"/></g>'
    if label is None: return card_+icon('server',x,y,76*s,c)
    return card_+icon('server',x,y-15*s,58*s,c)+allowed_text(x,y+38*s,label,round(28*s),c,True)
def share(x,y,label,c,s=1):
    """A share of the traffic, such as 5%, on a white pill with a shadow, centred at x y."""
    w,h=(30+17*len(label))*s,34*s
    return f'<g filter="url(#sh)"><rect x="{_n(x-w/2)}" y="{_n(y-h/2)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(h/2)}" fill="#fff"/></g>'+allowed_text(x,y+8.5*s,label,round(24*s),c,True)
def disc_badge(name,x,y,r,c):
    """A solid circle icon (such as check-circle-solid) of radius r at x y, on a white disc with a shadow, 3 wider.
    A badge on something (a card, a server, a chart) is always the standard size: r=BADGE in a header or panel,
    r=BADGE_ST in a stage. A round icon that is a main item of its own (an option, a step in a row of icon discs)
    is sized with the drawing instead."""
    return f'<g><g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r+3)}" fill="#fff"/></g>'+part(name,x-r,y-r,2*r,2*r,c)+'</g>'
def link(x1,y1,x2,y2,c,w=8):
    """A live connection: a solid line in colour c."""
    return f'<path d="M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def link_idle(x1,y1,x2,y2,w=6):
    """A connection without traffic: a grey dotted line."""
    return f'<path d="M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}" fill="none" stroke="#a3b1c0" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="1 {w*2.2:.0f}"/>'
