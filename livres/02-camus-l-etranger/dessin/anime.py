from pathlib import Path
import inspect
import sys
i=int(sys.argv.pop())
pil=Path('pilote.py').read_text()
ac=Path('accord.py').read_text()
exec(pil.split("if '1'")[0])
exec(ac[ac.index('def actor'):ac.index('def scene')])
exec(Path('fin.py').read_text().split('def hair')[1].split('ac=')[0].join(['def hair','']))
def place(s,x,y,z):return g(s,f'translate({x} {y}) scale({z})')
R.STK_R=11
R.use_finish('brouillon')
if i==9:
 exec(pil.split("if '9' in sys.argv:")[1].split(' pair(9')[0].replace('1400H121','1220Q520 1250 159 1220').replace('912 1390H124','873 1220Q520 1250 150 1220').replace('887 1386H130','872 1218Q520 1248 151 1218').join(['if True:','']))
 pair('motion/09',b,s,'translate(139 170) scale(.77)')
 quit()
if i==1:b=C.desk()
if i==2:b=C.wall_bg()+path('M443 1284L597 1286L262 1380H-30Z',B,N)+path('M443 1284L597 1286L262 1380H-30Z','url(#hatch2)',N)
if i==3:b=C.sun_bg()
if i==4:
 exec("if True:"+pil.split("if '4' in sys.argv:")[1].split(' R.use_finish(\'propre\')')[0].replace('b+=path(f\'M{x-13}',"b+='';sh+=path(f'M{x-13}").replace('b=C.asylum_bg()',"b=C.asylum_bg();sh=''"))
R.use_finish('propre')
bg=svg(R.doc(b+R.toile(.31)+R.gaufrage(.38),3,False,wob=3.5))
grain=Image.open('grain.png')
noise=np.random.default_rng(42).normal(0,7,(1360,1080,1)).astype('float32')
noise+=np.maximum(0,noise-10)*5
n=[0,17,19,27,26][i]
for k in range(n):
 t=k/(n-1);a=math.pi*t
 base=Image.new('RGBA',(1080,1360),P);base.alpha_composite(bg)
 tf=''
 if i==1:
  s=C.telegram(sum(k>=m for m in [2,6,10]))
  tf=f'rotate({-8+4*t+1.6*math.sin(a)} 230 1050)'
 if i==2:
  s=actor(520,1290,1)+hair(520,547,56)
  tf=f'translate(520 1290) rotate({1.45*math.sin(a)-.75*t}) scale(1 {1-.023*t+.008*math.sin(2*a)}) translate(-520 -1290)'
 if i==3:
  s=C.sun(.915+.046*math.sin(4*a-.6),-10+36*t)
  gl=''
  for j in range(8):
   x=540+37*math.sin(5*j+5*a);y=1096+35*j+7*math.sin(3*a+j)
   gl+=path(f'M{x-170+j*13} {y}l{310-22*j} -3l-43 11h{-211+j*22}Z',Y,N)
  base.alpha_composite(svg(R.doc(gl,3,False,wob=0)))
 if i==4:
  step=10*t
  s=C.cortege(step)
  base.alpha_composite(svg(R.doc(g(sh,f'translate({-20+4.9*step} {14-3.5*step})'),3,False,wob=0)))
 base.alpha_composite(svg(R.doc(s,5,True,(13,19,10,.36),wob=0,tf=tf)))
 base.alpha_composite(grain)
 arr=np.asarray(base.convert('RGB'),dtype='float32')+noise
 Image.fromarray(arr.clip(0,255).astype('uint8')).save(f'motion/{i}-{k:02}.jpg',quality=94,subsampling=0)
