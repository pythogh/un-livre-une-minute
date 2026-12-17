from suite_anim import *
import fin,variantes,re
def propre(s):return s.replace(' filter="url(#spk)"','')
def plan(i):
 p=variantes.recipe(4) if i==30 else variantes.recipe(1) if i==24 else suite3.recipe(23) if i==23 else fin.recipe(i)
 c=p.calques
 bg=c['fond']
 b=bg.dessin
 s=c.pop('sujet').dessin if 'sujet' in c else ''
 if i in (27,30):
  if i==30:
   ombre=path('M295 1390L326 1286L401 1200L423 1144Q377 1038 457 1021Q541 998 541 1092L529 1144L543 1160L683 1211L868 1410Z',K,N)
   assert ombre in b
   bg.dessin=b.replace(ombre,'')
   c['ombre']=Calque(lambda t:m.groupe(ombre,angle=4*sin(t*4.4),zoom=1+.14*t,pivot=(515,1360)),False,marge=40,bords=(('bottom',430,735),))
  def brasier(t):
   def fl(p,x,y,h,w,k=0):
    phase=t*17+k*2
    p.raw(f'<g transform="translate({x} {y}) rotate({7*sin(phase)}) scale({w/85} {h*(1+.21*sin(phase*1.5))/414})">'+fin.feu(0,0,1)+'</g>')
   f=propre(variante('house_fire',flame=fl)(.04+.95*t if i==27 else .96,2))
   return f if i==27 else place(f,123,118,.69)
  c['feu']=Calque(brasier)
  c['cendres']=Calque(lambda t:''.join(place(path('M0 0l6 -25l8 6Z',W,N),198+(k*173)%621+64*t,600-((k*131+635*t)%609),.7,16) for k in range(19)),False)
 elif i==28:
  xs=[(25,1.32),(229,.87),(489,1.54),(743,1.13),(990,1.56)]
  for x,z in xs:b=b.replace(fin.feu(x,1404,z,6),'')
  for j in range(12):
   h=260*(.5+.8*((j*37+11)%10)/10)
   pen=H['Pen'](12)
   fin.flamme(pen,20+j*92+((j*31)%5)*8,304,h,30+((j*53)%10)*3,1+j)
   assert pen.svg() in b
   b=b.replace(pen.svg(),'')
  bg.dessin=b
  def toit(t):
   pen=H['Pen'](12)
   for j in range(12):
    h=260*(.5+.8*((j*37+11)%10)/10)*(1+.18*sin(16*t+j))
    fin.flamme(pen,20+j*92+((j*31)%5)*8,304,h,30+((j*53)%10)*3,1+j)
   return pen.svg()
  c['toit']=Calque(toit,False)
  c['cris']=Calque(lambda t:propre(H['servants'](int(t*4.8))))
  c['flammes']=Calque(lambda t:''.join(fin.feu(x,1404,z*(1+.16*sin(16*t+j)),7*sin(12*t+j)) for j,(x,z) in enumerate(xs)),False)
 elif i==29:
  c['cri']=Calque(lambda t:m.groupe(s,x=12*cos(3*pi*t),y=14*sin(3*pi*t),angle=4*cos(3*pi*t),zoom=.67+.32*ease(t,0,.4)-.07*ease(t,.5,.75)+.055*ease(t,.75,1)))
 else:autres(i,c,s)
 return Plan(P[i-1][0],c)
def autres(i,c,s):
 bg=c['fond']
 if i in (24,25,26):
  p=variantes.recipe(1).calques
  portrait=p['sujet'].dessin
  def miroir(t):
   f=m.visage(.67,535,604,1.51,inclinaison=-2,yeux=dict(arrivee=(-4,-2)),forme='long',nez='long',moustache='morse',cheveux='raie',age=('rides',),ombre=V,sourcils='fronces',neck_to=948)
   visage=m.visage(t,535,604,1.51,inclinaison=-2,yeux=dict(depart=(8,-4),arrivee=(-4,-2),clignements=(.4,),duree=1.4),forme='long',nez='long',moustache='morse',cheveux='raie',age=('rides',),ombre=V,sourcils='fronces',neck_to=948)
   assert f in portrait
   return propre(portrait.replace(f,visage))
  if i==24:
   c['reflet']=Calque(miroir,position=lambda t:(0,round(10*sin(pi*t))),marge=45,bords=(('bottom',270,814),))
  if i==25:
   c['reflet']=Calque(miroir(1),marge=45)
   c['effacement']=Calque(lambda t:g('<g clip-path="url(#glace)">'+box(187,137,715,1400,K,N)+''.join(path(f'M{x} 142h42L190 {142+(x-150)*2}v-80Z',T,N) for x in [237,337,774])+box(651,208,187,438,V,G,6)+box(734,208,12,438,K,N)+box(651,426,187,13,K,N)+disk(695,329,32,W)+disk(709,312,29,V)+'</g>',op=ease(t))+'<clipPath id="glace"><rect x="194" y="185" width="701" height="1300"/></clipPath>',False)
  if i==26:
   bg.dessin=m.groupe(p['fond'].dessin,zoom=1.36,pivot=(532,589))
   def brume(t):
    v=g(propre(portrait),op=.35*ease(t,.04,.89))
    for j in range(5):
     y=495+j*91+round(70*sin(4*t+j*.55))
     v+=g(path(f'M194 {y}c262 {164-j*53+80*t} 382 {-212+j*69-70*t} 701 -66v90C522 {y-34} 554 {y+254} 194 {y+115}Z',T if j%2 else G,N),op=(.29+j*.05)*ease(t,0,.62))
    return m.groupe(v,zoom=1.36,pivot=(532,589))
   c['brume']=Calque(brume,False)
 else:journal(i,c,s)
def journal(i,c,s):
 bg=c['fond']
 if i==32:
  a=bg.dessin.index('<path d="M422 739')
  end=bg.dessin.index('</g>',a)
  ink=bg.dessin[a:end]
  bg.dessin=bg.dessin[:a]+bg.dessin[end:]
  c['encre']=Calque(lambda t:place(rot(m.groupe(ink,zoom=.39+.61*ease(t),pivot=(435,757)),-12),-48,194,.86),False)
  c['carafe']=Calque(s)
  return
 lines=[(209,730,480,0,1)] if i==23 else [(192,527,521,0,.37),(185,643,486,.45,.76),(198,762,241,.84,1)]
 texts=re.findall('<text .*?</text>',bg.dessin)[-len(lines):]
 assert len(texts)==len(lines)
 for text in texts:bg.dessin=bg.dessin.replace(text,'')
 ang=-9 if i==23 else -7
 def trace(t):
  txt=''
  for j,(x,y,w,start,stop) in enumerate(lines):
   u=m.phase(t,start,stop)
   if not u:continue
   width=w*u if u<1 else w+45
   txt+=f'<clipPath id="mot{j}"><rect x="{x-3}" y="{y-116}" width="{width+5}" height="144"/></clipPath><g clip-path="url(#mot{j})">'+texts[j]+'</g>'
  return rot(txt,ang)
 def pointe(t):
  for j,(x,y,w,start,stop) in enumerate(lines):
   if t<start:
    a,b,c1,_,d=lines[j-1];u=ease(t,d,start)
    x=a+c1+(x-a-c1)*u;y=b+(y-b)*u-60*sin(pi*u);break
   if t<=stop:
    x+=w*m.phase(t,start,stop);break
  y+=7*sin(t*33*pi)
  r=radians(ang)
  return (540+(x-540)*cos(r)-(y-700)*sin(r),700+(y-700)*cos(r)+(x-540)*sin(r))
 x,y=(682,701) if i==23 else (464,765)
 plume=s.split(disk(680,714,17,K) if i==23 else disk(457,777,11,K))[0]
 if i==31:plume=m.groupe(plume,angle=6,zoom=.79,pivot=(x,y))
 c['texte']=Calque(trace,False)
 c['plume']=Calque(plume,position=lambda t:(pointe(t)[0]-x,pointe(t)[1]-y),marge=60)
