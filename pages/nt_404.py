import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
# a board with sticky notes and one missing; a person searching it with a magnifying glass
H=f'<rect x="430" y="170" width="760" height="500" rx="18" fill="#fff" stroke="{B}" stroke-width="8" filter="url(#sh)"/>'
cols=[Y,BL,PK,LG]
for r in range(3):
    for c in range(4):
        x=480+c*175; y=210+r*150
        if (r,c)==(1,2):
            H+=f'<rect x="{x}" y="{y}" width="130" height="110" rx="8" fill="none" stroke="{R}" stroke-width="6" stroke-dasharray="14 10"/>'+qmark(x+65,y+50,1.0,R)
        else:
            H+=f'<rect x="{x}" y="{y}" width="130" height="110" rx="8" fill="{cols[(r+c)%4]}" transform="rotate({((r*3+c)%5-2)*1.5} {x+65} {y+55})"/>'
H+=f'<path d="M520 670 L490 760 M1100 670 L1130 760" {st(12,B)}/>'
H+=person(320,530,2.1,SKIN[2])+mag(440,470,56,B)
panel('not-found-illustration',f'<g transform="translate(30 40)">'+safe(H,1.0,790,470)+'</g>',1600,1000,white=False)
print('ok')
