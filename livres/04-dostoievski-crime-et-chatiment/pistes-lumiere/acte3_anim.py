"""Crime et Châtiment, plans 9 à 25 (26 décembre, 20 h) : ce qui change après ses retours, et la suite. Tout le reste vient d'acte2_anim.py.
    python3 acte3_anim.py planche pas debut fin [colonnes]     python3 acte3_anim.py rendre debut fin      (images dans out/crime-acte2)
9 → 12 : une seule caméra ; on marche derrière lui jusqu'à la porte rouge, le fer dépasse de son manteau, la porte s'ouvre sur l'escalier, il devient son ombre.
14 → 17 : une seule pièce, une seule hache, un seul coup ; Lizaveta ouvre la porte du fond.   19 : le quai refait, une vraie caméra, tout penche ensemble.
20 → 21 : le porche devient son œil.   21 → 22 : l'œil se resserre, c'est la porte du juge.   23 → 24 : un rond de fumée, on passe dedans.   24 → 25 : la lune s'étire, c'est le miroir."""
import sys; ARGS_ACTE3=sys.argv[1:]; sys.argv=['x']
from acte2_anim import *
import acte2_anim as AA
from femmes import sonia_
from shapely.geometry import Polygon as PG, LineString as LS
from scipy.interpolate import PchipInterpolator as _P
lerp=lambda A,B,u: np.asarray(A,float)*(1-u)+np.asarray(B,float)*u
exi=lambda a,b,u: a*(b/a)**u
def rond(c,r,ry=None,n=240,a0=0): a=np.linspace(0,2*math.pi,n,endpoint=False)+a0; return np.c_[c[0]+r*np.cos(a),c[1]+(ry or r)*np.sin(a)]
def polaire(P,c,n=240):
    """Le contour P vu de c, un point par direction : deux contours se transforment alors sans se croiser."""
    G=PG(P); o=[]
    for a in np.linspace(0,2*math.pi,n,endpoint=False):
        L=LS([c,(c[0]+4000*math.cos(a),c[1]+4000*math.sin(a))]).intersection(G.exterior); Q=[q.coords[0] for q in getattr(L,'geoms',[L]) if not q.is_empty]; o.append(max(Q,key=lambda q:math.hypot(q[0]-c[0],q[1]-c[1])))
    return np.array(o)
# ================================================================ 10 à 12 : il va jusqu'à la porte rouge, la hache sous son manteau
TA,TB=27.2,29.35; PVX,PVY,OEIL,ZF_=700.,380.,334.4,334.4/310      # le point de fuite de la rue, la hauteur de l'œil, la distance de la façade
YFB=RUE8; XPORTE=1230.
def lanterne():
    X=XPORTE; y=YFB-70-640; return tr(f'M{X} {y-66}V{y-20}M{X-40} {y-70}H{X+40}',J8,12)+D([(X-34,y),(X+34,y),(X+22,y+78),(X-22,y+78)],J1)+tr(f'M{X} {y}V{y+78}',J8,6)+D([(X-46,y+2),(X+46,y+2),(X,y-34)],J8)+bloc(X-27,y+76,54,12,J8,a=0)
_fac=AA.facade8
@functools.lru_cache(None)
def facade8b(): return _fac()
AA.facade8=facade8b
def halo_porte(n):
    """La lanterne éclaire la porte et le trottoir : un cône droit. (points de la façade)"""
    X=XPORTE; y=YFB-70-640; return Z((X-34,y),(X+34,y),(X+22,y+78),(X+300,YFB),(X-300,YFB),(X-22,y+78)) if n==1 else Z((X-60,y-40),(X+60,y-40),(X+470,YFB),(X-470,YFB))
def halo_sol(n): w,b=((112,716),(178,746))[n-1]; return [(938-(81 if n==1 else 127),690),(938+(81 if n==1 else 127),690),(938+w,b),(938-w,b)]
_lum9=AA.lum9
def lum9b(t,n):
    return _lum9(t,n)+(FA(t,Z((-6000,-6400),(7000,-6400),(7000,YFB),(-6000,YFB))) if n==2 else '')
AA.lum9=lum9b
class Rue:
    """La caméra avance dans la rue : la façade, les pavés et lui sont dans la même perspective."""
    def __init__(s,t):
        w=TH.avance(TA,TB,t,.34,.42); k0,k1=1/ZF_*1.,5.2; s.w=w; s.kF=exi(.927,k1,w); q=(s.kF-.927)/(k1-.927); s.vy=mix(PVY,520,w); u=.5*w+.5*q; s.px=mix(938,540,u); base=mix(690,1066,u)
        s.e=(base-s.vy)/s.kF; s.vx=mix(PVX,540,w); s.cx=(938-PVX)/.927-(s.px-s.vx)/s.kF; s.a=1/.927-1/s.kF
        e=chute(30.05,30.95,t); s.kF*=math.exp(1.5*e*1.05); s.base=s.vy+s.e*s.kF; s.a=1/.927-1/s.kF; s.kl=exi(2.5,8.,w)*1.; s.xl=mix(640,540,w); s.yl=s.vy+s.e*s.kl
    def fac(s,q): return pose(s.px,s.base,s.kF*KR9/.927,XPORTE,YFB,q)
    def sol(s,P):
        P=np.asarray(P,float); k=np.maximum((P[:,1]-PVY)/OEIL,.05); X=(P[:,0]-PVX)/k; z=np.maximum(1/k-s.a,.07); return np.c_[s.vx+(X-s.cx)/z,s.vy+s.e/z]
    def svg(s,q):
        def f(m):
            n=np.fromstring(re.sub('[MLZ]',' ',m[1]),sep=' ').reshape(-1,2); k=(n[:,1]-PVY)/OEIL
            if (1/k-s.a).max()<.075: return 'd=""'
            v=s.sol(n); 
            if v[:,0].max()<-60 or v[:,0].min()>1140 or v[:,1].min()>1420: return 'd=""'
            return 'd="'+poly(v)+'"'
        return re.sub(r'<path d=""[^>]*/>','',re.sub(r'd="([^"]*)"',f,q))
C180=points(homme(180,5))
def marche_lui(t):
    m=sm(TA,TA+.3,t)*(1-sm(TB-.35,TB,t)); c=.29+TH.avance(TA,TB,t,.2,.25)*2.0; return homme(180,5) if m<.01 else homme(180,5,cycle=c%1,m=m)
def hache_flanc(u):
    """La hache contre sa hanche : u=0 cachée derrière lui, u=1 le fer dépasse du manteau."""
    d=(1-u); return clip(rect(2,-140,90,0),g(f'translate({40-38*d*.95:.2f} {-78+24*d*.95:.2f}) scale(-1 1) rotate(-58) scale(1.05)',hache()))
def porte_rue(r,t):
    """Les deux battants s'ouvrent vers l'intérieur : derrière, l'escalier."""
    X=1010; y1=YFB; h=y1-70; o=sm(29.62,30.35,t); A=f'M{X} {y1}V{h-296}A220 220 0 0 1 {X+440} {h-296}V{y1}Z'
    if o<=0: return '','',''
    E=escalier(t); ke=mix(.60,1,sm(29.6,30.95,t)); Q=lambda q: pose(540,mix(r.base,1360,sm(30.0,30.95,t)),ke,540,1360,q); k=r.kF*KR9/.927
    P=lambda q: np.array([(r.px+(a-XPORTE)*k,r.base+(b-YFB)*k) for a,b in q]); arc=P([(X,y1),(X,h-296)]+[(X+220-220*math.cos(a),h-296-220*math.sin(a)) for a in np.linspace(0,math.pi,40)]+[(X+440,h-296),(X+440,y1)]); T=chemin_(arc)
    s=TOUTC(J8)+Q(E[0]); vt=''; c=math.cos(o*1.45); f=.30*math.sin(o*1.45)                                 # chaque battant tourne sur ses gonds : il s'amincit et recule
    for sg,x0 in ((1,X),(-1,X+440)):
        x1=x0+sg*220*c; ht=lambda x: (lambda a: h-296-math.sqrt(max(0,220**2-a*a)))(220*(1-abs(x-x0)/max(1,abs(x1-x0)))) ; xs=np.linspace(x0,x1,16); rr=lambda x,y: mix(y,y1-860,f*abs(x-x0)/max(1,abs(x1-x0)))
        vv=chemin_(P([(x,rr(x,ht(x))) for x in xs]+[(x,rr(x,y1)) for x in xs[::-1]])); vt+=vv; s+=p(vv,RS)+tr('M%.1f %.1fL%.1f %.1f'%(*P([(x1,rr(x1,ht(x1)))])[0],*P([(x1,rr(x1,y1))])[0]),J8,6*k)
        a,b=x0+sg*40*c,x0+sg*184*c; s+=p(chemin_(P([(a,rr(a,h-270)),(b,rr(b,h-270)),(b,rr(b,h-40)),(a,rr(a,h-40))])),'none',J8,11*k)
        bx=x0+sg*196*c; s+=el(*P([(bx,rr(bx,h-120))])[0],11*k*max(.3,c),11*k,J2)
        s+=p(chemin_(P([(x1,rr(x1,ht(x1))),(x1-sg*12*math.sin(o*1.45),rr(x1,ht(x1))),(x1-sg*12*math.sin(o*1.45),rr(x1,y1)),(x1,rr(x1,y1))])),J3)
    return clip(T,s),clip(T,PLEIN.replace(BL,NN)+Q(E[1])+clip(vt,PLEIN.replace(BL,NN)+r.fac(halo_porte(1)))),clip(T,PLEIN.replace(BL,NN)+Q(E[2])+p(vt,BL))
# ---- lui, puis son ombre : le même contour, à la même place
TO0,TO1=30.12,30.92
def ombre_pts(c,t):
    base=l_de_z(c.z+Z0)+.02; dx=.30*sm(33.8,34.8,t); bal=.05*math.sin(math.pi*2.1*(t-30.55))*(1-sm(32.6,33.2,t))*sm(30.55,30.9,t)+.02*math.sin(2.2*t)*sm(32.8,33.4,t); S_=[]
    for P,tt in ((C_LUI,1),(H_HA,0)):
        P=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],1500); X=np.interp(u,d,P[:,0]); Y=np.interp(u,d,P[:,1]); o=[]; e12=sm(31.6,33.0,t); kl=mix(mix(.0235,.0300,e12),.0178,sm(33.75,34.7,t))
        for x,y in zip(X,Y):
            l=base-y*kl; h,z=profil(l)
            if tt and y<-100 and l<PRF-.1: e=min(1,(-100-y)/8); h,z=mix(h,(l/(GI+HA)+.42)*HA,e),mix(z,Z0+(l/(GI+HA)+.05)*GI,e)
            if z-c.z<.2: h,z=c.h-1.62,c.z+.2
            o.append(c(x*.0150+.02+bal+dx,h,z))
        S_.append((np.array(o),np.c_[X,Y]))
    return S_
def ombre12b(c,t): return '' if t<TO1 else ''.join(p(chemin_(o),J8,op=.84) for o,_ in ombre_pts(c,t))
def rue_porte(t):
    r=Rue(t); s=TOUTC(J8)+r.fac(TROU(facade8b())+TROU('')+clip(rect(WX,WY,WX+WW,WY+WH),interieur8()+au(WX+126,WY+128+138*6.3,6.3,usuriere_(90,-34)))+cadre8()+bord8()+appui(t))
    ph=porte_rue(r,t); s+=ph[0]+r.svg(TH.paves9()+TH.ombre9())
    Lw=r.fac(Z((WX,WY),(WX+WW,WY),(WX+WW,WY+WH),(WX,WY+WH))+Z((WX-52,WY+WH+8),(WX+WW+52,WY+WH+8),(WX+WW+52,WY+WH+34),(WX-52,WY+WH+34))); ys=np.linspace(710,1700,60)
    ray=lambda l: p(chemin_(r.sol([(TH.AXE9(y)[0]-TH.AXE9(y)[1]*l,y) for y in ys]+[(TH.AXE9(y)[0]+TH.AXE9(y)[1]*l,y) for y in ys[::-1]])),BL); hs=lambda n: p(chemin_(r.sol(halo_sol(n))),BL)
    nuit=p(chemin_(np.array([(-900,r.base+2),(2000,r.base+2),(2000,3000),(-900,3000)])),NN)
    cl=TOUTC(NN)+Lw+r.fac(halo_porte(1))+ph[1]+clip(rect(-900,r.base+2,2000,3000),nuit+ray(.86)+hs(1)); de=TOUTC(NN)+r.fac(Z((-6000,-6400),(7000,-6400),(7000,YFB),(-6000,YFB)))+ph[2]+clip(rect(-900,r.base+2,2000,3000),nuit+ray(1.25)+hs(2))
    # lui
    k=r.kl; y0=r.yl+2.2*k*.4*abs(math.sin(math.pi*4*(t-TA)))*0; hv=sm(28.45,28.95,t)*(1-sm(29.75,30.08,t)); bal=1.3*math.sin(2*math.pi*1.9*(t-TA))*(1-sm(TB-.3,TB+.1,t))
    if t<TO0:
        W=lambda q: g(f'translate({r.xl:.2f} {y0:.2f}) scale({k:.4f})',q); s+=(W(g(f'rotate({bal:.2f} 0 -90)',hache_flanc(hv))) if hv>.01 else '')+W(marche_lui(t))
        if hv>.01: f_=lambda n: W(g(f'rotate({bal:.2f} 0 -90)',g(f'translate({40-38*(1-hv)*.95:.2f} {-78+24*(1-hv)*.95:.2f}) scale(-1 1) rotate(-58) scale(1.05)',SU.fer('scale(1)',n)))); no=W(marche_lui(t)).replace(NOIR_,NN); cl+=f_(1); de+=f_(0)
    else:
        u=sm(TO0,TO1,t); c=C12(t); a=math.radians(c.r)
        for (o,b),d in zip(ombre_pts(c,t),(0,1)):
            A=np.c_[r.xl+k*(b[:,0]-(36*.95 if d else 0)),y0+k*(b[:,1]+(23*.95 if d else 0))]; o=np.c_[560+(o[:,0]-560)*math.cos(a)-(o[:,1]-700)*math.sin(a),700+(o[:,0]-560)*math.sin(a)+(o[:,1]-700)*math.cos(a)]; s+=p(chemin_(lerp(A,o,u)),J8,op=mix(1,.84,u) if d==0 else .84)
    return s,cl,de
NOIR_=J8
# ================================================================ 15 à 18 : une seule pièce, une seule hache
DX0,DX1,DY0,DY1=408,671,248,872; COUP0,COUP1=36.34,36.60; TN0,TN1=36.78,37.62; TL0,TL1=37.22,38.02      # le coup ; la nuit tombe ; la porte du fond s'ouvre
def ef(x,y): return (540+(x-540)*(1+(y-DY1)/210),y)
@functools.lru_cache(None)
def piece_(lit):
    """La pièce de la vieille, la même que la planche 17 : éclairée, ou dans le noir ; la porte du fond est à part."""
    cm,ct,cp,c1,c2,cj=(J1,J2,J6,RD,RS,J8) if lit else (J6,J7,J7,J4,J5,J8); R=random.Random(91); s=bloc(-1500,-1700,4100,DY1+1720,cm,a=0)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,ct) for i in range(-9,27) for j in range(-22,13))
    s+=bloc(-1500,DY1-96,4100,96,cp,a=0)+tr(f'M-1500 {DY1-96}H2600',J2 if lit else J5,4)+bloc(-1500,DY1,4100,900,RS if lit else J5,a=0)
    for i in range(-30,32):
        a=540+i*44; q=[ef(a,DY1),ef(a+44,DY1),ef(a+44,1700),ef(a,1700)]; s+=(D(q,(RS if i%3 else '#a01a2b') if lit else (J4 if i%3 else J5)))+tr('M%.0f %.0fL%.0f %.0f'%(*q[0],*q[3]),J8,4)
        for _ in range(3): u,x=R.uniform(10,400),a+R.uniform(6,38); s+=trait(*ef(x,DY1+u),*ef(x,DY1+u+R.uniform(30,80)),3,J7,R)
    s+=bloc(DX0-26,DY0-26,DX1-DX0+52,DY1-DY0+26,J8,a=0)+tr(f'M{DX0-26} {DY1}V{DY0-26}H{DX1+26}V{DY1}',J3 if lit else J5,5); return s
def battant(o):
    """La porte du fond tourne vers nous, sur ses gonds de droite. Renvoie (dessin, contour, bord libre)."""
    th=o*math.radians(118); sn=math.sin(th)/math.sin(math.radians(118)); k=1+.22*math.sin(th); x=DX1-(DX1-DX0)*math.cos(th)*k; ho,ba=-66*sn,96*sn; w=lambda u,h: (mix(DX1,x,u),mix(DY0+ho*u,DY1+ba*u,h)); ep=14*math.sin(th)*(1 if o>.5 else 1)
    v=[w(0,0),w(1,0),w(1,1),w(0,1)]; s=D(v,RS)+''.join(D([w(.18,a),w(.84,a),w(.84,b),w(.18,b)],RD)+tr('M%.0f %.0fL%.0f %.0fL%.0f %.0f'%(*w(.18,b),*w(.18,a),*w(.84,a)),J8,3) for a,b in ((.07,.44),(.54,.92)))
    s+=(D([w(1,0),(x+ep,w(1,0)[1]+3*sn),(x+ep,w(1,1)[1]-4*sn),w(1,1)],J3) if ep>.6 else '')+el(*w(.92,.5),8,9,J1); return s,v+[(x+ep,w(1,1)[1])],min(DX1,x)
# ---- Lizaveta : le fichu, la robe longue, le panier pendu à son avant-bras
from shapely.ops import unary_union
def _polys(q): return [PG(np.array([float(v) for v in re.findall(r'-?[\d.]+',d)]).reshape(-1,2)).buffer(0) for m in re.findall(r' d="([^"]*)"|^d="([^"]*)"',q) for d in ''.join(m).split('Z') if len(re.findall(r'-?[\d.]+',d))>=6]
MANCHE=[(3,-99),(8,-92),(8.6,-82),(6,-73.5),(1,-69.6),(-8,-68.6),(-16.6,-70.4),(-19.4,-72.6),(-19.2,-75.2),(-16.6,-76.6),(-8,-76.4),(-2.4,-78.6),(-4,-88),(-3,-96)]
PAN_=(-11.6,-71.5)                                              # l'anse passe sur l'avant-bras
def panier3(a=0.):
    s=tr('M-11.6 24C-12.6 4 -5 -1.2 0 -1.2C5 -1.2 12.6 4 11.6 24',J8,2.1)+S([(-11,24),(-9,18.6),(-3,16.4),(2,18),(7,15.8),(11,19.6),(11.4,24),(4,26,1),(-6,26,1)],J0)+S([(-14.2,22.8,1),(14.2,22.8,1),(13.8,26),(11.2,35),(8,38,1),(-8,38,1),(-11.2,35),(-13.8,26)],J8)
    return g(f'translate({PAN_[0]} {PAN_[1]}) rotate({a:.2f})',s)
def liz3(a=0.): return g('translate(0 0)',lizaveta_(-90,0))+panier3(a)+S(MANCHE,J8)
@functools.lru_cache(None)
def contour_liz():
    G=unary_union([*_polys(lizaveta_(-90,0)),PG(MANCHE).buffer(.5)]).buffer(1.2).buffer(-1.2); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area)
    return np.array(G.exterior.coords),[np.array(i.coords) for i in G.interiors if PG(i).area>8]
def ombre_liz(x,k):
    """Son ombre : la lumière est derrière elle, elle s'allonge vers nous, dans la perspective du plancher."""
    def F(P): 
        o=[]
        for a,b in P: h=min(150,max(0,-b)); s_=1.05/(1-min(.93,h*.0056)); o.append((540+(x+a*k*.97-540)*s_,DY1+210*(s_-1)+2))
        return np.array(o)
    E,I=contour_liz(); return f'<path fill-rule="evenodd" d="{chemin_(F(E))+"".join(chemin_(F(q)) for q in I)}" fill="{J8}" opacity=".93"/>'
def liz_pos(t):
    u=1-(1-min(1,max(0,(t-38.0)/1.25)))**1.7; x=mix(790,548,u); v=(1-u); pas=v*math.sin(2*math.pi*1.7*(t-38.0)); fi=.45*math.sin(34*t)*math.exp(-1.6*(t-39.5)) if t>39.5 else 0
    return x,.9*pas+fi,9*math.exp(-1.7*max(0,t-38.9))*math.sin(5.2*(t-38.0))*sm(38.0,38.3,t)+3*fi+.8*math.sin(1.7*t),-5*abs(pas)
def fissures(t):
    """Le fer entre dans le plancher : quelques fentes courtes, le long des lames."""
    u=sm(COUP1-.01,COUP1+.12,t); c=np.array([468.,1166.])
    if u<=0: return ''
    s=''
    for P in ([(468,1160),(440,1196),(452,1222),(414,1270),(420,1300),(384,1360),(404,1360),(440,1304),(438,1274),(474,1226),(466,1200),(492,1168)],[(478,1162),(540,1150),(566,1164),(640,1146),(570,1174),(536,1162),(484,1176)],[(462,1160),(400,1150),(370,1162),(312,1150),(368,1172),(404,1160),(458,1174)]): Q=c+(np.array(P,float)-c)*u; s+=T_(-3,-3,D(Q,RD))+D(Q,J8)
    for i,(vx,vy,l,aa) in enumerate(((-700,-800,46,-40),(520,-980,56,30),(-1050,-300,34,-70),(820,-420,40,60),(-200,-1200,30,-12),(260,-1300,44,80))):
        x=t-COUP1
        if 0<x<.8: s+=g(f'translate({468+vx*x:.0f} {1160+vy*x+2600*x*x:.0f}) rotate({aa+700*x:.0f})',S([(0,0,1),(l*.5,-6),(l,0,1),(l*.5,5)],J1))
    return s
def hache3(t):
    """LA hache, du coup jusqu'à Lizaveta : elle se lève, s'arrête, s'abat une seule fois, reste plantée, puis il la reprend. Renvoie la transformation."""
    if t<=35.55: return None
    if t<COUP0: u=1-(1-min(1,(t-35.55)/.50))**2.4; ar=sm(36.12,COUP0,t); x,y,a,k=mix(1560,950,u)+16*ar,mix(1150,330,u)-40*ar,mix(70,4,u)+9*ar,24.
    elif t<37.70:
        u=min(1,max(0,(t-COUP0)/(COUP1-COUP0)))**2.1; d=t-COUP1; r=2.0*math.exp(-9*d)*math.sin(46*d) if d>0 else 0; x,y,a,k=mix(966,700,u),mix(290,830,u),mix(13,-55,u)+r,24.
    else:
        u=TH.avance(37.70,38.60,t,.35,.55); x,y,a,k=mix(700,836,u)+170*math.sin(math.pi*u),mix(830,1120,u)-40*math.sin(math.pi*u),mix(-55,28,u),mix(24,21,u); y+=11*math.sin(2.3*(t-38.75))*sm(38.6,39.2,t); a+=1.2*math.sin(1.7*(t-38.75))*sm(38.6,39.2,t)
    return f'translate({x:.2f} {y:.2f}) rotate({a:.2f}) scale({-k:.3f} {k:.3f})'
ECX,ECY=262.,1236.
def echarpe3(t):
    """Son écharpe reste en l'air quand la hache passe, puis retombe doucement sur le plancher."""
    x=t-36.47
    if x<=0: return ''
    u=min(1,x/.80); X=mix(438,ECX,1-(1-u)**1.6)+20*math.sin(8*u)*(1-u); Y=mix(520,ECY,u**1.7)-90*math.sin(math.pi*min(1,u*1.6))*(u<.625); a=mix(30,-14,u)+26*math.sin(8*u)*(1-u); d=(1-u)*420
    return (g(f'translate({X+10+.3*d:.1f} {Y+14+d*.5:.1f}) rotate({a:.1f}) scale(1.75)',re.sub('#[0-9a-fA-F]{6}',J8,echarpe_(0,0,1,0)),.5) if u>.72 else '')+echarpe_(X,Y,1.75,a)
OMBR=Z((-900,-2900),(2000,-2900),(2000,-268),(-900,792)).replace(BL,NN)
def elle3(t,z):
    """La vieille reste sur le pas de sa porte, puis recule ; au coup, elle bascule hors de l'image, derrière la hache."""
    q=chute(36.46,36.86,t); s=vieille14(min(t,36.2)); s=s if q<=0 else re.sub(RD,J8,s); return pose(mix(420,446,z)-900*q,mix(1232,1350,z)+260*q,mix(1,1.16,z),420,1236,g(f'rotate({-64*q:.2f} 420 1236)',s))
def chambre3(t):
    """La pièce, de 35,86 à 41,3 : (dessin, lumière, pénombre)."""
    rouge=t>=IMP18; o=sm(TL0,TL1,t); nu=sm(TN0,TN1,t); d=t-COUP1; sec=(14*math.exp(-10*d)*math.sin(75*d),20*math.exp(-9*d)*math.cos(60*d)) if 0<d<1 else (0,0); d2=t-IMP18
    if d2>0: sec=(12*math.exp(-10*d2)*math.sin(75*d2),16*math.exp(-9*d2)*math.cos(60*d2))
    bt,vb,xe=battant(o); c1=entree_(rouge); y=mix(-1500,2600,nu); nuit=np.array([(-900,-3000),(2000,-3000),(2000,y-650),(-900,y+650)])          # l'ombre descend sur la pièce, en biais
    s=''; cl=de=''
    if nu<1: s+=piece_(1); cl+=PLEIN+OMBR; de+=PLEIN
    if nu>0: T=chemin_(nuit) if nu<1 else chemin_(np.array([(-900,-900),(2000,-900),(2000,2600),(-900,2600)])); s+=clip(T,piece_(0)); cl+=clip(T,TOUTC(NN)); de+=clip(T,TOUTC(NN))
    if o>.004:                                                  # la porte s'ouvre : la lumière du palier entre
        xd=xe; op=Z((DX0,DY0),(xd,DY0),(xd,DY1),(DX0,DY1)); u=(xd-DX0)/(DX1-DX0); long=1400; ou=[(DX0,DY0),(xd,DY0),(xd,DY1),ef(xd,long),ef(DX0,long),(DX0,DY1)]; s+=clip(poly(ou),c1)
        FL=[(DX0,DY1),(xd,DY1),(xd+89*u,1010),(DX0-88,1010)] if not rouge else [(DX0,DY1),(xd,DY1),(980,1400),(100,1400)]
        if t>38.0 and not rouge: x,an,bp,dy=liz_pos(t); s+=clip(poly(ou),ombre_liz(x,4.0))+clip(rect(DX0,DY0,DX1,DY1+20),g(f'translate({x:.1f} {884+dy*.4:.1f}) rotate({an:.2f}) scale(4)',liz3(bp)))
        cl+=op+Z(*FL); w=sm(0,.5,o); de+=Z((DX0-30*w,DY0-30*w),(xd+30*w,DY0-30*w),(xd+30*w,DY1),(xd+229*u,1400),(DX0-228*u,1400),(DX0-30*w,DY1))+p(poly(vb),BL)
    s+=bt+(echarpe3(t))+fissures(t)*(t<41.4)
    if t>=40.10: return frappe3(t)
    if t<36.9: s+=elle3(t,1)
    H=hache3(t); lev=max(0,(t-40.16)/.46)**1.8
    if H and t<40.63:
        T1=f'translate({620*lev:.1f} {-1500*lev:.1f}) rotate({-30*lev:.2f} 836 1120)'; s+=g(T1,g(H,hache())); cl+=g(T1,SU.fer(H,1)); de+=g(T1,SU.fer(H))
    if t>=40.63:
        fr=chute(40.64,IMP18,t); q=min(1,fr) if t<IMP18 else 1; reb=(5*math.exp(-8*d2)*math.sin(40*d2) if d2>0 else 0); T1=f'translate({640*(1-q):.1f} {-820*(1-q):.1f}) rotate({-62*(1-q)+reb:.2f} 730 474)'; H18='translate(730 474) rotate(-38) scale(-25 25)'; bas=chute(41.26,41.56,t); T1=f'translate({900*bas:.1f} {1100*bas:.1f}) '+T1; s+=pan18(t)+g(T1,g('translate(22 34)',g(H18,S(SU.OH,J8,.5)))+g(H18,hache())); cl+=g(T1,SU.fer(H18,1)); de+=g(T1,SU.fer(H18))
    return T_(*sec,s),TOUTC(NN)+T_(*sec,cl),TOUTC(NN)+T_(*sec,de)
K14=porte14(C12(35.36),35.36)[1]
AA.fond15=lambda: piece_(1)+battant(0)[0]                      # derrière la porte, déjà la même pièce
def entre3(t):
    """14 → 15 : la chaîne casse, on entre d'un pas ; elle recule devant nous."""
    E=escalier(t); z=sm(35.36,35.86,t)
    if z<=0: return E
    c=C12(t); a,b,c_,d=rect_porte(c); K=math.exp(z*math.log(3.2)); mx,my=(a+c_)/2,(b+d)/2; q=lambda s: pose(mix(mx,540,z),mix(my,640,z),K,mx,my,s); bd=lambda u,v: (mix(mx,540,z)+K*(u-mx),mix(my,640,z)+K*(v-my)); x0,y0=bd(a,b); x1,y1=bd(c_,d)
    F=mix(474,770,max(0,(leaf(t)-.62)/.38)); xf=x0+(x1-x0)*(F-20-286)/514; T=poly([(x0,y0),(xf,y0),(xf,y1),(x0,y1)]); pi=lambda s: pose(mix((x0+x1)/2,540,z),mix(y1-60,680,z),mix(.62,1,z),540,mix(1140,680,z),s)
    H=hache3(t); m=pi(piece_(1)+battant(0)[0]); s=q(E[0])+clip(T,m+elle3(t,z)); li=p(T,BL); hs=g('scale(1)',g(H,hache())) if H else ''; bi=clip(T,pi(T_(0,-1700*(1-z),OMBR)))
    return s+hs,q(E[1])+li+bi+(SU.fer(H,1) if H else ''),q(E[2])+li+(SU.fer(H) if H else '')
# ================================================================ 19 : la fuite, une vraie caméra
HZ=640.; BQ=860.                                                 # l'horizon ; le pied de la grille
@functools.lru_cache(None)
def loin19():
    R=random.Random(6); sx,sy=690,430; v=bloc(-500,-500,2200,1200,J3,a=0)+ciel_(sx,sy,190).replace('x="-20" y="-20" width="1140"','x="-500" y="-500" width="2200"')
    for x,y,w in ((250,250,420),(960,190,300)): v+=S([(x-w/2,y,1),(x-w*.1,y-13),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+9),(x-w*.25,y+6)],J0,.8)
    hz=HZ; v+=toits(range(-400,1560,62),hz-14,(26,100),62,RD,R)+fleche(940,hz-20,250,13,RD)+toits(range(-400,1560,78),hz-6,(10,46),78,RS,R)+isaac(352,hz-8,1.1,J7,J2,J4)+fleche(110,hz,300,14,J7)+fleche(1010,hz,250,12,J7)+toits(range(-400,1560,96),hz+4,(8,38),96,J8,R,J1)+bloc(-500,hz-2,2200,22,J8,a=0)+tr(f'M-500 {hz+19}H1700',J3,4)
    return v+T_(0,0,g('translate(-500 0) scale(2 1)',eau(hz+20,595,75,R,26,900)))
def quai19(d):
    """Le quai : la grille, les dalles, les réverbères. Une seule règle : ce qui touche le sol à la hauteur y défile à la vitesse (y - horizon)."""
    k=lambda y: (y-HZ)/(BQ-HZ); X=lambda x,y: 540+(x-540-d)*k(y); s=bloc(-500,BQ,2200,1400,J8,a=0); R0=lambda i,j: random.Random(i*977+j*13+5)
    zs=[1/(1+.0)]; Y=[]; z=1.
    while z>.24: Y.append(HZ+(BQ-HZ)/z); z*=.86
    for j,(y0,y1) in enumerate(zip(Y,Y[1:])):
        w=150.; x0=540+d-560/k(y0)*1.2; i0=math.floor(x0/w)-2; i1=math.ceil((540+d+560/k(y0)*1.2)/w)+2
        for i in range(i0,i1):
            a=(i+.5*(j%2))*w; r=R0(i,j); q=[(X(a+3,y0),y0+2),(X(a+w-3,y0),y0+2),(X(a+w-3,y1),y1-3),(X(a+3,y1),y1-3)]
            if max(p_[0] for p_ in q)<-80 or min(p_[0] for p_ in q)>1160: continue
            s+=D(q,r.choice((J3,J4,J4,J5))); u=r.uniform(.15,.5); v=r.uniform(.3,.7); ym=mix(y0,y1,v); s+=trait(X(a+w*u,ym),ym,X(a+w*(u+.35),ym),ym+1,2+1.2*k(y0),J5,r)
    s+=bloc(-500,BQ,2200,20,J8,a=0); g0=math.floor((d-260)/58)-1
    for i in range(g0,g0+34): x=X(i*58,BQ); s+=tr(f'M{x:.1f} {BQ-150}V{BQ+6}',J8,11)+tr(f'M{x:.1f} {BQ-128}q22 26 0 52q-22 -26 0 -52',J8,6)
    s+=bloc(-500,BQ-168,2200,26,J8,a=0)+tr(f'M-500 {BQ-168}H1700',J3,4); L0=L1=''
    for x0 in (180,900,1620,2340):
        y=1130.; x=X(x0,y); G_=lambda q_: g(f'translate({x:.1f} {y:.1f})',q_)
        if not -620<x<1700: continue
        vit=poly([(-46,-792),(-78,-968),(78,-968),(46,-792)]); ox=(x-690)/(y-HZ)*1.0; om=D([(-16,-4),(16,-4),(16*2.2+ox*420,420),(-16*2.2+ox*420,420)],J8,.75)
        s+=G_(om+D([(-15,0),(15,0),(11,-790),(-11,-790)],J8)+D([(-36,14),(36,14),(26,-150),(-26,-150)],J8)+el(0,-180,26,10,J8)+el(0,-470,20,8,J8)+D([(-60,-782),(60,-782),(96,-984),(-96,-984)],J8)+p(vit,J1)+el(0,-866,34,58,J0)+tr('M-24 -968L-14 -792M24 -968L14 -792',J8,7)+D([(-142,-980),(0,-1074),(142,-980)],J8)+el(0,-1086,12,14,J8)); L0+=G_(p(vit,BL)+el(0,36,300,84,BL)); L1+=G_(el(0,-866,250,250,BL)+el(0,50,600,190,BL))
    return s,L0,L1
def fuite3(t):
    u=t-T19; d=720*u; ph=2*math.pi*1.45*u; dy=15*(1-math.cos(2*ph))/2*1.6; dx=9*math.sin(ph); rol=-7.5+1.3*math.sin(ph); T=lambda q: g(f'translate({dx:.2f} {dy:.2f}) rotate({rol:.2f} 540 760) translate(540 680) scale(1.14) translate(-540 -680)',q); lo=lambda q: T_(-34*u,0,q)
    q,L0,L1=quai19(d); sx,sy=690,430
    eau_=lambda f: clip(rect(-600,HZ+20,1800,BQ-150),f); cl=lo(O(sx,sy,192)+Z((sx-90,HZ+20),(sx+90,HZ+20),(sx+130,BQ),(sx-130,BQ)))+Z((-600,BQ-141),(1800,BQ-141),(1800,3000),(-600,3000)).replace(BL,NN)*0+L0; de=lo(O(sx,sy,372)+R4_(-600,HZ+20,2400,BQ-HZ))+L1
    return T(lo(loin19())+q),T(cl),T(de)
R4_=SU.R4
Z_=lambda *P: poly(P)
def plan1920b(t):
    """18 → 19 : on sort par la porte. Le rouge de la porte baisse par le haut, remonte par le bas : c'est le fleuve."""
    F=[TOUTC(NN if i else J8)+q for i,q in enumerate(fuite3(t))]
    if t<41.98:
        a=[avance4(t,q) for q in chambre3(t)]; z=sm(41.30,41.84,t); K=math.exp(2.32*z); Q=lambda s: pose(mix(500,540,z),mix(340,680,z),K,500,340,s); a=[Q(s) for s in a]; w=sm(41.44,41.96,t)
        if w<=0: return a
        L=lambda y: [(-900,y+190),(2000,y-192)]; T_h=chemin_(np.array([(-900,-3000),(2000,-3000)]+L(mix(-330,742,w))[::-1])); T_b=chemin_(np.array(L(mix(1720,746,w))+[(2000,4000),(-900,4000)])); O_=lambda q,t: Q(avance4(t,clip(Z_((408,248),(671,248),(671,872),(408,872)),q))); d_=lambda q: g(f'translate(540 560) scale({1/pu4(t):.6f}) translate(-540 -560) translate(500 340) scale({1/K:.6f}) translate({-mix(500,540,z):.3f} {-mix(340,680,z):.3f})',q)
        return [a[i]+O_(d_(clip(T_h,F[i])+clip(T_b,F[i])),t) for i in range(3)]
    e=TH.avance(T20,43.26,t,.25,.5)
    if e<=0: return F
    A=plan20(t); x=1130*(1-e)
    if e>=1: return A
    return [clip(rect(-900,-900,x,2300),F[i])+T_(x,0,clip(rect(0,-20,1200,1400),A[i])) for i in range(3)]
exec(open(Path(__file__).with_name('acte3_suite.py')).read())
for f_ in ('acte3_retouches.py','acte4.py','acte4_fin.py','acte5.py','acte6.py','acte7.py','acte8.py','acte9.py','acte10.py','acte11.py','acte12.py','acte13.py','acte14.py','acte15.py'): exec(open(Path(__file__).with_name(f_)).read())
# ================================================================ tout
def scene3(t):
    if TV0<=t<TV1: return manteau4(t)
    if 33.6<=t<TROOM: return porte3(t)
    if TROOM<=t<41.28: return [avance4(t,q) for q in chambre3(t)]
    if 41.28<=t<T20C: return plan1920b(t)
    if T20C<=t<T20D: return quai_cour(t)
    if t>=63.70: return fin4(t)
    if t>=46.08: return suite3(t)
    return sceneA(t)
def image3(t): return flou_fievre(rend_nuit(None,*scene3(t)),t)
def une3(i): cv2.imwrite(f'{SOA}/{i:04}.jpg',cv2.cvtColor(image3(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite3(t):
    try: return t,cv2.resize(image3(t),(324,408),interpolation=cv2.INTER_AREA)
    except Exception as e:
        import traceback; print(t,traceback.format_exc()[-500:]); return t,np.zeros((408,324,3),'uint8')
if __name__=='__main__':
    import concurrent.futures as futurs
    with futurs.ProcessPoolExecutor(2) as ex:
        if ARGS_ACTE3[0]=='planche':
            pas,a,b=map(float,ARGS_ACTE3[1:4]); c_=int(ARGS_ACTE3[4]) if len(ARGS_ACTE3)>4 else 8; I=[]
            for t,im_ in ex.map(petite3,[a+pas*i for i in range(int((b-a)/pas+.001)+1)]): im_=im_.copy(); cv2.putText(im_,f'{t:.2f}',(6,24),0,.7,(255,255,255),2,cv2.LINE_AA); I.append(im_)
            while len(I)%c_: I.append(I[0]*0)
            cv2.imwrite(ARGS_ACTE3[5] if len(ARGS_ACTE3)>5 else '/tmp/s.jpg',cv2.cvtColor(np.vstack([np.hstack(I[i:i+c_]) for i in range(0,len(I),c_)]),cv2.COLOR_RGB2BGR))
        else: a,b=float(ARGS_ACTE3[1]),float(ARGS_ACTE3[2]); list(ex.map(une3,range(round(a*15),round(b*15)),chunksize=2))
