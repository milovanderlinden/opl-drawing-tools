import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def stack(x,y,n,w,h,c=Y,gap=None):
    gap=gap or h*1.15
    return ''.join(note(round(x),round(y+k*gap),round(w),round(h),c,0) for k in range(n))
def loop(cx,cy,r,c=G,w=10):
    return f'<path d="M{cx-r*.7:.0f} {cy-r*.7:.0f} A{r} {r} 0 1 1 {cx-r:.0f} {cy+10:.0f}" {st(w,c)}/><path d="M{cx-r-18:.0f} {cy-8:.0f} L{cx-r:.0f} {cy+14:.0f} L{cx-r+20:.0f} {cy-6:.0f}" {st(w,c)}/>'
def increment(x,y,s=1): return pbox(x,y,int(90*s),int(70*s),int(36*s))
# header
o=stack(430,300,5,120,64,Y,78)+f'<path d="M565 480 H620" {st(9,B)}/><path d="M602 462 L622 480 L602 498" {st(9,B)}/>'
o+=loop(820,500,170,G,14)+loop(820,320,54,OR,9)+group(820,500,SKIN[2],1.6)
o+=f'<path d="M1005 560 H1040" {st(9,B)}/><path d="M1024 542 L1044 560 L1024 578" {st(9,B)}/>'
header('scrum-illustration',safe(o+increment(1050,560,1.1),0.93,815,490))
# roles
stage('scrum-product-owner',person(140,110,1.1,R)+f'<rect x="220" y="50" width="120" height="160" rx="10" fill="#fff"/>'+''.join(f'<rect x="236" y="{70+k*30}" width="{[88,70,80,50,60][k]}" height="16" rx="6" fill="{[R,OR,Y,"#c7d3df","#c7d3df"][k]}"/>' for k in range(5)))
stage('scrum-scrum-master',person(150,110,1.1,SKIN[2])+shield(280,110,1.0,G)+f'<path d="M200 200 Q260 240 320 200" {st(5,B)} stroke-dasharray="8 6"/>')
stage('scrum-developers',group(140,90,SKIN[0],1.3)+f'<rect x="240" y="60" width="120" height="90" rx="10" fill="{B}"/>'+code(300,105,.6,"#fff")+f'<rect x="285" y="150" width="30" height="20" fill="#9aa9b8"/>')
# panel: events cycle
o=''
cx,cy,R0=600,420,250
o+=f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="none" stroke="{G}" stroke-width="14" stroke-dasharray="40 14"/>'
o+=f'<path d="M{cx+R0-24} {cy-60} L{cx+R0} {cy-20} L{cx+R0+24} {cy-60}" {st(12,G)}/>'
pts=[(cx,cy-R0,'plan'),(cx+R0,cy+R0*0.15,'daily'),(cx,cy+R0,'review'),(cx-R0,cy+R0*0.15,'retro')]
def ev(kind,x,y):
    o=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="78" fill="#fff" stroke="{B}" stroke-width="6"/>'
    if kind=='plan': o+=stack(x-30,y-48,3,60,26,BL,32)
    if kind=='daily': o+=loop(x,y+6,40,OR,8)+ptimer(x+44,y-44,18,.25)
    if kind=='review': o+=increment(x,y+16,.6)+person(x-50,y-10,.45,SKIN[0])+person(x+50,y-10,.45,R)
    if kind=='retro': o+=mag(x-6,y-6,30,B)
    return o
o+=''.join(ev(k,x,y) for x,y,k in pts)+group(cx,cy-30,SKIN[2],1.4)
panel('scrum-events',o)
# panel: artifacts
o=stack(140,90,8,180,60,Y,72)+f'<path d="M360 400 H460" {st(10,B)}/><path d="M440 380 L462 400 L440 420" {st(10,B)}/>'
o+=stack(500,250,3,160,56,BL,68)+f'<path d="M700 400 H800" {st(10,B)}/><path d="M780 380 L802 400 L780 420" {st(10,B)}/>'+increment(960,430,1.8)
panel('scrum-artifacts',o)
print('ok')
