import subprocess, math
import os, tempfile
import os,sys
OUTS=['static/downloads/aeiou-empathy-map.pdf', 'static/images/aeiou-empathy-map-printable.webp']
for _p in OUTS:                                  # never overwrite: delete the files first to draw them again
    if os.path.exists(_p): print(f'kept {_p} (exists; delete it to draw it again)'); sys.exit(0)
S=os.path.join(tempfile.gettempdir(),'opl-drawing')+os.sep; os.makedirs(S,exist_ok=True)
W,H=842,595; K="#000"; F='font-family="DejaVu Sans"'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>']
o.append(f'<text x="28" y="44" {F} font-size="20" font-weight="bold" fill="{K}">AEIOU empathy map</text>')
for n,x,w in [("Person observed",290,230),("Date",540,120),("Researcher",680,134)]:
    o.append(f'<text x="{x}" y="44" {F} font-size="10" fill="#444">{n}:</text><line x1="{x+len(n)*5.7+12}" y1="46" x2="{x+w}" y2="46" stroke="{K}" stroke-width=".7"/>')
top,bot=66,H-46
for i,(n,q) in enumerate([("Pains","What frustrates them, or gets in the way?"),("Goal","What are they trying to achieve?")]):
    y=top+i*((bot-top)/2+4); h=(bot-top)/2-4
    o.append(f'<rect x="28" y="{y}" width="200" height="{h}" rx="10" fill="none" stroke="{K}" stroke-width="1.2"/><text x="42" y="{y+24}" {F} font-size="14" font-weight="bold" fill="{K}">{n}</text><text x="42" y="{y+40}" {F} font-size="7.5" font-style="italic" fill="#444">{q}</text>')
x0,x1=244,W-28; cx,cy=(x0+x1)/2+10,(top+bot)/2; r=68
o.append(f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{bot-top}" rx="10" fill="none" stroke="{K}" stroke-width="1.2"/>')
d='stroke="#000" stroke-width="2" stroke-dasharray="9 6" stroke-linecap="round"'
for ex,ey in [(x0+12,top+12),(x1-12,top+12),(x0+12,bot-12),(x1-12,bot-12)]:
    a=math.atan2(ey-cy,ex-cx); sx,sy=cx+math.cos(a)*(r+16),cy+math.sin(a)*(r+16)
    o.append(f'<line x1="{sx:.0f}" y1="{sy:.0f}" x2="{ex}" y2="{ey}" {d}/>')
o.append(f'<line x1="{cx+r+30}" y1="{cy}" x2="{x1-12}" y2="{cy}" {d}/>')
# head facing right: ear on the left, eye, nose and mouth on the right
o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{K}" stroke-width="4"/><path d="M{cx-r+3} {cy-11} A13 13 0 1 0 {cx-r+3} {cy+11}" fill="#fff" stroke="{K}" stroke-width="4"/><circle cx="{cx+20}" cy="{cy-22}" r="5" fill="{K}"/>')
a1,a2=math.radians(-12),math.radians(14)
p1=(cx+r*math.cos(a1),cy+r*math.sin(a1)); p2=(cx+r*math.cos(a2),cy+r*math.sin(a2))
o.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{cx+r+16:.1f} {cy+8:.1f} L{p2[0]:.1f} {p2[1]:.1f}" fill="#fff" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>')
o.append(f'<path d="M{p1[0]-1.5:.1f} {p1[1]+3:.1f} L{p2[0]-1.5:.1f} {p2[1]-3:.1f}" stroke="#fff" stroke-width="5"/>')
o.append(f'<path d="M{cx+r*.84:.1f} {cy+r*.38:.1f} L{cx+r*.5:.1f} {cy+r*.38:.1f}" stroke="{K}" stroke-width="4" stroke-linecap="round"/>')
lab=lambda x,y,n,q: f'<text x="{x}" y="{y}" {F} font-size="14" font-weight="bold" fill="{K}" text-anchor="middle">{n}</text><text x="{x}" y="{y+14}" {F} font-size="8" font-style="italic" fill="#444" text-anchor="middle">{q}</text>'
o+= [lab(cx,top+34,"Environment","Where does it happen? What is the setting like?"),
     lab(cx,bot-28,"Users","Who is involved? Their roles and behaviour"),
     lab(x0+86,cy-4,"Activities","What are they doing"),f'<text x="{x0+86}" y="{cy+20}" {F} font-size="8" font-style="italic" fill="#444" text-anchor="middle">to reach their goal?</text>',
     lab(x1-78,cy-62,"Interactions","With whom or what, and how?"),
     lab(x1-78,cy+50,"Objects","Which things are used?")]
o.append(f'<text x="28" y="{H-30}" {F} font-size="8" fill="#555">Write what you observe in the area where it fits. Add the pains and the goal you notice on the left.</text>')
o.append(f'<text x="{W-28}" y="{H-16}" {F} font-size="8" fill="#555" text-anchor="end">Open Practice Library · openpracticelibrary.com/practice/aeiou-observation-framework · CC BY 4.0</text></svg>')
open(S+'pdfE.svg','w').write(''.join(o))
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/aeiou-empathy-map.pdf',S+'pdfE.svg'],check=True)
subprocess.run(['rsvg-convert','-w','1400',S+'pdfE.svg','-o',S+'pdfE.png'],check=True)
from PIL import Image; Image.open(S+'pdfE.png').convert('RGB').save('static/images/aeiou-empathy-map-printable.webp',quality=88,method=6)
print('ok')
