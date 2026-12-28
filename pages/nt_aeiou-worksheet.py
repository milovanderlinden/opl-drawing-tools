# The AEIOU observation worksheet for printing, black and white, A4 landscape: fields for the date, time, type of
# research, project and researcher, and five columns, one for each AEIOU letter with its guiding question. Its words are
# the form's: allowed_text. One SVG page (svg/pdf_aeiou-worksheet.svg) makes both static/images/aeiou-worksheet-printable.webp,
# shown on AEIOU Observation Framework, and the download static/downloads/aeiou-observation-worksheet.pdf (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

K="#000"; GREY="#444"; FAINT="#555"
IT='font-family="DejaVu Sans" font-style="italic"'
def txt(x,y,s,fs,col=K,bold=False,anchor="start",font=F): return allowed_text(x,y,s,fs,col,bold,anchor,font)
def field(x,y,label,x1,x2): return txt(x,y,label,17,GREY)+f'<path d="M{x1} {y+4} H{x2}" stroke="{K}" stroke-width="1.5"/>'

o=txt(46,75,'AEIOU observation worksheet',34,K,True)
o+=field(46,118,'Date:',106,296)+field(316,118,'Time:',374,516)+field(536,118,'Type of research:',706,1353)
o+=field(46,164,'Project:',134,516)+field(536,164,'Researcher:',652,1353)
X0,Y0,X1,Y1=46,196,1353,911; CW=(X1-X0)/5
o+=f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" rx="14" fill="#fff" stroke="{K}" stroke-width="2"/>'
o+=f'<path d="M{X0} 302 H{X1}" stroke="{K}" stroke-width="1.5"/>'
o+=''.join(f'<path d="M{X0+k*CW:.1f} {Y0} V{Y1}" stroke="{K}" stroke-width="1.5"/>' for k in range(1,5))
COLS=[('A','Activities','What are people doing to reach their goals?'),('E','Environments','Where does it happen? What is the setting like?'),
      ('I','Interactions','Who or what do people interact with, and how?'),('O','Objects','Which things and devices are used? How?'),
      ('U','Users','Who is observed? Their roles, behaviour, feelings?')]
for k,(letter,title,q) in enumerate(COLS):
    x=X0+k*CW
    o+=f'<circle cx="{x+38:.1f}" cy="234" r="20" fill="#fff" stroke="{K}" stroke-width="2.5"/>'+txt(x+38,243,letter,24,K,True,"middle")
    o+=txt(x+66,242,title,22,K,True)
    o+=''.join(txt(x+18,274+i*18,line,14,GREY,False,"start",IT) for i,line in enumerate(wrap(q,CW-30,14)))
o+=txt(46,940,'Also capture what you hear (quotes, stories, contradictions) and what you sense the people feel.',13,FAINT)
o+=txt(1353,963,'Open Practice Library · openpracticelibrary.com/practice/aeiou-observation-framework · CC BY 4.0',13,FAINT,False,"end")

name='pdf_aeiou-worksheet'
page=svg(1400,990,o,bg=False,white=True).replace('width="1400" height="990"','width="297mm" height="210mm"',1)
if not kept(name): open(SVG+name+'.svg','w').write(page)
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/aeiou-observation-worksheet.pdf',SVG+name+'.svg'],check=True)
subprocess.run(['rsvg-convert','-w','1400','-h','990',SVG+name+'.svg','-o',S+'aeiou-worksheet-printable.png'],check=True)
save_webp(S+'aeiou-worksheet-printable.png','static/images/aeiou-worksheet-printable.webp')
