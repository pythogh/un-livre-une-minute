from lot import *
def rose():
 s=path('M-9 12L9 12L13 346L-2 361L-9 344Z',K,K,5)
 s+=q('M0 238Q55 95 179 158Q127 244 0 238Z',G)+l('M5 233L147 169',K,5)
 for j in range(5):
  s+=rot(q('M0 18C-156 30 -219 -153 -98 -167Q-41 -214 15 -147Q77 -93 0 18Z',V,8,-5,6),j*72,0,0)
 s+=q('M-92 -18C-115 -96 45 -123 82 -37C129 83 -92 129 -92 -18Z',V,8,-5,6)
 return s+l('M-80 31Q-52 -56 32 -47Q94 -28 40 14Q-31 57 -32 4Q-32 -19 12 -14',K,8)
def recipe(i):
 R.use_finish('propre');rng=random.Random(44)
 if i in (15,16):
  b=fill(G)+disk(745,283,181,W)+e(752,277,181,181,N,K,5)
  b+=q('M-35 790Q199 484 522 699Q734 786 1110 548V1400H-30Z',V)
  for x,y in [(43,185),(153,382),(949,346),(1067,124)]:
   b+=path(f'M{x} {y}q-153 610 0 709q133 -125 0 -709Z',K,N)+l(f'M{x} {y+325}v620',K,9)
  b+=path('M-25 975L1110 806V1400H-25Z',W,K,6)+m.oiseaux(.05,245,219,1)+m.oiseaux(.01,352,167,1)
  for _ in range(135):b+=l(f'M{rng.randrange(1100)} {rng.randrange(975,1370)}l11 -17',K,3)
  for x in range(-50,1200,95):
   y=rng.randint(1150,1360)
   b+=path(f'M{x} 1410Q{x-40} {y} {x-152} {y-72}Q{x+22} {y-70} {x+77} 1410Z',K,N)
  if i==15:
   s=path('M462 1410L512 782L526 798L543 773L500 1410Z',K,N)
   for x,y,a in [(504,1120,0),(497,1214,-116),(520,948,-133)]:
    s+=place(q('M0 0Q89 -197 278 -151Q156 38 0 0Z',G)+l('M0 0L216 -128',K,6),x,y,1,a)
   s+=place(rose(),677,387,1.04,21)
   for j in range(3):s+=rot(path('M441 752L336 746L345 713Z',W,K,6),j*29,521,752)
  else:
   b+=e(489,1079,161,22,K,N)
   s=place(rose(),427,472,.76,-49)
   for j in range(3):b+=l(f'M{142+j*26} {771+j*24}q141 46 297 -1',W,5)
 if i==18:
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
  b+=e(533,1169,395,76,K,N)
  s=place(H['armchair'](1),87,31)
  b+=q('M-80 1260L1140 1044V1410H-80Z',G)
 if i==19:
  b=H['clipping_bg']().replace('Liberation Serif, serif','Georgia').replace('font-size="78"','font-size="60"').replace('font-size="34"','font-size="30"')
  s=H['pince_nez'](0)
  b+=rot(q('M164 610L850 603L834 617L162 629Z',G,-7,4,3),-4,540,640)
 if i==20:
  b=H['brazil_map_bg']().replace('Liberation Serif, serif','Georgia').replace('font-size="34"','font-size="24"').replace('letter-spacing="2"','letter-spacing="1"')
  s=H['map_carafe'](.51)+q('M590 502L669 502L665 534L594 534Z',G,-6,4,5)
 if i==21:
  b=fill(V)
  for r in (191,267,374,516,684):b+=e(537,608,r,r,N,K,5)
  b+=q('M-30 1105L1120 1071V1400H-30Z',G)
  for j in range(43):b+=l(f'M{rng.randrange(1050)} {rng.randrange(1111,1360)}h72',K,4)
  s=H['onomatopee']('DONG…',89,707,192,G,1,rot=-7).replace('Liberation Sans, sans-serif','Arial')
  s+=m.groupe(H['ship'](6).replace(G,W),0,192,0,.32,(540,890))
 if i==22:
  b=fill(V)+fill(A)
  b+=q('M-30 185L1100 451V827L-30 901Z',G)
  b+=path('M-30 0H1120V501Q875 558 748 404Q449 518 302 336Q116 385 -30 292Z',K,N)
  b+=path('M1100 718Q805 527 611 702T-40 678V850H1100Z',V,K,6)
  b+=q('M-25 839L1111 775V1400H-25Z',V)
  for j in range(108):b+=l(f'M{rng.randrange(-86,1080)} {rng.randrange(842,1400)}l{rng.randrange(44,150)} -9',G if j%4 else K,4)
  for j in range(99):b+=l(f'M{rng.randrange(-50,1200)} {rng.randrange(575)}l-37 74',W,3)
  s=m.groupe(H['ship'](6).replace(G,W),-179,-62,-6,.36,(540,890))
  b+=path('M-41 1390L1120 1053V1410Z',K,N)
 if i==23:
  b=fill(V)+fill(J)
  for j in range(13):b+=l(f'M-20 {126*j}l1140 -210',K,4)
  b+=q('M0 10L668 -50L0 965Z',G)+path('M0 10L668 -50L0 965Z',T,N)
  b+=rot(box(129,244,760,942,K)+box(108,210,760,947,G)+box(131,220,707,910,W,K,8),-9)
  page=''
  for j in range(13):page+=l(f'M178 {366+j*57}h601',V,1.7)
  for x,y,txt,z in [(194,357,'19 août',82),(192,527,'Il s’appelle…',68),(209,730,'le Horla.',122)]:
   page+=f'<text x="{x}" y="{y}" font-family="Georgia" font-style="italic" font-size="{z}" fill="{K}">{txt}</text>'
  b+=rot(page,-9)
  b+=disk(909,1062,112,K)+disk(891,1039,98,V)+disk(891,1039,69,W)+disk(891,1039,54,K)
  s=place(path('M0 0L42 -113Q20 -366 294 -553L388 -609Q415 -484 352 -341L278 -306L334 -302Q243 -122 69 -89Z',W,K,8)+path('M40 -107Q104 -302 380 -593Q118 -224 74 -99Z',V,N)+l('M0 0Q126 -315 355 -559',K,9)+path('M0 0L24 -82L54 -64Z',K,N),682,701,.84,0)
  for j in range(7):s+=l(f'M{820+18*j} {466-j*29}l{93-j*6} -32',K,3)
  s+=disk(680,714,17,K)+disk(709,727,6,K)
 return Plan(P[i-1][0],dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s)))
