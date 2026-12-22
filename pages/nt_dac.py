import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
K="#1f2d3d"
def term(x,y,s=1,c=B):
    return (f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{100*s:.0f}" rx="{16*s:.0f}" fill="{c}"/></g>'
      f'<path d="M{x-34*s:.0f} {y-22*s:.0f} L{x-8*s:.0f} {y} L{x-34*s:.0f} {y+22*s:.0f}" {st(10*s,"#fff")}/><path d="M{x+4*s:.0f} {y+24*s:.0f} H{x+34*s:.0f}" {st(10*s,"#fff")}/>')
def mdoc(x,y,s=1):
    # a text file with lightweight markup: heading bar, hash marks, lines
    o=f'<g filter="url(#sh)"><path d="M{x} {y} H{x+70*s:.0f} L{x+94*s:.0f} {y+24*s:.0f} V{y+120*s:.0f} H{x}Z" fill="#fff"/></g>'
    o+=f'<path d="M{x+70*s:.0f} {y} V{y+24*s:.0f} H{x+94*s:.0f}" fill="#e3e9f0"/>'
    o+=f'<rect x="{x+12*s:.0f}" y="{y+30*s:.0f}" width="{50*s:.0f}" height="{11*s:.0f}" rx="{4*s:.0f}" fill="{R}"/>'
    o+=''.join(f'<rect x="{x+12*s:.0f}" y="{y+(54+k*17)*s:.0f}" width="{[70,56,64,40][k]*s:.0f}" height="{7*s:.0f}" rx="{3*s:.0f}" fill="#9aa7b5"/>' for k in range(4))
    return o
def cfile(x,y,s=1):
    o=f'<g filter="url(#sh)"><path d="M{x} {y} H{x+70*s:.0f} L{x+94*s:.0f} {y+24*s:.0f} V{y+120*s:.0f} H{x}Z" fill="{K}"/></g>'
    return o+code(x+47*s,y+68*s,.62*s,"#76b82a")
def vline(x,y1,y2,w=8,c="#c7d3df"): return f'<path d="M{x} {y1} V{y2}" {st(w,c)}/>'
def diagram(x,y,s=1):
    # boxes linked by lines, a generated diagram
    o=f'<path d="M{x} {y} H{x+90*s:.0f} M{x+45*s:.0f} {y} V{y+70*s:.0f}" {st(6*s,B)}/>'
    for cx,cy,c in ((x,y,BL),(x+90*s,y,LG),(x+45*s,y+70*s,OR)):
        o+=f'<rect x="{cx-26*s:.0f}" y="{cy-20*s:.0f}" width="{52*s:.0f}" height="{40*s:.0f}" rx="{8*s:.0f}" fill="{c}" stroke="{B}" stroke-width="{5*s:.1f}"/>'
    return o

# ---------- header ----------
o=vline(525,470,660)+vline(745,470,660)
o+=mdoc(440,250,1.8)+cfile(660,250,1.8)
o+=gitline(635,700,2.0)
o+=arrow(830,700,880,700,R,9)
o+=gear(950,700,58,B,9,"#e3e9f0")
o+=arrow(1000,650,1050,500,R,9)
o+=window(950,250,220,200,star=False)+ok(1140,450,30)
header('docs-as-code-illustration',o)

# ---------- flow panel ----------
o=''
# source control
o+=mdoc(110,170,1.5)+gitline(180,500,1.4)+vline(180,360,470)
# build
o+=arrow(330,330,450,330,R,9)
o+=term(600,250,1.3)+gear(600,420,52,B,9,"#fff")
# review below build
o+=arrow(600,490,600,560,"#9aa7b5",7)+arrow(600,560,600,490,"#9aa7b5",7)
o+=person(540,660,1.05,SKIN[1])+mag(650,600,34,B)+ok(690,660,26)
# hosted
o+=arrow(740,330,860,330,R,9)
o+=window(880,190,250,230,star=False)+person(960,560,1.1,SKIN[0])+person(1060,575,1.0,SKIN[2])
panel('docs-as-code-flow',o)

# ---------- team panel ----------
o=''
for x,c in ((220,SKIN[0]),(600,P),(980,SKIN[2])):
    o+=person(x,300,1.25,c)
o+=laptop(280,250,B)+mdoc(660,220,.9)+mag(1080,280,32,B)
for x in (220,600,980): o+=arrow(x,420,600+(x-600)*.25,540,"#9aa7b5",7)
o+=mdoc(530,560,1.5)+ok(700,700,30)
panel('docs-as-code-team',o)

# ---------- stages ----------
stage('docs-as-code-markup', mdoc(110,60,1.2)+cfile(220,60,1.2))
stage('docs-as-code-version', gitline(200,110,1.4,B,G)+mdoc(155,150,.6)+'')
stage('docs-as-code-generate', gear(110,130,46,B,9,"#e3e9f0")+arrow(170,130,220,130,R,7)+diagram(260,100,1.0))
stage('docs-as-code-test', mdoc(110,60,1.2)+mag(270,120,36,B)+ok(300,190,24))
stage('docs-as-code-publish', term(110,130,.9)+arrow(180,130,230,130,R,7)+window(245,60,130,130,star=False))
print('ok')
