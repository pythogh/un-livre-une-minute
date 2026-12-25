"""Crime et Châtiment, morceau 3 animé, première partie (plans 12 à 15), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
11 → 12 : le manteau se referme ; il ne reste que le tranchant, qui est le fil de lumière de sa porte, tout en haut de l'escalier.
12 → 13 → 14 : on monte, dans ses yeux, d'un seul trait ; la sonnette ; la porte s'entrouvre, sans que la caméra change de route.
14 → 15 : la chaîne casse, on se jette sur elle ; son foulard emplit l'image, tombe, et découvre le comptoir où le fer s'abat."""
import sys; ARG3=sys.argv[1:]; sys.argv=['x']
from theorie import *
import suite as SU
DEB3,FIN3=30.2,37.0
lisse=lambda a,b,t: (lambda u: u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
# ================================================ la caméra : une seule ligne, de l'escalier à la porte
M13=6.2; F3=2500.                                               # une unité du couloir vaut 6,2 points de la planche 13
def _route():
    u=np.linspace(30,40,10001); v=np.where(u<31.5,1.45*np.clip((u-30.55)/.4,0,1)**2*(3-2*np.clip((u-30.55)/.4,0,1)),.085+1.365*np.exp(-(u-31.5)/.52)); L=np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(u))]; return u,L*(math.log(8.5)/np.interp(35.15,u,L)),v
_R=_route(); TR=35.17                                           # TR : la chaîne casse
def cam3(t):
    """(distance parcourue, x de l'œil, hauteur de l'œil, x et y du point de fuite, penché)"""
    d=1-math.exp(-float(np.interp(min(t,TR+.12),*_R[:2]))); e=min(1,d/(1-1/M13)); r=max(0.,min(1.,(t-TR)/.56)); w=lisse(0,.62,r)
    if r>0: d=1.0113-(1.0113-d)*math.exp(-4.6*r**1.7)
    pas=5*math.sin(2*math.pi*1.75*(t-30.9))*float(np.interp(t,_R[0],_R[2]))/1.45*(t<TR)
    return d,mix(-42*e,-8.2,w),mix(140,122.6,w),mix(520,540,w),mix(318,532,e)+pas,-5*(1-e)
def P_(c,x,h,z): k=1/max(z-c[0],.0006); return (c[3]+(x-c[1])*k,c[4]+(c[2]-h)*k)
def plan13(c,z,s):
    """Un plan parallèle au mur du fond, dessiné dans les points de la planche 13, placé à la distance z."""
    k=1/max(z-c[0],.0006); return g(f'translate({c[3]-(27+c[1])*k:.2f} {c[4]+c[2]*k:.2f}) scale({k/M13:.5f}) translate(-656 -1400)',s)
def penche(c,s): return g(f'translate(540 680) rotate({c[5]:.3f}) scale({1.13-.13*(1+c[5]/5):.4f}) translate(-540 -680)',s)
# ================================================ 12 : l'escalier
W12,PL12=132,300
ZM=[.1+.9*(math.exp(1.3*i/17)-1)/(math.exp(1.3)-1) for i in range(18)]; ZM=[-.02,.03,.065]+ZM
def couloir(c,t):
    P=lambda x,h,z: P_(c,x,h,z); d=c[0]; Zn=d+.085; W,PL=W12,PL12; s=TOUT(J8)
    zed=lambda z: max(z,Zn); R=random.Random(41)
    s+=D([P(-W,PL,1),P(W,PL,1),P(W,PL,Zn),P(-W,PL,Zn)],J8)
    for kk in (1.12,1.34,1.62,1.98,2.45,3.1,4.0,5.4):
        z=1/kk
        if z>Zn: s+=D([P(-W,PL,z),P(W,PL,z),P(W,PL-26,z),P(-W,PL-26,z)],J7)+D([P(-W,PL-26,z),P(W,PL-26,z),P(W,PL-26,z*.95),P(-W,PL-26,z*.95)],J6)
    for sg in (-1,1):
        X=sg*W; s+=D([P(X,0,1),P(X,PL,1),P(X,PL,Zn),P(X,0,Zn)],J7)
        if sg<0: s+=D([P(X,70,zed(.8)),P(X,70,Zn),P(X,205,Zn),P(X,150,zed(.45))],J5)+D([P(X,70,zed(.59)),P(X,70,Zn),P(X,168,Zn),P(X,132,zed(.36))],J3)
        k0=1.06
        while k0<8:
            for j,h in enumerate(range(92,300,30)):
                z=1/(k0*(1+.10*(j%2)))
                if z>Zn+.01:
                    k=1/(z-d); x,y=P(X,h,z); q=.0062*k; lit=sg<0 and h<118+(1/z-2.8)*5.8 and z<.476; a=(sg*(X-c[1])*q,(c[2]-h)*q*sg)
                    s+=g(f'matrix({a[0]:.4f} {a[1]:.4f} 0 {k*.62:.4f} {x:.1f} {y:.1f})',tulipe(0,8,.92,J4 if lit else J8))
            k0*=1.21
        s+=D([P(X,0,1),P(X,70,1),P(X,70,Zn),P(X,0,Zn)],J7 if sg>0 else J6)
        for a,b in zip([1.0,1.16,1.36,1.62,1.96,2.42,3.05,3.95,5.3],[1.13,1.32,1.57,1.9,2.34,2.94,3.8,5.1,7.2]):
            a,b=1/a,1/b
            if a>Zn+.005: b=max(b,Zn); q=[P(X,12,a),P(X,58,a),P(X,58,b),P(X,12,b)]; s+=D(q,J6 if sg<0 else J8)+tr('M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in q)+'Z',J4 if sg<0 else J5,max(2,.8/(a-d)))
        s+=D([P(X,70,1),P(X,76,1),P(X,76,Zn),P(X,70,Zn)],J8)+tr('M%.0f %.0fL%.0f %.0f'%(*P(X,76,1),*P(X,76,Zn)),J1 if sg<0 else J2,5)
        V=X-sg*9; s+=D([P(V,84,1),P(V,90,1),P(V,90,Zn),P(V,84,Zn)],J2 if sg>0 else J1)+D([P(V,80,1),P(V,84,1),P(V,84,Zn),P(V,80,Zn)],J5)
    for i,(z0,z1) in enumerate(zip(ZM[::-1],ZM[::-1][1:])):      # les marches, de la porte vers nous
        if z0<=Zn: break
        zm=max(mix(z0,z1,.5),Zn); z1=max(z1,Zn); e=z0-d; tR=RD if e>.2 else RS; tO=J2 if e>.42 else J3 if e>.2 else J4
        s+=D([P(-W,0,z0),P(W,0,z0),P(W,0,zm),P(-W,0,zm)],tR)+D([P(-W,0,zm),P(W,0,zm),P(W,0,z1),P(-W,0,z1)],tO)+tr('M%.0f %.0fL%.0f %.0f'%(*P(-W,0,zm),*P(W,0,zm)),J0 if e>.24 else J1,min(9,1.4+.8/(zm-d)))
        for _ in range(4):
            x=R.uniform(-W*.9,W*.7); q=mix(zm,z1,R.uniform(.3,.8)); w=R.uniform(8,22)
            if q>Zn: s+=trait(*P(x,0,q),*P(x+w,0,q),min(5,1+.4/(q-d)),J4 if e>.3 else J5,random.Random(i))
    return s+D([P(W*.42,0,1),P(W,0,1),P(W,0,Zn),P(W*.62,0,Zn)],J8,.45)
OMB=notre_ombre(1)
def ombre12(c):
    """Notre ombre : cassée par chaque marche, elle avance avec nous ; au bout, elle se relève sur le mur."""
    O=[]; dm=1-c[0]; vm=None
    if dm<.3: vm=(12*(1-math.log(1/dm)/math.log(9))+1.1)/7.6
    for x,v in OMB:
        zr=1/(9*9**(-(v*7.6-1.1)/12)); X=c[1]+34*(1-v)+(x*1.72-3)*.84; X=X if vm is None else X-16*lisse(.3,.13,dm)*v if 0 else X-14*(1-lisse(0,1,(dm-.115)/.15))
        if vm is not None and v>vm: h=138*1.39*(v-vm); O.append((c[3]+(X-c[1])/dm,c[4]+(c[2]-h)/dm))
        else:
            z=c[0]+zr; i=max(0,sum(1 for q in ZM if q<=z)-1); f=(z-ZM[i])/(ZM[min(i+1,len(ZM)-1)]-ZM[i]) if i+1<len(ZM) else 0.; jag=(0. if f<.5 else (f-.5)*2)*7.5*max(0,min(1,(.84-v)/.06))*(1 if x<24 else .25)
            O.append((c[3]+(X-c[1]+jag*.84)/zr,c[4]+140/zr+(c[2]-140)/zr))
    return O
# ================================================ 13, 14 : le palier ; un seul décor, dans les points de la planche 13
@functools.lru_cache(None)
def mur13():
    s=bloc(-330,-500,2000,1900,J5,a=0)+el(330,330,560,560,J4)+el(330,330,380,380,J3)
    for i in range(-6,31):
        for j in range(-8,16):
            x=20+i*56+(j%2)*28; y=30+j*66; e=math.hypot(x-330,y-330); s+=tulipe(x,y,1.1,J4 if e<380 else J5 if e<560 else J7)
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
@functools.lru_cache(None)
def dedans():
    return bloc(-1400,-1400,5000,2700,J2,a=0)+el(760,480,300,300,J1)+''.join(tulipe(300+i*52+(j%2)*26,-300+j*62,1.05,J3) for i in range(22) for j in range(24))+bloc(-1400,1180,5000,1900,J5,a=0)+tr('M-1400 1180H3600',J1,5)
def elle14(t):
    x=mix(985,812,lisse(34.2,35.0,t)); r=lisse(TR,TR+.35,t); return g(f'translate({x+14*r:.1f} {1254+2*math.sin(2.6*t)-6*r:.1f}) rotate({1.2*math.sin(1.7*t)+7*r:.2f} 0 -400) scale(-6 6)',usuriere_buste())
def chaine(c,Q,t):
    a=P_(c,(628-656)/M13-27,(1400-826)/M13,1); b=Q(690,836); k=1/max(1-c[0],.004)/M13; k0=1/(1-cam3(35.1)[0])/M13; s=''
    pl=lambda x,y: bloc(x-14*k,y-35*k,28*k,70*k,J8,a=0)+bloc(x-11*k,y-31*k,22*k,62*k,J2,a=0)+el(x,y-20*k,4*k,4*k,J8)+el(x,y+20*k,4*k,4*k,J8)
    s+=pl(*a)+pl(*b); N=11; long=mix(300,232,0)*k; dx=b[0]-a[0]; fl=.5*math.sqrt(max(0.,(1.16*230*k0*(k/k0))**2-dx*dx))*.75; casse=t-TR
    if casse<=0:
        P=[(mix(a[0]+10*k,b[0]-10*k,u),mix(a[1],b[1],u)+max(fl,16*k)*math.sin(math.pi*u)) for u in [q/N for q in range(N+1)]]
        for i,(p0,p1) in enumerate(zip(P,P[1:])): s+=maillon((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,k*.78,math.degrees(math.atan2(p1[1]-p0[1],p1[0]-p0[0])),i)
    elif casse<.4:                                            # elle casse : les maillons volent
        R=random.Random(7)
        for i in range(N): u=(i+.5)/N; vx,vy=R.uniform(-900,900),R.uniform(-1300,-100); s+=maillon(mix(a[0],b[0],u)+vx*casse,a[1]+16*k+vy*casse+2600*casse*casse,k*.78*(1+1.5*casse),R.uniform(0,360)+R.uniform(-900,900)*casse,i)
    return s
def maillon(x,y,k,an,i): return au(x,y,k,(el(0,0,20,11,'none',J8,13)+el(0,0,20,11,'none',J2,6)) if i%2==0 else (tr('M-18 0H18',J8,13)+tr('M-18 0H18',J1,6)),an)
CH=[(-120,-46,1),(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(-26,36),(-84,14)]
def foulard(t,n=0):
    """Il part de l'image pleine et tombe sur le comptoir. (T0F : il emplit l'image.)"""
    u=max(0.,min(1.,(t-T0F)/.80)); w=1-(1-u)**2.2; k=math.exp(mix(math.log(17),0,1-(1-u)**3.2)); X=mix(500,610,w)+70*math.sin(5.2*u)*(1-u); Y=mix(690,1128,u**1.7); an=mix(-64,-9,w)+20*math.sin(7*u)*(1-u); f=mix(1.,.8/1.12,lisse(.6,1,u))
    T=f'translate({X:.1f} {Y:.1f}) rotate({an:.2f}) scale({1.12*k:.4f} {1.12*k*f:.4f})'
    if n: return g(T,S(CH,BL))
    pli=S([(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(18,20),(0,-20)],RS)
    return (g(T,S([(x+8,y+14,*r) for x,y,*r in CH],J8,.5)) if u>.86 else '')+g(T,S(CH,RD)+pli)
T0F=TR+.55
def plan1214(t):
    c=cam3(t); o=angle(t); dm=1-c[0]; R_=[]; vis=dm>.012; porte,quad,Q=vantail_(c,o) if vis else ('',None,None)
    a=P_(c,(656-656)/M13-27,(1400-YP0)/M13,1); b=P_(c,(656-656)/M13-27,0,1); e=P_(c,(XD-656)/M13-27,0,1); trou=poly([a,(e[0],a[1]),e,b]); ouvert=o>.05
    fil=[P_(c,(x-656)/M13-27,(1400-y)/M13,1) for x,y in ((642,YP0),(657,YP0),(657,YP1),(642,YP1))]; pt=lambda x,D_: P_(c,x,0,max(1-D_,c[0]+.085)); loin=1-(c[0]+.085)
    for n in (0,1,2):
        if n==0:
            s=''
            if vis: s+=couloir(c,t)+plan13(c,1,mur13()+D([(-330,-500),(300,-20),(-20,250),(-330,560)],J8,.45)+sonnette(t))+D(ombre12(c),J8,mix(1,.8,lisse(.4,.2,dm)))
            s+=clip(trou if vis else rect(-20,-20,1120,1420),plan13(c,1.05,dedans())+plan13(c,1.012,elle14(t))) if ouvert else ''
            if vis: s+=porte+D(fil,J0)+clip(poly(quad),D(ombre12(c),J8,.62))
            if t>33.95 and vis: s+=chaine(c,Q,t)
        else:
            g_=lisse(.45,.16,dm); s=''
            if vis:
                r=196 if n==1 else 350; s+=plan13(c,1,O(336,340,r*g_)) if g_>.02 else ''
                D_=min(loin,.9)
                s+=Z(*[(round(x,1),round(y,1)) for x,y in ((pt(-29.5,0),pt(-27,0),pt(-27+46*D_,D_),pt(-29.5-8*D_,D_)) if n==1 else (pt(-36,0),pt(-8,0),pt(4+96*D_,D_),pt(-40-70*D_,D_)))])
                if n==2: s+=plan13(c,1,Z((600,-76),(900,-76),(820,1400),(600,1400)))
            if ouvert: 
                s+=clip(trou if vis else rect(-20,-20,1120,1420),TOUT(BL))
                if vis: s+=D(quad,NN)+(clip(poly(quad),plan13(c,1,Z((600,-76),(1000,-76),(930,1400),(600,1400)))) if n==2 else '')
            if vis:
                s+=Z(*fil)
                if t>33.95: s+=(lambda p0,p1: Z((p0[0]-20,p0[1]-60),(p1[0]+24,p1[1]-60),(p1[0]+24,p1[1]+110),(p0[0]-20,p0[1]+110)) if n==2 else '')(P_(c,(628-656)/M13-27,(1400-826)/M13,1),Q(690,836))
        if n==0 and T0F-.08<t: s+=S([(-300,-300,1),(1400,-300,1),(1400,520,1),(1000,330),(560,250),(150,330),(-300,430,1)],RS)      # le pli du foulard, déjà là quand il emplit l'image
        R_.append(penche(c,s))
    return R_,[penche_pt(c,q) for q in fil]
def penche_pt(c,q):
    a=math.radians(c[5]); k=1.13-.13*(1+c[5]/5); x,y=(q[0]-540)*k,(q[1]-680)*k; return 540+x*math.cos(a)-y*math.sin(a),680+x*math.sin(a)+y*math.cos(a)
# ================================================ 11 → 12 : le manteau se referme sur le tranchant
LAME=[(14.9,-10.4),(16.4,-7),(17.2,-2),(17.2,2),(16.6,6.5),(14.6,12.2),(14.3,6),(14.7,0),(14.6,-4),(14.4,-6)]
def ferme_(t):
    """Les pans reviennent ; entre eux, il ne reste que le tranchant. Il se redresse : c'est le fil de lumière de la porte."""
    R12,fil=plan1214(t); u=lisse(30.24,30.58,t); v=lisse(30.32,30.60,t); w=lisse(30.44,31.10,t); gl=1+.075*max(0,min(t,30.9)-27.4)/(FIN2-27.4); G=lambda x,y: (540+(x-540)*gl,560+(y-560)*gl)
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
            else: s+=clip(poly(trou),T_(dx,dy,pose(540,560,gl,540,560,O(CXH,CYH,374)+Z((300,560),(780,560),(900,1100),(180,1100)))) if n==1 else TOUT(BL))+(''.join(O(*G(540+3.3*KF+(ouv_x(700+(y_+62)*KF)-540)*1.02+330*u,700+(y_+62)*KF),42) for y_ in BOUT) if n==2 else '')
        if v<1 or w<.999: s+=D(fer_,J0) if n==0 else Z(*fer_)
        R_.append(s)
    return R_
# ================================================ 15 : le coup
CHOC=36.42; PVX,PVY=1261.,1137.
@functools.lru_cache(None)
def comptoir15():
    """(les étagères, le comptoir) ; la lampe et les piles sont à part."""
    R=random.Random(12); T=850; b=boutique(R,T+60); i=b.index(D([(SX-116,372),(SX+116,372),(SX+420,T+80),(SX-560,T+80)],J3,.34)); s=fond(J8)+el(SX-60,560,900,760,J7)+el(SX-40,600,560,520,J6)+g('rotate(11 712 -60)',b[:i])
    c_=bloc(-60,T,1200,700,J5,a=0)+D([(60,T),(760,T),(1000,1480),(-60,1480),(-60,1000)],J4)+tr(f'M-60 {T}H1140',J1,5)+''.join(trait(-60,y,1140,y,3,J7,R) for y in (900,962,1040,1140,1270)); return s,b[i:],c_
PILES=((880,930,34,6),(990,962,40,8),(760,1010,40,3),(940,1072,54,5),(820,1240,70,4),(1020,1262,74,6),(420,1290,76,2))
VOL=((120,800,36,-30,.5),(60,640,28,40,.8),(330,1010,40,14,.4),(180,520,24,-60,.6),(420,900,34,60,.7),(520,1010,38,-22,.42),(600,860,32,34,.85),(90,1090,46,-14,.4),(250,1140,50,8,.36),(330,700,24,20,.9),(560,760,22,75,.5),(700,900,26,-30,.55))
def phi(t):
    a,b=35.75,36.2
    if t<b: return mix(34,47,lisse(a,b,t))
    u=min(1,(t-b)/(CHOC-b)); return 47*(1-u**2.6)
def plan15(t):
    fo,la,co=comptoir15(); x=t-CHOC; bal=11+(17*math.cos(4.6*(t-35.7))*math.exp(-.55*(t-35.7)) if x<0 else 17*math.cos(4.6*(CHOC-35.7))*math.exp(-.55*(t-35.7))*math.cos(4.6*x)+9*math.sin(6*x)*math.exp(-1.5*x)); H_=lambda s: g(f'rotate({phi(t):.3f} {PVX} {PVY})',g(A15,s))
    sec=(16*math.exp(-9*x)*math.sin(70*x),22*math.exp(-8*x)*math.cos(58*x)) if x>=0 else (0,0); z=1+.05*(t-T0F); R_=[]
    for n in (0,1,2):
        if n==0:
            s=fo+g(f'rotate({bal:.3f} 712 -60)',la)+co
            if x>=0:
                q=1-math.exp(-x/.05); ix,iy=250,930; F=lambda P: D([(ix+(a-ix)*q,iy+(b-iy)*q) for a,b in P],J8); s+=F([(ix-90,iy-22),(ix-20,iy-30),(ix+90,iy-6),(ix+40,iy+20),(ix-40,iy+18)])+''.join(F(P) for P in ([(ix-60,iy),(ix-150,iy+30),(ix-250,iy+24),(ix-150,iy+44),(ix-40,iy+16)],[(ix+50,iy),(ix+170,iy+40),(ix+230,iy+90),(ix+160,iy+58),(ix+30,iy+16)],[(ix-10,iy+10),(ix+30,iy+110),(ix-20,iy+190),(ix+8,iy+110),(ix-34,iy+14)]))
            for i,(a,b,r,m) in enumerate(PILES):
                j=x-.02*i; saut=max(0,300*j-1500*j*j) if j>0 else 0; s+=rouleau(a,b-saut*.8,m,r,random.Random(i))
            s+=(g('translate(26 34)',H_(S(OH,J8,.45))) if x>-.06 else '')+H_(hache())
            if x>.0:
                for i,(a,b,r,an,e) in enumerate(VOL): q=1.12*(1-math.exp(-x/.13)); Y=930+(b-930)*q-330*x*(b>880)*math.exp(-3*x)+(520*x*x if b<=880 else 0); s+=piece(270+(a-270)*q,Y,r*min(1,.4+x*6),an+(300*(x-.3) if b<=880 else 0),e)
            s+=foulard(t)
        else:
            cone=Z((678,220),(746,220),(842,372),(1010,960),(1060,1500),(300,1500),(400,960),(582,372)) if n==1 else Z((678,220),(746,220),(842,372),(1200,960),(1300,1500),(60,1500),(220,960),(582,372))
            s=g(f'rotate({bal:.3f} 712 -60)',cone)+H_(fer('',1) if n==1 else S(OH,BL))
            if t<T0F+.8 or n==2: s+=foulard(t,1)
        R_.append(g(f'translate({540+sec[0]:.2f} {760+sec[1]:.2f}) scale({z:.4f}) translate(-540 -760)',s))
    return R_
# ================================================ tout
def scene3(t): return plan1011(t) if t<30.24 else ferme_(t) if t<31.26 else plan1214(t)[0] if t<T0F else plan15(t)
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
