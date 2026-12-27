# Leaders Eat Last: the header, a leader (MDI account-tie) beside the team in a row,
# each with a different dish, on our board; the umbrella panel, a leader's umbrella sheltering the team from the rain; the
# stages Be early (sunrise), Offer a drink (coffee), Ask how to help (a question bubble), Stay the extra hour (our
# 60-minute timer) and Give credit (a trophy to the team). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LEAD="#ec6624"; EMPTY="#9aa7b5"; FOOD="#e3a21a"; RAIN="#7cc4f2"
def leader(x,y,s=1):
    """The leader: the MDI person with a tie in orange, the size of lib.person at scale s with the head near x y."""
    return icon('account-tie',x,y+30*s,round(120*s,1),LEAD)
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=leader(1140,400,1.9)
for i,(x,dish) in enumerate(zip((340,470,600,730,860),('food','food-croissant','food-hot-dog','egg-fried','bread-slice'))):
    o+=person(x,440,1.3,SKIN[i%4])+icon(dish,x,610,95,FOOD)
header('leaders-eat-last-illustration',o)
# umbrella panel: the leader's umbrella over the team, rain around it
o=icon('umbrella',600,340,700,LEAD)+group(400,450,B,1.25)+group(790,450,B,1.25)   # the team on both sides of the shaft
for x,y in ((160,150),(230,300),(150,450),(260,560),(1040,160),(970,310),(1060,450),(950,570),(330,120),(880,110)):
    o+=icon('water',x,y,50,RAIN)
panel('leaders-eat-last-umbrella',o)
# five habit stages
stage('leaders-eat-last-early', icon('weather-sunset-up',150,125,160,"#f6b93b")+leader(290,105,1.0))
stage('leaders-eat-last-drink', icon('coffee',170,130,150,B)+group(320,140,B,.6))
stage('leaders-eat-last-help', leader(115,95,1.0)+icon('chat-bubble-question',225,80,100,LEAD)+group(320,150,B,.6))
stage('leaders-eat-last-extra-hour', timer(155,130,60,72)+leader(300,105,1.0))
stage('leaders-eat-last-credit', icon('trophy',150,130,150,"#f2b705")+arrow(232,130,270,130,R,ARROW_ST)+group(330,140,B,.65))
