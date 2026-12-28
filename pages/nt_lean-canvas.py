# Lean Canvas: the two author canvases on the page, redrawn in vector with their words (allowed_text), 2026-12-28.
#   lean-canvas: the coloured canvas, nine boxes with an icon each (lock, key, gift, auto-fix, account, chart-bar,
#     arrow-expand-all, tag, currency-usd), on our dark blue.
#   ux-strategy-template: the UX Strategy Guide, twelve numbered boxes, the go/no-go questions and the decision slot
#     (thumb-up, thumb-down, hand-back-right).
# The slide (lean-canvas-slide) is drawn by slide_lean-canvas.py, the header and the canvas by nt_lc.py.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

IT='font-family="DejaVu Sans" font-style="italic"'
SOFT="#8aa0b8"
def para(x,y,s,width,fs,col,bold=False,lh=1.3,font=None):
    """Lines of s from baseline y down, left aligned."""
    return ''.join((allowed_text(x,y+i*fs*lh,l,fs,col,bold,"start",font) if font else allowed_text(x,y+i*fs*lh,l,fs,col,bold,"start")) for i,l in enumerate(wrap(s,width,fs,bold)))

# ---------- The coloured canvas.
X=[64+k*298 for k in range(5)]; CW=286
def lbox(x,y,w,h,c,ic,title,prompt,sub=None):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c}"/>'+icon(ic,x+44,y+50,44,"#fff")
    lines=wrap(title.upper(),w-56,29,True)
    o+=''.join(allowed_text(x+30,y+122+i*33,l,29,"#fff",True,"start") for i,l in enumerate(lines))
    o+=para(x+30,y+122+len(lines)*33+6,prompt,w-60,18,"#fff")
    if sub:
        sl=wrap(sub[0].upper(),w-56,22,True)
        o+=''.join(allowed_text(x+30,y+h/2+70+i*26,l,22,"#fff",True,"start") for i,l in enumerate(sl))
        o+=para(x+30,y+h/2+70+len(sl)*26+4,sub[1],w-60,18,"#fff")
    return o
o=f'<rect width="1600" height="1220" fill="{B}"/>'
o+=lbox(X[0],52,CW,818,"#8e44ad","lock","Problem","List your customer's top 3 problems",("Existing alternatives","List how these problems are solved today"))
o+=lbox(X[1],52,CW,404,"#f39c12","key","Solution","Outline a possible solution for each problem")
o+=lbox(X[1],466,CW,404,"#e8641c","chart-bar","Key metrics","List the key numbers that tell you how your business is doing")
o+=lbox(X[2],52,CW,818,"#27ae60","gift","Unique value proposition","Single, clear, compelling message that turns an unaware visitor into an interested prospect",("High-level concept","List your X for Y analogy (e.g. YouTube = Flickr for videos)"))
o+=lbox(X[3],52,CW,404,"#7cb342","auto-fix","Unfair advantage","Something that can not be easily copied or bought")
o+=lbox(X[3],466,CW,404,"#1b9aaa","arrow-expand-all","Channels","List your path to customers")
o+=lbox(X[4],52,CW,818,"#2a8fd0","account","Customer segments","List your target customers and users",("Early adopters","List the characteristics of your ideal customers"))
o+=lbox(64,882,733,284,"#2c5fd1","tag","Cost structure","List your fixed and variable costs")
o+=lbox(809,882,733,284,"#1f6f86","currency-usd","Revenue streams","List your sources of revenue")
panel('lean-canvas',o,1600,1220)

# ---------- The UX Strategy Guide.
CY,GR,YL,GY,SA="#e8f4fb","#e9f6e1","#fff6d6","#eef1f5","#fde0d2"
def ubox(x0,y0,x1,y1,fill,title,prompt,num,num_at=None,nfs=96):
    o=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{fill}" stroke="{B}" stroke-width="3"/>'
    nx,ny=num_at or (x1-12,y1-10)
    o+=allowed_text(nx,ny,str(num),nfs,"#c7d3df",False,"end")
    o+=allowed_text(x0+16,y0+34,title,min(25,25*(x1-x0-30)/text_width(title,25,True)),B,True,"start")
    return o+para(x0+18,y0+56,prompt,x1-x0-40,14.5,"#7d8da0",lh=1.2)
o=allowed_text(44,80,"UX Strategy Guide",37,B,False,"start")
o+=allowed_text(44,106,"Adapted from Jeff Gothelf's Lean UX Canvas and",14.5,"#7d8da0",False,"start")+allowed_text(44,124,"Jim Kalbach's UX Strategy Blueprint",14.5,"#7d8da0",False,"start")
for x,y,w,h,l in ((448,46,792,80,"Title/Brief Description:"),(1262,46,294,34,"Date:"),(1262,92,294,34,"Iteration:")):
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{SOFT}" stroke-width="2"/>'+allowed_text(x+12,y+24,l,17,B,False,"start")
o+=ubox(44,136,800,360,CY,"Problem:","What business/problems have you identified that needs help?",1)
o+=ubox(800,136,1172,360,CY,"Outcomes:","What changes in customer behavior will indicate you have solved a real problem in a way that adds value to your customers?",2)
o+=ubox(1172,136,1556,360,CY,"Challenges:","Which obstacles will you face ahead? Who are your main competitors?",3)
o+=ubox(44,360,422,646,CY,"Differentiators:","What will be different in your product compared with current similar solutions? How will you overcome the challenges?",4)
o+=ubox(422,360,800,646,CY,"Measurement:","How to track success? What's your main goal timeframe?",5)
o+=ubox(44,646,422,930,GR,"Users and Customers:","What types of users and customers should you focus first? In which demographics, gender, age are they?",6)
o+=ubox(422,646,800,930,GR,"User Benefits:","What are the goals your users are trying to achieve? What is motivating them to seek out your solution?",7)
o+=ubox(800,360,1172,930,YL,"Solution Ideas:","List features, enhancement, and overall ideas that help your target audience achieve the benefits they're seeking.",8)
o+=ubox(1172,360,1556,930,GY,"GO/NO GO:","With steps 1 to 11 completed, answer these last questions.",12,(1544,652),70)
o+=allowed_text(1476,436,"YES",14,B,False,"middle")+allowed_text(1520,436,"NO",14,B,False,"middle")
for q,y in (("1) Did you survey each risk/assumption?",456),("2) Did the survey results validate your ideas?",498),("3) Is your idea still valid?",541),("4) Do you have all the resources to build your solution?",581)):
    o+=para(1188,y,q,250,14.5,B,lh=1.15)+''.join(f'<rect x="{bx-9}" y="{y-14}" width="18" height="18" fill="#fff" stroke="{B}" stroke-width="2"/>' for bx in (1476,1520))
o+=allowed_text(1188,668,"Paint the Decision slot below:",14.5,"#7d8da0",False,"start")
for (c,ic,s),y in zip(((G,"thumb-up","All your answers above were YES - You are ready to move to build your idea!"),
                       ("#f5a623","thumb-down","At least one of your answers was NO - You may need to do more research until you get positive answers to all questions."),
                       (R,"hand-back-right","You answered NO to question 3 - Don't spend time if your idea is not valid anymore.")),(694,766,840)):
    o+=f'<circle cx="1201" cy="{y}" r="13" fill="{c}"/>'+icon(ic,1201,y,16,B)+para(1228,y-4,s,310,14.5,B,lh=1.15)
o+=f'<path d="M1500 852 V890 H1478 L1510 924 L1542 890 H1520 V852Z" fill="{SOFT}"/>'
o+=ubox(44,930,502,1164,SA,"Hypotheses:","Combine the assumptions from 2-8 into the following template hypothesis statement:",9)
o+=para(62,1030,"\"We believe that [business outcome] will be achieved if [user] attains [benefit] with [feature].\"",400,14.5,B,lh=1.2,font=IT)
o+=para(62,1078,"Each hypothesis should focus on one feature.",420,14.5,"#7d8da0",font=IT)
o+=ubox(502,930,960,1164,SA,"Riskiest Assumptions:","For each hypothesis, identify the riskiest assumption. This is the assumption that will cause the entire idea to fail if it is wrong.",10)
o+=ubox(960,930,1418,1164,SA,"Risk Management Experiments:","Brainstorm the types of experiments you can run to learn whether your riskiest assumption is true or false.",11)
o+=f'<rect x="1418" y="930" width="138" height="234" fill="{G}" stroke="{B}" stroke-width="3"/>'+allowed_text(1428,964,"Decision:",22,B,True,"start")
o+=icon('thumb-up',1487,1012,48,B)+icon('thumb-down',1487,1066,48,B)+icon('hand-back-right',1487,1122,48,B)
panel('ux-strategy-template',o,1600,1200)
