from sources_horla import H,P,root
import riso as R,mouvements as m
from moteur import Calque,Plan,rendu
from pathlib import Path
from math import sin,cos,pi
import random,sys
V,G,K,W=R.C1,R.C2,R.INK,R.PAPER
N='none';J='url(#dots1)';D='url(#dots2)';A='url(#hatch1)';T='url(#hatch2)'
def style(f,c,w):return f' fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def path(d,f=N,c=K,w=6):return f'<path d="{d}"'+style(f,c,w)
def box(x,y,a,b,f,c=K,w=5,r=0):return f'<rect x="{x}" y="{y}" width="{a}" height="{b}" rx="{r}"'+style(f,c,w)
def e(x,y,a,b,f,c=K,w=5):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}"'+style(f,c,w)
def g(s,t='',op=1):return f'<g opacity="{op}" transform="{t}">'+s+'</g>'
def rot(s,a,x=540,y=700):return g(s,f'rotate({a} {x} {y})')
def disk(x,y,r,c):return e(x,y,r,r,c,N)
def fill(c):return box(-30,-30,1140,1420,c,N)
def l(d,c=K,w=5):return path(d,N,c,w)
def place(s,x,y,z=1,a=0):return m.groupe(s,x,y,a,z,(0,0))
def stars(x,y,s):return place(path('M0 -43L6 -6L31 0L6 6L0 43L-6 6L-31 0L-6 -6Z',W,N),x,y,s)
q=R.reperage
def mur(c):
 s=fill(c)
 for x in range(-10,1100,94):
  s+=l(f'M{x} 0v1390',K,2)
  for y in range(50,1300,117):s+=place(path('M0 -23Q32 0 0 23Q-32 0 0 -23Z',A,K,2),x+47,y)
 return s
def table(y,c):
 s=q(f'M-24 {y}l1130 -27v950H-24Z',c)
 for j in range(16):
  h=y+27+j*34
  s+=l(f'M{j*173%430-230} {h}l{250+j*61%750} -18',K,3)
 return s
def fen(nuit):
 s=q('M0 0H401V609H0Z',V if nuit else G)+disk(258,145,85,W)
 if nuit:s+=disk(222,112,79,V)+stars(77,102,.6)+stars(339,259,.5)
 for j in range(9):
  x=j*45; y=381+j*67%136
  s+=box(x,y,45,609-y,K,N)+box(x+14,y+16,10,23,W,N)
 return s+box(125,0,18,609,K,N)+box(0,302,401,20,K,N)+box(-19,609,444,28,K,N)
def tete(x,y,z,a,yeux):
 return m.visage(.67,x,y,z,inclinaison=a,yeux=dict(arrivee=yeux),forme='long',nez='long',moustache='morse',cheveux='raie',age=('rides',),ombre=V,sourcils='fronces',neck_to=y+z*227)
def portrait():
 s=q('M91 1251L119 1041Q137 932 423 873L553 950L661 873Q960 919 971 1054L996 1251Q560 1358 91 1251Z',G)
 s+=path('M110 1233L133 1047L370 947L195 1238Z',T,N)+l('M534 1004L535 1282M228 1088l-24 159M847 1079l22 158',K,6)
 s+=path('M409 882L529 965L663 877L696 964L532 1066L371 947Z',W,K,7)
 return s
def linge(p,outline,neck_y,cx,opacity=.88):
 H['muslin'](p,outline,neck_y,cx,opacity)
 d=p.hand([(x+(14 if x>cx else -14),y+(10 if y>neck_y+40 else -12)) for x,y in outline],2,True)
 p.raw(('<g opacity=".08">' if opacity<.5 else '<g opacity=".30">')+q(d,G if cx<400 or cx>700 else V,fond=N)+'</g>')
 p.raw(place(q('M-54 1L49 -5L52 11L-54 18Z',V,6,-3,3),cx,neck_y))
def drap(*a,**kw):
 a[0].raw(tete(565,549,1,1,(2,-9)))
def variante(n,**kw):
 from types import FunctionType
 f=H[n]
 return FunctionType(f.__code__,dict(f.__globals__,**kw))
def recipe(i):
 R.use_finish('propre')
 if i==7:
  b=fill(V)
  for j in range(36):b+=rot(path('M528 644L477 -390L554 -390Z',J if j%2 else K,N),j*10,540,650)
  b+=disk(540,600,446,W)+e(549,595,446,446,N,K,7)
  s=portrait()+tete(540,625,1.52,7,(-4,6))
  for x,y in [(264,547),(214,711),(852,640)]:
   s+=place(q('M0 -51Q-49 32 0 38Q48 31 0 -51Z',G,-6,4,5),x,y)
  s=m.groupe(s,y=-44,zoom=.78,pivot=(540,680))
 if i==8:
  b=fill(K)+place(fen(True),591,59,.98)+path('M583 310L1092 649L0 1228V766Z',T,N)
  b+=q('M55 1369L69 611Q175 508 279 630L292 1400Z',V)
  s=q('M180 1192L167 711Q215 621 483 670L585 1176Z',G)+place(portrait(),83,205,.72)+tete(420,644,1.15,-19,(9,-10))
  s+=q('M-54 1060Q527 1078 781 865Q968 739 1150 931V1430H-54Z',V)
  s+=l('M113 1110l55 281M765 940l-207 238M967 913l-106 347',K,8)
 if i==9:
  b=H['bed_top_bg']()
  s=variante('pressed_sheet',head=drap)(.92)
  s+=q('M400 664Q531 576 669 665Q535 626 400 664Z',V,8,-4,4)
  for x in (462,605):s+=place(path('M-9 -72H9V-18H32L0 29L-32 -18H-9Z',K,N),x,554)
 if i in (10,11,12,13,14):
  night=i==12
  b=mur(V if night else G if i in (10,14) else W)
  b+=place(fen(night),-55 if i==10 else 618,46,.99)
  b+=path('M0 813L1090 338V1390H0Z',A,N)
  b+=table(861 if i!=11 else 981,V if i in (10,14) else G)
  if i==10:
   b+=e(540,1100,369,62,K,N)
   s=place(H['carafe'](0),-72,12,1.13)+q('M462 337L617 337L606 392H469Z',G)
  if i==11:
   s=place(portrait(),-34,147,.63)+tete(301,492,.99,10,(12,6))+place(H['carafe'](0),387,319,.79)
   s+=q('M762 546H864L858 591H765Z',G)
  if i in (12,13):
   b+=e(543,1157,508,70,K,N)
   if night:
    b+=path('M-20 778L108 690L690 903H-20Z',T,N)
   pen=H['Pen'](704)
   H['candle' if night else 'candle_out'](pen,108,962)
   b+=pen.svg()
   s=variante('wrapping',muslin=linge)(2 if night else 3)

  if i==14:
   b+=e(550,1190,358,67,K,N)
   s=variante('milk_empty',muslin=lambda p,o,y,c,opacity:linge(p,o,y,c,.15))(1)
   for j in [-1,0,1]:s+=rot(path('M541 539L527 401H570Z',K,N),j*29,550,619)
 return Plan(P[i-1][0],dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s)))
