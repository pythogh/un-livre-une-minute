from lot import *
def recipe(i):
 R.use_finish('propre');rng=random.Random(44)
 if i==24:
  b=fill(V)+fill(J)
  for x in range(-60,1160,87):
   b+=l(f'M{x} 0V1400',K,3)
   for y in range(53,1400,115):b+=place(path('M0 -23Q32 0 0 23Q-32 0 0 -23Z',A,K,2),x+44,y)
  b+=box(132,75,824,1400,K,W,8,62)+box(161,109,766,1340,G,V,9,47)+box(190,138,708,1300,K,W,5,39)
  for x in [237,337,774]:b+=path(f'M{x} 142h42L190 {142+(x-150)*2}v-80Z',T,N)
  b+=box(651,208,187,438,V,G,6)+box(734,208,12,438,K,N)+box(651,426,187,13,K,N)
  b+=disk(695,329,32,W)+disk(709,312,29,V)
  s=path('M55 1324L72 1109Q95 926 370 889L448 804H634L708 894Q981 917 1001 1115L1026 1320Q590 1490 55 1324Z',K,K,8)
  s+=path('M164 1332L188 1050L383 918L538 1293L709 908L957 1030L925 1332Q540 1450 164 1332Z',A,N)
  s+=path('M385 871L539 991L691 870L730 962L539 1324L352 958Z',W,K,9)
  s+=path('M452 956L533 989L619 948L578 1040L622 1170L525 1271L475 1158L502 1033Z',V,K,7)
  s+=l('M294 957L227 1073L334 1088L287 1140L440 1350M788 955L856 1069L754 1089L789 1147L645 1350',G,6)
  s+=m.visage(.67,535,604,1.51,inclinaison=-2,yeux=dict(arrivee=(-4,-2)),forme='long',nez='long',moustache='morse',cheveux='raie',age=('rides',),ombre=V,sourcils='fronces',neck_to=948)
  s+=path('M361 878L532 991L425 1050L340 947Z M710 875L541 991L652 1051L736 943Z',W,K,7)
  s+=path('M436 1016L531 990L634 1017L576 1076H498Z',V,K,7)
  s=m.groupe(s,y=-6,zoom=.60,pivot=(540,680))

 return Plan(P[i-1][0],dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s)))
