from lot import *
import duo2
def feu(x,y,z,a=0):
 d='M0 0C-193 -111 17 -255 -80 -422Q22 -362 34 -191Q107 -227 86 -308Q187 -121 0 0Z'
 return place(q(d,V)+path('M0 -7Q-44 -99 6 -217Q-1 -124 46 -94Q71 -153 64 -159Q87 -64 0 -7Z',W,K,4),x,y,z,a)
def flamme(p,x,y,h,w,k=0):
 p.raw(f'<g transform="translate({x} {y}) rotate({(k%4-1)*5}) scale({w/85} {h/414})">'+feu(0,0,1)+'</g>')
def recipe(i):
 R.use_finish('propre');rng=random.Random(44)
 if i in (1,3):
  b=duo2.recipe(24).calques['fond'].dessin
  s=path('M25 2010L72 1109Q95 926 370 889L448 804H634L708 894Q981 917 1001 1115L1055 2010Z',K,K,8)
  s+=path('M164 2010L188 1050L383 918L538 1293L709 908L957 1030L925 2010Z',A,N)
  s+=path('M385 871L539 991L691 870L730 962L539 1324L352 958Z',W,K,9)
  s+=path('M452 956L533 989L619 948L578 1040L622 1170L525 1271L475 1158L502 1033Z',V,K,7)
  s+=l('M294 957L227 1073L334 1088L287 1140L440 1350M788 955L856 1069L754 1089L789 1147L645 1350',G,6)
  s+=m.visage(.67,535,604,1.51,inclinaison=-2,yeux=dict(arrivee=(-4,-2) if i==1 else (11,-6)),forme='long',nez='long',moustache='morse',cheveux='raie',age=('rides',),ombre=V,sourcils='fronces',neck_to=948)
  s+=path('M361 878L532 991L425 1050L340 947Z M710 875L541 991L652 1051L736 943Z',W,K,7)
  s+=path('M436 1016L531 990L634 1017L576 1076H498Z',V,K,7)
  s+=l('M535 1330V2000M203 1310L191 1990M887 1310L915 1990',G,5)
  for y in (1440,1610,1780):s+=disk(576,y,15,W)
  if i==1:return Plan(1.4,dict(fond=Calque(b,False,graine=3),sujet=Calque(m.groupe(s,y=-6,zoom=.60,pivot=(540,680)),marge=90)))
 if i>1:
  b=fill(K)+disk(565,659,444,V)+e(574,652,444,444,N,G,5)
  b+=q('M-25 1129Q570 1065 1100 916V1410H-25Z',G)
  for x,h in [(42,724),(126,543),(1014,795),(926,473)]:
   b+=path(f'M{x} 1070q-137 -186 0 -{h}q126 {h-194} 0 {h}',K,N)+l(f'M{x} 805v350',K,13)
  for j in range(65):
   b+=place(path('M0 0l6 -28l7 17Z',W,N),rng.randrange(110,980),rng.randrange(32,623),rng.uniform(.4,1.3),26)
  maison=variante('house_fire',flame=flamme)(.94,2)
  if i==4:
   b+=path('M-28 1085L1110 903V1400H-28Z',G,N)+path('M457 872H544L1077 1400H-30Z',W,K,6)
   b+=path('M295 1390L326 1286L401 1200L423 1144Q377 1038 457 1021Q541 998 541 1092L529 1144L543 1160L683 1211L868 1410Z',K,N)
   b+=path('M-25 1286L261 1252L145 1369H-25Z M1120 1110L832 1202L930 1261L1120 1244Z',A,N)
   b+=e(492,907,316,33,K,N)
   s=place(maison,123,118,.69)
 return Plan(2.2,dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s,marge=90)))
