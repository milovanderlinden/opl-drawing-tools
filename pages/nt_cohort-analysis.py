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

# The retention table, with its words (allowed_text), all in vector (2026-12-28): six sign-up cohorts, their new users,
# the share still active per week as cells shaded darker for more, the release of the new onboarding as a dashed line
# and its note.
RET=[("1-7 Mar","1,210",[100,62,45,38,33,30]),("8-14 Mar","1,342",[100,58,41,35,31]),("15-21 Mar","1,180",[100,60,44,37]),
     ("22-28 Mar","1,415",[100,74,63]),("29 Mar-4 Apr","1,505",[100,77]),("5-11 Apr","1,388",[100])]
def shade(v):
    """Dark blue at 100%, lighter for less: a mix of B and a light blue grey."""
    f=max(0,min(1,(v-25)/75)); a=(0x15,0x42,0x73); b=(0xa9,0xb9,0xcf)
    return '#'+''.join(f'{round(b[i]+(a[i]-b[i])*f):02x}' for i in range(3))
W,H=1500,646; X0=420; CWD=158
o=allowed_text(40,58,'Weekly retention per sign-up cohort',36,B,True,anchor="start")
o+=allowed_text(40,132,'Cohort',22,"#5b7290",True,anchor="start")+allowed_text(324,132,'New users',22,"#5b7290",True,anchor="end")
o+=''.join(allowed_text(X0+k*CWD+75,132,f'Week {k}',22,"#5b7290",True) for k in range(6))
for r,(c,n,vals) in enumerate(RET):
    y=152+r*77
    o+=allowed_text(40,y+44,c,22,B,True,anchor="start")+allowed_text(324,y+44,n,22,B,anchor="end")
    for k,v in enumerate(vals):
        o+=f'<rect x="{X0+k*CWD}" y="{y}" width="{CWD-6}" height="70" rx="8" fill="{shade(v)}"/>'+allowed_text(X0+k*CWD+75,y+44,f'{v}%',24,'#fff' if v>=55 else B,True)
o+=f'<path d="M30 {152+3*77-4} H1370" stroke="{R}" stroke-width="4" stroke-dasharray="14 8"/>'
o+=card(1046,440,326,110,"#fff3eb",rx=14).replace('<rect ',f'<rect stroke="{R}" stroke-width="3" ',1)
o+=allowed_text(1066,476,'22 Mar: new onboarding',20,P,True,anchor="start")+allowed_lines(1066,516,['Week 1 retention rises','from about 60% to 75%'],19,P,anchor="start")
panel('cohort-analysis-retention',o,W,H,white=False)
