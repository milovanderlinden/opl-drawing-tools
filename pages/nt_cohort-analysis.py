# Cohort Analysis: the header and four stages, with icons from Material Design Icons. The header, on our board: six
# cohorts, one per row, each a light pill with four people, next to a triangle of cells that grow lighter from left to
# right (fewer users come back each period); one cohort is outlined in orange. The stages: three cohorts under a
# calendar, a person with an arrow coming back, the triangle of the cohort table, and two retention curves with a dashed
# line where a change was released. The retention example and the whiteboard photo are kept as they are.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
SOFT="#8aa0b8"
FADE=(1,.72,.56,.46,.38,.32)   # the opacity of a cell, per period
COH=[Y,BL,PK,LG,OR,Y]

def people(x,y,n,w,gap):
    return ''.join(icon('account',x+k*gap,y,w,SKIN[(k*3+n)%4]) for k in range(4))
def triangle(x,y,cw,ch,gx,gy,rx,rows=6):
    return ''.join(f'<rect x="{x+c*(cw+gx)}" y="{y+r*(ch+gy)}" width="{cw}" height="{ch}" rx="{rx}" fill="{B}" opacity="{FADE[c]}"/>'
                   for r in range(rows) for c in range(rows-r))

# ---------- the header ----------
BX,BY,BW,BH=240,200,1120,600
o=card(BX,BY,BW,BH,rx=20)
for r in range(6):
    y=240+r*90
    o+=f'<rect x="300" y="{y}" width="200" height="70" rx="14" fill="{COH[r]}"/>'+people(333,y+35,r,46,45)
o+=triangle(540,240,110,70,20,20,12)
o+=f'<rect x="528" y="{240+3*90-12}" width="{3*130+4}" height="94" rx="20" fill="none" stroke="{R}" stroke-width="8"/>'
header('cohort-analysis-illustration',o)

# ---------- the stages ----------
o=''
for k in range(3):
    x=55+k*105
    o+=icon('calendar',x+45,38,44,B)+f'<rect x="{x}" y="72" width="90" height="168" rx="14" fill="{COH[k]}"/>'
    o+=''.join(icon('account',x+25+(j%2)*40,x*0+112+(j//2)*72,40,SKIN[(j+k)%4]) for j in range(4))
stage('cohort-analysis-define',o)

cx,cy,r=250,125,78
pt=lambda a:f'{_n(cx+r*math.cos(math.radians(a)))} {_n(cy+r*math.sin(math.radians(a)))}'
stage('cohort-analysis-metric',icon('account',140,150,150,SKIN[0])+curve(f'M{pt(115)} A{r} {r} 0 1 0 {pt(228)}',R,ARROW_ST*1.6))

stage('cohort-analysis-table',triangle(31,21,50,30,8,8,6))

o=f'<path d="M70 30 V225 H350" {st(6,SOFT)}/>'
o+=f'<path d="M190 40 V215" {st(5,R)} stroke-dasharray="12 10"/>'
o+=f'<path d="M80 50 C140 110 220 175 330 200" {st(8,SOFT)}/><circle cx="330" cy="200" r="10" fill="{SOFT}"/>'
o+=f'<path d="M80 50 C150 90 220 115 330 128" {st(8,G)}/><circle cx="330" cy="128" r="10" fill="{G}"/>'
stage('cohort-analysis-compare',o)
