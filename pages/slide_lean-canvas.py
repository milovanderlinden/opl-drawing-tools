# Sharper redraw of the original Lean Canvas slide (static/images/lean-canvas-slide.webp),
# with the words of the original. Optional argument: a logo image (PNG/SVG/WebP), e.g. the footer logo for the bottom-right corner.
import subprocess,sys,os
from PIL import Image
import os,sys
OUTS=['static/images/lean-canvas-slide.webp']
for _p in OUTS:                                  # never overwrite: delete the files first to draw them again
    if os.path.exists(_p): print(f'kept {_p} (exists; delete it to draw it again)'); sys.exit(0)
W,H=1600,900; BG="#257ec0"; RD="#e00"; INK="#111"
X0,Y0,X1,Y1=40,150,1560,820; BOT=610           # table edges; top of the bottom row
cols=[X0+(X1-X0)*k/5 for k in range(6)]; MID=(Y0+BOT)/2
cells=[ # (x0,y0,x1,y1,title,body)
 (cols[0],Y0,cols[1],BOT,'1. Problem:',['Top 3 problems']),
 (cols[1],Y0,cols[2],MID,'4. Solution:',['Top 3 features']),
 (cols[1],MID,cols[2],BOT,'8. Key Metrics',['Key activities','you measure']),
 (cols[2],Y0,cols[3],BOT,'3. Unique Value|Proposition',['Single, clear,','compelling','message that','states why you','are different and','worth buying']),
 (cols[3],Y0,cols[4],MID,'9. Unfair|Advantage',['Can\u2019t be easily','copied or','bought']),
 (cols[3],MID,cols[4],BOT,'5. Channels',['Path to','customer']),
 (cols[4],Y0,cols[5],BOT,'2. Target|Customer',['Target','customers']),
 (X0,BOT,(X0+X1)/2,Y1,'7. Cost Structure',['Customer Acquisition Costs, Distribution Costs,','Hosting, People']),
 ((X0+X1)/2,BOT,X1,Y1,'6. Revenue Streams',['Revenue Model, Lifetime Value,','Revenue, Gross Margin']),
]
F='font-family="Liberation Sans, Arial, Helvetica, sans-serif"'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>',
   f'<text x="50" y="100" {F} font-size="64" fill="#fff">Lean Canvas</text>']
for x0,y0,x1,y1,t,b in cells:
    o.append(f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1-x0:.0f}" height="{y1-y0:.0f}" fill="#fff" stroke="#555" stroke-width="3"/>')
    y=y0+44
    for line in t.split('|'):
        o.append(f'<text x="{x0+14:.0f}" y="{y:.0f}" {F} font-size="34" fill="{RD}">{line}</text>'); y+=40
    for line in b:
        o.append(f'<text x="{x0+14:.0f}" y="{y:.0f}" {F} font-size="34" fill="{INK}">{line}</text>'); y+=40
o.append('</svg>')
svg='/tmp/opl-drawing/lean-canvas-slide.svg'; png='/tmp/opl-drawing/lean-canvas-slide.png'
open(svg,'w').write(''.join(o)); subprocess.run(['rsvg-convert','-o',png,svg],check=True)
im=Image.open(png).convert('RGBA')
if len(sys.argv)>1:                              # place the logo, 46 px high, in the bottom-right margin
    lg=sys.argv[1]
    if lg.endswith('.svg'): subprocess.run(['rsvg-convert','-h','92','-o','/tmp/opl-drawing/logo.png',lg],check=True); lg='/tmp/opl-drawing/logo.png'
    L=Image.open(lg).convert('RGBA'); L=L.resize((round(L.width*40/L.height),40),Image.LANCZOS)
    from PIL import ImageDraw                    # white backing, like the footer logo in dark mode
    px,py=12,6; x=W-40-L.width-px; y=round((Y1+H)/2-L.height/2)
    ImageDraw.Draw(im).rounded_rectangle((x-px,y-py,x+L.width+px,y+L.height+py),radius=8,fill='#fff')
    im.alpha_composite(L,(x,y))
im.convert('RGB').save('static/images/lean-canvas-slide.webp','WEBP',quality=88,method=6); print('ok')
