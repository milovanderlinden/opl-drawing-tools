# The hands of Confidence Voting, svg/icons/hand-solid-0.svg to hand-solid-5.svg, made from the "hand-front-left"
# icon from Material Design Icons (@mdi/svg 7.4.47) and drawn on its 24 grid: the same finger widths (2.5), gaps (1)
# and round tips. A finger that is not raised is a short knuckle; on 0 to 4 the thumb lies across the palm, pointing
# in, set off by a gap of 1. 5 is the open hand, the MDI icon itself. Run: python3 hands.py
import os
HERE=os.path.dirname(os.path.abspath(__file__))
MDI_OPEN=open(os.path.join(HERE,'vendor','mdi-svg','svg','hand-front-left.svg')).read().split(' d="')[1].split('"')[0]

FINGERS=((6.5,2),(10,0),(13.5,1.5),(17,4.5))   # left edge and tip of the index, middle, ring and little finger (MDI)
KNUCKLE=(8.5,8,8.5,9.5)                        # the top of a finger that is not raised
NOTCH=(11,11,12)                               # the bottom of the gaps between the fingers (MDI)

def n(v): return f'{v:g}'

def fist(k):
    """The hand with the first k fingers raised (0 to 4) and the thumb across the palm, as an MDI path on the 24 grid."""
    d='M3 15.75V14.75A1.25 1.25 0 0 1 4.25 13.5H11A1.25 1.25 0 0 1 11 16H8.5V17H11A2.25 2.25 0 0 0 11 12.5'
    for i,(x,top) in enumerate(FINGERS):
        t=top if i<k else KNUCKLE[i]
        d+=f'H{n(x)}V{n(t+1.25)}A1.25 1.25 0 0 1 {n(x+2.5)} {n(t+1.25)}'
        if i<3:   # the gap to the next finger: beside a knuckle no deeper than just below its round top
            folded=[KNUCKLE[j] for j in (i,i+1) if j>=k]
            d+=f'V{n(min([NOTCH[i]]+[t+1.75 for t in folded]) if folded else NOTCH[i])}'
    return d+'V15.75C19.5 20.31 15.81 24 11.25 24S3 20.31 3 15.75Z'

def scaled(d):
    """A path of the 24 grid in the 72 by 72 box of these icons, centred on 0 0: every number times 3, the points
    moved by -36. Arc radii and flags are kept apart."""
    import re
    toks=re.findall(r'[A-Za-z]|-?\d*\.?\d+',d); out=[]; cmd=None; i=0; args=[]
    def flush():
        if cmd is None: return
        if cmd in 'Aa':
            for j in range(0,len(args),7):
                rx,ry,rot,la,sw,x,y=args[j:j+7]
                out.append(f'A{n(rx*3)} {n(ry*3)} {n(rot)} {n(la)} {n(sw)} {n(x*3-36)} {n(y*3-36)}')
        elif cmd in 'HV': out.append(cmd+' '.join(n(a*3-36) for a in args))
        elif cmd in 'Zz': out.append('Z')
        else: out.append(cmd+' '.join(n(a*3-36) for a in args))
    for t in toks:
        if t.isalpha(): flush(); cmd=t; args=[]
        else: args.append(float(t))
    flush(); return ''.join(out)

WHAT={0:'A fist: every finger folded to a short knuckle',1:'A hand with one finger up: the index finger',
      2:'A hand with two fingers up: the index and middle fingers',3:'A hand with three fingers up: the index, middle and ring fingers',
      4:'A hand with four fingers up'}
for k in range(6):
    if k<5:
        d=scaled(fist(k)); what=WHAT[k]+(', the thumb across the palm, pointing in.' if k else ', and the thumb across the palm, pointing in.')
        how=('Drawn on the 24 grid of that icon, with its finger widths, gaps and round tips; a finger that is not raised is a short knuckle, '
             'and a gap of 1 sets off the thumb, along its top, round its tip and on along its underside.')
    else:
        d=scaled(MDI_OPEN); what='An open hand: all five fingers up.'; how='The icon itself, unchanged.'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="72" height="72" viewBox="-36 -36 72 72">
  <!-- {what} For confidence voting: made from the "hand-front-left" icon from Material Design Icons by
       Pictogrammers (https://pictogrammers.com/library/mdi/icon/hand-front-left/), @mdi/svg 7.4.47, svg/hand-front-left.svg,
       by Google. {how} Made by hands.py, three times the 24 grid.
       Apache License 2.0: see LICENSE-mdi.txt in this folder.
       Colour: color="…" for the hand. lib.icon places it. -->
  <symbol id="hand-solid-{k}" viewBox="-36 -36 72 72" overflow="visible">
    <path d="{d}" fill="currentColor"/>
  </symbol>
  <use href="#hand-solid-{k}" x="-36" y="-36" width="72" height="72" color="#8c8c8c"/>
</svg>
'''
    open(os.path.join(HERE,'svg','icons',f'hand-solid-{k}.svg'),'w').write(svg)
    print('wrote svg/icons/hand-solid-%d.svg'%k)
