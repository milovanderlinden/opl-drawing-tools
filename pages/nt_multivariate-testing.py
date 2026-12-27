# Multivariate Testing: the header, five stages and the full-versus-fractional panel, in the style of Split Testing:
# white pages with a shadow, our arrows, check badges and MDI symbols. Two factors: the image (an orange circle or a
# red triangle, MDI circle and triangle) and the button (green and square, or blue and rounded). The header, on our
# board: a group (MDI account-group) fans out along four arrows over the four combinations, next to a bar chart where
# one bar is much taller, with a check. The stages: factors (a page with its image and button on light orange discs,
# and the options beside it), combine (the four pages), split (the group and four arrows to four small pages),
# analyse (the bar chart with a dashed line) and best (the winning page with a check). The panel: a full factorial
# test (four pages, each checked) and a fractional one (two clear and checked, two faded). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
CA,CB=G,BL; LINE="#c7d3df"; SOFT="#8aa0b8"; TINT="#e3e9f0"
def page(x,y,w,h,btn,hero,mark=False):
    """A web page: a white card with a grey top bar, an image (0: an orange circle, 1: a red triangle), a line and a
    button (0: green and square, 1: blue and rounded). mark puts light orange discs behind the image and the button."""
    o=card(x,y,w,h,"#fff",max(6,w*.05))+f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h*.1)}" rx="{_n(max(6,w*.05))}" fill="{LINE}"/><rect x="{_n(x)}" y="{_n(y+h*.05)}" width="{_n(w)}" height="{_n(h*.05)}" fill="{LINE}"/>'
    cx,cy,s=x+w*.5,y+h*.36,h*.36
    bx,by,bw,bh=x+w*.25,y+h*.74,w*.5,h*.13
    if mark: o+=f'<circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(s*.6)}" fill="{R}" opacity=".16"/><circle cx="{_n(bx+bw/2)}" cy="{_n(by+bh/2)}" r="{_n(bw*.45)}" fill="{R}" opacity=".16"/>'
    o+=icon('circle',cx,cy,s,OR) if hero==0 else icon('triangle',cx,cy,s,P)
    o+=f'<rect x="{_n(x+w*.15)}" y="{_n(y+h*.6)}" width="{_n(w*.7)}" height="{_n(h*.05)}" rx="{_n(h*.025)}" fill="{TINT}"/>'
    return o+f'<rect x="{_n(bx)}" y="{_n(by)}" width="{_n(bw)}" height="{_n(bh)}" rx="{_n(bh/2 if btn else h*.025)}" fill="{CB if btn else CA}"/>'
def grid(x,y,w,h,gap,dim=(),checks=()):
    o=''
    for i in range(2):
        for j in range(2):
            px,py=x+j*(w+gap),y+i*(h+gap); p=page(px,py,w,h,j,i)
            o+=(f'<g opacity=".25">{p}</g>' if (i,j) in dim else p)
            if (i,j) in checks: o+=disc_badge('check-circle-solid',px+w-4,py+4,w*.12,G)
    return o
def bars(x,y,w,h,vals,win=3,trend=False):
    """A bar chart on a white card, the bars green and blue in turn; a check on bar win; trend adds a dashed line."""
    o=card(x,y,w,h,"#fff",14)+f'<path d="M{_n(x+w*.1)} {_n(y+h*.86)} H{_n(x+w*.9)}" {st(max(4,w*.02),SOFT)}/>'
    n=len(vals); slot=w*.8/n; bw=slot*.7; base=y+h*.86; top=h*.64
    for k,v in enumerate(vals):
        bx=x+w*.1+k*slot+(slot-bw)/2
        o+=f'<rect x="{_n(bx)}" y="{_n(base-top*v)}" width="{_n(bw)}" height="{_n(top*v)}" rx="{_n(bw*.12)}" fill="{(CA,CB)[k%2]}"/>'
        if k==win and not trend: o+=disc_badge('check-circle-solid',bx+bw/2,base-top*v-w*.1,w*.065,G)
    if trend: o+=f'<path d="M{_n(x+w*.14)} {_n(base-top*.5)} L{_n(x+w*.86)} {_n(base-top*1.08)}" stroke="{R}" stroke-width="{_n(max(4,w*.02))}" stroke-dasharray="12 9" stroke-linecap="round"/>'
    return o
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=icon('account-group',360,500,180,SKIN[2])
for yy in (335,415,585,665): o+=curve(f'M450 500 Q520 {yy} 575 {yy}',R,ARROW_PN)
o+=grid(600,250,150,200,30)
o+=bars(1010,360,290,280,[.3,.5,.4,.95])
header('multivariate-testing-illustration',o)
# stages
s1=page(50,40,130,180,0,0,True)+icon('circle',250,85,60,OR)+icon('triangle',320,85,60,P)
s1+=f'<rect x="222" y="160" width="56" height="26" rx="5" fill="{CA}"/><rect x="292" y="160" width="56" height="26" rx="13" fill="{CB}"/>'
s2=grid(110,15,80,108,14)
s3=icon('account-group',95,130,130,SKIN[2])+''.join(curve(f'M160 130 Q200 {yy} 245 {yy}',R,5) for yy in (38,98,162,222))+''.join(page(262,yy-26,40,52,j%2,j//2) for j,yy in enumerate((38,98,162,222)))
s4=bars(80,25,240,210,[.3,.55,.45,.95],trend=True)
s5=page(130,30,140,190,1,1)+disc_badge('check-circle-solid',272,40,26,G)
for n,b in (('factors',s1),('combine',s2),('split',s3),('analyse',s4),('best',s5)): stage('multivariate-testing-'+n,b)
# panel: full factorial versus fractional
o=grid(110,150,170,230,30,checks=((0,0),(0,1),(1,0),(1,1)))+grid(720,150,170,230,30,dim=((0,1),(1,0)),checks=((0,0),(1,1)))
o+=f'<path d="M600 130 V700" stroke="{LINE}" stroke-width="6" stroke-dasharray="14 12" stroke-linecap="round"/>'
panel('multivariate-testing-factorial',o)
