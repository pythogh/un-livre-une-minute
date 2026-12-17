def txt(x,y,s,z):return f'<text x="{x}" y="{y}" font-family="Georgia" font-weight="bold" font-size="{z}" text-anchor="middle">{s}</text>'
from pathlib import Path
src2=Path('suite.py').read_text()
exec(src2.split('def nage')[0].replace('suite/{i}', 'ret3/{i}'))
def swim(x,y,z,f):
 a=path('M-144 19Q-129 -13 -88 -18Q-43 -17 -41 -50L25 -36Q26 -7 67 -8Q99 -4 117 15Q38 32 -144 19Z',K,N)
 a+=path('M-40 -20C-82 -59 -50 -127 5 -118Q46 -115 49 -78L62 -60Q65 -55 54 -52L49 -31Q47 -20 20 -21L13 7H-49Z',K,N)
 if f:
  a+=path('M-8 -117Q-56 -131 -72 -72Q-82 -36 -139 -38Q-121 -16 -80 -20Q-116 -6 -159 -10Q-89 16 -40 -18Z',K,N)
  a+=line('M-114 -27Q-74 -23 -59 -62Q-45 -107 -3 -108',Y,6)
  a+=path('M-109 13Q-68 -29 -35 -9L-6 10Q-64 4 -109 13Z',B,N)
 else:
  a+=line('M-39 -88Q-22 -114 16 -106',B,5)
 a+=path('M-77 -4Q-33 -5 -8 16Q12 32 51 24Q91 13 114 19Q153 24 173 12Q161 38 116 38Q38 76 -27 46Q-67 31 -98 35Z',K,N)
 a+=line('M-70 0Q-39 0 -12 23Q12 42 45 34',B,5)
 return place(a,x,y,z)
if '8' in sys.argv:
 exec(src2[src2.index(" R.use_finish('brouillon');b=C.sea_bg()"):src2.index(' for x,y in [(412')].replace('\n ','\n').strip())
 for x,y,z in [(391,642,1),(664,922,1.19)]:
  for j in range(4):
   b+=place(line('M-250 7Q-148 -9 -78 5T61 4T205 2',W,6-j*.7),x-j*29,y+31+j*19,z*(1-.09*j))
  for j in range(3):b+=place(path('M0 0Q-12 -26 0 -30Q13 -26 0 0Z',W,K,3),x+138+32*j,y-11-32*sin(j),.8,20+j*16)
 R.use_finish('propre');R.STK_R=7
 finish(8,[R.doc(b+R.toile(.31)+R.gaufrage(.38),3,False,wob=3.5),R.doc(swim(391,642,1,0)+swim(664,922,1.19,1),5,True,(6,9,5,.24),wob=0)])
if '17' in sys.argv:
 b=fill(Y)+fill(J)+sun(260,177,106)
 b+=path('M-20 435L40 409L98 414L170 383L220 405L253 398L316 431L530 452H-20Z',B,K,4)
 b+=box(-20,433,1130,241,B,K,6)
 for i in range(6):
  for j in range(8):
   x=j*133-85+59*(i%2);y=462+i*36
   b+=line(f'M{x} {y}q30 -10 69 -2',P,4)
  b+=line(f'M{180+i*9} {454+37*i}l{155-16*i} -3',Y,7)
 b+=path('M-30 715Q180 606 461 655T1110 615V1400H-30Z',P,K,5)
 b+=path('M-30 715Q180 606 461 655T1110 615V1400H-30Z',J,N)
 b+=line('M-20 682Q180 589 411 628T980 612',W,9)
 for j in range(52):
  x=rng.randrange(580);y=rng.randrange(799,1210)
  b+=line(f'M{x} {y}l{rng.randrange(4,23)} -3',Y,3)
 b+=path('M-40 -40H1120V983L851 930L789 622L685 461L718 337L532 283L486 183L313 41L-30 18Z',K)
 b+=path('M540 -10L649 182L877 249L781 389L1120 824V-20Z',H,N)+line('M443 -15L537 134L572 127L634 221L824 297M1008 84L932 197L963 310',B,6)
 b+=path('M-30 1289L427 1008L1120 826V1390H-30Z',B,N)+path('M-30 1289L427 1008L1120 826V1390H-30Z',H,N)
 b+=path('M278 889L309 886L490 1041L454 1055Z',B,N)
 exec('def actor('+Path('accord.py').read_text().split('def actor(')[1].split('def scene')[0])
 b+=actor(292,889,.269)
 for x,y,z in [(61,1231,42),(118,1274,30),(162,1192,25)]:
  b+=e(x,y,z,z*.46,K,N)
 head='M1180 1440H486Q476 1190 608 1020L704 927L687 788Q620 756 605 700L570 641L584 561Q555 527 571 454C602 289 874 251 993 395Q1093 504 1001 689L958 767L983 897L1160 983Z'
 s=path(head,K,N)
 s+=path('M594 528Q594 393 768 342Q648 398 625 533L610 597Z',B,N)
 s+=line('M629 446Q670 385 718 373',P,5)
 s+=path('M672 638C643 554 744 546 739 626Q735 692 708 689',N,B,8)+line('M685 631Q684 595 711 605L705 645',B,5)
 s+=path('M676 887Q823 927 975 803L1006 892Q836 1009 654 972Z',P,K,9)
 shirt='M-10 1460L141 1217Q162 1162 287 1127Q466 1084 660 962Q839 993 1005 876L1135 905V1440Z'
 s+=path(shirt,P,K,9)+path(shirt,T,N)
 s+=path('M464 1440Q600 1212 1109 1010V1410Z',B,N)+path('M464 1440Q600 1212 1109 1010V1410Z',H,N)
 s+=line('M225 1163Q397 1188 413 1400M988 933Q824 1045 668 1010M606 1125L890 1031',K,6)
 framed(17,b,s)
