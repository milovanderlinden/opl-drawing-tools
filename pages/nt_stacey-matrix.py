import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
ZS=["#ffe7a8","#cfe8b0","#bfe0f0","#e3c6ee"]
def matrix(x0,y0,S,icons=True,dots=()):
    # origin bottom-left (x0,y0); size S
    o=f'<clipPath id="mc{x0}{y0}"><rect x="{x0}" y="{y0-S}" width="{S}" height="{S}" rx="16"/></clipPath><g clip-path="url(#mc{x0}{y0})"><rect x="{x0}" y="{y0-S}" width="{S}" height="{S}" fill="{ZS[3]}"/>'
    for r,c in ((1.25,ZS[2]),(0.72,ZS[1]),(0.4,ZS[0])):
        o+=f'<circle cx="{x0}" cy="{y0}" r="{S*r:.0f}" fill="{c}"/>'
    o+=f'<circle cx="{x0+S}" cy="{y0-S}" r="{S*.32:.0f}" fill="{ZS[3]}"/></g>'
    o+=f'<path d="M{x0} {y0-S-20} V{y0} H{x0+S+20}" {st(9,B)}/><path d="M{x0-14} {y0-S-4} L{x0} {y0-S-24} L{x0+14} {y0-S-4}" {st(9,B)}/><path d="M{x0+S+4} {y0-14} L{x0+S+24} {y0} L{x0+S+4} {y0+14}" {st(9,B)}/>'
    if icons:
        k=S/400
        o+=acc(x0+S*.15,y0-S*.17,.5*k)
        o+=gear(x0+S*.42,y0-S*.36,int(36*k),G)
        o+=flask(x0+S*.64,y0-S*.66-50*k,.7*k,BL)
        o+=excl(x0+S*.86,y0-S*.86,int(34*k),P)
    for (dx,dy,c) in dots:
        o+=f'<circle cx="{x0+S*dx:.0f}" cy="{y0-S*dy:.0f}" r="{S*.035:.0f}" fill="{c}" stroke="#fff" stroke-width="4"/>'
    return o
o=matrix(470,780,560)+person(1110,600,1.2,SKIN[2])+f'<path d="M1090 655 L990 595" {st(14,SKIN[2])}/>'
header('stacey-matrix-illustration',safe(o,1.0,790,500))
# stages
def mini(x,y,S,b=''): return matrix(x,y,S,False)+b
s1=doc(150,40,1.4)+qmark(300,140,1.0,R)
s2=f'<path d="M60 130 H340" {st(8,B)}/><path d="M326 116 L344 130 L326 144" {st(8,B)}/>'+mag(110,130,40,B)+qmark(300,80,.8,P)
s3=group(140,90,SKIN[1],1.4)+f'<path d="M230 40 V220" {st(0,B)}/>'+group(270,90,SKIN[3],1.4)+cross(205,70,1.0,R,6)
s4=mini(130,230,200)+f'<circle cx="230" cy="130" r="14" fill="{R}" stroke="#fff" stroke-width="4"/>'
s5=f'<rect x="196" y="60" width="10" height="170" fill="{B}"/><path d="M206 70 H300 L326 92 L300 114 H206Z" fill="{G}"/><path d="M196 124 H110 L84 146 L110 168 H196Z" fill="{OR}"/>'
s6=mini(120,230,200)+f'<path d="M300 60 A60 60 0 1 1 290 190" {st(7,G)}/><path d="M276 176 L292 192 L272 208" {st(7,G)}/>'
for n,b in (('define',s1),('certainty',s2),('agreement',s3),('plot',s4),('approach',s5),('monitor',s6)): stage('stacey-matrix-'+n,b)
# panel: several decisions plotted
o=matrix(330,720,620,True,((.27,.3,R),(.32,.12,R),(.55,.5,R),(.25,.7,R),(.8,.3,R)))
panel('stacey-matrix-plotted',o)
print('ok')
