import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def codewin(x,y,w,h,s=1):
    o=card(x,y,w,h)+f'<rect x="{x}" y="{y}" width="{w}" height="{30*s:.0f}" rx="14" fill="{B}"/>'+''.join(f'<circle cx="{x+20*s+k*22*s:.0f}" cy="{y+15*s:.0f}" r="{6*s:.0f}" fill="#fff" opacity=".6"/>' for k in range(3))
    import random; random.seed(int(x+y))
    for k in range(int((h-50*s)/(26*s))):
        ind=random.choice([0,0,1,1,2])
        o+=f'<rect x="{x+20*s+ind*24*s:.0f}" y="{y+48*s+k*26*s:.0f}" width="{random.randint(60,int(w*.55))*1:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="{random.choice([BL,"#c7d3df","#c7d3df",OR,LG])}"/>'
    return o
def checklist(x,y,w,n,s=1,done=None):
    done=done if done is not None else n
    o=card(x,y,w,n*48*s+30*s)
    for k in range(n):
        yy=y+30*s+k*48*s
        o+=f'<rect x="{x+20*s:.0f}" y="{yy-12*s:.0f}" width="{24*s:.0f}" height="{24*s:.0f}" rx="5" fill="#fff" stroke="{B}" stroke-width="{3*s:.0f}"/>'
        if k<done: o+=check(x+32*s,yy-2*s,.7*s,G,5*s)
        o+=f'<rect x="{x+60*s:.0f}" y="{yy-5*s:.0f}" width="{w-90*s:.0f}" height="{10*s:.0f}" rx="5" fill="#c7d3df"/>'
    return o
def key(x,y,s=1): return f'<circle cx="{x-30*s:.0f}" cy="{y}" r="{20*s:.0f}" fill="none" stroke="{Y}" stroke-width="{10*s:.0f}"/><path d="M{x-10*s:.0f} {y} H{x+40*s:.0f} M{x+26*s:.0f} {y} V{y+16*s:.0f} M{x+40*s:.0f} {y} V{y+20*s:.0f}" {st(10*s,Y)}/>'
o=codewin(440,250,460,420,1.2)+checklist(860,330,300,5,1.2,4)+shield(840,640,1.4,G)
header('security-checklist-illustration',safe(o,1.0,800,480))
stage('security-checklist-push',codewin(50,40,180,180,.6)+key(300,90,.9)+bad(330,160,22))
stage('security-checklist-review',codewin(140,40,170,180,.6)+person(70,120,.8,SKIN[2])+mag(330,150,34,B))
stage('security-checklist-complete',checklist(60,40,170,3,.8,3)+excl(290,90,26,P)+f'<path d="M280 130 V200" {st(0)}/>'+doc(300,170,.6))
o=codewin(80,100,560,560,1.3)+checklist(700,160,420,7,1.3,5)+f'<path d="M640 380 H690" {st(8,B)}/>'
panel('security-checklist-in-review',o)
print('ok')
