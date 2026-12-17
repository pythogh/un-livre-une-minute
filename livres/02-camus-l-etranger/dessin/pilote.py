import cam as C,proc as Q,riso as R,io,resvg_py,math,sys
from PIL import Image,ImageDraw,ImageFont
import numpy as np
Y,B,K,P,W=C.Y,C.B,C.INK,C.PAPER,C.WHITE
N='none'
def style(f,c,w):return f' fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def path(d,f=N,c=K,w=6):return f'<path d="{d}"'+style(f,c,w)
def box(x,y,a,b,f,c=K,w=5,r=0):return f'<rect x="{x}" y="{y}" width="{a}" height="{b}" rx="{r}"'+style(f,c,w)
def e(x,y,a,b,f,c=K,w=5):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}"'+style(f,c,w)
def g(s,t='',op=1):return f'<g opacity="{op}" transform="{t}">'+s+'</g>'
def rot(s,a,x=540,y=700):return g(s,f'rotate({a} {x} {y})')

def svg(s):
 s=s.replace('Liberation Mono, monospace','Courier New').replace('Liberation Sans Narrow, sans-serif','Arial').replace('Liberation Sans, sans-serif','Arial')
 return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s,font_dirs=['/System/Library/Fonts/Supplemental']))).convert('RGBA')
def finish(i,layers):
 b=Image.new('RGBA',(1080,1360),P)
 for l in layers:b.alpha_composite(svg(l))
 b.alpha_composite(Image.open('grain.png'))
 a=np.asarray(b.convert('RGB')).astype('float32')
 rnd=np.random.default_rng(42)
 n=rnd.normal(0,7,(1360,1080,1))
 a+=n+np.maximum(0,n-10)*5
 Image.fromarray(a.clip(0,255).astype('uint8')).save(f'{i}.jpg',quality=96,subsampling=0)
 print(i,flush=True)
def pair(i,b,s,tf=''):
 R.STK_R=11
 finish(i,[R.doc(b+R.toile(.31)+R.gaufrage(.38),3,False,wob=3.5),R.doc(s,5,True,(13,19,10,.36),wob=0,tf=tf)])
if '1' in sys.argv:
 R.use_finish('brouillon');b=C.desk();R.use_finish('propre')
 pair(1,b,C.telegram(3),'rotate(-5 540 680)')
if '4' in sys.argv:
 R.use_finish('brouillon');b=C.asylum_bg()
 for x,y in [(550,852),(514,886),(474,924),(435,976),(374,1106)]:
  b+=path(f'M{x-13} {y}h26l65 37Z',B,N)
 b+=e(180,150,129,129,Y,K,6)+e(180,150,122,122,'url(#dots1)',N)
 for j in range(32):b+=rot(path('M180 11l-5 -59h10Z',K,N),j*11.25,180,150)
 for x,y,h in [(120,980,420),(230,900,330),(900,940,380),(990,880,300)]:
  b+=path(f'M{x-26} {y}h52l{h*.44} {h*.28}Z',B,N)+path(f'M{x-9} {y-25}l5 -{h*.54}',N,B,5)
 R.use_finish('propre');pair(4,b,C.cortege(4))
if '24' in sys.argv:
 R.use_finish('propre');R.STK_R=11
 pr=Q.procureur();R.use_finish('brouillon')
 finish(24,[Q.decor(),Q.ventilos(1,6),Q.jures(1),Q.poussiere(1),pr,R._dossier])
if '9' in sys.argv:
 R.use_finish('brouillon');b=C.bathing_bg()
 b+=e(842,192,132,132,W,N)+path('M40 378L184 374L151 395H67Z',K)+path('M120 374V228L51 363H116ZM129 273V364H176Z',W,K,4)
 R.use_finish('propre')
 p=R.Pen(52)
 R.visage(p,0,0,forme='ovale',yeux='fermes',nez='trait',cheveux='long',bouche='aucune',sourcils='arques',cils=True)
 face=p.svg()+path('M-65 99Q-2 117 64 92Q4 211 -65 99Z',K,K,4)+path('M-53 103Q0 117 54 98L45 113Q-1 135 -44 117Z',W,N)
 face+=path('M-18 -209Q-135 -161 -109 -58M-25 -211Q60 -102 106 -130',N,K,9)+e(91,67,4,4,K,N)
 for side in (-1,1):
  face+=g(path('M-87 -164Q-156 -96 -148 39M-76 -184Q-181 -135 -163 74',N,B,4),f'scale({side} 1)')
  for j in range(3):face+=rot(path('M183 -7q42 -22 52 -7q-6 15 -52 7Z',W,K,3),j*27-28+(180 if side<0 else 0),0,0)
 s=path('M290 858Q318 804 422 797L434 645H583L598 792Q791 814 826 988L910 1400H121L186 999Q192 906 290 858Z',P,K,10)
 s+=path('M327 841Q482 953 670 832M417 938L505 973L584 936',N,K,6)
 s+=path('M320 833L364 815L426 1044Q511 1075 612 1040L656 802L701 822L673 1030L836 1049L912 1390H124L175 1055L375 1033Z',K,K,6)
 s+=path('M182 1137Q504 1105 854 1138L887 1386H130Z','url(#dots2)',N)
 s+=g(face,'translate(490 534) rotate(-13) scale(1.33)')
 pair(9,b,s)
