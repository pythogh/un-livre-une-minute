from lot import *
import duo2
def feu(x,y,z,a=0):
 d='M0 0C-193 -111 17 -255 -80 -422Q22 -362 34 -191Q107 -227 86 -308Q187 -121 0 0Z'
 return place(q(d,V)+path('M0 -7Q-44 -99 6 -217Q-1 -124 46 -94Q71 -153 64 -159Q87 -64 0 -7Z',W,K,4),x,y,z,a)
def flamme(p,x,y,h,w,k=0):
 p.raw(f'<g transform="translate({x} {y}) rotate({(k%4-1)*5}) scale({w/85} {h/414})">'+feu(0,0,1)+'</g>')
def recipe(i):
 R.use_finish('propre');rng=random.Random(44)
 if i in (25,26):
  p=duo2.recipe(24).calques
  b=p['fond'].dessin
  if i==25:return Plan(1.7,dict(fond=p['fond']))
  b+= '<g opacity=".28">'+p['sujet'].dessin+'</g>'
  for j in range(5):
   y=525+j*91
   b+=f'<g opacity="{.31+j*.05}">'+path(f'M194 {y}c262 {164-j*53} 382 {-212+j*69} 701 -66v90C522 {y-34} 554 {y+254} 194 {y+115}Z',T if j%2 else G,N)+'</g>'
  b=m.groupe(b,zoom=1.36,pivot=(532,589))
  return Plan(2.4,dict(fond=Calque(b,False,graine=3)))
 if i==27:
  b=fill(K)+disk(565,659,444,V)+e(574,652,444,444,N,G,5)
  b+=q('M-25 1129Q570 1065 1100 916V1410H-25Z',G)
  for x,h in [(42,724),(126,543),(1014,795),(926,473)]:
   b+=path(f'M{x} 1070q-137 -186 0 -{h}q126 {h-194} 0 {h}',K,N)+l(f'M{x} 805v350',K,13)
  for j in range(65):
   b+=place(path('M0 0l6 -28l7 17Z',W,N),rng.randrange(110,980),rng.randrange(32,623),rng.uniform(.4,1.3),26)
  maison=variante('house_fire',flame=flamme)(.94,2)
  if i==27:
   b+=path('M491 1095L570 1095L953 1400H366Z',W,K,6)
   s=maison
 if i==28:
  b=variante('facade_bg',flame=flamme)(1,1)
  s=H['servants'](1)
  for x,z in [(25,1.32),(229,.87),(489,1.54),(743,1.13),(990,1.56)]:b+=feu(x,1404,z,6)
 if i==29:
  b=fill(K)
  for j in range(29):
   y=rng.randrange(248,449)
   b+=rot(path(f'M525 {y}L{rng.randrange(403,522)} -350L560 -355Z',G if j%5==0 else A if j%2 else V,N),j*360/29,540,680)
  s=H['onomatopee']('AAAH !',77,764,199,V,1,rot=-8,shake=7,grow=.08).replace('Liberation Sans, sans-serif','Arial')
 if i in (31,32):
  b=fill(V)
  for j in range(15):b+=l(f'M-20 {126*j}l1140 -210',K,4)
  b+=q('M-10 10L668 -50L0 965Z',G)
  page=box(125,244,760,942,K)+box(108,210,760,947,G)+box(131,220,707,910,W,K,8)
  for j in range(13):page+=l(f'M178 {366+j*57}h601',V,1.7)
  for x,y,txt,z in [(194,357,'10 septembre.',66),(192,527,'il va donc falloir',68),(185,643,'que je me tue,',71),(198,762,'moi !',96)]:
   page+=f'<text x="{x}" y="{y}" font-family="Georgia" font-style="italic" font-size="{z}" fill="{K}">{txt}</text>'
  if i==31:
   b+=rot(page,-7)
   s=place(q('M0 0L42 -113Q20 -366 294 -553L388 -609Q415 -484 352 -341L278 -306L334 -302Q243 -122 69 -89Z',G)+path('M40 -107Q104 -302 380 -593Q118 -224 74 -99Z',V,N)+l('M0 0Q126 -315 355 -559',K,9)+path('M0 0L24 -82L54 -64Z',K,N),464,765,.79,47)
   s+=disk(457,777,11,K)
  else:
   page+=path('M422 739Q477 691 502 762L513 976Q500 1030 496 969L465 805Q402 807 422 739Z',K,N)
   for j in range(24):page+=disk(rng.randrange(373,602),rng.randrange(732,913),rng.randrange(2,13),K)
   b+=place(rot(page,-12),-48,194,.86)+e(836,1143,199,32,K,N)
   s=place(H['carafe'](0),354,292,.89)+q('M773 548H881L877 593H780Z',G)
 return Plan(P[i-1][0],dict(fond=Calque(b+R.toile(.34)+R.gaufrage(.39),False,graine=3),sujet=Calque(s)))
