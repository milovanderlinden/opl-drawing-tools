# Virtual Obeya Design Studio: the work mado canvas (CC BY 4.0), redrawn in vector with its words (allowed_text), in
# our blue greys instead of the author's greys (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
T1,T2,T3,T4="#e3e9f0","#c7d3df","#a9bbcf","#8aa0b8"
o=f'<rect width="573" height="800" fill="{T2}"/>'+allowed_text(565,32,"virtual obeya",30,B,False,"end",'font-family="DejaVu Sans Mono"')
o+=f'<rect x="4" y="52" width="565" height="726" fill="#fff" stroke="{B}" stroke-width="4"/>'+allowed_text(12,74,"work mado",16,B,True,"start")
for (l,y0,y1,c) in (("What management information do we need?",105,252,T4),("Who owns the information?",308,381,T2),("What information (or data) gaps do we have?",398,470,T2),
                    ("What tooling gaps do we have?",487,612,T4),("What confidentiality, integrity, or availability risks / issues are we aware of?",629,755,T4)):
    o+=f'<rect x="115" y="{y0}" width="432" height="{y1-y0}" fill="{c}"/>'
    ls=wrap(l,76,7.5); o+=allowed_lines(34,(y0+y1)/2,ls,7.5,B,False,"start",1.3)
o+=allowed_lines(34,281,wrap("Frequency it should be refreshed?",76,7.5),7.5,B,False,"start",1.3)
o+=''.join(f'<rect x="{115+k*86.6:.1f}" y="268" width="85.6" height="24" fill="{T3}"/>'+allowed_text(115+k*86.6+42.8,284,l,10.5,B,True) for k,l in enumerate(("quarterly+","monthly","weekly","daily","real time")))
o+=allowed_text(286,793,"Attribution 4.0 International (CC BY 4.0)",9,B,True)
panel('virtual-obeya-design-studio-work-mado-canvas',f'<g transform="scale(2)">{o}</g>',1146,1600)
