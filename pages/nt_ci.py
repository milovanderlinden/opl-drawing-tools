import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def br(x1,x2,y,up,c,w=12,h=90,dots=1):
    d=-h if up else h; xm=(x1+x2)/2
    o=f'<path d="M{x1} {y} C{x1+20} {y+d} {x1+30} {y+d} {xm-(x2-x1)*.25:.0f} {y+d} H{xm+(x2-x1)*.25:.0f} C{x2-30} {y+d} {x2-20} {y+d} {x2} {y}" {st(w,c)}/>'
    for k in range(dots):
        cx=xm if dots==1 else x1+(x2-x1)*(k+1)/(dots+1)
        o+=f'<circle cx="{cx:.0f}" cy="{y+d}" r="{w*1.2:.0f}" fill="#fff" stroke="{c}" stroke-width="{w*.7:.0f}"/>'
    return o
# header
o=f'<path d="M430 520 H1150" {st(22,B)}/><path d="M1140 492 L1190 520 L1140 548Z" fill="{B}"/>'
cols=[R,BL,G,PK,OR]
for i in range(5):
    x=450+i*140; up=i%2==0
    o+=br(x,x+120,520,up,cols[i],14,120)+ok(x+60,520+(-190 if up else 190),22)
for i in range(6): o+=commit(450+i*140,520,22)
header('continuous-integration-illustration',o)
# small vs big
o=f'<rect x="40" y="40" width="1120" height="340" rx="24" fill="#eef2f6"/><rect x="40" y="420" width="1120" height="340" rx="24" fill="#eef2f6"/>'
o+=f'<path d="M100 290 H1100" {st(16,B)}/>'
for i in range(6):
    x=120+i*165; o+=br(x,x+120,290,True,cols[i%5],12,120)+ok(x+60,120,22)
o+=f'<path d="M100 690 H1100" {st(16,B)}/>'
for k,c in enumerate((G,BL,R)):
    h=220-k*50
    o+=f'<path d="M140 690 C160 {690-h} 180 {690-h} 220 {690-h} H880 C920 {690-h} 940 {690-h} 960 690" {st(12,c)}/>'
    o+=''.join(f'<circle cx="{280+j*130}" cy="{690-h}" r="13" fill="#fff" stroke="{c}" stroke-width="8"/>' for j in range(5))
o+=f'<circle cx="960" cy="690" r="52" fill="{P}"/><path d="M960 655 V700" {st(13,"#fff")}/><circle cx="960" cy="722" r="8" fill="#fff"/>'
panel('continuous-integration-small-changes',o)
# loop: code -> review -> build -> test -> feedback, two rows
o=''
items=[(R,code(0,0,1.2,R)),(BL,person(-40,-40,.9,SKIN[1])+check(40,10,1.4,G,10)),(B,gear(0,0,52,"#5d7a99")),(G,flask(0,-58,1,G)),("#5d7a99",''.join(ok(-40+k*40,0,17) for k in range(3)))]
pos=[(80,80),(460,80),(840,80),(840,420),(460,420)]
for (x,y),(c,b) in zip(pos,items): o+=icard(x,y,280,240,c,f'<g transform="translate({x+140} {y+130})">{b}</g>')
o+=arrow(370,200,450,200,"#9aa7b5",10)+arrow(750,200,830,200,"#9aa7b5",10)+arrow(980,330,980,410,"#9aa7b5",10)+arrow(830,540,750,540,"#9aa7b5",10)
o+=f'<path d="M450 560 H220 V340" {st(10,"#9aa7b5")} stroke-dasharray="4 22"/><path d="M200 350 L220 315 L240 350Z" fill="#9aa7b5"/>'
o+=ok(170,720,36)+bad(290,720,36)
panel('continuous-integration-loop',o)
stage('continuous-integration-code',f'<path d="M50 175 H350" {st(14,"#c7d3df")}/><path d="M130 175 Q150 90 230 90 H270" {st(12,R)}/>'+commit(130,175,26)+commit(285,90,26,R))
print('ok')