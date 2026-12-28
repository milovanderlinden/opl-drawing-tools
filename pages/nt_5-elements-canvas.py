# 5 Elements Canvas: the header, the canvas with its two axes, the four groups in the quadrants (development,
# operations, product with the owner's star, architecture) and leadership in the centre, the pains as red circles
# with arrows to the groups they reach (the star is the solid star), and two notes with ideas; and the five element icons. No words.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

PART={'dev':'settings','ops':'shield-check','prod':'clipboard-check','arch':'cube','lead':'light-bulb'}
CX,CY=800,500
# The groups on white discs of the standard size (lib.icon_disc), so the arrows stop at radius DISC_R.
EL={'dev':(575,320,DISC_R),'ops':(1025,320,DISC_R),'prod':(575,680,DISC_R),'arch':(1025,680,DISC_R),'lead':(CX,CY,DISC_R)}
# Each group's light colour, for its element icon.
LIGHTS={'dev':LIGHT[1],'ops':LIGHT[3],'prod':LIGHT[2],'arch':LIGHT[5],'lead':LIGHT[0]}
AX='#a9bbcf'; LN='#6f8fb0'

def pain(x,y,r=22):
    """A pain: the solid minus-circle in red, on a white disc that shows through its minus."""
    return (f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r*.8:.1f}" fill="#fff"/>'
        +part('minus-circle-solid',x-r,y-r,2*r,2*r,R)+'</g>')
def to(p,k,gap=10):
    """An arrow from the pain at p to the edge of element k."""
    (x,y),(ex,ey,er)=p,EL[k]; d=math.hypot(ex-x,ey-y); ux,uy=(ex-x)/d,(ey-y)/d
    return curve(f'M{x+ux*24:.1f} {y+uy*24:.1f} L{ex-ux*(er+gap):.1f} {ey-uy*(er+gap):.1f}',LN,5)

PAINS=[((470,340),None),((500,440),None),((520,570),'prod'),((470,650),None),
       ((660,380),'lead'),((700,430),'prod'),((670,620),'lead'),
       ((940,390),'lead'),((930,580),'prod'),((975,620),None),
       ((1130,350),None),((1110,440),'arch'),((1130,640),None)]
o=f'<g stroke="{AX}" stroke-width="8" stroke-linecap="round">'
# Each axis as two halves from the centre, so both ends get the arrow head.
for x2,y2 in ((455,CY),(1145,CY),(CX,225),(CX,775)):   # inside the board, 25 from its edges
    o+=f'<line x1="{CX}" y1="{CY}" x2="{x2}" y2="{y2}" {HEAD}/>'
o+='</g>'
for p,k in PAINS:
    if k: o+=to(p,k)
for k,(x,y,r) in EL.items():
    o+=icon_disc(x,y,PART[k])
o+=f'<g filter="url(#sh)">{icon("star-solid",616,636,54,G)}</g>'  # at the top right of the clipboard, as on the Product panel
for p,k in PAINS: o+=pain(*p)
o+=sticky(705,300,Y,-4,3,NOTE,NOTE)+sticky(895,300,Y,3,3,NOTE,NOTE)
header('5-elements-canvas-illustration',o)

# The five element icons of the canvas: the group's icon on a white disc, on a transparent background.
for k,name in PART.items():
    element_icon('5-elements-canvas-'+k,LIGHTS[k],name)

# The worked example: the panels and the full canvas keep their text (allowed_text: the words matter here).
# The five group panels are all vector (2026-12-28): the group's icon on a white disc (r 164, the standard proportion for
# an icon 240 wide) with its name under it, and its pains as red circles with their words, as on the team's canvas.
SOFT_T="#7a8ca0"; FS_PAIN=16
NAME={'dev':'Development','ops':'Operations','prod':'Product','arch':'Architecture','lead':'Leadership'}
FOUR=[(960,288),(1420,288),(960,748),(1420,748)]; FIVE=[(808,326),(1188,326),(1570,326),(998,706),(1378,706)]
PANEL_PAINS={
    'dev':(FOUR,[["Low automation,","low morale"],["Slow feedback","loops, slow","release cycle"],["No engagement","with end users"],["Escalations, poor","perception of","dev capability"]]),
    'ops':(FIVE,[["Siloed teams,","low trust in","development"],["Heavy release","process, many","approval steps"],["Low morale"],["Accused of","being the","bottleneck or","straitjacket"],["Too few people","to solve","the issues"]]),
    'lead':([(960,518),(1420,518)],[["Risk-averse"],["Too much","management","time in","release boards"]]),
    'arch':([(960,288),(1420,288),(1190,748)],[["Accused of","restricting","developer","freedom"],["Architecture","standards not","implemented"],["Seen as an","ivory tower"]]),
    'prod':(FIVE,[["Speed to","market"],["Unable to","respond to","customers"],["Poor product","adoption"],["Poor product","market fit"],["Poor end-user","engagement"]]),
}
def pain_circle(x,y,r,lines,fs):
    """A pain: a red circle with a shadow and its words in white, centred."""
    o=f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="{P}"/></g>'
    for i,l in enumerate(lines): o+=allowed_text(x,y+(i-(len(lines)-1)/2)*fs*1.2+fs*.36,l,fs,"#fff",True)
    return o
for k,(spots,texts) in PANEL_PAINS.items():
    o=f'<rect width="1800" height="1040" fill="#f5f7f9"/>'
    o+=f'<g><g filter="url(#sh)"><circle cx="300" cy="460" r="164" fill="#fff"/></g>'+icon(PART[k],300,460,240)+'</g>'
    if k=='prod': o+=f'<g filter="url(#sh)">{icon("star-solid",436,548,170,G)}</g>'   # the owner's star
    o+=allowed_text(300,744,NAME[k],52,B,True)
    big=len(spots)!=5
    for (x,y),lines in zip(spots,texts): o+=pain_circle(x,y,215 if big else 176,lines,38 if big else 36)
    panel('5-elements-example-'+k,o,1800,1040)
# The full canvas, all in vector (2026-12-28), as the team's canvas had it: the problem across the top, the two axes
# with their words, the four groups in the corners and leadership in the centre, the 19 pains, the lines the team drew
# between them (straight, from centre to centre, under the circles), and the three sticky notes with ideas.
FP=[(876,422),(876,570),(690,568),(690,720),(1488,484),(1704,484),(1418,672),(1618,672),(1810,684),(1158,956),(1342,956),
    (580,1164),(766,1182),(954,1172),(662,1318),(860,1324),(1604,1230),(1796,1256),(1646,1408)]
FT=[["Low automation","Low morale"],["Slow feedback","loops","Slow release","cycle"],["No engagement","with end users"],
    ["Escalations,","poor perception","of dev capability"],["Siloed teams,","low trust in","development"],
    ["Gated, process-","heavy release","process, many","approval steps"],["Low morale"],["Accused of","being the","bottleneck or","straitjacket"],
    ["Low availability","of people to","solve the issues"],["Risk-averse"],["Too much","management","time in release","boards"],
    ["Speed to","market"],["Unable to","respond to","customer needs"],["Poor product","adoption"],["Poor product","market fit"],
    ["Poor end-user","engagement"],["Accused of","restricting","developer","freedom"],["Architecture","standards not","being","implemented"],
    ["Seen as an","ivory tower"]]
LEAD=(1246,872)
FL=[(0,5),(0,'L'),(0,6),(1,'L'),(1,(1300,586)),(4,11),(4,5),(5,17),(7,'L'),(8,'L'),(6,16),(10,16),(10,18),(9,12),(1,11),
    (2,13),(3,12),(13,16),(13,18),(16,17),(16,18)]
pt=lambda k: LEAD if k=='L' else k if isinstance(k,tuple) else FP[k]
o='<rect width="2504" height="1782" fill="#f5f7f9"/>'+f'<rect width="2504" height="156" fill="{B}"/>'
o+=allowed_text(1252,95,'Problem 1: Unable to respond to customer needs/ user feedback',48,'#fff',True)
o+=f'<g stroke="#c7d3df" stroke-width="7" stroke-linecap="round">'+''.join(f'<line x1="1256" y1="927" x2="{x}" y2="{y}" {HEAD}/>' for x,y in ((330,927),(2190,927),(1256,350),(1256,1500)))+'</g>'
for w,(x,y) in (('Tactical',(1256,510)),('Change',(554,900)),('Stability',(1806,908)),('Strategic',(1254,1400))): o+=allowed_text(x,y,w,44,SOFT_T)
o+=''.join(f'<path d="M{pt(a)[0]} {pt(a)[1]} L{pt(b)[0]} {pt(b)[1]}" {st(5,"#9fb0c3")} opacity=".8"/>' for a,b in FL)
for k,(x,y) in {'dev':(390,374),'ops':(2104,374),'prod':(390,1440),'arch':(2104,1440),'lead':LEAD}.items():
    o+=f'<g><g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="123" fill="#fff"/></g>'+icon(PART[k],x,y,180)+'</g>'
o+=f'<g filter="url(#sh)">{icon("star-solid",500,1500,150,G)}</g>'   # the owner's star, where it was placed in the editor
for k,(x,y) in {'dev':(390,600),'ops':(2104,600),'prod':(390,1666),'arch':(2104,1666),'lead':(1470,1116)}.items(): o+=allowed_text(x,y,NAME[k],48,B,True)
for (x,y),lines in zip(FP,FT): o+=pain_circle(x,y,86,lines,FS_PAIN)
for (x,y),lines in (((1116,262),["Adoption of","DevOps practices","to break silos +","automate pipeline","and security"]),
                    ((1284,262),["Select an","application, take","a slice of value","with business","impact as the","pilot for new","practices"]),
                    ((345,1060),["Shorten","feedback loops,","engage end","users & develop","purpose/","passion"])):
    o+=sticky(x,y,Y,0,0,160)+''.join(allowed_text(x,y+(i-(len(lines)-1)/2)*16.5+5,l,14,B) for i,l in enumerate(lines))
panel('5-elements-example-full',o,2504,1782)

# The example ideas, with their words (allowed_text): three of our sticky notes, slightly turned (2026-12-28).
o=''.join(text_sticky(x,330,Y,txt,440,34,r) for x,txt,r in (
    (330,"Shorten feedback loops and engage end users & develop purpose/ passion",-2),
    (900,"Adoption of DevOps practices to break silos + automate pipeline and security",1.5),
    (1470,"Select an application and take a slice of value with impact on the business as the pilot",-1.5)))
panel('5-elements-example-ideas',o,1800,660,white=False)
