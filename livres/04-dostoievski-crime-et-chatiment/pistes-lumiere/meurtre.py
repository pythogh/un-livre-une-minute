"""Crime et Châtiment, morceau 3 animé, première partie (plans 12 à 15), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
11 → 12 : le manteau se referme ; il ne reste que le tranchant, qui est le fil de lumière de sa porte, en haut de l'escalier.
12 → 15 : une seule prise, dans ses yeux. On monte de vraies marches (celles du plan 1), la sonnette tinte, la porte s'entrouvre, la chaîne casse, on entre ;
sur le papier peint, notre ombre lève la hache et l'abat. Ni table, ni pièces, ni victime : le foulard rouge tombe seul dans la lumière."""
import sys; ARG3=sys.argv[1:]; sys.argv=['x']
from theorie import *
import suite as SU
DEB3,FIN3=29.2,37.0
lisse=lambda a,b,t: (lambda u: u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
# ================================================ la caméra : une seule ligne, de l'escalier à la porte
M13=6.2; F3=2500.                                               # une unité du couloir vaut 6,2 points de la planche 13
FOC=760.; D0,D14=318.,92.                                       # la focale ; la distance à la porte, au pied et devant la chaîne
LP,GI,HM=78.,28.,17.                                           # le palier, le giron, la hauteur d'une marche
def _route():
    u=np.linspace(28,40,12001); a=np.clip((u-29.45)/.7,0,1); v=np.where(u<31.75,60*a*a*(3-2*a),6+54*np.exp(-(u-31.75)/1.15)); L=np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(u))]; q=(D0-D14)/np.interp(35.15,u,L); return u,L*q,v*q
_R=_route(); TR=35.17                                           # TR : la chaîne casse
def sol12(D): return -HM/GI*12*math.log(1+math.exp((D-LP-4)/12))      # la pente que suit son œil
def cam3(t):
    """(distance parcourue, x de l'œil, hauteur de l'œil, x et y du point de fuite, penché)"""
    L=float(np.interp(min(t,TR+.1),*_R[:2])); D=D0-L; vit=float(np.interp(t,_R[0],_R[2]))/60*(t<TR); r=max(0.,min(1.,(t-TR)/.75)); w=1-(1-r)**2.4 if r>0 else 0.; w=w*min(1,r/.12)
    if t>TR: D=mix(D,-8,w)-9*max(0,t-TR-.5)
    oeil=160+sol12(D)+2.2*math.sin(2*math.pi*(D-LP)/GI)*min(1,vit*1.3)*(D>LP-10)
    return 1-D/FOC,mix(-37,2,lisse(0,.7,r)),oeil,520,500,0.
def P_(c,x,h,z): k=1/max(z-c[0],.0006); return (c[3]+(x-c[1])*k,c[4]+(c[2]-h)*k)
def plan13(c,z,s):
    """Un plan parallèle au mur du fond, dessiné dans les points de la planche 13, placé à la distance z."""
    k=1/max(z-c[0],.0006); return g(f'translate({c[3]-(27+c[1])*k:.2f} {c[4]+c[2]*k:.2f}) scale({k/M13:.5f}) translate(-656 -1400)',s)
def penche(c,s): return g(f'translate(540 680) rotate({c[5]:.3f}) scale({1.13-.13*(1+c[5]/5):.4f}) translate(-540 -680)',s)
# ================================================ 12 : l'escalier, de vraies marches : la contremarche dans l'ombre, le dessus dans la lumière
XE,XT0,XT1=128.,-62.,74.                                        # la demi-largeur de l'escalier ; les bords du tapis
def pj(c,x,h,w): return P_(c,x,h,1-w/FOC)                          # w : la distance à la porte
def faces(D):
    """Du haut vers nous : ('d', niveau, loin, près) un dessus, ('c', haut, bas, w) une contremarche."""
    pres=D-13; F=[('d',0.,0.,min(LP,pres))]
    i=0
    while LP+GI*i<pres: w=LP+GI*i; F+=[('c',-HM*i,-HM*(i+1),w),('d',-HM*(i+1),w,min(w+GI,pres))]; i+=1
    return F
def bande(c,f,x0,x1,x2=None,x3=None):
    """Un morceau de face, de x0 à x1 ; (x2, x3) : les mêmes bords, côté près."""
    x2,x3=x0 if x2 is None else x2,x1 if x3 is None else x3
    return [pj(c,x0,f[1],f[2]),pj(c,x1,f[1],f[2]),pj(c,x3,f[1],f[3]),pj(c,x2,f[1],f[3])] if f[0]=='d' else [pj(c,x0,f[1],f[3]),pj(c,x1,f[1],f[3]),pj(c,x1,f[2],f[3]),pj(c,x0,f[2],f[3])]
def couloir(c,t):
    D=FOC*(1-c[0]); pres=D-13; s=TOUT(J8); R=random.Random(41); pente=lambda w: -HM/GI*max(0,w-LP); W=[0.]+[w for w in (LP,) if w<pres]+[pres]
    for sg in (-1,1):                                         # les murs, le limon, la rampe et ses barreaux suivent la pente
        X=sg*XE; s+=D_([pj(c,X,330,w) for w in (0.,pres)]+[pj(c,X,pente(w)-40,w) for w in W[::-1]],J7 if sg>0 else J6)
        s+=D_([pj(c,X,pente(w)+20,w) for w in W]+[pj(c,X,pente(w)-40,w) for w in W[::-1]],J8)
        V=X-sg*7; w=10.
        while w<pres: a,b=pj(c,V,pente(w)+86,w),pj(c,V,pente(w)-2,w); s+=tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}',J8 if sg<0 else J5,max(1.2,2.4*FOC/(D-w)*.8)); w+=14
        h_=[pj(c,V,pente(w)+93,w) for w in W]; b_=[pj(c,V,pente(w)+85,w) for w in W]; s+=D_(h_+b_[::-1],J5)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in h_),J2,4)
    for f in faces(D):
        dessus=f[0]=='d'; w=f[2] if dessus else f[3]; k=FOC/max(13,D-w)
        if dessus and f[1]>c[2]-1: continue                   # plus haut que l'œil : on n'en voit pas le dessus
        s+=D_(bande(c,f,-XE+4,XE-4),J4 if dessus else J7)+D_(bande(c,f,XT0,XT1),RD if dessus else RS)
        for a,b in ((XT0,XT0+8),(XT1-8,XT1)): s+=D_(bande(c,f,a,b),J2 if dessus else J4)
        if dessus:
            for _ in range(5): x=R.uniform(-XE+10,XE-40); x=x if x<XT0-30 or x>XT1 else XT1+8+abs(x)%30; q=mix(f[2],f[3],R.uniform(.25,.8)); a,b=pj(c,x,f[1],q),pj(c,x+R.uniform(10,26),f[1],q); s+=trait(*a,*b,min(5,.5*k),J6,random.Random(7))
        else:                                                 # le nez de la marche : une arête claire, et l'ombre qu'il porte dessous
            a,b=pj(c,-XE+4,f[1],w),pj(c,XE-4,f[1],w); e=min(16,2.6*k); s+=bloc(a[0],a[1],b[0]-a[0],e*1.5,J8,.75,a=0)+bloc(a[0],a[1]-e*.35,b[0]-a[0],max(1.6,e*.55),J1,a=0)
    return s
D_=lambda P,t_: D([(round(x,1),round(y,1)) for x,y in P],t_)
OMB=[(x*1.22,172*v) for x,v in notre_ombre()]
HL,ZL,XL=215.,200.,48.                                          # la lumière du bas de l'escalier, derrière nous : sa hauteur, son recul, son décalage
def ombre12(c,mur=0.):
    """Notre ombre, vraiment projetée : couchée sur les marches, debout sur la porte ; mur : où est le mur du fond."""
    D=FOC*(1-c[0]); g0=c[2]-160 if mur==0 else 0.; O=[]; F=faces(D)[::-1] if mur==0 else []
    for x,h in OMB:
        s_=None
        for f in F:                                           # de près en loin : la première face que le rayon touche
            if f[0]=='d':
                if h<HL-1e-3:
                    q=(HL-(f[1]-g0))/(HL-h); w=D-ZL*(q-1)
                    if f[2]<=w<=f[3]+(14 if f[3]>D-14 else 0): s_=q; break
            else:
                q=1+(D-f[3])/ZL; y=HL+q*(h-HL)+g0
                if f[2]<=y<=f[1]: s_=q; break
        if s_ is None: s_=1+(D-mur)/ZL
        w=max(mur,D-ZL*(s_-1)); w=min(w,D-9); O.append(pj(c,c[1]+XL+s_*(x-XL),HL+s_*(h-HL)+g0,w))
    return O
# ================================================ 13, 14 : le palier ; un seul décor, dans les points de la planche 13
PAN=[(-330,640),(562,40),(562,580),(-330,1180)]                 # le pan de lumière sur le mur du palier
@functools.lru_cache(None)
def mur13():
    s=bloc(-330,-500,2000,1900,J5,a=0)+D(PAN,J3)
    for i in range(-6,31):
        for j in range(-8,16):
            x=20+i*56+(j%2)*28; y=30+j*66; s+=tulipe(x,y,1.1,J4 if (y-640)*892+600*(x+330)>0 and (y-1180)*892+600*(x+330)<0 else J7)
    s+=bloc(-330,1010,2000,390,J7,a=0)+tr('M-330 1010H1670',J3,5)+''.join(bloc(x,1046,150,318,J6,a=0)+tr(f'M{x} 1364V1046H{x+150}',J4,3) for x in range(-176,1600,186) if x+150<560 or x>1270)
    # le chambranle
    return s+bloc(562,-114,38,1514,J8,a=0)+bloc(600,-76,42,1476,J6,a=0)+tr('M600 -76V1400',J3,5)+bloc(562,-114,692,38,J8,a=0)+bloc(600,-76,616,16,J6,a=0)+bloc(1200,-76,16,1476,J6,a=0)+bloc(1216,-114,38,1514,J8,a=0)
YP0,YP1,XG,XD=-60.,1400.,656.,1200.
def vantail_(c,o):
    """La porte rouge, sur ses gonds à droite ; o : l'angle, en degrés. Rend le dessin, et le quadrilatère."""
    ca,sa=math.cos(math.radians(o)),math.sin(math.radians(o)); L_=(XD-XG)/M13
    def Q(x,y):
        u=(XD-x)/M13; return P_(c,(XD-656)/M13-27-u*ca,(1400-y)/M13,1+u*sa/F3*1.0)
    q=lambda *P: [Q(*a) for a in P]; k=1/max(1-c[0],.004)/M13; R=random.Random(52); lw=lambda w: max(.7,w*k)
    s=D(q((XG,YP0),(XD,YP0),(XD,YP1),(XG,YP1)),RD)
    for _ in range(120): a,b=R.uniform(XG+8,XD-8),R.uniform(YP0+8,YP1-140); h=R.uniform(40,120); (x0,y0),(x1,y1)=Q(a,b),Q(a+R.uniform(-3,3),b+h); s+=trait(x0,y0,x1,y1,lw(2.8),RS if R.random()<.75 else J8,R)
    for x,y,w,h in ((716,60,400,430),(716,560,400,520)):
        s+=D(q((x,y),(x+w,y),(x+w,y+h),(x,y+h)),J8)+D(q((x+5,y+5),(x+w-5,y+5),(x+w-5,y+h-5),(x+5,y+h-5)),RS)+D(q((x+20,y+20),(x+w-12,y+20),(x+w-12,y+h-12),(x+20,y+h-12)),RD)
        l=lambda P,t_,w_: tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in q(*P)),t_,lw(w_)); s+=l(((x+20,y+h-12),(x+20,y+20),(x+w-12,y+20)),J8,3)+l(((x+22,y+h-10),(x+w-10,y+h-10),(x+w-10,y+22)),J2,2.4)
    x,y=Q(694,638); s+=el(x,y+2*k,15*k,15*k,J8)+el(x,y,12*k,12*k,J2)+el(x-3*k,y-3*k,4*k,4*k,J0)+D(q((684,676),(704,676),(704,720),(684,720)),J8); x,y=Q(694,690); s+=el(x,y,5*k,5*k,J3)+D(q((692,690),(696,690),(699,708),(689,708)),J3)
    a,b=Q(XG,YP0),Q(XG,YP1); e=26*k*sa; return D([(a[0]-e,a[1]),a,b,(b[0]-e,b[1])],J5)+tr(f'M{a[0]-e:.1f} {a[1]:.1f}V{b[1]:.1f}',J0,max(1,5*k))*(sa>.02)+s,[(a[0]-e,a[1]),Q(XD,YP0),Q(XD,YP1),(b[0]-e,b[1])],Q
def angle(t): return 60*lisse(34.05,35.0,t)+(1.1*math.sin(26*(t-34.95))*math.exp(-9*(t-34.95)) if t>34.95 else 0)+(52*min(1,(t-TR)/.3)**.8 if t>TR else 0)
def tinte(t): return 15*math.exp(-1.15*(t-32.1))*math.sin(2*math.pi*2.3*(t-32.1)) if t>32.1 else 0.
def sonnette(t):
    a=tinte(t); tir=16*lisse(31.9,32.08,t)*(1-lisse(32.08,32.3,t)); sw=3*math.sin(9*(t-32.1))*math.exp(-1.2*(t-32.1)) if t>32.1 else 0.; f=26*math.exp(-1.6*max(0,t-32.1))*(t>32.1)
    r=f'M200 174C250 {110+tir:.1f} 330 {120+tir:.1f} 332 {196+tir:.1f}C334 {236+tir:.1f} 290 {236+tir:.1f} 294 {204+tir:.1f}C298 {176+tir:.1f} 330 {190+tir:.1f} 330 {262+tir:.1f}'
    s=el(200,176,26,26,J8)+el(200,174,21,21,J4)+el(200,174,8,8,J8)+tr(r,J8,17)+tr(r,J2,8)+g(f'translate(0 {tir:.1f}) rotate({a:.2f} 330 262)',cloche(2.0,332,356,0))
    if t>32.1:
        for i in range(3):
            u=((t-32.1)*1.15-i*.33); 
            if 0<u<2.6: u%=1; q=120+120*u; w=6*(1-u)*min(1,8*u)*math.exp(-.35*(t-32.1)); s+=''.join(tr(f'M{336+sg*q*math.cos(.34):.0f} {356-q*math.sin(.34):.0f}A{q:.0f} {q:.0f} 0 0 {1 if sg>0 else 0} {336+sg*q*math.cos(.34):.0f} {356+q*math.sin(.34):.0f}',(J0,J1,J2)[i],w) for sg in (-1,1) if w>.4)
    c_=f'M200 200C{196+sw:.1f} 330 {204-sw:.1f} {420+tir:.1f} 190 {520+tir:.1f}'; s+=tr(c_,J8,7)+tr(c_,J1,3)+g(f'translate(0 {tir:.1f}) rotate({1.4*sw:.2f} 190 520)',S([(180,520,1),(200,520,1),(206,548),(200,600,1),(180,600,1),(174,548)],RD)+S([(180,520,1),(188,520,1),(184,548),(186,600,1),(180,600,1),(174,548)],RS)+''.join(tr(f'M{x} 600v20',RD,3) for x in (181,186,191,196,200)))
    return s
WF=-150.                                                        # le mur du fond de sa pièce, derrière la porte
def piece15(c,t):
    """Sa pièce : le papier peint à tulipes, un pan d'ombre, le plancher rouge du 16. Rien d'autre."""
    D=FOC*(1-c[0]); k=FOC/(D-WF); q=lambda P: [pj(c,x,h,WF) for x,h in P]; s=TOUT(J8)+D_(q(((-420,460),(420,460),(420,0),(-420,0))),J2)
    s+=D_(q(((-130,460),(420,460),(420,0),(90,0))),J1)
    for i in range(-24,26):
        for j in range(-11,17):
            x,y=pj(c,i*13+(j%2)*6.5,292-j*15,WF)
            if -30<x<1110 and -30<y<1390: s+=tulipe(x,y,.27*k,J3)
    s+=D_(q(((-420,34),(420,34),(420,0),(-420,0))),J5); a,b=pj(c,-420,34,WF),pj(c,420,34,WF); s+=tr(f'M{a[0]:.0f} {a[1]:.1f}H{b[0]:.0f}',J8,max(2,.8*k))
    pr=min(D-13,0.)
    if pr>WF:
        for i in range(-16,17): s+=D_([pj(c,i*24,0,WF),pj(c,i*24+23.2,0,WF),pj(c,i*24+23.2,0,pr),pj(c,i*24,0,pr)],RD if i%3 else RS)
    return s
def elle14(c,t):
    """Elle se montre derrière la chaîne ; quand elle casse, elle recule et sort de la lumière, par la droite."""
    x=mix(1010,846,lisse(34.2,35.0,t)); r=max(0.,(t-TR)/.62); X=(x-656)/M13-27+95*r**2; w=-9-62*min(1,r)**1.1; D=FOC*(1-c[0]); k=FOC/max(4.,D-w)
    if r>1.5 or D-w<5: return ''
    a=pj(c,X,1.2*math.sin(2.6*t) if r==0 else 0,w); return g(f'translate({a[0]:.1f} {a[1]:.1f}) rotate({1.2*math.sin(1.7*t)+9*min(1,r*2):.2f}) scale({-1.18*k:.4f} {1.18*k:.4f})',usuriere_buste())
# ================================================ 15 : notre ombre lève la hache, et l'abat
CHOC=36.36
def phi(t): return mix(150,4,lisse(35.36,35.96,t))-9*lisse(35.96,36.14,t) if t<36.14 else mix(-5,124,min(1,(t-36.14)/(CHOC-36.14))**2.2)
def ombre15(c,t):
    if t<TR+.12: return ''
    k=FOC/(FOC*(1-c[0])-WF); O=ombre12(c,WF); X,Y=pj(c,c[1]-15,66,WF); x=t-CHOC; b=7*lisse(36.14,CHOC,t); s=g(f'rotate({b:.2f} {X:.1f} {Y+300:.1f})',D_(O,J8)+D_([pj(c,c[1]+x_,h_,WF) for x_,h_ in ((-60,46),(-12,46),(12.5,17),(20,-160),(-92,-160),(-84.5,17))],J8))
    if t>35.34: s+=g(f'translate({X:.1f} {Y:.1f}) rotate({phi(t)+(3*math.exp(-14*x)*math.sin(60*x) if x>0 else 0):.2f}) scale({2.75*k:.3f}) translate(-.5 -43)',hache().replace(J0,J8).replace(J3,J8))
    return s
def foulard(c,t,n=0):
    """Tout ce qui reste d'elle : il tombe, en se balançant, dans la lumière."""
    u=(t-36.34)/1.25
    if u<=0: return ''
    X=850-90*min(1,u*1.25)+80*math.sin(6.2*u); Y=-150+1500*u**1.25; an=-30+42*math.sin(6.2*u+.7); T=f'translate({X:.1f} {Y:.1f}) rotate({an:.2f}) scale(1.5 {1.5*(.72+.28*math.cos(6.2*u)):.3f})'
    if n: return g(T,S(CH,BL))
    return g(T,S(CH,RD)+S([(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(18,20),(0,-20)],RS))
def chaine(c,Q,t):
    a=P_(c,(628-656)/M13-27,(1400-826)/M13,1); b=Q(690,836); k=1/max(1-c[0],.004)/M13; k0=1/(1-cam3(35.1)[0])/M13; s=''; a=(a[0]+4*k,a[1])      # vissée à l'intérieur : le montant et la porte cachent ses deux bouts
    pl=lambda x,y: bloc(x-14*k,y-35*k,28*k,70*k,J8,a=0)+bloc(x-11*k,y-31*k,22*k,62*k,J2,a=0)+el(x,y-20*k,4*k,4*k,J8)+el(x,y+20*k,4*k,4*k,J8)
    N=11; long=mix(300,232,0)*k; dx=b[0]-a[0]; fl=.5*math.sqrt(max(0.,(1.16*230*k0*(k/k0))**2-dx*dx))*.75; casse=t-TR
    if casse<=0:
        P=[(mix(a[0]+4*k,b[0]+34*k,u),mix(a[1],b[1],u)+max(fl,16*k)*math.sin(math.pi*u)) for u in [q/N for q in range(N+1)]]
        for i,(p0,p1) in enumerate(zip(P,P[1:])): s+=maillon((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,k*.78,math.degrees(math.atan2(p1[1]-p0[1],p1[0]-p0[0])),i)
    elif casse<.4:                                            # elle casse : les maillons volent
        R=random.Random(7)
        for i in range(N): u=(i+.5)/N; vx,vy=R.uniform(-900,900),R.uniform(-1300,-100); s+=maillon(mix(a[0],b[0],u)+vx*casse,a[1]+16*k+vy*casse+2600*casse*casse,k*.78*(1+1.5*casse),R.uniform(0,360)+R.uniform(-900,900)*casse,i)
    return s
def maillon(x,y,k,an,i): return au(x,y,k,(el(0,0,20,11,'none',J8,13)+el(0,0,20,11,'none',J2,6)) if i%2==0 else (tr('M-18 0H18',J8,13)+tr('M-18 0H18',J1,6)),an)
CH=[(-120,-46,1),(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(-26,36),(-84,14)]
def plan1214(t):
    c=cam3(t); o=angle(t); Dm=FOC*(1-c[0]); R_=[]; vis=Dm>9; porte,quad,Q=vantail_(c,o) if vis else ('',None,None); XG_=(XD-656)/M13-27; HP=(1400-YP0)/M13
    a=pj(c,-27,HP,0); b=pj(c,-27,0,0); e=pj(c,XG_,0,0); trou=poly([a,(e[0],a[1]),e,b]) if vis else rect(-20,-20,1120,1420); ouvert=o>.02
    fil=[P_(c,(x-656)/M13-27,(1400-y)/M13,1) for x,y in ((642,YP0),(657,YP0),(657,YP1),(642,YP1))]
    x_=t-CHOC; sec=(12*math.exp(-10*x_)*math.sin(75*x_),15*math.exp(-9*x_)*math.cos(60*x_)) if x_>=0 else (0,0)
    for n in (0,1,2):
        if n==0:
            s=''
            if vis: s+=couloir(c,t)+plan13(c,1,mur13()+D([(-330,-500),(300,-20),(-20,250),(-330,560)],J8,.45)+sonnette(t))+D(ombre12(c),J8,.74)
            if ouvert: s+=clip(trou,piece15(c,t)+ombre15(c,t)+elle14(c,t)+(chaine(c,Q,t) if vis else ''))
            if vis: s+=porte+D(fil,J0)
            s+=foulard(c,t)
        else:
            s=''
            if vis:
                s+=plan13(c,1,poly_(PAN) if n==1 else poly_([(-330,480),(562,-120),(562,760),(-330,1360)]))
                for f in faces(Dm):                            # le fil de lumière descend les marches, il se casse sur chacune
                    if f[0]=='d' and f[1]>c[2]-1: continue
                    A=lambda w: (-28-.05*w,-26+.20*w) if n==1 else (-34-min(94,1.6*w),-14+min(142,1.9*w))
                    w0=f[2] if f[0]=='d' else f[3]; w1=f[3]; s+=poly_([(round(x,1),round(y,1)) for x,y in bande(c,f,*A(w0),*A(w1))])
                if n==2: s+=plan13(c,1,Z((600,-76),(900,-76),(820,1400),(600,1400)))
            if ouvert:
                j=lisse(CHOC,CHOC+.45,t); q=lambda P: poly_([tuple(round(v,1) for v in pj(c,x,h,WF)) for x,h in P]); pr=min(Dm-13,0.)
                ec=lisse(TR+.1,TR+.7,t); bas=lambda x0,x1,x2,x3: poly_([tuple(round(v,1) for v in p_) for p_ in (pj(c,x0,0,WF),pj(c,x1,0,WF),pj(c,x3,0,pr),pj(c,x2,0,pr))]) if pr>WF else ''
                g0,g1=mix(-400,mix(-40,-2,j),ec),mix(400,mix(400,96,j),ec); h0,h1=mix(-400,mix(-150,-34,j),ec),mix(400,mix(500,130,j),ec)      # la lumière se resserre après le coup
                mur=q(((g0,460),(g1-20*j,460),(g1,0),(g0+90*ec,0)))+bas(g0+90*ec,g1,g0+10,g1+30) if n==1 else q(((h0-20*ec,460),(h1,460),(h1+10,0),(h0+60*ec,0)))+bas(h0+60*ec,h1+10,h0-10,h1+50)
                s+=clip(trou,TOUT(NN)+mur)
                if vis: s+=D(quad,NN)+(clip(poly(quad),plan13(c,1,Z((600,-76),(1000,-76),(930,1400),(600,1400)))) if n==2 else '')
            if vis: s+=Z(*fil)
            s+=foulard(c,t,1)
        R_.append(T_(*sec,s) if x_>=0 else s)
    return R_,fil
# ================================================ 11 → 12 : le manteau se referme sur le tranchant
LAME=[(14.9,-10.4),(16.4,-7),(17.2,-2),(17.2,2),(16.6,6.5),(14.6,12.2),(14.3,6),(14.7,0),(14.6,-4),(14.4,-6)]
def ferme_(t):
    """Les pans reviennent ; entre eux, il ne reste que le tranchant. Il se redresse : c'est le fil de lumière de la porte."""
    R12,fil=plan1214(t); u=lisse(29.28,29.60,t); v=lisse(29.32,29.60,t); w=lisse(29.56,30.18,t); gl=1+.075*max(0,min(t,30.9)-27.4)/(FIN2-27.4); G=lambda x,y: (540+(x-540)*gl,560+(y-560)*gl)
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
