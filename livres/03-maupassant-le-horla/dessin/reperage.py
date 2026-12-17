from lot import *
def recipe(i):
 R.use_finish('propre');rng=random.Random(44)
 if i in (3,5,6):
  b=fill(G)+fill(D)
  x,y,r={3:(324,243,156),5:(768,280,185),6:(792,185,96)}[i]
  b+=disk(x-10,y+6,r,W)+e(x,y,r,r,N,K,6)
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
 if i==5:
  b+=box(-30,695,1160,750,V,N)+box(-30,695,1160,750,J,N)
  for j in range(270):
   x=rng.randrange(-20,1100);y=rng.randrange(705,1280)
   b+=l(f'M{x} {y}l{rng.randrange(6,45)} -2',K,rng.randrange(1,4))

  b+=path('M-25 1275Q319 1290 1120 923V1410H-25Z',K,N)
  for j in range(10):
   x=50+j*113
   b+=l(f'M{x} 1390q-10 -126 -66 {-166-j*16}',G,5)
  b+=m.oiseaux(.05,170,208,1)+m.oiseaux(.02,281,149,1)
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
  b+=l("M-20 686L1100 686",K,6)
  s=ship+rot(hand+cuff+sleeve,8,734,883)
  for j in range(3):s+=rot(path('M459 389L353 342L369 318Z',K,N),j*17,538,422)
 s='<filter id="rough5" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence baseFrequency=".016" numOctaves="3" seed="12" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.25" xChannelSelector="R" yChannelSelector="G"/></filter><g filter="url(#rough5)">'+s+"</g>"
 return Plan(P[i-1][0],dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s)))
