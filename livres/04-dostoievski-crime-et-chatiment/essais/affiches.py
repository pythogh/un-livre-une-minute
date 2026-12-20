from PIL import Image
from book import load_books
import riso as R,mouvements as m
from moteur import Calque,Plan,rendu
from pathlib import Path
from math import sin,cos,pi
import random,sys
V,G,K,W=R.C1,R.C2,R.INK,R.PAPER
N='none';J='url(#dots1)';D='url(#dots2)';A='url(#hatch1)';T='url(#hatch2)'
def style(f,c,w):return f' fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def path(d,f=N,c=K,w=6):return f'<path d="{d}"'+style(f,c,w)
def box(x,y,a,b,f,c=K,w=5,r=0):return f'<rect x="{x}" y="{y}" width="{a}" height="{b}" rx="{r}"'+style(f,c,w)
def e(x,y,a,b,f,c=K,w=5):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}"'+style(f,c,w)
def g(s,t='',op=1):return f'<g opacity="{op}" transform="{t}">'+s+'</g>'
def rot(s,a,x=540,y=700):return g(s,f'rotate({a} {x} {y})')
def disk(x,y,r,c):return e(x,y,r,r,c,N)
def fill(c):return box(-30,-30,1140,1420,c,N)
def l(d,c=K,w=5):return path(d,N,c,w)
def place(s,x,y,z=1,a=0):return m.groupe(s,x,y,a,z,(0,0))
def stars(x,y,s):return place(path('M0 -43L6 -6L31 0L6 6L0 43L-6 6L-31 0L-6 -6Z',W,N),x,y,s)
q=R.reperage
import runpy
V,G='#d0142c','#c9a227'
def hero(t,scene):
 s=q('M62 1450L87 1082Q94 1008 164 980L326 919L468 924L626 992Q699 1016 708 1119L732 1450Z',G)
 s+=path('M320 827L463 823L474 950L393 1020L310 948Z',W)
 s+=q('M300 911L393 995L484 916L522 967L400 1146L256 966Z',W)
 s+=q('M386 997L412 991L438 1024L398 1143L363 1033Z',V)
 s+=l('M300 922L192 1016L259 1049L223 1094L423 1363M486 930L578 1021L523 1052L559 1091L414 1303M176 1170L170 1430M617 1189L631 1430',K,5)
 f=path('M234 642Q232 483 386 480Q567 484 553 669L538 791L467 892L400 925L327 896L257 796Z',W)
 f+=path('M516 699Q578 650 564 726Q557 769 525 769Z',W)
 f+=path('M242 729L213 640L223 578L199 588Q235 484 328 461L306 442Q460 419 521 489Q598 531 550 683L523 712L506 602Q437 584 359 535Q308 602 249 625Z',K)
 f+=l('M292 495Q340 466 407 478M386 499Q453 543 495 550',W,4)
 f+=l('M266 663L341 639M422 642L497 658',K,10)
 for x in [309,456]:
  f+=path(f'M{x-36} 698q31 -30 67 -1q-39 20 -67 1Z',W,K,4)+disk(x+6,695,10,K)+l(f'M{x-28} 722l38 4',K,3)
 f+=l('M384 692L367 777L388 783M357 841Q388 823 423 835M379 857L402 856',K,5)
 if scene==21:
  for x,y in [(242,671),(552,757),(589,824)]:f+=place(path('M0 -42Q-36 19 0 23Q35 18 0 -42Z',W,K,5),x,y,.85)
 return s+rot(f,{5:8,9:-6,21:15}.get(scene,0),388,863)
def axe(sh=False):
 a=path('M-25 34L-35 -800Q-8 -825 27 -808L32 46Z',K if sh else G,K)
 a+=path('M-91 -69L40 -70Q139 -71 214 -149Q277 -8 218 129Q124 66 40 65L-91 62Z',K,K)
 if not sh:a+=path('M204 -126Q259 -7 211 110L179 90Q229 -14 173 -95Z',W,N)+l('M-65 -43V39H11',G,5)+l('M-9 -765L-12 -176',K,4)
 return a
def marks(x,y,z=1,a=0):
 return place(path('M-9 -32L-25 -148L14 -149L8 -34Z M35 -26L82 -119L111 -93L47 -18Z M-42 -19L-117 -92L-83 -116L-29 -29Z',W,K,6),x,y,z,a)
from compositions import calques_horla,portrait
from moteur import valeur
import re
def h(n,k='fond',t=.5):
 return valeur(calques_horla(n,{}, {})[k].dessin,t)
def word(v,x,y,z,c=K):
 return f'<text x="{x}" y="{y}" text-anchor="middle" stroke="{K}" stroke-width="{4 if c==W else 1}" font-family="Georgia" font-style="italic" font-size="{z}" fill="{c}">{v}</text>'
def basket():
 a=path('M260 513Q470 117 688 513',N,K,26)+path('M260 513Q470 117 688 513',N,W,12)
 a+=q('M163 506H761L690 868Q467 900 231 868Z',W)
 for y in range(570,865,51):a+=l(f'M{180+(y-570)//5} {y}q280 22 {560-2*((y-570)//5)} 0',K,5)
 for x in range(210,730,46):a+=l(f'M{x} 531L{462+(x-462)*.78} 865',K,5)
 a+=box(150,482,624,57,G,K,8,19)
 return a
def apple(x,y,z):
 return place(q('M0 -63C111 -123 128 54 42 79L0 73C-89 111 -138 -118 0 -63Z',V)+l('M0 -57Q-9 -115 31 -130',K,10)+path('M-1 -84Q-76 -80 -86 -136Q-26 -142 -1 -84Z',K),x,y,z)
def hat():
 return path('M-252 0Q-244 -30 -160 -38Q-158 -238 -6 -234Q163 -239 166 -40Q274 -27 250 10Q79 92 -252 18Z',K)+q('M-154 -93Q6 -50 159 -89L163 -39Q5 10 -159 -40Z',V)+l('M-151 -30Q0 16 153 -31',W,5)
def rays(x,y):
 return ''.join(rot(l(f'M{x} {y-180}v-37',K,4),j*15,x,y) for j in range(24))
def scene(i,t):
 b=s=''
 if i==5:
  b=h(8)+path('M-30 -30H1160V4L-30 279Z',G)+l('M-10 252L1040 0',K,4)
  b+=box(634,963,528,115,W,K,8,48)+box(491,1058,630,360,V)+l('M657 1100L738 1368M685 1100L767 1368M692 988l27 13',K,5)
  s=place(hero(t,i),53,186,.86)
 if i==6:
  b=re.sub('<text .*?</text>','',h(2))
  b+=rot(word('Une théorie',440,371,73)+l('M203 418H670',K,5)+word('Les hommes',391,589,55)+word('extraordinaires…',419,683,54),-9)
  s=h(2,'plume',.73)
 if i==9:
  b=h(24)
  s=place(hero(t,i),165,50,.95)
  s+=g(path('M108 1018L719 352L755 367L108 1102Z M122 1127L685 518L683 551L131 1150Z',W,N),op=.21)
 if i==10:
  b=fill(G)+fill(T)
  for j in range(10):
   x=118*j-7
   b+=l(f'M{x} 0v1390M{x+9} 0v1390',K,4)+disk(x+51,116,8,K)+disk(x+51,1234,8,K)
  b+=path('M-20 -20H1130V55L-20 576Z M-20 1140L1130 659V1400H-20Z',K,N)
  b+=rot(box(-110,667,1310,126,V)+l('M-110 690H1200',K,5),-22,540,720)
  for x,y in [(438,788),(777,651)]:
   b+=disk(x,y,30,W)+l(f'M{x} {y}v80q4 56 48 20l5 -25',K,15)
  s=place(axe(),237,873,.88,68)+marks(389,740,.94,-25)
  s+=rot(word('TCHAK',660,430,138,W),-12,660,430)
 if i==11:
  b=fill(G)+fill(T)+q('M230 -30H950L827 1420H67Z',V)
  b+=g(path('M245 -20H654L389 1410H14Z',A,N),op=.67)
  b+=path('M-20 -20H508L282 329L364 363Q194 686 102 1400H-20Z M1034 -40L838 315L917 385L814 431L941 1400H1150V-40Z',K,N)
  b+=l('M468 -10L250 339L333 376Q128 853 66 1372M1054 0L870 312L950 387L840 449L975 1420',G,6)
  b+=l('M716 58L460 800M737 58L482 796M186 1099L662 1228L687 1169',K,5)
  for y in [654,834,1014]:b+=disk(918+y*.07,y,21,G)+disk(918+y*.07,y,6,K)
  for j in range(22):
   b+=l(f'M{738-j*10} {50+j*29}l-4 13',W,3)
  b+=path('M139 1112L737 1250L718 1330L118 1190Z',G,K,7)+l('M157 1136L715 1268',K,4)
  b+=g(path('M870 -10L300 1360L-10 1410L69 1032Z',K,N),op=.35)
  s=place(axe(),389,1000,1.08,24)
  s+=path('M217 470Q338 399 451 428L570 476L680 523Q712 552 673 585Q696 624 645 650Q648 699 599 703Q585 751 538 735L405 681Q351 666 292 610L223 603Z',W,K,8)
  s+=l('M673 585L535 532M645 650L510 594M599 703L484 655',K,7)
  s+=path('M307 473Q363 397 456 391L593 406Q667 429 625 472Q601 488 503 474L439 533',W,K,8)
  s+=path('M155 416L298 408L335 652L177 691Z',W,K,7)
  s+=q('M-60 432L235 391L277 690L-70 826Z',K,7,-4,6)
  s+=l('M207 426L241 656',G,5)+disk(185,622,15,G)+disk(127,641,15,G)
 if i==17:
  b=h(11)+path('M-20 860H1110V1400H-20Z',K,N)
  b+=box(74,-50,478,991,K)+box(108,-30,409,957,W)+path('M118 -10L372 88L396 851L114 921Z',V)+disk(332,455,24,K)
  b+=path('M119 921L517 921L966 1390H-30Z',G,N)
  for j in range(4):b+=l(f'M{154+100*j} 926l{j*139-141} 485',K,4)
  s=place(rot(basket(),8,451,648),337,400,.83)+marks(493,646,.85,-46)
  for x,y in ((589,798),(717,772),(818,802)):s+=apple(x,y,.66)
  s+=rot(box(465,791,527,45,G,K,6,13),8,720,823)
 if i==18:
  b=fill(G)+fill(D)
  for j in range(-2,10):b+=l(f'M-20 {142*j}l1170 298',K,4)
  b+=path('M-20 -20H1100V44L-20 301Z',K,N)+place(axe(True),687,347,1,-44)
  b+=e(228,959,289,48,K,N)+e(698,1100,148,23,K,N)+e(925,1267,162,20,K,N)
  s=place(rot(basket(),65,461,650),-58,193,.8)+marks(675,797,.8,53)
  for args in [(698,1028,.9),(932,1213,.72),(908,772,.65)]:s+=apple(*args)
 if i==20:
  b=h(16)+e(537,1080,430,101,K,N)
  for j in range(14):b+=l(f'M{64+j*67} 1089q-8 -72 -46 -99',K,5)
  s=q('M371 877Q194 1036 351 1114Q575 1189 634 1083Q670 986 514 872L553 784L438 802L335 753Z',V)
  s+=l('M354 859Q438 889 529 850M358 875Q440 903 532 869',W,10)
  stone='M128 721L222 542L484 484L572 511L667 490L849 602L884 833L712 862L356 790L164 797Z'
  s=rot(path(stone,W)+path(stone,T,N)+path('M129 721L367 687L622 720L849 602L884 833L712 862L356 790L164 797Z',G)+l('M223 545L368 687M490 488L562 567L531 595L622 720M702 549l60 36M766 711l46 -32',K,5),-11,530,711)+place(s,107,30,.97)
  s+=l('M452 861Q362 906 387 975M588 872Q704 879 663 948',W,8)
 if i==21:
  b=h(7)+h(7,'ombre',.35)
  s=place(hero(t,i),219,41,.96)
 if i==22:
  b=h(18)
  s=portrait(t,dict(cadre=(532,670,1.35),visage=dict(moustache='morse',cheveux='court',sourcils='epais'),habit=V,expression='joie'),2.1)
 if i==23:
  b=h(12)
  s=path('M345 569H738L689 1122Q540 1176 389 1122Z',W)+q('M366 750Q540 779 717 750L689 1122Q540 1176 389 1122Z',G)
  s+=e(542,572,196,29,W)+l('M551 595L512 725L591 775L518 863L587 965L557 1140M519 864L449 896L406 995M589 774L635 763L716 685',K,9)+marks(611,622,.86,37)
 if i==24:
  b=h(1)
  s=portrait(t,dict(cadre=(392,755,1.18),visage=dict(cheveux='long',cils=True),habit=V,expression='inquiet',regard=(10,1)),3.7)
 if i==25:
  b=h(17)
  s=box(507,412,60,650,G)+box(276,1040,543,72,K)
  a=box(163,513,752,32,K)
  for x in (259,819):
   a+=l(f'M{x-136} 853L{x} 529L{x+136} 853',K,7)+q(f'M{x-151} 851h302q-135 174 -302 0Z',G)
  a+=place(hat(),259,812,.52)+word('?',817,795,190,V)
  s+=rot(a,-9,540,545)+disk(540,522,41,V)
 if i==26:
  b=h(21)+h(21,'ondes',.47)
  s=place(hat(),520,949,1.3,17)+rot(word('C’est moi.',540,497,172,W),-8,540,497)
 if i==27:
  b=fill(G)+fill(D)
  for y in range(-1,13):
   for x in range(-1,7):b+=box(x*189+(y%2)*95,y*126,183,120,N,K,4,36)
  for j in range(13):
   a=j*2*pi/13
   b+=place(e(0,0,108,60,K,W,5)+disk(0,-17,50,G),540+552*cos(a),675+598*sin(a),1,j*360/13+90)
  s=place(hat(),666,1007,.62,-28)
  s+=q('M332 991Q241 866 316 593Q376 449 551 511Q692 580 688 844L595 962Z',V)
  for x,a in [(245,15),(730,-15)]:
   hand=path('M-34 0L-44 97Q-46 140 -22 162Q21 194 43 148L58 65Q52 51 35 73L27 14Q22 -2 9 4L-1 -8Q-15 -12 -20 5Z',W)
   hand+=l('M-20 8L-11 84M7 6L10 87M28 27L28 85',K,4)
   s+=place(hand,x,773,1,a)
  s+=e(487,685,223,150,G)+e(480,767,132,151,K)
  s+=l('M391 791Q433 880 538 864M446 813L499 843',W,5)
 if i==28:
  b=h(3)
  s=q('M176 588H900V1106H176Z',W)+path('M106 592L541 366L972 592Z',K)
  s+=box(410,771,251,338,K)+path('M417 778L588 817V1060L417 1107Z',V)
  for x in (235,740):
   for y in (669,896):s+=box(x,y,105,144,G)+l(f'M{x+52} {y}v144M{x} {y+65}h105')
  s+=word('ПОЛИЦИЯ',540,708,58)
 if i==29:
  b=h(22)+''.join(disk((j*193)%1080,(j*93+int(t*260))%998,3+j%5,W) for j in range(130))+path('M-30 938Q542 707 1120 814V1400H-30Z',W)
  for j in range(16):
   x=72*j-12;y=798-6*j
   b+=path(f'M{x} {y}l34 -43l34 42v180h-68Z',K,W,3)
  s=path('M569 948L636 474H809L889 936L839 945L768 525H680L615 950Z',K)+box(581,315,285,210,G)+box(609,346,229,97,K)+path('M534 320L722 191L911 320Z',K)
  s+=l('M650 345V445M789 345V445',W,6)+l('M643 615L842 821M820 604L621 822',K,16)
 if i==30:
  b=h(4)+h(4,'reflets',t)+h(4,'vol',t)
  for r in (105,184,268,377):b+=e(534,1050,r,r*.18,N,W,6)
  s=path('M538 695Q531 760 478 834C408 974 678 979 594 827Q554 763 538 695Z',W)+l('M490 862Q475 896 516 907',G,9)
 if i==31:
  b=h(30)
  s=path('M154 658Q325 500 469 329Q560 243 646 334Q736 494 932 664Q558 817 154 658Z',K)
  s+=l('M194 643Q498 748 889 647',G,12)+disk(552,550,59,V)+disk(552,550,31,W)
  for j in range(7):
   s+=rot(box(99+j*119,822+69*sin(j*pi/7),164,69,N,W,19,33)+box(99+j*119,822+69*sin(j*pi/7),164,69,N,K,9,33),-8+j*3,500,865)
 return b,s
nums=[5,6,9,10,11,17,18,*range(20,32)]
root=Path('out/crime-essais')
def draw(i):
 R.use_palette(V,G,shadow='#1e1919');R.use_finish('propre')
 b,s=scene(i,.5)
 p=Plan(2,dict(fond=Calque(b+R.toile(.42)+R.gaufrage(.44),False),sujet=Calque(s)))
 rendu(p,root/str(i),'fixe',.5)
def sheet():
 import numpy as np
 from PIL import ImageDraw,ImageFont
 im=Image.new('RGB',(2820,3020),'#faf4e9')
 d=ImageDraw.Draw(im)
 def label(x,y,t,z=28,c='#211d22'):
  d.text((x,y),t,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',z),fill=c)
 label(20,13,'04    /    CRIME ET CHÂTIMENT',46)
 label(2185,26,'ÉTUDES     •     DOSTOÏEVSKI',33,V)
 noise=np.random.default_rng(42).normal(0,8,(680,540,1))
 for j,i in enumerate(nums):
  x=20+(j%5)*560;y=90+(j//5)*730
  a=np.asarray(Image.open(next((root/str(i)).glob('*.jpg'))))
  im.paste(Image.fromarray((a+noise+np.maximum(0,noise-10)*4).clip(0,255).astype('uint8')),(x,y))
  label(x,y+685,f'{i:02}',31,V)
 label(2302,2540,'19 PLANS FIXES',39,V)
 label(2302,2614,'05 · 06 · 09 · 10 · 11',30)
 label(2302,2664,'17 · 18 · 20 — 31',30)
 im.save(root/'propositions.jpg',quality=95,subsampling=0)
 im.thumbnail((910,1000));im.save(root/'mini.jpg',quality=92)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(4) as pool:list(pool.map(draw,[int(j) for j in sys.argv[1:]] or nums))
 sheet()
