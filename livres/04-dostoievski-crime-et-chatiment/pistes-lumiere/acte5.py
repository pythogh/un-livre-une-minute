# ================================================================ retouches du 26 décembre, 22 h 50 (lu en dernier par acte3_anim.py)
_cl=A2.cloche
def cloche5(x,y,k,a=0): q=_cl(x,y,k,a); i=q.rindex('<path'); return q[:i]                   # sans le cordon rouge, qui passait devant la cloche
AA.cloche=cloche5
# ---- 15 : sur « fait », le coup ; toute l'image se fend, les deux moitiés s'écartent, derrière il n'y a plus que la pièce
FENTE5=np.array([(664,-60),(610,90),(648,190),(566,330),(606,440),(520,590),(572,700),(486,850),(534,960),(452,1110),(500,1220),(420,1420)],float)
def ombre_hache(t):
    if t<35.28 or t>=CP1+.13: return ''
    if t<36.20: u=1-(1-min(1,(t-35.28)/.62))**2.2; ar=sm(35.95,36.20,t); x,y,a=mix(1660,1040,u)+22*ar,mix(1500,360,u)-60*ar,mix(74,6,u)+11*ar
    else: u=min(1,(t-36.20)/(CP1-36.20))**2.3; d=max(0,t-CP1); x,y,a=mix(1062,862,u)-160*d/.13,mix(300,470,u)+900*d/.13,mix(17,-52,u)
    return g('scale(1)',g(f'translate({x:.1f} {y:.1f}) rotate({a:.2f}) scale(-31 31)',re.sub('#[0-9a-fA-F]{6}',J8,hache())),.92)
def copeaux5(t):
    """Le bois éclate : de longs copeaux noirs et clairs, tous partis de la fente."""
    x=t-CP1-.04
    if not 0<=x<1.1: return ''
    R=random.Random(15); s=''
    for i in range(34):
        j=R.uniform(0,len(FENTE5)-1.01); k=int(j); X,Y=FENTE5[k]*(1-j+k)+FENTE5[k+1]*(j-k); sg=-1 if i%2 else 1; vx,vy=sg*R.uniform(300,1500),R.uniform(-900,260); f=(1-math.exp(-3.2*x))/3.2; l,w=R.uniform(50,190),R.uniform(7,20); ro=R.uniform(0,180)+sg*R.uniform(160,620)*x; c=(J8,RS,J2,J8,J0)[i%5]
        s+=g(f'translate({X+vx*f*1.6:.1f} {Y+vy*f*1.6+1250*x*x:.1f}) rotate({ro:.1f})',S([(-l/2,0,1),(-l*.1,-w),(l/2,-w*.2,1),(l*.12,w*.8)],c))
    return s
def eclats2(t): return copeaux5(t)+petales(t,CP1+.05,540,740,16,1.15,9)+maillons(t,470,640)
_porte3=porte3
def porte5(t):
    if t<CP1: return _porte3(t)
    TREEL[0]=t; x=t-CP1; op=min(1,x/.10); ec=max(0,x-.09); tomb=min(1.4,ec/.62); av=chute(0,1,tomb) if tomb<1 else tomb*tomb; sec=(38*math.exp(-6.5*x)*math.sin(66*x+1.2),46*math.exp(-6*x)*math.cos(57*x)); zo=1+.16*math.exp(-6*x)
    ch=chambre3(t); W=lambda q: g(f'translate({540+sec[0]:.1f} {680+sec[1]:.1f}) scale({zo:.4f}) translate(-540 -680)',q); s,cl,de=(avance4(t,q) for q in ch); ec_=eclats2(t)
    if tomb<1.35:
        f=_porte3(CP1-.001); n=max(2,int(len(FENTE5)*op)); w=14*op+26*min(1,ec/.1); L=FENTE5.copy(); g0=np.array([[-3000,-300]]); hG=np.r_[[(-900,-300)],FENTE5,[(-900,1700)]]; hD=np.r_[[(2000,-300)],FENTE5,[(2000,1700)]]; TG=lambda q: g(f'translate({-1150*av-10*op:.1f} {260*av:.1f}) rotate({-13*av:.2f} 300 1500)',q); TD=lambda q: g(f'translate({1250*av+10*op:.1f} {200*av:.1f}) rotate({15*av:.2f} 800 1500)',q); s0,c0,d0=s,cl,de
        if op<1:                                                 # la fente descend avec le fer
            bas=mix(-60,1420,op); fe=np.r_[FENTE5-np.array([13,0]),(FENTE5+np.array([13,0]))[::-1]]; T=chemin_(fe); s,cl,de=f[0]+clip(rect(-100,-200,1200,bas),p(T,J0)),f[1]+clip(rect(-100,-200,1200,bas),p(T,BL)),f[2]
        else:
            tg=chemin_(hG); td=chemin_(hD); ar=lambda sg: tr('M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in FENTE5+np.array([5*sg,0])),J2,13)+tr('M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in FENTE5+np.array([-2*sg,0])),J0,5)
            s=s0+TG(p(chemin_(hG+np.array([26,18])),J8,op=.45)+clip(tg,f[0])+ar(-1))+TD(p(chemin_(hD+np.array([-26,18])),J8,op=.45)+clip(td,f[0])+ar(1)); m=lambda i: TG(clip(tg,f[i]))+TD(clip(td,f[i])); li=lambda sg: tr('M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in FENTE5),BL,14); cl=c0+m(1)+TG(li(0))+TD(li(0)); de=d0+m(2)
    return [W(s)+W(ombre_hache(t))+ec_,TOUTC(NN)+W(cl)+re.sub('#[0-9a-fA-F]{6}',BL,ec_),TOUTC(NN)+W(de)+re.sub('#[0-9a-fA-F]{6}',BL,ec_)]
porte3=porte5; TROOM=CP1+1.05
# ---- 19 → 20 : le soleil garde son contour ; l'arche n'en a pas
_src=__import__('inspect').getsource
def _refait(nom,f,L,ns):
    q=open(Path(__file__).with_name(f)).read(); i=q.index(f'def {nom}('); j=re.search(r'\n(?=\S)',q[i:]); q=q[i:i+j.start()+1] if j else q[i:]
    for a,b in L: assert q.count(a)==1,(nom,q.count(a),a[:70]); q=q.replace(a,b)
    exec(q,ns)
_refait('quai_cour','acte3_retouches.py',[("s+=clip(rect(-900,-900,2000,mix(py+.34*rs,py+1.05*rs,k(.02,.20))),el(px,py,rs,rs,J0))+clip(rect(-900,yr,2000,3000),el(px,py,rs,rs,RD))+tr(","s+=clip(rect(-900,-900,2000,mix(py+.34*rs,py+1.12*rs,k(.02,.20))),el(px,py,rs,rs,J0)+clip(rect(-900,yr,2000,3000),el(px,py,rs,rs,RD))+cont5(px,py,rs,rol,e))+('' if True else tr("),("{-2*rs:.1f} 0',J8,4)*(e>.20)","{-2*rs:.1f} 0',J8,4))")],globals())
def cont5(px,py,rs,rol,e):
    r=math.radians(rol); a,b=mix(11/190,4/150,e)*rs,mix(-7/190,-6/150,e)*rs; return tr(chemin_(rond((px+a*math.cos(r)-b*math.sin(r),py+a*math.sin(r)+b*math.cos(r)),rs)),J8,mix(5.1,4,e))
# ---- 21 → 22 : la lumière gagne d'abord le mur sur les côtés, puis monte au-dessus de sa tête
def region22(t):
    a=1-(1-min(1,max(0,(t-TD0)/.40)))**1.6; b=chute(TD0+.12,TD1+.02,t); return np.array([(mix(680,-80,a),mix(626,560,a)-1000*b),(mix(972,1160,a),mix(626,300,a)-900*b),(mix(972,1160,a),mix(1130,1440,a)),(mix(680,-80,a),mix(1130,1440,a))])
# ---- 23 → 24 : on suit la fumée le long du mur, jusqu'à la pièce d'à côté ; elle s'arrête derrière la vitre : c'est la lune
PA0,PA1=53.70,55.55; DPA=1240.
def plan2223(t):
    q=scene22(t)
    if t<TD1+.02: T=chemin_(region22(t)); return [TOUTC(J8)+clip(T,q[0]),TOUTC(NN)+clip(T,q[1]),TOUTC(NN)+clip(T,q[2])]
    if t<52.30: return q
    d=DPA*TH.avance(PA0,PA1,t,.45,.45); P,L=juge_p(t); pts_,w,C,Rl=fumee_t(t,L[6][0]+3-d,L[6][1]-8); pl=sm(54.05,54.60,t); G=ruban4(pts_,w); G=G.union(PG(rond(C,Rl*pl,n=120))) if pl>.02 else G; G=G.buffer(4).buffer(-4)
    if t>54.25: G=G.intersection(PG(rond(C,Rl*(1+.55*(1-sm(54.25,55.0,t))),n=160)))
    if d>0:
        LUNE[0]=0; B=plan24(t); LUNE[0]=1; M_=lambda x: T_(-d,0,x); q=[M_(q[0])+M_(bloc(1050,-60,260,1500,J8,a=0)+bloc(1050,-60,9,1500,J3,a=0))+T_(DPA-d,0,clip(rect(-70,-60,1200,1500),B[0])),TOUTC(NN)+M_(clip(rect(-60,-60,1050,1500),q[1]))+T_(DPA-d,0,clip(rect(-70,-60,1200,1500),B[1])),TOUTC(NN)+M_(clip(rect(-60,-60,1062,1500),PLEIN))+T_(DPA-d,0,clip(rect(-70,-60,1200,1500),B[2]))]
    f='<path fill-rule="evenodd" d="%s" fill="%s"/>'; q[0]+=f%(_ch(G),J0); q[1]+=f%(_ch(G),BL); q[2]+=f%(_ch(G),BL)
    b=sm(55.15,55.60,t)
    if b>0: k,ly=cam24(t); cx,cy=OX+(LUX-OX)*k,OY+(ly-OY)*k; r_=LR*k; X_=OX+(FX+FW/2-OX)*k; Y_=OY+(FY+FH*.27+6.5-OY)*k; q[0]+=clip(chemin_(rond((cx,cy),r_+3)),bloc(X_-9*k*b,-900,18*k*b,3500,J8,a=0)+bloc(-900,Y_-6.5*k*b,3500,13*k*b,J8,a=0)+tr(chemin_(rond((cx+9*k,cy-6*k),r_)),J8,4*k*b))
    return q
def suite3(t):
    if t<TX1: return plan21(t)
    if t<55.62: return plan2223(t)
    if t<TG0: return plan24(t)
    if t<TG2: return plan2425(t)
    return plan25(t)
# ---- 26 : la glace éclate ; les morceaux tombent derrière la table ; un seul vient vers nous, on le suit jusqu'au plancher
IP=np.array([590.,430.]); TC26,TL26=63.74,64.02; TS0,TS1=64.18,65.36; HD=1700.
@functools.lru_cache(None)
def morceaux26():
    R=random.Random(62); ov=PG(rond(MIC,MRX,MRY)); n=13; A=[2*math.pi*(i+R.uniform(-.30,.30))/n for i in range(n)]; rg=[0,62,150,270,430,900]; N=[[None]*n for _ in rg]
    for j,r in enumerate(rg):
        for i in range(n): a=A[i]+(R.uniform(-.09,.09) if 0<j<5 else 0); q=r*(R.uniform(.80,1.22) if 0<j<5 else 1); N[j][i]=(IP[0]+q*math.cos(a),IP[1]+q*math.sin(a))
    coeur=PG(coeur26()); o=[]
    for j in range(len(rg)-1):
        for i in range(n):
            k=(i+1)%n; G=PG([N[j][i],N[j+1][i],N[j+1][k],N[j][k]] if j else [N[0][i],N[1][i],N[1][k]]).buffer(0).intersection(ov).difference(coeur)
            for H in getattr(G,'geoms',[G]):
                if H.area>260: o.append((np.array(H.exterior.coords),np.array(H.centroid.coords[0]),math.hypot(H.centroid.x-IP[0],H.centroid.y-IP[1])))
    return o
def coeur26(): return np.array([(330,560),(420,432),(560,404),(700,470),(765,610),(690,720),(520,748),(372,690)],float)
def plan26(t):
    K0=1+.05*TH.avance(TG2,64.8,t,.3,.1); cam=HD*TH.avance(TS0,TS1,t,.50,.42); Q=lambda q: T_(0,-cam,pose(540,620,K0,540,620,q)); P=rond(MIC,MRX,MRY); L_=chemin_(P); cad=(lambda G: p(G(62),J8)+p(G(54),J3)+tr(G(44),J1,5)+p(G(20),J5)+p(G(9),J8))(lambda n: chemin_(np.array(MIC)+(P-np.array(MIC))*(1+np.array([n/MRX,n/MRY]))))
    cont=verre26(min(t,64.6))+g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',reflet(63.)); dos=clip(L_,TOUTC(J6)+''.join(bloc(x,0,5,1000,J8,a=0) for x in range(240,900,84))); s=mur25_haut()+cad+dos; pre=''; ml=p(L_,NN); rf=1500*max(0,t-TC26)/.24*.3
    for i,(C,c,r) in enumerate(morceaux26()):
        R=random.Random(i+3); a=t-(TL26+.00032*r+R.uniform(0,.13)); d_=chemin_(C)
        if a<=0: j=1.6*sm(TC26,TC26+.2,t)*min(1,max(0,(rf-r)/60)); v=(c-IP)/max(1,r); G_=lambda q: g(f'translate({v[0]*j:.2f} {v[1]*j:.2f})',q); pre+=G_(clip(d_,cont))+(G_(tr(d_,J8,3.2)+g('translate(1.6 2.2)',tr(d_,J0,1.3))) if rf>r else ''); ml+=G_(p(d_,BL)); continue
        v=(c-IP)/max(30,r); X=c[0]+v[0]*170*a+R.uniform(-60,60)*a; Y=c[1]+v[1]*110*a-60*a+1500*a*a; ro=R.uniform(-260,260)*a; fl=max(.12,abs(math.cos(R.uniform(2.5,6)*a))); k=1+.35*min(1,a*2)
        if Y>1300: continue
        G_=lambda q: g(f'translate({X:.1f} {Y:.1f}) rotate({ro:.1f}) scale({k*fl:.3f} {k:.3f}) translate({-c[0]:.1f} {-c[1]:.1f})',q); pre+=g('translate(12 16)',G_(p(d_,J8,op=.45)))+G_(clip(d_,cont+(TOUTC(J3).replace('/>',' />') if i%4==0 else ''))+tr(d_,J8,3.4)+g('translate(1.5 2)',tr(d_,J0,1.6))); ml+=G_(p(d_,BL))
    s+=pre+table25_()+el(560,1150,300,26,J8,op=.7)+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)); s=Q(s)
    # sous la table, le plancher rouge et les morceaux déjà tombés
    yb=(1470-620)*K0+620; f=plan2627(65.40,1)[0]; s+=T_(0,HD-cam,clip(rect(-300,yb-HD,1400,1700),f))+T_(0,yb-cam,bloc(-300,-60,1700,120,J8,a=0)+bloc(-300,-62,1700,8,J2,a=0)+p(poly([(-300,60),(1400,60),(1400,150),(-300,210)]),J8,op=.55))
    v=TH.avance(TS0-.02,TS1,t,.40,.45); push=1+.05*TH.avance(65.0,68.0,t,.3,.1); A=(polaire(coeur26(),(560.,585.))-np.array([540,620]))*K0+np.array([540,620]); B=(polaire(PG27,C27)-np.array([540,640]))*push+np.array([540,640]); D_=lerp(A,B,v); an=math.radians(16*math.sin(math.pi*v)); c=D_.mean(0); D_=(D_-c)@np.array([[math.cos(an),math.sin(an)],[-math.sin(an),math.cos(an)]])*(1+.10*math.sin(math.pi*v))+c+np.array([0,70*math.sin(math.pi*v)]); dm=chemin_(D_)
    ch=lerp((CH_N7*7.6+np.array([540,662+3*math.sin(1.1*t)])-np.array([540,620]))*K0+np.array([540,620]),(CH_B*7.6+np.array([534,1566+4*math.sin(1.6*t)])-np.array([540,640]))*push+np.array([540,640]),sm(64.45,65.30,t))+np.array([0,70*math.sin(math.pi*v)]); rs=250*sm(64.8,65.36,t); cc=((548-540)*push+540,(560-640)*push+640)
    ce=verre26(t,1-v)+(el(*cc,rs,rs,J0) if rs>1 else '')+p(chemin_(ch),J8)
    if v<.5: co=np.array([7.2,-12.7])*7.6+np.array([540,662]); ce+=''.join(el(co[0],(co[1]-620)*K0+620+70*math.sin(math.pi*v),r*7.6*(1-v/.5),r*7.6*(1-v/.5),c_) for r,c_ in ((3.5,J0),(2.7,RD),(1.2,J8)))
    fr=sm(TC26+.04,TC26+.2,t); s+=(p(chemin_(D_+np.array([34,46])*math.sin(math.pi*min(1,v*.8+.02))+np.array([20,26])*v),J8,op=.5) if v>.01 else '')+(p(chemin_(D_+np.array([9,13])*v),J3) if v>.01 else '')+clip(dm,ce)+(tr(dm,J0 if v>.02 else J8,mix(3,5,v)*fr) if fr>.02 else '')
    lu=Z((330,-20),(900,-20),(980,640),(760,1400),(200,1400),(120,700)); mu=Z((-900,1086),(-900,1082),(-60,760),(1140,300),(1980,-22),(1980,1086))+Z((-900,1084),(1980,1084),(1980,2600),(330,1400),(-60,1230),(-900,1090)); return [s,TOUTC(NN)+Q(mu+ml)+T_(0,HD-cam,clip(rect(-300,yb-HD+60,1400,1700),TOUTC(NN)+lu+''))+p(dm,BL),PLEIN]
@functools.lru_cache(None)
def mur25_haut(): return murT(-540,-540,1620,1130,J1,J2,96,1.7)
@functools.lru_cache(None)
def table25_(): return bloc(-540,1086,2160,420,RS,a=0)+bloc(-540,1086,2160,10,J2,a=0)+''.join(trait(x,1130+i*44,x+280,1133+i*44,3,J7,random.Random(i)) for i,x in enumerate((60,520,200,700,330)))
# ---- s'agenouiller : la même silhouette que lui, articulée (hanche, genoux, dos, nuque, manches)
_H90=np.array(corps_c(90)); _HP=PG(_H90).buffer(0); _BUSTE=_HP.intersection(PG([(-60,-108.5),(60,-108.5),(60,-50),(-60,-50)])); _TETE=_HP.intersection(PG([(-60,-170),(60,-170),(60,-107),(-60,-107)]))
from shapely import affinity as AF
#        temps  hanche       dos  tête  genou avant   cheville avant  genou arrière  cheville arrière  main
POS5=[(0.00,(0,-56),   0,  4, (2,-30),  (0,-5),   (0,-30),  (0,-5),   (9,-60)),
      (0.30,(-5,-50),  12, 10, (11,-30), (4,-5),   (3,-26),  (-9,-6),  (16,-52)),
      (0.62,(-7,-40),  14, 12, (19,-31), (15,-5),  (-1,-7),  (-25,-6), (22,-40)),
      (0.95,(-4,-35),  8,  16, (6,-8),   (-17,-6), (1,-7),   (-26,-6), (14,-36)),
      (1.30,(-10,-33), 44, 22, (4,-7),   (-22,-6), (2,-7),   (-27,-6), (36,-8)),
      (1.70,(-19,-29), 80, 30, (4,-7),   (-23,-6), (2,-7),   (-28,-6), (45,-5)),
      (2.05,(-21,-28), 90, 34, (4,-7),   (-23,-6), (2,-7),   (-28,-6), (47,-5))]
_pl=np.array([[q[0]]+[v for z in q[1:] for v in (z if isinstance(z,tuple) else (z,))] for q in POS5],float); _PI=[_P(_pl[:,0],_pl[:,i]) for i in range(1,_pl.shape[1])]; F5=2.05
def hull(*L): return unary_union([Point5(x,y).buffer(r) for x,y,r in L]).convex_hull
from shapely.geometry import Point as Point5
def genou5(u,so=0.):
    """Son contour à l'instant u, sol à 0, 138 de haut, tourné vers la droite. À 0, c'est exactement homme(90)."""
    if u<=0: return _H90
    hx,hy,do,te,ax,ay,bx,by,cx,cy,dx,dy,mx,my=[float(f(min(u,F5))) for f in _PI]; H=(hx,hy); R_=lambda G,a,o: AF.rotate(G,a,origin=o); T=AF.translate
    B=R_(T(_BUSTE,hx,hy+56),do,H); r=math.radians(do); up=lambda f,h: (hx+f*math.cos(r)+h*math.sin(r),hy+f*math.sin(r)-h*math.cos(r)); nu=up(.5,52); Te=R_(R_(T(_TETE,hx,hy+56-so),do,H),te-4,nu); ha=up(0,3)
    L=[B,Te,hull((*nu,4.6),(*up(0,46),7)),hull((*H,8.5),(ax,ay,6.2)),hull((ax,ay,5.2),(bx,by,3.6)),hull((*H,8.5),(cx,cy,6.2)),hull((cx,cy,5.2),(dx,dy,3.6)),hull((bx,by+1.6,2.6),(bx+8.6*(1 if by>-5.6 and bx>-12 else -.6),-2,2)),hull((dx,dy+1.6,2.6),(dx+8.6*(1 if dx>-7 else -.6),-2,2))]
    q=min(1,u/.62); hem=lambda P,h: (P[0],P[1]); fa=(mix(hx+13,ax+4,q),mix(-33,ay+5,q)); ar=(mix(hx-13,mix(cx,dx,.45),q),mix(-33,mix(cy,dy,.45)+1,q)); L.append(unary_union([Point5(*up(9.5,6)).buffer(2),Point5(*up(-9,8)).buffer(2.5),Point5(*fa).buffer(2),Point5(*ar).buffer(2)]).convex_hull)
    if u>.95:                                                    # le dos s'arrondit, le manteau retombe sur les jambes
        z=sm(.95,1.5,u); m1,m2=np.array(up(-5*z,17)),np.array(up(-7*z,33)); L+=[hull((hx,hy,10.5),(*m1,11)),hull((*m1,11),(*m2,10.5)),hull((*m2,10.5),(*up(-1,46),8)),hull((hx-1,hy+1,9+1.5*z),(mix(hx,dx+3,z),mix(hy,-6,z),5.5),(mix(hx,ax+1,z),mix(hy,-7,z),6.5))]
    if u>.25: e=sm(.25,.8,u); ep=up(3,40); co=((ep[0]+mx)/2-3,(ep[1]+my)/2+5); L+=[hull((*ep,5.2),(*lerp(np.array(ep),np.array(co),e),4.6)),hull((*lerp(np.array(ep),np.array(co),e),4.6),(*lerp(np.array(ep),np.array([mx,my]),e),3.4))]
    L.pop(1); G=unary_union([x.buffer(.01) for x in L]).buffer(4.5).buffer(-7.0).buffer(2.5).union(Te.buffer(.01)).buffer(.5).buffer(-.5).intersection(PG([(-90,-200),(120,-200),(120,0),(-90,0)])); G=max(getattr(G,'geoms',[G]),key=lambda z:z.area); P=np.array(G.exterior.coords)
    if u<.16: a=pts(_H90,500); b=_aligne(a,pts(P,500)); return lerp(a,b,sm(0,.16,u))
    return P
# ---- 28 → 29 : il marche, s'arrête, se tourne ; la même silhouette grandit avec la place
X29,Y29,K29=500.,1150.,2.75; TK0,TK1=71.15,73.25
def geste29(u,so=0): return genou5(u*F5/GFIN,so/3.)*K29+np.array([X29,Y29])
def lui28(t):
    e=TH.avance(68.15,69.45,t,.2,.45); y,k=mix(1540,1236,e),mix(2.2,1.12,e); v=TH.avance(70.00,71.05,t,.45,.45); return mix(540,X29,v),mix(y,Y29,v),exi(k,K29,v),90*sm(69.50,70.0,t),(1-sm(69.2,69.5,t))*sm(68.05,68.3,t),(.29+1.0*(t-68.15))%1
_refait('plan28','acte4_fin.py',[("else: s+=p(chemin_(geste29(0)),J8)","else: s+=au(X29,Y29,K29,homme(90,5))"),("if u<1: ch=","if u<1: ch="),("S([(260,1170),(570,1154),(760,1166),(800,1186),(560,1206),(270,1194)],J8)","OM29"),("plan2627(min(t,67.95))","plan2627(min(t,67.95))")],globals())
OM29=S([(X29-150,Y29+3),(X29+40,Y29-8),(X29+190,Y29+1),(X29+215,Y29+14),(X29+30,Y29+26),(X29-140,Y29+18)],J8)
# ---- 29 → 30 : la place descend d'abord ; le soleil reste derrière elle, et ne devient la feuille qu'une fois seul
TP0_,TP1_=74.02,74.62; TD29=73.60
_refait('plan2930','acte4_fin.py',[("fa=lambda i: 1500*chute(TP0_+.02*i,TP0_+.62+.02*i,t)","fa=lambda i: 1500*chute(TD29+.03*max(0,i-3),TD29+.62+.03*max(0,i-3),t)"),("S([(260,1170),(570,1154),(760,1166),(800,1186),(560,1206),(270,1194)],J8,.75)","g('scale(1)',OM29,.75)"),
  ("    s+=(feu+vi+so_+lui) if v<=0 else (vi+so_+feu+lui)\n","    s+=feu+vi+so_+lui\n"),("T_(0,1750*chute(TP0_+.10,TP1_+.08,t)","T_(0,1750*chute(TP0_+.08,TP1_+.06,t)"),("s+=Q(T_(0,fa(4),ci)) ;","s+=Q(T_(0,fa(5),ci)) ;"),
  ("    if v<=0: return [s,TOUTC(NN)+Q(cl0),TOUTC(NN)+Q(de0)]\n","    if v<=0: w_=sm(TD29,TP0_,t); return [s,TOUTC(NN)+Q(cl0),TOUTC(NN)+Q(de0+(O(*c,mix(520,1500,w_)) if w_>0 else ''))]\n"),("TOUTC(NN)+O(580,600,mix(500,900,v))+(Q(de0) if v<.6 else '')","TOUTC(NN)+O(580,600,mix(1500,900,v))+(Q(de0) if v<.6 else '')"),("    if t>74.1: s+=page30(t)","    if t>74.2: s+=page30(t)")],globals())
# ---- 31 : ils marchent lentement ; elle marche aussi
def sonia_marche(cy,m=1.):
    b=math.sin(2*math.pi*cy); pi=PG([(-60,-13),(60,-13),(60,6),(-60,6)]); G=unary_union(_polys(homme(-90,5,cycle=cy,m=.75))).intersection(pi); return p(''.join(chemin_(np.array(q.exterior.coords)) for q in getattr(G,'geoms',[G]) if not q.is_empty),J8)+g(f'translate(0 {-5.5-1.4*abs(b):.2f}) rotate({.9*b:.2f} 0 -60)',g(f'skewX({1.8*b:.2f})',sonia_(-90)))
def eux31(t):
    s=''; a=3.55+.155*(t-75.9); lon=lambda u: .45*1.25*82*(.20+.48*((float(TRY(u))-430)/520))/.45
    for i in range(int((a+.30)*26)): u=i/26; x,y=float(TRX(u)),float(TRY(u)); z=.35+1.35*((y-430)/500); s+=el(x+(3.6*z if i%2 else -3.6*z),y+(1.6*z if i%2 else -1.6*z),3.4*z,1.7*z,J5)
    for d,f in ((.42,0),(0,1)):
        x,y=float(TRX(a+d)),float(TRY(a+d)); z=(.20+.48*((y-430)/520))*1.25; cy=(.62*(t-75.9)+.37*f)%1; q=homme(-90,5,cycle=cy,m=.8) if not f else sonia_marche(cy); s+=D([(x-9*z,y-2),(x+9*z,y-2),(x+90*z,y+120*z),(x+58*z,y+122*z)],J5,.55)+au(x,y,z,q)
    return s
# ---- 32 : la berge est plate là où ils sont ; eux, tout petits
RY=lambda x: float(np.interp(x,[-460,-60,60,470,560,700,880,980],[1030,1004,1000,1000,1022,1130,1290,1420]))
def colline32(t):
    R=random.Random(9); s=S([(-460,1030,1),(-60,1004),(60,1000,1),(470,1000,1),(570,1030),(700,1128),(880,1290),(980,1420,1),(980,1900,1),(-460,1900,1)],J8)
    for i in range(120): x=R.choice((R.uniform(-30,110),R.uniform(470,930))); h=R.uniform(26,110); d=R.uniform(-26,30)+(5+h*.06)*math.sin(1.5*t+i*.6); y=RY(x)+12; s+=p(f'M{x-3:.0f} {y:.0f}Q{x+d*.2:.0f} {y-h*.6:.0f} {x+d:.1f} {y-h:.0f}Q{x+d*.2+5:.0f} {y-h*.55:.0f} {x+4:.0f} {y:.0f}Z',J8)
    return s
def eux32(t):
    k=1.42; u=min(1.78,max(0,(t-80.45)/2.05)*1.78); so=1.4*abs(math.sin(2.6*t))*sm(82.2,82.5,t); P=genou5(u,so)*np.array([-k,k])+np.array([352,1001]); return p(chemin_(P),J8)+g(f'translate(252 1001) rotate({4*sm(81.8,82.7,t):.2f})',g(f'scale({k})',sonia_(90)))
# ---- 33 : la palissade du bagne se dresse ; il est devant, seul ; son ombre porte encore le chapeau, puis le chapeau s'envole : c'était un oiseau
T33=82.92; PH=205.; SOL33=905.; T_ENV=86.30
@functools.lru_cache(None)
def pieux33():
    R=random.Random(33); o=[]; x=-40
    while x<1130:
        w=R.uniform(58,76); y=PH+R.uniform(-16,20); c=R.choice((J2,J3,J3,J3,J4)); q=D([(x+2,SOL33+30),(x+2,y+30),(x+w/2,y-26),(x+w-2,y+30),(x+w-2,SOL33+30)],c)+D([(x+w-13,SOL33+30),(x+w-13,y+18),(x+w/2,y-26),(x+w-2,y+30),(x+w-2,SOL33+30)],J5,.55)+''.join(trait(x+R.uniform(8,w-22),y+R.uniform(40,500),x+R.uniform(8,w-22),y+R.uniform(520,660),2.6,J5,R) for _ in range(3))+(el(x+w*.4,y+R.uniform(120,520),6,10,J5) if R.random()<.6 else '')+tr(f'M{x+1:.0f} {SOL33+30:.0f}V{y+30:.0f}',J8,5); o.append((x,q)); x+=w
    return o
def mirador33(): x=176; y=PH+10; return ''.join(tr(f'M{x+a} {y+60}L{x+b} {y-120}',J8,9) for a,b in ((-46,-34),(46,34)))+tr(f'M{x-42} {y+10}L{x+38} {y-90}M{x+42} {y+10}L{x-38} {y-90}',J8,5)+bloc(x-50,y-190,100,76,J8,a=0)+D([(x-68,y-186),(x,y-236),(x+68,y-186)],J8)+bloc(x-15,y-172,30,30,RD,a=0)
OIS=[np.array([(0,-1.5),(-3,-4.5),(-9,-9.5),(-16,-10.5),(-23.6,-6.5),(-16.5,-6.4),(-9.5,-3.8),(-4,1.6),(0,4.2),(4,1.6),(9.5,-3.8),(16.5,-6.4),(23.6,-6.5),(16,-10.5),(9,-9.5),(3,-4.5)],float),np.array([(0,-1.5),(-3,-2.5),(-9,-.5),(-16,3.5),(-21.6,10.5),(-14.5,7.0),(-8.5,4.2),(-4,3.4),(0,5.2),(4,3.4),(8.5,4.2),(14.5,7.0),(21.6,10.5),(16,3.5),(9,-.5),(3,-2.5)],float)]
_oa=pts(lisse_f(OIS[0],200),300); _ob=pts(lisse_f(OIS[1],200),300); _ha=_aligne(_oa,pts(_ctr_nap(),300))
def plan33(t):
    B=plan32(min(t,84.9)); w=TH.avance(83.0,88.2,t,.15,.05); pu=1+.045*w; Q=lambda q: pose(540,800,pu,540,800,q); s=B[0]; m=''
    s0=T_(0,460*(1-hy4(83.15,84.0,t)),mirador33()); s1=''
    for i,(x,q) in enumerate(pieux33()): a=hy4(T33+.030*((i*5)%len(pieux33())),T33+.62+.030*((i*5)%len(pieux33())),t,2.6); s1+=T_(0,1100*(1-a),q) if a>0 else ''
    tv=hy4(83.35,84.15,t); s1+=T_(0,900*(1-tv),bloc(-60,PH+120,1200,26,J5,a=0)+bloc(-60,PH+146,1200,6,J8,a=0)+bloc(-60,PH+520,1200,26,J5,a=0)+bloc(-60,PH+546,1200,6,J8,a=0))
    ne=hy4(83.0,83.95,t,2.4); hs=700*(1-ne); nei=S([(-60,SOL33+6,1),(240,SOL33-12),(560,SOL33+8),(860,SOL33-10),(1140,SOL33+4,1),(1140,1700,1),(-60,1700,1)],J0)+S([(-60,1080,1),(300,1052),(700,1096),(1140,1060,1),(1140,1084,1),(700,1122),(300,1078),(-60,1100,1)],J1,.8)+S([(-60,1270,1),(400,1230),(1140,1290,1),(1140,1316,1),(400,1258),(-60,1290,1)],J1,.8)
    # lui, de dos, et son ombre : elle part de ses pieds, monte la neige, puis se dresse sur les pieux
    li=hy4(83.55,84.35,t); xL,yL,kL=540.,1236.,2.05; k=4.75; xO=540+4*math.sin(.9*t); yO=SOL33+44; al=sm(84.05,84.85,t); om=''
    if al>0:
        P=(np.array(corps_c(180))*np.array([k,k])+np.array([xO,yO])); yt=yO-138*k; a1=sm(84.02,84.22,t); bas=mix(yL,yO-6,a1); gk=max(.02,hy4(84.16,84.95,t,2.6)); dr=lambda q: g(f'translate(0 {yO*(1-gk):.2f}) scale(1 {gk:.4f})',clip(rect(-60,-400,1140,yO),q))
        corps=dr(p(chemin_(P),J8))*(gk>.02)+clip(rect(-60,bas,1140,1500),D([(xL-15*kL/2.05*1.1,yL-4),(xL+15*kL/2.05*1.1,yL-4),(xO+9*k,yO-2),(xO-9*k,yO-2)],J8)); om=g('scale(1)',corps,.80)
    ch=t-T_ENV; hyp=yO-127.2*k; cha=''
    if al>0:
        env=max(0,ch); f=sm(0,.42,env); bt=.5-.5*math.cos(2*math.pi*2.7*max(0,env-.12)); C=lerp(_ha*1.0,lerp(_oa,_ob,bt),f); v_=TH.avance(0,1.65,env,.45,.35); ex,ey=xO+300*v_+30*math.sin(2.2*v_),mix(hyp,118,v_)-46*math.sin(math.pi*v_)-9*bt*f; kk=k*mix(1,.86,v_); an=mix(0,-14,min(1,env*2)); q=p(chemin_(C),J8); cha=g(f'translate({ex:.1f} {ey:.1f}) rotate({an:.1f}) scale({kk:.3f})',q); cha=(g('scale(1)',dr(cha),.80) if gk>.02 else '') if env<=0 else g('scale(1)',cha,mix(.80,1,min(1,env/.35)))
    lui=T_(0,500*(1-li),D([(xL-46,yL-2),(xL+46,yL-2),(xL+30,yL+10),(xL-30,yL+10)],J5,.5)+au(xL,yL,kL,homme(0,5,tete=6+9*sm(87.0,87.7,t)))) if li>0 else ''
    fl=neige31(t); R=T_(0,hs,nei); s+=s0+s1+R+om+cha+lui+(g('scale(1)',fl,sm(83.3,84.0,t)) if t>83.3 else '')
    a=sm(83.4,84.5,t); ob=p(chemin_(np.array([(-900,2000),(-900,mix(2000,640,a)),(140,mix(2000,1010,a)),(300,2000)])),NN)+p(chemin_(np.array([(2000,2000),(2000,mix(2000,560,a)),(930,mix(2000,1010,a)),(780,2000)])),NN); return [Q(s),TOUTC(NN)+Q(PLEIN+ob),PLEIN]
def fin4(t):
    if t<65.36: return plan26(t)
    if t<67.42: return plan2627(t)
    if t<71.05: return plan28(t)
    if t<TZ0: return plan2930(t)
    if t<TD32: return plan31(t)
    if t<T33: return plan32(t)
    return plan33(t)
