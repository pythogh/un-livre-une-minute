from pathlib import Path
src=Path('ret3.py').read_text().replace('ret3/{i}','lot3/{i}')
source17=src
exec(src.split("if '8'")[0])
src=source17
if '17' in sys.argv:
 exec(src[src.index("if '17'"):src.index(" head=")]+"""
 head='M1180 1440H486Q476 1190 608 1020L729 919L714 788Q656 789 644 760L629 696Q601 688 600 677L621 624L608 567L617 526Q584 511 607 470Q594 444 642 424Q632 383 698 380Q725 336 767 354Q816 309 873 352Q937 336 957 391Q1021 389 1027 458Q1078 500 1047 563Q1068 605 1032 649Q1025 697 992 717L965 755L985 897L1160 983Z'
 s=path(head,K,N)
 """+src[src.index("s+=path('M676 887"):])
if '8' in sys.argv:
 exec(src[src.index("if '8'"):src.index(' for x,y,z in [(391')])
 def small(s):return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s,width=405,height=510))).convert('RGBA')
 bg=small(R.doc(b+R.toile(.31)+R.gaufrage(.38),3,False,wob=3.5))
 R.use_finish('propre');R.STK_R=7
 frames=[]
 for k in range(24):
  water='';people=''
  for j,(x,y,z) in enumerate([(391,642,1),(664,922,1.19)]):
   t=k/24;ph=4*pi*t+j*2.7
   x+=130*(t-.5)-8*sin(ph); y-=40*t
   h=(1-cos(ph))/2
   body=swim(0,0,1,j)
   start=body.index('<path d="M-77 -4')
   body=place(body[:start],0,46*h,1,7*h)+g(body[start:],f'translate(-63 16) scale({.83+.28*h} 1) translate(63 -16)')
   people+=f'<clipPath id="w{j}"><rect x="-300" y="-180" width="600" height="208"/></clipPath>'+place(f'<g clip-path="url(#w{j})">'+body+'</g>',x,y,z)
   for a in range(4):
    water+=place(line('M-250 7Q-148 -9 -78 5T61 4T205 2',W,6-a*.7),x-a*29-27*h,y+27+a*18+6*sin(ph+a),z*(1-.09*a))
   for a in range(3):water+=place(path('M0 0Q-12 -26 0 -30Q13 -26 0 0Z',W,K,3),x+118+27*a,y+14-62*h-10*sin(a),.9*h+.05,20+a*18)
  im=bg.copy()
  im.alpha_composite(small(R.doc(people,5,True,(6,9,5,.24),wob=0)))
  im.alpha_composite(small(R.doc(water,7,False,wob=0)))
  frames.append(im.convert('RGB'))
 frames[0].save('../../outputs/Camus-08-essai.gif',save_all=True,append_images=frames[1:],duration=100,loop=0)
def letters(t,x,y,size,c=K):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-weight="900" font-size="{size}" fill="{c}">{t}</text>'
def star(x,y,z,a=0,c=W):
 return place(path('M0 -335L21 -40L107 -97L47 -13L261 0L42 18L91 87L17 45L0 331L-23 42L-94 95L-42 12L-249 0L-39 -18L-101 -93L-16 -40Z',c,K,4),x,y,z,a)
def rays(x,y,d,c):
 a=''
 for j in range(46):
  r=d+rng.randrange(-64,67)
  a+=rot(path(f'M{x} {y-r}l-24 -944h48Z',c,N),j*360/46,x,y)
 return a
if '18' in sys.argv:
 b=fill(Y)+fill(J)+rays(530,640,405,K)
 b+=disk(530,640,438,Y)+disk(530,640,419,J)+disk(530,640,345,W)
 s=path('M-80 725Q468 340 1170 603Q533 565 -80 725Z',K,N)+path('M-60 816Q500 635 1150 675Q462 808 -60 816Z',K,N)
 for j in range(12):
  x=27+j*92;y=652-109*sin(j/11*pi)-j*6
  s+=line(f'M{x} {y}l{(j-6)*11} {-72-44*sin(j)}',K,12)
 s+=star(606,639,1.3,9)
 framed(18,b,s)
if '19' in sys.argv:
 b=fill(B)+fill(H)+path('M-50 30L1130 944V1390H-20Z',K,N)+rays(678,571,384,Y)
 s=path('M-100 1038L1170 209Q795 705 286 1126L-100 1243Z',P,K,10)
 s+=path('M-100 1180L1100 280Q747 736 286 1125L-100 1241Z',T,N)+line('M104 1081L850 465',K,5)
 s+=star(672,543,1.47,12)+star(333,884,.32,12,Y)
 framed(19,b,s)
if '20' in sys.argv:
 b=fill(K)+fill(T)+rays(555,659,276,Y)
 s=C.onomatopee('PAN !',205,773,240,Y,1,rot=-9,shake=0)
 framed(20,b,s)
if '21' in sys.argv:
 b=fill(P)+fill(J)+box(-20,514,1120,352,B,N)+box(-20,519,1120,338,H,N)
 for i in range(7):b+=line(f'M0 {550+i*46}h1100',W,3)
 b+=path('M-20 932Q644 711 1100 832V1420H-20Z',K,N)
 b+=path('M-60 1219Q250 923 887 956L914 999Q148 1020 15 1341Z',B,N)
 s=''
 for j,(x,y) in enumerate([(154,762),(397,637),(659,499),(916,336)]):
  s+=star(x,y,.49+j*.037,-13,W)
 framed(21,b,s)
if '22' in sys.argv:
 R.use_finish('brouillon');b=C.court_bg('wide')+C.fans(1,((300,230,150),(780,200,130)))
 framed(22,b,C.jurors(1))
if '26' in sys.argv:
 R.use_finish('brouillon');b=C.cell_bg(False)
 framed(26,b,C.chaplain_scene(1))
if '23' in sys.argv:
 R.use_finish('brouillon');b=C.evidence_bg()
 framed(23,b,C.evidence(4))
if '25' in sys.argv:
 b=fill(K)+fill(T)
 b+=path('M-80 1040L1150 236L1160 424L-80 1214Z',B,N)
 for j in range(8):
  b+=rot(box(24+162*j,-290,86,1990,K,N),-11,540,680)
 b+=line('M-10 1127L1100 408',P,4)
 s=rot(box(99,474,882,402,Y,K,10)+box(119,493,844,364,N,K,7)+box(136,512,811,328,N,K,3)+letters('CONDAMNÉ',536,643,121)+letters('À MORT',540,795,148),-9,540,680)
 framed(25,b,s)
