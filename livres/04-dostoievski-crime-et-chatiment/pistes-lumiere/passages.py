"""Crime et Châtiment, plans 1 à 4 animés (compositions de couchant.py), calés sur la voix. Caméra FIXE : le soleil et la ligne d'eau ne bougent jamais ; le décor se transforme autour.
    python3 passages.py planche [pas] [debut fin]      python3 passages.py rendre [debut fin]
1 → 2 : la chambre s'enfonce, les rideaux s'ouvrent ; le même fleuve était derrière la fenêtre ; une langue de terre s'avance, il arrive dessus ; les pièces sortent de l'eau, du fond jusqu'à nous.
2 → 3 : la terre gagne sur l'eau ; les arbres poussent, le premier le cache ; les pièces deviennent des feuilles.
3 → 4 : les arbres rentrent en terre, l'eau revient par la droite, la ville se lève ; lui marche jusqu'à la rive : il n'a pas quitté l'image."""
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
def pieces4(t):
    s=''
    for y,x,u,e,q,i in tresor():
        a=1.62+1.72*u**.85+.42*(q-.3); d=t-a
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
    """(le dessus, le dessous) : deux suites de points, de gauche à droite."""
    pte=mix(-90,520,doux(1.55,2.75,t)); e=E_(3.85,4.75,t); pte=mix(pte,1330,E_(3.85,4.65,t)); H_=[];L_=[]
    N=56
    for i in range(N+1):
        x=-20+(1125)*i/N
        if x>pte: break
        v=max(0,pte-x); s_=min(1,v/250)**.62; h2=float(np.interp(x,BX+[1100],BH+[850]))+YB2+14*(1-s_); b2=930+YB2-4+6*math.sin(x*.012)
        h3=YS+3*math.sin(x*.03); hx=mix(h2,h3,e); mid=930+YB2-34; haut=mix(mid,hx,s_); bas=mix(mid,mix(b2,1430,E_(4.0,4.8,t)),s_)
        r=1-x/1100; q=E_(7.22+.5*r,8.0+.45*r,t); haut=mix(haut,lisse4(x),q)              # l'eau revient par la droite
        H_.append((x,haut)); L_.append((x,bas))
    if len(H_)<2: return None
    if pte<1100: H_.append((pte,930+YB2-34))
    return H_,L_
@functools.lru_cache(None)
def brins():
    R=random.Random(33); L=ville4(11.)['rive']; o=[(R.uniform(-15,1095),R.uniform(22,74),R.uniform(-24,28),R.random()<.76,R.random()) for _ in range(190)]
    f=[(float(m[1]),float(m[2]),m[0]) for m in re.finditer(r'<path d="M(-?[\d.]+) (-?[\d.]+)Q[^"]*Q[^"]*Z"[^>]*/>',L)]; return o,f
def sol4(t):
    T4=terre(t)
    if not T4: return '','',None
    H_,L_=T4; d=poly(H_+L_[::-1]); X=[a for a,_ in H_]; Y=[b for _,b in H_]; ry=lambda x: float(np.interp(x,X,Y)); o,f=brins(); s=''
    e=E_(4.15,4.95,t)*(1-E_(7.0,7.65,t)); fin=E_(8.1,8.9,t)
    s+=clip(rect(-30,-60,1110,1420),T_(0,-6,p(d,J3)))+p(d,NR)
    if e>0: s+=clip(d,bloc(-20,700,1140,760,RS,op=e,a=0)+g('scale(1)',D(trap4(t),RD),e))
    v=E_(6.9,7.7,t)
    for x,h,dd,n_,q in o:
        if x>X[-1]-14: continue
        k=min(1,(X[-1]-x)/120)*(1-fin)
        if k<.05: continue
        y=ry(x)+9; h=h*k; w=2.4*math.sin(1.7*t+x*.012); s+=p(f'M{x-3:.1f} {y:.1f}Q{x+dd*.2:.1f} {y-h*.6:.1f} {x+dd*k+w:.1f} {y-h:.1f}Q{x+dd*.2+5:.1f} {y-h*.55:.1f} {x+4:.1f} {y:.1f}Z',NR if n_ else J3)
    s0=s
    if fin>0:
        for x,y,z in f: s+=g(f'translate(0 {y*(1-fin):.2f}) scale(1 {fin:.4f})',z) if fin<1 else z
    return s,noir(clip(rect(-30,-60,1110,1420),T_(0,-6,p(d,J3)))+s[s.rindex(p(d,NR))+len(p(d,NR)):] if e<=0 else p(d,NN))+p(d,NN),d
def trap4(t):
    e=E_(4.0,5.0,t)-E_(7.3,8.3,t); return [(mix(600,566,e),761),(mix(824,858,e),761),(mix(960,905,e),1400),(mix(470,205,e),1400)]
# ------------------------------------------------ les arbres poussent de terre
ARBRES=((232,132,1,3.95),(434,70,1,4.12),(118,58,0,4.5),(-14,74,1,4.35),(352,44,0,4.62),(588,36,0,4.40),(806,46,0,4.30),(922,70,1,4.48),(1034,54,0,4.68),(1108,62,1,4.58))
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
X2,Y2,K2=230.,812+YB2,2.5; X3,Y3,K3=699.,926.,1.62; XT=434.
def pas_(t,a,b,C):
    """Le nombre de cycles faits, et la force du pas : départ et arrêt en douceur."""
    u=max(0.,min(1.,(t-a)/(b-a))); r=.16; v=1/(1-r); q=v*u*u/(2*r) if u<r else 1-v*(1-u)**2/(2*r) if u>1-r else v*(u-r/2); return C*q
def lui4(t):
    """(son reflet, lui derrière les arbres, lui devant)"""
    if t<1.98: return '','',''
    if t<4.95:                                                  # il arrive par la gauche sur la langue de terre, s'arrête, se détourne
        C=1.5; a,b=1.98,3.26; c=pas_(t,a,b,C); x=X2-(C-c)*82*K2; m=1-E_(b-.28,b+.02,t); yw=mix(90,-28,E_(b-.02,b+.42,t)); xs=X2; H=homme(yw,5,cycle=(.29-C+c)%1,m=m)
        y=float(np.interp(x,BX,BH))+YB2+8 if x>-20 else 826+YB2+8
        vis=1-E_(3.95,4.25,t); rf=''
        if t<4.4:
            bi=re.sub(r'stroke="#cfa63f"','stroke="none"',H+(bicorne(k=.082) if abs(yw)<40 else g(f'scale({mix(.62,1,E_(b+.1,b+.42,t)) if yw<90 else .62:.3f} 1)',bicorne(k=.082))))
            q=au(x,Y2+96,1.,g(f'scale({K2} {-K2})',bi)); n=12
            for i in range(n): y0=944+i*35; rf+=g(f'translate({(1.5+.9*i)*math.sin(1.9*t+i*.95):.2f} 0)',clip(rect(-80,y0,620,y0+35.6),q))
            R=random.Random(4)
            for i,(yy,w) in enumerate(((1050,70),(1112,96),(1170,60),(1218,84),(1254,50))): a_=x+R.uniform(-50,50)+9*math.sin(1.6*t+i*2); rf+=trait(a_-w,yy,a_+w,yy+2,5,RD,R)
        return rf,au(x,y,K2,H),''
    if t<6.98:                                                  # il ressort de derrière un tronc, marche jusqu'à la lumière, se tourne vers le soleil
        a,b=4.78,6.45; C=2.; u=max(0,min(1,(t-a)/(b-a))); r=.16; q=u/(1-r/2) if u<1-r else 1-(1-u)**2/(2*r*(1-r/2)); c=C*q; x=X3-(C-c)*82*K3; m=1-E_(b-.28,b+.02,t); yw=90*(1-E_(b-.02,b+.42,t))
        return '',au(x,Y3,K3,ombre(yaw=yw,haut=22,vers=(-.12,-1),long=1.5,cycle=(.29+c)%1,m=m,op=.85)+homme(yw,7,cycle=(.29+c)%1,m=m)),''
    a,b=7.12,9.95; C=3.; c=pas_(t,a,b,C); u=c/C; kk=K3+(1.95-K3)*u; x=X3-82*(K3*c+(1.95-K3)*c*c/(2*C)); xf=X3-82*(K3*C+(1.95-K3)*C/2); x=mix(X3,262,(X3-x)/(X3-xf)); m=E_(a,a+.28,t)*(1-E_(b-.3,b+.02,t))
    yw=-90*E_(6.95,7.3,t)*(1-E_(b-.02,b+.5,t)); z=(RD_(282)-RD_(242))/40*u**4; yl=mix(Y3,RD_(262)+4,((X3-x)/(X3-262))**1.05); T4=terre(t); yt=float(np.interp(x,[q[0] for q in T4[0]],[q[1] for q in T4[0]]))+5; yl=max(yl,yt)
    o=1-E_(7.0,7.6,t); H=(ombre(yaw=yw,haut=22,vers=(-.12,-1),long=1.5,cycle=(.29+c)%1,m=m,op=.85*o) if o>0 else '')+homme(yw,mix(7,6,u),cycle=(.29+c)%1,m=m); return '','',g(f'matrix(1 {z:.4f} 0 1 {x:.2f} {yl:.2f}) scale({kk:.4f})',H)
# ------------------------------------------------ la chambre : les rideaux s'ouvrent, tout le reste s'enfonce avec eux deux
def chambre4(t):
    if t>2.45: return '','',''
    to,cad,mur,sol,cote,tap=chambre1(); o=part_(1.12,2.0,t); d=820*part_(1.18,2.2,t); G_=lambda x,y,s: g(f'translate({x:.2f} {y-46:.2f})',s); ger=geranium(566,944,.74,random.Random(5))
    ga=bloc(150,-900,20,YBF+900,J8,a=0)+bloc(452,-900,13,YBF+900,J8,a=0)+bloc(150,690,310,11,J8,a=0)+bloc(-900,-900,1052,1900,J7,a=0); dr=bloc(910,-900,20,YBF+900,J8,a=0)+bloc(928,-900,1000,1900,J7,a=0)
    ph=elle1(t)+lui1(t); r0,r1=rideau4(t,-1),rideau4(t,1)
    s=G_(0,d*1.0,to)+G_(-560*o,0,ga)+G_(290*o,0,dr)+G_(0,d,mur+sol+ger+tap+ph)+G_(-520*o,0,r0)+G_(520*o,0,r1)
    cl=G_(0,d,noir(to))+G_(-560*o,0,noir(ga))+G_(290*o,0,noir(dr))+G_(0,d,noir(mur+sol)+O(566,1204,392,112))+G_(-520*o,0,noir(r0))+G_(520*o,0,noir(r1))
    de=G_(0,d,blanc(to))+G_(-560*o,0,blanc(ga))+G_(290*o,0,blanc(dr))+G_(0,d,blanc(mur)+noir(sol)+bloc(-700,1072,2500,68,BL,a=0)+O(566,1204,460,170))+G_(-520*o,0,blanc(r0))+G_(520*o,0,blanc(r1))
    return s,cl,de
YBF=952
def rideau4(t,sg): a=.55*math.sin(1.5*t+sg)+sg*-2.2*E_(1.15,1.6,t)*(1-E_(1.6,2.1,t)); x=0 if sg<0 else 1080; return g(f'translate({x} -40) skewX({a:.3f}) translate({-x} 40)',rideau(sg)+(bloc(-900,-900,850,2100,RS,a=0) if sg<0 else bloc(1130,-900,900,2100,RS,a=0)))
def eclats4(t):
    """Les éclats du soleil sur l'eau : les mêmes du plan 1 au plan 4 ; plus discrets quand l'or est là."""
    k=1-.55*(E_(1.7,2.6,t)-E_(4.6,5.0,t)); s=''; _,B_=OU._lames()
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
    if t>1.6: s+=pieces4(t)
    s+=T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6)),3.4*math.sin(1.9*t),L['barque']) if t>7.55 else ''
    rf,la,av=lui4(t); so,no,d=sol4(t); au_,tr_=bois4(t,d); s+=rf+so+au_+la+tr_+av
    if d: cl+=g('scale(1)',no,1-E_(4.15,4.95,t)*(1-E_(7.0,7.65,t)))
    s+=T_(0,-520*(1-doux(1.7,2.7,t)),L['saule']) if t>1.7 else ''
    a,b,c=chambre4(t); return s+a,cl+b,de+c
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
