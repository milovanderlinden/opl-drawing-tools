import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; CS=("#ec6624","#1f6fd1","#2f9e44","#d6334a","#7c4dff","#3bb3c3")
def bigscreen(x,y,w,h):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{D}"/><rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="6" fill="#1e2a36"/>'
    cols=("#7fd1ff","#ffd36b","#9bd37a","#ff9db0")
    for k in range(6):
        o+=f'<rect x="{x+40+(k%3)*24}" y="{y+40+k*((h-80)/6):.0f}" width="{(w-120)*(.4+.1*((k*7)%5)):.0f}" height="{(h-80)/12:.0f}" rx="4" fill="{cols[k%4]}"/>'
    return o
def keyboard(x,y,s=1): return f'<rect x="{x-60*s:.0f}" y="{y-12*s:.0f}" width="{120*s:.0f}" height="{24*s:.0f}" rx="{5*s:.0f}" fill="#9aa7b5"/>'
# header: one big screen, a driver at the keyboard, navigators around
o=bigscreen(600,280,400,250)+f'<path d="M800 530 V570" {st(12,D)}/>'
o+=keyboard(800,610,1.2)+person(800,700,1.1,CS[0])
for x,c in ((560,CS[1]),(650,CS[2]),(950,CS[3]),(1040,CS[4])): o+=person(x,680,1.0,c)
o+=speech(560,555,.9,"#fff",B)+speech(1040,555,.9,"#fff",B)
header('mob-programming-illustration',safe(o,1.05,800,495))
# panel: driver and navigators, rotating
o=bigscreen(380,90,440,260)+f'<path d="M600 350 V390" {st(12,D)}/>'+keyboard(600,430,1.4)
o+=person(600,560,1.5,CS[0])+f'<circle cx="600" cy="400" r="0"/>'
for x,y,c in ((300,560,CS[1]),(420,650,CS[2]),(780,650,CS[3]),(900,560,CS[4])): o+=person(x,y,1.2,c)+speech(x,y-140,.55,"#fff",B)
o+=f'<path d="M330 720 Q600 800 870 720" {st(8,G)}/><path d="M850 700 L878 722 L846 740" {st(8,G)}/>'+ptimer(1040,180,60,.3,"#ec6624")
panel('mob-programming-roles',o)
# panel: remote mob, a video grid around one shared screen
o=f'<rect x="300" y="120" width="600" height="380" rx="16" fill="{D}"/>'+bigscreen(330,150,540,320)
for k,c in enumerate(CS):
    x=150+k*180; y=620
    o+=f'<g filter="url(#sh)"><rect x="{x-75}" y="{y-75}" width="150" height="130" rx="14" fill="#eef2f6"/></g>'+person(x,y+40,.8,c)+f'<rect x="{x+40}" y="{y-65}" width="24" height="16" rx="4" fill="{G}"/>'
panel('mob-programming-remote',o)
# stages
fitstage('mob-programming-screen', bigscreen(110,40,180,120)+''.join(person(x,240,.6,c) for x,c in zip((120,170,230,280),CS)))
fitstage('mob-programming-driver', keyboard(200,140,1.3)+person(200,215,1.0,CS[0])+f'<rect x="140" y="40" width="120" height="70" rx="8" fill="{D}"/>')
fitstage('mob-programming-navigators', person(110,210,.9,CS[1])+person(200,210,.9,CS[2])+person(290,210,.9,CS[3])+speech(110,70,.5,"#fff",B)+speech(290,70,.5,"#fff",B))
stage('mob-programming-rotate', f'<path d="M150 70 A70 70 0 1 1 90 160" {st(10,G)}/><path d="M78 140 L90 172 L118 152" {st(10,G)}/>'+keyboard(150,130,.6)+ptimer(300,130,50,.3,"#ec6624"))
print('ok')
