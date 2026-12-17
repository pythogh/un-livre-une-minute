if num==9:
 pil=Path('pilote.py').read_text()
 code=pil.split("if '9' in sys.argv:")[1].split(' pair(9')[0].replace('1400H121','1220Q520 1250 159 1220').replace('912 1390H124','873 1220Q520 1250 150 1220').replace('887 1386H130','872 1218Q520 1248 151 1218')
 exec('if True:'+code.split(" s+=g(face")[0].replace("b+=e(842,192,132,132,W,N)+","b+=e(842,192,132,132,W,N);boat="))
 torso=s
 def frame(k,t,a):
  laugh=sin(4*a-.7)
  head=face.replace('Q4 211',f'Q4 {205+23*laugh}').replace('M183 -7q42',f'M{183+11*laugh} -7q42')
  return torso+g(head,f'translate(490 {534-10*laugh}) rotate({-11-4*sin(a)-2*laugh}) scale(1.33)'),g(boat,f'translate({36*t} {4*sin(3*a)})'),f'translate(139 {170-8*laugh}) scale(.77)'
if num==10:
 code=src2.split("if '10' in sys.argv:")[1].split(' s=place')[0].replace('film+=C.gag()','')
 exec('if True:'+code)
 gagcode=inspect.getsource(C.cinema_bg)
 frag=gagcode[gagcode.index('    # le gag'):gagcode.index('    # le faisceau')]
 frag=frag.replace('    bx, by',"""    p.raw(f'<g transform="translate({dx} {dy}) rotate({angle} 560 400)">')
    bx, by""").replace('    p.el(p.hand(ell(bx - 260',"""    p.raw(f'</g><g transform="translate({-dx} {hat}) rotate({angle*2} 300 280)">')
    p.el(p.hand(ell(bx - 260""").replace("    p.raw(f'<path d=\"{p.hand([(bx + 60","    p.raw('</g>')\n    p.raw(f'<path d=\"{p.hand([(bx + 60").replace('    for (x, y)',"    if not flash:return p.svg()\n    for (x, y)")
 exec('def movie(dx,dy,angle,hat,flash):\n    p=Pen(1001)\n'+frag+'    return p.svg()',vars(C))
 exec(inspect.getsource(C.audience).replace('(0, -14, 4, -10)[(i + k) % 4]','-6 + 13*math.cos(i*math.pi*4+k*1.5)'),vars(C))
 def frame(k,t,a):
  gag=rot(C.movie(57*(t-.5),-45*sin(a),12*cos(a),-72*sin(a),3<=k<=8),-7,533,362)
  return place(C.audience(t)+hair(510,1009+13*cos(4*a+3),62),-67,-85,1.14),gag,''
if num==11:
 code=inspect.getsource(R._visage)
 code=code[:code.index('    # cou\n')]+code[code.index('    show_ears'):]
 code=code.replace('    elif bouche == "ouverte":', '''        if gap>3:
            p.raw(f'<path d="M-21 {my+1} Q0 {my+4} 21 {my+1} Q0 {my+gap*.88} -21 {my+1}Z" fill="{WHITE}"/>')
    elif bouche == "ouverte":''')
 exec(code.replace('p.line(pts, bw, 0.3)','p.line([(x,y-brow) for x,y in pts], bw, 0.3)').replace('my + 10), (-12, my + 10)','my + 10+gap), (-12, my + 10+gap)'),vars(R))
 f=Path('lot1.py').read_text()
 q=f[f.index('def question'):f.index("if '11'")].replace('regard=(6,-2)','regard=(gaze,-1)').replace('rotate(4)','rotate({tilt})').replace("'translate(465","f'translate(465").replace('1.19','1.13').replace("bouche='fine'","bouche='pleine'").replace("yeux='amande'","yeux=eyes")
 exec(q)
 b=C.room_bg()
 def frame(k,t,a):
  global tilt,eyes,gaze
  eyes='fermes' if k==3 else 'amande'
  gaze=4 if k<3 else 0
  tilt=-2+5*(1-cos(a))/2
  R.brow=10*sin(.76*a)**2
  R.gap=.68*[0,5,16,6,0,9,20,7,12,4,0,0][k]
  return place(question()+path('M246 1385H729',N,K,8),57,96,.935),'',''
