import sys
from pathlib import Path
num=int(sys.argv.pop())
exec(open('fin.py').read().split("if '17' in sys.argv:")[0])
R.STK_R=11
R.use_finish('brouillon')
if num==7:
 code7=ac.split("if '7' in sys.argv:")[1].split(' scene(7')[0].replace('+sun(164,154,107)','')
 code7=code7.replace('exec(src,vars(C))',"""src=src[:src.index('    # vagues')]+src[src.index('    # mur bas'):]
 exec(src,vars(C))""").replace("b+=g(path('M-8","shadows.append((x,y,z));dummy=g(path('M-8")
 shadows=[]
 exec('if True:'+code7)
 body=actor(442,1099,.78)
if num==12:
 b=C.window_front_bg()
 exec(inspect.getsource(C.shrug).replace('if L > 0.6:', 'if .52 < L < .92 and rise:'),vars(C))
if num in (9,10,11):exec(Path('portraits.py').read_text())
R.use_finish('propre')
bg=svg(R.doc(b+R.toile(.31)+R.gaufrage(.38),3,False,wob=3.5))
grain=Image.open('grain.png')
noise=np.random.default_rng(42).normal(0,7,(1360,1080,1)).astype('float32')
noise+=np.maximum(0,noise-10)*5
n={7:11,9:10,10:12,11:12,12:32}[num]
for k in (range(int(sys.argv[1]),n,3) if len(sys.argv)>1 else range(n)):
 t=k/(n-1);a=pi*t
 base=Image.new('RGBA',(1080,1360),P);base.alpha_composite(bg)
 decor='';tf=''
 if num==7:
  s=body
  for x,y,z in shadows:
   decor+=g(path('M-8 0L57 95H76L9 0Z M25 67L77 61L72 52L21 58Z',B,N),f'translate({x} {y}) rotate({-4+9*t}) scale({z})')
  for j in range(3):
   pts=' '.join(f'{x},{300+j*80+10*sin(x/60-4*a+j)}' for x in range(-10,1110,12))
   decor+=f'<polyline points="{pts}" fill="none" stroke="{K}" stroke-width="3" stroke-dasharray="34 22" stroke-dashoffset="{-45*t}"/>'
  decor+=rot(sun(164,154,107),18*t,164,154)
 if num==12:
  C.rise=t<.44
  lift=.07+.93*(1-cos(pi*min(1,t/.44)))/2-.89*(1-cos(pi*max(0,(t-.49)/.51)))/2
  s=C.shrug(lift)+hair(540,464-30*lift,71)
 if num in (9,10,11):s,decor,tf=frame(k,t,a)
 if decor:base.alpha_composite(svg(R.doc(decor,3,False,wob=0)))
 base.alpha_composite(svg(R.doc(s,5,True,(13,19,10,.36),wob=0,tf=tf)))
 base.alpha_composite(grain)
 arr=np.asarray(base.convert('RGB'),dtype='float32')+noise
 Image.fromarray(arr.clip(0,255).astype('uint8')).save(f'motion/{num}-{k:02}.jpg',quality=94,subsampling=0)
