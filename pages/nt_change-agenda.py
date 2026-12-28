# Change Agenda: the header and the five workshop stages, without words. From (today) is a column of grey sticky
# notes with writing, To (tomorrow) a column of yellow ones, and between them each change dimension is an MDI symbol on
# a white disc: customers (cart), culture (heart), data (database), process (cog) and people (a group). The green flag
# (the destination) is the two-colour flag of Start at the End. The stages Destination (a yellow note and the flag),
# Dimensions (blue notes with the symbols), From (grey notes, the symbols, empty dashed notes), To (the yellow notes
# filled in) and Validate (with a check and the flag). Icons from Material Design Icons. The retailer example and the
# printable template keep their words (allowed_text), at the end.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(12)
TODAY="#dfe5ec"; SOFT="#8aa0b8"
DIMS=['cart','heart-solid','database-solid','cog','account-group']
_fc=[0]
def flag2(x,y,w,c=B,fill=G):
    """The triangle-flag w wide with the foot of its pole at x y: the pole in c, the flag in fill (as in Start at the End)."""
    _fc[0]+=1; k=_fc[0]; cx,cy=x+w/6,y-w*.375; sx=cx-w/2+10*w/24; t=cy-w/2-10; b=cy+w/2+10
    return (f'<clipPath id="fp{k}"><rect x="{_n(cx-w/2-10)}" y="{_n(t)}" width="{_n(sx-cx+w/2+10)}" height="{_n(b-t)}"/></clipPath>'
            f'<clipPath id="ff{k}"><rect x="{_n(sx)}" y="{_n(t)}" width="{_n(cx+w/2+10-sx)}" height="{_n(b-t)}"/></clipPath>'
            f'<g clip-path="url(#fp{k})">'+icon('triangle-flag',cx,cy,w,c)+f'</g><g clip-path="url(#ff{k})">'+icon('triangle-flag',cx,cy,w,fill)+'</g>')
def note(cx,cy,c,w,lines=None):
    """Our sticky note, w wide in the 100 by 84 proportions, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(cx,cy,c,rnd.uniform(-3,3),lines or rnd.choice((2,3)),w,w*.84)
def empty(cx,cy,w):
    """A place for a note still to write: a dashed outline in the note's size."""
    h=w*.84
    return f'<rect x="{_n(cx-w/2)}" y="{_n(cy-h/2)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(w*.06)}" fill="#fff" stroke="{SOFT}" stroke-width="2.5" stroke-dasharray="7 6"/>'
def dim(x,y,r,name):
    """A change dimension: its symbol on a white disc with a shadow."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g>'+icon(name,x,y,r*1.2,B)
def rows(ys,xl,xm,xr,w,r,right,arrows=False,aw=ARROW_ST):
    """The agenda rows at ys: today's note at xl, the dimension at xm, and right(cx,cy,w) at xr."""
    o=''
    for k,y in enumerate(ys):
        if arrows: o+=arrow(xl+w/2+14,y,xr-w/2-16,y,R,aw)
        o+=note(xl,y,TODAY,w)+right(xr,y,w)+dim(xm,y,r,DIMS[k])
    return o
# header, on our board: four rows from today to tomorrow, and the flag of the destination
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=rows((300,435,570,705),480,800,1100,130,52,lambda x,y,w:note(x,y,Y,w),True,ARROW_PN)
o+=flag2(1235,330,140)
header('change-agenda-illustration',o)
# stages
stage('change-agenda-destination',note(175,135,Y,150,3)+flag2(270,175,110))
stage('change-agenda-dimensions',''.join(sticky(85+(k%3)*115,80+(k//3)*105,BL,rnd.uniform(-4,4),0,90,76)
                                         +icon((DIMS+['cash'])[k],85+(k%3)*115,80+(k//3)*105,46,B) for k in range(6)))
Y3=(50,130,210)
stage('change-agenda-from',rows(Y3,95,200,305,72,24,empty))
stage('change-agenda-to',rows(Y3,95,200,305,72,24,lambda x,y,w:note(x,y,Y,w,2)))
stage('change-agenda-validate',rows(Y3,80,175,270,72,24,lambda x,y,w:note(x,y,Y,w,2))+flag2(345,125,70)+ok(352,200,24))

# The retailer example, with its words (allowed_text), all in vector (2026-12-28): from, change dimension and to in
# three columns, the to-cells coloured by theme, on a wide arrow from the past to the future.
ROWS_=[("Clunky, Slow, Deficient Capabilities","Online Shopper Experience","Streamlined, Fast, Robust feature set",Y),
 ("Disconnect, Independent Order History Views","Customer View","Single, Integrated View of a Consumer's Order History",Y),
 ("Dormant, Stagnant web traffic, Low conversions","Membership","Active, Lively web traffic, High conversions",BL),
 ("Unpredictable, Rising Costs Structure","Infrastructure Cost","Predictable, Lower Cost Structure",BL),
 ("Focus on Maintenance & Administration, Support old technology","IT Labor Cost","Focus on Development, Managed Services",BL),
 ("Old or erroneous, Improperly linked, Multiple systems with similar data","Data","Single version of truth, Common definitions & linkages, Prompt updates",OR),
 ("Non-existent, IT knows what is best","Relationship Building","Engaged; Understands the business, strategy, and strategic direction",OR),
 ("Too methodical and structured, Cumbersome, Prolonged delivery","Development Process Mindset","Iterative, Reduced time to market, Agile, Microservices",OR),
 ("Available, Poor response time especially during holiday season","Reliability & Performance","Highly Available, Sub-second response",OR),
 ("Infrequent, Somewhat effective, Late, IT communications","Internal Communications","Frequent, Consistent, Effective, Timely, and Relevant communications",OR),
 ("Individual Contributors, Lack of Ownership","Culture","One Team, Accountable, Dedicated to the success of the IT projects",LG),
 ("Antiquated, Complicated administration, Difficult to align to business strategy","Infrastructure","Cutting-edge, Effortless administration, Aligns to business strategy",LG),
 ("Hoarding, General, Unproductive","Knowledge Transfer","Sharing, Detailed, Invaluable",LG)]
IT='font-family="DejaVu Sans" font-style="italic"'
W,H=1720,1148; RH=76; Y0=112; XF,WF=240,480; XD,WD=740,240; XT,WT=990,480
o=f'<path d="M20 {Y0+6*RH+6} H1600 V{Y0+5.4*RH} L1700 {Y0+7*RH+2} L1600 {Y0+8.6*RH} V{Y0+8*RH-2} H20Z" fill="#fff1cc"/>'
o+=allowed_text(XF+WF/2,74,'From',40,B,True)+allowed_text(XD+WD/2,72,'Change dimension',24,"#5b7290",True,font=IT)+allowed_text(XT+WT/2,74,'To',40,B,True)
o+=allowed_text(124,Y0+7*RH+16,'Past',44,B,True)+allowed_text(1598,Y0+7*RH+16,'Future',44,B,True)
for k,(a,d,b,c) in enumerate(ROWS_):
    y=Y0+k*RH+6; h=RH-12; cy=y+h/2
    o+=card(XF,y,WF,h,'#e3e9f0',rx=8)+allowed_lines(XF+WF/2,cy,wrap(a,WF-30,17),17,"#3a4a5c")
    o+=allowed_lines(XD+WD/2,cy,wrap(d,WD-20,18,True),18,B,True).replace(F,IT)
    o+=card(XT,y,WT,h,c,rx=8)+allowed_lines(XT+WT/2,cy,wrap(b,WT-30,17,True),17,B,True)
panel('change-agenda-example-retailer',o,W,H,white=False)

# The printable template, black and white, A4 landscape, with its words (allowed_text): one SVG page
# (svg/pdf_change-agenda-template.svg) makes static/images/change-agenda-template-printable.webp and the download
# static/downloads/change-agenda-template.pdf (2026-12-28).
K="#000"; GREY="#444"; FAINT="#555"
def txt(x,y,s,fs,col=K,bold=False,anchor="start",font=F): return allowed_text(x,y,s,fs,col,bold,anchor,font)
o=txt(60,72,'Change agenda',36,K,True)+txt(60,124,'Vision, goal or destination:',17,GREY)+f'<path d="M300 128 H1340" stroke="{K}" stroke-width="1.5"/>'
COLS_=[(60,500,'From',"Today's starting point"),(576,248,'Change dimension',None),(842,498,'To',"Tomorrow's destination")]
for x,w,head,sub in COLS_:
    o+=txt(x+w/2,174,head,23,K,True,"middle")
    if sub: o+=txt(x+w/2,198,sub,15,GREY,False,"middle",IT)
    for k in range(8): o+=f'<rect x="{x}" y="{214+k*90}" width="{w}" height="76" rx="10" fill="#fff" stroke="{K}" stroke-width="2"/>'
o+=txt(60,952,'Use descriptive, colourful words, so readers can picture both states and see the gap between them.',13,FAINT)
o+=txt(1340,952,'Open Practice Library · openpracticelibrary.com/practice/change-agenda',13,FAINT,False,"end")
name='pdf_change-agenda-template'
page=svg(1400,990,o,bg=False,white=True).replace('width="1400" height="990"','width="297mm" height="210mm"',1)
if not kept(name): open(SVG+name+'.svg','w').write(page)
subprocess.run(['rsvg-convert','-f','pdf','-o','static/downloads/change-agenda-template.pdf',SVG+name+'.svg'],check=True)
subprocess.run(['rsvg-convert','-w','1400','-h','990',SVG+name+'.svg','-o',S+'change-agenda-template-printable.png'],check=True)
save_webp(S+'change-agenda-template-printable.png','static/images/change-agenda-template-printable.webp')
