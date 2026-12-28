import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def star5(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.1f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def bolt(x,y,s,c=Y): return f'<path d="M{x+8*s:.0f} {y-36*s:.0f} L{x-18*s:.0f} {y+4*s:.0f} H{x-2*s:.0f} L{x-10*s:.0f} {y+36*s:.0f} L{x+18*s:.0f} {y-6*s:.0f} H{x+2*s:.0f}Z" fill="{c}" stroke="{B}" stroke-width="{3*s:.0f}" stroke-linejoin="round"/>'
def wave(x,y,s): return f'<path d="M{x-30*s:.0f} {y+30*s:.0f} V{y-30*s:.0f}" {st(5*s,B)}/><path d="M{x-30*s:.0f} {y-30*s:.0f} Q{x-10*s:.0f} {y-44*s:.0f} {x+5*s:.0f} {y-30*s:.0f} Q{x+20*s:.0f} {y-16*s:.0f} {x+38*s:.0f} {y-30*s:.0f} V{y} Q{x+20*s:.0f} {y+14*s:.0f} {x+5*s:.0f} {y} Q{x-10*s:.0f} {y-14*s:.0f} {x-30*s:.0f} {y}Z" fill="{P}"/>'
def icon(k,x,y,s):
    if k==0: return star5(x,y,30*s,Y)
    if k==1: return ''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{11*s:.0f}" fill="{B}"/>' for dx,dy in ((-24,-14),(22,-20),(-14,20),(24,16)))
    if k==2: return bolt(x,y,1.1*s)
    if k==3: return gear(x,y,int(28*s),G,8,'#fff')
    if k==4: return rocket(x,y+6*s,.8*s,R)
    return wave(x-4*s,y+4*s,.9*s)
def timeline(x0,x1,y,s,notes=True,n=6):
    o=f'<path d="M{x0} {y} H{x1}" {st(7*s,B)}/><path d="M{x1-4*s:.0f} {y-14*s:.0f} L{x1+14*s:.0f} {y} L{x1-4*s:.0f} {y+14*s:.0f}" {st(7*s,B)}/>'
    step=(x1-x0)/n
    for k in range(n):
        cx=x0+step*(k+.5)
        if k: o+=f'<path d="M{x0+step*k:.0f} {y-200*s:.0f} V{y+200*s:.0f}" stroke="#9aa7b5" stroke-width="{3*s:.0f}" stroke-dasharray="{8*s:.0f} {8*s:.0f}"/>'
        o+=f'<circle cx="{cx:.0f}" cy="{y}" r="{40*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'+icon(k,cx,y,.95*s)
        if notes:
            nw=step*.36
            for j in range(2):
                for r in range(2):
                    o+=note(cx-nw-3+j*(nw+6),y-80*s-(r+1)*(nw+8),nw,nw,LG,(-3,3)[(j+r)%2],0)
                    o+=note(cx-nw-3+j*(nw+6),y+80*s+r*(nw+8),nw,nw,PK,(2,-2)[(j+r)%2],0)
    return o
o=timeline(470,1130,480,1.0)+ok(445,340,22)+bad(445,620,22)
header('team-story-illustration',safe(o,1.0,800,480))
stage('team-story-setup',f'<rect x="50" y="40" width="300" height="180" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+timeline(70,320,130,.45,False))
stage('team-story-reflect',person(140,120,1.1,SKIN[1])+note(250,60,60,60,LG,-4,0)+note(250,150,60,60,PK,3,0)+marker(330,110,.8) if False else person(140,120,1.1,SKIN[1])+note(230,50,60,60,LG,-4,0)+note(230,140,60,60,PK,3,0))
stage('team-story-share',f'<rect x="40" y="30" width="230" height="160" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+timeline(55,250,110,.36,True)+person(320,130,1.0,P))
stage('team-story-discuss',group(200,110,SKIN[1],1.4)+speech(110,60,.8,"#fff",B)+speech(290,60,.8,"#fff",B))
# panel: the six stages as a journey path with highs and lows
pz=f'<path d="M110 520 C260 520 280 300 400 330 C520 360 520 600 640 560 C760 520 760 330 880 300 C980 280 1020 400 1100 420" {st(10,"#c7d3df")}/>'
pts=[(130,520),(330,330),(560,560),(720,470),(880,300),(1080,410)]
for k,(x,y) in enumerate(pts): pz+=f'<circle cx="{x}" cy="{y}" r="66" fill="#fff" stroke="{B}" stroke-width="6" filter="url(#sh)"/>'+icon(k,x,y,1.6)
panel('team-story-stages',pz)
print('ok')

# The digital Team Story board, with its words (allowed_text, fit_sticky), in vector (2026-12-28): the question, six
# columns from the team creation process to adjourning, each stage on a dark note among light blue question notes,
# a row of green notes for what works well and a row of pink notes for what is hard, on either side of the timeline.
QB="#bcdcf5"; GN="#a8d98a"; PN="#f4a9b5"
def mdi(name,x,y,w,c): return part(name,x-w/2,y-w/2,w,w,c)   # lib.icon, as this script has its own icon
CL=[("Team Creation Process",[(-80,-64,"How do you identify team scope / value stream?"),(-80,0,"What are the triggers to build a new team?"),(-80,64,"What was considered to create this team?"),
                             (0,-72,"How do you identify skills and capabilities needed?"),(0,72,"How do you decide on the team composition?"),
                             (80,-64,"Are the teams empowered to deliver something end to end?"),(80,0,"How do you identify team size?"),(80,64,"How do you select team members?")]),
    ("Forming",[(0,-72,"How does a team know which teams they need to collaborate with?"),(-80,-30,"Are the teams given problems to solve or solutions to implement?"),
                (-80,34,"How do you make sure the team is aligned and have a shared understanding of their goals?"),(0,72,"How do they know what to work on? Do they have team building?"),
                (80,-30,"How do you build psychological safety in teams?"),(80,34,"What happens when the teams start working together?")]),
    ("Storming",[(0,-72,"How are conflicts managed in the team?"),(-80,0,"How do you motivate and engage people?"),(80,0,"What happens when the team is not performing as expected?")]),
    ("Norming",[(0,-72,"How are decisions made?"),(-80,0,"How do you know how the team is doing (health / sentiment)?"),(80,0,"How does the team feel about experimenting / learning from failure?")]),
    ("Performing",[(-80,0,"How is team's performance rewarded: team or individuals?"),(80,0,"How do teams celebrate success?")]),
    ("Adjourning",[(-80,0,"How often do people switch teams?"),(80,0,"How long do teams usually work together?")])]
CX=[280,516,754,992,1230,1468]
o=f'<rect width="1600" height="70" fill="#eef1f5"/>'+allowed_text(405,47,"Team Story",34,R,True)
o+=allowed_text(800,152,"Tell us how you form a new team by adding events from when the team was created to where it is now",19,B,True)
o+=allowed_text(800,184,"Think of a team in your org, tell us the story, how this team came to be, where are they now, how they manage their work, how they operate within the other teams ecosystem",11.5,"#5b7290")
o+=''.join(f'<path d="M{x} 250 V790" stroke="#c7d3df" stroke-width="2" stroke-dasharray="6 6"/>' for x in (398,636,874,1112,1350))
for cx,(stg,qs) in zip(CX,CL):
    o+=''.join(fit_sticky(cx+dx,300+dy,QB,q,68,8,0,B) for dx,dy,q in qs)
    o+=fit_sticky(cx,300,B,stg,84,15,0,"#fff")
    o+=''.join(sticky(cx-92+i*37,472,GN,0,0,34)+sticky(cx-92+i*37,572,PN,0,0,34) for i in range(6))
    o+=fit_sticky(cx,722,B,stg,72,11,0,"#fff")
o+=mdi('emoticon-happy',40,472,44,"#f2b705")+fit_sticky(96,472,GN,"Things that are working well",56,8,0,B)
o+=mdi('emoticon-sad',40,572,44,"#f2b705")+fit_sticky(96,572,PN,"Things that are challenging at the moment (Pain points / problems)",56,7,0,B)
o+=arrow(150,522,1586,522,B,3)+f'<circle cx="398" cy="522" r="24" fill="#8aa0b8"/>'+allowed_lines(398,522,["Team starts","working","together"],5.6,"#fff")
panel('team-story-board-template',o,1600,826)
