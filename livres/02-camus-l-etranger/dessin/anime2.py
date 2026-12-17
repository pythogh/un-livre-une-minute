import sys
from pathlib import Path
num=int(sys.argv.pop())
exec(open('fin.py').read().split("if '17' in sys.argv:")[0])
R.STK_R=11
R.use_finish('brouillon')
if num==5:b=C.lid_bg()
if num==6:
 code=Path('affiche.py').read_text().split("if '6' in sys.argv:")[1].split(" s+=path('M521")[0]
 exec('if True:'+code)
 cup=s
if num==7:
 exec('if True:'+ac.split("if '7' in sys.argv:")[1].split(' scene(7')[0].replace('+sun(164,154,107)',''))
 body=actor(442,1099,.78)
if num==8:
 R.STK_R=7
 seaCode=inspect.getsource(C.sea_bg)
 waves=seaCode[seaCode.index('    for k in range(14)'):seaCode.index('    # la bouée')]
 exec(seaCode.replace(waves,''),vars(C))
 b=C.sea_bg()
 sea=src2.split('b=C.sea_bg()')[1].split(' for x,y in [(412')[0]
 boat=eval(sea.splitlines()[1].split('+=')[1])
 exec('if True:\n'+'\n'.join(sea.splitlines()[2:]).replace('birds(576,92)+',''))
 swimcode=Path('ret3.py').read_text().split('def swim(x,y,z,f):')[1].split(" a+=path('M-77")[0]
 exec('def stroke(x,y,z,f,p):'+swimcode+' return place(a,x,y,z,1.8*cos(p))')
R.use_finish('propre')
bg=svg(R.doc(b+R.toile(.31)+R.gaufrage(.38),3,False,wob=3.5))
if num==6:bg.alpha_composite(svg(R.doc(cup,5,True,(13,19,10,.36),wob=0)))
grain=Image.open('grain.png')
noise=np.random.default_rng(42).normal(0,7,(1360,1080,1)).astype('float32')
noise+=np.maximum(0,noise-10)*5
n={5:20,6:19,7:11,8:15}[num]
for k in range(n):
 t=k/(n-1);a=pi*t
 base=Image.new('RGBA',(1080,1360),P);base.alpha_composite(bg)
 decor='';tf='';shadow=(13,19,10,.36)
 if num==5:
  s=C.screw(.86*t+.14*t*t);tf='rotate(-3 520 720)'
 if num==6:
  h=49*sin(2.4*a);m=27*sin(2.4*a-1)
  s=path(f'M521 1124Q{245+m} 1070 {327+m} 886Q{374+h} 850 {288+h} {820-13*sin(3*a)}Q{448+h} 868 {381+m} 928Q{332+m} 1025 521 1124Z',P,K,5)
  s+=disk(531,1117,8+4*sin(4*a),Y)
  for j in range(2):
   x=238+j*102;y=483-36*t-14*j
   decor+=line(f'M{x} {y} q{36*cos(3*a+j)} -30 4 -42 t{26*sin(3*a+j)} -45',W,8)
 if num==7:
  decor=rot(sun(164,154,107),18*t,164,154)
  s=body
 if num==8:
  shadow=(6,9,5,.24)
  decor=g(boat,f'translate({36*t} {4*sin(3*a)})')
  for j,(dx,dy,z,angle) in enumerate([(0,0,1,-9),(-96,65,.66,11),(77,97,.52,16)]):
   flap=cos((4.6+.38*j)*a+1.6*j)
   h=12+19*flap;w=42-6*flap
   decor+=place(line(f'M{-w} {-h} Q-13 {-h-3} 0 0 Q13 {-h-3} {w} {-h-3}',K,7),543+80*t+dx,104-22*t+dy+4*flap,z,angle)
  for row in range(14):
   sc=.5+row*.08
   for xx in range(-40+(row%2)*50,1080,int(150*sc)):
    phase=3*a+row*1.14-xx*.008
    wx=xx+10*sc*sin(phase);wy=370+row*54+4*sc*cos(phase)
    if 713<wx<827 and 433<wy<505 or min(abs(wx-55),abs(wx-175))<42 and wy<800:continue
    decor+=line(f'M{wx} {wy} q{26*sc} {-sc*(11+4*sin(phase))} {52*sc} 0',W if row%3 else K,2+sc*2)
  for j in range(6):
   decor+=line(f'M{800-14*j+13*sin(4*a+j)} {380+j*60+4*cos(3*a+j)} l{97+j*23+14*cos(4*a+j)} -4',Y,5)
  s=''
  for f,(x,y,z) in enumerate([(391,642,1),(664,922,1.19)]):
   p=3*a+f*1.9
   x+=(t-.5)*(125-18*f)+5*sin(p);y+=14*cos(p)
   s+=stroke(x,y,z,f,p)
   for j in range(4):
    decor+=place(line('M-250 7Q-148 -9 -78 5T61 4T205 2',W,6-j*.7),x-j*29-22*sin(p+j),y+31+j*19+5*sin(p+j),z*(1-.09*j))
 if decor:base.alpha_composite(svg(R.doc(decor,3,False,wob=0)))
 base.alpha_composite(svg(R.doc(s,5,True,shadow,wob=0,tf=tf)))
 base.alpha_composite(grain)
 arr=np.asarray(base.convert('RGB'),dtype='float32')+noise
 Image.fromarray(arr.clip(0,255).astype('uint8')).save(f'motion/{num}-{k:02}.jpg',quality=94,subsampling=0)
