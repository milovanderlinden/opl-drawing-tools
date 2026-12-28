# The Remote Agility Framework canvases (CC BY 4.0), redrawn in vector with their words (allowed_text), in our blue
# greys instead of the author's greys, and without the framework's logo (2026-12-28). For four pages:
#   group-launch-facilitation: OPL-RemoteAF-GroupLaunch, four sheets: context, work, agreement, meetings;
#   group-planning: OPL-remoteaf-groupplan, a roadmap for now, the context, a roadmap for next and later;
#   interaction-design-for-team-collaboration: OPL-RemoteAF-InterTeamAgreement;
#   leadership-map: OPL-RemoteAF-LeadershipMap.
# Each sheet keeps the licence line of the original.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

T1,T2,T3,T4,T5="#e3e9f0","#c7d3df","#a9bbcf","#8aa0b8","#5b7290"
MONO='font-family="DejaVu Sans Mono"'
LIC="Attribution 4.0 International (CC BY 4.0)"
def tx(x,y,s,fs,col=B,bold=False,anchor="start",font=None):
    return allowed_text(x,y,s,fs,col,bold,anchor,font) if font else allowed_text(x,y,s,fs,col,bold,anchor)
def sheet(w,h,title,fs=30,lic=11):
    return (f'<g filter="url(#sh)"><rect width="{w}" height="{h}" rx="12" fill="{B}"/></g>'
            +tx(w-16,fs*1.45,title,fs,"#fff",anchor="end",font=MONO)+tx(w/2,h-8,LIC,lic,"#fff",True,"middle"))
def sec(x,y,w,h,title,sub=None,fs=19,sfs=12.5,fill="#fff"):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}"/>'+tx(x+12,y+fs*1.3,title,fs,B,True)
    if sub: o+=allowed_lines(x+12,y+fs*1.3+sfs*1.1+(len(wrap(sub,w-24,sfs))-1)*sfs*.625,wrap(sub,w-24,sfs),sfs,T5,anchor="start")
    return o
def col(x,y,w,h,fill,label,fs=10.5,top=True,lc=None,anchor="middle",outline=None):
    lc=lc or ("#fff" if fill in (T5,B) else B)
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}"'+(f' stroke="{outline}" stroke-width="4"' if outline else '')+'/>'
    lines=label if isinstance(label,list) else wrap(label,w-8,fs,True)
    lx=x+w/2 if anchor=="middle" else x+7
    return o+allowed_lines(lx,y+8+len(lines)*fs*.62 if top else y+h/2,lines,fs,lc,True,anchor,1.15)

# ---------- Group launch: four sheets.
def context_():
    o=sheet(560,800,"group launch: context")+sec(12,70,265,240,"relationships","People and entities that care about our work.")
    o+='<defs><linearGradient id="relg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#a9bbcf"/></linearGradient></defs>'
    for k,l in enumerate((["internal","customers"],["internal","stakeholder"],["external","customers"],["external","stakeholder"])):
        o+=col(22+k*63,142,60,158,"url(#relg)",l,8.5)
    o+=sec(290,70,258,240,"motives","Drivers for this group.")
    o+=col(300,122,238,86,T3,"strategic intent",anchor="start")+col(300,214,88,86,T4,"unmet needs",anchor="start")+col(394,214,144,86,T2,"sources of demand",anchor="start")
    o+=sec(12,322,265,240,"dependency","Key dependencies for this group.")
    o+=f'<path d="M32 378 H172 L102 498Z" fill="{T2}"/><path d="M32 554 H172 L102 434Z" fill="{T5}" opacity=".9"/><circle cx="224" cy="462" r="44" fill="{T3}"/>'
    o+=tx(102,394,"internal",10.5,B,True,"middle")+tx(102,546,"external",10.5,"#fff",True,"middle")+tx(102,472,"?",12,"#fff",True,"middle")+tx(224,440,"flow risks",10.5,B,True,"middle")
    o+=sec(290,322,258,240,"edge","Difference this group cultivates.")
    o+=col(300,374,116,120,T3,"speciality",anchor="start")+col(422,374,116,120,T1,"differentiation",anchor="start")+col(300,500,238,52,T2,"our focus",anchor="start")
    return o+sec(12,574,536,196,"our purpose","Team group's role or function in the company.")
def work_():
    o=sheet(560,800,"group launch: work")+sec(12,70,536,230,"workflow","How the team delivers value.")
    o+=sec(12,312,536,180,"measures","The measures we use to understand success.")
    o+=''.join(col(22+k*84,372,76,108,(T4,T3,T4)[k],l) for k,l in enumerate(("customer","group","teams")))
    o+=f'<rect x="282" y="362" width="256" height="122" rx="4" fill="none" stroke="{B}" stroke-width="3"/>'+tx(410,378,"testing",10.5,B,True,"middle")
    o+=''.join(col(290+k*62,386,56,92,(T3,T4,T2,T3)[k],l,9.5) for k,l in enumerate(("metric","misuse","gamification","value")))
    o+=sec(12,504,536,266,"decision design","Delegation of decisions.")
    for k,l in enumerate(("individuals","team","leader","executive")):
        o+=col(22+k*131,560,124,132,(T1,T2,T3,T5)[k],l)+col(22+k*131,698,124,62,"#fff","context required" if k==3 else "support required",9.5,outline=B)
    return o
def agreement_():
    o=sheet(560,800,"group launch: agreement")+sec(12,70,536,170,"values and behavior","The values and behaviours important to this group.")
    cx,cy,r=280,188,46
    for k,(l,dx,dy) in enumerate((("vibe",-1,-1),("growth",1,-1),("conflict",-1,1),("support",1,1))):
        a0=(180,270,90,0)[k]
        o+=f'<path d="M{cx} {cy} L{cx+r*math.cos(math.radians(a0)):.1f} {cy+r*math.sin(math.radians(a0)):.1f} A{r} {r} 0 0 1 {cx+r*math.cos(math.radians(a0+90)):.1f} {cy+r*math.sin(math.radians(a0+90)):.1f}Z" fill="{T2}" stroke="#fff" stroke-width="4"/>'
        o+=tx(cx+dx*24,cy+dy*22+4,l,8.5,B,True,"middle")
    o+=f'<circle cx="{cx}" cy="{cy}" r="16" fill="{B}" stroke="#fff" stroke-width="3"/>'
    o+=sec(12,252,536,236,"team structure","The teams in this group and how they collaborate.")
    o+=sec(12,500,536,270,"group development","Our challenges and the first practical steps to solving them.")
    for k,l in enumerate(("interactions","people","facilities","process")):
        o+=col(22,604+k*40,516,34,(T5,T4,T3,T2)[k],"",9)+tx(30,625+k*40,l,9.5,"#fff" if k==0 else B,True)
    for k,l in enumerate(("current state","projected mess","plausible future","committed actions")):
        o+=col(112+k*108,572,92,190,"#fff",l,9,outline=(B,T5,T4,T2)[k])
    return o
def meetings_():
    o=sheet(560,800,"group launch: meetings")+sec(12,70,536,700,"channels of communication","The tools and events this team uses to collaborate.")
    for k,l in enumerate(("annually","quarterly","monthly","two weekly","weekly")):
        y=138+k*126
        o+=tx(24,y,l,14,B,True)
        o+=''.join(col(24,y+8+i*33,264,30,(T1,T2,T3)[i],"",9)+tx(32,y+27+i*33,("events","purpose","owners")[i],11,B) for i in range(3))
        o+=col(292,y+8,120,96,T2,"tools",11,anchor="start")+col(416,y+8,122,96,T4,"async shift",11,anchor="start")
    return o
o=''.join(f'<g transform="translate({40+k*600} 40)">{f()}</g>' for k,f in enumerate((context_,work_,agreement_,meetings_)))
panel('OPL-RemoteAF-GroupLaunch',o,2440,880,white=False)

# ---------- Group plan: roadmap (now), context, roadmap (next and later).
def roadmap_(later):
    o=sheet(760,540,"group plan: roadmap",28)+f'<rect x="12" y="62" width="736" height="446" rx="6" fill="#fff"/>'
    if not later:
        o+=col(24,76,712,28,T2,"now",11,top=False)
        o+=''.join(col(24+k*89.7,112,83.7,384,T3,"week") for k in range(8))
    else:
        o+=col(24,76,376,28,T3,"next",11,top=False)+''.join(col(24+k*96,112,88,384,T2,"month") for k in range(4))
        o+=col(440,76,296,28,T2,"later",11,top=False)+''.join(col(440+k*100,112,96,384,T1,"quarter") for k in range(3))
    return o
def plan_context_():
    o=sheet(380,540,"group plan: context",20,9)+sec(10,46,360,150,"group complications",fs=14)
    o+=''.join(col(18,96+i*30,344,24,(B,T3,T1)[i],"",8)+tx(24,112+i*30,("immediate","priority","urgent")[i],8.5,"#fff" if i==0 else B,True) for i in range(3))
    o+=''.join(f'<g opacity=".9">{col(150+k*72,72,66,118,(T4,T3,T1)[k],("now","soon","later")[k],8.5)}</g>' for k in range(3))
    o+=sec(10,204,360,150,"action target",fs=14)
    o+=f'<path d="M50 236 L178 268 V312 L50 346Z" fill="{T4}"/>'+tx(96,295,"possible action",8.5,"#fff",True,"middle")
    o+=''.join(f'<circle cx="236" cy="290" r="{r}" fill="{c}" stroke="#fff" stroke-width="2"/>' for r,c in ((58,T3),(40,T2),(22,T1)))
    o+=tx(236,244,"do later",8,B,True,"middle")+tx(236,262,"do soon",8,B,True,"middle")+tx(236,293,"do now",8,B,True,"middle")
    o+=sec(10,362,360,152,"group landscape",fs=14)
    for x,fill,head,cols in ((18,T4,"our customers and stakeholders",(["customer"],["internal","stakeholder"],["external","stakeholder"])),
                             (194,T2,"what and who we depend on",(["internally"],["externally"],["what","dependencies","increase risk?"]))):
        o+=tx(x+84,396,head,8.5,B,True,"middle")+f'<rect x="{x}" y="402" width="168" height="106" rx="4" fill="{fill}"/>'
        o+=''.join(col(x+4+k*54,408,52,94,"#fff",l,5.8) for k,l in enumerate(cols))
    return o
o=f'<g transform="translate(40 40)">{roadmap_(False)}</g><g transform="translate(840 40)">{plan_context_()}</g><g transform="translate(1260 40)">{roadmap_(True)}</g>'
panel('OPL-remoteaf-groupplan',o,2060,620,white=False)

# ---------- Inter-team agreement.
o=sheet(800,565,"inter-team agreement",26,10)
o+=sec(18,66,268,232,"collective purpose","The fundamental reason the organisation needs these two teams to work well together.",16,11.5)
o+=sec(18,308,268,230,"interaction reflection","The collective challenges of the collaboration.",16,11.5)
o+=''.join(col(28+k*84,378,78,150,(T2,T4,T5)[k],l,8.5) for k,l in enumerate(("works well","doesn't work well","future challenges")))
o+=sec(298,66,484,472,"how we interact","The what these teams will do to work productively together.",16,11.5)
for k,l in enumerate(("eliminated interactions","streamlined interactions","communication reduction","productivity improvements")):
    o+=col(312+(k%2)*232,112+(k//2)*212,224,202,"#fff",l,10.5,anchor="start",outline=T4)
panel('OPL-RemoteAF-InterTeamAgreement',f'<g transform="translate(40 40) scale(1.4)">{o}</g>',1200,871,white=False)

# ---------- Leadership map.
o=sheet(800,565,"leadership map",26,10)
for k,(l,fill) in enumerate((("ourselves",T3),("our teams",T1),("in collaboration",T2),("our systems",T4))):
    x=14+(k%2)*388; y=58+(k//2)*246
    o+=sec(x,y,382,240,l,fs=15)
    o+=''.join(col(x+16+i*120,y+34,112,196,fill,c,10.5,anchor="start") for i,c in enumerate(("care","clarity","competence")))
panel('OPL-RemoteAF-LeadershipMap',f'<g transform="translate(40 40) scale(1.4)">{o}</g>',1200,871,white=False)
