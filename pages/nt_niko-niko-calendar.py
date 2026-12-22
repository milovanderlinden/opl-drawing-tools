import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
MC={2:G,1:Y,0:P}
def face(x,y,r,m):
    c=MC[m]; o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.35:.1f}" cy="{y-r*.2:.1f}" r="{r*.11:.1f}" fill="{D}"/><circle cx="{x+r*.35:.1f}" cy="{y-r*.2:.1f}" r="{r*.11:.1f}" fill="{D}"/>'
    w=max(2,r*.12)
    if m==2: o+=f'<path d="M{x-r*.42:.1f} {y+r*.15:.1f} Q{x} {y+r*.6:.1f} {x+r*.42:.1f} {y+r*.15:.1f}" {st(w,D)}/>'
    elif m==1: o+=f'<path d="M{x-r*.38:.1f} {y+r*.35:.1f} H{x+r*.38:.1f}" {st(w,D)}/>'
    else: o+=f'<path d="M{x-r*.42:.1f} {y+r*.5:.1f} Q{x} {y+r*.1:.1f} {x+r*.42:.1f} {y+r*.5:.1f}" {st(w,D)}/>'
    return o
def grid(x,y,cell,moods,weekend=(),blank=()):
    rows=len(moods); cols=len(moods[0])
    o=f'<g filter="url(#sh)"><rect x="{x-cell*1.1:.0f}" y="{y-cell*.9:.0f}" width="{cell*(cols+1.3):.0f}" height="{cell*(rows+1.1):.0f}" rx="{cell*.2:.0f}" fill="#fff"/></g>'
    for j in range(cols):
        o+=f'<rect x="{x+j*cell+cell*.15:.0f}" y="{y-cell*.6:.0f}" width="{cell*.7:.0f}" height="{cell*.22:.0f}" rx="{cell*.1:.0f}" fill="{B if j not in weekend else "#c7d3df"}"/>'
    for i in range(rows):
        o+=person(x-cell*.55,y+i*cell+cell*.28,cell/110,SKIN[i%len(SKIN)])
        o+=f'<path d="M{x-cell*1.0:.0f} {y+i*cell:.0f} H{x+cols*cell:.0f}" {st(2,"#dbe3ec")}/>'
        for j in range(cols):
            cx,cy=x+j*cell+cell/2,y+i*cell+cell/2
            if j in weekend: o+=''.join(f'<path d="M{cx-cell*.35+k*cell*.25:.0f} {cy+cell*.35:.0f} l{cell*.2:.0f} {-cell*.7:.0f}" {st(3,"#c7d3df")}/>' for k in range(3))
            elif (i,j) in blank: pass
            else: o+=face(cx,cy,cell*.36,moods[i][j])
    return o
mo=[[2,1,2,2,1,2,2],[2,2,1,0,2,2,2],[1,2,2,0,1,2,2],[2,2,2,1,2,2,2],[0,1,2,0,2,2,2]]
header('niko-niko-calendar-illustration',safe(grid(560,300,88,mo,weekend=(5,6)),1.0,820,520))
# panel: patterns -- a column of sad faces (one bad day), then a conversation
mo2=[[2,2,2,0,2],[1,2,2,0,2],[2,2,1,0,1],[2,1,2,0,2]]
o=grid(160,150,100,mo2)+f'<rect x="{160+3*100+6}" y="110" width="88" height="450" rx="16" fill="none" stroke="{R}" stroke-width="7" stroke-dasharray="16 10"/>'
o+=f'<path d="M720 380 H800" {st(7,"#c7d3df")}/><path d="M790 368 L804 380 L790 392" {st(7,"#c7d3df")}/>'
o+=group(960,360,SKIN[0],2.0)+speech(900,200,1.3)+speech(1040,160,1.1,"#fff",G)
o+=''.join(note(860+k*90,560+(k%2)*14,80,80,(Y,LG,PK)[k],(-4,3,-2)[k]) for k in range(3))
panel('niko-niko-calendar-patterns',o)
stage('niko-niko-calendar-prepare', grid(150,70,50,[[2,2,2,2],[2,2,2,2],[2,2,2,2]],blank={(i,j) for i in range(3) for j in range(4)}))
stage('niko-niko-calendar-daily', face(140,130,52,2)+face(260,130,52,1)+f'<path d="M190 130 H210" {st(4,"#c7d3df")}/>'+marker(320,170,.9))
stage('niko-niko-calendar-spot', grid(150,70,50,[[2,2,0,2],[1,2,0,2],[2,1,0,2]])+f'<rect x="253" y="48" width="44" height="166" rx="10" fill="none" stroke="{R}" stroke-width="4" stroke-dasharray="8 6"/>')
stage('niko-niko-calendar-talk', group(200,120,SKIN[1],1.5)+speech(110,60,.7)+speech(300,60,.7,"#fff",G))
stage('niko-niko-calendar-act', face(120,130,48,0)+arrow(185,130,235,130,"#9aa7b5",6)+face(290,130,48,2))
print('ok')
