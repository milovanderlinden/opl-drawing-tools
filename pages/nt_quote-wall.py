import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
NC=[Y,PK,LG,BL,OR,"#c3a6e8"]
def quotes(x,y,s=1,c=B):
    return ''.join(f'<path d="M{x+dx*s:.0f} {y+18*s:.0f} Q{x+dx*s-4*s:.0f} {y-2*s:.0f} {x+dx*s+12*s:.0f} {y-14*s:.0f}" {st(7*s,c)}/><circle cx="{x+dx*s+2*s:.0f}" cy="{y+18*s:.0f}" r="{8*s:.0f}" fill="{c}"/>' for dx in (-14,14))
def smile(x,y,s=1): return person(x,y,s,SKIN[2])+f'<path d="M{x-10*s:.0f} {y+4*s:.0f} Q{x} {y+14*s:.0f} {x+10*s:.0f} {y+4*s:.0f}" {st(3*s,"#fff")}/>'
# header: wall with banner and scattered notes, quote marks
o=f'<rect x="470" y="190" width="660" height="560" rx="16" fill="#fff"/>'
o+=f'<path d="M540 250 H1060 L1030 290 L1060 330 H540 L570 290Z" fill="{B}"/>'+quotes(800,290,1.3,"#fff")
import random; random.seed(7)
pos=[(530,380),(680,370),(840,390),(980,370),(560,520),(720,540),(890,520),(1000,560),(620,650),(820,660)]
for k,(x,y) in enumerate(pos): o+=note(x,y,90,80,NC[k%6],random.choice([-6,-3,3,5]))
o+=speech(1090,220,1.3,Y,B)+smile(520,660,1.3)
header('quote-wall-illustration',safe(o,1.0,800,490))
stage('quote-wall-say',person(130,120,1,SKIN[2])+speech(240,80,1.3,"#fff",B)+quotes(240,72,.7,B)+smile(330,150,.6))
stage('quote-wall-write',note(140,60,120,110,Y,-3)+quotes(200,105,.8,B)+marker(290,170,1.0))
stage('quote-wall-stick',f'<rect x="80" y="20" width="240" height="220" rx="10" fill="#fff"/><path d="M110 40 H290 L278 56 L290 72 H110 L122 56Z" fill="{B}"/>'+''.join(note(100+(k%3)*70,95+(k//3)*70,56,52,NC[k],[-4,3,-2,5,-3,2][k]) for k in range(6)))
print('ok')
