def centered(obj,x,y,z,angle=0):
 return place(g(obj,f'translate({-x} {-y})'),x,y,z,angle)
def burst(x,y,r,amp,angle,c,count=46):
 d=''
 for j in range(count):
  h=r+amp*sin(j*2.7+angle*.32)+33*cos(j*5.7-angle*.4)
  w=11+6*(j%3)
  d+=rot(path(f'M{x} {y-h}l{-w} -1120h{2*w}Z',c,N),angle+j*360/count,x,y)
 return d
if num in (19,20):
 code=src3.split(f"if '{num}' in sys.argv:")[1].split(f' framed({num}')[0].split(' s+=star')[0]
 exec('if True:'+code.replace('+rays(678,571,384,Y)','').replace('+rays(555,659,276,Y)',''))
 R.use_finish('propre')
 bg=bodybg(b)
 if num==19:
  blade=layer(s)
  def frame(k,t,a):
   x=347+504*t;y=814-412*t
   compose(base,layer(burst(678,571,441-158*sin(a),75,-8+17*t,Y),False))
   compose(base,blade)
   compose(base,layer(star(x,y,.23+1.21*sin(a)**2,5+16*t)+star(x-205,y+190,.29*sin(a)+.045,12,Y)))
 else:
  def frame(k,t,a):
   z=[.55,1.12,.93,1.035,1.015,1,.985,.975][k]
   compose(base,layer(burst(555,659,[489,138,238,200,248,283,310,342][k],66,[-11,1,-3,1,2,3,4,5][k],Y),False))
   compose(base,layer(centered(s,540,680,z,[4,-4,2,-1,0,0,0,0][k])),[0,7,-6,3,-2,0,0,0][k],0)
if num==17:
 source=Path('beach5.py').read_text().split('if num==17:')[1].split('\nelse:')[0]
 source=source.replace(' bg=bodybg(b)',""" shade='M-20 766L76 786L140 843L114 874L273 952L151 961L254 1004L480 1064L-20 1290Z'
 b+=path(shade,B,N)+path(shade,H,N)
 for x,y,z in [(61,1231,42),(118,1274,30),(162,1192,25)]:
  b+=path(f'M{x-z} {y}l{z*2} -5l{z*2} 37l{-z*2} 4Z',K,N)+e(x,y,z,z*.46,K,N)
 b+=path('M306 898L341 934L406 954L425 982L484 1029L459 1048Z',H,N)
 bg=bodybg(b)
 s+=path('M674 913Q838 956 981 821L1003 890Q829 1002 658 971Z',H,N)
 s+=path('M651 973Q821 1008 1005 883L1044 894Q877 1046 724 1040L452 1120Z',B,N)
 s+=path('M651 973Q821 1008 1005 883L1044 894Q877 1046 724 1040L452 1120Z',H,N)
 s+=path('M633 531Q655 424 737 392L680 457L669 551L640 577Z',B,N)""")
 exec('if True:'+source)
if num==21:
 R.use_finish('propre')
 bg=bodybg(fill(Y)+fill(J))
 def frame(k,t,a):
  d=(k-1)%6
  kick=[24,-14,6,-3,0,0][d]
  h=428+134*t+kick
  waves=path(f'M-20 {h+28}L1100 {h-40}V1420H-20Z',B,N)+path(f'M-20 {h+28}L1100 {h-40}V1420H-20Z',H,N)
  waves+=line(f'M-20 {h+28}L1100 {h-40}',K,6)
  for j in range(10):
   y=h+47+j*41
   for i in range(-1,8):
    ph=4*a+i*.73+j*.86
    x=i*157+40*sin(ph)+j%2*72
    waves+=line(f'M{x} {y-x*.058+9*sin(ph)}q44 {-12-10*sin(ph)} 98 -5',W if j%3 else K,4+j*.22)
  for j in range(9):
   y=h+15+j*36
   waves+=line(f'M{444-j*18+35*sin(5*a+j)} {y}l{145+28*j+50*sin(4*a+j)} -10',Y,6)
  y=840+97*t+kick+28*sin(4*a)
  foam=f'M-30 {y+30} Q230 {y-86} 474 {y-31}T1120 {y-127}'
  waves+=path(foam+'V1420H-30Z',P,N)+path(foam+'V1420H-30Z',J,N)
  waves+=line(foam,W,26)+line(foam,K,4)
  for j in range(2):waves+=g(line(foam,W,7-j*3),f'translate(0 {-39-22*j-12*sin(a*5+j)})')
  y=1010+98*t+1.6*kick
  waves+=path(f'M-30 {y+41}Q330 {y-111} 755 {y-118}L1120 {y-201}V1420H-30Z',K,N)
  waves+=path(f'M-20 {y+180}Q345 {y-31} 911 {y-71}L976 {y-25}Q455 {y-4} -20 {y+310}Z',B,N)
  compose(base,layer(waves,False))
  flashes=''
  for j,(x,y) in enumerate([(154,762),(397,637),(659,499),(916,336)]):
   age=k-[1,7,13,19][j]
   if age>=0:
    z=[.73,1.24,1.05,.94][age] if age<4 else .94+.04*sin(age*.6)
    flashes+=star(x,y,(.49+j*.037)*z,-13+max(0,4-age)*2,W)
  if flashes:compose(base,layer(flashes))
if num==18:
 R.use_finish('propre')
 bg=bodybg(fill(Y)+fill(J)+path('M-20 1080L1100 803V1400H-20Z',B,N)+path('M-20 1080L1100 803V1400H-20Z',H,N))
 def frame(k,t,a):
  q=sin(.94*a)**2
  compose(base,layer(burst(538,662,501-165*q,71,-8+15*t,K,39),False))
  h=433-307*q
  almond=f'M78 686Q484 {661-h} 1008 650Q553 {690+h*.87} 78 686Z'
  scene=path(almond,P,N)+f'<defs><clipPath id="iris"><path d="{almond}"/></clipPath></defs><g clip-path="url(#iris)">'
  scene+=disk(531,639,217,B)+disk(531,639,213,H)+disk(531,639,166,K)
  for j in range(29):scene+=rot(line('M531 470V445',W,4),j*360/29,531,639)
  scene+=disk(524,657,86+q*58,Y)+disk(524,657,80+q*58,J)+disk(524,657,53+q*50,W)+'</g>'
  scene+=line(almond,K,17)
  scene+=path(f'M57 696Q484 {598-h} 1024 644Q498 {688-h} 57 696Z',K,N)
  scene+=path(f'M88 487Q355 {295+50*q} 752 {323+42*q}L985 462Q546 {299+69*q} 88 487Z',K,N)
  scene+=line(f'M246 884Q515 {1031-133*q} 879 797',K,9)
  scene+=line(f'M320 929Q510 {1024-88*q} 683 904',K,5)
  scene+=star(569+68*t,636,.32+1.18*q,7+14*t)
  compose(base,layer(rot(scene,-7,540,680)))
