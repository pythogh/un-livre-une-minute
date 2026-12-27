"""Sibérie : trois variantes du 27 décembre, 2 h. On garde l'étendue blanche, la palissade et la tour de garde. python3 propositions2.py"""
import sys; sys.argv=['x']
from acte3_anim import *
from scipy.interpolate import PchipInterpolator as _P
R0=lambda n: random.Random(n)
def tour(x,y,k,c=J8,f=RD):
    """La tour de garde, posée en (x,y)."""
    s=''.join(tr(f'M{x+a*k:.1f} {y}L{x+b*k:.1f} {y-150*k:.1f}',c,9*k) for a,b in ((-48,-34),(48,34)))+''.join(tr(f'M{x-m*k:.1f} {y-h*k:.1f}L{x+n*k:.1f} {y-j*k:.1f}M{x+m*k:.1f} {y-h*k:.1f}L{x-n*k:.1f} {y-j*k:.1f}',c,4.5*k) for m,h,n,j in ((45,14,39,82),(39,82,34,148)))
    return s+bloc(x-54*k,y-158*k,108*k,10*k,c,a=0)+bloc(x-46*k,y-222*k,92*k,66*k,c,a=0)+D([(x-68*k,y-218*k),(x,y-272*k),(x+68*k,y-218*k)],c)+bloc(x-15*k,y-206*k,30*k,28*k,f,a=0)
def pieux(x0,x1,ry,h,w,c,R,lum=None):
    s=''; x=x0
    while x<x1: a=w*R.uniform(.88,1.1); y=ry(x); t_=y-h*R.uniform(.90,1.08); s+=D([(x,y),(x,t_),(x+a/2,t_-w*.75),(x+a*.94,t_),(x+a*.94,y)],c)+(D([(x+a*.62,y),(x+a*.62,t_-w*.45),(x+a*.94,t_),(x+a*.94,y)],lum) if lum else ''); x+=a
    return s
def dunes(L): return ''.join(S([(-60,a,1),(300,b),(700,c),(1140,d,1),(1140,d+e,1),(700,c+e*1.5),(300,b+e*1.2),(-60,a+e*.5,1)],J1,.8) for a,b,c,d,e in L)
def sapins(xs,y,R,c=J8,h0=30,h1=70): return ''.join(D([(x-h*.22,y+3),(x,y-h),(x+h*.22,y+3)],c) for x in xs for h in (R.uniform(h0,h1),))
def flocons(R,n): return ''.join(el(R.uniform(0,1080),R.uniform(0,1360),r,r,J1 if R.random()<.6 else J2,op=.9) for r in [R.uniform(1.8,5) for _ in range(n)])
def deux(x,y,k,yaw,om,ec=18.):
    s=''
    for sg,f in ((-1,0),(1,1)): X=x+sg*ec*k; s+=D([(X-10*k,y-2),(X+10*k,y-2),(X+om[0]*k+16*k,y+om[1]*k),(X+om[0]*k-16*k,y+om[1]*k)],J5,.85)
    return s+au(x-ec*k,y,k,homme(yaw,5,cycle=.3,m=.6))+au(x+ec*k,y,k*KS,sonia_pas(.72,yaw))
def traces(P,k0,k1,n=80,ec=15.):
    P=np.array(P,float); t_=np.arange(len(P)); X,Y=_P(t_,P[:,0]),_P(t_,P[:,1]); s=''
    for i in range(n):
        u=i/n*(len(P)-1); x,y=float(X(u)),float(Y(u)); k=mix(k0,k1,i/n)
        for sg in (-1,1): s+=el(x+sg*ec*k+(3*k if i%2 else -3*k),y,3.8*k,2*k,J5)
    return s
# ---- 1 : l'ombre de la tour : l'horizon tout en haut, le camp minuscule ; l'ombre du mirador traverse toute la plaine et les suit
def V1():
    R=R0(1); hz=250; SX,SY,SR_=560,150,86; s=bloc(-60,-60,1240,400,J3,a=0)+''.join(el(SX,SY,r,r,c) for r,c in ((330,J2),(330,'url(#po)'),(220,J1),(150,J1)))+el(SX,SY,SR_,SR_,J0)+tr(chemin_(rond((SX+8,SY-5),SR_)),J8,4)
    s+=S([(-60,232,1),(220,222),(520,238),(820,220),(1140,234,1),(1140,270,1),(-60,270,1)],RS)+sapins((30,54,80,112,960,990,1022,1052),246,R,'#6d1420',24,52)+bloc(-60,hz-4,1240,1200,J0,a=0)+dunes(((380,350,400,372,9),(610,560,640,596,13),(930,870,960,900,18)))
    s+=pieux(250,880,lambda x:hz+4,30,11,J8,R)+bloc(250,hz-12,630,4,J8,a=0)
    f=lambda x,h: (560+(x*(1+h*.0125)),hz+6+h*3.0*(1+h*.0016))                       # l'ombre portée : couchée vers nous, elle s'élargit
    q=[(-34,0),(-25,150),(25,150),(34,0),(26,0),(19,142),(-19,142),(-26,0)]; s+=D([f(*a) for a in ((-34,0),(-26,150),(-18,150),(-25,0))],J5)+D([f(*a) for a in ((34,0),(26,150),(18,150),(25,0))],J5)+''.join(tr('M%.1f %.1fL%.1f %.1f'%(*f(a,b),*f(c,d)),J5,w) for a,b,c,d,w in ((-31,14,27,80,7),(31,14,-27,80,7),(-27,82,24,148,11),(27,82,-24,148,11)))
    s+=D([f(*a) for a in ((-40,150),(-40,166),(-34,166),(-34,214),(-48,214),(0,250),(48,214),(34,214),(34,166),(40,166),(40,150))],J5)+D([f(*a) for a in ((-11,178),(-11,202),(11,202),(11,178))],J0)
    s+=tour(560,hz+6,.62)+traces([(470,280),(430,400),(330,560),(250,700),(232,790)],.3,1.0,70)+deux(232,800,.92,-160,(70,150))+flocons(R,60); return [s,PLEIN,PLEIN]
# ---- 2 : par-dessus la palissade : les pointes des pieux et la tour au premier plan ; derrière, rien que du blanc, et eux deux
def V2():
    R=R0(2); hz=430; SX,SY,SR_=372,322,176; s=morc31()[0]+bloc(-60,hz,1240,1200,J0,a=0)+sapins((36,62,90,122,610,640,668,1010,1040),hz+3,R,J8,28,62)+dunes(((560,520,560,540,9),(720,670,730,700,13)))
    s+=traces([(690,1010),(640,880),(560,770),(500,690),(470,632)],1.3,.42,60)+deux(466,628,.50,14,(60,120))
    ry=lambda x: 1180+.085*(x-540)+18*math.sin(x/210); s+=S([(-60,1120,1),(300,1080),(700,1130),(1140,1150,1),(1140,1420,1),(-60,1420,1)],J1); s+=tour(872,1240,2.35)
    s+=pieux(-40,1120,lambda x: 1420,300,64,J4,R0(7),J5)+''.join(tr(f'M{x} 1420V{1150}',J8,4) for x in ())+S([(-60,1206,1),(300,1200),(700,1212),(1140,1222,1),(1140,1250,1),(700,1240),(300,1228),(-60,1234,1)],J6)+flocons(R,70); return [s,PLEIN,PLEIN]
# ---- 3 : la palissade sans fin : elle part de nous et file jusqu'à l'horizon, une tour après l'autre ; eux deux marchent à côté
def V3():
    R=R0(3); hz=430; SX,SY,SR_=330,322,176; s=clip(rect(-60,-60,1140,hz+4),bloc(-60,-60,1240,700,RD,a=0)+''.join(el(SX,SY,r,r,c) for r,c in ((560,'#d21c32'),(430,'#d9343d'),(300,J3),(300,'url(#po)'),(230,J1),(SR_,J0)))+tr(chemin_(rond((SX+9,SY-6),SR_)),J8,5))
    s+=S([(-60,404,1),(200,396),(420,410),(700,398),(1140,406,1),(1140,hz+6,1),(-60,hz+6,1)],RS)+bloc(-60,hz,1240,1200,J0,a=0)+dunes(((520,496,520,500,7),(680,640,700,660,12),(960,900,980,930,17)))+sapins((20,46,76,108,140),hz+3,R,'#6d1420',26,58)
    VX,VY=560.,hz-2.; Pz=lambda z,h: (VX+640/z,VY+(620-h)/z)                          # une vraie fuite : tout part du même point de l'horizon
    om=[Pz(1.02,0),Pz(60,0)]; s+=D([(VX+640/.4,VY+620/.4),(VX+640/60,VY+620/60),(VX+470/60,VY+620/60),(VX+470/.4,VY+620/.4)],J1)+''.join(tour(VX+850/zt,VY+560/zt,4.3/zt) for zt in (9.,4.2,2.05))
    zs=[60*(1.0/60)**(i/64) for i in range(65)]; T=[(9.,1),(4.2,1),(2.05,1)]
    for z0,z1 in zip(zs,zs[1:]):
        a,b=Pz(z0,0),Pz(z1,0); hh=300*R.uniform(.94,1.05); c,d=Pz(z0,hh),Pz(z1,hh); m=((c[0]+d[0])/2,(c[1]+d[1])/2-46/z0); s+=D([a,c,m,d,b],J5 if z0>1.4 else J5)+D([((a[0]+b[0])/2,(a[1]+b[1])/2),m,d,b],J8)
    x,y=VX-150,VY+330; s+=traces([(250,1420),(290,1180),(340,980),(385,830),(406,772)],2.0,.95,60)+deux(410,764,.98,12,(40,170))+flocons(R,60); return [s,PLEIN,PLEIN]
if __name__=='__main__':
    o=[]
    for n,f in ((1,V1),(2,V2),(3,V3)):
        im=cv2.cvtColor(rend_nuit(None,*f()),cv2.COLOR_RGB2BGR); cv2.imwrite(f'/tmp/v{n}.jpg',im,[1,94]); im=cv2.resize(im,(810,1020),interpolation=cv2.INTER_AREA); cv2.rectangle(im,(0,0),(64,64),(20,16,18),-1); cv2.putText(im,str(n),(18,48),0,1.5,(208,234,246),3,cv2.LINE_AA); o.append(im)
    cv2.imwrite(str(Path(__file__).with_name('propositions-siberie-2.jpg')),np.hstack(o),[1,94])
