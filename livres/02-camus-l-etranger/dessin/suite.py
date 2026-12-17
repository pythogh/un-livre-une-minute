from pathlib import Path
src=Path('affiche.py').read_text()
exec(src.split("if '2'")[0].replace('affiche/{i}','suite/{i}'))
import inspect
exec('def sun('+Path('accord.py').read_text().split('def sun(')[1].split("if '2'")[0])
def nage(x,y,z,f):
 a=path('M-174 34Q-155 3 -90 -8L-54 -20L-35 -55L27 -55L46 -12Q96 1 152 -7L204 -19L239 -12L250 1L204 7L114 26Z',K)
 a+=path('M-187 26L-148 -143Q-138 -182 -101 -177L33 -133L76 -124L99 -108L59 -105L24 -109L-104 -129L-126 8Z',K)
 a+=line('M-163 -10L-126 -157L-28 -129',B,6)
 a+=path('M-52 -16Q-85 -85 -5 -86Q52 -88 56 -51L73 -37L58 -30L51 -6L10 3Z',K)
 if f:a+=path('M-14 -81Q-78 -84 -71 -42Q-75 -1 -171 24Q-81 29 -14 -18Z',K)+line('M-43 -54Q-18 -90 33 -71',Y,6)
 else:a+=path('M-43 -58L-48 -87Q18 -82 61 -90L49 -74Z',K)
 a+=line('M-194 35Q-129 26 -68 33T49 29T173 18M-109 60l95 -7M73 56l58 -7',P,6)
 return place(a,x,y,z,-5)
if '8' in sys.argv:
 R.use_finish('brouillon');b=C.sea_bg()
 b+=path('M301 316L458 313L430 329H329Z',K)+path('M386 310V139L314 301H381ZM397 186V295H450Z',W,K,4)
 b+=birds(576,92)+path('M-20 240L33 199L100 256L168 233L309 329H0Z',B,N)+path('M-20 240L33 199L100 256L168 233L309 329H0Z',H,N)
 for i in range(10):b+=rot(line('M860 37V7',K,4),i*36,860,140)
 for x,y in [(412,686),(675,942)]:
  for j in range(4):b+=place(path('M0 0Q-16 -32 0 -41Q18 -40 0 0Z',W,K,3),x-197+j*34,y-169-28*sin(j),.73,-45+j*25)
  for j in range(3):b+=line(f'M{x-255} {y+30+j*17}q62 -13 128 1',P,4)
 framed(8,b,nage(412,686,.98,0)+nage(675,942,1.14,1))
if '12' in sys.argv:
 R.use_finish('brouillon');b=C.window_front_bg()
 framed(12,b,C.shrug(.93))
if '16' in sys.argv:
 R.use_finish('brouillon');b=C.white_beach_bg()+birds(865,124)
 framed(16,b,C.trio(.44))
if '15' in sys.argv:
 C.LETTER[-1]='R. —   ';exec(inspect.getsource(C.letter).replace('66 if k','55 if k'),vars(C))
 R.use_finish('brouillon');b=C.raymond_table_bg()
 framed(15,b,rot(C.letter(4).replace('Cardo, serif','Georgia')+line('M510 855q65 -100 44 8l33 -34q-3 72 92 -8',K,5),-5,500,700))
if '10' in sys.argv:
 b=fill(K)+fill(H)
 for i in range(13):
  b+=box(i*96-30,0,9,1360,B,N)
 film=box(-100,0,1420,700,K,P,6)
 for x in range(-95,1350,88):
  for y in (18,618):film+=box(x,y,54,60,P,N,0,9)
 film+=box(111,95,850,506,Y,K,6,25)+box(111,95,850,506,J,N,0,25)
 film+=box(-200,95,265,506,Y,K,6,25)+box(1007,95,260,506,Y,K,6,25)
 gag=inspect.getsource(C.cinema_bg)
 exec('def gag():\n    p=Pen(1001)\n'+gag[gag.index('    # le gag'):gag.index('    # le faisceau') if '    # le faisceau' in gag else gag.index('    beam =')]+'    return p.svg()',vars(C))
 film+=C.gag()
 b+=rot(film,-7,533,362)+g(path('M132 661L927 562L1090 1300H0Z',Y,N),op=.37)
 for j in range(2):
  for i in range(8):b+=box(-120+170*i+85*j,866+j*185,155,252,B,K,6,45)+box(-110+170*i+85*j,885+j*185,135,238,T,Y,4,36)
 s=place(C.audience(1),-67,-85,1.14)
 framed(10,b,s)
if '11' in sys.argv:
 code=src[src.index("if '11'"):]
 exec(code.replace("R.use_finish('propre')","R.use_finish('propre')").replace('L665 606L680 878','L689 606L674 878').replace("scene=fill(B)","scene=fill(B)").replace("framed(11,b,s)","framed(11,b,s)"))
if '13' in sys.argv:
 b=fill(P)+fill(T)
 b+=disk(549,708,619,K)+disk(529,684,615,Y)+disk(529,684,604,A)
 for y in range(206,1220,125):
  w=(596**2-(y-684)**2)**.5
  b+=line(f'M{529-w} {y}h{w*2}',K,3)
 b+=rot(box(180,402,682,624,P,K,6)+box(205,426,630,576,N,B,5)+box(217,438,606,552,N,B,2),-12)
 b+=path('M-25 352L364 430L468 517L414 553L270 492L-20 458Z',B,N)
 b+=path('M1090 891L836 832L762 795L670 829L694 907L1086 1056Z',B,N)
 s=path('M-20 246L201 309L324 310L450 387Q468 408 438 417L349 384L495 461Q522 485 483 491L339 433L457 510Q486 548 429 540L315 474L390 535Q408 564 367 557L249 479L168 432L-20 384Z',P,K,8)
 s+=path('M-40 180L202 284L149 465L-40 429Z',K)+path('M-40 180L202 284L149 465L-40 429Z',J,N)+path('M199 281L236 300L181 470L145 461Z',P)
 s+=path('M1120 860L938 818L826 755L706 759Q674 779 713 796L793 802L628 825Q590 852 641 858L774 845L636 881Q599 904 652 916L772 892L688 925Q656 963 717 952L813 932L916 966L1120 1080Z',K)
 s+=path('M922 810L968 816L932 988L887 974Z',P)
 b+=e(568,712,130,69,N,B,18)
 s+=e(536,670,125,74,N,K,40)+e(536,670,125,74,N,Y,23)+line('M447 632Q495 594 550 599',W,9)
 s+=path('M639 512L652 581L705 594L652 605L638 676L628 604L564 594L628 584Z',W,K,4)
 framed(13,b,s)
if '14' in sys.argv:
 b=fill(B)+fill(T)
 for x in range(0,1090,79):
  for y in range(4,948,100):b+=place(path('M0 24Q-24 0 0 -25Q24 0 0 24Z',H,K,2),x,y)
 b+=box(-20,761,1120,191,K)+box(-20,774,1120,8,Y)+box(-20,957,1120,426,P)
 for j in range(7):
  for k in range(-5,6):
   x=565+k*177+(j%2)*89;y=978+j*79
   b+=path(f'M{x} {y}l89 -40 89 40 -89 40Z',B,K,3)
 b+=box(167,52,715,905,Y,K,13)+box(195,83,659,867,K)+box(221,101,609,840,Y)+box(221,101,609,840,J)
 b+=path('M221 101L662 64V986L221 940Z',B,K,12)+path('M247 133L632 110V486L246 477ZM248 556L632 565V938L248 909Z',H,K,6)
 b+=box(516,475,71,114,K)+disk(549,551,9,P)+box(438,497,127,27,Y,K,6,12)
 b+=path('M659 943L832 943L1121 1380H-14Z',Y,N)+path('M659 943L832 943L1121 1380H-14Z',J,N)
 b+=path('M829 230Q675 206 708 383L682 421L717 437L730 491L785 493L780 568L701 660L662 769V942H830Z',K)
 b+=line('M721 155l-13 -65M765 167l23 -72M796 192l46 -48',K,9)
 s=path('M253 1254L338 1099L403 1158L507 1072L527 1141L628 1107Q630 1256 489 1283Z',P,K,8)
 s+=path('M304 1171Q372 1250 561 1234L533 1262Q386 1278 286 1202Z',B,N)
 s+=path('M702 1148L801 1092L781 1163L711 1202ZM163 1103L249 1060L214 1161ZM573 1314L662 1236L691 1286Z',P)
 s+=line('M520 1160L813 1002M591 1139L951 1193M498 1155L382 1020',K,7)
 for x,y in [(813,1002),(943,1192),(382,1020)]:
  for i in range(6):s+=rot(e(x,y-27,14,25,W,K,4),i*60,x,y)
  s+=disk(x,y,13,K)
 framed(14,b,s)
if '17' in sys.argv:
 b=fill(P)+fill(J)+box(-20,0,1120,387,Y,N)+box(-20,392,1120,205,B,N)
 for y in range(401,599,33):
  for x in range(-80,1100,145):b+=line(f'M{x+y%71} {y}q24 -12 54 0',P,4)
 b+=birds(201,193)
 rock='M1100 90L845 160L754 271L517 343L309 721L224 979L444 1090L1120 918Z'
 b+=path(rock,K)+path('M1098 98L856 169L601 598L441 671L330 912L550 947L1080 838Z',H,N)
 b+=line('M965 157L871 320L813 318L646 521M508 417L399 675M999 449L942 514L934 711',B,8)
 b+=path('M1060 895Q348 982 22 1196L783 1139Z',B,N)
 b+=path('M915 480Q856 733 940 971Q963 1019 780 1056Q270 1137 550 1380H1100V1147Q844 1164 978 1092Q1085 1023 976 947Q901 750 915 480Z',B)
 b+=line('M916 535Q880 748 963 976Q980 1034 758 1087Q363 1176 591 1342M961 1195Q597 1217 811 1346',P,6)
 for x,y,r in [(844,1031,55),(892,1057,30),(751,1123,72),(327,1184,37),(123,1247,57),(943,1312,78)]:
  b+=e(x,y,r,r*.44,P,K,5)+e(x,y,r,r*.44,H,N)
 s=path('M157 1097L180 1063L259 1054L385 951L434 885L503 911L566 846L588 731L627 694L622 664L589 659L588 623L569 613L582 588Q573 527 649 520Q721 517 712 588L684 646L696 687L754 737L788 939L842 977L823 997L739 976L695 833L679 980Q676 1030 567 1023L427 980L278 1107Z',K)
 s+=path('M604 686L643 738L681 679L745 721L759 796L703 821L677 943L536 904L591 736Z',P,K,7)
 s+=path('M604 686L643 738L681 679L745 721L759 796L703 821L677 943L536 904L591 736Z',T,N)
 s+=path('M613 750L552 865L413 876L391 903L566 917L653 819Z',K)
 s+=line('M374 974L449 934L568 989M611 554Q658 530 686 565',B,6)
 framed(17,b,s)
