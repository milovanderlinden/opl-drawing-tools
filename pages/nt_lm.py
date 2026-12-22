import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; Q1="#e3a21a"; Q2="#1f6fd1"; Q3="#2f9e44"; Q4="#6b4fa0"
def mirror_self(x,y,s=1,c=Q1): return f'<circle cx="{x}" cy="{y}" r="{70*s}" fill="none" stroke="{c}" stroke-width="{10*s}"/>'+person(x,y-6*s,1.0*s,c)
def gears(x,y,s=1,c=Q4): return gear(x-30*s,y+10*s,46*s,c)+gear(x+42*s,y-34*s,32*s,c)
def hands(x,y,s=1,c=Q3): return person(x-46*s,y,0.9*s,c)+person(x+46*s,y,0.9*s,c)+f'<path d="M{x-20*s} {y+30*s} Q{x} {y+10*s} {x+20*s} {y+30*s}" {st(10*s,c)}/>'
# header: four rounded quadrants around a centre
o=''
for (x,y,c) in ((450,190,Q1),(810,190,Q2),(450,510,Q3),(810,510,Q4)):
    o+=f'<rect x="{x}" y="{y}" width="340" height="300" rx="26" fill="{c}" opacity=".16"/>'
o+=mirror_self(620,340,1.0)+group(980,360,Q2,1.6)+hands(620,660,1.2)+gears(980,660,1.1)
o+=f'<circle cx="800" cy="500" r="54" fill="#fff" stroke="{D}" stroke-width="8"/><path d="M800 462 L814 500 L800 538 L786 500Z" fill="#d9342b"/>'
header('leadership-map-illustration',o)
# three phase stages
stage('leadership-map-gather', mag(150,110,46,B)+f'<rect x="230" y="70" width="110" height="130" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="5"/>'+chart(285,140,1.0,Q2))
def mini4(x,y,s=1): return ''.join(f'<rect x="{x+dx*s}" y="{y+dy*s}" width="{56*s}" height="{40*s}" rx="6" fill="{c}"/>' for dx,dy,c in ((0,0,Q1),(62,0,Q2),(0,46,Q3),(62,46,Q4)))
stage('leadership-map-explore', mini4(140,40,1.0)+group(200,190,B,.7))
stage('leadership-map-improve', ''.join(f'<rect x="80" y="{50+i*44}" width="150" height="30" rx="6" fill="{c}"/>' for i,c in enumerate((Q2,Q3,Q1,Q4)))+f'<path d="M340 130 A50 50 0 1 1 315 87" fill="none" stroke="{G}" stroke-width="12"/><path d="M302 66 L330 90 L296 106z" fill="{G}"/>')
print('ok')
