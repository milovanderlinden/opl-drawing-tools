# Printable Lean Canvas: static/downloads/lean-canvas.pdf (A4 landscape, black and white, also fits A3)
# and a preview static/images/lean-canvas-printable.webp. Icons as in nt_lc.py. Run from the website root.
import os,subprocess,tempfile
import os,sys
OUTS=['static/downloads/lean-canvas.pdf', 'static/images/lean-canvas-printable.webp']
for _p in OUTS:                                  # never overwrite: delete the files first to draw them again
    if os.path.exists(_p): print(f'kept {_p} (exists; delete it to draw it again)'); sys.exit(0)
__lc=os.path.join(os.path.dirname(os.path.abspath(__file__)),'nt_lc.py')
exec(compile(open(__lc).read().split('# header:')[0],__lc,'exec'))   # icon shapes only
S=os.path.join(tempfile.gettempdir(),'opl-drawing')+os.sep; os.makedirs(S,exist_ok=True)
W,H=842,595; K="#000"; F='font-family="DejaVu Sans"'
X0,X1,Y0,Y1=28,W-28,66,H-40; G=6
cw=(X1-X0-4*G)/5; BOT=Y0+(Y1-Y0)*.70; MID=(Y0+BOT)/2; hw=(X1-X0-G)/2
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>']
o.append(f'<text x="{X0}" y="44" {F} font-size="20" font-weight="bold" fill="{K}">Lean Canvas</text>')
for n,x,w in [("Product",230,260),("Date",510,110),("Version",640,174)]:
    o.append(f'<text x="{x}" y="44" {F} font-size="10" fill="#444">{n}:</text><line x1="{x+len(n)*5.7+12}" y1="46" x2="{x+w}" y2="46" stroke="{K}" stroke-width=".7"/>')
def box(x,y,w,h,n,name,q,icon,sub=None):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" fill="none" stroke="{K}" stroke-width="1.2"/>')
    o.append(f'<g transform="translate({x+w-20:.1f} {y+21:.1f}) scale(.26) translate(-50 -50)">{icon(50,50,1,K)}</g>')
    o.append(f'<circle cx="{x+17:.1f}" cy="{y+19:.1f}" r="9" fill="none" stroke="{K}" stroke-width="1.4"/><text x="{x+17:.1f}" y="{y+23:.1f}" {F} font-size="10.5" font-weight="bold" text-anchor="middle" fill="{K}">{n}</text>')
    names=name.split('|')                      # a long name wraps onto a second line, clear of the icon
    for k,line in enumerate(names): o.append(f'<text x="{x+32:.1f}" y="{y+23+k*14:.1f}" {F} font-size="10.5" font-weight="bold" fill="{K}">{line}</text>')
    for k,line in enumerate(q): o.append(f'<text x="{x+10:.1f}" y="{y+42+(len(names)-1)*14+k*10:.1f}" {F} font-size="7.5" font-style="italic" fill="#444">{line}</text>')
    if sub:
        sy=y+h*.62; o.append(f'<line x1="{x+10:.1f}" y1="{sy:.1f}" x2="{x+w-10:.1f}" y2="{sy:.1f}" stroke="#777" stroke-width=".8" stroke-dasharray="4 3"/>')
        o.append(f'<text x="{x+10:.1f}" y="{sy+16:.1f}" {F} font-size="9.5" font-weight="bold" fill="{K}">{sub[0]}</text>')
        for k,line in enumerate(sub[1]): o.append(f'<text x="{x+10:.1f}" y="{sy+29+k*10:.1f}" {F} font-size="7.5" font-style="italic" fill="#444">{line}</text>')
c=lambda i: X0+i*(cw+G)
box(c(0),Y0,cw,BOT-Y0,1,'Problem',['Your customers\u2019 top three','problems'],lock,('Existing alternatives',['How these problems are','solved today']))
box(c(1),Y0,cw,MID-Y0-G/2,4,'Solution',['A possible solution','for each problem'],key)
box(c(1),MID+G/2,cw,BOT-MID-G/2,8,'Key metrics',['The key numbers that tell','you how the business is doing'],bars)
box(c(2),Y0,cw,BOT-Y0,3,'Unique value|proposition',['A single, clear, compelling','message that says why you are','different and worth buying'],gift,('High-level concept',['Your X for Y analogy']))
box(c(3),Y0,cw,MID-Y0-G/2,9,'Unfair|advantage',['Something that cannot easily','be copied or bought'],wand)
box(c(4),Y0,cw,BOT-Y0,2,'Customers',['Your target customers','and users'],ppl,('Early adopters',['The characteristics of','your ideal customers']))
box(c(3),MID+G/2,cw,BOT-MID-G/2,5,'Channels',['Your path to customers'],arrows4)
box(X0,BOT+G,hw,Y1-BOT-G,7,'Cost structure',['Your fixed and variable costs'],tag)
box(X0+hw+G,BOT+G,hw,Y1-BOT-G,6,'Revenue streams',['Your sources of revenue'],dollar)
o.append(f'<text x="{X0}" y="{H-24}" {F} font-size="8" fill="#555">Fill in the boxes in the order of the numbers. Use short bullet points, and mark what you don\u2019t know yet as an assumption to test.</text>')
o.append(f'<text x="{X0}" y="{H-12}" {F} font-size="7" fill="#555">Lean Canvas by Ash Maurya, adapted from the Business Model Canvas (strategyzer.com), licensed under CC BY-SA 3.0.</text>')
o.append(f'<text x="{X1}" y="{H-12}" {F} font-size="7" fill="#555" text-anchor="end">Open Practice Library \u00b7 openpracticelibrary.com/practice/lean-canvas</text></svg>')
open(S+'pdf_lean-canvas.svg','w').write(''.join(o))
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/lean-canvas.pdf',S+'pdf_lean-canvas.svg'],check=True)
subprocess.run(['rsvg-convert','-w','1400',S+'pdf_lean-canvas.svg','-o',S+'pdf_lean-canvas.png'],check=True)
from PIL import Image; Image.open(S+'pdf_lean-canvas.png').convert('RGB').save('static/images/lean-canvas-printable.webp',quality=88,method=6)
print('ok')
