import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def heart(x,y,s=1,c=PK): return f'<path d="M{x} {y+14*s:.0f} C{x-26*s:.0f} {y-4*s:.0f} {x-16*s:.0f} {y-24*s:.0f} {x} {y-10*s:.0f} C{x+16*s:.0f} {y-24*s:.0f} {x+26*s:.0f} {y-4*s:.0f} {x} {y+14*s:.0f}Z" fill="{c}"/>'
# header: team - product owner - users/stakeholders, product in between
o=pbox(735,330,130,105,48)
o+=group(500,560,SKIN[0],1.8)+group(1100,560,SKIN[2],1.8)+person(800,560,1.6,SKIN[1])
o+=f'<path d="M610 620 H700" {st(8,"#c7d3df")}/><path d="M900 620 H990" {st(8,"#c7d3df")}/>'
o+=f'<path d="M800 520 V480" {st(8,"#c7d3df")}/>'+heart(1180,470,1.4)+code(420,470,.9,B)
header('product-ownership-illustration',safe(o,.9,800,520))
# panel: backlog ordered by value
o=person(170,330,2.2,SKIN[1])
for k in range(6):
    y=110+k*105; v=1-k*.15
    o+=f'<g filter="url(#sh)"><rect x="380" y="{y}" width="520" height="80" rx="12" fill="#fff"/></g><rect x="400" y="{y+20}" width="{200-k*14}" height="14" rx="7" fill="{D}"/><rect x="400" y="{y+46}" width="{150+(k%2)*40}" height="12" rx="6" fill="#9aa7b5"/>'
    o+=f'<rect x="700" y="{y+26}" width="{180*v:.0f}" height="28" rx="14" fill="{G if k<2 else Y if k<4 else "#c7d3df"}"/>'
o+=f'<path d="M960 120 V720" {st(8,"#9aa7b5")}/><path d="M940 140 L960 116 L980 140" {st(8,"#9aa7b5")}/>'+heart(1040,150,1.6)+f'<circle cx="1040" cy="690" r="14" fill="#c7d3df"/>'
panel('product-ownership-backlog',o)
stage('product-ownership-discover', mag(190,120,50,B)+qmark(290,110,.9,G))
stage('product-ownership-options', ''.join(f'<path d="M90 {70+k*55} H310" {st(8,"#dbe3ec")}/><circle cx="{(250,140,200)[k]}" cy="{70+k*55}" r="18" fill="{(G,OR,B)[k]}"/>' for k in range(3)))
stage('product-ownership-deliver', pbox(130,80,110,90,40)+ok(290,130,34))
stage('product-ownership-measure', ''.join(f'<rect x="{90+j*50}" y="{200-h}" width="36" height="{h}" rx="5" fill="{B if j<4 else G}"/>' for j,h in enumerate((40,60,70,95,125)))+f'<path d="M80 205 H340" {st(4,D)}/>')
print('ok')
