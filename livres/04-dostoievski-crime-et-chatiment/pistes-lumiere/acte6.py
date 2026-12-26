# ================================================================ retouches du 26 décembre, 23 h 23 (lu en dernier par acte3_anim.py)
def _refait(nom,f,L,ns):                                        # la dernière définition du fichier
    q=open(Path(__file__).with_name(f)).read(); i=q.rindex(f'def {nom}('); j=re.search(r'\n(?=\S)',q[i:]); q=q[i:i+j.start()+1] if j else q[i:]
    for a,b in L: assert q.count(a)==1,(nom,q.count(a),a[:70]); q=q.replace(a,b)
    exec(q,ns)
# ---- 11 : le manteau s'ouvre comme un vrai tissu : deux pans qui tombent droit, la doublure se retourne au bord, un seul liseré
def ecart6(t): return 2.35*max(0,(t-OV0)/(OV1-OV0))**1.55
def bord4(t,sg):
    o=ecart6(t); ys=np.linspace(-120,1480,60); f=np.clip((ys+120)/1600/.72,0,1); sh=f*f*(3-2*f); return np.c_[540+sg*(o*(60+330*sh)*min(1,3*o)+760*max(0,o-.75)**1.25),ys]
def manteau6(t):
    c=C12(t); red,ct=feuille_rouge(t,c); u=sm(PL0,PL1,t); ro=lambda q: g(f'rotate({c.r*u:.3f} 560 700)',q); s=cl=de=''
    if u>0: E=escalier(t); s,cl,de=E[0],E[1],E[2]
    s+=ro(red); cl+=ro(clip(ct,PLEIN)); de+=ro(clip(ct,PLEIN))
    if u>0 and t>30.70: s+=c.rot(AA.ombre12(c,t))
    if t<OV1+.35:
        L,Rr=bord4(t,-1),bord4(t,1); kk,_=k_manteau(t); K=kk/TH.KF; o=ecart6(t)
        ht=1750*chute(29.86,30.34,t); a0=2.4*math.sin(2.3*(t-28.4))*math.exp(-.35*max(0,t-28.4)); K2=math.exp(.16*(t-28.6)); de_=sm(29.92,30.2,t); ax=lambda q: g(f'translate(498 700) scale({K2:.4f}) translate(-540 -700) rotate({a0:.3f} 540 -40)',q)
        if ht<1700: an=f'M534 -60C{mix(500,520,de_):.0f} 200 {mix(470,512,de_):.0f} 340 {mix(474,508,de_):.0f} {mix(470,400,de_):.0f}Q{mix(484,530,de_):.0f} {mix(540,456,de_):.0f} {mix(526,552,de_):.0f} {mix(486,400,de_):.0f}C{mix(552,560,de_):.0f} 360 556 200 548 -60'; s+=ax(tr(an,J8,15)+tr(an,J1,6)+T_(.30*ht,ht,g(f'rotate({ht*.010:.2f} 520 482)',g('translate(500 482) rotate(5) scale(15.4)',hache())))); cl+=ax(T_(.30*ht,ht,g('translate(500 482) rotate(5) scale(15.4)',SU.fer('scale(1)',1))))
        for sg,P in ((-1,L),(1,Rr)):
            ys=P[:,1]; h=np.clip((ys+120)/1600,0,1); rv=min(1,1.6*o)*(26+62*np.sin(math.pi*np.clip(h*1.02,0,1))**.8); F=P+np.c_[sg*rv,0*rv]                       # la doublure retournée, du pli au liseré
            pan=chemin_(np.r_[P,[(540+sg*2600,1480),(540+sg*2600,-120)]]); s+=p(pan,J8)
            for a,b in ((170,20),(360,34),(600,26)): s+=p(chemin_(np.r_[F+[sg*a,0],(F+[sg*(a+b),0])[::-1]]),J7)
            s+=p(chemin_(np.r_[P,F[::-1]]),RS)
            if sg>0:
                for y_ in TH.BOUT:
                    yb=700+(y_+62)*kk; xb=float(np.interp(yb,F[:,1],F[:,0]))+3.3*kk
                    if -60<yb<1420 and xb<1200: r_=31*K; s+=el(xb+4,yb+5,r_+1,r_+1,J8)+el(xb,yb,r_,r_,J3)+el(xb,yb,r_*.68,r_*.68,'none',J5,4.2)+''.join(el(xb+a*7,yb+b*7,3.6,3.6,J8) for a in (-1,1) for b in (-1,1)); de+=O(xb,yb,r_+2)
            ln='M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in F); s+=tr(ln,J2,7); de+=tr(ln,BL,9)+p(chemin_(np.r_[P,F[::-1]]),BL); cl+=p(pan,NN)
    X_=k_manteau(t)[1]-540; return [TOUTC(J8)+T_(X_,0,s),TOUTC(NN)+T_(X_,0,cl),TOUTC(NN)+T_(X_,0,de)]
manteau4=manteau6
# ---- 15 : le même choc que pour Lizaveta : une vraie hache, un temps d'arrêt, tout passe au rouge, les pétales sautent, elle est projetée
_pc=piece_
@functools.lru_cache(None)
def piece_(lit): return _pc(0) if not lit else _pc(1).replace(J2,'#@').replace(J1,RD).replace('#@',RS)
TEN=.30; TROOM=CP1+TEN+.56
def tw(t):
    x=t-CP1; return t if t<35.2 else 35.2+.09*(t-35.2)/(CP1-35.2) if x<0 else 35.30+.05*min(1,x/TEN)+max(0,x-TEN)
def echarpe3(t): return _ech(36.47+(t-CP1-.02)*.80)
AA.fond15=lambda: (_pc(1)+battant(0)[0]) if TREEL[0]<CP1 else piece_(1)+battant(0)[0]+echarpe3(TREEL[0])
fond15=AA.fond15
def vieille14e(t_):
    t=TREEL[0]; x=t-CP1
    if x<0: return vieille14d(t_)
    if x>.5: return ''
    y=max(0,x-.06); return T_(58-70*min(1,x/.05)-1500*y*y-160*y,-10+500*y*y,g(f'rotate({-4.2-10*min(1,x/.05)-120*y:.2f} 420 1236)',re.sub(RD,J8,au(444,268+138*5.9,5.9,usuriere_(-90,34)))+D([(322,1030),(520,1030),(520,1236),(296,1236),(313,1090)],J8)))
AA.vieille14=vieille14e; vieille14=vieille14e
HA0,HA1,HA2=np.array([1330,1560,52,21.]),np.array([1065,190,22,26.]),np.array([690,392,-38,25.])
def hache15(t):
    """La hache monte, s'arrête, s'abat. Renvoie (dessin, fer, traînée)."""
    x=t-CP1
    if t<35.24 or x>TEN+.34: return '','',''
    up=1-(1-min(1,(t-35.24)/.70))**2.2; ar=np.array([0,-26*sm(35.94,36.16,t),7*sm(35.94,36.16,t),0]); fr=max(0,min(1,(t-36.16)/(CP1-36.16)))**2.2; Q_=lambda q: (HA1+np.array([0,-26,7,0]))*(1-q)+HA2*q
    P_=(HA0*(1-up)+HA1*up+ar) if t<36.16 else Q_(fr)
    if x>=0: b=chute(TEN-.02,TEN+.30,x); P_=P_+np.array([900*b,1200*b,9*math.exp(-9*x)*math.sin(44*x),0])
    H=f'translate({P_[0]:.2f} {P_[1]:.2f}) rotate({P_[2]:.2f}) scale({-P_[3]:.3f} {P_[3]:.3f})'; tn=''
    if 0<fr and x<.10:
        e=1-max(0,x)/.10; O_=[]; I_=[]
        for i in range(16):
            q=max(0,fr-.75*(1-i/15)) if x<0 else mix(1-.75*e,1,i/15); Pq=Q_(q); r=math.radians(Pq[2]); F_=lambda a_,b: (Pq[0]+math.cos(r)*(-Pq[3]*a_)-math.sin(r)*Pq[3]*b,Pq[1]+math.sin(r)*(-Pq[3]*a_)+math.cos(r)*Pq[3]*b); O_.append(F_(16,-9)); I_.append(F_(15,mix(-9,11,i/15)))
        tn=chemin_(np.array(O_+I_[::-1]))
    return g(H,hache()),SU.fer(H,1),tn
def porte6(t):
    TREEL[0]=t; u=tw(t); q=escalier(u) if u<35.36 else entre3(u); z=sm(35.36,35.80,u); e=sm(33.6,34.75,t); K=math.exp(math.log(1.62)*TH.avance(33.6,34.75,t,.45,.45)*(1-z)+.13*TH.avance(34.1,37.2,t,.35,.2)*(1-z)); Q=lambda s: pose(540,mix(620,640,z),K,mix(mix(540,372,e),540,z),mix(mix(620,560,e),640,z),s)
    x=t-CP1; k=1+(.20*math.exp(-9*x) if x>=0 else .05*sm(35.6,36.16,t)); f=math.exp(-9*x) if x>=0 else 0; sec=(34*f*math.sin(70*x+1.2),40*f*math.cos(58*x),2.6*f*math.cos(50*x)); W=lambda s: g(f'translate({540+sec[0]:.2f} {600+sec[1]:.2f}) rotate({sec[2]:.3f}) scale({k:.4f}) translate(-540 -600)',s)
    h,fe,tn=hache15(t); ec=petales(t,CP1,500,500,24,1.15,5)+maillons(t,470,620); bl=re.sub('#[0-9a-fA-F]{6}',BL,ec); A_=lambda s: W(avance4(t,Q(s)))
    return [A_(q[0])+(W(p(tn,J0,op=.9)) if tn else '')+W(h)+ec,TOUTC(NN)+A_(q[1])+(W(p(tn,BL)) if tn else '')+W(fe)+bl,TOUTC(NN)+A_(q[2])+W(re.sub(BL,BL,fe))+bl]
porte3=porte6
# ---- 17, 18 : Lizaveta ne quitte plus le sol : l'ombre part de ses pieds, seul le haut du corps bouge
LIZ6=[("g(f'translate({x:.1f} {884+dy*.4:.1f}) rotate({an:.2f}) scale(4)',liz3(bp))","g(f'translate({x:.1f} 886) skewX({-an:.2f}) scale(4)',liz3(bp))")]
_refait('chambre3','acte3_anim.py',LIZ6,globals())
_refait('frappe3','acte3_retouches.py',[("g(f'translate({lx-26*peur:.1f} 884) rotate({an-5*peur+.5*peur*math.sin(38*t):.2f}) scale(4)',liz3(","g(f'translate({lx:.1f} 886) skewX({-an+5.5*peur-.5*peur*math.sin(38*t):.2f}) scale(4)',liz3("),
  ("{lx-26-60*min(1,x/.05)-1300*y_*y_-160*y_:.1f} {884+500*y_*y_:.1f}","{lx-60*min(1,x/.05)-1300*y_*y_-160*y_:.1f} {886+500*y_*y_:.1f}"),("A1=np.array([1000,250,24,26.])","A1=np.array([1062,250,22,26.])")],globals())
_ol=ombre_liz
def ombre_liz(x,k): return T_(0,-5,_ol(x,k))
# ---- 22, 23 : la silhouette du juge continue bien au-delà du bord gauche
_refait('juge_p','acte3_retouches.py',[("HA_=[(-20,150,1),(110,132)","HA_=[(-420,330,1),(-160,196),(-20,150),(110,132)"),("(668,1420,1),(-20,1420,1)]","(668,1420,1),(-420,1420,1)]")],globals())
# ---- 24 : on recule, il fait plus sombre ; Sonia est vraiment assise, plus petite que lui
KC=.84
def sonia24(t):
    b=sm(56.4,57.8,t); te=1.4*math.sin(1.1*t)+5*b; av=5*sm(56.2,57.4,t); s=S([(-7,-60,1),(9,-60,1),(14,-48),(21,-38),(24,-20),(29,-2,1),(18,0),(-30,0,1),(-33,-3),(-29,-10),(-27,-26),(-25,-35),(-19,-41),(-10,-46)],J8); return s+manche([(0,-74),(-9,-64.4),(-19,-64.8),(-31-av,-65.4)],2.9)+g(f'translate(3 -50) rotate({-te*.5:.2f}) scale(.97) translate(0 84)',clip(rect(-80,-190,80,-76),sonia_(-90,0)))
_refait('plan24','acte3_retouches.py',[("O(cx+vx,cy+vy,250*fl)+el(540+vx,1150,330*fl,72*fl,BL)","O(cx+vx,cy+vy,205*fl)+el(540+vx,1150,290*fl,60*fl,BL)"),("O(cx+vx*1.4,cy+vy,540*fl)","O(cx+vx*1.4,cy+vy,430*fl)"),("el(540+vx,1100,620*fl,210*fl,BL)","el(540+vx,1110,500*fl,165*fl,BL)")],globals())
# ---- 23 → 24 : le rond de fumée devient la lune ; on plonge dedans, on ressort : c'est la lune de la fenêtre de Sonia
ZL0,ZL1,ZL2=53.98,54.56,55.95; RF6=112.; RP6=1330.
_refait('fumee_t','acte4.py',[("a=sm(53.15,54.35,t)","a=sm(52.95,53.80,t)"),("sm(53.45,54.10,t)","sm(53.40,53.90,t)"),("sm(53.75,54.40,t)","sm(53.70,54.10,t)")],globals())
def plan2223(t):
    global LR
    k,ly=cam24(t); C=np.array([OX+(LUX-OX)*k,OY+(ly-OY)*k]); r1=LR*k
    if t>=ZL1:                                                   # on recule
        e=TH.avance(ZL1,ZL2,t,.12,.62); K=(RP6/r1)**(1-e); B=plan24(t); Q=lambda q: pose(C[0],C[1],K,C[0],C[1],q); return [Q(B[0]),TOUTC(NN)+Q(B[1]),TOUTC(NN)+Q(B[2])]
    q=scene22(t)
    if t<TD1+.02: T=chemin_(region22(t)); return [TOUTC(J8)+clip(T,q[0]),TOUTC(NN)+clip(T,q[1]),TOUTC(NN)+clip(T,q[2])]
    if t<52.30: return q
    P,L=juge_p(t); l0=LR; LR=RF6/k
    try: pts_,w,_,Rl=fumee_t(t,L[6][0]+3,L[6][1]-8)
    finally: LR=l0
    pl=sm(53.80,54.10,t); G=ruban4(pts_,w); G=G.buffer(9).buffer(-9)
    if t>53.85: G=G.intersection(PG(rond(C,Rl*(1+.9*(1-sm(53.85,54.22,t))),n=200)))
    if t>53.62: v=sm(53.62,53.98,t); an=PG(rond(C,Rl*mix(.72,1,v),n=200)); ri=Rl*mix(.70,0,sm(53.62,54.06,t)); G=G.union(an.difference(PG(rond(C,ri,n=200))) if ri>2 else an).buffer(0)
    f='<path fill-rule="evenodd" d="%s" fill="%s"/>'; q=[q[0]+f%(_ch(G),J0),q[1]+f%(_ch(G),BL),q[2]+f%(_ch(G),BL)]
    e=TH.avance(ZL0,ZL1,t,.62,.12)
    if e>0: K=(RP6/RF6)**e; Q=lambda x: pose(C[0],C[1],K,C[0],C[1],x); q=[Q(x) for x in q]
    return q
def suite3(t):
    if t<TX1: return plan21(t)
    if t<ZL2: return plan2223(t)
    if t<TG0: return plan24(t)
    if t<TG2: return plan2425(t)
    return plan25(t)
# ---- 29, 32 : le geste de la vidéo en ligne (geste.py : mêmes poses, mêmes temps), à la taille de la silhouette
KG6=.2015
def genou6(u,so=0.):
    G=geste_c(max(0,min(u,GFIN)),so/KG6*.5); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area); return (np.array(G.exterior.coords)*[-1,1]+[690,-1010.5])*KG6
_a6=pts(_H90,600); _b6=_aligne(_a6,pts(genou6(0),600))
def geste29(u,so=0): return genou6(u,so/3.)*K29+np.array([X29,Y29])
TK0,TK1=71.25,71.25+GFIN
def debout28(yaw,t): w=sm(69.98,70.45,t); return homme(yaw,5) if w<=0 else p(chemin_(lerp(_a6,_b6,w)),J8)
_refait('plan28','acte4_fin.py',[("S([(260,1170),(570,1154),(760,1166),(800,1186),(560,1206),(270,1194)],J8)","OM29"),("if m>.02 else homme(yaw,5))","if m>.02 else debout28(yaw,t))")],globals())
KS=.92                                                          # Sonia est plus petite que lui
def eux32(t):
    k=1.42; u=1.27*sm(80.55,81.75,t)+.02*math.sin(5.2*(t-81.7))*sm(81.7,82.,t); so=1.1*abs(math.sin(2.6*t))*sm(82.,82.4,t); P=genou6(u,so)*np.array([-k,k])+np.array([334,1001]); return p(chemin_(P),J8)+g(f'translate(248 1001) rotate({4*sm(81.8,82.7,t):.2f})',g(f'scale({k*KS})',sonia_(90)))
# ---- 31 : ils marchent côte à côte, lentement, vers nous
TR31=np.array([(838,438),(905,492),(880,566),(790,650),(690,735),(585,830),(490,930),(400,1040)],float); TRX,TRY=_P(_tu,TR31[:,0]),_P(_tu,TR31[:,1]); YAW31=-138
def sonia_pas(cy,yaw):
    b=math.sin(2*math.pi*cy); G=unary_union(_polys(homme(yaw,5,cycle=cy,m=.6))).intersection(PG([(-60,-12),(60,-12),(60,8),(-60,8)])); return p(''.join(chemin_(np.array(q.exterior.coords)) for q in getattr(G,'geoms',[G]) if not q.is_empty),J8)+g(f'translate(0 {-4.5-1.0*abs(b):.2f}) skewX({1.6*b:.2f})',sonia_(yaw))
def eux31(t):
    s=''; a=4.25+.105*(t-75.9); zz=lambda y: (.20+.48*((y-430)/520))*1.75; ec=24.
    for i in range(int(a*30)):
        u=i/30; x,y=float(TRX(u)),float(TRY(u)); z=.35+1.35*((y-430)/500); w=zz(y)
        for sg in (-1,1): m=z*(3.2 if i%2 else -3.2); s+=el(x+sg*ec*w+m,y+sg*.14*ec*w+.4*m,2.9*z,1.6*z,J5)
    x,y=float(TRX(a)),float(TRY(a)); z=zz(y); cy=.42*(t-75.9)
    for sg,f in ((-1,0),(1,1)):
        X,Y=x+sg*ec*z,y+sg*.14*ec*z; k=z*(KS if f else 1); c_=(cy+.44*f)%1; s+=D([(X-9*z,Y-2),(X+9*z,Y-2),(X+90*z,Y+110*z),(X+58*z,Y+112*z)],J5,.55)+au(X,Y,k,sonia_pas(c_,YAW31) if f else homme(YAW31,5,cycle=c_,m=.6))
    return s
