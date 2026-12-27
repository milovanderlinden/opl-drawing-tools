# Continuous Integration: the header, the four stages, the panel "Small and often, not big and rare" and the panel
# "The integration loop". A commit is a white disc with a shadow and a dot in its branch's colour; a passing change is
# our check badge (lib.ok on a white disc). The header, on our board: the main line, with our arrow head, and five short
# branches that leave it and merge back a little further on, each with a check. The stages Code (a short branch),
# Review (a colleague's card with a check), Build and test (the MDI cog and flask) and Feedback (three checks).
# The small-changes panel: six short branches with checks above, three long branches that all come back at once with
# the MDI alert badge below. The loop: five cards (MDI code tags, a colleague with a check, the cog, the flask, three
# checks) linked by our arrows, a dashed arrow back to the code, and a check and a cross. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LINE="#c7d3df"; SOFT="#8aa0b8"
COLS=[R,BL,G,PK,OR]
def commit_(x,y,r,c=B):
    """A commit: a white disc with a shadow and a dot in colour c."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r*.5)}" fill="{c}"/>'
def check_(x,y,r):
    """A passing change: our check badge on a white disc with a shadow."""
    return disc_badge('check-circle-solid',x,y,r,G)
def br(x1,x2,y,up,c,w=12,h=90,dots=1,r=None):
    """A branch from x1 to x2 on the line at y, h above (up) or below it, with dots commits on it."""
    d=-h if up else h; xm=(x1+x2)/2; r=r or w*1.5
    o=f'<path d="M{x1} {y} C{x1+20} {y+d} {x1+30} {y+d} {xm-(x2-x1)*.25:.0f} {y+d} H{xm+(x2-x1)*.25:.0f} C{x2-30} {y+d} {x2-20} {y+d} {x2} {y}" {st(w,c)}/>'
    for k in range(dots):
        o+=commit_(xm if dots==1 else x1+(x2-x1)*(k+1)/(dots+1),y+d,r,c)
    return o
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=curve("M360 500 H1250",B,20)
for i in range(5):
    x=400+i*160; up=i%2==0
    o+=br(x,x+140,500,up,COLS[i],14,130,r=24)+check_(x+70,500+(-205 if up else 205),26)
for i in range(6): o+=commit_(400+i*160,500,24)
header('continuous-integration-illustration',o)
# stages
stage('continuous-integration-code',f'<path d="M50 175 H350" {st(14,LINE)}/><path d="M130 175 Q150 90 230 90 H270" {st(12,R)}/>'+commit_(130,175,24)+commit_(285,90,24,R))
stage('continuous-integration-review',card(80,45,240,170,"#fff",14)+person(135,100,.9,SKIN[1])
      +''.join(f'<rect x="185" y="{80+k*30}" width="{[100,70,90][k]}" height="12" rx="6" fill="{LINE}"/>' for k in range(3))+check_(312,205,22))
stage('continuous-integration-build',card(55,55,150,150,"#fff",14)+icon('cog',130,130,100,"#5d7a99")
      +card(215,55,150,150,"#fff",14)+icon('flask',290,130,100,G))
stage('continuous-integration-feedback',card(80,50,240,160,"#fff",14)
      +''.join(ok(120,90+k*40,15)+f'<rect x="148" y="{84+k*40}" width="{[130,105,150][k]}" height="12" rx="6" fill="{LINE}"/>' for k in range(3)))
# small and often, not big and rare
o=f'<rect x="40" y="40" width="1120" height="340" rx="24" fill="#eef2f6"/><rect x="40" y="420" width="1120" height="340" rx="24" fill="#eef2f6"/>'
o+=f'<path d="M100 290 H1100" {st(16,B)}/>'
for i in range(6):
    x=120+i*165; o+=br(x,x+120,290,True,(COLS+[R])[i],12,120,r=20)+check_(x+60,115,24)
o+=f'<path d="M100 690 H1100" {st(16,B)}/>'
for k,c in enumerate((G,BL,R)):
    h=220-k*50
    o+=f'<path d="M140 690 C160 {690-h} 180 {690-h} 220 {690-h} H880 C920 {690-h} 940 {690-h} 960 690" {st(12,c)}/>'
    o+=''.join(commit_(280+j*130,690-h,16,c) for j in range(5))
o+=disc_badge('warning-circle-solid',960,690,48,P)
panel('continuous-integration-small-changes',o)
# the integration loop
o=''
items=[(R,icon('code-tags',0,0,120,R)),(BL,person(-40,-40,.9,SKIN[1])+check_(40,10,22)),(B,icon('cog',0,0,110,"#5d7a99")),(G,icon('flask',0,0,110,G)),("#5d7a99",''.join(ok(-40+k*40,0,17) for k in range(3)))]
pos=[(80,80),(460,80),(840,80),(840,420),(460,420)]
for (x,y),(c,b) in zip(pos,items): o+=icard(x,y,280,240,c,f'<g transform="translate({x+140} {y+130})">{b}</g>')
o+=arrow(370,200,448,200,R,ARROW_PN)+arrow(750,200,828,200,R,ARROW_PN)+arrow(980,330,980,408,R,ARROW_PN)+arrow(830,540,752,540,R,ARROW_PN)
o+=f'<path d="M450 560 H220 V335" {st(ARROW_PN,R)} stroke-dasharray="1 22" {HEAD}/>'   # back to the code
o+=ok(170,720,36)+bad(290,720,36)
panel('continuous-integration-loop',o)
