from lot import *
import lot,coupes,suite3
from math import tau,radians
def ease(t,a=0,b=1):return m.doux(m.phase(t,a,b))
def live(i):
 R.use_finish('propre')
 c=(coupes.version(4) if i==11 else suite3.recipe(i) if i>=15 else lot.recipe(i)).calques
 bg=c['fond']
 b=bg.dessin
 if i==9:
  def pression(t):
   u=.05+.91*ease(t)+.032*sin(tau*2.3*t)
   def souffle(p,**kw):
    p.raw(rot(tete(565,549+15*u,.99,-4,(2,-9)),-5*u,565,549))
   s=variante('pressed_sheet',head=souffle)(u)
   s+=m.groupe(q('M400 664Q531 576 669 665Q535 626 400 664Z',V,8,-4,4),zoom=u*u*(3-2*u),pivot=(530,700))
   return s
  c['sujet']=Calque(pression)
 elif i==11:
  def homme(t):
   dy=7*sin(tau*t-.5)
   head=m.visage(t,245,706+dy,1.35,inclinaison=0,yeux=dict(depart=(1,-5),arrivee=(12,5),clignements=(.3,),duree=1.4),forme='long',nez='long',moustache='morse',cheveux='raie',age=('rides',),ombre=V,sourcils='fronces',neck_to=1012+dy)
   return place(coupes.chemise(),-230,217+dy,.88)+rot(head,4+7*ease(t),245,954+dy)
  c['personnage']=Calque(homme,marge=40,bords=(('bottom',10,500),('left',1220,1360)))
 elif i in (15,16):
  oiseaux=[(.05,245,219),(.01,352,167)]
  for o,x,y in oiseaux:b=b.replace(m.oiseaux(o,x,y,1),'')
  def vol(t):
   u=(2.4*t if i==15 else 2.4+1.7*t)/4.1
   return ''.join(m.oiseaux(u,x,y,1,distance=185,battements=5+j*.33) for j,(_,x,y) in enumerate(oiseaux))
  c.pop('sujet')
  c['oiseaux']=Calque(vol,False)
  fleur=suite3.rose()
  if i==15:
   bas=suite3.recipe(15).calques['sujet'].dessin.split(place(fleur,677,387,1.04,21))[0]
   racine=bas[bas.index('/>')+2:]
   def point(t):
    a=1+22*ease(t,0,.52)-13*ease(t,.52,1)
    u=ease(t,.52,1)
    return 527+351*sin(radians(a))+36*u,789-351*cos(radians(a))-142*u,a
   def casse(t):
    x,y,a=point(t)
    haut=place(fleur,x,y,1,a)
    if t<.56:
     bas=path('M462 1410L514 766L540 766L500 1410Z',K,N)
    else:
     recul=18*sin((t-.56)*pi*4)*(1-t)/.44
     bas=path(f'M462 1410L{512-recul} 782l14 16l17 -25L500 1410Z',K,N)
    return bas+racine+haut
   c['rose']=Calque(casse,marge=32,bords=(('bottom',473,492),),repere=lambda t:point(t)[:2])
   def eclats(t):
    u=m.phase(t,.54,.87)
    return m.groupe(''.join(rot(path('M441 752L336 746L345 713Z',W,K,6),j*29,521,752) for j in range(3)),zoom=.7+.65*u,pivot=(521,752),opacite=min(1,3*sin(pi*u)))
   c['cassure']=Calque(eclats,False)
  else:
   b=b.replace(e(489,1079,161,22,K,N),'')
   for j in range(3):b=b.replace(l(f'M{142+j*26} {771+j*24}q141 46 297 -1',W,5),'')
   def point(t):return 624-299*ease(t),301+178*sin(pi*t*.85)
   def flotte(t):
    x,y=point(t)
    return place(fleur,x,y,1-.28*ease(t),10-72*ease(t,0,.78)+9*ease(t,.8,1))
   c['ombre']=Calque(e(489,1079,161,22,K,N),False,position=lambda t:(point(t)[0]-385,0))
   c['rose']=Calque(flotte,repere=point)
   c['air']=Calque(lambda t:m.groupe(''.join(l(f'M{142+j*26} {771+j*24}q141 46 297 -1',W,5) for j in range(3)),x=160-206*t,opacite=sin(pi*t)),False)
  bg.dessin=b
 else:objets(i,c)
 return Plan(P[i-1][0],c)
def objets(i,c):
 bg=c['fond']
 s=c.pop('sujet').dessin
 def lumiere(t):
  return m.groupe(path('M-80 757L1160 199V430L-80 989Z',W,N),y=141*t,opacite=.16+.045*sin(pi*t))
 if i==10:
  c['matin']=Calque(lumiere,False)
  c['carafe']=Calque(s)
  def derniere(t):
   y=611+407*(.25*t+.75*t**2)
   x=602+79*sin(pi*t)
   return place(q('M0 -32Q-32 19 0 24Q29 19 0 -32Z',G,-3,2,4),x,y,.77)+stars(426,630+208*t,.3+.8*sin(pi*t))
  c['goutte']=Calque(derniere,False)
 if i in (12,13):
  pen=H['Pen'](704)
  H['candle' if i==12 else 'candle_out'](pen,108,962)
  old=pen.svg()
  pre=old.rsplit('<path',2 if i==12 else 1)[0]
  bg.dessin=bg.dessin.replace(old,pre)
  if i==12:
   def bougie(t):
    x=108+12*sin(7*pi*t)+5*cos(17*pi*t)
    y=667+14*sin(11*pi*t)
    return g(disk(108,718,145+22*sin(7*pi*t),W),op=.14)+path(f'M108 741Q67 731 {x} {y}Q151 719 108 741Z',W,K,4)
   c['feu']=Calque(bougie,False)
   stages=[variante('wrapping',muslin=linge)(j) for j in range(4)]
   c['tissus']=Calque(lambda t:stages[sum(t>=v for v in (.54,.7,.85))])
  else:
   c['matin']=Calque(lumiere,False)
   c['fumee']=Calque(lambda t:g(l(f'M110 882q{40*sin(tau*t)} -55 -8 -99t{34*cos(tau*t)} {-80-88*t}',W,9),op=1-.74*t),False)
   c['tissus']=Calque(s)
 if i==14:
  c['matin']=Calque(lumiere,False)
  for j in [-1,0,1]:s=s.replace(rot(path('M541 539L527 401H570Z',K,N),j*29,550,619),'')
  c['verre']=Calque(s)
  def choc(t):
   r=.22+.85*ease(t,0,.32)-.23*ease(t,.33,.62)+.19*ease(t,.63,1)
   return m.groupe(''.join(rot(path('M541 539L527 401H570Z',K,N),j*(24+7*t),550,619) for j in [-1,0,1]),zoom=r,pivot=(550,619))
  c['impact']=Calque(choc)
  c['lait']=Calque(lambda t:place(path('M0 -28Q-20 14 0 18Q20 14 0 -28Z',W,K,3),643,826+314*t*t),False)
