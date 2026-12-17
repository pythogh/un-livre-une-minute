from suite_anim import *
import pilotes
def plan(i):
 if i<=16:return live(i)
 p=pilotes.recipe(i) if i==17 else suite3.recipe(i)
 c=p.calques
 if i==20:
  c["ville"]=Calque(lambda t:rot(place(l("M12 19 A23 23 0 1 1 12 -19",V,2.4),612,1000,1+2.6*t),3,540,700),False)
  c['sujet']=Calque(lambda t:H['map_carafe'](t)+q('M590 502L669 502L665 534L594 534Z',G,-6,4,5))
 else:autres(i,c)
 return p
def autres(i,c):
 bg=c['fond']
 b=bg.dessin
 s=c.pop('sujet').dessin
 if i==17:
  c['page']=Calque(lambda t:m.groupe(H['page_turn'](.04+.94*t),46,17,-8,1.16,(500,900)))
  traits=''.join(rot(path('M316 490L213 464L222 446Z',W,K,4),j*20,348,502) for j in range(3))
  c['souffle']=Calque(lambda t:m.groupe(traits,zoom=.53+.7*sin(pi*t),pivot=(348,502),opacite=sin(pi*t)**3))
 if i==18:
  c['assise']=Calque(lambda t:place(H['fauteuil_v3'](ease(t)),87,31))
 if i==19:
  b=b.replace(rot(q('M164 610L850 603L834 617L162 629Z',G,-7,4,3),-4,540,640),'')
  def trait(t):
   x=165+685*ease(t,.1,.76)
   return rot(q(f'M164 610L{x} 603L{x-3} 617L162 629Z',G,-7,4,3),-4,540,640)
  c['surlignage']=Calque(trait,False)
  c['lunettes']=Calque(s)
  c['reflet']=Calque(lambda t:''.join(stars(x+62*t,920-46*t,.2+.65*sin(pi*t+j*.3)) for j,x in enumerate((603,783))),False)
 if i==21:
  for r in (191,267,374,516,684):b=b.replace(e(537,608,r,r,N,K,5),'')
  c['ondes']=Calque(lambda t:''.join(e(537,608,r+161*t,r+161*t,N,K,6) for r in (61,191,267,374,516,684)),False)
  nav=m.groupe(H['ship'](6).replace(G,W),0,192,0,.32,(540,890))
  c['bateau']=Calque(nav,position=lambda t:(38*t-19,6*sin(tau*t)))
  c['cloche']=Calque(lambda t:m.groupe(s.replace(nav,''),angle=4*sin(3*pi*t)*(1-t),zoom=.67+.35*ease(t,0,.24)-.08*ease(t,.24,.52)+.04*ease(t,.52,1),pivot=(540,618)))
 if i==22:
  rng=random.Random(44)
  vagues=[]
  for j in range(108):
   x,y,w=rng.randrange(-86,1080),rng.randrange(842,1400),rng.randrange(44,150)
   b=b.replace(l(f'M{x} {y}l{w} -9',G if j%4 else K,4),'')
   vagues.append((x,y,w))
  pluie=[(rng.randrange(-50,1200),rng.randrange(575)) for _ in range(99)]
  for x,y in pluie:b=b.replace(l(f'M{x} {y}l-37 74',W,3),'')
  c['pluie']=Calque(lambda t:''.join(l(f'M{x-187*t} {((y+374*t+75)%694)-75}l-37 74',W,3) for x,y in pluie),False)
  c['vagues']=Calque(lambda t:''.join(l(f'M{x+24*sin(5*t+j)} {y+6*cos(6*t+j)}l{w} -9',G if j%4 else K,4) for j,(x,y,w) in enumerate(vagues) if y<1360-.3*x),False)
  c['navire']=Calque(lambda t:m.groupe(s,112*t-56,11*sin(tau*t),4*sin(tau*t+.5),1,(361,828)))
 bg.dessin=b
