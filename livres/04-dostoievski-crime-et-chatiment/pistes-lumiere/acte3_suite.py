# ================================================================ 21 à 25 (lu par acte3_anim.py)
T21,T22,T23,T24,T25,FIN3=46.08,49.18,50.96,54.36,58.48,63.70
def onde(c,r,t,a=.035,ph=0.,n=200):
    """Un rond qui ondule, comme vu avec la fièvre."""
    an=np.linspace(0,2*math.pi,n,endpoint=False); q=r*(1+a*np.sin(3*an+2.3*t+ph)+a*.7*np.sin(5*an-3.1*t+2*ph)); return np.c_[c[0]+q*np.cos(an),c[1]+q*np.sin(an)]
# ---- 21 : la fièvre
OEIL_=np.array([(-170,700),(-40,560),(110,420),(300,290),(540,236),(780,282),(960,400),(1110,540),(1250,650),(1120,800),(960,940),(770,1040),(540,1080),(310,1036),(120,930),(-30,810)],float)
def lisse_f(P,n=240):
    q=np.vstack([P[-3:],P,P[:3]]); from scipy.interpolate import CubicSpline as CS; u=np.arange(len(q))-3.; w=np.linspace(0,len(P),n,endpoint=False); return np.c_[CS(u,q[:,0])(w),CS(u,q[:,1])(w)]
COE=(540.,650.)
OEIL_P=polaire(lisse_f(OEIL_),COE)
def paupieres(t):
    """L'ouverture de l'œil : lourde, elle bat une fois, puis se rétrécit."""
    o=1-.80*math.exp(-((t-47.98)/.105)**2)-.07*(1+math.sin(2.1*t))/2-.18*sm(48.3,48.9,t); P=OEIL_P.copy(); P[:,1]=690+(P[:,1]-690)*o; return P
PORCH=polaire(np.array([(236,1420),(236,470)]+[(560-324*math.cos(a),470-344*math.sin(a)) for a in np.linspace(0,math.pi,60)[1:-1]]+[(884,470),(884,1420)]),(560,640))
Zp=lambda t: 1+.05*TH.avance(44.5,47.,t,.3,.1)
def fievre(t,c,rr,ri,f=1.):
    """Le soleil rouge qui a grossi ; la tapisserie s'en détache et tourne ; au milieu, le blanc brûle. rr, ri : les rayons du rouge et du blanc."""
    bat=1+.045*max(0,math.sin(2*math.pi*1.55*t))**3; s=''; D2=lambda P,cc,op=1: p(chemin_(P),cc,op=op)
    s+=D2(onde(c,rr,t,.02),RD)+(D2(onde((c[0]+16,c[1]-8),rr*.86,t,.03,1),RS,.0) if False else '')
    if f>.02:
        for q,(r,n,k) in enumerate(((640,20,3.7),(500,16,3.0),(372,12,2.3))):
            for i in range(n):
                a=2*math.pi*(i+(q%2)*.5)/n+(.10 if q%2 else -.12)*(t-46)+.05*math.sin(2*t+i); r_=r*(1+.03*math.sin(2.6*t+i*1.7+q)); x,y=c[0]+r_*math.cos(a),c[1]+r_*.92*math.sin(a)
                if r_*f+60<rr*1.0+0: s+=au(x+15,y-7,k*f,tulipe(0,8,1,RS),math.degrees(a)+90)+au(x,y,k*f,tulipe(0,8,1,J8),math.degrees(a)+90)
    ro=ri*1.52*bat
    if ri>2: s+=D2(onde((c[0]+20,c[1]-10),ro*1.05,t,.05,.6),J3,.8)+D2(onde(c,ro,t,.05),J2)+p(chemin_(onde(c,ro,t,.05)),'url(#pi)')+D2(onde(c,ri*bat,t,.055,1.4),J0)+tr(chemin_(onde((c[0]+13,c[1]-8),ri*bat*1.01,t,.06,1.9)),J8,4.5)+tr(chemin_(onde((c[0]-15,c[1]+6),ri*bat*1.03,t,.05,2.6)),J5,2.5,op=.7)
    return s
CADRE22=np.array([(710,690),(935,690),(935,1130),(710,1130)],float); TROU22=np.array([(736,716),(934,716),(934,1130),(736,1130)],float); CP=(835.,910.)
CAD_P,TRO_P=polaire(CADRE22,CP),polaire(TROU22,CP)
TX0,TX1=48.82,49.50                                             # l'œil se resserre : c'est la porte du juge
PU0=48.10
@functools.lru_cache(None)
def _assis_c(k):
    B_=lambda x,y,w,h: PG([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
    M_=[PG(np.array(q.exterior.coords)*1.62+np.array([826,1130])) for q in _polys(assis22(TX1))]; G=unary_union([*M_,B_(830,1079,64,7),B_(833,1084,6,46),B_(886,1084,6,46),B_(886,990,7,140),B_(880,990,14,7)]); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area); return pts(np.array(G.exterior.coords),500)
def pupille(t,c,v):
    """Au milieu de l'œil, un point noir : sa pupille. Elle devient lui, assis sur sa chaise."""
    r=30*sm(PU0,48.7,t); D_=_assis_c(1); m=D_.mean(0); a0=np.unwrap(np.arctan2(*(D_-m).T[::-1])); sg=np.sign(a0[-1]-a0[0]); R_=np.c_[c[0]+r*np.cos(a0[0]+sg*np.linspace(0,2*math.pi,500,endpoint=False)),c[1]+r*np.sin(a0[0]+sg*np.linspace(0,2*math.pi,500,endpoint=False))]; return p(chemin_(lerp(R_,D_,v)),J8)
def plan21(t):
    z=Zp(t); sun=(560+(560-560)*z,900+(372-900)*z); rs=150*z; u=sm(46.10,46.85,t); g_=sm(46.12,46.95,t); c=(mix(sun[0],COE[0],g_),mix(sun[1],COE[1],g_)); rr=mix(rs,1000,g_**1.6); ri=180*sm(46.7,47.35,t)*(1+.22*sm(47.5,48.8,t))
    PO=PORCH.copy(); PO[:,0]=560+(PO[:,0]-560)*z; PO[:,1]=900+(PO[:,1]-900)*z; v=sm(TX0,TX1,t)
    if v<=0:
        A=polaire(PO,(550,650)) if u<1 else None; O_=lerp(A,paupieres(t),u) if u<1 else paupieres(t); T=chemin_(O_); fond_=''
        if u<1: q=plan20(t); fond_=q[0]
        yl=mix(900+(371-900)*z,1500,chute(46.08,46.60,t)); fv=fievre(t,c,rr,ri,sm(46.45,47.2,t)); fv=clip(rect(-900,-900,2000,yl),fv) if fond_ else fv; s=TOUTC(J8)+clip(T,(fond_ or TOUTC(RD))+fv+(pupille(t,c,0) if t>PU0 else '')); cl=TOUTC(NN)+clip(T,(q[1] if u<1 else '')+p(chemin_(onde(c,rr,t,.02)),BL)); de=TOUTC(NN)+clip(T,(q[2] if u<1 else '')+p(chemin_(onde(c,rr,t,.02)),BL)); return s,cl,de
    # l'œil devient la porte : le rouge, son cadre ; le blanc, l'ouverture
    E0=paupieres(t); cc=(mix(c[0],CP[0],v),mix(c[1],CP[1],v)); Oe=lerp(polaire(E0,COE),CAD_P,v); bl=onde(c,ri*(1+.045*max(0,math.sin(2*math.pi*1.55*t))**3),t,.055*(1-v),1.4,240); Bi=lerp(polaire(bl,c),TRO_P,v)
    T=chemin_(Oe); f=1-v; bat=1+.045*max(0,math.sin(2*math.pi*1.55*t))**3; ro=ri*1.52*bat; po=lambda P,cc_=c: lerp(polaire(P,cc_),TRO_P,v); an_=po(onde(c,ro,t,.05)); fa=onde((c[0]+20,c[1]-10),ro*1.05,t,.05,.6); f2=max(0,1-2.2*v)
    s=TOUTC(J8)+clip(T,TOUTC(RD)+(fievre(t,cc,1400,0,max(.03,f)) if f>.03 else '')+p(chemin_(po(fa)),J3,op=.8)+p(chemin_(an_),J2)+p(chemin_(an_),'url(#pi)')+p(chemin_(Bi),J0)+(tr(chemin_(po(onde((c[0]+13,c[1]-8),ri*bat*1.01,t,.06,1.9))),J8,4.5*f2)+tr(chemin_(po(onde((c[0]-15,c[1]+6),ri*bat*1.03,t,.05,2.6))),J5,2.5*f2,op=.7) if f2>.02 else '')+pupille(t,c,v)); return s,TOUTC(NN)+clip(T,PLEIN),TOUTC(NN)+clip(T,PLEIN)
# ---- 22, 23 : le juge
def juge_p(t):
    """Son profil : il bavarde (la mâchoire bouge), il rit (les épaules sautent), puis il attend."""
    par=sm(50.96,51.15,t)*(1-sm(52.5,52.7,t)); m=par*max(0,math.sin(2*math.pi*3.1*t)*.7+.5*math.sin(2*math.pi*4.7*t+1)); ri=sm(51.9,52.05,t)*(1-sm(52.6,52.8,t)); dy=3*math.sin(1.5*t)-9*ri*abs(math.sin(2*math.pi*3.4*t)); o=[]
    for q in JUGE:
        x,y,*r=q; w=max(0,1-abs(y-700)/95)*max(0,min(1,(x-330)/70)) if 612<y<800 else 0; o.append((x-5*m*w*2,y+15*m*w+dy*(y<1300),*r))
    return o,m,dy
def fumee22(t,x0,y0,dy):
    """La fumée monte en se balançant ; elle garde la même place, elle ne traverse pas l'image."""
    N=26; F=[]
    for i in range(N+1):
        u=i/N; y=mix(y0,-60,u); a=min(1,u*3.2); F.append((x0+26*u*4*.5+a*(34*math.sin(9.5*u-2.2*t)+20*math.sin(17*u-3.1*t+1)*u),y,4+30*u))
    L=[(x-w,y) for x,y,w in F]+[(x+w,y) for x,y,w in F[::-1]]; return p(chemin_(lisse_f(np.array(L[1:-1]),200)),J0,op=.92)
TR0=52.95                                                       # il souffle un rond de fumée
def assis22(t): 
    b=sm(51.2,54.2,t); return homme(-90,4,pose='assis',tete=10+16*b+1.5*math.sin(1.4*t))
def scene22(t,rond_=1):
    X0,Y0,X1,Y1=736,716,934,1130; s=mur22(); P,m,dy=juge_p(t)
    s+=au(826,Y1,1.62,assis22(t)); s+=S(P,J8)
    br=.5+.5*math.sin(1.9*t); s+=T_(-4*m,4*m+dy,g('rotate(-14 440 604)',bloc(436,598,96,12,J0,a=2)+bloc(526,598,14,12,RD,a=2)))+T_(-4*m,4*m+dy,el(536,577,7+3*br,7+3*br,RD))
    s+=fumee22(t,540-4*m,568+4*m+dy,dy); fan=[(X0,Y1),(X1,Y1),(X1+30,1400),(X0-330,1400)]
    cl=Z((-20,560),(1100,150),(1100,1130),(-20,1130))+Z(*fan)+Z((430,540),(560,540),(560,630),(430,650)); K=1+.09*TH.avance(50.9,54.9,t,.3,.3); Q=lambda q: pose(mix(700,690,0),900,K,700,900,q); return [Q(s),TOUTC(NN)+Q(cl),PLEIN]
@functools.lru_cache(None)
def mur22():
    s=murT(-20,-20,1100,1130,J1,J2,104,1.8)+bloc(-20,1112,1140,20,J8,a=0)+planches(1130,850,900,J5,ec=170); X0,Y0,X1,Y1=736,716,934,1130
    s+=bloc(X0-26,Y0-26,X1-X0+52,Y1-Y0+26,RD,a=0)+tr(f'M{X0-26} {Y1}V{Y0-26}H{X1+26}V{Y1}',J8,4)+bloc(X0,Y0,X1-X0,Y1-Y0,J0,a=0)
    s+=D([(X1,Y0),(X1+92,Y0-34),(X1+92,Y1+44),(X1,Y1)],RS)+D([(X1+84,Y0-32),(X1+94,Y0-35),(X1+94,Y1+45),(X1+84,Y1+41)],J3)+el(X1+72,936,6,6,J2)
    s+=D([(X0,Y1),(X1,Y1),(X1+30,1400),(X0-330,1400)],J1)+D([(808,Y1),(872,Y1),(800,1400),(640,1400)],J5,.85)
    return s+bloc(830,Y1-51,64,7,J8,a=0)+bloc(833,Y1-46,6,48,J8,a=0)+bloc(886,Y1-46,6,48,J8,a=0)+bloc(886,Y1-140,7,142,J8,a=0)+bloc(880,Y1-140,14,7,J8,a=0)
TD0,TD1=49.44,50.15
def plan2223(t):
    q=scene22(t)
    if t<TD1:                                                    # la pièce s'éclaire autour de la porte
        w=chute(TD0,TD1,t); C=np.array(CP); T=chemin_((CADRE22-C)*np.array([1+6*w,1+5*w])+C+np.array([(0,520*w),(0,-420*w),(0,0),(0,0)])*min(1,1)); q=[TOUTC(J8)+clip(T,q[0]),TOUTC(NN)+clip(T,q[1]),TOUTC(NN)+clip(T,q[2])]
    if t>TR0:                                                    # le rond : il part de sa bouche, grandit, s'arrête ; dedans, la lune de Sonia
        u=1-(1-min(1,(t-TR0)/1.35))**1.8; ou=chute(54.40,55.05,t); x,y=mix(556,LUX,u),mix(560,LUY,u); r=mix(6,150,u)+1250*ou; e=mix(5,24,u)*(1+2.2*ou); ap=mix(.45,1,sm(0,.7,u)); bo=.05*(1-ou); an=np.linspace(0,2*math.pi,200,endpoint=False)
        R_=lambda rr,ph=0.: np.c_[x+ap*rr*(1+bo*np.sin(3*an+1.8*t+ph))*np.cos(an),y+rr*(1+bo*np.sin(2*an-1.5*t+ph))*np.sin(an)]; ex,it=R_(r+e),R_(r-e*.7,.5); vi=sm(53.75,54.40,t)
        if vi>0:
            B=plan24(t); T=chemin_((it-np.array([x,y]))*vi+np.array([x,y])); q=[q[i]+clip(T,B[i]) for i in range(3)]
        an_=f'<path fill-rule="evenodd" d="{chemin_(ex)+chemin_(it)}" fill="%s" opacity="1"/>'; q[0]+=an_%J0+tr(chemin_(R_(r+e*.1,.25)),J1,max(1.5,e*.28)); q[1]+=an_%BL; q[2]+=an_%BL
    return q
# ---- 24 : Sonia ; d'après la composition de la vidéo en ligne
LUX,LUY=604.,372.
@functools.lru_cache(None)
def fond24():
    R=random.Random(12); X,Y,W,H=296,96,488,664; s=murT(-60,-60,1140,1010,J1,J2,96,1.7)+bloc(-60,930,1200,80,J5,a=0)+bloc(-60,924,1200,9,J3,a=0)+bloc(-60,1000,1200,500,J5,a=0)
    for i in range(-12,14): a=540+i*92; q=[(540+(a-540)*1.0,1000),(540+(a-540)*2.0,1440)]; s+=tr('M%.0f %.0fL%.0f %.0f'%(*q[0],*q[1]),J8,4)
    for i in range(30): u,x=R.uniform(0,1),R.uniform(-60,1140); y=mix(1010,1400,u**1.4); s+=trait(x,y,x+(x-540)*.05,y+36,3,J7,R)
    v=bloc(X,Y,W,H,RD,a=0)
    v2=toits(range(280,820,40),590,(8,44),40,RS,R)+isaac(420,604,.62,J8,J4,J4)+fleche(716,604,120,7,J8)+toits(range(280,820,46),610,(6,26),46,J8,R,J1)+bloc(X,600,W,20,J8,a=0)+bloc(X,618,W,H,J3,a=0)
    for i in range(46): a,b=R.uniform(X-20,X+W),R.uniform(630,756); v2+=trait(a,b,a+R.uniform(30,110),b+1,3.4,R.choice((J5,J1,J1)),R)
    return s,v,v2
def cadre24():
    X,Y,W,H=296,96,488,664; s=tr(f'M{X} {Y}h{W}v{H}h{-W}Z',J8,34)+tr(f'M{X-16} {Y-16}h{W+32}v{H+32}h{-W-32}Z',J3,5)+bloc(X+W/2-9,Y,18,H,J8,a=0)+bloc(X,Y+210,W,14,J8,a=0)+bloc(X-50,Y+H+12,W+100,24,J8,a=0)+tr(f'M{X-50} {Y+H+11}H{X+W+50}',J3,5); return s
def chaise24(x,sg): return bloc(x-46,846,92,14,J8,a=0)+bloc(x-42,856,11,214,J8,a=0)+bloc(x+31,856,11,214,J8,a=0)+(lambda a: bloc(a,628,13,440,J8,a=0)+bloc(a-7,622,27,16,J8,a=0))(x-50 if sg>0 else x+37)
def sonia24(t):
    """Assise, de profil ; le châle clair ; elle écoute, puis baisse la tête."""
    k=3.7; b=.03*math.sin(1.3*t); s=clip(rect(-80,-190,80,-60),sonia_(-90,0)); return g(f'translate(0 {b*20:.2f})',s)+S([(-10,-63,1),(8.4,-63,1),(13,-52),(14,-44,1),(12,-39),(4,-37),(-18,-36.4),(-24,-34),(-26.4,-12),(-29.6,0,1),(-46,0,1),(-46,-3),(-42,-14),(-40,-34),(-37,-45),(-26,-51),(-13,-54)],J8)
def flamme(x,y,t,k=1.):
    a=5*math.sin(6.3*t)+3*math.sin(11*t+1); h=1+.08*math.sin(8.7*t); q=lambda f,c: S([(x+a*f*k,y-70*f*h*k,1),(x+13*f*k+a*.3,y-30*f*k),(x+11*f*k,y-8*f*k),(x,y+2),(x-11*f*k,y-8*f*k),(x-13*f*k+a*.3,y-30*f*k)],c); return q(1,J2)+q(.62,J0)
def plan24(t):
    fo,ciel24,ville=fond24(); X,Y,W,H=296,96,488,664; ly=LUY-26*max(0,(t-54.8)/4); by=sm(56.9,58.2,t)
    s=fo+clip(rect(X,Y,X+W,Y+H),ciel24+el(LUX,ly,104,104,J0)+tr(chemin_(rond((LUX+9,ly-6),104)),J8,4)+ville+S([(LUX-60,626),(LUX+60,626),(LUX+84,756),(LUX-84,756)],J1,.8))+cadre24()
    s+=el(540,1086,470,30,J8,op=.75)                               # leur ombre au sol
    lui=homme(90,4,pose='assis',tete=8+22*by+1.2*math.sin(1.2*t)); s+=chaise24(262,1)+au(262+16,1078,3.7,lui)+chaise24(812,-1)+au(800,1078,3.7,sonia24(t))
    s+=bloc(352,812,376,18,J8,a=0)+tr('M352 811H728',J2,4)+bloc(398,826,16,250,J8,a=0)+bloc(666,826,16,250,J8,a=0)
    s+=bloc(526,722,28,82,J0,a=3)+bloc(546,726,8,76,J2,a=0)+el(540,808,44,8,J8)+tr('M540 722V712',J8,3)+flamme(540,714,t,.95)+S([(612,810,1),(616,790),(642,780),(672,788),(680,810,1)],J3)+tr('M632 786l6 12M650 784l6 12',J8,3)+''.join(el(x,807,13,4.4,J8)+el(x,804,13,4.4,J1) for x in (440,462,451))
    q=.06*TH.avance(54.4,60.5,t,.2,.2); K=1+q; Q=lambda z_: pose(540,560,K,540,560,z_); fl=1+.02*math.sin(8.7*t)
    cl=Z((-60,900),(1140,430),(1140,1000),(-60,1000))+Z((X,Y),(X+W,Y),(X+W,Y+H),(X,Y+H))+Z((300,1000),(900,1000),(1140,1400),(-60,1400)).replace(BL,NN)*0+O(540,760,150*fl)+Z((352,806),(728,806),(728,830),(352,830)); de=PLEIN.replace(BL,NN)+Z((-60,-60),(1140,-60),(1140,1000),(-60,1000))+Z((200,1000),(880,1000),(1000,1400),(80,1400)); return [Q(s),TOUTC(NN)+Q(cl),TOUTC(NN)+Q(de)]
# ---- 25 : le miroir ; son chapeau devient celui de Napoléon
MIC,MRX,MRY=(540.,500.),318.,412.; TM_0,TM_1=57.80,59.05
HAUT=[(-15.5,0),(-13.6,-3),(-13.4,-12),(-14.6,-24),(-13,-26.6),(0,-27.6)]
def haut_de_forme(c=J8,bande=RD,fil=J3):
    """Son vieux chapeau haut, à lui."""
    m=lambda P: P+[(-u,v) for u,v in P[-2::-1]]; s=S([(-27,-1.8),(-20,-1.2),(-15,-3),(15,-3),(20,-1.2),(27,-1.8),(26,1.6),(14,4.6),(0,5.4),(-14,4.6),(-26,1.6)],c)+S([(u,v,1) if i in (0,10) else (u,v) for i,(u,v) in enumerate(m(HAUT))],c)
    return s+(S([(-13.8,-9.6,1),(0,-8.2),(13.8,-9.6,1),(14.6,-2.6,1),(0,-.8),(-14.6,-2.6,1)],bande) if bande else '')+(tr('M-10.4 -23V-12',fil,.7) if fil else '')
from rouble import CHAP
def _ctr_haut():
    G=unary_union([q for q in _polys(haut_de_forme(J8,None,None))]); return np.array(G.exterior.coords)
def _ctr_nap():
    G=max(_polys(chapeau_n(0,0,1,0)),key=lambda q:q.area); return np.array(G.exterior.coords)
CH_H,CH_N=polaire(_ctr_haut(),(0,-8.)),polaire(_ctr_nap()*1.22+np.array([0,1.0]),(0,-8.))
TN_=61.75
def reflet(t):
    """Dans la glace, le même chapeau ; sur « le droit », il s'élargit : le bicorne et sa cocarde."""
    u=sm(TN_,TN_+.62,t); C=lerp(CH_H,CH_N,u); s=p(chemin_(C),J8); an=np.linspace(0,2*math.pi,80,endpoint=False)
    B0=polaire([(-13.8,-9.6),(0,-8.2),(13.8,-9.6),(14.6,-2.6),(0,-.8),(-14.6,-2.6)],(0,-5.),80); co=np.array([7.2,-12.7]); B1=rond(co,2.7,n=80); B=lerp(B0,B1,u); s+=(p(chemin_(rond(co,3.5*sm(.55,1,u),n=60)),J0) if u>.55 else '')+p(chemin_(B),RD)+(el(co[0],co[1],1.2*sm(.8,1,u),1.2*sm(.8,1,u),J8) if u>.8 else '')
    if u<.3: s+=tr('M-10.4 -23V-12',J3,.7*(1-u/.3)+.01)
    if u>.6: s+=g('scale(1.22) translate(0 .8)',''.join(re.findall(r'<path[^>]*fill="none"[^>]*/>',chapeau_n(0,0,1,0))[:1]).replace('stroke-width="0.55"',f'stroke-width="{.55*sm(.6,1,u):.3f}"'))
    return s
def scene25(t):
    """Le mur, la table, son chapeau posé devant la glace. (sans la glace)"""
    s=murT(-60,-60,1140,1130,J1,J2,96,1.7)+bloc(-60,1086,1200,400,RS,a=0)+bloc(-60,1086,1200,10,J2,a=0)+''.join(trait(x,1130+i*44,x+280,1133+i*44,3,J7,random.Random(i)) for i,x in enumerate((60,520,200,700,330))); return s
def glace(P,t,e=1.):
    """La glace : son cadre doré, la lumière en biais qui passe, le reflet."""
    c=P.mean(0); G_=lambda k: chemin_(c+(P-c)*(1+np.array([k/MRX,k/MRY]))); s=''
    if e>0: s+=p(G_(62*e),J8)+p(G_(54*e),J3)+tr(G_(44*e),J1,5*e)+p(G_(20*e),J5)+p(G_(9*e),J8)
    x=-420+110*(t-58.4); v=p(chemin_(P),J0)+p(chemin_(c+(P-c)*min(1,1.8*e)),J1)+clip(chemin_(P),(D([(x,1000),(x+230,1000),(x+760,-40),(x+530,-40)],J0)+D([(x+290,1000),(x+340,1000),(x+870,-40),(x+820,-40)],J0)) if e>.02 else ''); return s+v
def plan25(t,avec=1):
    K=1+.05*TH.avance(59.0,64.5,t,.3,.1); Q=lambda q: pose(540,620,K,540,620,q); P=rond(MIC,MRX,MRY); y=0
    s=scene25(t)+(glace(P,t)+clip(chemin_(P),g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',reflet(t))) if avec else '')+el(560,1150,300,26,J8,op=.7)+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)); return [Q(s),TOUTC(NN)+Q(Z((-60,760),(1140,300),(1140,1086),(-60,1086))+(p(chemin_(P),BL) if avec else '')+Z((-60,1084),(1140,1084),(1140,1400),(330,1400),(-60,1230))),PLEIN]
def plan2425(t):
    """On avance vers la lune : la fenêtre et eux deux sortent du cadre. Elle reste au milieu, s'étire et devient la glace ; le mur vient autour."""
    K=1+.06*TH.avance(54.4,60.5,t,.2,.2); ly=LUY-26*max(0,(t-54.8)/4); mx,my=540+(LUX-540)*K,560+(ly-560)*K; w=TH.avance(TM_0,58.78,t,.5,.35); kz=math.exp(math.log(3.1)*w); Z__=lambda q: pose(mix(mx,540,w),mix(my,500,w),kz,mx,my,q); q=[Z__(z_) for z_ in plan24(t)]; q=[q[0],TOUTC(NN)+q[1],TOUTC(NN)+q[2]]
    u=sm(58.25,TM_1,t); P=lerp(rond((mix(mx,540,w),mix(my,500,w)),104*K*kz),rond(MIC,MRX,MRY),u); v=sm(58.38,TM_1,t); y=mix(-500,2000,v); T=chemin_(np.array([(-900,-3000),(2000,-3000),(2000,y-420),(-900,y+420)])); A=plan25(t,0); c=P.mean(0); bz=max(0,1-sm(TM_0,58.3,t))
    s=q[0]+clip(T,A[0]); L_=chemin_(P); G=(lambda k: chemin_(c+(P-c)*(1+np.array([k/MRX,k/MRY]))))
    if u>0: s+=p(G(62*u),J8)+p(G(54*u),J3)+tr(G(44*u),J1,5*u)+p(G(20*u),J5)+p(G(9*u),J8)
    s+=p(L_,J0)
    if bz>.01: X_=mix(mx,540,w)+(540-540-(LUX-540))*K*kz; Y_=mix(my,500,w)+(96+210+7-ly)*K*kz; s+=clip(L_,bloc(X_-9*K*kz*bz,-900,18*K*kz*bz,3500,J8,a=0)+bloc(-900,Y_-7*K*kz*bz,3500,14*K*kz*bz,J8,a=0))
    x=-420+110*(t-58.4); s+=clip(T,clip(L_,p(L_,J1)+D([(x,1000),(x+230,1000),(x+760,-40),(x+530,-40)],J0)+D([(x+290,1000),(x+340,1000),(x+870,-40),(x+820,-40)],J0)+g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',reflet(t)))+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)))
    return [s,q[1]+clip(T,A[1])+p(L_,BL),q[2]+clip(T,A[2])+p(L_,BL)]
def suite3(t):
    if t<TX1: return plan21(t)
    if t<55.05: return plan2223(t)
    if t<TM_0: return plan24(t)
    if t<TM_1+.12: return plan2425(t)
    return plan25(t)
