import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LGN='#cfe9b8'; LYL='#fbe8a6'; LRD='#f6c1b5'
def grid(x,y,cw,ch,s=1):
    cols=[[LYL,LGN,LGN],[LRD,LYL,LGN],[LRD,LRD,LYL]]  # rows value high->low, cols urgency low->high
    o=''
    for r in range(3):
        for c in range(3):
            o+=f'<rect x="{x+c*cw:.0f}" y="{y+r*ch:.0f}" width="{cw-10*s:.0f}" height="{ch-10*s:.0f}" rx="{8*s:.0f}" fill="{cols[r][c]}"/>'
    import random; random.seed(4)
    for k in range(9):
        r=random.randrange(3); c=random.randrange(3)
        nx=x+c*cw+15*s+random.random()*(cw-80*s); ny=y+r*ch+15*s+random.random()*(ch-80*s)
        o+=note(nx,ny,50*s,50*s,"#fff7c2",random.choice([-6,-3,3,6]),0)
    return o
def flame(x,y,s=1): return fire_alert(x,y-50*s,y+46*s)   # the fire-alert icon
def gem(x,y,s=1): return f'<path d="M{x-40*s:.0f} {y-14*s:.0f} L{x-22*s:.0f} {y-36*s:.0f} H{x+22*s:.0f} L{x+40*s:.0f} {y-14*s:.0f} L{x} {y+40*s:.0f}Z" fill="{BL}" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/><path d="M{x-40*s:.0f} {y-14*s:.0f} H{x+40*s:.0f} M{x-12*s:.0f} {y-14*s:.0f} L{x} {y+40*s:.0f} L{x+12*s:.0f} {y-14*s:.0f}" {st(4*s,B)}/>'
def hourglass(x,y,s=1): return f'<path d="M{x-30*s:.0f} {y-44*s:.0f} H{x+30*s:.0f} L{x+4*s:.0f} {y} L{x+30*s:.0f} {y+44*s:.0f} H{x-30*s:.0f} L{x-4*s:.0f} {y} Z" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}" stroke-linejoin="round"/><path d="M{x-16*s:.0f} {y+36*s:.0f} H{x+16*s:.0f} L{x} {y+18*s:.0f}Z" fill="{Y}"/><path d="M{x-18*s:.0f} {y-34*s:.0f} H{x+18*s:.0f} L{x} {y-14*s:.0f}Z" fill="{Y}"/>'
H=grid(560,230,180,180,1.0)
H+=gem(480,320,.9)+gem(480,500,.6)+gem(480,670,.35)
H+=flame(650,800,.4)+flame(830,800,.6)+flame(1010,800,.8) if False else ''
H+=arrow(560,800,1080,800,R,8)+flame(1120,790,.5)
header('vue-your-priorities-illustration',safe(H,.92,800,520))
stage('vue-your-priorities-value',gem(200,130,1.8))
stage('vue-your-priorities-urgency',flame(200,130,1.7))
stage('vue-your-priorities-effort',hourglass(200,130,1.7))
print('ok')

# John Cutler's two boards, with their words (allowed_text, fit_sticky), in vector (2026-12-28). The emoji of the
# original are MDI icons: emoticon-happy for less urgent, fire for more urgent, and currency-usd, cash, bank and
# emoticon-happy for value.
GC_,YC_,RC_="#d9ecc9","#f8e3a1","#f5dcdc"
PAT=[["GYR","GGY","GGG"],["YRR","GYR","GGY"],["RRR","YRR","GYR"]]
EFF=("1-3MO","1-3Q","1-3Y")
# VUE: value, urgency, effort.
o=icon('emoticon-happy',243,45,50,"#f2b705")+allowed_text(404,42,"LESS URGENT",18,B,True)+allowed_text(570,42,"MORE URGENT",18,B,True)
o+=arrow(470,58,358,58,B,2.5)+arrow(506,58,618,58,B,2.5)+icon('fire',705,42,50,R)+icon('fire',742,42,50,R)
VAL=['currency-usd','cash','emoticon-happy','bank']
for (l,y0,y1,rows) in (("KILLER",118,245,[5,5,5]),("BONUS",282,410,[2,5]),("MEH",450,578,[2])):
    o+=f'<rect x="168" y="{y0}" width="30" height="{y1-y0}" fill="#5b7290"/><g transform="rotate(-90 183 {(y0+y1)/2})">'+allowed_text(183,(y0+y1)/2+7,l,19,"#fff",True)+'</g>'
    for r,n in enumerate(rows):
        yy=(y0+y1)/2+(r-(len(rows)-1)/2)*26
        o+=''.join(icon(VAL[(i+r)%4],132-(n-1-i)*24 if n<5 else 36+i*24,yy,20,B) for i in range(n))
o+=f'<rect x="214" y="92" width="553" height="535" fill="#fff" stroke="#c7d3df" stroke-width="1.5"/>'
for r in range(3):
    for c in range(3):
        bx,by=[222,402,586][c],[102,276,452][r]
        o+=f'<rect x="{bx}" y="{by}" width="172" height="165" rx="3" fill="#f4f6f9"/>'
        for k in range(3):
            o+=f'<rect x="{bx+8+k*57}" y="{by+26}" width="49" height="136" fill="{dict(G=GC_,Y=YC_,R=RC_)[PAT[r][c][k]]}"/>'+allowed_text(bx+32.5+k*57,by+19,EFF[k],10,B,True)
for x,l in ((214,"WHENEVER"),(401,"SOON"),(587,"ASAP")):
    o+=f'<rect x="{x}" y="640" width="180" height="60" fill="#5b7290"/>'+allowed_text(x+90,678,l,22,"#fff",True)
for x,y,s in ((672,174,"Reduce Downtime Per Site from X to Y"),(307,355,"New Integrations to Boost Enterprise X"),(363,332,"Project Mosaic"),
              (433,348,"Achieve TrueSite Projections (Product Launch with Low Adoption)"),(489,383,"Cross-Product Analytics and Segmentation"),
              (617,351,"Data Quality GPT (building on the FooBar Legacy)"),(308,510,"Increase Win Ratio Against X (Close gap)"),(311,569,"Self Service Onboarding"),
              (253,548,"Reduce Infrastructure Costs"),(435,518,"Refinements to existing integrations (SAP, SFDC, Zoom, etc.)")):
    o+=fit_sticky(x,y,"#fff59d",s,42,9,0,B)
panel('vue-your-priorities-board-template',f'<g transform="scale(2)">{o}</g>',1600,1432)
# CD3: cost of delay divided by duration.
G2,Y2,R2="#b7e1a1","#ffe07a","#f9a08a"
o=allowed_text(40,66,"CD3 = COD / DURATION",46,B,True,"start")
for l,y in (("GAME CHANGER",180),("OPTIMIZER",330),("TWEAK",478)):
    o+=f'<g transform="rotate(-90 30 {y})">'+allowed_text(30,y+6,l,15,B,True)+'</g>'
o+=f'<rect x="56" y="98" width="495" height="458" fill="#fff" stroke="#c7d3df" stroke-width="1.5"/>'
NOTES=[[[1,2,1],[0,3,2],[1,1,0]],[[3,4,2],[3,2,1],[0,0,1]],[[0,4,2],[1,0,2],[0,1,0]]]
for r in range(3):
    for c in range(3):
        bx,by=[62,224,388][c],[106,256,404][r]
        for k in range(3):
            x=bx+3+k*52
            o+=f'<rect x="{x}" y="{by}" width="50" height="144" fill="{dict(G=G2,Y=Y2,R=R2)[PAT[r][c][k]]}"/>'+allowed_text(x+25,by+20,EFF[k],11,B,True)
            o+=''.join(sticky(x+18+((i*13)%16),by+48+i*24,"#fff59d",(i%3-1)*4,0,14) for i in range(NOTES[r][c][k]))
for y,c,l in ((157,G2,"Highest CD3"),(256,Y2,"Med. CD3"),(355,R2,"Low CD3")):
    o+=f'<rect x="564" y="{y}" width="208" height="88" fill="{c}"/>'+allowed_text(668,y+52,l,21,B)
for (x,l,fill,txt) in ((56,"WHENEVER","#fff","\u201cWhenever\u201d represents the lowest band of urgency. What this means is that the total value isn't massively affected by delay. Most cost-reducing initiatives would normally fall into this band. Other initiatives where there is little or no competition, might also initially fall in this band."),
                       (223,"SOON","#eef7e0","\u201cSoon\u201d represents the middle band of urgency. If we don't deliver this Soon, then the value will start to decline or the risk of loss increase \u2013 reduced market share, reduced opportunity size. Whether Soon means in a matter of days, weeks or months you will need to decide for your context, given the distribution of urgency you are dealing with."),
                       (390,"ASAP","#fde3da","\u201cASAP\u201d represents the highest band of urgency. If we don't deliver this ASAP, then the value (whatever total value that might be) will quickly evaporate \u2013 someone will get there before us or the opportunity (however big or small) will be massively impaired.")):
    w=163 if x<390 else 161
    o+=f'<rect x="{x}" y="562" width="{w}" height="18" fill="#5b7290"/>'+allowed_text(x+w/2,575,l,9,"#fff",True)
    o+=f'<rect x="{x}" y="584" width="{w}" height="54" fill="{fill}" stroke="#5b7290" stroke-width="1"/>'+allowed_para(x+4,592,txt,w-8,5,B,lh=1.3)
for x0,x1,items in ((56,302,("Saturated market with established players","Evergreen demand","Long-lasting consumer preferences","Extended compliance period","Flexible contract terms","Stable technology platforms","Market monopoly","Absence of upcoming competitor launches","Non-critical quality concerns","Unlikely to impact enterprise value","Low public visibility","Fixed or slowly incremental costs","Observe and wait to learn")),
                    (306,551,("First-mover advantage","Seasonal cycles","Short-lived trend or fad","Regulatory deadline","Contractual obligation","Technology obsolescence","Market competition","Preemptive marketing","Critical quality issue","Rapid erosion of enterprise value","Irreversible brand equity damage","Rapidly compounding costs","Act immediately to learn"))):
    o+=f'<rect x="{x0}" y="645" width="{x1-x0}" height="112" fill="#fff" stroke="#5b7290" stroke-width="1"/>'+''.join(allowed_text((x0+x1)/2,658+i*7.7,s,5.4,B) for i,s in enumerate(items))
panel('vue-your-priorities-cd3-board',f'<g transform="scale(2)">{o}</g>',1600,1548)
