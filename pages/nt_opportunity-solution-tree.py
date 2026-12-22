import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def target(x,y,r,c=R): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{cc}"/>' for f,cc in ((1,c),(.66,"#fff"),(.33,c)))
def nd(x,y,w,h,c,inner=''): return f'<g filter="url(#sh)"><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h*.15:.0f}" fill="{c}"/></g>'+inner
def ln(x1,y1,x2,y2,w=5): return f'<path d="M{x1} {y1} C{x1} {(y1+y2)/2:.0f} {x2} {(y1+y2)/2:.0f} {x2} {y2}" {st(w,"#9aa7b5")}/>'
def tree(cx,top,W,s=1,exp=True,votes=False):
    o=''; H=150*s
    ox=[cx+(k-1)*W/3 for k in range(3)]
    for x in ox: o+=ln(cx,top+50*s,round(x),round(top+H-40*s),5*s)
    sols=[]
    for k,x in enumerate(ox):
        n=(2,3,2)[k]
        for j in range(n):
            sx=x+(j-(n-1)/2)*W/9; sols.append((sx,k,j)); o+=ln(round(x),round(top+H+40*s),round(sx),round(top+2*H-36*s),4*s)
    o+=nd(cx,top,150*s,100*s,"#fff",target(cx,top,38*s))
    for x in ox: o+=nd(x,top+H,130*s,80*s,"#9ad3f0",qmark(x,top+H,.6*s,B))
    for i,(sx,k,j) in enumerate(sols):
        o+=nd(sx,top+2*H,W/11,64*s,Y,f'<circle cx="{sx:.0f}" cy="{top+2*H-6*s:.0f}" r="{12*s:.0f}" fill="#fff"/><rect x="{sx-5*s:.0f}" y="{top+2*H+8*s:.0f}" width="{10*s:.0f}" height="{8*s:.0f}" fill="#9aa7b5"/>')
        if votes and i in (1,3,5): o+=''.join(f'<circle cx="{sx-14*s+d*14*s:.0f}" cy="{top+2*H+44*s:.0f}" r="{6*s:.0f}" fill="{P}"/>' for d in range(3 if i==3 else 2))
        if exp and i in (1,3,5): o+=ln(round(sx),round(top+2*H+34*s),round(sx),round(top+2*H+80*s),4*s)+flask(round(sx),round(top+2*H+112*s),.6*s,G)
    return o
header('opportunity-solution-tree-illustration',safe(tree(800,250,720,1.05),1.0,800,500))
# panel: continuous discovery
o=tree(560,120,640,1.0)
o+=group(1030,300,SKIN[0],1.2)+''.join(speech(x,y,.9,"#fff",B) for x,y in ((950,200),(1110,190)))+f'<path d="M960 340 Q820 330 720 280" {st(5,"#c7d3df")} stroke-dasharray="10 8"/>'
o+=group(1030,620,SKIN[2],1.2)+f'<path d="M960 660 Q860 700 780 650" {st(5,"#c7d3df")} stroke-dasharray="10 8"/>'
o+=person(160,110,1.0,SKIN[3])+f'<path d="M200 120 Q340 100 470 120" {st(5,"#c7d3df")} stroke-dasharray="10 8"/>'
panel('opportunity-solution-tree-continuous',o)
stage('opportunity-solution-tree-outcome', nd(200,130,160,110,"#fff",target(200,130,42)))
stage('opportunity-solution-tree-opportunities', ''.join(nd(90+k*110,130,90,70,"#9ad3f0",qmark(90+k*110,130,.5,B)) for k in range(3)))
stage('opportunity-solution-tree-solutions', ''.join(nd(80+k*80,130,60,50,Y,f'<circle cx="{80+k*80}" cy="124" r="9" fill="#fff"/>') for k in range(4)))
stage('opportunity-solution-tree-vote', ''.join(nd(110+k*90,110,70,56,Y)+''.join(f'<circle cx="{100+k*90+d*14}" cy="170" r="7" fill="{P}"/>' for d in range((2,0,3)[k])) for k in range(3)))
stage('opportunity-solution-tree-experiments', ''.join(flask(100+k*100,140,.8,(G,G,OR)[k]) for k in range(3)))
print('ok')
