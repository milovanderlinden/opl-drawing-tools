# Business Priorities Exercise, the printable cards: the twelve priorities and four empty cards as standing cards,
# four on each A4 portrait page, with dashed lines to cut along. Each card has the dark blue band and the MDI symbol
# of the page's drawings (pages/nt_business-priorities-exercise.py), and its name below the symbol, because a printed
# card needs its word. The empty cards have only the band, for a priority of the group's own.
# Writes static/downloads/business-priorities-cards.pdf (4 pages) and the preview of page 1,
# static/images/business-priorities-cards-printable.webp. The page SVGs go to svg/pr_business-priorities-cards-<n>.svg.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
CARDS=[('Innovation','lightbulb'),('Culture Change','account-convert'),('Customer Satisfaction','emoticon-happy'),
       ('Improve|Product|Quality','check-decagram'),('Efficiency','speedometer'),('Operational Excellence','cog'),
       ('Revenue','cash'),('Business Growth','trending-up'),('Brand Perception','star-shooting'),
       ('Business Development','handshake'),('People','account-group'),('Competitive Advantage','podium-gold')]+[None]*4
PW,PH=2100,2970          # A4 portrait in tenths of a millimetre
MG=100                   # page margin, for printers that cannot print to the edge
CW,CH=(PW-2*MG)/2,(PH-2*MG)/2
CUT="#9aa9b8"; LINE="#c7d3df"
def words(name):
    """The name on one line, or on two when it is long; a | in the name sets the lines."""
    if '|' in name: return name.split('|')
    w=name.split()
    if len(name)<=12 or len(w)==1: return [name]
    k=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(' '.join(w[i:]))))
    return [' '.join(w[:k]),' '.join(w[k:])]
def pcard(x,y,c):
    """One standing card in the cell x y CW CH: a rounded card with a thin outline, the band, the symbol and the name."""
    i=40; cx,cw,ch=x+i,CW-2*i,CH-2*i; cy=y+i; rx=70; band=95
    o=f'<rect x="{_n(cx)}" y="{_n(cy)}" width="{_n(cw)}" height="{_n(ch)}" rx="{rx}" fill="#fff" stroke="{LINE}" stroke-width="5"/>'
    o+=(f'<path d="M{_n(cx)} {_n(cy+rx)} A{rx} {rx} 0 0 1 {_n(cx+rx)} {_n(cy)} H{_n(cx+cw-rx)} A{rx} {rx} 0 0 1 {_n(cx+cw)} {_n(cy+rx)} '
        f'V{_n(cy+band)} H{_n(cx)} Z" fill="{B}"/>')
    if c:
        name,sym=c; mx=x+CW/2
        o+=icon(sym,mx,cy+ch*.40,cw*.55,B)
        ls=words(name); fs=90   # one size on every card: the longest line, Satisfaction, fits
        for k,l in enumerate(ls):
            o+=allowed_text(mx,cy+ch*.76+k*fs*1.2-(len(ls)-1)*fs*.6,l,fs,B,True)   # a printed card needs its word
    return o
def cuts():
    """Dashed lines to cut along: around the four cards and between them."""
    d=f'M{MG} {MG} H{PW-MG} V{PH-MG} H{MG} Z M{PW/2} {MG} V{PH-MG} M{MG} {PH/2} H{PW-MG}'
    return f'<path d="{d}" fill="none" stroke="{CUT}" stroke-width="4" stroke-dasharray="30 22"/>'
pages=[]
for p in range(4):
    name=f'pr_business-priorities-cards-{p+1}'; pages.append(SVG+name+'.svg')
    if kept(name): continue
    body=f'<rect width="{PW}" height="{PH}" fill="#fff"/>'+cuts()
    for k,c in enumerate(CARDS[p*4:p*4+4]):
        body+=pcard(MG+(k%2)*CW,MG+(k//2)*CH,c)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 {PW} {PH}"><defs></defs>{body}</svg>'
    open(SVG+name+'.svg','w').write(s)
# the PDF and the preview: rsvg-convert renders the parts from a copy with them embedded
tmp=[]
for f in pages:
    t_=S+os.path.basename(f); open(t_,'w').write(embed_parts(open(f).read())); tmp.append(t_)
os.makedirs('static/downloads',exist_ok=True)
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/business-priorities-cards.pdf',*tmp],check=True)
subprocess.run(['rsvg-convert','-w','1000',tmp[0],'-o',S+'business-priorities-cards-printable.png'],check=True)
save_webp(S+'business-priorities-cards-printable.png','static/images/business-priorities-cards-printable.webp')
print('wrote static/downloads/business-priorities-cards.pdf and static/images/business-priorities-cards-printable.webp')
