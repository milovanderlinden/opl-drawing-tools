# The AEIOU empathy map for printing, black and white, A4 landscape: the head in profile in the middle (svg/parts/
# head-profile.svg, made from Iconoir's learning icon), the five AEIOU areas around it with the icons of the AEIOU
# Observation Framework (Iconoir running, city, multi-bubble, cube and group), and boxes for pains (Iconoir flash) and
# the goal (Iconoir triangle-flag). Its words are the form's: allowed_text.
# One SVG page (svg/pdf_aeiou-empathy-map.svg) makes both static/images/aeiou-empathy-map-printable.webp, shown on
# Empathy Mapping and AEIOU Observation Framework, and the download static/downloads/aeiou-empathy-map.pdf.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

K="#000"; GREY="#444"; FAINT="#555"
IT='font-family="DejaVu Sans" font-style="italic"'
from PIL import ImageFont
BOLD=ImageFont.truetype(subprocess.run(['fc-match','-f','%{file}','DejaVu Sans:bold'],capture_output=True,text=True).stdout,24)   # to measure a title
def txt(x,y,s,fs,col=K,bold=False,anchor="start",font=F): return allowed_text(x,y,s,fs,col,bold,anchor,font)
def heading(cx,y,title,sub,name,anchor="middle"):
    """An area's title, bold, with its icon to the left of it, and a question under it in italics."""
    tw=BOLD.getlength(title); ix=(cx-tw/2 if anchor=="middle" else cx)-28   # 28: half the icon and a gap of 11
    o=icon(name,ix,y-9,34,K)+txt(cx,y,title,24,K,True,anchor)
    for i,line in enumerate(sub if isinstance(sub,list) else [sub]): o+=txt(cx,y+25+i*17,line,13,GREY,False,anchor,IT)
    return o
def head(cx,cy,w):
    u=w/24; return part('head-profile',cx-11*u,cy-10*u,w,w,K,'#fff')

o=txt(46,75,'AEIOU empathy map',34,K,True)
for label,x0,x1,x2 in (('Person observed:',482,645,865),('Date:',898,956,1097),('Researcher:',1131,1246,1353)):
    o+=txt(x0,73,label,17,GREY)+f'<path d="M{x1} 77 H{x2}" stroke="{K}" stroke-width="1.5"/>'
# pains and goal
for y0,title,sub,name in ((110,'Pains','What frustrates them, or gets in the way?','flash'),(518,'Goal','What are they trying to achieve?','triangle-flag')):
    o+=f'<rect x="46" y="{y0}" width="333" height="395" rx="14" fill="#fff" stroke="{K}" stroke-width="2"/>'
    o+=icon(name,344,y0+32,34,K).replace('/>',' fill="#fff"/>',1)+txt(70,y0+40,title,24,K,True)+txt(70,y0+67,sub,13,GREY,False,"start",IT)
# the map: the head in the middle, the five areas around it
o+=f'<rect x="406" y="110" width="947" height="803" rx="14" fill="#fff" stroke="{K}" stroke-width="2"/>'
o+=f'<path d="M427 130 L790 425 M1333 130 L1000 420 M427 890 L790 598 M1333 890 L1000 603 M1058 511 H1335" stroke="{K}" stroke-width="3.5" stroke-dasharray="18 10"/>'
o+=head(896,511,300)
o+=heading(896,166,'Environment','Where does it happen? What is the setting like?','city')
o+=heading(1223,408,'Interactions','With whom or what, and how?','multi-bubble')
o+=heading(548,505,'Activities',['What are they doing','to reach their goal?'],'running')
o+=heading(1223,595,'Objects','Which things are used?','cube')
o+=heading(896,866,'Users','Who is involved? Their roles and behaviour','group')
o+=txt(46,940,'Write what you observe in the area where it fits. Add the pains and the goal you notice on the left.',13,FAINT)
o+=txt(1353,963,'Open Practice Library · openpracticelibrary.com/practice/aeiou-observation-framework · CC BY 4.0',13,FAINT,False,"end")

name='pdf_aeiou-empathy-map'
page=svg(1400,990,o,bg=False,white=True).replace('width="1400" height="990"','width="297mm" height="210mm"',1)
if not kept(name): open(SVG+name+'.svg','w').write(page)
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/aeiou-empathy-map.pdf',SVG+name+'.svg'],check=True)
subprocess.run(['rsvg-convert','-w','1400','-h','990',SVG+name+'.svg','-o',S+'aeiou-empathy-map-printable.png'],check=True)
save_webp(S+'aeiou-empathy-map-printable.png','static/images/aeiou-empathy-map-printable.webp')
