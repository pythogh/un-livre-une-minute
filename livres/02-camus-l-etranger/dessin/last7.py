fin=Path('fin.py').read_text()
def scene(j):
 return 'if True:'+fin.split(f"if '{j}' in sys.argv:")[1].split(' framed(')[0]
if num==26:
 exec('def cross'+Path('essais26.py').read_text().split('def cross')[1].split('def masonry')[0])
 code=Path('pistes.py').read_text().split("if 'F' in sys.argv:")[1].split(" framed(")[0]
 code=code.replace("b+=path('M-10 1156","shade=path('M-10 1156").replace("b+=path('M0 1132","shade+=path('M0 1132").replace(' s=place(book,513,752,.99,-13)'," s=line('M146 -90V2',K,8)").replace(" book+=path('M0 93"," leaf=path('M0 93").replace(' for i in range(3):s+=rot',' marks=""\n for i in range(3):marks+=rot')
 exec('if True:'+code)
 bg=bodybg(b)
 chain=s
 def frame(k,t,a):
  u=min(1,t/.68)
  bounce=sin(u*pi)
  settle=sin(4*pi*(t-.68))*max(0,1-t)*60 if t>.68 else 0
  dy=-196*(1-u*u)-settle
  tilt=-13+16*(1-u)+5*bounce
  volume=place(book+rot(leaf,-17*sin(3*a),4,133),513+42*(1-u),752+dy,.99,tilt)
  compose(base,layer(g(shade,f'translate({-32*(1-u)} 0)'),False))
  cord=rot(chain,-5*cos(3*a)*(1-.86*t),146,0)
  shock=marks if 13<=k<=16 else ''
  compose(base,layer(volume+cord+shock))
if num==27:
 code=scene(27).replace(' for x,y,z in',' stars=[]\n for x,y,z in').replace("b+=place(path('M0 -46","stars.append((x,y,z));spark=path('M0 -46").replace("Z',Y,N),x,y,z)","Z',Y,N)")
 exec(code)
 bg=bodybg(b)
 front=padded(s)
 def frame(k,t,a):
  shine=''
  for j,(x,y,z) in enumerate(stars):
   shine+=place(spark,x,y,z*(.8+.41*sin(3*a+j*2.7)),6*sin(2*a+j))
  for j in range(8):
   x=220+87*j;y=995+(j*67)%249
   shine+=disk(x+12*sin(2*a+j),y-58*t,2+j%3,W)
  compose(base,layer(shine,False))
  dy=round(8*cos(2*a)-7*t)
  check_edges(front,[("bottom",0,610)], offset=(-50,dy-50),label=f"c27 image {k}")
  compose(base,front,-50,dy-50)
if num==28:
 code=scene(28).replace(' b+=path(\'M165',' beam=path(\'M165').replace("b+=path('M448","shadow=path('M448")
 exec(code)
 R.use_finish('propre')
 bg=bodybg(b)
 front=layer(actor(520,1290,1))
 def frame(k,t,a):
  light=beam.replace('.23"',f'{.235+.035*sin(4*a)-.077*(k in [5,7])}"')
  light+=g(disk(209,285,112+8*sin(4*a),Y),op=.09+.03*cos(4*a))
  light+=rot(shadow,1.9*sin(2*a),520,1290)
  for j in range(21):
   x=156+(j*67)%220;y=470+(j*143)%624
   light+=disk(x+19*sin(2*a+j),y-74*t,2+j%4,Y if j%2 else W)
  compose(base,layer(light,False))
  compose(base,front)
if num==29:
 code=scene(29).replace(' for i,t in',' strips=[]\n for i,t in').replace('b+=rot(','strips.append(rot(').replace('540,y)','540,y))')
 exec(code)
 bg=bodybg(b)
 labels=[layer(l,False) for l in strips]
 black=C.black_sun()
 def frame(k,t,a):
  z=.92+.085*sin(.86*a)
  compose(base,layer(place(g(black,'translate(-540 -470)'),540,470,z,17*t-14)))
  compose(base,labels[0],-34*max(0,1-k/2)**2,0)
  if k>=3:compose(base,labels[1],36*max(0,1-(k-3)/2)**2,0)
