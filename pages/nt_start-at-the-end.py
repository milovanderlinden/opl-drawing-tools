import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def pin(x,y,s,c): return f'<path d="M{x} {y} C{x-40*s:.0f} {y-50*s:.0f} {x-40*s:.0f} {y-96*s:.0f} {x} {y-96*s:.0f} C{x+40*s:.0f} {y-96*s:.0f} {x+40*s:.0f} {y-50*s:.0f} {x} {y}Z" fill="{c}" filter="url(#sh)"/><circle cx="{x}" cy="{y-62*s:.0f}" r="{14*s:.0f}" fill="#fff"/>'
def star(cx,cy,r,c=Y):
    pts=' '.join(f'{cx+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{cy-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="#e0a800" stroke-width="3" stroke-linejoin="round"/>'
import math
# header
o=f'<path d="M560 760 C700 760 660 560 800 560 S920 440 1020 440" fill="none" stroke="{B}" stroke-width="12" stroke-dasharray="4 28" stroke-linecap="round"/>'
o+=person(520,620,2.0,SKIN[1])+pin(520,560,1.2,G)
o+=flag(1040,420,1.7,R)+star(1150,300,60)
o+=f'<path d="M1010 560 C940 650 840 700 700 720" fill="none" stroke="{OR}" stroke-width="12" stroke-linecap="round"/><path d="M728 694 L692 722 L732 748" {st(12,OR)}/>'
header('start-at-the-end-illustration',safe(o,0.85,840,520))
# stages
s1=flag(180,150,1.2,G)+star(280,90,40)
s2=f'<path d="M110 200 L200 60 L290 200Z" fill="{R}" stroke="{R}" stroke-width="14" stroke-linejoin="round"/><rect x="194" y="105" width="12" height="52" rx="6" fill="#fff"/><circle cx="200" cy="177" r="8" fill="#fff"/>'
s3=note(90,60,100,84,BL,-4,0)+qmark(140,94,.7,B)+note(210,90,100,84,BL,3,0)+qmark(260,126,.7,B)
s4=note(90,60,100,84,Y,-4,0)+excl(140,102,24,P)+note(210,90,100,84,Y,3,0)+excl(260,132,24,P)
s5=''.join(note(80+k*84,70,70,58,[BL,Y,BL][k],[-3,2,4][k],2) for k in range(3))+''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{R}"/>' for x,y in ((110,160),(130,160),(150,160),(120,180),(200,160),(290,160),(300,180)))
for n,b in (('success',s1),('failure',s2),('questions',s3),('assumptions',s4),('prioritise',s5)): stage('start-at-the-end-'+n,b)
# panel: board
o=''
Q=[(100,90,G,'s'),(620,90,R,'f'),(100,430,BL,'q'),(620,430,Y,'a')]
for x,y,c,k in Q:
    o+=f'<rect x="{x}" y="{y}" width="480" height="300" rx="16" fill="#fff" filter="url(#sh)"/><rect x="{x}" y="{y}" width="480" height="20" rx="10" fill="{c}"/>'
    if k=='s':
        o+=flag(x+60,y+190,.8,G)+star(x+120,y+110,26)
        o+=''.join(note(x+180+(j%2)*140,y+50+(j//2)*120,110,90,LG,[-3,3,2,-2][j],2) for j in range(4))
    if k=='f':
        o+=f'<path d="M{x+30} {y+200} L{x+80} {y+110} L{x+130} {y+200}Z" fill="{R}" stroke="{R}" stroke-width="10" stroke-linejoin="round"/><rect x="{x+76}" y="{y+138}" width="8" height="34" rx="4" fill="#fff"/><circle cx="{x+80}" cy="{y+186}" r="6" fill="#fff"/>'
        o+=''.join(note(x+180+(j%2)*140,y+50+(j//2)*120,110,90,PK,[3,-3,-2,2][j],2) for j in range(4))
    if k=='q':
        o+=qmark(x+80,y+120,1.0,B)
        o+=''.join(note(x+180+(j%2)*140,y+50+(j//2)*120,110,90,BL,[-2,3,3,-3][j],2) for j in range(3))
    if k=='a':
        o+=excl(x+80,y+150,40,P)
        o+=''.join(note(x+180+(j%2)*140,y+50+(j//2)*120,110,90,Y,[2,-3,3,-2][j],2) for j in range(3))
o+=''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{R}"/>' for x,y in ((300,640),(322,640),(344,640),(440,520),(840,640),(862,640),(950,520)))
panel('start-at-the-end-board-drawing',o)
print('ok')
