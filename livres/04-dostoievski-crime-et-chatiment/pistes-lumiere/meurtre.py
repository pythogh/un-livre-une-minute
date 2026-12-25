"""Crime et Châtiment, morceau 3 animé, première partie (plans 12 à 15), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
Une seule prise dans un seul décor (cage.py), dans ses yeux.
11 → 12 : le manteau se referme ; il ne reste que le tranchant, qui est le fil de lumière de la porte, en haut de l'escalier.
12 : on monte. 13 : la porte en entier, la sonnette. 14 : elle s'entrouvre, la chaîne. 15 : la chaîne casse, on entre ; sur le mur, l'ombre d'un bras qui tient la hache, et qui l'abat ; le foulard tombe."""
import sys; ARG3=sys.argv[1:]; sys.argv=['x']
from theorie import *
import cage
from cage import Cam,T,F_,L_,E_,IV,O1,O2,O3,BR,BB,AU,N1,N0,RO,RB,LP,GI,HM,PL_,PH,WF
DEB3,FIN3=29.2,37.0; TR=35.17; CHOC=36.36                       # la chaîne casse ; le coup
lisse=lambda a,b,t: (lambda u: u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
D0,D1=360.,149.                                                 # la distance à la porte : au pied de l'escalier, devant la chaîne
def _route():
    u=np.linspace(28,40,12001); a=np.clip((u-29.45)/.7,0,1); v=np.where(u<31.7,60*a*a*(3-2*a),3+57*np.exp(-(u-31.7)/.75)); L=np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(u))]; q=(D0-D1)/np.interp(TR,u,L); return u,L*q,v*q
_R=_route()
def cam3(t):
    """Tout droit vers la porte ; son œil monte avec les marches, un léger balancement à chaque pas ; quand la chaîne casse, il entre d'un coup."""
    D=D0-float(np.interp(min(t,TR+.08),*_R[:2])); vit=float(np.interp(t,_R[0],_R[2]))/60*(t<TR); r=max(0.,min(1.,(t-TR)/.7)); w=r*r*(3-2*r)
    h=150-HM/GI*12*math.log(1+math.exp((D-LP-8)/12))+2.4*math.sin(2*math.pi*(D-LP)/GI)*min(1,vit)*(D>LP+6)
    if t>TR: D=mix(D,-34,w)-5*max(0,t-TR-.6); h=mix(h,138,w)
    return Cam(mix(-6,6,w),h,D)
def angle(t): return .8+49*lisse(34.0,35.0,t)+(1.2*math.sin(26*(t-34.96))*math.exp(-9*(t-34.96)) if t>34.96 else 0)+(52*lisse(TR,TR+.3,t))
def cloche(t):
    if t<31.9: return 0.,0.,()
    x=t-32.08; tir=11*lisse(31.9,32.06,t)*(1-lisse(32.08,32.26,t)); return (17*math.exp(-1.25*x)*math.sin(2*math.pi*2.4*x) if x>0 else 0.),tir,tuple((17+15*u,(1-u)*math.exp(-.5*x)) for u in (((x*1.3)%1),((x*1.3+.5)%1)) if x>.05 and x<2.2)
def elle(c,t):
    """Elle vient de la droite, se montre dans l'ouverture ; quand la chaîne casse, elle recule et sort."""
    r=max(0.,(t-TR)/.62); x=mix(74,33,lisse(34.15,34.95,t))+105*r**1.8; w=-15-60*min(1,r)
    if r>1.4 or c.D-w<8: return ''
    X,Y=c(x,1.*math.sin(2.6*t) if r==0 else 0.,w); k=1.2*c.k(w); return g(f'translate({X:.1f} {Y:.1f}) rotate({1.1*math.sin(1.7*t)+8*min(1,2*r):.2f}) scale({-k:.4f} {k:.4f})',cage.usuriere_(90,40))
def chaine(c,t):
    """Vissée à l'intérieur : elle va du mur au dos de la porte, on n'en voit que ce que l'ouverture montre."""
    xb,wb=cage.bord(min(angle(t),51.)); A=(PL_+3,112.,-5.); B=(xb-4,112.,wb+3); N=11; cor=math.dist(A,B); fl=math.sqrt(max(4.,(82*1.03)**2-min(cor,82)**2))*.42; x=t-TR; s=''; R=random.Random(7)
    for i in range(N):
        u=(i+.5)/N; p3=[mix(a,b,u) for a,b in zip(A,B)]; p3[1]-=fl*math.sin(math.pi*u); X,Y=c(*p3); k=c.k(p3[2])*.2; an=(8 if u<.5 else -8)*(1 if x<0 else 0)-fl*1.2*math.cos(math.pi*u)
        if x>0: X+=R.uniform(-900,900)*x; Y+=R.uniform(-1100,-200)*x+2700*x*x; an+=R.uniform(-900,900)*x; k*=1+1.6*x
        if x>.45: break
        s+=g(f'translate({X:.1f} {Y:.1f}) rotate({an:.1f}) scale({k:.3f})',f'<ellipse rx="22" ry="12" fill="none" stroke="{T(N0,0)}" stroke-width="13"/><ellipse rx="22" ry="12" fill="none" stroke="{T(O2)}" stroke-width="6.5"/>' if i%2==0 else f'<path d="M-20 0H20" stroke="{T(N0,0)}" stroke-width="14" stroke-linecap="round"/><path d="M-20 0H20" stroke="{T(O1)}" stroke-width="6.5" stroke-linecap="round"/>')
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
def plan1214(t):
    c=cam3(t); x=t-CHOC; sec=(12*math.exp(-10*x)*math.sin(75*x),15*math.exp(-9*x)*math.cos(60*x)) if x>=0 else (0,0)
    s=cage.decor(c,angle(t),dedans=noir15(c,t)+ombre15(c,t)+elle(c,t)+(chaine(c,t) if c.D>8 else ''),cloche=cloche(t))+foulard(c,t)
    fil=[c(PL_-1.8,PH,0),c(PL_,PH,0),c(PL_,0,0),c(PL_-1.8,0,0)]; return [T_(*sec,s) if x>=0 else s,TOUT(BL),TOUT(BL)],fil
# ================================================ 11 → 12 : le manteau se referme sur le tranchant
LAME=[(14.9,-10.4),(16.4,-7),(17.2,-2),(17.2,2),(16.6,6.5),(14.6,12.2),(14.3,6),(14.7,0),(14.6,-4),(14.4,-6)]
def ferme_(t):
    """Les pans reviennent ; entre eux, il ne reste que le tranchant. Il se redresse : c'est le fil de lumière de la porte."""
    R12,fil=plan1214(t); u=lisse(29.28,29.60,t); v=lisse(29.28,29.55,t); w=lisse(29.45,30.12,t); gl=1+.075*max(0,min(t,30.9)-27.4)/(FIN2-27.4); G=lambda x,y: (540+(x-540)*gl,560+(y-560)*gl)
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
def scene3(t): return plan1011(t) if t<29.30 else ferme_(t) if t<30.19 else plan1214(t)[0]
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
