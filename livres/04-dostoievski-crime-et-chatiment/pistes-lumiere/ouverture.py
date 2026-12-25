"""Crime et Châtiment, l'ouverture animée (plans 1 à 4), d'après melange.py, calée sur la voix.
    python3 ouverture.py planche [pas]     une planche contact, en petit      python3 ouverture.py rendre [debut fin]     les images, 15 par seconde, puis la vidéo avec la voix
Une seule idée par passage. 1 → 2 : la porte de lumière et lui restent, la caméra monte au-dessus de lui, le plancher se déroule depuis la porte.
2 → 3 : la caméra continue dans le même sens, il passe la porte, les pavés suivent. 3 → 4 : il est entré ; on glisse le long du mur, le soleil et la coupole étaient déjà là."""
import sys; ARG=sys.argv[1:]; sys.argv=['x']
import melange as M
from melange import *
from raskolnikov import NOIR
import affiche, functools
FIN_=11.1; SO=Path(B)/'out/crime-ouverture'
M.PERSO=0
@functools.lru_cache(None)
def pl(n):
    s={1:p1,2:p2,3:p3,4:p4}[n](); return s,dict(M.C)
BOITE=lambda x0,y0,x1,y1,s: clip(rect(x0,y0,x1,y1),s)
T=lambda x,y,s: g(f'translate({x:.2f} {y:.2f})',s)
NR_='#000000'
def lui(t):
    """Il marche du premier au dernier plan : (x, y, échelle, hauteur du regard). Une seule courbe, sans arrêt."""
    #        t     x    y     k     regard
    K=[(0.00,486,1352,5.00,6),(0.75,492,1236,4.72,10),(1.55,526,760,4.15,55),(2.35,551,330,3.72,87),(3.25,556,206,3.70,90),(4.30,559,560,3.35,62),(5.35,560,1118,2.62,14),(6.10,560,1066,2.18,9),(6.90,560,972,1.72,8),(7.70,560,922,1.44,8),(8.60,560,900,1.32,8)]
    if t>=K[-1][0]: return K[-1][1:]
    i=max(0,next(i for i in range(len(K)-1) if t<K[i+1][0])); a,b=K[i],K[i+1]; h=b[0]-a[0]; f=(t-a[0])/h; r=[]
    def pente(k,j):
        if k==0: return (K[1][j]-K[0][j])/(K[1][0]-K[0][0])*.8
        if k==len(K)-1: return 0
        p_,q=[(K[k+n][j]-K[k+n-1][j])/(K[k+n][0]-K[k+n-1][0]) for n in (0,1)]; return 0 if p_*q<=0 else 2*p_*q/(p_+q)
    for j in range(1,5):
        m0,m1=pente(i,j),pente(i+1,j); r.append((2*f**3-3*f*f+1)*a[j]+(f**3-2*f*f+f)*h*m0+(3*f*f-2*f**3)*b[j]+(f**3-f*f)*h*m1)
    return r
def PHASE(t):
    """La cadence suit la vitesse : il ralentit en arrivant à la porte de la chambre, et à la fin."""
    return float(np.interp(t,_u,_p))
_u=np.linspace(0,12,1201); _p=np.r_[0,np.cumsum(np.interp(_u[1:],[0,.8,1.9,2.6,3.2,3.9,5.2,6.9,8],[.8,.9,.9,.42,.42,.85,.85,.6,.3])*.01)]
def lui_svg(t,sol=1):
    x,y,k,h=lui(t); cy=(.05+PHASE(t))%1; m=.62; v=rampe(.7,2.2,t); u=rampe(3.6,5.3,t)
    o=ombre(0,mix(90,34,u),vers=(0,-1),long=max(.02,mix(.82*v,1.5,u)),cycle=cy,m=m,op=mix(.66*v,.86,u)) if v>.01 and sol else ''
    c=math.cos(math.radians(h)); dos=g(f'scale(1 {c:.4f})',M.martingale()) if t<2.3 else ''
    return au(x,y,k,o),au(x,y,k,homme(0,h,cycle=cy,m=m,traits=0)+(g('',homme(0,h,cycle=cy,m=m),max(0,min(1,(h-50)/26))) if h>50 else '')+dos)      # vu d'en haut, les mèches apparaissent peu à peu
# ---------------------------------------------- 1 et 2 : l'escalier, puis la chambre vue du plafond
def bas12(t,n):
    """n : 0 le dessin, 1 la lumière, 2 la pénombre. Tout se superpose de la même façon dans les trois."""
    e=rampe(.62,2.32,t); A_=pl(1)[0] if n==0 else LUM[1][n-1]; Bb=pl(2)[0] if n==0 else LUM[2][n-1]; v=T(0,0,p('M-60 -900H1200V2400H-60Z',J8 if n==0 else NR_))
    ys=610-496*e; s=''
    if e<1:
        marches=BOITE(-40,610,1120,1420,(p('M-60 0H1200V1500H-60Z',NR_) if n else '')+A_)
        s+=v+T(0,ys-610,marches)
        # la tranche du mur apparaît quand on passe au-dessus, puis le mur d'en face sort par le haut
        s+=T(0,ys-114,BOITE(-40,-40,1120,114,(v if n else '')+Bb))
        yb=610-690*e; s+=T(0,yb-610,p('M-60 -900H1200V0H-60Z',J8 if n==0 else NR_)+BOITE(-40,-40,1120,610,(v if n else '')+A_))
        f=rampe(.62,1.82,t)                                   # la lumière de la porte se déroule vers nous : le plancher
        if f>0:
            yf=mix(ys,1460,f); w0=mix(98,1300,max(0,(f-.42)/.58)**1.7); w1=w0+(yf-ys)*.40; q=D([(560-w0,ys),(560+w0,ys),(560+w1,yf),(560-w1,yf)],J8)
            d=poly([(560-w0,ys),(560+w0,ys),(560+w1,yf),(560-w1,yf)])
            s+=clip(d,v+T(0,ys-114,BOITE(-40,114,1120,1900,Bb)))
            if n==0 and f<.98: s+=tr(f'M{560-w1:.0f} {yf:.0f}H{560+w1:.0f}',J2,5)
        return s
    return (v if n else '')+Bb
# ---------------------------------------------- 3 et 4 : la prison, puis la Neva ; une seule ville
def bas34(t,n):
    e=rampe(6.45,9.15,t); L=pl4(t); q=1/214*150
    sx,sy,sr=mix(214,712,e),mix(470,404,e),mix(150,214,e); a=mix(.62/1.18,1,e); ix,iy=mix(66,388,e),mix(794,734,e); x0,y0=ix-388*a,iy-734*a
    r=sr/214; dx=1010*e; rv=-1010*(1-e)
    ville=lambda s: g(f'translate({x0:.2f} {y0:.2f}) scale({a:.5f})',s); ea=lambda s: g(f'translate({sx-712*r:.2f} {iy+8*a+20*a-762*r:.2f}) scale({r:.5f})',s)
    if n==0:
        s=g(f'translate({sx-712*r:.2f} {sy-404*r:.2f}) scale({r:.5f})',p('M-900 -900H3000V2600H-900Z',J3)+L['ciel']+T(-260*(1-e),0,L['nuages']))+ville(L['ville'])+ea(L['eau']+T(-17*(t-10),3.4*math.sin(1.9*t),L['barque']))
        s+=T(rv,0,L['rive_'])
        if dx<1000: s+=T(dx,0,D([(-20,930),(-52,1420),(20,1420),(20,930)],J8)+tr('M-20 930L-52 1420',J4,5)+clip(poly([(262,-60),(1160,-60),(1160,1460),(-54,1460),(-20,930),(262,930)]),pl(3)[1]['mur'])+tr('M-20 930L-52 1420',J4,5))
        return s+L['oiseaux']+T(-520*(1-e),-150*(1-e),L['saule'])
    # la lumière : le soleil et l'eau au loin, cachés par le mur, qui a la sienne
    k=n-1; s=O(sx,sy,mix(152,216,e) if k==0 else mix(292,418,e))
    if k==0: s+=ea(Z((600,761),(824,761),(960,1400),(470,1400))) if e>0 else ''
    else: s+=Z((-20,iy+26*a),(1100,iy+26*a),(1100,1420),(-20,1420))
    if k==0 and e<1: s=s.replace(BL,BL)
    if dx<1000:
        s+=T(dx,0,D([(296,-40),(1160,-40),(1160,930),(270,930)],NR_)+D([(-20,930),(1160,930),(1160,1420),(-52,1420)],NR_)+LUM3[k])
    return s
LUM3=(Z((462,930),(462,730),(490,660),(560,632),(630,660),(658,730),(658,930),(720,1120),(400,1120)),
      O(560,800,230,270)+Z((440,930),(680,930),(860,1400),(260,1400))+''.join(Z((x-34,y),(x+34,y),(x+34,y+102),(x-34,y+102)) for x,y in ((728,60),(392,232),(896,404))))
def pl4(t):
    """La Neva à l'heure t : l'eau, les oiseaux et le saule vivent."""
    M.PERSO=1; M.p4(onde=max(.001,1.7*(t-4)),vent=1.7); L=dict(M.C); M.PERSO=0
    L['ciel']=ciel_(712,404,214); R=random.Random(77); hz=742
    L['ville']+=toits(range(1168,1640,62),hz-14,(26,90),62,RD,R)+toits(range(1186,1640,78),hz-6,(10,46),78,RS,R)+toits(range(1204,1640,96),hz+4,(8,38),96,J8,R,J1)+bloc(1100,hz-2,600,22,J8,a=0)+tr(f'M1100 {hz+19}H1700',J3,4)
    L['eau']=p('M1090 762H1700V1420H1090Z',RD)+p('M1090 762H1700V845H1090Z',RS)+L['eau']+''.join(trait(x_:=R.uniform(1090,1500),y_:=770+600*R.random()**1.15,x_+R.uniform(60,170),y_,3.6,J8,R) for _ in range(40)); L['rive_']=L['rive']+D([(-1200,1030),(-18,1030),(-18,1420),(-1200,1420)],NOIR)+D([(1098,1352),(1300,1360),(1300,1420),(1098,1420)],NOIR); e=rampe(6.45,9.15,t)
    o=''
    for i,(x,y,k) in enumerate(((560,196,1.),(470,268,.8),(608,300,.7),(900,120,.8))):
        b=math.cos(2*math.pi*(1.5+.2*i)*t+i*1.7); X=x+(t-10)*44-900*(1-e); Y=y-(t-10)*5+5*math.sin(1.3*t+i*2); o+=tr(f'M{X-21*k:.1f} {Y-(3+9*b)*k:.1f}Q{X-9*k:.1f} {Y-(9+4*b)*k:.1f} {X:.1f} {Y:.1f}Q{X+9*k:.1f} {Y-(9+4*b)*k:.1f} {X+21*k:.1f} {Y-(3+9*b)*k:.1f}',J8,3.4)
    L['oiseaux']=o if e>0 else ''; return L
# ---------------------------------------------- tout
def scene(t):
    S_=1378*rampe(3.22,5.45,t); H_,O_=lui_svg(t)[::-1]; R_=[]
    e=rampe(6.45,9.15,t); dx=1010*e
    for n in (0,1,2):
        s=''
        if S_<1377.9: s+=T(0,S_,bas12(t,n))
        if S_>0:
            q=bas34(t,n); s+=(T(0,S_-1378,BOITE(-20,-40,1100,1362,(p('M-60 -60H1200V1500H-60Z',NR_) if n else '')+q)) if S_<1377.9 else q)
        if n==0 and dx<600: s+=T(dx,0,O_)+T(dx,0,H_)
        R_.append(s)
    return R_
def image_(t):
    s,a,b=scene(t); return rend_nuit(None,s,a,b)
def une(i): cv2.imwrite(f'{SO}/{i:04}.jpg',cv2.cvtColor(image_(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite(t): return t,cv2.resize(image_(t),(270,340),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex:
        if ARG[0]=='planche':
            pas=float(ARG[1]) if len(ARG)>1 else .3; a,b=(float(ARG[2]),float(ARG[3])) if len(ARG)>3 else (0,FIN_); I=list(ex.map(petite,[a+pas*i for i in range(int((b-a)/pas)+1)])); c_=9
            o=np.full((-(-len(I)//c_)*362,c_*274,3),255,'uint8')
            for i,(t,im) in enumerate(I): x,y=i%c_*274,i//c_*362; o[y+20:y+360,x:x+270]=im; cv2.putText(o,f'{t:.2f}',(x+4,y+15),0,.5,(0,0,0),1,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.png',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SO.mkdir(parents=True,exist_ok=True); a,b=(float(ARG[1]),float(ARG[2])) if len(ARG)>2 else (0,FIN_); list(ex.map(une,range(round(a*15),round(b*15)),chunksize=3))
