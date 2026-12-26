# ================================================================ retouches du 26 décembre, 20 h 43 (lu par acte3_anim.py après acte3_suite.py)
# ---- 14 : la porte s'entrouvre, de tout près ; une fente de lumière, la chaîne, son profil
AA.leaf=lambda t: sm(34.42,34.95,t)*.46+.54*sm(35.30,35.62,t)      # (temps de la porte, voir tw)
leaf=AA.leaf
_v14=AA.vieille14
def vieille14c(t): return T_(52*(1-sm(35.32,35.7,t)),0,_v14(t))
AA.vieille14=vieille14c; vieille14=vieille14c
_o12=AA.ombre12
def ombre12c(c,t):
    f=1-sm(33.75,34.35,t); return '' if f<=0 else g('scale(1)',_o12(c,t),f)
AA.ombre12=ombre12c
def porte3(t):
    q=escalier(t) if t<35.36 else entre3(t); z=sm(35.36,35.80,t); K=math.exp(math.log(1.62)*TH.avance(33.6,34.75,t,.45,.45)*(1-z)); Q=lambda s: pose(mix(540,540,z),mix(620,640,z)+0,K,mix(mix(540,470,sm(33.6,34.75,t)),540,z),mix(mix(620,560,sm(33.6,34.75,t)),640,z),s)
    return [Q(q[0]),TOUTC(NN)+Q(q[1]),TOUTC(NN)+Q(q[2])]
# ---- 18 : le choc
CXI,CYI=560.,560.
def eclats(t):
    """Au moment du choc : des éclats d'encre partent du fer."""
    x=t-IMP18
    if not 0<=x<.30: return ''
    R=random.Random(5); s=''
    for i in range(22):
        a=2*math.pi*(i+R.uniform(-.3,.3))/22; r0=150+1500*x+R.uniform(0,90); l=(420+R.uniform(0,420))*max(0,1-x/.30); w=(26+R.uniform(0,26))*max(0,1-x/.30); ca,sa=math.cos(a),math.sin(a); s+=D([(CXI+r0*ca-w*sa,CYI+r0*sa+w*ca),(CXI+(r0+l)*ca,CYI+(r0+l)*sa),(CXI+r0*ca+w*sa,CYI+r0*sa-w*ca)],J0 if i%3 else J8)
    return s
def frappe3(t):
    """Il lève la hache très haut, s'arrête, frappe : tout saute, la lumière passe au rouge, elle est projetée en arrière, le panier vole."""
    x=t-IMP18; av=x<0; rouge=not av; bt,vb,_=battant(1); ou=[(DX0,DY0),(DX1,DY0),(DX1,DY1),ef(DX1,1400),ef(DX0,1400),(DX0,DY1)]; s=piece_(0)+clip(poly(ou),entree_(rouge)); lx,an,bp,dy=liz_pos(t)
    op=Z((DX0,DY0),(DX1,DY0),(DX1,DY1),(DX0,DY1)); cl=op+(Z((DX0,DY1),(DX1,DY1),(980,1400),(100,1400)) if rouge else Z((DX0,DY1),(DX1,DY1),(760,1010),(320,1010))); de=Z((378,218),(701,218),(701,DY1),(900,1400),(180,1400),(378,DY1))+p(poly(vb),BL)
    peur=sm(40.20,40.55,t)
    if av: s+=clip(poly(ou),ombre_liz(lx,4.0))+clip(rect(DX0,DY0,DX1,DY1+20),g(f'translate({lx-26*peur:.1f} 884) rotate({an-5*peur+.5*peur*math.sin(38*t):.2f}) scale(4)',liz3(bp+6*peur*math.sin(17*t))))
    elif x<.55:                                                 # projetée en arrière, elle sort de la lumière de la porte
        y_=max(0,x-.08); s+=clip(rect(DX0,DY0,DX1,DY1+20),g(f'translate({lx-26-60*min(1,x/.05)-1300*y_*y_-160*y_:.1f} {884+500*y_*y_:.1f}) rotate({-5-9*min(1,x/.05)-150*y_:.2f}) scale(4)',lizaveta_(-90,0)+S(MANCHE,J8)))
    s+=bt+echarpe3(t)
    if rouge:
        u=min(1,x/.42); X=mix(500,560,u); Y=mix(700,1196,u*u)-430*math.sin(math.pi*u)*(u<1)-46*abs(math.sin(9*(x-.42)))*math.exp(-6*max(0,x-.42))*(x>.42); a=mix(-60,472,1-(1-min(1,x/.75))**2); RF_=SU.RF
        s+=(S([(330,1292),(440,1268),(640,1276),(740,1300),(600,1322),(420,1320)],J8,.55) if u>.9 else '')+g(f'translate({X:.1f} {Y:.1f}) rotate({a:.1f}) scale(7.4)',tr('M-15.4 1C-18 -30 18 -30 15.4 1',J8,2.8)+S([(-17,-.6,1),(17,-.6,1),(16.8,3),(14,12.4),(9.4,17,1),(-9.4,17,1),(-14,12.4),(-16.8,3)],J8)+''.join(tr(f'M{-a_} {b}Q0 {b+1.8} {a_} {b}',RF_,.55) for a_,b in ((15.6,4),(14.2,8),(12,12)))+''.join(tr(f'M{a_} 2.4L{a_*.72:.1f} 15.4',RF_,.55) for a_ in (-12,-8,-4,0,4,8,12))+tr('M-16.6 .6H16.6',RS,1))
        v=min(1,x/.62); s+=g(f'translate({mix(470,770,1-(1-v)**2):.1f} {mix(690,1236,v**1.7)-300*math.sin(math.pi*v)*(v<1):.1f}) rotate({260*v:.1f}) scale({1+.25*math.sin(9*x):.2f} 1)',S([(-62,-20,1),(-20,-34),(30,-24),(66,-30,1),(58,10),(30,30),(-16,24),(-60,34,1),(-70,6)],J0)+S([(-20,-34),(30,-24),(30,30),(-16,24),(6,0)],J1))
    # la hache : plus haut, un temps d'arrêt, puis d'un trait
    H0='translate(836 1120) rotate(28) scale(-21 21)'; up=sm(40.10,40.58,t); fr=max(0,min(1,(t-40.80)/(IMP18-40.80)))**2.2
    A0=np.array([836,1120,28,21.]); A1=np.array([1000,250,24,26.]); A2_=np.array([730,474,-38,25.])
    if t<40.80: P_=A0*(1-up)+A1*up+np.array([0,-26*sm(40.58,40.80,t),7*sm(40.58,40.80,t),0])
    else: q=fr if av else 1; P_=(A1+np.array([0,-26,7,0]))*(1-q)+A2_*q
    if rouge: P_=P_+np.array([0,0,9*math.exp(-9*x)*math.sin(44*x),0]); bas=chute(41.26,41.56,t); P_=P_+np.array([900*bas,1100*bas,0,0])
    H=f'translate({P_[0]:.2f} {P_[1]:.2f}) rotate({P_[2]:.2f}) scale({-P_[3]:.3f} {P_[3]:.3f})'
    if 0<fr and x<.10:                                           # le trait que laisse le tranchant dans l'air
        e=1-max(0,x)/.10; O_=[]; I_=[]
        for i in range(16):
            q=max(0,fr-.75*(1-i/15))if av else mix(1-.75*e,1,i/15); Pq=(A1+np.array([0,-26,7,0]))*(1-q)+A2_*q; r=math.radians(Pq[2]); F_=lambda a_,b: (Pq[0]+math.cos(r)*(-Pq[3]*a_)-math.sin(r)*Pq[3]*b,Pq[1]+math.sin(r)*(-Pq[3]*a_)+math.cos(r)*Pq[3]*b); O_.append(F_(16,-9)); I_.append(F_(15,mix(-9,11,i/15)))
        s+=p(chemin_(np.array(O_+I_[::-1])),J0,op=.9); cl+=p(chemin_(np.array(O_+I_[::-1])),BL)
    s+=g('translate(22 34)',g(H,S(SU.OH,J8,.5)))+g(H,hache())+eclats(t); cl+=SU.fer(H,1); de+=SU.fer(H)
    if 0<=x<.30: cl+=re.sub('#[0-9a-fA-F]{6}',BL,eclats(t))
    K=1+(.20*math.exp(-9*x) if x>=0 else .05*sm(40.2,40.8,t)); sec=(34*math.exp(-9*x)*math.sin(70*x+1.2),40*math.exp(-8*x)*math.cos(58*x),2.6*math.exp(-9*x)*math.cos(50*x)) if x>=0 else (0,0,0); W=lambda q: g(f'translate({540+sec[0]:.2f} {600+sec[1]:.2f}) rotate({sec[2]:.3f}) scale({K:.4f}) translate(-540 -600)',q)
    return W(s),TOUTC(NN)+W(cl),TOUTC(NN)+W(de)
# ---- 19 → 20 : le soleil reste ; il rougit, les immeubles et le porche se construisent autour de lui
T20C,T20D=42.56,43.46
@functools.lru_cache(None)
def cour_morceaux():
    imm=[]
    for x,y,w,c in ((226,250,190,J3),(700,230,190,J3),(410,452,296,J4)):
        v=bloc(x,y,w,760-y+60,c,a=0)+bloc(x-8,y-12,w+16,16,J8,a=0); n=max(2,w//62)
        for i in range(n):
            for j in range(9): a=x+(i+.5)*w/n-13; b=y+34+j*66; v+=bloc(a,b,26,40,J8,a=0) if b<740 else ''
        imm.append(v)
    imm[2]+=D([(396,452),(430,404),(686,404),(720,452)],J8)+bloc(600,372,26,40,J8,a=0); PV=[]; R=random.Random(8)
    for j in range(10):
        y0=770+j*j*5.2+j*14; y1=770+(j+1)**2*5.2+(j+1)*14; f=(y0-560)/210
        for i in range(-7,8): w=88*f; x=560+(i+(.5 if j%2 else 0))*w; PV.append((x-w*.46,y0+2,x+w*.46,y1-3))
    sol=bloc(200,770,720,230,J5,a=0)+bloc(200,960,720,500,J8,a=0)+''.join(S([(a+4,b+3),((a+c)/2,b),(c-4,b+4),(c,(b+d)/2),(c-5,d-3),((a+c)/2,d),(a+5,d-2),(a,(b+d)/2)],J3 if R.random()<.6 else J4) for a,b,c,d in PV)
    por=p('M-6000 -6000H7000V7000H-6000Z'+PORCHE.replace('V960Z','V1400H250Z').replace('M250 960','M250 1400'),J8).replace('<path ','<path fill-rule="evenodd" '); return imm,sol,por
def quai_cour(t):
    e=TH.avance(T20C,T20D-.04,t,.4,.45); u=t-T19; ph=2*math.pi*1.45*u; a_=1-e; dy=15*(1-math.cos(2*ph))/2*1.6*a_; dx=9*math.sin(ph)*a_; rol=(-7.5+1.3*math.sin(ph))*a_; sx,sy=690.,430.; d=720*(T20C-T19)+720*(t-T20C)*(1-.6*sm(T20C,T20D,t))
    f0=-34*u; r=math.radians(rol); r0=math.radians(-7.5+1.3*math.sin(ph)); X0_=540+(sx+f0-540)*1.14; Y0_=680+(sy-680)*1.14; cx=540+math.cos(r0)*(X0_-540)-math.sin(r0)*(Y0_-760)+9*math.sin(ph); cy=760+math.sin(r0)*(X0_-540)+math.cos(r0)*(Y0_-760)+15*(1-math.cos(2*ph))/2*1.6
    px,py,sc=mix(cx,560,e),mix(cy,372,e),mix(1.14,150/190,e); T=lambda q: g(f'translate({px:.2f} {py:.2f}) rotate({rol:.3f}) scale({sc:.4f}) translate({-(sx+f0):.2f} {-sy:.2f})',q); lo=lambda q: T_(f0,0,q)
    q_,L0,L1=quai19(d); s=T(lo(loin19())+q_); rs=190*sc; cl=T(lo(O(sx,sy,192)+Z((sx-90,HZ+20),(sx+90,HZ+20),(sx+130,BQ),(sx-130,BQ)))+L0); de=T(lo(O(sx,sy,372)+R4_(-600,HZ+20,2400,BQ-HZ))+L1)
    imm,sol,por=cour_morceaux(); k=lambda a,b: sm(a,b,e); ci=rs+(900*k(.12,.85)); kp=mix(3.6,1,k(0,.92)); hy=lambda v: 1-(1-v)**2
    s+=el(px,py,ci,ci,J1) if e>.12 else ''; cl+=O(px,py,ci) if e>.12 else ''
    yr=py+rs-2*rs*k(.10,.60); s+=clip(rect(-900,-900,2000,mix(py+.34*rs,py+1.05*rs,k(.02,.20))),el(px,py,rs,rs,J0))+clip(rect(-900,yr,2000,3000),el(px,py,rs,rs,RD))+tr(f'M{px-146*rs/150:.1f} {py-6*rs/150:.1f}a{rs:.1f} {rs:.1f} 0 1 0 {2*rs:.1f} 0a{rs:.1f} {rs:.1f} 0 1 0 {-2*rs:.1f} 0',J8,4)*(e>.20)
    hs=1500*(1-hy(k(.10,.80))); im=''; ml=''
    for i,(a,b) in enumerate(((.18,.86),(.26,.92),(.34,.98))): h=1500*(1-hy(k(a,b))); im+=T_(0,h,imm[i]); ml+=T_(0,h,Z(*(((218,238),(424,238),(424,820),(218,820)),((692,218),(898,218),(898,820),(692,820)),((396,404),(720,404),(720,820),(396,820)))[i]))
    s+=im+T_(0,hs,sol+herbe20(44.0)); cl+=ml+T_(0,hs,Z((-900,770),(2000,770),(2000,3000),(-900,3000)).replace(BL,NN)+Z((470,770),(800,770),(880,1400),(330,1400))+Z((-20,1268),(1100,1268),(1100,1420),(-20,1420)).replace(BL,NN)); de+=O(px,py,ci)+ml+T_(0,hs,Z((236,770),(884,770),(884,1400),(236,1400)))
    W=lambda q: pose(560,560,kp,560,560,q); nu=W(por.replace(J8,NN).replace(J4,NN)); pc,lp=piece20(t); s+=W(por)+(pc if t>43.05 else ''); cl+=nu+(lp if t>43.05 else ''); de+=nu+(lp if t>43.05 else '')
    if e>=1: return plan20(t)
    return s,TOUTC(NN)+cl,TOUTC(NN)+de
# ---- 21 : la fièvre ; sa fenêtre, la ville, le soleil qui se lève : il voit trouble
FENQ=np.array([(196,330),(958,176),(984,1120),(150,1090)],float); FEN_P=polaire(np.vstack([np.c_[np.linspace(FENQ[i][0],FENQ[(i+1)%4][0],40,endpoint=False),np.linspace(FENQ[i][1],FENQ[(i+1)%4][1],40,endpoint=False)] for i in range(4)]),(560,640))
SOLX,SOLY,SOLR=392.,560.,188.
@functools.lru_cache(None)
def ville21():
    """La ville vue de sa chambre : les toits noirs, la coupole, les petites vitres allumées."""
    R=random.Random(21); s=''; T0=[(150,640,130),(270,700,120),(380,660,128),(500,730,110),(820,640,120),(930,610,130),(1010,680,90)]
    for x,y,w in T0: s+=D([(x-w/2,1300),(x-w/2,y),(x-w*.60,y),(x-w*.30,y-46),(x+w*.30,y-46),(x+w*.60,y),(x+w/2,y),(x+w/2,1300)],J8)+bloc(x+w*.12,y-84,18,50,J8,a=0)
    s+=bloc(100,900,980,420,J8,a=0); v=''
    for i,(x,y,w) in enumerate(T0):
        for j in range(7):
            for q in range(3):
                if R.random()<.80: v+=bloc(x-w*.36+q*w*.27,y+34+j*68,w*.15,38,RD if R.random()<.27 else J2 if R.random()<.7 else J1,a=0)
    return s+v
DOME_=np.array([(588,1300),(588,700),(574,700),(574,676),(598,676),(598,600),(590,600),(590,584),(604,584),(622,500),(660,440),(676,424),(676,392),(672,392),(672,352),(656,352),(656,342),(672,342),(672,318),(682,318),(682,342),(698,342),(698,352),(682,352),(682,392),(678,392),(678,424),(694,440),(732,500),(750,584),(764,584),(764,600),(756,600),(756,676),(780,676),(780,700),(766,700),(766,1300)],float)
def meneau(t,w=1.):
    """Le montant de la fenêtre : il ondule."""
    ys=np.linspace(120,1180,40); xm=lambda y: 540+26*np.sin(y/190+1.1*t)-18*np.sin(y/330-.7*t); return p(chemin_(np.r_[np.c_[xm(ys)-23*w,ys],np.c_[xm(ys)+23*w,ys][::-1]]),J8)
CADRE22=np.array([(680,626),(972,626),(972,1130),(680,1130)],float); TROU22=np.array([(706,652),(946,652),(946,1130),(706,1130)],float); CP=(826.,880.); CAD_P,TRO_P=polaire(CADRE22,CP),polaire(TROU22,CP)
TX0,TX1=48.70,49.46; TD0,TD1=49.42,50.10
def sitter_pts():
    G=unary_union([PG(np.array(q.exterior.coords)*KA+np.array([XA,1130])).buffer(.4) for q in _polys(homme(-90,4,pose='assis',tete=14)+chaise_c(-1))]); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area); return np.array(G.exterior.coords)
KA,XA=1.95,812.
def chaise_c(sg):
    """Une chaise en bois courbé, dans le repère de l'homme assis (il regarde vers sg) ; le siège est sous lui."""
    m=lambda P: [(-sg*a,b,*r) for a,b,*r in P]; return S(m([(4,-33.6,1),(36,-33.6,1),(37,-29.6),(20,-28.4),(3,-29.6)]),J8)+S(m([(33,-31,1),(36.5,-31,1),(39.6,-52),(41.2,-74),(40.6,-83,1),(37.8,-83.6,1),(38,-74),(36.4,-52)]),J8)+S(m([(31.6,-80,1),(42.6,-85,1),(43,-80,1),(39,-75.6),(33,-75.6,1)]),J8)+S(m([(33.4,-31,1),(37,-31,1),(39.4,-14),(43,0,1),(39.8,0,1),(36,-14)]),J8)+S(m([(5,-31,1),(8.6,-31,1),(6.6,-14),(5,0,1),(1.8,0,1),(3.4,-14)]),J8)+S(m([(5,-16,1),(38,-17,1),(38,-14.6,1),(5,-13.6,1)]),J8)
@functools.lru_cache(None)
def _dome_lui(): return pts(DOME_,700),pts(sitter_pts(),700)
def _aligne(A,B):
    ar=lambda P: .5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]); B=B[::-1] if ar(A)*ar(B)<0 else B; na,nb=(A-A.mean(0))/A.std(0),(B-B.mean(0))/B.std(0); k=min(range(0,len(A),10),key=lambda i: np.sum((na-np.roll(nb,-i,0))**2)); return np.roll(B,-k,0)
_d,_l=_dome_lui(); _l=_aligne(_d,_l)
def plan21(t):
    z=Zp(t); sun=(560,900+(372-900)*z); rs=150*z; u=sm(46.10,46.80,t); g_=sm(46.12,46.90,t); rr=mix(rs,1100,g_**1.6); c=(mix(560,560,g_),mix(sun[1],640,g_)); PO=PORCH.copy(); PO[:,0]=560+(PO[:,0]-560)*z; PO[:,1]=900+(PO[:,1]-900)*z; v=sm(TX0,TX1,t); hv=sm(TX0,TX0+.55,t)
    O_=lerp(polaire(PO,(560,640)),FEN_P,u) if u<1 else FEN_P; O_=lerp(polaire(O_,(560,640)),CAD_P,v) if v>0 else O_; T=chemin_(O_)
    up=1-(1-sm(46.35,47.0,t))**1.5; hc=900*(1-up)+1000*hv; le=1-(1-min(1,max(0,(t-46.95)/1.25)))**1.8; sx,sy=SOLX+10*math.sin(.9*t),mix(1040,SOLY,le); dedans=''; q=None
    if u<1 or rr<1000: q=plan20(t); yl=mix(900+(371-900)*z,1500,chute(46.08,46.60,t)); dedans=q[0]+clip(rect(-900,-900,2000,yl),p(chemin_(rond(c,rr)),RD))
    else: dedans=TOUTC(RD)
    if le>0 and v<=0: dedans+=el(sx,sy,SOLR*2.1,SOLR*2.1,RS)+el(sx,sy,SOLR*1.62,SOLR*1.62,J3)+el(sx,sy,SOLR*1.62,SOLR*1.62,'url(#po)')+el(sx,sy,SOLR*1.22,SOLR*1.22,J2)+el(sx,sy,SOLR,SOLR,J0)
    if v>0:                                                      # le soleil grossit, brûle toute la vitre : c'est la porte ouverte du juge
        B0=polaire(rond((sx,sy),SOLR),(sx,sy)); Bi=lerp(B0,TRO_P,v); C_=Bi.mean(0); dedans+=''.join(p(chemin_(C_+(Bi-C_)*(1+k_*(1-v))),cc_) for k_,cc_ in ((1.1,RS),(.62,J3),(.62,'url(#po)'),(.22,J2)))+p(chemin_(Bi),J0)
    if up>0 and hv<1: dedans+=T_(0,hc,ville21())
    if up>0: DM=lerp(_d,_l,v)+np.array([0,900*(1-up)]); dedans+=p(chemin_(DM),J8)+(T_(0,900*(1-up)+1000*hv,''.join(bloc(612+i*19,612,9,52,J2,a=0) for i in range(7))) if hv<1 else '')
    mw=sm(46.5,47.0,t)*(1-hv)
    if mw>.01: dedans+=meneau(t,mw)
    s=TOUTC(J8)+clip(T,dedans); w=sm(46.8,47.3,t)*(1-sm(48.6,48.95,t))
    if w>.01: s+=''.join(tr('M'+'L'.join(f'{x+30*math.sin(y/150+1.3*t+x):.1f} {y:.1f}' for y in np.linspace(200,200+960*w,30)),J5 if i%2 else J3,7 if i%2 else 3) for i,x in enumerate((132,196,236,930,978,1022)))
    W=TOUTC(NN)+clip(T,(q[1] if q is not None else PLEIN)+(p(chemin_(rond(c,rr)),BL) if q is not None else '')); W2=PLEIN if w>.01 else TOUTC(NN)+clip(T,PLEIN)
    return s,W,W2
@functools.lru_cache(None)
def _gr(): y,x=np.mgrid[0:1360,0:1080].astype('float32'); return x,y
def flou_fievre(im,t):
    """Il voit trouble : tout ondule, se dédouble, perd et retrouve le point."""
    f=sm(46.9,47.7,t)*(1-sm(48.75,49.25,t))
    if f<=.004: return im
    x,y=_gr(); X=x+f*(20*np.sin(y/95+2.1*t)+9*np.sin(y/41-3.0*t)); Y=y+f*(15*np.sin(x/120-1.7*t)); a=cv2.remap(im,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); np_=.5-.5*math.cos(2*math.pi*(t-46.9)/1.15); sg=f*(1.2+8.5*np_)
    d=f*(16+34*np_); M_=lambda dx,dy: cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(1080,1360),borderMode=cv2.BORDER_REPLICATE); b=cv2.addWeighted(M_(d,-d*.35),.5,M_(-d*.8,d*.3),.5,0); a=cv2.addWeighted(a,1-.44*f,b,.44*f,0); return cv2.GaussianBlur(a,(0,0),sg) if sg>.4 else a
# ---- 22, 23 : le juge ; il parle, il rit, il souffle sa fumée ; lui ne tient pas en place
def juge_p(t):
    """Le profil, la cigarette, la bouche. Renvoie (points, bout de la cigarette, angle de la cigarette, sa place)."""
    par=sm(50.05,50.25,t)*(1-sm(51.95,52.1,t))+sm(52.62,52.8,t)*(1-sm(53.30,53.45,t))+sm(54.35,54.5,t); syl=max(0,.62*math.sin(2*math.pi*2.7*t)+.45*math.sin(2*math.pi*4.1*t+1.3)); m=par*min(1,1.25*syl); ri=sm(51.75,51.95,t)*(1-sm(52.45,52.7,t))+sm(53.35,53.55,t)*(1-sm(54.2,54.45,t)); m=max(m,ri*(.75+.25*math.sin(2*math.pi*5*t))); so=min(1,ri+.35*sm(52.7,53.1,t)); th=math.radians(1.6*math.sin(1.7*t)*par-7*ri+2.2*math.sin(.9*t)); dy=-13*ri*abs(math.sin(2*math.pi*2.9*t)); bouf=0; o=[]
    HA_=[(-20,150,1),(110,132),(250,150),(348,214),(398,300),(414,392),(408,440),(424,470),(462,520),(470,546),(440,562),(424,572),(434-7*so+9*bouf,594),(450-10*so+10*bouf,612-5*so),(436-12*so,626-9*so)]
    aj=math.radians(9.5*m+3*bouf); co=(398-34*so,628-22*so); JA=[(436-10*so,630-5*so),(446-9*so+9*bouf,648),(430-6*so,664),(420,690),(430,730),(406,772),(350,794),(326,808)]; rj=lambda a,b: (236+(a-236)*math.cos(aj)-(b-590)*math.sin(aj),590+(a-236)*math.sin(aj)+(b-590)*math.cos(aj)); ouv=max(m,.55*so)
    P=HA_+([(mix(436-12*so,co[0],min(1,ouv*1.6)),mix(626-9*so,co[1],min(1,ouv*1.6)),1)] if ouv>.03 else [])+[(*rj(a,b),1) if i==0 and ouv>.03 else rj(a,b) for i,(a,b) in enumerate(JA)]+[(372,850),(396,900),(380,952),(432,1010),(560,1110),(640,1240),(668,1420,1),(-20,1420,1)]
    def tour(a,b): w_=min(1,max(0,(960-b)/190)); w_=w_*w_*(3-2*w_); q=th*w_; return 180+(a-180)*math.cos(q)-(b-920)*math.sin(q),920+(a-180)*math.sin(q)+(b-920)*math.cos(q)+dy*(1 if b<1300 else 0)
    for a,b,*r in P: o.append((*tour(a,b),*r))
    x0,y0=rj(430-8*so,634-6*so); ac=math.radians(-9+15*m-6*so); L=[(x0+l*math.cos(ac)-n*math.sin(ac),y0+l*math.sin(ac)+n*math.cos(ac)) for l,n in ((-26,-6),(92,-6),(92,6),(-26,6),(104,-6),(104,6),(98,0))]; L=[tour(*q) for q in L]; return o,L
@functools.lru_cache(None)
def mur22():
    X0,Y0,X1,Y1=706,652,946,1130; s=murT(-60,-60,1140,1096,J1,J2,104,1.8)+planches(1130,826,860,J5,ec=170); s+=bloc(-60,1082,1200,48,J7,a=0)+bloc(-60,1076,1200,8,J3,a=0)+bloc(-60,1126,1200,5,J8,a=0)
    s+=bloc(X0-30,Y0-30,X1-X0+60,Y1-Y0+30,J8,a=0)+bloc(X0-26,Y0-26,X1-X0+52,Y1-Y0+26,RD,a=0)+tr(f'M{X0-13} {Y1}V{Y0-13}H{X1+13}V{Y1}',RS,4)+bloc(X0,Y0,X1-X0,Y1-Y0,J0,a=0); s+=D([(X0,Y1),(X1,Y1),(X1+60,1420),(X0-300,1420)],J1); return s
def assis22(t):
    """Il ne tient pas en place : le genou tremble, il lève la tête vers le juge, la rentre, se balance."""
    te=14+13*math.sin(1.25*t)+9*math.sin(2.7*t+1)-20*math.exp(-((t-51.9)/.25)**2); an=1.9*math.sin(2.1*t)+.9*math.sin(5.3*t); tr_=1.1*abs(math.sin(2*math.pi*3.3*t)); return g(f'rotate({an:.2f} 24 -30)',T_(0,-tr_*.6,homme(-90,4,pose='assis',tete=te)))
def fumee22(t,x0,y0,k=1.):
    N=30; F=[]; h=mix(0,1,k)
    for i in range(N+1): u=i/N; y=mix(y0,-70,u); a=min(1,u*3); F.append((x0+34*u+a*(40*math.sin(8.6*u-2.6*t)+22*math.sin(16*u-3.6*t+1)*u),y,(3.5+25*u)*k))
    L=np.array([(x-w,y) for x,y,w in F]+[(x+w,y) for x,y,w in F[::-1]]); return p(chemin_(lisse_f(L[1:-1],220)),J0,op=.92) if k>.02 else ''
def scene22(t):
    X0,Y0,X1,Y1=706,652,946,1130; s=mur22(); lw=46*sm(49.55,50.2,t); P,L=juge_p(t)
    if lw>1: s+=D([(X1,Y0),(X1-lw,Y0+20*lw/46),(X1-lw,Y1-16*lw/46),(X1,Y1)],RS)+D([(X1-lw,Y0+20*lw/46),(X1-lw-7*lw/46,Y0+22*lw/46),(X1-lw-7*lw/46,Y1-16*lw/46),(X1-lw,Y1-16*lw/46)],J3)+el(X1-lw*.78,896,4.5*lw/46,7,J1)
    s+=clip(poly([(X0,Y1),(X1,Y1),(X1+60,1420),(X0-300,1420)]),D([(XA-20,Y1),(XA+84,Y1),(XA+30,1420),(XA-170,1420)],J5,.85)); s+=au(XA,Y1,KA,chaise_c(-1)+assis22(t))
    s+=D(L[:4],J0)+D([L[1],L[4],L[5],L[2]],RD)+el(L[6][0],L[6][1],8+2*math.sin(2.3*t),8+2*math.sin(2.3*t),RD)+S(P,J8)+fumee22(t,L[6][0]+3,L[6][1]-8,1-sm(52.75,53.4,t))
    cl=Z((-60,560),(1140,150),(1140,1130),(-60,1130))+Z((X0,Y1),(X1,Y1),(X1+60,1420),(X0-300,1420))+p(poly(L[:4]),BL)+O(L[6][0],L[6][1],12); return [s,TOUTC(NN)+cl,PLEIN]
# ---- 24 : Sonia ; la composition de la vidéo en ligne, redessinée
LUX,LUY,LR=636.,356.,112.; FX,FY,FW,FH=236.,92.,620.,742.
KC,OX,OY=.90,540.,640.
@functools.lru_cache(None)
def fond24():
    """La chambre de Sonia : le mur du fond, les deux murs de côté qui fuient, le plancher."""
    G_,D_G,B_=60.,1020.,1010.; s=murT(-400,-300,1500,B_,J1,J2,112,1.9)+bloc(-400,B_-44,1900,44,J5,a=0)+bloc(-400,B_-50,1900,7,J3,a=0); s+=D([(-700,-300),(G_,-300),(G_,B_),(-700,1800)],J6)+D([(1800,-300),(D_G,-300),(D_G,B_),(1800,1800)],J4)+tr(f'M{G_} -300V{B_}L-700 1800',J2,5)+tr(f'M{D_G} -300V{B_}L1800 1800',J8,5)
    F_=lambda a: (540+(a-540)*2.7,1900); s+=D([(G_,B_),(D_G,B_),F_(D_G),F_(G_)],J5)
    for i in range(0,11): a=G_+i*(D_G-G_)/10; b=F_(a); s+=tr(f'M{a:.0f} {B_}L{b[0]:.0f} {b[1]}',J8,4)
    R=random.Random(12)
    for i in range(34): u=R.uniform(.02,.6); a=R.uniform(G_,D_G); f=lambda u_: (mix(a,F_(a)[0],u_),mix(B_,1900,u_)); s+=trait(*f(u),*f(u+.06),3,J7,R)
    X,Y,W,H=FX,FY,FW,FH; yh=Y+H*.66; v2=toits(range(250,860,44),yh-12,(10,54),44,RS,R)+toits(range(240,870,50),yh,(10,40),50,J8,R,J1)+isaac(372,yh-2,.80,J8,J2,J4)+bloc(X,yh-3,W,18,J8,a=0)+bloc(X,yh+14,W,H,J3,a=0)
    for i in range(60): a,b=R.uniform(X-20,X+W),R.uniform(yh+24,Y+H-10); v2+=trait(a,b,a+R.uniform(30,120),b+1,3.6,R.choice((J5,J1,J1,RD)),R)
    return s,v2+S([(LUX-52,yh+16),(LUX+52,yh+16),(LUX+84,Y+H),(LUX-84,Y+H)],J1,.75)
def cadre24():
    X,Y,W,H=FX,FY,FW,FH; return tr(f'M{X} {Y}h{W}v{H}h{-W}Z',J8,30)+tr(f'M{X-18} {Y-18}h{W+36}v{H+36}h{-W-36}Z',J2,6)+bloc(X+W/2-10,Y,20,H,J8,a=0)+bloc(X,Y+H*.265,W,14,J8,a=0)+bloc(X-52,Y+H+14,W+104,26,J8,a=0)+tr(f'M{X-52} {Y+H+13}H{X+W+52}',J2,5)
def table24(t):
    x,y=540.,898.; s=S([(x-9,y+10,1),(x+9,y+10,1),(x+13,y+110),(x+10,y+176),(x+66,y+222),(x+70,y+232,1),(x+52,y+232,1),(x,y+206),(x-52,y+232,1),(x-70,y+232,1),(x-66,y+222),(x-10,y+176),(x-13,y+110)],J8)
    s+=el(x,y+10,150,23,J8)+el(x,y,150,23,J5)+el(x,y-2,146,20,J3)+el(x+6,y-3,64,9,J1)
    s+=el(x,y-6,30,7,J8)+bloc(x-10,y-86,20,80,J0,a=3)+bloc(x+4,y-82,6,74,J2,a=0)+tr(f'M{x} {y-86}v-10',J8,3)+flamme(x,y-92,t,.95)+S([(x+58,y-2,1),(x+60,y-20),(x+84,y-30),(x+112,y-22),(x+118,y-2,1)],J4)+tr(f'M{x+78} {y-25}l5 11M{x+94} {y-26}l5 11',J8,3)+''.join(el(x+a,y+b,12,4,J8)+el(x+a,y+b-3,12,4,J1) for a,b in ((-86,-2),(-64,3),(-76,-6))); return s
def sonia24(t):
    b=sm(56.6,58.0,t); te=1.6*math.sin(1.1*t)+5*b; s=S([(-9,-66,1),(10,-66,1),(17,-52),(24,-38),(27,-20),(33,-2,1),(20,0),(-34,0,1),(-37,-3),(-33,-10),(-31,-26),(-29,-37),(-22,-44),(-12,-49)],J8); return s+g(f'translate(4 0) rotate({-te*.5:.2f} 0 -60)',clip(rect(-80,-190,80,-56),sonia_(-90,0)))
def lui24(t):
    by=sm(55.6,57.9,t); return g(f'rotate({1.6*by+.5*math.sin(1.4*t):.2f} -20 -32)',homme(90,4,pose='assis',tete=2+19*by+1.5*math.sin(1.2*t)))
def cam24(t): return KC*(1+.05*TH.avance(54.4,60.5,t,.2,.2)),LUY-24*max(0,(t-54.8)/4)
def plan24(t):
    k,ly=cam24(t); fo,ville=fond24(); X,Y,W,H=FX,FY,FW,FH
    s=fo+clip(rect(X,Y,X+W,Y+H),bloc(X,Y,W,H,RD,a=0)+el(LUX,ly,LR,LR,J0)+tr(chemin_(rond((LUX+9,ly-6),LR)),J8,4)+ville)+cadre24()
    s+=el(540,1132,390,40,J8,op=.8)+au(352,1128,3.15,chaise_c(1)+lui24(t))+au(742,1128,3.15,g('translate(-2 0)',re.sub('XX','',chaise_s()))+sonia24(t))+table24(t); Q=lambda q: pose(OX,OY,k,OX,OY,q); fl=1+.02*math.sin(8.7*t)
    cl=Z((60,960),(1020,560),(1020,1010),(60,1010))+Z((X,Y),(X+W,Y),(X+W,Y+H),(X,Y+H))+O(540,830,190*fl)+Z((250,1010),(1020,1010),(1240,1200),(300,1200)); de=TOUTC(NN)+Z((60,-300),(1020,-300),(1020,1010),(60,1010))+Z((60,1010),(1020,1010),(1836,1900),(-756,1900)); return [Q(s),TOUTC(NN)+Q(cl),TOUTC(NN)+Q(de)]
def chaise_s(): return g('translate(-14 0)',chaise_c(-1))
TR0,TR1=52.95,54.05; TF0,TF1=54.36,55.05
def plan2223(t):
    q=scene22(t)
    if t<TD1: w=chute(TD0,TD1,t); C=np.array(CP); T=chemin_((CADRE22-C)*np.array([1+6*w,1+5*w])+C+np.array([(0,520*w),(0,-420*w),(0,0),(0,0)])); q=[TOUTC(J8)+clip(T,q[0]),TOUTC(NN)+clip(T,q[1]),TOUTC(NN)+clip(T,q[2])]
    if t>TR0:                                                    # le rond de fumée va prendre la place de la lune ; il se remplit : c'est elle ; la chambre de Sonia s'ouvre autour
        k,ly=cam24(t); lx,ly=OX+(LUX-OX)*k,OY+(ly-OY)*k; R_=LR*k; P,L=juge_p(TR0); u=1-(1-min(1,(t-TR0)/(TR1-TR0)))**1.9; x,y=mix(500,lx,u),mix(632,ly,u); r=mix(10,R_,u); ap=mix(.42,1,sm(0,.75,u)); ep=mix(7,30,u); pl=sm(54.0,54.40,t); an=np.linspace(0,2*math.pi,220,endpoint=False); bo=.05*(1-pl)
        C_=lambda rr,ph=0.: np.c_[x+ap*rr*(1+bo*np.sin(3*an+2.2*t+ph))*np.cos(an),y+rr*(1+bo*np.sin(2*an-1.7*t+ph))*np.sin(an)]; it=C_(max(.5,(r-ep)*(1-pl)),.5); o=TH.avance(TF0,TF1,t,.6,.15)
        if o>0: B=plan24(t); M_=np.array([x,y]); c0=rond((0,0),1.,n=160); sq=np.sign(c0)*np.abs(c0)**mix(1,.35,min(1,o*2)); T=chemin_(M_+sq*np.array([mix(R_,1100,o),mix(R_,1500,o)])); q=[q[i]+clip(T,B[i]) for i in range(3)]
        if t<TF1: an_=f'<path fill-rule="evenodd" d="{chemin_(C_(r))+(chemin_(it) if pl<1 else "")}" fill="%s"/>'; q[0]+=(an_%J0+(tr(chemin_(C_(r-ep*.5,.25)),J1,4*(1-pl)+.01) if pl<.98 else '')) if o<=0 else ''; q[1]+=an_%BL; q[2]+=an_%BL
    return q
# ---- 24 → 25
def plan2425(t):
    """On avance vers la lune : la fenêtre et eux deux sortent du cadre. Elle s'étire et devient la glace ; le mur vient autour."""
    k,ly=cam24(t); mx,my=OX+(LUX-OX)*k,OY+(ly-OY)*k; w=TH.avance(TM_0,58.78,t,.5,.35); kz=math.exp(math.log(3.3)*w); Z__=lambda q: pose(mix(mx,540,w),mix(my,500,w),kz,mx,my,q); q=[Z__(z_) for z_ in plan24(t)]; q=[q[0],TOUTC(NN)+q[1],TOUTC(NN)+q[2]]
    u=sm(58.25,TM_1,t); P=lerp(rond((mix(mx,540,w),mix(my,500,w)),LR*k*kz),rond(MIC,MRX,MRY),u); v=sm(58.38,TM_1,t); y=mix(-500,2000,v); T=chemin_(np.array([(-900,-3000),(2000,-3000),(2000,y-420),(-900,y+420)])); A=plan25(t,0); c=P.mean(0); bz=max(0,1-sm(TM_0,58.3,t)); s=q[0]+clip(T,A[0]); L_=chemin_(P); G=(lambda n: chemin_(c+(P-c)*(1+np.array([n/MRX,n/MRY]))))
    if u>0: s+=p(G(62*u),J8)+p(G(54*u),J3)+tr(G(44*u),J1,5*u)+p(G(20*u),J5)+p(G(9*u),J8)
    s+=p(L_,J0)
    if bz>.01: kk=k*kz; X_=mix(mx,540,w)+(FX+FW/2-LUX)*kk; Y_=mix(my,500,w)+(FY+FH*.265+7-ly)*kk; s+=clip(L_,bloc(X_-10*kk*bz,-900,20*kk*bz,3500,J8,a=0)+bloc(-900,Y_-7*kk*bz,3500,14*kk*bz,J8,a=0))
    x=-420+110*(t-58.4); s+=clip(T,clip(L_,p(L_,J1)+D([(x,1000),(x+230,1000),(x+760,-40),(x+530,-40)],J0)+D([(x+290,1000),(x+340,1000),(x+870,-40),(x+820,-40)],J0)+g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',reflet(t)))+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)))
    return [s,q[1]+clip(T,A[1])+p(L_,BL),q[2]+clip(T,A[2])+p(L_,BL)]

# ================================================================ retouches du 26 décembre, 21 h 02
# ---- 11 → 12 : on plonge dans la doublure rouge ; ce rouge se resserre, c'est le tapis ; les marches s'y dessinent une à une
TV0,TV1=29.62,31.35
def ombre12d(c,t):
    if t<30.70: return ''
    return T_(0,760*(1-(1-(1-min(1,(t-30.70)/.60))**2.2)),ombre12c(c,t)) if t<31.30 else ombre12c(c,t)
AA.ombre12=ombre12d
def manteau_escalier(t):
    ht=1700*chute(29.66,30.22,t); a0=2.8*math.sin(2.3*(t-28.9))*math.exp(-.3*max(0,t-28.9)); el_=sm(29.72,30.0,t); m2=lambda a,b: mix(a,b,el_); ba=(1-math.exp(-6*max(0,t-29.8)))*3.2*math.sin(7*(t-29.8))
    bo=f'M540 40C{m2(500,512):.0f} 220 {m2(452,496):.0f} {m2(360,340):.0f} {m2(440,492):.0f} {m2(470,430):.0f}Q{m2(470,520):.0f} {m2(560,520):.0f} {m2(528,556):.0f} {m2(512,430):.0f}C{m2(545,566):.0f} {m2(400,340):.0f} 552 240 548 40'
    gl=1+.075*max(0,t-27.4)/(TH.FIN2-27.4); K=math.exp(1.32*TH.avance(29.80,30.62,t,.6,.15)); Zo=lambda q: pose(540,760,K,540,760,q); G=lambda P: [(540+(a-540)*gl,560+(b-560)*gl) for a,b in P]; g_,d_=(G(q) for q in TH.bords(1.))
    dou=pose(540,560,gl,540,560,TH.doublure()+g(f'rotate({a0+ba:.2f} 540 60)',tr(bo,J8,13)+tr(bo,J1,5))+T_(.25*ht,ht,g(f'rotate({a0+ht*.012:.3f} 540 60)',g('translate(484 482) rotate(5) scale(15.4)',hache())))); T0=poly([*g_,*d_[::-1]])
    rg=sm(30.50,31.06,t)
    if rg<=0:
        M=TH.plan1011(min(t,30.4)); lit=g('scale(1)',Z((540,40),(760,40),(960,820),(330,1120),(250,760))); return [Zo(M[0]+clip(T0,dou)),TOUTC(NN)+Zo(M[1]+clip(T0,TOUTC(NN)+pose(540,560,gl,540,560,lit)+(pose(540,560,gl,540,560,g('translate(484 482) rotate(5) scale(15.4)',SU.fer('scale(1)',1))) if ht<=0 else ''))),TOUTC(NN)+Zo(M[2])]
    E=escalier(t); c=C12(t); r=math.radians(c.r); R2=lambda P: np.array([(560+(a-560)*math.cos(r)-(b-700)*math.sin(r),700+(a-560)*math.sin(r)+(b-700)*math.cos(r)) for a,b in P]); H_=lambda z: (z-Z0)/GI*HA; zz=[Z0+NM_*GI,3.4,2.0,max(.62,c.z+.25)]
    L1=R2(c.pol(*[(-.62,H_(z),z) for z in zz])); Rr=R2(c.pol(*[(.62,H_(z),z) for z in zz])); L0=np.array([(-260,-500),(-260,250),(-260,850),(-260,1700)],float); R0=L0*[-1,1]+[1080,0]; La,Ra=lerp(L0,L1,rg),lerp(R0,Rr,rg); Tz=chemin_(np.r_[La,Ra[::-1]]); red=Zo(clip(T0,dou)); s=E[0]+(clip(Tz,TOUTC(RD)+red)+tr(chemin_(La).replace('Z',''),J3,4)+tr(chemin_(Ra).replace('Z',''),J3,4) if t<31.3 else ''); cl=E[1]+clip(Tz,PLEIN); de=E[2]+clip(Tz,PLEIN); st=''
    for i in range(NM_):                                        # chaque marche sort du rouge, du milieu vers les bords
        z=Z0+i*GI; w=.64*sm(30.74+.008*i,31.02+.012*i,t); h=i*HA
        if w<=.004 or z+GI<c.z+.18: continue
        z0=max(z,c.z+.18); P=R2(c.pol((-w,h if z0==z else h+HA,z0),(-w,h+HA,z0),(-w,h+HA,z+GI),(w,h+HA,z+GI),(w,h+HA,z0),(w,h if z0==z else h+HA,z0))); st+=chemin_(P)
    if st: s+=clip(st,E[0]); cl+=clip(st,TOUTC(NN)+E[1]); de+=clip(st,TOUTC(NN)+E[2])
    return [s,TOUTC(NN)+cl,TOUTC(NN)+de]
# ---- 14 → 16 : on reste devant la porte ; l'ombre de la hache monte dessus, s'arrête, s'abat ; la chaîne saute ; dans la pièce, il ne reste que l'écharpe
CP1=36.38
def tw(t):
    """Le temps de la porte : elle reste entrouverte jusqu'au coup."""
    return t if t<35.2 else 35.2+.09*(t-35.2)/(CP1-35.2) if t<CP1 else t-CP1+35.29
def vieille14d(t_):
    t=TREEL[0]
    if t>=CP1: return ''
    rec=sm(35.75,36.35,t); lev=sm(35.55,35.95,t); return T_(52+6*rec,-10*lev,g(f'rotate({-3.4*sm(34.75,35.15,t)+2.2*(1-sm(34.45,34.8,t))-.8*lev+.4*math.sin(3*t):.2f} 420 1236)',au(444,268+138*5.9,5.9,usuriere_(-90,34))+D([(322,1030),(520,1030),(520,1236),(296,1236),(313,1090)],J8)))
TREEL=[0.]; AA.vieille14=vieille14d; vieille14=vieille14d
hache3_=hache3
def hache3(t):
    if t<38.35: return None
    u=TH.avance(38.35,39.05,t,.2,.7); b=sm(38.8,39.3,t); return f'translate({836+330*(1-u):.2f} {1120+660*(1-u)+11*math.sin(2.3*(t-38.75))*b:.2f}) rotate({28+24*(1-u)+1.2*math.sin(1.7*(t-38.75))*b:.2f}) scale(-21 21)'
elle3=lambda t,z: ''
fissures=lambda t: ''
COUP1=-99.; TN0,TN1=37.30,38.12; TL0,TL1=37.62,38.24
_ech=echarpe3
def echarpe3(t): return _ech(36.47+(t-CP1-.02)*.92)
def ombre_hache(t):
    """L'ombre de la hache, immense, sur la porte et dans la fente."""
    if t<35.42 or t>=CP1+.10: return ''
    if t<36.40: u=1-(1-min(1,(t-35.42)/.72))**2.2; ar=sm(36.14,36.40,t); x,y,a=mix(1660,1040,u)+16*ar,mix(1500,360,u)-46*ar,mix(74,6,u)+9*ar
    else: u=min(1,(t-36.40)/(CP1-36.40))**2.2; x,y,a=mix(1056,855,u),mix(314,430,u),mix(15,-52,u)
    return g('scale(1)',g(f'translate({x:.1f} {y:.1f}) rotate({a:.2f}) scale(-31 31)',re.sub('#[0-9a-fA-F]{6}',J8,hache())),.90)
def eclats2(t):
    x=t-CP1
    if not 0<=x<.26: return ''
    R=random.Random(9); s=''; X,Y=430.,860.
    for i in range(18):
        a=2*math.pi*(i+R.uniform(-.3,.3))/18; r0=110+1500*x+R.uniform(0,80); f=max(0,1-x/.26); l,w=(340+R.uniform(0,340))*f,(22+R.uniform(0,20))*f; ca,sa=math.cos(a),math.sin(a); s+=D([(X+r0*ca-w*sa,Y+r0*sa+w*ca),(X+(r0+l)*ca,Y+(r0+l)*sa),(X+r0*ca+w*sa,Y+r0*sa-w*ca)],J0 if i%3 else J8)
    return s
def entre3(t_):
    t=TREEL[0]; E=escalier(t_); z=sm(35.36,35.86,t_)
    if z<=0: return E
    c=C12(t_); a,b,c_,d=rect_porte(c); K=math.exp(z*math.log(3.2)); mx,my=(a+c_)/2,(b+d)/2; q=lambda s: pose(mix(mx,540,z),mix(my,640,z),K,mx,my,s); bd=lambda u,v: (mix(mx,540,z)+K*(u-mx),mix(my,640,z)+K*(v-my)); x0,y0=bd(a,b); x1,y1=bd(c_,d)
    F=mix(474,770,max(0,(leaf(t_)-.62)/.38)) if leaf(t_)>.62 else 288+186*leaf(t_)/.62; xf=x0+(x1-x0)*(F-20-286)/514; T=poly([(x0,y0),(xf,y0),(xf,y1),(x0,y1)]); pi=lambda s: pose(mix((x0+x1)/2,540,z),mix(y1-60,680,z),mix(.62,1,z),540,mix(1140,680,z),s)
    li=p(T,BL); return q(E[0])+clip(T,pi(piece_(1)+battant(0)[0]+echarpe3(t))),q(E[1])+li+clip(T,pi(T_(0,-1700*(1-z),OMBR))),q(E[2])+li
def porte3(t):
    TREEL[0]=t; u=tw(t); q=escalier(u) if u<35.36 else entre3(u); z=sm(35.36,35.80,u); e=sm(33.6,34.75,t); K=math.exp(math.log(1.62)*TH.avance(33.6,34.75,t,.45,.45)*(1-z)+.13*TH.avance(34.1,37.2,t,.35,.2)*(1-z)); Q=lambda s: pose(540,mix(620,640,z),K,mix(mix(540,372,e),540,z),mix(mix(620,560,e),640,z),s)
    x=t-CP1; sec=(26*math.exp(-9*x)*math.sin(70*x+1.2),32*math.exp(-8*x)*math.cos(58*x)) if 0<=x<.6 else (0,0); W=lambda s: T_(*sec,avance4(t,s)); ec=eclats2(t)
    return [W(Q(q[0]))+W(ombre_hache(t))+ec,TOUTC(NN)+W(Q(q[1]))+re.sub('#[0-9a-fA-F]{6}',BL,ec),TOUTC(NN)+W(Q(q[2]))]
TROOM=CP1+.57
# ---- 24 : la fenêtre plus basse d'un cinquième, une seule bougie pour tout éclairer, l'eau qui bouge, ses avant-bras posés sur la table
from raskolnikov import Corps, Vue, chemin as chemin_r
FX,FY,FW,FH=236.,84.,620.,592.; LUX,LUY,LR=640.,282.,100.; YH=FY+FH*.66; TBY=934.; CDL=(540.,TBY-104)
def corps_assis(yaw,tete):
    c=Corps('assis',None,tete=tete); v=Vue(yaw,4); return p(chemin_r(unary_union([v.forme(x) for n,x in c.P.items() if not n.startswith('bras')])),J8)
def manche(P,r):
    q=lisse_pts_(P); return p(chemin_(np.array(LS(q).buffer(r).exterior.coords)),J8)
def lisse_pts_(P): 
    P=np.array(P,float); t_=np.arange(len(P)); u=np.linspace(0,len(P)-1,24); return np.c_[_P(t_,P[:,0])(u),_P(t_,P[:,1])(u)]
def lui24(t):
    by=sm(55.4,57.6,t); d=1.2*by; return manche([(-3,-76),(9,-65+d*.3),(22,-65.6),(37,-66.4)],3.7)+g(f'rotate({2.2*by+.5*math.sin(1.4*t):.2f} -20 -32)',corps_assis(90,4+17*by+1.5*math.sin(1.2*t)))+manche([(-4,-75+d),(8,-63.6),(18,-64),(31,-64.8)],4.3)
def sonia24(t):
    b=sm(56.4,57.8,t); te=1.4*math.sin(1.1*t)+5*b; av=5*sm(56.2,57.4,t); s=S([(-9,-66,1),(10,-66,1),(17,-52),(24,-38),(27,-20),(33,-2,1),(20,0),(-34,0,1),(-37,-3),(-33,-10),(-31,-26),(-29,-37),(-22,-44),(-12,-49)],J8); return s+manche([(-1,-84),(-11,-67),(-20,-65),(-31-av,-65.4)],3.2)+g(f'translate(4 0) rotate({-te*.5:.2f} 0 -60)',clip(rect(-80,-190,80,-56),sonia_(-90,0)))
@functools.lru_cache(None)
def fond24():
    G_,D_G,B_=60.,1020.,1010.; s=murT(-400,-300,1500,B_,J1,J2,112,1.9)+bloc(-400,B_-44,1900,44,J5,a=0)+bloc(-400,B_-50,1900,7,J3,a=0); s+=D([(-700,-300),(G_,-300),(G_,B_),(-700,1800)],J5)+D([(1800,-300),(D_G,-300),(D_G,B_),(1800,1800)],J5)+tr(f'M{G_} -300V{B_}L-700 1800',J8,5)+tr(f'M{D_G} -300V{B_}L1800 1800',J8,5)
    F_=lambda a: (540+(a-540)*2.7,1900); s+=D([(G_,B_),(D_G,B_),F_(D_G),F_(G_)],J3)
    for i in range(0,11): a=G_+i*(D_G-G_)/10; b=F_(a); s+=tr(f'M{a:.0f} {B_}L{b[0]:.0f} {b[1]}',J8,4)
    R=random.Random(12)
    for i in range(34): u=R.uniform(.02,.6); a=R.uniform(G_,D_G); f=lambda u_: (mix(a,F_(a)[0],u_),mix(B_,1900,u_)); s+=trait(*f(u),*f(u+.06),3,J5,R)
    yh=YH; v2=toits(range(250,860,44),yh-12,(8,40),44,RS,R)+toits(range(240,870,50),yh,(8,32),50,J8,R,J1)+isaac(366,yh-2,.66,J8,J2,J4)+bloc(FX,yh-3,FW,16,J8,a=0); return s,v2
LUNE=[1]
def mer24(t):
    """La Neva : chaque vague glisse un peu, s'étire et se resserre ; le reflet de la lune tremble."""
    X,Y,W,H=FX,FY,FW,FH; y0=YH+13; y1=Y+H; R=random.Random(33); s=bloc(X,y0,W,y1-y0,J3,a=0)+bloc(X,y0,W,(y1-y0)*.16,J4,a=0)
    for i in range(58):
        u=R.random()**1.15; y=mix(y0+8,y1-6,u); a=R.uniform(X-40,X+W); w=R.uniform(34,120)*(.5+.8*u); ph=R.uniform(0,6.28); v=R.uniform(.8,1.5); c_=R.choice((J5,J5,J1,J1,RD)); xx=a+(10+22*u)*math.sin(v*t+ph); ww=w*(1+.35*math.sin(1.9*v*t+ph)); yy=y+(1.2+2.6*u)*math.sin(1.6*t+ph); s+=S([(xx,yy,1),(xx+ww*.5,yy-2.6-1.6*u),(xx+ww,yy,1),(xx+ww*.5,yy+1.4+1.2*u)],c_)
    for i in range(15):
        u=i/14; y=mix(y0+7,y1-8,u); w=(34+44*u)*(1+.42*math.sin(2.4*t+i*1.9)); xx=LUX+(5+20*u)*math.sin(1.7*t+i*2.3); s+=S([(xx-w,y,1),(xx,y-3.2-4*u),(xx+w,y,1),(xx,y+3.0+3*u)],J0 if i%3 else J1)
    return s
def cadre24():
    X,Y,W,H=FX,FY,FW,FH; return tr(f'M{X} {Y}h{W}v{H}h{-W}Z',J8,28)+tr(f'M{X-17} {Y-17}h{W+34}v{H+34}h{-W-34}Z',J2,6)+bloc(X+W/2-9,Y,18,H,J8,a=0)+bloc(X,Y+H*.27,W,13,J8,a=0)+bloc(X-46,Y+H+14,W+92,24,J8,a=0)+tr(f'M{X-46} {Y+H+13}H{X+W+46}',J2,5)
def table24(t):
    x,y=540.,TBY; b=1132; s=S([(x-9,y+10,1),(x+9,y+10,1),(x+13,y+90),(x+10,b-54),(x+66,b-10),(x+70,b,1),(x+52,b,1),(x,b-26),(x-52,b,1),(x-70,b,1),(x-66,b-10),(x-10,b-54),(x-13,y+90)],J8)
    s+=el(x,y+10,166,24,J8)+el(x,y,166,24,J5)+el(x,y-2,162,21,J2)+el(x,y-3,92,12,J1)
    s+=el(x,y-6,30,7,J8)+bloc(x-10,y-92,20,86,J0,a=3)+bloc(x+4,y-88,6,80,J2,a=0)+tr(f'M{x} {y-92}v-10',J8,3)+flamme(x,y-98,t,1.05)+S([(x+92,y+4,1),(x+94,y-13),(x+116,y-22),(x+140,y-14),(x+146,y+4,1)],J4)+tr(f'M{x+110} {y-18}l5 10M{x+126} {y-19}l5 10',J8,3); return s
def plan24(t):
    k,ly=cam24(t); fo,ville=fond24(); X,Y,W,H=FX,FY,FW,FH; fl=1+.020*math.sin(8.7*t)+.014*math.sin(13.1*t+1)+.012*math.sin(5.3*t); vx,vy=3.5*math.sin(7.1*t)+2.5*math.sin(11.3*t),2.5*math.sin(9.7*t)
    qui=au(352,1128,3.15,chaise_c(1)+lui24(t)); elle=au(742,1128,3.15,chaise_s()+sonia24(t)); cx,cy=CDL
    om=clip(rect(60,-300,1020,1010),g(f'translate({cx-vx*2.4:.2f} {cy-vy*2.4:.2f}) scale({1.86*(1+(fl-1)*1.5):.4f}) translate({-cx} {-cy})',re.sub('#[0-9a-fA-F]{6}',J8,qui+elle)))
    s=fo+g('scale(1)',om,.62)+clip(rect(X,Y,X+W,Y+H),bloc(X,Y,W,H,RD,a=0)+(el(LUX,ly,LR,LR,J0)+tr(chemin_(rond((LUX+9,ly-6),LR)),J8,4) if LUNE[0] else '')+mer24(t)+ville)+cadre24()
    s+=el(540,1134,400,40,J8,op=.8)+qui+elle+table24(t); Q=lambda q: pose(OX,OY,k,OX,OY,q); fen=Z((X,Y),(X+W,Y),(X+W,Y+H),(X,Y+H))
    sol=p('M-900 1010H2000V3000H-900Z',NN); cl=TOUTC(NN)+O(cx+vx,cy+vy,250*fl)+el(540+vx,1150,330*fl,72*fl,BL)+fen; de=TOUTC(NN)+O(cx+vx*1.4,cy+vy,540*fl)+clip(rect(-900,1010,2000,3000),sol+el(540+vx,1100,620*fl,210*fl,BL))+fen; return [Q(s),TOUTC(NN)+Q(cl),TOUTC(NN)+Q(de)]
def cam24(t): return KC*(1+.05*TH.avance(54.4,60.5,t,.2,.2)),LUY-14*max(0,(t-54.8)/4)
# ---- 24 → 25 : on recule : cette chambre était un reflet dans une glace ; un éclat de lumière passe sur le verre, il ne reste que le chapeau
TG0,TG1,TG2=57.75,58.92,59.45
def plan25(t):
    K=1+.05*TH.avance(TG2,64.8,t,.3,.1); Q=lambda q: pose(540,620,K,540,620,q); P=rond(MIC,MRX,MRY)
    s=scene25(t)+glace(P,t)+clip(chemin_(P),g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',reflet(t)))+el(560,1150,300,26,J8,op=.7)+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)); return [Q(s),TOUTC(NN)+Q(Z((-60,760),(1140,300),(1140,1086),(-60,1086))+p(chemin_(P),BL)+Z((-60,1084),(1140,1084),(1140,1400),(330,1400),(-60,1230))),PLEIN]
@functools.lru_cache(None)
def mur25():
    """Le mur et la table, plus grands que l'image : on recule dedans."""
    return murT(-540,-540,1620,1130,J1,J2,96,1.7)+bloc(-540,1086,2160,900,RS,a=0)+bloc(-540,1086,2160,10,J2,a=0)+''.join(trait(x,1130+i*44,x+280,1133+i*44,3,J7,random.Random(i)) for i,x in enumerate((60,520,200,700,330)))
scene25=lambda t: mur25()
def plan2425(t):
    w=TH.avance(TG0,TG1,t,.45,.45); Ko=math.exp(math.log(3.5)*(1-w)); Qo=lambda q: pose(MIC[0],MIC[1],Ko,*MIC,q); ki=mix(1,.70,w); Qi=lambda q: pose(540,mix(640,500,w),ki,540,640,q); P=rond(MIC,MRX,MRY); L_=chemin_(P); B=plan24(t); c=np.array(MIC); G=lambda n: chemin_(c+(P-c)*(1+np.array([n/MRX,n/MRY])))
    cad=p(G(62),J8)+p(G(54),J3)+tr(G(44),J1,5)+p(G(20),J5)+p(G(9),J8); inv=lambda q: pose(*MIC,1/Ko,*MIC,Qi(q)); e=(t-(TG1-.17))/(TG2-TG1+.12); xb=mix(-700,1900,min(1.05,max(0,e))); dev=lambda a: np.array([(xb+a-900 if False else xb+a,-300),(xb+a-560,1300)])
    s=mur25()+cad; o=el(560,1150,300,26,J8,op=.7)+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)); vit=inv(B[0]); mc,md=inv(B[1]),inv(B[2])
    if e>0:                                                     # l'éclat : une bande claire en biais ; derrière elle, le verre doré et le reflet
        g0=chemin_(np.array([(-3000,-300),(xb,-300),(xb-560,1300),(-3000,1300)])); bd_=chemin_(np.array([(xb-60,-300),(xb+190,-300),(xb-370,1300),(xb-620,1300)])); x=-420+110*(t-58.4); vit+=clip(g0,p(L_,J1)+D([(x,1000),(x+230,1000),(x+760,-40),(x+530,-40)],J0)+D([(x+290,1000),(x+340,1000),(x+870,-40),(x+820,-40)],J0)+g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',reflet(t)))+p(bd_,J0); mc+=p(g0,BL)+p(bd_,BL); md+=p(g0,BL)+p(bd_,BL)
    s+=clip(L_,vit)+o; cl=Z((-900,1163),(1980,-60),(1980,1086),(-900,1086))+clip(L_,mc)+Z((-900,1084),(1980,1084),(1980,2200),(1900,2600),(330,1400),(-60,1230),(-900,860)); cl=Z((-60,760),(1140,300),(1980,-22),(1980,1086),(-900,1086),(-900,1082))+Z((-900,1084),(1980,1084),(1980,2600),(1500,2600),(330,1400),(-60,1230),(-900,1090))+clip(L_,TOUTC(NN)+mc)
    return [Qo(s),TOUTC(NN)+Qo(cl),TOUTC(NN)+Qo(PLEIN+clip(L_,TOUTC(NN)+md))]
def suite3(t):
    if t<TX1: return plan21(t)
    if t<55.05: return plan2223(t)
    if t<TG0: return plan24(t)
    if t<TG2: return plan2425(t)
    return plan25(t)
