from lot import *
def recipe(i):
 R.use_finish('propre');rng=random.Random(44)
 if i==1:
  b=fill(K)+fill(J)+box(503,66,485,763,V,W,7)+box(535,100,421,695,K,G,5)+box(548,110,394,670,V,N)
  b+=disk(777,306,124,G)+disk(821,266,108,V)
  for j in range(47):b+=disk(rng.randrange(561,932),rng.randrange(124,656),rng.randrange(2,6),W)
  for x,y,z in [(606,204,.65),(893,456,.71),(701,522,.35)]:b+=stars(x,y,z)
  for x in range(550,950,44):
   y=rng.randrange(635,716);b+=box(x,y,44,788-y,K,N)+box(x+12,y+18,10,20,G,N)
  b+=box(534,555,422,21,K,N)+box(478,777,541,40,G,K,8)
  for x in range(0,490,49):b+=l(f'M{x} 0v893',V,3)
  b+=path('M-30 881L1110 784V1400H-30Z',V,K,9)+path('M-30 881L1110 784V1400H-30Z',A,N)
  for j in range(10):b+=l(f'M-20 {933+j*65}l1150 -101',K,3)
  b+=g(path('M550 564H945L615 1400H-150Z',G,N),op=.38)
  b+=path('M300 1040L557 1046L194 1390H-50V1250Z M809 1146L931 1143L740 1320H544Z',K,N)
  s=m.groupe(H['carafe'](.59),-139,31,-5,1.31,(540,660))
  s+=path('M718 899L939 920L901 1160L738 1143Z',W,K,8)+e(829,911,110,18,V,K,7)
  s+=path('M732 1043L916 1057L901 1160L739 1143Z',G,K,5)+l('M761 957L766 1096',K,7)
  s+=stars(576,594,1.12)
 if i==4:
  b=fill(G)+fill(D)+disk(750,291,195,W)
  for j in range(18):b+=m.groupe(l('M750 70V24',K,5),angle=j*20,pivot=(750,291))
  b+=path('M-20 518Q231 339 469 465T1110 418V782H-20Z',V,K,5)
  b+=path('M-20 508Q231 349 469 465T1110 418V782H-20Z',A,N)
  for x in range(0,1100,60):
   y=rng.randrange(570,670);b+=box(x,y,60,778-y,W,K,4)+path(f'M{x} {y}l30 -34l30 34Z',K,N)
  for x in (37,103,986,1051):
   h=rng.randint(230,432);b+=path(f'M{x} 740q-68 -91 0 -{h}q67 {h-93} 0 {h}',K,N)
  b+=box(-20,746,1120,680,V,K,7)+box(-20,746,1120,680,A,N)
  for j in range(18):
   for x in range(-50+j%2*78,1080,171):b+=l(f'M{x} {772+34*j}q47 -16 113 -3',G if j%3 else K,4)
  for j in range(12):b+=l(f'M{659+23*sin(j)} {890+38*j}h{156+j*10}',W,7)
  b+=path('M-20 1340L-20 1106L421 1380Z',K,N)+m.oiseaux(.02,178,177,1)+m.oiseaux(.03,88,232,1)+m.oiseaux(.04,255,269,1)
  s=m.groupe(H['ship'](6).replace(G,W),-27,76,-4,1.03,(540,680))
 if i==17:
  b=fill(K)+fill(J)
  for row in range(2):
   x=-20
   while x<1080:
    w=rng.randint(42,95);h=rng.randint(205,313);y=319+337*row-h
    col=rng.choice([V,G,K,K])
    b+=box(x,y,w,h,col,K,6,6)+box(x+11,y+20,w-22,h-45,N,W if col==K else K,3,3)
    b+=box(x+6,y+44,w-12,9,W,N)+box(x+6,y+h-45,w-12,6,W,N)
    x+=w
   b+=box(-20,320+337*row,1120,25,V,K,6)
  b+=path('M-20 786L1100 617V1390H-20Z',G,K,8)+path('M-20 786L1100 617V1390H-20Z',T,N)
  for j in range(9):b+=l(f'M-20 {862+86*j}l1120 -169',K,3)
  b+=path('M-20 837L722 958L1100 817V1390H956L-20 1047Z',V,N)
  b+=path('M0 985L428 1094L1080 924L1080 1144L487 1288L0 1124Z',K,N)
  s=m.groupe(H['page_turn'](.65),46,17,-8,1.16,(500,900))
  for j in range(3):s+=rot(path('M316 490L213 464L222 446Z',W,K,4),j*20,348,502)
 return Plan(P[i-1][0],dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s)))
