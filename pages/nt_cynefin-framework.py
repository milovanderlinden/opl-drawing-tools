# Cynefin Framework: the five domain stages, without words, all in vector (2026-12-28): Clear (a checklist, every item
# ticked), Complicated (an expert, account, with a magnifier, magnify, over cogs), Complex (three experiments, flask,
# two of them ticked and one crossed), Chaotic (a person, account, and a lightning bolt, lightning-bolt) and Confusion
# (a question, help, on a white disc between two arcs). The header and the official Cynefin image are not drawn here:
# they are the official image of the Cynefin wiki (issue #56).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

o=card(120,30,160,200,rx=14)+''.join(disc_badge('check-circle-solid',160,74+k*40,15,G)+f'<rect x="186" y="{69+k*40}" width="{(70,55,75,60)[k]}" height="11" rx="5.5" fill="#c7d3df"/>' for k in range(4))
stage('cynefin-framework-clear',o)
stage('cynefin-framework-complicated',icon('account',110,160,150,B)+icon('cog',250,110,130,"#5d7a99")+icon('cog',318,186,86,"#8aa0b8")+icon('magnify',176,80,96,B))
o=''.join(icon('flask',90+k*110,100,130,B)+disc_badge('check-circle-solid' if k!=1 else 'xmark-circle-solid',90+k*110,214,BADGE_ST,G if k!=1 else P) for k in range(3))
stage('cynefin-framework-complex',o)
stage('cynefin-framework-chaotic',icon('account',100,170,140,SKIN[0])+icon('lightning-bolt',236,130,250,"#ffc74a"))
o=f'<path d="M62 92 Q86 64 112 82" {st(7,"#7d93ab")}/><path d="M290 186 Q314 206 340 180" {st(7,"#7d93ab")}/>'
o+=f'<g filter="url(#sh)"><circle cx="200" cy="134" r="84" fill="#fff"/></g>'+icon('help',200,134,140,"#5d7a99")
stage('cynefin-framework-confusion',o)
