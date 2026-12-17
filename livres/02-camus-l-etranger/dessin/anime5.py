exec(open('anime4.py').read().split('if num==15:')[0])
exec(src3[src3.index('def letters'):src3.index("if '18'")])
from PIL import ImageChops
from render import check_edges
n=[23,11,11,8,24,20,37,31,11,21,26,24,10][num-17]
def padded(s):
 return svg(R.with_bleed(R.doc(s,5,True,(13,19,10,.36),wob=0),50))
R.use_finish('propre')
def compose(im,src,x=0,y=0):
 im.alpha_composite(src,(round(x),round(y)))
def bodybg(b):return svg(R.doc(b+R.toile(.31)+R.gaufrage(.38),3,False,wob=3.5))
if num in (22,24):
 code=inspect.getsource(Q.procureur).replace('def procureur():','def procureur(v,look,op,blink):').replace('2.55, 6.45','2.55-.08*v, 6.45+.53*v').replace('1.7, 6.0','1.7, 6.0+.21*v').replace('regard=(-12, 0)','regard=(look, 0)').replace('yeux="amande"','yeux="fermes" if blink else "amande"').replace('33, 138','33, 138+op').replace('0, 136','0, 136+op')
 exec(code,vars(Q))
 if num==22:
  exec("s=path('M208"+Path('refine.py').read_text().split("s=path('M208")[1].split('finish(22')[0])
  back=layer(s+hair(539,1091,112))
 else:
  Q.procureur(0,-12,0,False)
  dossier=svg(R._dossier)
  R.use_finish('brouillon')
 bg=svg(Q.decor())
 jury=svg(Q.jures(2))
 R.use_finish('propre')
 def frame(k,t,a):
  R.use_finish('brouillon' if num==24 else 'propre')
  compose(base,svg(Q.ventilos(k,34)))
  compose(base,jury)
  compose(base,svg(Q.poussiere(k*.3)))
  if num==22:compose(base,back,5*sin(a),7*(1-cos(a)))
  else:
   R.use_finish('propre')
   v=.65*sin(2*a)-.28*cos(4*a)
   op=[-10,1,16,6,-8,12,4,-10,11,15,0,-12,3,7,-9,10,19,1,-7,4,0,-10,6,14,-4,9,-7,11,15,-3,-11][k]
   compose(base,svg(Q.procureur(v,-10+7*sin(2*a),op,k==12)))
   compose(base,dossier)
elif num==23:
 b=C.evidence_bg()
 R.use_finish('propre')
 bg=bodybg(b)
 pieces=[]
 prev=''
 for j in range(1,5):
  full=C.evidence(j)
  assert full.startswith(prev)
  pieces.append(layer(full[len(prev):]))
  prev=full
 def frame(k,t,a):
  for j,start in enumerate([0,1.4,2.3,3.1]):
   dt=k*4.53/37-start
   if dt<0:break
   r=max(0,1-dt/.57)**3
   compose(base,pieces[j],r*[-220,167,-120,160][j],-200*r)
elif num>=26:exec(open('last7.py').read())
elif num==25:exec(open('beach5.py').read())
else:exec(open('beach6.py').read())
exec(open('anime3.py').read().split('grain=Image')[1].split('n={7:')[0].join(['grain=Image','']))
for k in range(n):
 t=k/(n-1);a=pi*t
 base=Image.new('RGBA',(1080,1360),P);base.alpha_composite(bg)
 frame(k,t,a)
 if num==23:
  margin=round(31*(1-t))
  base=base.crop((margin,margin,1080-margin,1360-round(margin*1.52))).resize((1080,1360),Image.Resampling.LANCZOS)
 base.alpha_composite(grain)
 arr=np.asarray(base.convert('RGB'),dtype='float32')+noise
 Image.fromarray(arr.clip(0,255).astype('uint8')).save(f'motion/{num}-{k:02}.jpg',quality=94,subsampling=0)
