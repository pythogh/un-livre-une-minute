"""Crime et Châtiment, morceau 3 animé (plans 12 à 19), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
Un seul décor (cage.py), dans ses yeux.
11 → 12 : le manteau se referme ; il ne reste que le tranchant, qui est le fil de lumière de la porte. 12 : l'escalier dans le noir, penché, notre ombre armée devant nous. 13 : la sonnette. 14 : la porte s'entrouvre sur la chaîne.
15 : la chaîne casse, on entre ; l'ombre d'un bras lève la hache et l'abat. 16 : on suit le coup jusqu'au plancher, qui se fend. 17 : une porte de lumière s'ouvre sur le plancher, l'ombre de Lizaveta et de son panier y entre.
18 : la hache s'arrache et retombe ; la lumière devient rouge, le panier roule. 19 : ce rouge est celui du fleuve ; on court le long du quai."""
import sys; ARG3=sys.argv[1:]; sys.argv=['x']
from theorie import *
import suite as SU
from femmes import lizaveta_
import cage
from cage import Cam,T,F_,L_,E_,IV,O1,O2,O3,BR,BB,AU,N1,N0,RO,RB,LP,GI,HM,PL_,PH,WF
DEB3,FIN3=29.2,42.87; TR=35.17; CHOC=36.36                       # la chaîne casse ; le coup
lisse=lambda a,b,t: (lambda u: u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
D0,D1=392.,142.                                                 # la distance à la porte : au pied de l'escalier, devant la chaîne
def _route():
    u=np.linspace(28,40,12001); a=np.clip((u-29.45)/.7,0,1); v=np.where(u<31.7,60*a*a*(3-2*a),3+57*np.exp(-(u-31.7)/.75)); L=np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(u))]; q=(D0-D1)/np.interp(TR,u,L); return u,L*q,v*q
_R=_route()
def cam3(t):
    """Tout droit vers la porte ; son œil monte avec les marches, un léger balancement à chaque pas ; quand la chaîne casse, il entre d'un coup."""
    D=D0-float(np.interp(min(t,TR+.08),*_R[:2])); vit=float(np.interp(t,_R[0],_R[2]))/60*(t<TR); r=max(0.,min(1.,(t-TR)/.7)); w=r*r*(3-2*r)
    h=150-HM/GI*12*math.log(1+math.exp((D-LP-8)/12))+2.4*math.sin(2*math.pi*(D-LP)/GI)*min(1,vit)*(D>LP+6); q=lisse(36.2,36.66,t)
    if t>TR: D=mix(D,-34,w)-5*max(0,min(t,36.7)-TR-.6); h=mix(h,138,w)
    return Cam(mix(-6,6,w),h,D+4*q,540.,mix(470,680,q),mix(680,760,w),1.36*q)
def penche(t):
    """L'image penchée : l'escalier bascule ; elle se redresse à peine devant la porte, et tout à fait quand on entre."""
    return mix(mix(-7.5,-3.6,lisse(29.6,33.4,t)),0,lisse(TR+.05,TR+.6,t))
def angle(t): return .8+48*lisse(34.0,35.0,t)+(1.2*math.sin(26*(t-34.96))*math.exp(-9*(t-34.96)) if t>34.96 else 0)+(52*lisse(TR,TR+.3,t))
def cloche(t):
    if t<31.9: return 0.,0.,()
    x=t-32.08; tir=11*lisse(31.9,32.06,t)*(1-lisse(32.08,32.26,t)); return (17*math.exp(-1.25*x)*math.sin(2*math.pi*2.4*x) if x>0 else 0.),tir,tuple((17+15*u,(1-u)*math.exp(-.5*x)) for u in (((x*1.3)%1),((x*1.3+.5)%1)) if x>.05 and x<2.2)
def elle(c,t):
    """Elle vient de la droite, se montre dans l'ouverture ; quand la chaîne casse, elle recule et sort."""
    r=max(0.,(t-TR)/.62); x=mix(86,50,lisse(34.1,34.9,t))+92*r**1.8; w=-15-60*min(1,r)
    if r>1.4 or c.D-w<8: return ''
    X,Y=c(x,1.*math.sin(2.6*t) if r==0 else 0.,w); k=1.2*c.k(w); return g(f'translate({X:.1f} {Y:.1f}) rotate({1.1*math.sin(1.7*t)+8*min(1,2*r):.2f}) scale({-k:.4f} {k:.4f})',cage.usuriere_(90,40))
def chaine(c,t):
    """Vissée à l'intérieur : elle va du mur au dos de la porte, on n'en voit que ce que l'ouverture montre."""
    xb,wb=cage.bord(min(angle(t),51.)); A=(PL_+3,112.,-5.); B=(xb-4,112.,wb+3); N=11; cor=math.dist(A,B); fl=math.sqrt(max(4.,(82*1.03)**2-min(cor,82)**2))*.42; x=t-TR; s=''; R=random.Random(7)
    for i in range(N):
        u=(i+.5)/N; p3=[mix(a,b,u) for a,b in zip(A,B)]; p3[1]-=fl*math.sin(math.pi*u); X,Y=c(*p3); k=c.k(p3[2])*.2; an=(8 if u<.5 else -8)*(1 if x<0 else 0)-fl*1.2*math.cos(math.pi*u)
        if x>0: X+=R.uniform(-900,900)*x; Y+=R.uniform(-1100,-200)*x+2700*x*x; an+=R.uniform(-900,900)*x; k*=1+1.6*x
        if x>.45: break
        s+=g(f'translate({X:.1f} {Y:.1f}) rotate({an:.1f}) scale({k:.3f})',f'<ellipse rx="22" ry="12" fill="none" stroke="{T(N0,0)}" stroke-width="13"/><ellipse rx="22" ry="12" fill="none" stroke="{T(O3)}" stroke-width="6.5"/>' if i%2==0 else f'<path d="M-20 0H20" stroke="{T(N0,0)}" stroke-width="14" stroke-linecap="round"/><path d="M-20 0H20" stroke="{T(O1)}" stroke-width="6.5" stroke-linecap="round"/>')
    return s
# ================================================ 15 : l'ombre du bras
def bras():
    """L'ombre d'un poing fermé sur le manche, l'avant-bras et la manche du manteau. (0,0) : le poing ; le coude est en bas à gauche."""
    n='#000000'; doigts=''.join(E_(37-abs(i-1.4)*3,-49+i*31,33,18.5,n) for i in range(4))
    main=S([(-56,-46),(-30,-72),(12,-74),(38,-60),(44,0),(38,58),(8,76),(-34,72),(-62,44),(-70,0)],n)+S([(-52,-40),(-20,-84),(24,-98),(40,-80),(20,-60),(-16,-40)],n)      # la paume, le pouce
    poignet=D([(-66,-6),(-24,70),(-108,176),(-168,96)],n); revers=S([(-196,66,1),(-88,186,1),(-124,224,1),(-240,98,1)],n); manche=S([(-222,88,1),(-108,214,1),(-330,640),(-640,1400,1),(-1060,1240,1),(-520,420)],n)
    return manche+revers+poignet+main+doigts
def geste15(t):
    """(l'angle du bras autour du coude, l'angle de la hache dans la main) : il se lève, s'arrête, s'abat."""
    if t<36.12: u=lisse(35.58,36.0,t); return mix(46,-5,u)-3*lisse(35.98,36.12,t),mix(30,-20,u)
    u=min(1,(t-36.12)/(CHOC-36.12)); return mix(-8,80,u**2.1),mix(-20,34,u**1.4)
def ombre15(c,t):
    if t<35.6: return ''
    a,b=geste15(t); X,Y=c(4,104,WF); k=c.k(WF)/4.9; Y+=1300*(1-lisse(35.5,35.97,t));      # il monte d'en bas
    ex,ey=-470,960; h=g(f'rotate({b:.2f}) scale(13.4) translate(0 -37)',hache().replace(J0,J8).replace(J3,J8))
    return g(f'translate({X:.1f} {Y:.1f}) scale({k:.4f}) rotate({a:.2f} {ex} {ey})',re.sub(r'#[0-9a-fA-F]{6}',T(N0,0),h+bras()))
FOU=[(-120,-46,1),(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(-26,36),(-84,14)]
def foulard(c,t):
    """Tout ce qui reste d'elle : il tombe en se balançant dans le dernier rai de lumière."""
    u=(t-CHOC+.04)/1.2
    if u<=0: return ''
    X=700+60*math.sin(5.6*u); Y=-130+1250*u**1.2; an=-24+38*math.sin(5.6*u+.8); return g(f'translate({X:.1f} {Y:.1f}) rotate({an:.2f}) scale(1.55 {1.55*(.74+.26*math.cos(5.6*u)):.3f})',S(FOU,RO)+S([(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(18,20),(0,-20)],RB))
def noir15(c,t):
    """La lampe vacille : la nuit se referme sur la pièce, il reste un rai."""
    a=lisse(35.3,35.9,t); j=lisse(CHOC,CHOC+.4,t); v=10*math.exp(-3*max(0,t-CHOC))*math.sin(16*(t-CHOC)) if t>CHOC else 0; s=''
    g0=mix(-700,mix(210,430,j),a)+v; d0=mix(1900,mix(1010,790,j),a)+v
    for e,o in ((0,.5),(-120,.62)): s+=F_([(-900,-400),(g0+e,-400),(g0+e+210,1800),(-900,1800)],T(N0,0),o)+F_([(d0-e*.8,-400),(2300,-400),(2300,1800),(d0-e*.8+210,1800)],T(N0,0),o)
    return s
OMB=[(x*1.25,172*v) for x,v in notre_ombre(1)]
def ombre12(c):
    """Notre ombre armée, vraiment projetée par une lumière basse derrière nous : couchée sur les marches, cassée par chacune, elle ne touche jamais la porte."""
    ZL,XL=230.,14.; HL=mix(300,470,lisse(300,150,c.D)); g0=c.h-160; F=cage.faces(c)[::-1]; O=[]
    for x,h in OMB:
        s_=None
        for f in F:
            if f[0]=='d':
                if h<HL-1e-3:
                    q=(HL-(f[1]-g0))/(HL-h); w=c.D-ZL*(q-1)
                    if f[2]<=w<=f[3]+(16 if f[3]>c.D-16 else 0): s_=q; break
            else:
                q=1+(c.D-f[3])/ZL; y=HL+q*(h-HL)+g0
                if f[2]<=y<=f[1]: s_=q; break
        if s_ is None: s_=1+c.D/ZL
        w=min(max(1.,c.D-ZL*(s_-1)),c.D-10); O.append(c(c.x+XL+s_*(x-XL),HL+s_*(h-HL)+g0,w))
    return F_(O,T(N0,0),.8)
def incline(t,s): a=penche(t); return g(f'translate(540 680) rotate({a:.3f}) scale({1+.016*abs(a):.4f}) translate(-540 -680)',s) if abs(a)>.01 else s
def pt_incline(t,q): a=penche(t); k=1+.016*abs(a); r=math.radians(a); x,y=(q[0]-540)*k,(q[1]-680)*k; return 540+x*math.cos(r)-y*math.sin(r),680+x*math.sin(r)+y*math.cos(r)
def plan1214(t):
    c=cam3(t); x=t-CHOC; sec=(12*math.exp(-10*x)*math.sin(75*x),15*math.exp(-9*x)*math.cos(60*x)) if x>=0 else (0,0)
    s=cage.decor(c,angle(t),dedans=noir15(c,t)+ombre15(c,t)+elle(c,t)+(chaine(c,t) if c.D>8 else ''),cloche=cloche(t),noir=1,plafond=290.,sol=ombre12(c) if c.D>40 else '')+(foulard(c,t) if t<36.62 else '')
    if t>36.2: s+=sol16(c,t)
    if t>36.66: s=pose(470,640,1+.13*(1-math.exp(-(t-36.66)/5.)),470,640,s)      # on se penche lentement, sans jamais s'arrêter
    fil=[pt_incline(t,q) for q in (c(PL_-1.7,cage.PS+3,0),c(PL_,cage.PS+3,0),c(PL_,0,0),c(PL_-1.7,0,0))]; s=incline(t,s); return [T_(*sec,s) if 0<=x<.6 else s,TOUT(BL),TOUT(BL)],fil
# ================================================ 16 à 18 : le plancher, vu d'en haut
PLANTE=36.74; ARR=40.05; CHOC2=40.93                            # le fer se plante ; il s'arrache ; il retombe
def plancher(c,l,cols):
    """Le plancher, dans la vraie perspective du décor ; l : l'encre ; cols : ses deux teintes."""
    pr=c.pres(); s=F_([c(-420,0,WF),c(420,0,WF),c(420,0,pr),c(-420,0,pr)],T(N0,0)); R=random.Random(8)
    for i in range(-9,9):
        a=i*26; s+=F_([c(a,0,WF),c(a+25,0,WF),c(a+25,0,pr),c(a,0,pr)],T(cols[0] if i%3 else cols[1],l))
        for _ in range(7): x,w=a+R.uniform(3,22),R.uniform(WF,60); L=R.uniform(14,44); s+=L_([c(x,0,w),c(x+R.uniform(-.6,.6),0,w+L)],T(cols[1] if i%3 else N0,l if i%3 else max(0,l-1)),R.uniform(1.6,3.2))
        w=WF+R.uniform(20,120); s+=L_([c(a,0,w),c(a+25,0,w)],T(N0,0),3)
        for q in (-3,3): s+=''.join(E_(*c(a+u,0,w+q),2.6,2.6,T(N0,0)) for u in (5,20))
    return s
def porte_lumiere(c,t):
    """La lumière du palier, couchée sur le plancher : la forme cintrée de la porte, qui s'ouvre."""
    o=lisse(37.18,37.75,t); f=lambda w: 1+.0016*(40-w); xd=mix(-40,40,o); w0,wp,wt=60.,-104.,-150.; n=12
    P=[(-40*f(w0),w0),(-40*f(wp),wp)]+[(-40*f(wp)*math.cos(math.pi*i/n),wp+(wt-wp)*math.sin(math.pi*i/n)) for i in range(1,n)]+[(40*f(wp),wp),(40*f(w0),w0)]
    lim=lambda w: mix(-40,40,o)*f(w)+(1-o)*18*(w0-w)/200; P=[(min(x,lim(w)),w) for x,w in P]; return [c(x,0,w) for x,w in P]
def fente(c,t):
    u=lisse(PLANTE-.02,PLANTE+.16,t)
    if u<=0: return ''
    R=random.Random(23); s=''
    def branche(x,w,dx,dw,n,l0,u):
        P=[(x,w)]
        for i in range(n): x+=dx*R.uniform(.5,1.5)+(4.5 if i%2 else -4.5); w+=dw*R.uniform(.7,1.3); P.append((x,w))
        m=max(1,u*n); k=int(m); Q=P[:k+1]
        if k<n: f=m-k; Q=Q+[(mix(P[k][0],P[k+1][0],f),mix(P[k][1],P[k+1][1],f))]
        e=[l0*(1-i/max(1,len(Q)-1))+.15 for i in range(len(Q))]; A=[c(a-b,0,w) for (a,w),b in zip(Q,e)]; B=[c(a+b,0,w) for (a,w),b in zip(Q,e)]; return F_(A+B[::-1],T(N0,0))+L_(B,T(O2,1),2.4),P
    for x,w,dx,dw,n,l in ((16,-54,-1.5,-14,8,3.6),(16,-58,1.8,13,8,3.6),(13,-84,-9,-5,4,1.8),(19,-34,9,5,4,1.8),(12,-104,8,-9,4,1.5)): s+=branche(x,w,dx,dw,n,l,u)[0]
    return s
def eclats(c,t):
    x=t-PLANTE; s=''
    if not 0<x<.7: return s
    R=random.Random(4)
    for i in range(16): a=R.uniform(0,6.28); v=R.uniform(260,900); q=1-math.exp(-x/.16); X,Y=c(16,0,-60); X+=v*math.cos(a)*q; Y+=v*math.sin(a)*q+500*x*x; r=R.uniform(16,44)*(1-x/.7); an=a+9*x*R.uniform(-1,1); s+=F_([(X+r*math.cos(an),Y+r*math.sin(an)),(X+r*.24*math.cos(an+1.6),Y+r*.24*math.sin(an+1.6)),(X-r*.7*math.cos(an),Y-r*.7*math.sin(an))],T((RO,O2,RB)[i%3]))
    return s
def hache16(c,t):
    """LA hache : elle tombe, se plante, tremble ; puis il l'arrache."""
    a=min(1,max(0,(t-36.56)/(PLANTE-36.56))); b=max(0,(t-ARR)/.42); X,Y=c(17,0,-58)
    if a<=0 or b>=1: return ''
    v=2.4*math.exp(-7*(t-PLANTE))*math.sin(46*(t-PLANTE)) if t>PLANTE else 0; h=(1-a)**1.4+b*b*(1 if b>0 else 0)+(.02*math.sin(60*(t-39.8)) if 39.8<t<ARR else 0)
    T_h=f'translate({X+560*h:.1f} {Y+900*h:.1f}) rotate({-24+v+38*h:.2f}) scale({-19*(1+.9*h):.3f} {19*(1+.9*h):.3f}) translate(-15 0)'
    return g(f'translate({22+120*h:.0f} {26+150*h:.0f})',g(T_h,S(OH,T(N0,0),.5)))+g(T_h,hache().replace('fill="'+J0,'fill="'+J0))
def lizaveta(c,t):
    """Son ombre, debout dans la porte de lumière : son fichu, son panier. Elle entre, elle voit, elle se fige ; au second coup, elle n'est plus là."""
    if t<37.3: return ''
    u=1-(1-min(1,max(0,(t-37.3)/1.6)))**1.7; pas=(1-u)*math.sin(2*math.pi*1.7*(t-37.4))+.35*math.sin(1.9*t); f=lisse(40.76,40.98,t); w=mix(205,54,u)+230*f; fige=.9*math.sin(34*t)*math.exp(-1.4*(t-39.5)) if t>39.5 else 0
    X,Y=c(-15,0,w); k=c.k(-50,0)*1.06; return g(f'translate({X:.1f} {Y:.1f}) rotate({2.2*pas+fige-9*f:.2f}) scale({k:.3f} {k*1.02:.3f})',(lizaveta_(-90,-36)+g(f'translate(-15 -53) scale(.92) rotate({5*pas+3*fige:.2f})',tr('M-15 1C-16 -24 16 -24 15 1',J8,2.6)+S([(-14,1),(-11,-5),(-4,-7.4),(2,-5.6),(8,-7.6),(13,-3.6),(14,1),(17,-.6,1),(16.6,3),(13.6,12),(9,16.4,1),(-9,16.4,1),(-13.6,12),(-16.6,3)],J8))))
def panier(c,t):
    """Le vrai panier tombe et roule ; les pommes s'en vont."""
    x=t-CHOC2-.03
    if x<=0: return ''
    q=1-math.exp(-x/.22); X=mix(300,452,q); Y=mix(1500,884,1-(1-min(1,x/.26))**2)+26*abs(math.sin(9*x))*math.exp(-5*x); an=-70+178*q; s=E_(X+18,Y+74,150,34,T(N0,0)) if x>.2 else ''
    n0=T(N0,0); G=''.join(L_([(-16.6+q_*.9,3+q_*3.4),(16.6-q_*.9,3+q_*3.4)],T(RB),.5) for q_ in range(4))+''.join(L_([(a,1),(a*.62,16)],T(RB),.5) for a in (-12,-7,-2,3,8,13))
    s+=g(f'translate({X:.1f} {Y:.1f}) rotate({an:.1f}) scale(8.4)',f'<path d="M-15 1C-17 -27 17 -27 15 1" fill="none" stroke="{n0}" stroke-width="2.6"/>'+F_([(-17,-.6),(17,-.6),(16.6,3),(13.6,12),(9,16.4),(-9,16.4),(-13.6,12),(-16.6,3)],n0)+G+L_([(-17,0),(17,0)],T(O2),1))
    for i,(vx,vy,r) in enumerate(((250,-300,38),(330,40,34),(120,230,36),(-190,-160,33))):
        if x>.1: z=1-math.exp(-(x-.1)/.42); a,b=X+60+vx*z,Y-40+vy*z; s+=E_(a+9,b+12,r,r*.94,n0)+E_(a,b,r,r*.96,T(O2))+E_(a+r*.22,b+r*.2,r*.76,r*.74,T(O3))+E_(a-r*.3,b-r*.36,r*.2,r*.15,T(IV))+L_([(a,b-r*.7),(a+7*math.cos(3*z+i),b-r*1.1)],n0,5)
    return s
def coup18(t):
    """Le fer repasse devant nous, tout près, d'un seul arc."""
    u=(t-40.44)/(CHOC2-40.44)
    if not 0<u<1.5: return ''
    a=mix(96,-58,min(1.5,u)**1.5); return g(f'translate(1500 1560) rotate({a:.2f}) scale(-39 39) translate(0 -40)',hache())
def sol16(c,t):
    """Le plancher des plans 16 à 18 : la nuit, puis la porte de lumière, d'or, enfin rouge."""
    n=lisse(36.86,37.2,t); s=plancher(c,2,(RO,RB))
    if n>0: s+=F_([(-900,-900),(2000,-900),(2000,2300),(-900,2300)],T(N0,0),round(.86*n,3))
    if t>37.16: r=t>=CHOC2; s+=clip(poly(porte_lumiere(c,t)),plancher(c,2,(RO,RB) if r else (O1,O2))+lizaveta(c,t))
    x=max(0,min(1,(t-36.62)/.5)); fo=g(f'translate({mix(690,850,x):.1f} {mix(-150,1130,1-(1-x)**1.7):.1f}) rotate({mix(-20,24,x)+16*math.sin(7*x)*(1-x):.1f}) scale(1.5 {1.5*(.8+.2*math.cos(8*x)*(1-x)):.3f})',S([(a+8,b+12,*q) for a,b,*q in FOU],T(N0,0),.6)+S(FOU,T(RO,2 if t<36.95 else 1))+S([(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(18,20),(0,-20)],T(RB,2 if t<36.95 else 1))) if t>36.62 else ''
    return s+fente(c,t)+fo+eclats(c,t)+hache16(c,t)+panier(c,t)+coup18(t)
# ================================================ 18 → 19 : le rouge du plancher est celui du fleuve
T19=41.62
def plan1719(t):
    """La lumière rouge emplit l'image ; ses lames deviennent celles de l'eau ; le quai monte, on court."""
    if t<T19: R_=plan1214(t)[0]; z=max(0,(t-41.3)/(T19-41.3)); k=math.exp(1.9*z*z); s=pose(mix(400,540,z),mix(590,680,z),k,400,590,R_[0]) if z>0 else R_[0]; return [s+(F_([(-900,-900),(2000,-900),(2000,2300),(-900,2300)],T(N0,0),round(.42*z*z,3)) if z>0 else ''),R_[1],R_[2]]
    u=(t-T19)/1.18; z=1-lisse(T19,T19+.5,t); k=math.exp(2.75*z); a=SU.fuite(u); return [pose(mix(540,540,z),mix(680,680,z),k,mix(540,391,z),mix(680,702,z),q) for q in a]
# ================================================ 11 → 12 : le manteau se referme sur le tranchant
LAME=[(14.9,-10.4),(16.4,-7),(17.2,-2),(17.2,2),(16.6,6.5),(14.6,12.2),(14.3,6),(14.7,0),(14.6,-4),(14.4,-6)]
def ferme_(t):
    """Les pans reviennent ; entre eux, il ne reste que le tranchant. Il se redresse : c'est le fil de lumière de la porte."""
    R12,fil=plan1214(t); u=lisse(29.28,29.60,t); v=lisse(29.28,29.55,t); w=lisse(29.40,30.10,t); gl=1+.075*max(0,min(t,30.9)-27.4)/(FIN2-27.4); G=lambda x,y: (540+(x-540)*gl,560+(y-560)*gl)
    a_=2.8*math.sin(2.3*(t-28.5))*math.exp(-.3*max(0,t-28.5)); ra,rb=math.radians(a_),math.radians(5)
    def lame(x,y): X,Y=484+15.4*(x*math.cos(rb)-y*math.sin(rb)),482+15.4*(x*math.sin(rb)+y*math.cos(rb)); X,Y=X-540,Y-60; return G(540+X*math.cos(ra)-Y*math.sin(ra),60+X*math.sin(ra)+Y*math.cos(ra))
    A,B,C_,D_=fil; m=lambda p0,p1,q: (mix(p0[0],p1[0],q),mix(p0[1],p1[1],q))
    but=[B,m(B,C_,.2),m(B,C_,.45),m(B,C_,.55),m(B,C_,.8),C_,D_,m(D_,A,.45),m(D_,A,.8),A]                     # le tranchant, point par point, vers le fil
    fer_=[m(lame(*q),r,v) for q,r in zip(LAME,but)]
    g_,d_=bords(1.); g_=[G(*q) for q in g_]; d_=[G(*q) for q in d_]; M_=8
    Lx=[lame(*q) for q in LAME]; moy=lambda P,i: sum(q[i] for q in P)/len(P); dx,dy=moy(fer_,0)-moy(Lx,0),moy(fer_,1)-moy(Lx,1); xm=moy(fer_,0); inc=lambda y: xm+.05*(y-Lx[3][1])      # les deux pans viennent se rejoindre sur le tranchant
    gauche=[m(q,(inc(q[1]),q[1]),u) for q in g_]; droite=[m(q,(inc(q[1]),q[1]),u) for q in d_]
    trou=[*droite,*gauche[::-1]]; coins=[(-700,-500),(1900,-500),(2100,1900),(-900,1900)]; q_=[m(a,b,w**e_) for a,b,e_ in zip((A,B,C_,D_),coins,(2.6,2.6,1.05,1.05))]; R_=[]
    for n in (0,1,2):
        s=TOUT(J8) if n==0 else TOUT(NN)
        if w>.001: s+=clip(poly(q_),R12[n])
        if u<1:
            if n==0:
                s+=clip(poly(trou),TOUT(RS)+T_(dx,dy,pose(540,560,gl,540,560,doublure()+g(f'rotate({a_:.3f} 540 60)',tr('M540 40C500 220 452 360 440 470Q470 560 528 512C545 400 552 240 548 40',J8,13)+tr('M540 40C500 220 452 360 440 470Q470 560 528 512C545 400 552 240 548 40',J1,5)+g('translate(484 482) rotate(5) scale(15.4)',hache().replace(J0,J8))))))
                for L_ in (gauche,droite): s+=tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L_),J2,7*(1-u)+.01)
                for y in (700+(y_+62)*KF for y_ in BOUT):
                    x=540+3.3*KF+(ouv_x(y)-540)*1.02; X,Y=G(x+330*u,y); s+=el(X,Y,31,31,J3)+el(X,Y,21,21,'none',J5,4.6)+el(X-8,Y,4.6,4.6,J8)+el(X+8,Y,4.6,4.6,J8)
            else: s+=clip(poly(trou),T_(dx,dy,pose(540,560,gl,540,560,Z((540,40),(760,40),(960,820),(330,1120),(250,760)))) if n==1 else TOUT(BL))+(''.join(O(*G(540+3.3*KF+(ouv_x(700+(y_+62)*KF)-540)*1.02+330*u,700+(y_+62)*KF),42) for y_ in BOUT) if n==2 else '')
        if v<1 or w<.999: s+=D(fer_,J0) if n==0 else Z(*fer_)
        R_.append(s)
    return R_
# ================================================ tout
def scene3(t): return plan1011(t) if t<29.30 else ferme_(t) if t<30.19 else plan1719(t)
def image3(t): return rend_nuit(None,*scene3(t))
SO3=Path(B)/'out/crime-meurtre'
def une3(i): cv2.imwrite(f'{SO3}/{i:04}.jpg',cv2.cvtColor(image3(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite3(t): return t,cv2.resize(image3(t),(300,378),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex:
        if ARG3[0]=='planche':
            if ',' in ARG3[1]: T_l=[float(x) for x in ARG3[1].split(',')]
            else: pas=float(ARG3[1]); a,b=(float(ARG3[2]),float(ARG3[3])) if len(ARG3)>3 else (DEB3,FIN3); T_l=[a+pas*i for i in range(int((b-a)/pas+.001)+1)]
            I=list(ex.map(petite3,T_l)); c_=8; o=np.full((-(-len(I)//c_)*398,c_*304,3),255,'uint8')
            for i,(t,im) in enumerate(I): x,y=i%c_*304,i//c_*398; o[y+18:y+396,x:x+300]=im; cv2.putText(o,f'{t:.2f}',(x+4,y+14),0,.5,(0,0,0),1,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.png',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SO3.mkdir(parents=True,exist_ok=True); a,b=(float(ARG3[1]),float(ARG3[2])) if len(ARG3)>2 else (DEB3,FIN3); list(ex.map(une3,range(round(a*15),round(b*15)),chunksize=2))
