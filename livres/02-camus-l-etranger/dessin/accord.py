from pathlib import Path
import inspect
exec(Path('pilote.py').read_text().split("if '1'")[0].replace("save(f'{i}.jpg'","save(f'accord/{i}.jpg'"))
def actor(x,y,z):
 d='M-56 -731Q-54 -790 3 -792Q56 -791 57 -738Q57 -691 29 -675L31 -659L103 -619L134 -354Q135 -326 111 -325L92 -334L76 -30L84 -6Q75 5 26 0L5 -296L-1 -296L-24 -2L-81 0L-76 -28L-88 -336Q-121 -314 -132 -350L-107 -616L-32 -659L-30 -676Q-59 -697 -56 -731Z'
 return g(g(path(d,B,N),'translate(-12 5)')+path(d,K,N),f'translate({x} {y}) scale({z})')
def scene(i,b,s,tf=''):
 R.use_finish('propre');pair(i,b,s,tf)
def sun(x,y,r):
 s=e(x,y,r,r,W,K,6)
 for i in range(18):
  s+=rot(path(f'M{x} {y-r-18}l-5 {-r*(.51 if i%2 else .3)}h10Z',K,N),20*i+6,x,y)
 return s
if '2' in sys.argv:
 R.use_finish('brouillon')
 b=C.wall_bg()
 b+=path('M443 1284L597 1286L262 1380H-30Z',B,N)+path('M443 1284L597 1286L262 1380H-30Z','url(#hatch2)',N)
 scene(2,b,actor(520,1290,1))
if '7' in sys.argv:
 R.use_finish('brouillon')
 src=inspect.getsource(C.cemetery_bg)
 src=src[:src.index('    # soleil blanc')]+src[src.index('    # vagues'):]
 src=src.replace('360, 560, 300','299, 524, 276').replace('980, 540, 330','972, 504, 310')
 src=src.replace('340, 980','258, 980')
 exec(src,vars(C))
 b=C.cemetery_bg()+sun(164,154,107)
 for x,y,z in [(120,720,1),(240,690,.8),(880,700,1),(980,760,1.2),(640,670,.7)]:
  b+=g(path('M-8 0L57 95H76L9 0Z M25 67L77 61L72 52L21 58Z',B,N),f'translate({x} {y}) scale({z})')
 b+=path('M390 1092L480 1088L620 1125L566 1130Z',B,N)
 b+=path('M390 1092L480 1088L620 1125L566 1130Z','url(#hatch2)',N)
 b+=path('M258 980L228 987L220 958Q242 942 276 944L286 972L258 980',N,K,7)
 scene(7,b,actor(442,1099,.78))
if '3' in sys.argv:
 R.use_finish('brouillon');b=C.sun_bg()
 for j in range(8):
  x=540+37*math.sin(5*j);y=1096+35*j
  b+=path(f'M{x-170+j*13} {y}l{310-22*j} -3l-43 11h{-211+j*22}Z',Y,N)
 scene(3,b,C.sun(.954,6))
if '5' in sys.argv:
 R.use_finish('brouillon');b=C.lid_bg()
 s=C.screw(.48)
 scene(5,b,s,'rotate(-3 520 720)')
