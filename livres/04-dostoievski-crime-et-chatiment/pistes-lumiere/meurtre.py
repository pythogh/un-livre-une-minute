"""Crime et Châtiment, morceau 3 animé (plans 12 à 19), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
Un seul décor (cage.py), dans ses yeux.
11 → 12 : le manteau se referme ; il ne reste que le tranchant, qui devient la flamme de la lanterne. 12 : l'escalier de pierre dans le noir, penché, ses arches ; une seule lanterne, tout en haut. 13 : la sonnette. 14 : la porte s'entrouvre sur la chaîne.
15 : la chaîne casse, on entre ; l'ombre d'un bras lève la hache et l'abat. 16 : on suit le coup jusqu'au plancher, qui se fend. 17 : une porte de lumière s'ouvre sur le plancher, l'ombre de Lizaveta et de son panier y entre.
18 : la hache s'arrache et retombe ; la lumière devient rouge, le panier roule. 19 : ce rouge est celui du fleuve ; on court le long du quai."""
import sys; ARG3=sys.argv[1:]; sys.argv=['x']
from theorie import *
import suite as SU
import cage
from cage import Cam,T,F_,L_,E_,IV,O1,O2,O3,BR,BB,AU,N1,N0,RO,RB,LP,GI,HM,PL_,PH,WF
DEB3,FIN3=29.2,42.87; TR=35.17; CHOC=36.36                       # la chaîne casse ; le coup
lisse=lambda a,b,t: (lambda u: u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
D0,D1=410.,160.                                                 # la distance à la porte : au pied de l'escalier, devant la chaîne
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
def angle(t): return 48*lisse(34.0,35.0,t)+(1.2*math.sin(26*(t-34.96))*math.exp(-9*(t-34.96)) if t>34.96 else 0)+(52*lisse(TR,TR+.3,t))
def cloche(t):
    """On tire la corde, la cloche se balance, le battant suit en retard."""
    if t<31.88: return 0.,0.,()
    x=t-32.06; tir=9*lisse(31.88,32.04,t)*(1-lisse(32.06,32.3,t)); return (19*math.exp(-.95*x)*math.sin(2*math.pi*1.9*x) if x>0 else 0.),tir,()
ALLUME=(29.2,30.8)
def flamme(t): return .2+.3*lisse(29.5,29.9,t)+.5*lisse(29.6,ALLUME[1],t)                      # la force de la lanterne : le tranchant devient sa flamme, puis la pierre sort du noir
def elle(c,t):
    """Elle vient de la droite, se montre dans l'ouverture ; quand la chaîne casse, elle recule et sort."""
    r=max(0.,(t-TR)/.62); x=mix(86,50,lisse(34.1,34.9,t))+92*r**1.8; w=-15-60*min(1,r)
    if r>1.4 or c.D-w<8: return ''
    X,Y=c(x,1.*math.sin(2.6*t) if r==0 else 0.,w); k=1.2*c.k(w); return g(f'translate({X:.1f} {Y:.1f}) rotate({1.1*math.sin(1.7*t)+8*min(1,2*r):.2f}) scale({-k:.4f} {k:.4f})',cage.usuriere_(90,40))
def maillon(x,y,an,k,face,l=1.):
    """Un maillon de fer : de face, un anneau allongé ; de chant, une barre ronde. Le même fer, la même lumière d'en haut à gauche."""
    n0,a,b=cage.rampe_(cage.PIERRE,0.),cage.rampe_(cage.PIERRE,.36*l),cage.rampe_(cage.PIERRE,.86*l)
    if face: s=f'<path fill-rule="evenodd" d="M-15 -10.5H15A10.5 10.5 0 0 1 15 10.5H-15A10.5 10.5 0 0 1 -15 -10.5ZM-14.4 -3.6A3.6 3.6 0 0 0 -14.4 3.6H14.4A3.6 3.6 0 0 0 14.4 -3.6Z" fill="{n0}"/><path fill-rule="evenodd" d="M-14.8 -9H14.8A9 9 0 0 1 14.8 9H-14.8A9 9 0 0 1 -14.8 -9ZM-14.4 -5A5 5 0 0 0 -14.4 5H14.4A5 5 0 0 0 14.4 -5Z" fill="{a}"/><path d="M-19.6 2.4C-21.6 -3.4 -18.4 -7.4 -14.4 -7.4H13" fill="none" stroke="{b}" stroke-width="1.7" stroke-linecap="round"/>'
    else: s=f'<path d="M-17 -5H17A5 5 0 0 1 17 5H-17A5 5 0 0 1 -17 -5Z" fill="{n0}"/><path d="M-16.6 -3.5H16.6A3.5 3.5 0 0 1 16.6 3.5H-16.6A3.5 3.5 0 0 1 -16.6 -3.5Z" fill="{a}"/><path d="M-16 -1.9H15" stroke="{b}" stroke-width="1.5" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({an:.1f}) scale({k:.3f})">{s}</g>'
PAS_=27.                                                        # l'entraxe de deux maillons
def enfile(P,k):
    """Des maillons enfilés le long d'une ligne : les anneaux de chant passent dans les anneaux de face."""
    D_=[math.dist(a,b) for a,b in zip(P,P[1:])]; L=sum(D_); n=max(2,int(round(L/(PAS_*k)))); S_=np.r_[0,np.cumsum(D_)]; X=[p_[0] for p_ in P]; Y=[p_[1] for p_ in P]; q=[]
    for i in range(n):
        a,b=L*i/n,L*(i+1)/n; x0,x1=np.interp([a,b],S_,X); y0,y1=np.interp([a,b],S_,Y); q.append(((x0+x1)/2,(y0+y1)/2,math.degrees(math.atan2(y1-y0,x1-x0)),i%2==0))
    return ''.join(maillon(x,y,an,k,f) for x,y,an,f in q if f)+''.join(maillon(x,y,an,k,f) for x,y,an,f in q if not f)
def chaine(c,t):
    """La chaîne de sûreté, tendue entre le mur et le dos de la porte. Elle casse en un seul point : chaque moitié retombe et bat contre son attache, un maillon saute."""
    xb,wb=cage.bord(angle(t)); a=c(PL_-1,118.,-8.); b=c(xb-2,112.,wb+3); k=c.k(-30.)*.27; x=t-TR
    if angle(t)<4: return ''
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); L0=300.*c.k(-30.)/3.6; fl=.42*math.sqrt(max(0.,L0*L0-min(L,L0)**2)) if L<L0 else 0.; fl=max(fl*.8,7.)
    pt=lambda u: (a[0]+dx*u,a[1]+dy*u+fl*4*u*(1-u))
    if x<=0: return enfile([pt(i/30) for i in range(31)],k)
    s=''; K=.44; A_=lambda th: (math.cos(th),math.sin(th))
    for (ox,oy),sens,l_ in ((a,math.pi+.08,L0*K),(b,.0,L0*(1-K)-20)):      # chaque bout tombe comme un fouet
        P=[(ox,oy)]; n=16
        for i in range(n):
            r=i/n; tt=max(0.,x-.05*r); f_=1-math.exp(-(tt/.13)**1.5); bas=math.pi/2; th=mix(sens,bas,f_) if sens<1 else mix(sens,bas,f_); th+=(.9*math.exp(-3.2*tt)*math.sin(11*tt-2.2*r))*(1 if sens<1 else -1)*(tt>0); P.append((P[-1][0]+math.cos(th)*l_/n,P[-1][1]+math.sin(th)*l_/n))
        s+=enfile(P,k)
    m=pt(K)
    if x<.6: s+=maillon(m[0]-210*x,m[1]-620*x+2300*x*x,40+720*x,k*(1+.7*x),True)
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
def incline(t,s): a=penche(t); return g(f'translate(540 680) rotate({a:.3f}) scale({1+.016*abs(a):.4f}) translate(-540 -680)',s) if abs(a)>.01 else s
def pt_incline(t,q): a=penche(t); k=1+.016*abs(a); r=math.radians(a); x,y=(q[0]-540)*k,(q[1]-680)*k; return 540+x*math.cos(r)-y*math.sin(r),680+x*math.sin(r)+y*math.cos(r)
def plan1214(t):
    c=cam3(t); x=t-CHOC; sec=(12*math.exp(-10*x)*math.sin(75*x),15*math.exp(-9*x)*math.cos(60*x)) if x>=0 else (0,0)
    s=cage.decor(c,angle(t),dedans=noir15(c,t)+ombre15(c,t)+elle(c,t)+(chaine(c,t) if c.D>8 else ''),cloche=cloche(t),f=flamme(t),t=t,arches=(150.,262.))+(foulard(c,t) if t<36.62 else '')
    if t>36.2: s+=sol16(c,t)
    if t>36.66: s=pose(470,640,1+.13*(1-math.exp(-(t-36.66)/5.)),470,640,s)      # on se penche lentement, sans jamais s'arrêter
    x0,y0=c(cage.LANT[0],cage.LANT[1],6.); k0=c.k(6.); fil=[pt_incline(t,(x0+a*k0,y0-(b-9)*k0)) for a,b in ((1.5,3.),(3.6,6.),(4.6,10.),(3.6,14.),(0.,18.),(-3.4,13.),(-4.4,9.),(-3.6,5.),(-1.6,2.),(0.,.5))]; s=incline(t,s); return [T_(*sec,s) if 0<=x<.6 else s,TOUT(BL),TOUT(BL)],fil
# ================================================ 16 à 18 : le plancher, vu d'en haut
PLANTE=36.74; ARR=40.05; CHOC2=40.93                            # le fer se plante ; il s'arrache ; il retombe
WL=WF-150                                                       # le plancher va plus loin que l'image, vu d'en haut
def plancher(c,l,cols):
    """Le plancher, dans la vraie perspective du décor ; l : l'encre ; cols : ses deux teintes."""
    pr=c.pres(); s=F_([c(-420,0,WL),c(420,0,WL),c(420,0,pr),c(-420,0,pr)],T(N0,0)); R=random.Random(8)
    for i in range(-9,9):
        a=i*26; s+=F_([c(a,0,WL),c(a+25,0,WL),c(a+25,0,pr),c(a,0,pr)],T(cols[0] if i%3 else cols[1],l))
        for _ in range(7): x,w=a+R.uniform(3,22),R.uniform(WL,60); L=R.uniform(14,44); s+=L_([c(x,0,w),c(x+R.uniform(-.6,.6),0,w+L)],T(cols[1] if i%3 else N0,l if i%3 else max(0,l-1)),R.uniform(1.6,3.2))
        w=WL+R.uniform(20,120); s+=L_([c(a,0,w),c(a+25,0,w)],T(N0,0),3)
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
    for x,w,dx,dw,n,l in ((23,-94,-1.8,-11,6,3.2),(23,-98,2.6,13,9,3.2),(21,-116,-9,-5,4,1.6),(27,-72,9,5,4,1.6),(19,-128,8,-7,3,1.3)): s+=branche(x,w,dx,dw,n,l,u)[0]
    return s
def eclats(c,t):
    x=t-PLANTE; s=''
    if not 0<x<.7: return s
    R=random.Random(4)
    for i in range(16): a=R.uniform(0,6.28); v=R.uniform(260,900); q=1-math.exp(-x/.16); X,Y=c(23,0,-98); X+=v*math.cos(a)*q; Y+=v*math.sin(a)*q+500*x*x; r=R.uniform(16,44)*(1-x/.7); an=a+9*x*R.uniform(-1,1); s+=F_([(X+r*math.cos(an),Y+r*math.sin(an)),(X+r*.24*math.cos(an+1.6),Y+r*.24*math.sin(an+1.6)),(X-r*.7*math.cos(an),Y-r*.7*math.sin(an))],T((RO,O2,RB)[i%3]))
    return s
def hache16(c,t):
    """LA hache : elle tombe, se plante, tremble ; puis il l'arrache."""
    a=min(1,max(0,(t-36.56)/(PLANTE-36.56))); b=max(0,(t-ARR)/.42); X,Y=c(24,0,-96)
    if a<=0 or b>=1: return ''
    v=2.4*math.exp(-7*(t-PLANTE))*math.sin(46*(t-PLANTE)) if t>PLANTE else 0; h=(1-a)**1.4+b*b*(1 if b>0 else 0)+(.02*math.sin(60*(t-39.8)) if 39.8<t<ARR else 0)
    T_h=f'translate({X+560*h:.1f} {Y+900*h:.1f}) rotate({-24+v+38*h:.2f}) scale({-16*(1+.9*h):.3f} {16*(1+.9*h):.3f}) translate(-15 0)'
    return g(f'translate({22+120*h:.0f} {26+150*h:.0f})',g(T_h,S(OH,T(N0,0),.5)))+g(T_h,hache().replace('fill="'+J0,'fill="'+J0))
LIZ=[(-10.4,-153),(-8,-162),(0,-168),(9,-164.6),(13.4,-154),(14.6,-145),(21.5,-133,1),(12.6,-134.4,1),(15.6,-124),(18.4,-108),(15,-92),(13,-84),(19,-62),(25,-30),(29,4),(31,30,1),(-22,30,1),(-19,0),(-14,-36),(-9.4,-66),(-7.4,-84),(-11.4,-98),(-11,-112),(-6.4,-124),(-6.2,-128,1),(-13,-122.6,1),(-11,-128.6),(-6.6,-132.6,1),(-8.8,-136.2),(-11.4,-138.4),(-11,-141),(-12.4,-142.6),(-11.6,-144.6),(-14.2,-147.2),(-11.8,-150.4)]
def lizaveta_ombre(b):
    """Son ombre, de profil : le fichu noué sous le menton, sa pointe dans le dos, la jupe large, le panier de pommes au bras. b : le balancement du panier."""
    n=T(N0,0); bras_=S([(6,-120),(12,-108),(8,-94),(-6,-86.5),(-24,-85),(-26.6,-88),(-24,-91),(-8,-94),(-2,-104)],n)
    pan=f'<path d="M-13.4 23C-13 -2 13 -2 13.4 23" fill="none" stroke="{n}" stroke-width="2.3"/>'+S([(-13,23.4),(-11,17.6),(-6,16.4),(-3,19),(0,14.6),(5,15),(7,18.6),(10,17.6),(13,23.4)],n)+F_([(-15.6,22.4),(15.6,22.4),(15.2,26),(12.6,38),(10,41),(-10,41),(-12.6,38),(-15.2,26)],n)
    return S(LIZ,n)+bras_+g(f'translate(-21.6 -88.6) rotate({b:.2f})',pan)
def lizaveta(c,t):
    """L'ombre de Lizaveta, au milieu de la porte de lumière. Elle avance, elle voit, elle se fige ; au second coup, elle n'est plus là."""
    if t<37.3: return ''
    u=1-(1-min(1,max(0,(t-37.3)/1.6)))**1.7; pas=(1-u)*math.sin(2*math.pi*1.7*(t-37.4))+.35*math.sin(1.9*t); f=lisse(40.76,40.98,t); w=mix(190,66,u)+230*f; fige=.9*math.sin(34*t)*math.exp(-1.4*(t-39.5)) if t>39.5 else 0
    X,Y=c(3.,0,w); k=c.k(-50,0)*.84; return g(f'translate({X:.1f} {Y:.1f}) rotate({1.6*pas+fige-7*f:.2f} 0 0) scale({k:.3f} {k*1.02:.3f})',lizaveta_ombre(5*pas+3*fige))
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
    """Les pans reviennent ; entre eux, il ne reste que le tranchant. Il rapetisse : c'est la flamme de la lanterne."""
    R12,fil=plan1214(t); u=lisse(29.28,29.60,t); v=lisse(29.28,29.55,t); w=lisse(29.40,30.10,t); gl=1+.075*max(0,min(t,30.9)-27.4)/(FIN2-27.4); G=lambda x,y: (540+(x-540)*gl,560+(y-560)*gl)
    a_=2.8*math.sin(2.3*(t-28.5))*math.exp(-.3*max(0,t-28.5)); ra,rb=math.radians(a_),math.radians(5)
    def lame(x,y): X,Y=484+15.4*(x*math.cos(rb)-y*math.sin(rb)),482+15.4*(x*math.sin(rb)+y*math.cos(rb)); X,Y=X-540,Y-60; return G(540+X*math.cos(ra)-Y*math.sin(ra),60+X*math.sin(ra)+Y*math.cos(ra))
    m=lambda p0,p1,q: (mix(p0[0],p1[0],q),mix(p0[1],p1[1],q))
    but=fil
    fer_=[m(lame(*q),r,v) for q,r in zip(LAME,but)]
    g_,d_=bords(1.); g_=[G(*q) for q in g_]; d_=[G(*q) for q in d_]; M_=8
    Lx=[lame(*q) for q in LAME]; moy=lambda P,i: sum(q[i] for q in P)/len(P); dx,dy=moy(fer_,0)-moy(Lx,0),moy(fer_,1)-moy(Lx,1); xm=moy(fer_,0); inc=lambda y: xm+.05*(y-Lx[3][1])      # les deux pans viennent se rejoindre sur le tranchant
    gauche=[m(q,(inc(q[1]),q[1]),u) for q in g_]; droite=[m(q,(inc(q[1]),q[1]),u) for q in d_]
    trou=[*droite,*gauche[::-1]]; R_=[]
    for n in (0,1,2):
        s=TOUT(J8) if n==0 else TOUT(NN)
        if u>=1: s+=R12[n]
        if u<1:
            if n==0:
                s+=clip(poly(trou),TOUT(RS)+T_(dx,dy,pose(540,560,gl,540,560,doublure()+g(f'rotate({a_:.3f} 540 60)',tr('M540 40C500 220 452 360 440 470Q470 560 528 512C545 400 552 240 548 40',J8,13)+tr('M540 40C500 220 452 360 440 470Q470 560 528 512C545 400 552 240 548 40',J1,5)+g('translate(484 482) rotate(5) scale(15.4)',hache().replace(J0,J8))))))
                for L_ in (gauche,droite): s+=tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L_),J2,7*(1-u)+.01)
                for y in (700+(y_+62)*KF for y_ in BOUT):
                    x=540+3.3*KF+(ouv_x(y)-540)*1.02; X,Y=G(x+330*u,y); s+=el(X,Y,31,31,J3)+el(X,Y,21,21,'none',J5,4.6)+el(X-8,Y,4.6,4.6,J8)+el(X+8,Y,4.6,4.6,J8)
            else: s+=clip(poly(trou),T_(dx,dy,pose(540,560,gl,540,560,Z((540,40),(760,40),(960,820),(330,1120),(250,760)))) if n==1 else TOUT(BL))+(''.join(O(*G(540+3.3*KF+(ouv_x(700+(y_+62)*KF)-540)*1.02+330*u,700+(y_+62)*KF),42) for y_ in BOUT) if n==2 else '')
        if v<1: s+=D(fer_,J0) if n==0 else Z(*fer_)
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
