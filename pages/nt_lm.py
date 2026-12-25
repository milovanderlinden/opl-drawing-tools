import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; Q1="#e3a21a"; Q2="#1f6fd1"; Q3="#2f9e44"; Q4="#6b4fa0"
# The four quadrants with an Iconoir icon each: ourselves (user-circle), our teams (group), in collaboration (puzzle)
# and our systems (network), and the compass in the centre.
o=''
for (x,y,c) in ((450,190,Q1),(810,190,Q2),(450,510,Q3),(810,510,Q4)):
    o+=f'<rect x="{x}" y="{y}" width="340" height="300" rx="26" fill="{c}" opacity=".16"/>'
for (x,y,c,k) in ((620,340,Q1,'user-circle'),(980,340,Q2,'group'),(620,660,Q3,'puzzle'),(980,660,Q4,'network')):
    o+=icon(k,x,y,170,c)
o+=f'<circle cx="800" cy="500" r="56" fill="#fff"/>'+icon('compass',800,500,124,D)
header('leadership-map-illustration',o)
# three phase stages
stage('leadership-map-gather', icon('search',150,125,150,B)+f'<rect x="230" y="70" width="110" height="130" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="5"/>'+icon('graph-up',285,135,96,Q2))
def mini4(x,y,s=1): return ''.join(f'<rect x="{x+dx*s}" y="{y+dy*s}" width="{56*s}" height="{40*s}" rx="6" fill="{c}"/>' for dx,dy,c in ((0,0,Q1),(62,0,Q2),(0,46,Q3),(62,46,Q4)))
stage('leadership-map-explore', mini4(140,40,1.0)+group(200,190,B,.7))
stage('leadership-map-improve', ''.join(f'<rect x="80" y="{50+i*44}" width="150" height="30" rx="6" fill="{c}"/>' for i,c in enumerate((Q2,Q3,Q1,Q4)))+icon('refresh',305,130,150,G))
print('ok')
