import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
OLD="#8e3b6e"; NEW="#4e9a2a"; D="#2b3a4a"; GR="#c7d3df"
def bars(x,y,cols,w=60,h=12,gap=22,n=8,colw=80):
    o=''
    for i,c in enumerate(cols):
        for j in range(n):
            col=c if isinstance(c,str) else (c[0] if j<c[1] else c[2])
            o+=f'<rect x="{x+i*colw}" y="{y+j*gap}" width="{w}" height="{h}" rx="3" fill="{col}"/>'
    return o
# header: old -> both -> new
o=f'<path d="M440 330 H1160" {st(8,D)}/><path d="M1140 315 L1162 330 L1140 345" {st(8,D)}/>'
o+=bars(450,400,[OLD,OLD],60,16,30,10,75)
o+=bars(680,400,[OLD,(OLD,5,NEW),NEW],60,16,30,10,75)
o+=bars(985,400,[NEW,NEW],60,16,30,10,75)
header('expand-and-contract-pattern-illustration',o)
# phases panel: service with interfaces and clients
def svc(x,y,old,new):
    o=f'<g filter="url(#sh)"><rect x="{x-80}" y="{y-90}" width="160" height="180" rx="18" fill="#fff" stroke="{D}" stroke-width="6"/></g>'+gear(x,y,40,B)
    if old: o+=f'<rect x="{x-98}" y="{y-60}" width="36" height="44" rx="8" fill="{OLD}"/>'
    if new: o+=f'<rect x="{x-98}" y="{y+16}" width="36" height="44" rx="8" fill="{NEW}"/>'
    return o
def clients(x,y,targets,sx):
    o=''
    for k,t in enumerate(targets):
        cy=y-120+k*120
        o+=laptop(x-60,cy-40,B).replace('<g filter','<g filter') 
        ty= y-38 if t=='old' else y+38
        o+=f'<path d="M{x+60} {cy} C{x+110} {cy} {sx-180} {ty} {sx-130} {ty}" {st(6,OLD if t=="old" else NEW)}/>'
    return o
o=''
for k,(old,new,tg) in enumerate(((True,True,['old','old','old']),(True,True,['new','old','new']),(False,True,['new','new','new']))):
    x0=20+k*400
    o+=card(x0,60,370,680)
    sx=x0+275
    o+=svc(sx,400,old,new)
    for j,t in enumerate(tg):
        cy=230+j*170
        o+=laptop(x0+22,cy-40,B)
        ty=362 if t=='old' else 438
        o+=f'<path d="M{x0+145} {cy} C{x0+170} {cy} {sx-150} {ty} {sx-100} {ty}" {st(7,OLD if t=="old" else NEW)}/>'
panel('expand-and-contract-pattern-phases',o)
# database panel: table grid with old column and new column
def table(x,y,oldc,newc,fill_new):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="230" height="300" rx="10" fill="#fff"/></g>'
    cols=[B,B]+([OLD] if oldc else [])+([NEW] if newc else [])
    cw=230/len(cols)
    for i,c in enumerate(cols):
        o+=f'<rect x="{x+i*cw+6:.0f}" y="{y+10}" width="{cw-12:.0f}" height="34" rx="5" fill="{c}"/>'
        for j in range(5):
            filled = not (c==NEW and j>=fill_new)
            o+=f'<rect x="{x+i*cw+10:.0f}" y="{y+62+j*46}" width="{cw-20:.0f}" height="24" rx="5" fill="{c if filled else "#fff"}" opacity="{.35 if filled else 1}" stroke="{c}" stroke-width="{0 if filled else 3}" stroke-dasharray="{"" if filled else "6 5"}"/>'
    return o
o=''
for k,(oc,nc,fn) in enumerate(((True,False,0),(True,True,1),(True,True,5),(False,True,5))):
    o+=table(40+k*295,250,oc,nc,fn)
    if k<3: o+=arrow(40+k*295+240,400,40+k*295+285,400,R,7)
panel('expand-and-contract-pattern-database',o)
# stages
stage('expand-and-contract-pattern-expand', bars(110,60,[OLD,NEW],60,12,20,7,90)+f'<circle cx="310" cy="70" r="22" fill="{G}"/><path d="M310 58 V82 M298 70 H322" {st(6,"#fff")}/>')
stage('expand-and-contract-pattern-migrate', bars(110,60,[(OLD,3,NEW),NEW],60,12,20,7,90)+arrow(250,130,320,130,R,6))
stage('expand-and-contract-pattern-contract', bars(150,60,[NEW],60,12,20,7,90)+bars(250,60,["#e3e9ef"],60,12,20,7,90)+bad(280,200,0) if False else f'<g opacity=".35">'+bars(140,60,[OLD],60,12,20,7,90)+'</g>'+cross(170,130,1.6,P,8)+bars(230,60,[NEW],60,12,20,7,90))
print('ok')
