from lot import *
def chemise():
 s=q('M41 2200L119 1041Q137 932 423 873L553 950L661 873Q960 919 971 1054L1044 2200Z',G)
 s+=path('M65 1990L133 1047L370 947L215 1180L280 1150L148 1990Z',A,N)
 s+=l('M534 1004L535 2100M228 1088l-50 840M847 1079l54 870',K,6)
 for y in range(1140,1950,128):s+=disk(567,y,10,K)
 return s+path('M409 882L529 965L663 877L696 964L532 1066L371 947Z',W,K,7)
def version(i):
 R.use_finish('propre')
 cal={}
 if i<3:
  if i==1:
   b=fill(W)+place(fen(False),-65,83,1.18)+path('M-25 823L1090 157V1420H-25Z',V,N)
   b+=path('M488 858L1093 505V620L488 967ZM488 1030L1093 677V783L488 1140Z',A,N)
   b+=q('M-24 -20H160Q213 514 43 741L167 1400H-27Z',V)+l('M31 0Q91 493 15 701M98 0Q146 423 39 719',K,6)
  else:
   b=fill(K)
   for x in range(45,1100,105):b+=l(f'M{x} 0v980',V,4)
   b+=q('M-24 387L1120 270V1390H-24Z',V)+q('M86 383L876 171L1090 994L207 1190Z',W)
   b+=l('M144 431l229 39M851 244l-61 151M156 510l140 4',K,6)
  s=chemise()+tete(540,625,1.52,10 if i==1 else -9,(-4,6))
  for x,y in [(229 if i==2 else 264,547),(214,711),(852,640)]:s+=place(q('M0 -51Q-49 32 0 38Q48 31 0 -51Z',G,-6,4,5),x,y)
  s=place(s,260 if i==1 else 72,223 if i==1 else 52,.79 if i==1 else .82)
  if i==2:
   cal['couverture']=Calque(q('M-45 1130L1130 858V1410H-45Z',V)+path('M-45 1173L1130 901V984L-45 1256Z',T,N)+l('M-20 1164L1120 900M252 1166l-83 236M865 1025l-213 393',K,7),False)
 else:
  b=mur(W)+place(fen(False),618,46,.99)+path('M0 813L1090 338V1390H0Z',A,N)
  if i==3:
   s=place(chemise(),-34,147,.63)+tete(301,492,.99,10,(12,6))
   cal['table']=Calque(table(981,G)+e(820,1081,201,34,K,N),False)
   cal['verre']=Calque(place(H['carafe'](0),387,319,.79)+q('M762 546H864L858 591H765Z',G))
  else:
   b+=table(1102,V)+e(801,1220,267,39,K,N)
   s=place(chemise(),-230,217,.88)+tete(245,706,1.35,12,(13,2))
   cal['verre']=Calque(place(H['carafe'](0),94,-28,1.3)+q('M717 346H871L863 405H725Z',G))
 return Plan(1.4,dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),personnage=Calque(s),**cal))
