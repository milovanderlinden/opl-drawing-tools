import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def die(x,y,sz,n,c="#fff",rot=0):
    o=f'<g transform="rotate({rot} {x} {y})"><rect x="{x-sz/2:.0f}" y="{y-sz/2:.0f}" width="{sz:.0f}" height="{sz:.0f}" rx="{sz*.18:.0f}" fill="{c}" stroke="{B}" stroke-width="{sz*.06:.0f}" filter="url(#sh)"/>'
    P={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}[n]
    o+=''.join(f'<circle cx="{x+dx*sz*.26:.0f}" cy="{y+dy*sz*.26:.0f}" r="{sz*.09:.0f}" fill="{B}"/>' for dx,dy in P)
    return o+'</g>'
def flame(x,y,s): return fire_alert(x,y-40*s,y+34*s)   # the fire-alert icon
def stream(x,y,n,w,h,gap,hot=None,s=1,waits=True):
    o=''
    for k in range(n):
        bx=x+k*(w+gap)
        o+=f'<rect x="{bx}" y="{y}" width="{w}" height="{h}" rx="{6*s:.0f}" fill="{BL}" stroke="{B}" stroke-width="{4*s:.0f}"/>'
        if k<n-1:
            ww=[.5,1.0,.3,.4,.6][k%5]
            o+=f'<rect x="{bx+w+gap*.1:.0f}" y="{y+h+16*s:.0f}" width="{gap*.8:.0f}" height="{(10+50*ww)*s:.0f}" rx="{4*s:.0f}" fill="{PK if k==hot else "#c7d3df"}"/>' if waits else ''
    if hot is not None and waits: o+=flame(x+hot*(w+gap)+w+gap/2,y+h+110*s,1.0*s)
    return o
o=stream(470,360,5,110,90,30,1,1.0)+die(560,285,80,5,"#fff",-12)+die(670,280,70,3,"#fff",10)+group(1000,280,SKIN[1],1.0)
header('the-flow-engineering-game-illustration',safe(o,1.12,770,420))
def stg(n,b): stage('the-flow-engineering-game-'+n,b)
stg('stream',stream(40,90,5,56,50,15,None,.6,False))
stg('dice',die(150,120,90,4,"#fff",-10)+die(270,120,80,2,"#fff",12))
stg('measure',stream(40,60,5,56,50,15,None,.6,True))
stg('hotspot',stream(40,50,5,56,50,15,1,.6,True))
stg('causes',flame(120,120,1.4)+''.join(note(210,30+k*62,70,52,PK,(-3,2,-2)[k],0) for k in range(3)))
stg('actions',''.join(note(80+k*55,80+(k%2)*20,70,70,LG,(-4,3,-2,4)[k],0) for k in range(4))+f'<path d="M100 210 L170 190 L230 200 L320 150" {st(7,G)}/><path d="M300 146 L322 148 L314 170" {st(7,G)}/>')
print('ok')

# The board of the game and the example stream, with their words and numbers (allowed_text, fit_sticky), in vector
# (2026-12-28).
SB="#9fdcf5"; PNK="#f9c8e6"; GRN="#cdeaa0"
# The example stream: five stages with their days, the waits below, and the hotspot under the longest wait.
o=''
for k,(n,d) in enumerate((("Plan","14 days"),("Design","7 days"),("Build","12 days"),("Test","18 days"),("Deploy","6 days"))):
    x=28+k*152
    o+=allowed_text(x+72,40,d,19,B)+f'<rect x="{x}" y="55" width="144" height="130" rx="4" fill="#d6eaf8" stroke="#8aa0b8" stroke-width="1.5"/>'+allowed_text(x+72,132,n,32,B)
for x,w,b in ((176,"22 days",True),(328,"7 days",False),(480,"3 days",False),(632,"4 days",False)): o+=allowed_text(x,218,w,19,B,b)
o+=f'<rect x="17" y="175" width="101" height="73" rx="4" fill="{PK}" stroke="#8aa0b8" stroke-width="1.5"/>'+allowed_text(67,207,"Hotspot",17,B)+arrow(56,230,80,230,B,1.6)
panel('the-flow-engineering-game-example-stream',f'<g transform="scale(2)">{o}</g>',1600,532)
# The board.
o=allowed_text(30,58,"The Flow Engineering Game",30,B,True,"start")+allowed_text(30,90,"Create a quick value stream map with generated data and discuss findings",19,"#5b7290",False,"start")
o+=allowed_text(30,124,"15 min action + 15 mins discussion",11,"#d81b60",True,"start")+allowed_text(30,160,"Instructions",19,B,True,"start")
for i,l in enumerate(("Your first flow lesson: Divide tasks amongst the group to get things done in parallel!","Feel free to use the items and reference provided below or create your own stages and text","",
                      "1) Lay out an example value stream map over the placeholder stages [3 mins]",
                      "2) Calculate cycle time in days for each stage (use a random number generator - between 1 and 10) and place on the map [2 mins]",
                      "3) Calculate wait time the same way, and place on the map [2 mins]",
                      "4) Observe the complete map and highlight a hotspot (where most time is spent, looking first at wait time as easy waste) [3 mins]",
                      "5) List 3 action items to address the hotspot [5 mins]")):
    if l: o+=allowed_text(30,194+i*18,l,12.5,B,False,"start")
o+=fit_sticky(2200,92,GRN,"Secondary Outcome: Maintain quality",110,18,0,B)+fit_sticky(2325,92,GRN,"Target Outcome: Reduce Lead Time",110,18,0,B)
ST=[("Plan",729,"4 days",34),("Approval",870,"11d",21),("Build",1014,"17d",34),("CI",1152,"2d",34),("Review",1296,"9d",25),("CI",1413,"14d",34),("Rollout",1563,"6d",24)]
for k,(n,x,d,fs) in enumerate(ST):
    if k<4: o+=f'<rect x="{x-62}" y="{534-53}" width="124" height="106" rx="6" fill="none" stroke="#8aa0b8" stroke-width="3" stroke-dasharray="4 5"/>'
    o+=sticky(x,534,SB,0,0,112)+allowed_text(x,534+fs*.36,n,fs,B)+allowed_text(x,462,d,17,B)
for x,w,box in ((800,"3d",0),(942,"7d",1),(1083,"5d",0),(1224,"2d",0),(1355,"8d",1),(1488,"4d",0)):
    if box: o+=f'<rect x="{x-60}" y="622" width="120" height="36" fill="#fff" stroke="#d81b60" stroke-width="2.5"/>'
    o+=allowed_text(x,646,w,17,B)
for (x,y,s) in ((300,535,"Bonus: What are the likely causes of your hotspot?"),(300,685,"Bonus: What are your other hot spots and why?"),(300,840,"Bonus: What is the measurable impact on your hotspot %, wait time, lead time?"),
                (463,535,"Author of PR is busy, can't get back to original PR"),(463,685,"Chose wrong vendor for CI"),(463,840,"Notifications spread across multiple systems (Slack, email, GH)"),
                (793,820,"Approval was given, team doesn't know yet"),(955,820,"Too much WIP - too many plans, too many approvals")):
    o+=fit_sticky(x,y,PNK,s,130,22,0,B)
for x,s in ((1895,"Reviewer merges PR directly after positive review"),(2035,"Move to GitLab for better availability of runners"),(2175,"Better notifications so PR author knows when review is completed")):
    o+=fit_sticky(x,518,GRN,s,112,15,0,B)
for x,l,v in ((2012,"Hotspot %","27.5%"),(2168,"Wait time","29d"),(2322,"Lead time","63d")):
    o+=allowed_text(x,770,l,22,B)+sticky(x,838,SB,0,0,112)+allowed_text(x,850,v,32,B)
panel('the-flow-engineering-game-board-template',o,2400,945)
