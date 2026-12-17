from pathlib import Path
src3=Path('lot3.py').read_text().replace('lot3/{i}','fin/{i}')
exec(src3.split("if '17'")[0])
def hair(x,y,r):
 return place(path('M-54 9Q-63 -16 -49 -33Q-45 -48 -28 -50Q-9 -63 5 -57Q23 -59 34 -48Q55 -42 56 -19L54 11Q46 -27 8 -21Q-31 -28 -54 9Z',K,N),x,y,r/54)
ac=Path('accord.py').read_text()
exec('def actor('+ac.split('def actor(')[1].split('def scene')[0])
base=actor
def actor(x,y,z):return base(x,y,z)+hair(x,y-z*743,56*z)
if '17' in sys.argv:
 code=src3[src3.index("if '17'"):src3.index("if '8' in sys.argv:")]
 code=code.replace("src.index(\" head=\")","src.index(\" head=\")")
 code=code.replace('Q584 511 607 470Q594 444 642 424Q632 383 698 380Q725 336 767 354Q816 309 873 352Q937 336 957 391Q1021 389 1027 458Q1078 500 1047 563Q1068 605 1032 649Q1025 697 992 717','Q596 498 617 446Q624 406 687 382Q728 339 784 349Q837 333 892 357Q950 366 980 408Q1043 448 1036 546Q1048 651 992 717')
 exec(code)
if '22' in sys.argv:
 R.use_finish('propre');R.STK_R=11
 exec('s=path(\'M208'+Path('refine.py').read_text().split("s=path('M208")[1].replace('finish(22','s+=hair(539,1091,112)\nfinish(22'))
if '28' in sys.argv:
 R.use_finish('brouillon');b=C.wall_night_bg()
 b+=path('M165 318L256 318L948 1312H-20Z',Y,N).replace('<path','<path opacity=".23"')
 b+=path('M448 1273L591 1283L1100 1351L1100 1380L723 1358Z',B,N)
 for j in range(7):
  for i in range(6):b+=line(f'M{i*185+(j%2)*90} {540+j*74}v72',K,2)
 framed(28,b,actor(520,1290,1))
if '29' in sys.argv:
 b=fill(Y)+fill(J)
 for i,t in enumerate(['OU POUR NE PAS','AVOIR PLEURÉ ?']):
  y=1053+126*i
  b+=rot(box(140+36*i,y-77,795,106,K)+box(128+36*i,y-89,795,106,W,K,4)+f'<text x="{525+36*i}" y="{y-11}" text-anchor="middle" font-family="Arial" font-size="79" font-weight="bold" fill="{K}">{t}</text>',-2+i,540,y)
 framed(29,b,C.black_sun())
if '26' in sys.argv:
 b=fill(B)+fill(H)
 for j in range(13):
  b+=line(f'M0 {j*111}h1110M{(j%2)*110} {111*j}v111',K,4)
  for i in range(5):b+=line(f'M{226*i+111*(j%2)} {111*j}v111',K,3)
 b+=box(166,65,834,1360,K)+box(195,92,763,1308,Y)+box(205,105,741,1288,J,N)
 for i in range(5):b+=box(246+154*i,94,22,1320,K,N)
 b+=box(183,262,787,24,K)
 p=R.Pen(712)
 R.visage(p,636,552,1.08,forme="long",nez="busque",cheveux="chauve",yeux="rond",regard=(-9,-3),sourcils="leves",age=("rides","creux"),bouche="ouverte",neck_to=854)
 s=p.svg()
 for x in [567,708]:s+=e(x,527,54,49,N,K,5)
 s+=line('M621 527Q636 515 653 527',K,5)
 s+=path('M304 1420Q294 1090 346 947Q380 885 529 847L550 786L713 786L745 839Q938 873 953 1014L1005 1420Z',K)
 s+=box(584,798,100,41,W,N)+line('M490 858Q632 1220 796 856',Y,6)
 s+=place(box(-14,-32,28,158,Y,K,3)+box(-54,-8,108,27,Y,K,3),629,1067,1,-9)
 for j in range(4):s+=rot(path('M86 500L386 481L377 510Z',W,K,5),j*13-22,86,500)
 s+=place(path('M-80 1380L-10 1103L150 936L215 748Q223 714 244 731Q257 742 249 809L238 868L384 658Q408 632 425 658Q436 674 415 702L319 857L478 714Q513 693 518 726L508 748L364 900L499 813Q538 794 537 833L517 856L391 961L476 927Q531 908 520 953L360 1069Q313 1123 225 1154L138 1406Z',K,P,10)+line('M166 978Q250 993 266 1079',B,8),-25,150,.93)
 framed(26,b,s)
if '27' in sys.argv:
 b=fill(K)+fill(T)
 for j in range(12):
  b+=line(f'M0 {j*122}h1090',B,3)
  for i in range(5):b+=line(f'M{256*i+j%2*130} {j*122}v122',B,3)
 b+=box(89,80,900,844,B,K,11)+box(125,115,828,769,K)+box(140,126,799,751,B,N)+box(140,126,799,751,H,N)
 for i in range(110):
  x=rng.randint(153,922);y=rng.randint(141,757)
  b+=disk(x,y,rng.randrange(2,6),P)
 for x,y,z in [(254,257,1),(546,350,.76),(691,207,.5),(794,563,.95),(489,644,.63),(293,535,.48)]:
  b+=place(path('M0 -46L7 -7L34 0L7 7L0 44L-7 7L-33 0L-7 -7Z',Y,N),x,y,z)
 b+=disk(800,315,81,Y)+disk(829,290,73,B)
 for i in range(12):
  x=140+67*i;y=759+int(35*sin(i*3.4))
  b+=box(x,y,68,878-y,K,N)+box(x+19,y+26,15,28,Y,N)
 for x in (161,369,583,903):b+=box(x,110,24,782,K,N)
 b+=box(57,876,962,35,B,K,7)+box(61,887,954,7,P,N)
 b+=path('M140 913H914L1079 1370H-10Z',B,N)+path('M140 913H914L1079 1370H-10Z',T,N)
 s=path('M-40 1400V1237Q6 1131 241 1062L263 981Q166 888 229 786Q291 714 381 751Q477 804 437 916L408 972L419 1054Q609 1110 656 1234L721 1410Z',K,N)+hair(332,851,112)
 framed(27,b,s)
