def centered(obj,x,y,z,angle=0):
 return place(g(obj,f'translate({-x} {-y})'),x,y,z,angle)
if num==17:
 def framed(n,b,s):globals().update(b=b,s=s)
 src=src.replace('for i in range(6):','for i in range(0):')
 sys.argv.append('17')
 exec(Path('fin.py').read_text().split("if '28'")[0].split('def actor(x,y,z):return base(x,y,z)+hair(x,y-z*743,56*z)')[1])
 # Rebuild with moving sea instead of baked strokes.
 src=Path('ret3.py').read_text().replace('for i in range(6):','for i in range(0):')
 exec(code)
 R.use_finish('propre')
 bg=bodybg(b)
 front=padded(s)
 def frame(k,t,a):
  waves=''
  for i in range(5):
   for j in range(5):
    x=j*133-85+59*(i%2);y=462+i*36
    ph=3.7*a+i-x/120
    waves+=line(f'M{x+13*sin(ph)} {y+5*cos(ph)}q30 {-12+6*sin(ph)} 69 -2',P,4)
   waves+=line(f'M{180+i*9+17*sin(4*a+i)} {454+37*i}l{155-16*i} -3',Y,7)
  compose(base,layer(waves,False))
  offset=(round(-14*(1-cos(a)))-50,round(6*sin(2*a))-50)
  check_edges(front,[("right",960,1360),("bottom",190,1080)],offset=offset,label=f"c17 image {k}")
  compose(base,front,*offset)
else:
 code=src3.split(f"if '{num}' in sys.argv:")[1].split(f' framed({num}')[0]
 if num==18:code=code.split(' s+=star')[0]
 if num==19:code=code.split(' s+=star')[0]
 if num==21:code=code.split(" s=''")[0]
 exec('if True:'+code)
 R.use_finish('propre')
 bg=bodybg(b)
 if num==18:
  def frame(k,t,a):
   flare=star(580+46*t,639,.29+1.12*sin(.74*a)**2,2+14*t)
   compose(base,layer(centered(s,540,640,1+.046*t)+flare))
 if num==19:
  def frame(k,t,a):
   x=347+504*t;y=814-412*t
   compose(base,layer(s+star(x,y,.23+1.21*sin(a)**2,5+16*t)+star(x-205,y+190,.29*sin(a)+.045,12,Y)))
 if num==20:
  def frame(k,t,a):
   z=[.55,1.12,.93,1.035,1.015,1,.985,.975][k]
   compose(base,layer(centered(s,540,680,z,[4,-4,2,-1,0,0,0,0][k])),[0,7,-6,3,-2,0,0,0][k],0)
 if num==21:
  def frame(k,t,a):
   flashes=''
   for j,(x,y) in enumerate([(154,762),(397,637),(659,499),(916,336)]):
    d=k-[1,7,13,19][j]
    if d>=0:
     z=[.73,1.24,1.05,.94][d] if d<4 else .94+.04*sin(d*.6)
     flashes+=star(x,y,(.49+j*.037)*z,-13+max(0,4-d)*2,W)
   if flashes:compose(base,layer(flashes))
 if num==25:
  def frame(k,t,a):
   z=[.69,.89,1.08,1.03,1.01,1,.995,.99,.985,.98,.975][k]
   compose(base,layer(centered(s,540,680,z,5*(1-t)**6)),0,[-84,-25,7,-3,1,0,0,0,0,0,0][k])
