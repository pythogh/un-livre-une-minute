from lot import *
def recipe(i):
 R.use_finish('propre');rng=random.Random(44)
 if i==2:
  b=fill(V)+fill(J)
  for j in range(13):b+=l(f'M-20 {126*j}l1140 -210',K,4)
  b+=path('M0 10L668 -50L0 965Z',G,N)+path('M0 10L668 -50L0 965Z',T,N)
  b+=rot(box(129,244,760,942,K)+box(108,210,760,947,G)+box(131,220,707,910,W,K,8),-9)
  page=''
  for j in range(13):page+=l(f'M178 {366+j*57}h601',V,1.7)
  for x,y,txt,z in [(194,357,'8 mai',82),(192,527,'Quelle journée',68),(209,610,'admirable !',74)]:
   page+=f'<text x="{x}" y="{y}" font-family="Georgia" font-style="italic" font-size="{z}" fill="{K}">{txt}</text>'
  b+=rot(page,-9)
  b+=disk(909,1062,112,K)+disk(891,1039,98,V)+disk(891,1039,69,W)+disk(891,1039,54,K)
  s=place(path('M0 0L42 -113Q20 -366 294 -553L388 -609Q415 -484 352 -341L278 -306L334 -302Q243 -122 69 -89Z',W,K,8)+path('M40 -107Q104 -302 380 -593Q118 -224 74 -99Z',V,N)+l('M0 0Q126 -315 355 -559',K,9)+path('M0 0L24 -82L54 -64Z',K,N),568,606,.96,2)
  for j in range(7):s+=l(f'M{726+23*j} {343-j*30}l{93-j*6} -32',K,3)
  s+=disk(560,618,8,K)+disk(582,635,4,K)
 if i in (3,5,6):
  b=fill(G)+fill(D)
  x,y,r={3:(324,243,156),5:(768,280,185),6:(792,185,96)}[i]
  b+=disk(x,y,r,W)
  for j in range(18):b+=rot(l(f'M{x} {y-r-15}v-44',K,4),j*20,x,y)
  h={3:542,5:694,6:381}[i]
  b+=path(f'M-20 {h-107}Q220 {h-226} 532 {h-121}T1110 {h-116}V{h+40}H-20Z',K,N)
  for j in range(17):
   x=70*j;y=h-rng.randint(40,105)
   b+=box(x,y,70,h-y,W,K,4)+path(f'M{x} {y}l32 -26l38 26Z',V,K,3)+box(x+14,y+16,14,24,K,N)
  b+=box(-30,h,1160,1450-h,V,K,7)+box(-30,h,1160,1450-h,A,N)
  for j in range(22):
   yy=h+33+j*46
   for x in range(-65+91*(j%2),1080,180):b+=l(f'M{x} {yy}q52 -14 128 -3',G if j%3 else K,4)
   b+=l(f'M{(280 if i==3 else 696)+22*sin(j)-j*6} {yy}h{94+j*11}',W,7)
 if i==3:
  b+=path('M-20 837Q646 841 1100 565V1430H-20Z',G,K,7)+path('M-20 837Q646 841 1100 565V1430H-20Z',T,N)
  for x,y,h in [(802,811,530),(913,818,703),(1021,820,561),(61,909,548)]:
   b+=path(f'M{x} {y}q-133 -149 0 -{h}q114 {h-160} 0 {h}',K,N)+l(f'M{x} {y-228}v320',K,14)+l(f'M{x} {y-353}v287',G,4)
  b+=path('M84 1104L641 1109L1100 1318V1400L510 1314Z',V,N)+path('M338 1081L425 1076L838 1400H419Z',W,K,4)
  b+=m.oiseaux(.02,583,205,1)+m.oiseaux(.07,673,133,1)
  s=m.groupe(H['house'](False),104,121,-2,1.18,(290,980))
 if i==6:
  b+=path('M-30 575Q142 905 669 1087L1120 1204V1400H-30Z',K,N)
  for j in range(8):
   x=12+j*43;b+=l(f'M{x} 1150q8 -286 -67 {-435+32*j}',G,5)+e(x-63,742+j*32,9,47,G,N)
  for j in range(5):b+=e(490,849,88+78*j,15+23*j,N,W if j%2 else K,6)
  s=m.groupe(H['ship'](6).replace(G,W),184,-374,0,.32,(540,890))
 return Plan(P[i-1][0],dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s)))
