# Funnel Analysis: the header, two panels, five stages and the web shop example, with icons from Material Design
# Icons. The header, on our board: a funnel with people (dots) falling through it, green ones reaching the end and a
# green tick, grey ones dropping off around it. The steps panel: a bar per step under its icon on a white disc
# (eye-solid, tune, cart-plus, credit-card and a green tick), with a pale block for those who dropped off. The compare
# panel: the funnel before and after a change. The web shop example (funnel-analysis.webp) is a hand drawing, kept as it is.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
GR="#c7d3df"
rnd=random.Random(2)

# ---------- the header ----------
BX,BY,BW,BH=240,200,1120,600
o=card(BX,BY,BW,BH,rx=20)
F='M480 250 H1120 L880 540 V745 H720 V540Z'
o+=f'<path d="{F}" fill="{BL}" opacity=".35"/><path d="{F}" fill="none" stroke="{B}" stroke-width="10" stroke-linejoin="round"/>'
for k in range(25):
    y=280+k*18; half=320-(y-250)*240/290 if y<540 else 80
    x=800+(rnd.random()*2-1)*(half-30)
    if y<735: o+=f'<circle cx="{x:.0f}" cy="{y}" r="14" fill="{G if y>540 else B}"/>'
for x,y in ((420,330),(1180,400),(400,480),(1200,300),(1130,560),(470,620)): o+=f'<circle cx="{x}" cy="{y}" r="14" fill="{GR}"/>'
o+=disc_badge('check-circle-solid',955,740,34,G)
header('funnel-analysis-illustration',o)

# ---------- the steps ----------
steps=[(1.0,'eye-solid'),(.5,'tune'),(.3,'cart-plus'),(.1,'credit-card'),(.08,None)]
o=''
for k,(f,name) in enumerate(steps):
    x=110+k*240; h=560*f+20
    o+=icon_disc(x+60,130,name,B) if name else disc_badge('check-circle-solid',x+60,130,DISC_R-4,G)
    o+=f'<rect x="{x}" y="{760-h:.0f}" width="120" height="{h:.0f}" rx="10" fill="{G if k==4 else B}"/>'
    if k<4:
        nh=560*steps[k+1][0]+20
        o+=f'<rect x="{x+240}" y="{760-h:.0f}" width="120" height="{h-nh:.0f}" rx="10" fill="{P}" opacity=".18"/>'
panel('funnel-analysis-steps',o)

# ---------- before and after ----------
def funnel(x0,vals,hl=None):
    return ''.join(f'<rect x="{x0+200-360*v/2:.0f}" y="{200+k*110}" width="{360*v:.0f}" height="80" rx="10" fill="{G if k==hl else B}"/>' for k,v in enumerate(vals))
o=card(60,120,500,600)+card(640,120,500,600)+funnel(110,[1,.5,.3,.1,.08])+funnel(690,[1,.5,.45,.18,.15],2)+arrow(565,420,635,420,R,ARROW_PN)
panel('funnel-analysis-compare',o)

# ---------- the stages ----------
stage('funnel-analysis-goal',icon('triangle-flag',200,130,150,G))   # MDI flag-triangle
stage('funnel-analysis-collect',icon('database-solid',140,130,120,B)+icon('chart-line',275,130,120,R))
stage('funnel-analysis-dropoff',''.join(f'<rect x="{90+k*60}" y="{200-hh}" width="44" height="{hh}" rx="5" fill="{B}"/>' for k,hh in enumerate((150,90,60,25,20))))
stage('funnel-analysis-experiment',icon('ab-testing',145,130,140,B)+icon('flask',285,130,110,R))
stage('funnel-analysis-decide',icon('account-group',140,130,150,SKIN[1])+disc_badge('check-circle-solid',285,125,42,G))
