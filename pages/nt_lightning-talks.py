import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def slides(x,y,n,s=1,c="#fff",auto=False):
    o=''
    for k in range(n):
        o+=f'<rect x="{x+k*10*s:.0f}" y="{y-k*10*s:.0f}" width="{120*s:.0f}" height="{80*s:.0f}" rx="{6*s:.0f}" fill="{c}" stroke="#9aa7b5" stroke-width="{3*s:.0f}"/>'
    top=n-1
    o+=chart(x+top*10*s+60*s,y-top*10*s+40*s,.7*s,B)
    return o
# header: speaker on the left, big slide on the right with a bolt, a stopwatch
o=f'<rect x="760" y="250" width="400" height="260" rx="14" fill="#fff" stroke="{D}" stroke-width="8"/>'+bolt2(960,380,1.3,Y,"#d99a00")
o+=f'<path d="M960 510 V600 M900 640 L960 600 L1020 640" {st(8,D)}/>'
o+=person(560,560,2.1,"#ec6624")+f'<path d="M615 545 L720 450" {st(10,D)}/><circle cx="726" cy="444" r="12" fill="{D}"/>'
o+=ptimer(1110,640,56,.25,"#ec6624")
header('lightning-talks-illustration',safe(o,1.0,820,490))
# formats panel: three cards
o=''
for i,(n,frac,col) in enumerate(((1,.75,"#ec6624"),(6,.9,"#1f6fd1"),(6,.75,"#2f9e44"))):
    x=60+i*370
    o+=f'<g filter="url(#sh)"><rect x="{x}" y="120" width="330" height="560" rx="22" fill="#fff"/></g><rect x="{x}" y="120" width="330" height="26" rx="12" fill="{col}"/>'
    o+=ptimer(x+165,300,80,frac,col)
    o+=slides(x+70 if n>1 else x+105,520,n,1.0)
    if n>1: o+=f'<path d="M{x+100} 620 H{x+230}" {st(8,col)}/><path d="M{x+222} 606 L{x+244} 620 L{x+222} 634z" fill="{col}"/>'
    else: o+=f'<circle cx="{x+165}" cy="625" r="22" fill="none" stroke="{col}" stroke-width="7"/><path d="M{x+159} 613 L{x+175} 625 L{x+159} 637z" fill="{col}"/>'
panel('lightning-talks-formats',o)
# stages for building the talk
stage('lightning-talks-format', ptimer(130,130,60,.25,"#ec6624")+slides(220,160,3,.8))
stage('lightning-talks-destination', flag(200,140,1.2,"#ec6624") if 'flag' in globals() else '')
stage('lightning-talks-idea', f'<circle cx="160" cy="120" r="50" fill="{Y}" stroke="#d9a400" stroke-width="7"/><rect x="142" y="166" width="36" height="24" rx="5" fill="#9aa7b5"/>'+f'<path d="M240 130 H330" {st(14,B)}/>')
stage('lightning-talks-objection', excl(150,130,50,"#c2410c")+f'<path d="M230 130 H330" {st(14,"#c2410c")}/>')
stage('lightning-talks-balance', f'<path d="M200 70 V200 M140 210 H260 M100 100 H300" {st(10,D)}/><path d="M100 100 L70 160 H130Z M300 100 L270 160 H330Z" fill="none" stroke="{D}" stroke-width="6"/><circle cx="100" cy="150" r="22" fill="{Y}"/><circle cx="300" cy="150" r="22" fill="#c2410c"/>')
stage('lightning-talks-landmarks', f'<path d="M60 190 Q140 60 220 140 T350 70" fill="none" stroke="{B}" stroke-width="8" stroke-dasharray="16 12"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="#ec6624"/>' for x,y in ((60,190),(170,110),(270,130)))+flag(350,80,.7,G))
print('ok')
