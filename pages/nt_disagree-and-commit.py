# Disagree and Commit: the header, two people who disagree (a bubble with a cross, a bubble with a tick) above one
# orange arrow to a flag; the panels compliance versus commitment and short loops with review points; and the stages
# Give everyone a choice, Agree a review point, Keep it short and Review and adapt.
# Icons from Material Design Icons (the parts of these names): user, chat-bubble-xmark, chat-bubble-check,
# chat-bubble-question, bullhorn, triangle-flag, hand-solid-5 (raised hands, without people), check-circle-solid, search, refresh and
# graph-up. The orange arrow and green flag of the header, also in the commitment panel; the grey arrow that goes nowhere.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
GREY="#b8c4d0"
def goal(x0,y,x1,s=1):
    """The orange arrow from x0 to x1 at height y and the green flag at its end, as in the header, at scale s."""
    return big_arrow(x0,y,x1,y,R,ARROW_HD*s)+flag_pole(x1+50*s,y+50*s,230*s,G)
def say(name,x,y,w,c):
    """A speech bubble icon w wide centred at x y, in colour c, with a shadow."""
    return f'<g filter="url(#sh)">{icon(name,x,y,w,c)}</g>'

# Header: two people disagree, but carry one arrow towards the flag.
o=person(560,470,1.5,SKIN[0])+person(780,470,1.5,SKIN[2])
o+=say('chat-bubble-xmark',560,320,130,P)+say('chat-bubble-check',780,320,130,G)
o+=goal(470,640,1060)
header('disagree-and-commit-illustration',o)

# Compliance versus commitment.
o=f'<rect x="30" y="60" width="550" height="680" rx="24" fill="#eef2f6"/><rect x="620" y="60" width="550" height="680" rx="24" fill="#eef2f6"/>'
o+=person(150,300,1.6,P)+icon('bullhorn',260,300,96,P)
o+=''.join(f'<g transform="rotate(12 {360+k*70} 360)">{person(360+k*70,330,1.0,GREY)}</g>' for k in range(3))
o+=big_arrow(90,580,270,580,GREY,ARROW_HD*.7)   # at the height of the arrow on the right, as far in from its box's edge
for k,(name,c) in enumerate((('chat-bubble-check',G),('chat-bubble-xmark',P),('chat-bubble-question',B),('chat-bubble-check',G))):
    x=700+k*115
    o+=person(x,330,1.1,SKIN[k])+say(name,x,240,74,c)
o+=goal(680,580,1000,.7)   # the arrow and the flag of the header
panel('disagree-and-commit-commitment',o)

# Short loops with review points (the blocks of work and the review points are drawn, not icons).
o=f'<rect x="30" y="60" width="1140" height="300" rx="24" fill="#eef2f6"/><rect x="30" y="440" width="1140" height="300" rx="24" fill="#eef2f6"/>'
o+=f'<rect x="90" y="170" width="900" height="80" rx="14" fill="#c7d3df"/>'+diamond(1060,210,44,"#dfe5ec")
o+=f'<path d="M110 150 Q300 120 500 150 T980 150" {st(8,P)} stroke-dasharray="4 16"/>'
for k in range(4):
    x=90+k*265
    o+=f'<rect x="{x}" y="550" width="190" height="80" rx="14" fill="{BL}"/>'+diamond(x+227,590,34)
o+=f'<path d="M110 530 Q170 505 230 530" {st(8,P)} stroke-dasharray="4 16"/>'
panel('disagree-and-commit-review-points',o)

# The stages.
stage('disagree-and-commit-choice',''.join(icon('hand-solid-5',95+k*105,140,110,SKIN[k]) for k in range(3))+ok(345,60,24))   # three raised hands: everyone has a say
stage('disagree-and-commit-review',diamond(130,130,55)+mag(270,120,40))
stage('disagree-and-commit-short',''.join(f'<rect x="{50+k*80}" y="110" width="60" height="45" rx="8" fill="{BL}"/>' for k in range(4))+''.join(diamond(120+k*80,132,13) for k in range(3)))
stage('disagree-and-commit-adapt',icon('refresh',200,130,190,G)+icon('graph-up',192,138,70,B))
