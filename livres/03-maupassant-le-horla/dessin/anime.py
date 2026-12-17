from lot import *
import pilotes,suite,reperage,lot,re
from math import tau
def live(i):
 R.use_finish('propre')
 c={}
 if i in (1,4):src=pilotes.recipe(i)
 elif i in (2,3,6):src=suite.recipe(i)
 elif i==5:src=reperage.recipe(i)
 else:return acteur(i)
 b=src.calques['fond'].dessin
 s=src.calques['sujet'].dessin
 if i==1:
  ast=[(606,204,.65),(893,456,.71),(701,522,.35)]
  for o in ast:b=b.replace(stars(*o),'')
  c['ciel']=Calque(lambda t:''.join(stars(x,y,z*(1+.58*sin(tau*t+j*2))) for j,(x,y,z) in enumerate(ast)),False)
  car=lambda h:m.groupe(H['carafe'](h),-139,31,-5,1.31,(540,660))
  verre=s.replace(car(.59),'').replace(stars(576,594,1.12),'')
  c['verre']=Calque(verre)
  c['eau']=Calque(lambda t:car(.92-.92*(.18*t+.82*m.doux(t)))+stars(576,594,1+.32*sin(tau*t)))
 if i==2:
  txt=re.findall('<text .*?</text>',b)
  for a in txt[1:]:b=b.replace(a,'')
  def plume(t):
   if t<.51:x,y=192+451*t/.51,527
   elif t<.6:
    u=m.doux((t-.51)/.09);x,y=643-434*u,527+83*u-57*sin(pi*u)
   else:x,y=209+383*(t-.6)/.4,610
   y+=6*sin(26*pi*t)
   a=-pi/20
   return ((x-540)*cos(a)-(y-680)*sin(a)+540,(y-680)*cos(a)+(x-540)*sin(a)+680)
  def trace(t):
   g=''
   for j,(x,y,w) in enumerate([(192,527,451*m.phase(t,0,.51)),(209,610,383*m.phase(t,.6,1))]):
    g+=f'<clipPath id="ligne{j}"><rect x="{x}" y="{y-66}" width="{w+3}" height="84"/></clipPath><g clip-path="url(#ligne{j})">'+txt[1+j]+'</g>'
   return rot(g,-9)
  c['mots']=Calque(trace,False)
  c['plume']=Calque(s.split(disk(560,618,8,K))[0],position=lambda t:(plume(t)[0]-568,plume(t)[1]-606),marge=60)
 if i in (3,4,5):
  flock={3:[(.02,583,205),(.07,673,133)],4:[(.02,178,177),(.03,88,232),(.04,255,269)],5:[(.05,170,208),(.02,281,149)]}[i]
  for a,x,y in flock:b=b.replace(m.oiseaux(a,x,y,1),'')
  c['vol']=Calque(lambda t:''.join(m.oiseaux(t,x,y,1,distance=P[i-1][0]*64,battements=P[i-1][0]*1.18+j*.22) for j,(_,x,y) in enumerate(flock)),False)
 if i==3:
  c['maison']=Calque(s)
  c['fleuve']=Calque(lambda t:''.join(l(f'M{42+30*j+27*sin(tau*t+j)} {585+32*j}h{82-12*j}',W,7) for j in range(5)),False)
 if i==4:
  for j in range(12):b=b.replace(l(f'M{659+23*sin(j)} {890+38*j}h{156+j*10}',W,7),'')
  c['reflets']=Calque(lambda t:''.join(l(f'M{659+32*sin(j+tau*t)} {890+38*j+7*sin(tau*t)}h{156+j*10+27*cos(j+tau*t)}',W,7) for j in range(12)),False)
  c['bateau']=Calque(s,position=lambda t:(146*t-73,10*sin(tau*t)))
 if i==5:salut(c)
 if i==6:
  for j in range(5):b=b.replace(e(490,849,88+78*j,15+23*j,N,W if j%2 else K,6),'')
  def cercles(t):
   return ''.join(e(490,849,12+78*j+86*t,4+20*j+20*t,N,W if j%2 else K,6) for j in range(5))
  c['onde']=Calque(cercles,False)
  c['bateau']=Calque(s,position=lambda t:(179*t-86,5*sin(2*tau*t)))
 return Plan(P[i-1][0],dict(fond=Calque(b,False,graine=3),**c))
def salut(c):
  ship=m.groupe(H['ship'](6).replace(G,W),-230,-42,-3,.51,(540,890))
  forme='M649 902Q650 794 596 722L486 566Q465 526 493 515Q519 504 554 547L620 621L593 335Q591 293 618 292Q646 291 649 331L680 530L682 247Q684 206 715 210Q740 214 739 250L746 525L775 285Q780 243 808 252Q831 258 825 297L806 553L855 395Q868 356 893 368Q916 379 904 414L851 642Q847 713 815 800L810 905Z'
  def tirage(d,c,dx,dy):
   return path(d,W,N)+place(path(d,c,N),dx,dy)+l(d,K,8)
  hand=tirage(forme,V,12,-7)
  hand+=path('M486 546L608 694Q652 746 656 837L812 827L821 770L757 790L702 762L655 678L546 553Z',J,N)
  hand+=l('M649 644Q693 677 700 744M683 608Q747 576 801 592M735 715Q742 671 795 642',K,6)
  hand+=path('M851 642L903 413L877 593L850 708L811 819L759 821Q822 756 851 642Z',K,N)
  hand+=l('M624 494l14 -4M699 424l21 -3M775 455l18 1M842 524l16 4',K,5)
  cuff=path('M626 827L840 815L851 943L614 960Z',W,K,8)+l('M633 851L834 838',K,4)+disk(791,887,17,G)+e(798,881,16,16,N,K,5)
  sleeve=path('M590 930L873 902L1107 1510H459Z',K,K,8)+place(path('M590 930L873 902L1107 1510H459Z',G,N),-11,6)+l('M590 930L873 902L1107 1510H459Z',K,9)+path('M590 930L699 921L683 1009L733 979L605 1430H470Z',K,N)+path('M695 938L773 924L693 1400H605Z',T,N)
  for j in range(3):sleeve+=disk(803+10*j,980+j*53,16,V)+e(794+10*j,985+j*53,15,15,N,K,5)
  c['navire']=Calque(ship,position=lambda t:(68*t-34,4*sin(tau*t)))
  def geste(t):
   h=rot(hand,9*sin(tau*t-1.1),729,868)
   r=rot(h+cuff+sleeve,8+2*sin(tau*t-.6),734,883)
   for j in range(3):r+=rot(path('M459 389L353 342L369 318Z',K,N),j*17+6*sin(tau*t+j*.2),538,422)
   return '<filter id="rough5" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence baseFrequency=".016" numOctaves="3" seed="12" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.25" xChannelSelector="R" yChannelSelector="G"/></filter><g filter="url(#rough5)">'+r+'</g>'
  c['salut']=Calque(geste,marge=40,bords=(('bottom',607,806),))
def chemise():
 s=q('M41 2200L119 1041Q137 932 423 873L553 950L661 873Q960 919 971 1054L1044 2200Z',G)
 s+=path('M65 1990L133 1047L370 947L215 1180L280 1150L148 1990Z',A,N)
 s+=l('M534 1004L535 2100M228 1088l-50 840M847 1079l54 870',K,6)
 for y in range(1140,1950,128):s+=disk(567,y,10,K)
 return s+path('M409 882L529 965L663 877L696 964L532 1066L371 947Z',W,K,7)
def acteur(i):
 def face(t,x,y,z,a):
  regard=dict(depart=(6,-2),arrivee=(-6,5),clignements=(.5,),duree=1.4) if i==7 else dict(depart=(-10,-4),arrivee=(10,-5),clignements=(),duree=1.2)
  return m.visage(t,x,y,z,inclinaison=0,yeux=regard,forme='long',nez='long',moustache='morse',cheveux='raie',age=('rides',),ombre=V,sourcils='fronces',neck_to=y+z*227)
 if i==7:
   b=fill(K)+path('M-20 142L1150 740V1410H-20Z',V,N)+place(fen(False),-65,83,1.18)
   b+=path('M-60 452L1140 1044V1190L-60 598ZM-60 689L1140 1281V1372L-60 780Z',T,N)
   b+=q('M-24 -20H160Q213 514 43 741L167 1400H-27Z',V)+l('M31 0Q91 493 15 701M98 0Q146 423 39 719',K,6)
   def malade(t):
    dy=10*sin(tau*t-.6)
    v=chemise()+rot(face(t,540,625,1.52,0),7+3*t+1.4*sin(tau*t*2),540,912)
    for j,(x,y) in enumerate([(264,547),(214,711),(852,640)]):
     v+=place(q('M0 -51Q-49 32 0 38Q48 31 0 -51Z',G,-6,4,5),x,y+(t-.5)*(90+38*j))
    return place(v,260+4*sin(5*pi*t),223+dy,.79)
   ombre=g(path('M-90 528L1230 1139V1600H-90Z',K,N),op=.68)
   ombre+=g(path('M-90 528L1230 1139V1225L-90 614Z',A,N),op=.73)
   ombre+=g(path('M409 334L1250 727V856L409 463Z',K,N),op=.59)
   ombre+=g(path('M1015 -60L1190 -60L1190 1510H834Z',K,N),op=.55)
   return Plan(1.4,dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),corps=Calque(malade,marge=40,bords=(('bottom',411,975),)),ombre=Calque(ombre,False,position=lambda t:(0,round(56*m.doux(t)-22)),marge=60)))
 b=lot.recipe(8).calques['fond']
 def veille(t):
  dy=7*cos(1.65*pi*t+.3)
  s=q('M180 1192L167 711Q215 621 483 670L585 1176Z',G)
  s+=place(portrait(),83,205+dy,.72)+rot(face(t,420,644+dy,1.15,0),-14-4*t,420,644+dy)
  return s
 drap=q('M-54 1060Q527 1078 781 865Q968 739 1150 931V1430H-54Z',V)+l('M113 1110l55 281M765 940l-207 238M967 913l-106 347',K,8)

 return Plan(1.2,dict(fond=b,veille=Calque(veille),couverture=Calque(drap,marge=30,bords=(('bottom',0,1080),('left',1100,1360),('right',980,1360)))))
