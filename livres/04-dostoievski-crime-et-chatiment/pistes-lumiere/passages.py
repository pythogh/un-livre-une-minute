"""Crime et Châtiment, plans 1 à 4 animés (compositions de couchant.py), calés sur la voix. Caméra FIXE : le soleil et la ligne d'eau ne bougent jamais ; le décor se transforme autour.
    python3 passages.py planche [pas] [debut fin]      python3 passages.py rendre [debut fin]
LUI aussi est l'élément commun : à gauche, à la même place et à la même taille du plan 1 au plan 4. Il fait un pas, il se retourne ; tout se construit autour de lui.
1 → 2 : le mur entier (fenêtre, rideaux, appui) s'enfonce derrière le plancher ; le plancher se retire et devient sa langue de terre ; le tapis rouge devient le chemin du soleil sur l'eau, la vieille s'y enfonce, les pièces en sortent, du fond jusqu'à nous.
2 → 3 : la terre regagne l'eau, les arbres poussent autour de lui, les pièces deviennent des feuilles.
3 → 4 : les arbres rentrent en terre, la terre prend la forme de la rive, la ville se lève. 4 → 5 : theorie.py."""
import sys; ARG4=sys.argv[1:]; sys.argv=['x']
from glissade import *
import glissade as GL
FIN4=11.1; SO4=Path(B)/'out/crime-passages'
E_=lambda a,b,t: sort(a,b,t)
def doux(a,b,t): u=max(0.,min(1.,(t-a)/(b-a))); return 1-(1-u)**3                       # arrive en douceur
def part_(a,b,t): u=max(0.,min(1.,(t-a)/(b-a))); return u*u*(1.6-.6*u)                   # part doucement, puis file
def mel(P,Q,e): return [mix(a,b,e) for a,b in zip(P,Q)]
# ------------------------------------------------ l'horizon : des collines, puis des toits rouges, puis la ville
@functools.lru_cache(None)
def collines(): return S([(-20,714,1),(150,702),(330,722),(520,736),(720,730),(900,712),(1100,722,1),(1100,770,1),(-20,770,1)],RS)
@functools.lru_cache(None)
def toits3(): R=random.Random(21); return toits(range(-20,1120,64),764,(14,52),64,RD,R)+fleche(300,764,190,10,RD)
def horizon(t):
    a=doux(4.1,5.1,t); b=E_(7.15,7.9,t); c=doux(7.45,8.75,t); s=T_(0,60*E_(7.2,8.,t),collines())
    if 0<a and b<1: s+=T_(0,84*(1-a)+250*b,toits3())
    if c>0: s+=T_(0,460*(1-c),FL560+ville4(t)['ville']+bloc(-20,755,1140,460,J8,a=0))
    return clip(rect(-20,-60,1100,762),s)
# ------------------------------------------------ les pièces : elles sortent de l'eau, du fond jusqu'au premier plan
@functools.lru_cache(None)
def tresor():
    R=random.Random(9); o=[]
    for i in range(190):
        u=R.random()**.86; y=784+u*590; c_=mix(SX,646,u); w=62+190*u; x=c_+max(-1.05,min(1.05,R.gauss(0,.44)))*w; o.append((y,x,u,abs(x-c_)/w,R.random(),i))
    return sorted(o)
def piece4(x,y,r,c,f,cache=0.):
    """Une pièce : f=1 debout, face à nous ; f=.42 à plat sur l'eau. cache : la part encore sous l'eau."""
    ry=r*f; e=r*.20*(1-.55*f); s=el(x,y+e,r,ry,J5)+el(x,y,r,ry,c)+el(x,y,r*.72,ry*.72,'none',J3,max(1.3,r*.11))+el(x-r*.08,y-ry*.08,r*.24,ry*.24,J3)
    return s
def ronds(t):
    """Là où elle s'est enfoncée, l'eau fait des ronds."""
    s=''
    for k in range(4):
        d=(t-1.72-.2*k)/1.1
        if 0<d<1: s+=el(XV,YV+4,40+190*d,(40+190*d)*.2,'none',J1 if k%2 else J0,max(.6,5*(1-d)))
    return s
def pieces4(t):
    s=ronds(t)
    for y,x,u,e,q,i in tresor():
        a=2.08+1.34*u**.85+.36*(q-.3); d=t-a
        if d<0 or t>5.6: continue
        r=7+21*u; c=J0 if e<.32 else J1 if e<.62 else J2; f_=.42; b=2.2*u*math.sin(2.1*t+i)
        if d<.62:                                                # elle perce l'eau, monte debout, puis se couche
            m=doux(0,.30,d); k=E_(.26,.60,d); f=mix(1.,f_,k)+.10*math.sin(math.pi*k); yc=mix(mix(y+r*1.1,y-r*.95,m),y,k)
            s+=el(x,y+2,r*(1.1+1.5*d/.62),r*.42*(1.1+1.5*d/.62),'none',J1,max(1.2,3.4*(1-d/.62)*(.4+u)))
            s+=clip(rect(x-60,y-200,x+60,y+r*.42*k+3),piece4(x,yc,r,c,f))
        else: s+=el(x+2,y+b+r*.30,r*1.04,r*.40,J8,op=.5)+piece4(x,y+b,r,c,f_)
    return s
# ------------------------------------------------ la terre : une langue noire, puis tout le sol du bois, puis la rive du 4
YB2=50.; BX=[-20,120,300,440,520]; BH=[826,800,806,838,876]
B4X=[-20,120,300,470,640,860,1100]; B4Y=[1030,1040,1084,1176,1282,1340,1352]
YS=830.
def lisse4(x): return sum(float(np.interp(x+d,B4X,B4Y)) for d in range(-60,61,15))/9
def terre(t):
    """(le dessus, le dessous). Le plancher de la chambre (r), la langue de terre du 2, le sol du bois (e), la rive du 4 (q)."""
    r=1-E_(1.58,2.25,t); e=max(E_(3.85,4.7,t),r); pte=mix(520,1330,e); H_=[];L_=[]; N=56; b2=1012
    for i in range(N+1):
        x=-20+1125*i/N
        if x>pte: break
        v=max(0,pte-x); s_=min(1,v/250)**.62; h2=float(np.interp(x,BX+[1100],BH+[850]))+YB2+34; bb=b2+6*math.sin(x*.012)
        h3=SOLY if t<2.4 else YS+22+3*math.sin(x*.03); mid=970; haut=mix(mid,mix(h2,h3,e),s_); bas=mix(mid,mix(bb,1430,max(E_(4.0,4.75,t),1-E_(1.55,2.15,t))),s_)
        haut=mix(haut,lisse4(x),qrive(x,t)); H_.append((x,haut)); L_.append((x,bas))
    if pte<1100: H_.append((pte,970))
    return H_,L_
def qrive(x,t): z=1-x/1100; return E_(7.22+.35*z,8.05+.45*z,t)
SOLY=872.
@functools.lru_cache(None)
def brins():
    R=random.Random(33); L=ville4(11.)['rive']; o=[(R.uniform(-15,1095),R.uniform(22,74),R.uniform(-24,28),R.random()<.76,R.random()) for _ in range(190)]
    f=[(float(m[1]),float(m[2]),m[0]) for m in re.finditer(r'<path d="M(-?[\d.]+) (-?[\d.]+)Q[^"]*Q[^"]*Z"[^>]*/>',L)]; return o,f
@functools.lru_cache(None)
def plancher():
    """Le parquet de sa chambre, et le tapis rouge : exactement la place du chemin de lumière."""
    R=random.Random(5); s=bloc(-20,SOLY-10,1140,600,J6,a=0); T_z=trap4(0.); fx=lambda a,y: SX+(a-SX)*(y-690)/(SOLY-690)
    for i in range(-14,19):
        a=SX+(i-3)*62; s+=tr(f'M{fx(a,SOLY):.0f} {SOLY}L{fx(a,1420):.0f} 1420',J8,3.4)
        for _ in range(2): y=R.uniform(SOLY+14,1330); s+=trait(fx(a+R.uniform(10,50),y),y,fx(a+R.uniform(10,50),y)+3,y+R.uniform(26,60),3,J7,R)
    q=lambda u,y: mix(np.interp(y,[761,1400],[T_z[0][0],T_z[3][0]]),np.interp(y,[761,1400],[T_z[1][0],T_z[2][0]]),u)
    P=lambda a,b,c: D([(q(a,SOLY-8),SOLY-8),(q(b,SOLY-8),SOLY-8),(q(b,1420),1420),(q(a,1420),1420)],c)
    s+=P(-.02,1.02,RS)+P(0,1,RD)+P(.05,.075,J2)+P(.925,.95,J2)
    for j in range(9): y=SOLY+22+(j**1.55)*15; k=(y-690)/300; m=q(.5,y); s+=D([(m,y-15*k),(m+52*k,y),(m,y+15*k),(m-52*k,y)],RS)+D([(m,y-7*k),(m+24*k,y),(m,y+7*k),(m-24*k,y)],J3)
    return s
def sol4(t):
    T4=terre(t)
    if not T4: return '','',None
    H_,L_=T4; d=poly(H_+L_[::-1]); X=[a for a,_ in H_]; Y=[b for _,b in H_]; ry=lambda x: float(np.interp(x,X,Y)); o,f=brins(); s=''
    e=E_(4.15,4.95,t)*(1-E_(7.0,7.65,t)); r=1-E_(1.62,2.2,t); fin=E_(8.1,8.9,t)
    s+=clip(rect(-30,-60,1110,1420),T_(0,-6,p(d,J3)))+p(d,NR)
    if e>0: s+=clip(d,bloc(-20,700,1140,760,RS,op=e,a=0)+g('scale(1)',D(trap4(t),RD),e))
    if r>0: s+=clip(d,g('scale(1)',plancher(),r))
    for x,h,dd,n_,q in o:
        if x>X[-1]-14: continue
        k=min(1,(X[-1]-x)/120)*(1-fin)*E_(1.85+.4*q,2.25+.4*q,t)
        if k<.05: continue
        y=ry(x)+9; h=h*k; w=2.4*math.sin(1.7*t+x*.012); s+=p(f'M{x-3:.1f} {y:.1f}Q{x+dd*.2:.1f} {y-h*.6:.1f} {x+dd*k+w:.1f} {y-h:.1f}Q{x+dd*.2+5:.1f} {y-h*.55:.1f} {x+4:.1f} {y:.1f}Z',NR if n_ else J3)
    s0=s
    if fin>0:
        for x,y,z in f: s+=g(f'translate(0 {y*(1-fin):.2f}) scale(1 {fin:.4f})',z) if fin<1 else z
    return s,noir(clip(rect(-30,-60,1110,1420),T_(0,-6,p(d,J3)))+s[s.rindex(p(d,NR))+len(p(d,NR)):] if e<=0 else p(d,NN))+p(d,NN),d
def trap4(t):
    """Le chemin de lumière, sous le soleil. Dans le bois, il s'élargit jusqu'à lui."""
    e=E_(4.0,5.0,t)-E_(7.0,7.9,t); return [(mix(600,170,e),761),(mix(824,858,e),761),(mix(960,930,e),1400),(mix(470,-420,e),1400)]
# ------------------------------------------------ les arbres poussent de terre
ARBRES=((132,66,1,3.98),(404,74,1,4.08),(20,84,0,4.25),(-52,60,1,4.5),(508,42,0,4.42),(596,36,0,4.24),(818,46,0,4.18),(930,70,1,4.36),(1034,54,0,4.56),(1108,62,1,4.48))
def base(w): return min(1005,770+70+1.5*w)
def pousse4(x,w,t,t0):
    """(la hauteur, 0 à 1) : il monte vite, puis ralentit ; à la fin il rentre en terre."""
    i=abs(x-540)/540; return doux(t0,t0+.95,t)*(1-part_(6.80+.22*(1-x/1100),7.36+.22*(1-x/1100),t))
def arbre(x,w,br,h,t,n):
    if h<=.004: return ''
    b=base(w); R=random.Random(int(x)+5000); d=R.uniform(-14,14); top=b-(b+140)*h; P=[];Q=[]; mince=230+160*(1-h)
    for i in range(13):
        u=i/12; y=mix(b-26,top,u); l=w*.40*(1-.13*u)*min(1,(y-top)/mince+.02)**.7; m=x+d*u*h+(1-h)*14*math.sin(3*u+x)*u; P.append((m-l,y)); Q.append((m+l,y))
    f=min(1,h*4); s=S([(x-w*.40-w*.52*f,b+9,1),(x-w*.40-w*.17*f,b-18)]+P+[(x+d*h+(1-h)*14*math.sin(3+x),top-6)]+Q[::-1]+[(x+w*.40+w*.17*f,b-18),(x+w*.40+w*.52*f,b+9,1)],J8,n=3)
    if h<.985:
        xt=x+d*h+(1-h)*14*math.sin(3+x); z=min(1,h*3)*(1-E_(.8,.985,h))
        for j in range(7): sg=1 if j%2 else -1; yy=top+4+j*21*z; an=sg*(34+7*j); l=(46+5*j)*z; s+=g(f'translate({xt+sg*(2+j*1.6):.1f} {yy:.1f}) rotate({an+6*math.sin(5*t+j):.1f})',S([(0,0,1),(-l*.17,-l*.5),(0,-l,1),(l*.17,-l*.5)],J8))
    v=E_(.86,1.,h)
    if v>0:
        o=1.1*math.sin(1.1*t+x)
        if br: s+=g(f'translate({x+w*.25:.1f} 130) scale({v:.4f}) translate({-x-w*.25:.1f} -130)',S([(x-6+w*.2,158,1),(x+60,76),(x+150,22),(x+190,-30,1),(x+150,-30,1),(x+70,44),(x-2+w*.2,112,1)],J8))
        for j,(a,b_,c,e_) in enumerate(((-30,-70,-90,R.uniform(180,360)),(50,120,130,R.uniform(130,300)))):
            if j==0 or br: s+=g(f'translate(0 {-430*(1-v):.1f}) rotate({o:.3f} {x+a} -60)',branche((x+a,-60,x+b_,70,x+c,e_),random.Random(int(x)+7000+j),NR,J3))
    k=min(1,max(0,h-.05)*2.8)
    for j in range(8 if k>.02 else 0): a,hh=R.uniform(-w*.95,w*.95),R.uniform(20,54)*k; s+=p(f'M{x+a-3:.0f} {b+12:.0f}Q{x+a*1.1:.0f} {b-hh*.5:.0f} {x+a*1.3+hh*.1:.0f} {b-hh:.0f}Q{x+a*1.1+5:.0f} {b-hh*.5:.0f} {x+a+4:.0f} {b+12:.0f}Z',NR if j%4 else J3)
    return s
def ombre_arbre(x,w,h,t):
    b=base(w); L=(1430-b)*min(1,h*1.15); fu=lambda a: a+(a-SX)*L/430
    return D([(x-w*.42,b),(x+w*.42,b),(fu(x+w*.55),b+L),(fu(x-w*.55),b+L)],J8,.9) if h>.02 else ''
@functools.lru_cache(None)
def feuilles():
    R=random.Random(12); o=[]
    for y,x,u,e,q,i in tresor():
        if y>880 and R.random()<.30: o.append((x,R.uniform(-60,60)*u,y,u,R.uniform(-40,40),R.choice((J1,J2,J0)),q))
    return o
def bois4(t,d):
    """(au sol, les troncs)"""
    if t<3.9 or t>8.1 or not d: return '',''
    L=[(x,w,br,pousse4(x,w,t,t0)) for x,w,br,t0 in ARBRES]; a=''.join(ombre_arbre(x,w,h,t) for x,w,br,h in L)
    R=random.Random(8); v=E_(4.5,5.1,t)*(1-E_(6.9,7.5,t))
    if v>0:
        for i in range(110): y=YS+16+560*R.random(); x=R.uniform(-20,1080); u=(y-YS)/560; z=trait(x,y,x+R.uniform(20,90)*(.5+u)*v,y+R.uniform(-3,3),(2+3*u)*v,R.choice((J8,RD,RS)),random.Random(i)); a+=z
    for x,dx,y,u,an,c,q in feuilles():
        k=E_(4.05+.5*(x/1080),4.75+.5*(x/1080),t)*(1-E_(7.0+.3*q,7.5+.3*q,t)); r=7+21*u
        if t<4.9 and k<.3: a+=piece4(x+dx*k,y,r*(1-.3*k),c,.42); continue
        if k<=0: continue
        x+=dx*(k if t<6 else 1); l=mix(r,11+13*u,min(1,k)) if t<6 else (11+13*u)*k; h_=mix(r*.42,4+3.4*u,k) if t<6 else (4+3.4*u)*k
        a+=g(f'translate({x:.1f} {y:.1f}) rotate({an*k:.1f})',S([(-l,0,1),(-l*.3,-h_),(l,0,1),(l*.3,h_)],c) if k>.35 or t>6 else el(0,0,l,h_,c))
    return clip(d,a),''.join(arbre(x,w,br,h,t,i) for i,(x,w,br,h) in enumerate(sorted(L,key=lambda q:base(q[1]))))
# ------------------------------------------------ lui : un seul homme, qu'on suit
XL,YL,KL=262.,945.,2.15                                          # LUI : une seule place, une seule taille, du plan 1 au plan 4
XV,YV,KV=664.,962.,2.06                                          # la vieille, sur le tapis, devant le soleil
def tourne(t):
    """Vers où il regarde : elle (90) ; puis il se détourne de l'or (-30) ; dans le bois, il se tourne vers le soleil (0)."""
    return mix(90,-30,E_(1.25,1.95,t))+30*E_(5.2,6.0,t)
def pose4(t):
    c=.5*E_(.05,.95,t); x=XL-(.5-c)*82*KL; m=E_(-.2,.12,t)*(1-E_(.6,1.0,t)); y=mix(YL,RD_(XL)+4,qrive(XL,t)); return x,y,(.29-.5+c)%1,m
def lui4(t):
    x,y,cy,m=pose4(t); yw=tourne(t); s_=math.sin(math.radians(yw)); b=1+.004*math.sin(2.0*t); tete=5+2.*math.sin(.9*t)
    H=(g(f'translate({-10.5*s_:.2f} -84) rotate({9*s_:.2f}) scale({-1.12*s_:.4f} 1.12)',hache()) if abs(s_)>.03 and t<2.2 else '')+g(f'scale(1 {b:.5f})',homme(yw,5,cycle=cy,m=m,tete=tete)); rf=''
    if 1.5<t<4.8:                                              # son reflet, coiffé : l'eau le découvre en remontant jusqu'à lui
        bi=re.sub(r'stroke="#cfa63f"','stroke="none"',homme(yw,4)+g(f'scale({mix(1,.62,min(1,abs(yw)/90)):.3f} 1)',bicorne(k=.082)))
        q=au(XL,YL+82,1.,g(f'scale({KL} {-KL})',bi))
        for i in range(12): y0=1000+i*30; rf+=g(f'translate({(1.4+.8*i)*math.sin(1.9*t+i*.95):.2f} 0)',clip(rect(-80,y0,620,y0+30.6),q))
        R=random.Random(4)
        for i,(yy,w) in enumerate(((1078,60),(1130,86),(1180,54),(1226,74),(1262,44))): a_=XL+R.uniform(-40,40)+9*math.sin(1.6*t+i*2); rf+=trait(a_-w,yy,a_+w,yy+2,4.6,RD,R)
    z=(RD_(282)-RD_(242))/40*qrive(XL,t); o=E_(4.5,5.0,t)*(1-E_(7.0,7.5,t))
    om=au(x,y,KL,ombre(yaw=yw,haut=22,vers=(-.62,-1),long=1.35,op=.85*o)) if o>0 else ''
    return rf,om+g(f'matrix(1 {z:.4f} 0 1 {x:.2f} {y:.2f}) scale({KL})',H),''
def homme4(t): return lui4(t)[1]
def vieille(t):
    """Elle regarde le soir. Le tapis devient l'eau rouge : elle s'y enfonce, droite."""
    if t>2.25: return ''
    d=330*part_(1.52,2.2,t); w=.5*math.sin(1.6*t); return clip(rect(300,300,1080,YV+3),au(XV,YV+d,KV,g(f'rotate({w:.3f})',usuriere_(38,0,rouge='rgb(200,24,44)'))))
# ------------------------------------------------ la chambre : les rideaux s'ouvrent, tout le reste s'enfonce avec eux deux
MURB=SOLY+4                                                     # le bas du mur : là où il touche le plancher
@functools.lru_cache(None)
def mur1():
    """Le mur du fond, d'un seul tenant : la fenêtre, son appui, le lambris, la plinthe, le géranium posé sur l'appui."""
    b=800; s=bloc(-40,-60,200,b+260,J7,a=0)+bloc(926,-60,240,b+260,J7,a=0)+bloc(-40,b,1200,MURB-b+4,J7,a=0)
    s+=bloc(150,-60,20,b+60,J8,a=0)+bloc(910,-60,20,b+60,J8,a=0)+bloc(452,-60,13,b+60,J8,a=0)+bloc(150,560,310,11,J8,a=0)+bloc(120,b-8,840,20,J5,a=0)+tr(f'M120 {b-8}H960',J1,4)+bloc(-40,MURB-12,1200,16,J8,a=0)
    for x in range(200,900,100): s+=bloc(x,b+22,74,MURB-b-44,J8,a=0)+bloc(x+4,b+26,66,MURB-b-52,J6,a=0)
    return s+geranium(388,b-8,.62,random.Random(5))
HAUT1=lambda: bloc(-40,-150,1200,104,J7,a=0)+bloc(-40,-158,1200,14,J8,a=0)+bloc(-40,-56,1200,12,J8,a=0)      # la corniche, devant le haut des rideaux
def rideau1(t,sg): a=.5*math.sin(1.5*t+sg); x=0 if sg<0 else 1080; return g(f'translate({x} -40) skewX({a:.3f}) scale(1 .775) translate({-x} 40)',rideau(sg))
def chambre4(t):
    """Tout le mur descend d'un bloc derrière le plancher ; rien ne se détache."""
    if t>1.67: return '','',''
    d=1080*part_(1.02,1.66,t); C_=lambda s: clip(rect(-30,-80,1110,MURB),T_(0,d,s)); m=mur1(); r=rideau1(t,-1)+rideau1(t,1)+HAUT1()
    return C_(m+r),C_(noir(m)+noir(r)),C_(blanc(m)+blanc(r))
def eclats4(t):
    """Les éclats du soleil sur l'eau : les mêmes du plan 1 au plan 4 ; plus discrets quand l'or est là."""
    k=1-.55*(E_(2.0,2.8,t)-E_(4.6,5.0,t)); s=''; _,B_=OU._lames()
    for a,x,w,i in sorted(B_):
        if 6<a<650: v=a/640; l=180*(1+.8*v); W=180*w*k; h=(2.4+7.6*v)*mix(.7,1,k); X=712+x*l+(5+13*v)*math.sin(1.5*t+i*2.1); y=YH+a; q=abs(x); s+=S([(X-W,y),(X-W*.3,y-h),(X+W,y),(X+W*.3,y+h)],J0 if q<.30 else J1 if q<.5 else J2)
    return s
def mer(t):
    s=bloc(-20,762,1140,700,RD,a=0)+D([(-20,762),(1100,762),(1100,826),(-20,845)],RS); A_,_=OU._lames()
    for a,x,w,gr in A_:
        if 6<a<650: v=a/640; w=w*(.35+.95*v); X=AX+x+(2+8*v)*math.sin(1.25*t+gr); X=(X+260)%1600-260; y=YH+a; s+=trait(X-w/2,y,X+w/2,y+(gr%7-3)*.6*v,2+3.8*v,J8,random.Random(gr))
    return s+eclats4(t)
def scene4(t):
    L=ville4(t); lig=tr('M-20 761H1100',J3,4); s=L['ciel']+L['nuages']+horizon(t)+lig+mer(t)+L['oiseaux']
    cl=O(SX,SY,216)+Z(*trap4(t)); de=O(SX,SY,418+900*(1-E_(1.25,2.3,t)))+Z((-20,761),(1100,761),(1100,1400),(-20,1400))
    s+=pieces4(t); a,b,c=chambre4(t)
    s+=T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6)),3.4*math.sin(1.9*t),L['barque']) if t>7.55 else ''
    rf,la,_=lui4(t); so,no,d=sol4(t); au_,tr_=bois4(t,d); fe=T_(0,-520*(1-doux(1.75,2.75,t)),L['saule']) if t>1.75 else ''
    s+=rf+fe+a+so+au_+vieille(t)+la+tr_; cl+=b; de+=c
    e=E_(4.15,4.95,t)*(1-E_(7.0,7.65,t)); r=1-E_(1.62,2.2,t); cl+=g('scale(1)',no,1-max(e,r))
    return s,cl,de
def image4(t): return rend_nuit(None,*scene4(t))
def une4(i): cv2.imwrite(f'{SO4}/{i:04}.jpg',cv2.cvtColor(image4(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite4(t): return t,cv2.resize(image4(t),(324,408),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex:
        if ARG4[0]=='planche':
            pas=float(ARG4[1]) if len(ARG4)>1 else .3; a,b=(float(ARG4[2]),float(ARG4[3])) if len(ARG4)>3 else (0,FIN4); I=list(ex.map(petite4,[a+pas*i for i in range(int((b-a)/pas+.001)+1)])); c_=8
            o=np.full((-(-len(I)//c_)*410,c_*326,3),255,'uint8')
            for i,(t,im) in enumerate(I): x,y=i%c_*326,i//c_*410; o[y:y+408,x:x+324]=im; cv2.putText(o,f'{t:.2f}',(x+6,y+24),0,.7,(255,255,255),2,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.jpg',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SO4.mkdir(parents=True,exist_ok=True); a,b=(float(ARG4[1]),float(ARG4[2])) if len(ARG4)>2 else (0,FIN4); list(ex.map(une4,range(round(a*15),round(b*15)),chunksize=3))
