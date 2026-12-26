# ================================================================ 26 à 33 (lu par acte3_anim.py)
from geste import geste as geste_c, FIN as GFIN
T26,T27,T28,T29,T30,T31,T32,T33,TFIN=63.70,65.16,67.68,70.16,73.92,75.50,78.64,82.96,87.95
S28=((540.,470.),430.); S29=((540.,620.),340.)
hy4=lambda a,b,t,p_=2.2: 1-(1-min(1,max(0,(t-a)/(b-a))))**p_
def corps_c(yaw,**k): G=unary_union(_polys(homme(yaw,3,**k))); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area); return np.array(G.exterior.coords)
# ---- 26 : la glace se brise ; 27 : dans l'éclat, ce n'est plus Napoléon, c'est lui
IMPG=(560.,470.)
@functools.lru_cache(None)
def eclats26():
    """La glace en morceaux : (contour, centre, morceau central ?)."""
    R=random.Random(26); ov=PG(rond(MIC,MRX,MRY)); n=9; A=[2*math.pi*(i+R.uniform(-.28,.28))/n for i in range(n)]; r1=[R.uniform(130,190) for _ in A]; P=lambda a,r: (IMPG[0]+r*math.cos(a),IMPG[1]+r*math.sin(a)); c=[P(a,r) for a,r in zip(A,r1)]; o=[(PG(c),True)]
    for i in range(n): j=(i+1)%n; b=A[j]+(2*math.pi if j==0 else 0); o.append((PG([c[i],P(A[i],900),P((A[i]+b)/2,1000),P(b,900),c[j]]).intersection(ov),False))
    return [(np.array(G.exterior.coords),np.array(G.centroid.coords[0]),m) for G,m in o]
PG27=np.array([(300,300),(610,210),(840,420),(800,780),(560,960),(330,860),(220,560)],float); C27=(540.,600.)
@functools.lru_cache(None)
def sol27():
    R=random.Random(27); fl=''
    for i in range(-3,13):
        x=-100+i*200-300; y=-700+R.uniform(-300,0)
        while y<2100:
            h=R.uniform(620,1100); t=RD if i in (4,5,6) else RS if i in (3,7) else '#6d1420'; fl+=bloc(x+3,y,194,h-4,t,a=0)+''.join((lambda q,w: trait(x+q,y+w,x+q+R.uniform(-4,4),y+w+R.uniform(60,190),3.4,RS if t==RD else J8,R))(R.uniform(12,184),R.uniform(10,h-190)) for _ in range(12))+''.join(el(x+a,b,5,5,J8) for a in (20,176) for b in (y+18,y+h-22)); y+=h
    return g('translate(540 640) rotate(-17)',g('translate(-540 0)',bloc(-1200,-1200,3400,3600,J8,a=0)+fl))
AUTRES27=((170,300,20,.62),(930,300,-30,.66),(960,820,12,.72),(180,1120,-16,.76),(660,1150,30,.5),(420,110,50,.4),(900,1130,70,.46),(90,700,-40,.42),(1010,560,24,.4))
F27=[(-40,980),(120,900),(250,850),(330,770),(430,776),(500,716),(590,730),(660,660),(760,650),(850,560),(960,540),(1120,440)]; W27=[10,24,30,24,17,13,13,13,18,30,24,10]
CH_N7=pts(np.array(_ctr_nap()*1.22+np.array([0,1.0])),700); CH_B=_aligne(CH_N7,pts(corps_c(90,tete=8,torse=40),700))
def verre26(t,q=1.): x=-420+110*(t-58.4); return TOUTC(J1)+(D([(x,1000),(x+230,1000),(x+760,-40),(x+530,-40)],J0)+D([(x+290,1000),(x+340,1000),(x+870,-40),(x+820,-40)],J0) if q>0 else '')
TC26=63.74; TB26=64.10
def plan2627(t,sol=0):
    K0=1+.05*TH.avance(TG2,64.8,t,.3,.1); w=TH.avance(TB26,65.35,t,.55,.35); Ko=math.exp(math.log(4.2)*w); Q=lambda q: pose(540,mix(500,600,w),Ko,*MIC,pose(540,620,K0,540,620,q)); push=1+.05*TH.avance(65.0,68.0,t,.3,.1); Sl=lambda q: pose(540,640,push,540,640,q); P=rond(MIC,MRX,MRY); L_=chemin_(P)
    s=cl=''; out=mur25()+(lambda G: p(G(62),J8)+p(G(54),J3)+tr(G(44),J1,5)+p(G(20),J5)+p(G(9),J8))(lambda n: chemin_(np.array(MIC)+(P-np.array(MIC))*(1+np.array([n/MRX,n/MRY])))); hat=el(560,1150,300,26,J8,op=.7)+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)); R=random.Random(4)
    if w<1: s=Q(out); T=f'<g>{Q(p(L_,BL))}</g>'
    trou=chemin_((P-np.array(MIC))*Ko*K0+np.array([540,mix(500,600,w)])+np.array([0,(500-620)*(K0-1)*Ko])); s+=clip(trou,Sl(sol27())); cl=p(trou,BL); de=p(trou,BL); morc=''; mcl=''
    E_=eclats26(); W1=np.array([540,mix(500,600,w)])
    for i,(C,c,m) in enumerate(E_):
        if m: continue
        a=t-TB26-.030*((i*5)%9); u=1-(1-min(1,max(0,a/1.0)))**2.3; X,Y,ro,k=AUTRES27[(i-1)%len(AUTRES27)]; k0=K0; ec=.984 if t>TC26+.05 else 1; pos=lerp(np.array([540+(c[0]-540)*K0,620+(c[1]-620)*K0]),np.array([540+(X-540)*push,640+(Y-640)*push]),u); haut=-150*math.sin(math.pi*u); kk=mix(K0*ec,k*.62,u); ang=mix(0,ro+(-1)**i*180*(1 if i%3 else 0),u); G_=lambda q: g(f'translate({pos[0]:.1f} {pos[1]+haut:.1f}) rotate({ang:.1f}) scale({kk:.4f}) translate({-c[0]:.1f} {-c[1]:.1f})',q); d_=chemin_(C)
        cont=verre26(min(t,64.6))+g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',reflet(63.)); morc+=(g('translate(9 12)',G_(p(d_,J8,op=.6))) if u>.03 else '')+G_(clip(d_,cont))+(G_(tr(d_,J0,4)) if u>.02 else G_(tr(d_,J8,3*sm(TC26,TC26+.16,t)+.01)))
        cl+=G_(p(d_,BL))
    C,c,_=E_[0]; v=TH.avance(TB26+.04,65.22,t,.4,.45); A=polaire(C,IMPG); A=(A-np.array([540,620]))*K0+np.array([540,620]); B=(polaire(PG27,C27)-np.array([540,640]))*push+np.array([540,640]); D_=lerp(A,B,v); dm=chemin_(D_)
    ch=lerp((CH_N7*7.6+np.array([540,662+3*math.sin(1.1*t)])-np.array([540,620]))*K0+np.array([540,620]),(CH_B*7.6+np.array([534,1566+4*math.sin(1.6*t)])-np.array([540,640]))*push+np.array([540,640]),sm(64.35,65.20,t)); rs=250*sm(64.7,65.4,t); cc=((548-540)*push+540,(560-640)*push+640)
    ce=verre26(t,1-v)+(el(*cc,rs,rs,J0) if rs>1 else '')+(Sl(D([(180,200),(420,200),(300,900),(120,900)],J2,.7)) if v>.98 else '')+p(chemin_(ch),J8)
    if v<.35: co=np.array([7.2,-12.7])*7.6+np.array([540,662]); ce+=''.join(el(co[0],co[1],r*7.6*(1-v/.35),r*7.6*(1-v/.35),c_) for r,c_ in ((3.5,J0),(2.7,RD),(1.2,J8)))
    fz=np.array([(x,y) for x,y in F27],float); xf=mix(-60,1140,TH.avance(66.72,67.12,t,.5,.1)); cas=t>66.72
    if sol: return Sl(sol27())+morc,PLEIN,PLEIN
    s+=morc+(p(chemin_(D_+np.array([20,26])*v),J8,op=.55) if v>0 else '')+(p(chemin_(D_+np.array([9,13])*v),J3))+clip(dm,ce)+tr(dm,J0 if v>.03 else J8,mix(3,5,v) if t>TC26+.1 else .01); cl+=p(dm,BL)
    if cas:                                                      # « c'est moi que j'ai tué » : la fente traverse le bois et le verre
        f=D([(x-3,y-q) for (x,y),q in zip(F27,W27)]+[(x+3,y+q) for (x,y),q in list(zip(F27,W27))[::-1]],J8); br=''.join(D(q,J8) for q in ([(590,730),(640,800),(650,880),(660,880),(656,794),(612,722)],[(330,770),(300,690),(240,640),(244,632),(312,682),(346,768)])); se=(10*math.exp(-9*(t-66.8))*math.sin(60*(t-66.8)) if t>66.8 else 0); s+=clip(rect(-200,-200,xf,1600),Sl(g('translate(-4 -7)',f.replace(J8,J0))+f+br)); s=T_(se,se*.6,s)
    if w<1: tmp=Q(hat); s+=T_(0,900*chute(TB26+.1,64.9,t),tmp)
    if t<TB26+.1:                                                # les fêlures courent depuis le milieu
        xr=900*sm(TC26,TC26+.22,t); s+=clip(chemin_(rond((540+(IMPG[0]-540)*K0,620+(IMPG[1]-620)*K0),max(1,xr))),''.join(g(f'translate(540 620) scale({K0:.4f}) translate(-540 -620)',tr(chemin_(C),J8,7)+tr(chemin_(C+np.array([2.5,3])),J0,2)) for C,_,_ in E_))+(Q(hat) if False else '')
    lu=Z((330,-20),(900,-20),(980,640),(760,1400),(200,1400),(120,700)); cl2=(Q(Z((-900,1086),(-900,1082),(-60,760),(1140,300),(1980,-22),(1980,1086))+Z((-900,1084),(1980,1084),(1980,2600),(330,1400),(-60,1230),(-900,1090))) if w<1 else '')+(clip(trou,TOUTC(NN)+Sl(lu)) if w>.3 else p(trou,BL)); return [s,TOUTC(NN)+cl2+re.sub('XX','',''.join([cl[len(p(trou,BL)):]])),PLEIN]
# ---- 28 : à tous ; l'éclat devient le soleil, la foule se lève
def foule28(t,L,k,c,t0,sens=1):
    s=''
    for i,(x,y,n) in enumerate(L):
        r=random.Random(int(x)+7); a=hy4(t0+.05*((i*3)%7),t0+.62+.05*((i*3)%7),t); b=chute(70.02+.03*((i*5)%7),70.62+.03*((i*5)%7),t); dy=760*(1-a)+980*b+4*math.sin(1.6*t+i*1.9); an=1.3*math.sin(1.1*t+i*2.3)
        s+=g(f'translate(0 {dy:.1f}) rotate({an:.2f} {x} {y+131*k})',rang28_((x,y,n),k,c))
    return s
@functools.lru_cache(None)
def rang28_(e,k,c): return SU.rang28([e],k,c)
RFO='#6d1420'
def anneaux28(t,c,r,z): return el(*c,r*1.44*z,r*1.44*z,J1)+el(*c,r*1.44*z,r*1.44*z,'url(#po)')
def lui28(t):
    """Il s'avance seul dans l'allée, puis il vient vers nous, se tourne, et le voilà sur la place."""
    e=TH.avance(68.15,69.75,t,.2,.5); v=TH.avance(70.00,71.05,t,.45,.4); y,k=mix(1560,1236,e),mix(2.6,1.12,e); y,k,x=mix(y,1166,v),exi(k,3.91,v),mix(540,462,v); m=(1-sm(69.5,69.8,t))*sm(68.1,68.3,t)+sm(70.02,70.2,t)*(1-sm(70.8,71.05,t)); return x,y,k,90*sm(70.05,70.75,t),m,(.29+1.55*(t-68.15))%1
def plan28(t):
    u=TH.avance(67.42,68.12,t,.4,.4); push=1+.05*TH.avance(65.0,68.0,t,.3,.1); B=(polaire(PG27,C27)-np.array([540,640]))*push+np.array([540,640]); s,cl,de=plan2627(min(t,67.95)) if t<68.05 else ('','','')
    w=TH.avance(70.02,71.0,t,.4,.45); c=lerp(S28[0],S29[0],w); R0=S28[1]; Pc=lerp(B,rond(c,R0),u); D_=chemin_(Pc)
    if t<68.05: z=mix(.9,4.2,chute(67.44,68.02,t)); s+=el(*c,430*z*1.25,430*z*1.25,J2)+el(*c,430*z,430*z,J1)+el(*c,430*z,430*z,'url(#po)'); cl+=O(*c,430*z*1.25)
    else: s=TOUTC(J2)+el(*c,620,620,J1)+el(*c,620,620,'url(#po)'); cl=TOUTC(NN)+O(*c,620); de=PLEIN
    if t<68.05: zz=mix(1,1.44,u); s+=''
    # le disque : l'ivoire de l'éclat rougit depuis le milieu
    if u<1: ch=(CH_B*7.6+np.array([534,1566+4*math.sin(1.6*t)])-np.array([540,640]))*push+np.array([540,640]); ch=ch+np.array([0,900*chute(67.50,67.98,t)]); r=1.35*R0*hy4(67.40,67.95,t); s+=clip(D_,TOUTC(J1)+el(548,560,250,250,J0)+el(*c,r,r,RD)+p(chemin_(ch),J8))
    else: s+=p(D_,RD)
    s+=tr(chemin_(rond((c[0]+12,c[1]-7),R0)),J8,5*max(0,1-5*w)+.01) if u>=1 and w<.2 else ''; cl+=p(D_,BL)
    if w>0:                                                      # 28 → 29 : le rouge du soleil remplit le ciel ; au milieu, un soleil d'ivoire
        rr=mix(R0,1700,w**1.7); a=hy4(70.12,71.0,t); r=S29[1]*a; s+=el(*c,rr,rr,RD)+el(*c,r*1.53,r*1.53,'#d21c32')+el(*c,r*1.235,r*1.235,J2)+el(*c,r*1.235,r*1.235,'url(#pi)')+el(*c,r,r,J0)+(tr(chemin_(rond((c[0]+11,c[1]-7),r)),J8,4.5) if r>8 else ''); cl+=O(*c,rr); f29,s29=ville29(),sol29(); s+=T_(0,700*(1-hy4(70.25,71.05,t)),f29); h=700*(1-hy4(70.12,71.0,t)); s+=T_(0,h,s29); cl=TOUTC(NN)+O(*c,mix(620,350,min(1,w*1.6)))+T_(0,h,p('M-60 850H1140V1500H-60Z',NN)+Z((330,850),(750,850),(900,1130),(1000,1400),(80,1400),(180,1130))); de=TOUTC(NN)+O(*c,mix(1000,520,w))+T_(0,h,Z((-60,850),(1140,850),(1140,1500),(-60,1500)))+(PLEIN if w<.4 else '')
    a=foule28(t,SU.FOND28,3.5,RFO,67.62); dyf=760*(1-hy4(67.62,68.3,t))+980*chute(70.05,70.7,t); b=foule28(t,SU.RANG28,4.6,J8,67.80); dyr=760*(1-hy4(67.80,68.45,t))+980*chute(70.02,70.7,t)
    if t<70.95: s+=a+T_(0,dyf,bloc(-60,775,1200,700,RFO,a=0))+b+T_(0,dyr,bloc(-60,915,1200,900,J8,a=0))
    al=hy4(68.12,68.75,t); hc=1400*chute(70.05,70.75,t)
    if al>0 and hc<1300: q=[(540-32*al,1010),(540+32*al,1010),(540+320*al,1400),(540-320*al,1400)]; s+=T_(0,hc,D(q,J1)); cl+=T_(0,hc,Z(*q))
    if t>68.15:
        x,y,k,yaw,m,cy=lui28(t); ol=1-sm(70.0,70.5,t); so=sm(70.6,71.1,t); s+=(D([(x-14*k/1.12,y-3),(x+14*k/1.12,y-3),(x+96*k/1.12,y+170*k/1.12),(x-96*k/1.12,y+170*k/1.12)],J8,ol) if ol>0 else '')+(g('scale(1)',S([(260,1170),(570,1154),(760,1166),(800,1186),(560,1206),(270,1194)],J8),.75*so) if so>0 else '')
        if t<71.02: s+=au(x,y,k,homme(yaw,5,cycle=cy,m=m) if m>.02 else homme(yaw,5))
        else: s+=p(chemin_(geste29(0)),J8)
    pu=1+.035*TH.avance(68.2,70.6,t,.3,.1)*(1-w); Q=lambda q: pose(540,560,pu,540,560,q); return [Q(s),TOUTC(NN)+Q(cl),TOUTC(NN)+Q(de)]
@functools.lru_cache(None)
def ville29():
    R=random.Random(191); hz=850; return toits(range(-80,1200,60),hz,(40,130),60,RS,R)+toits(range(-80,1200,74),hz+4,(16,64),74,RFO,R,J1)+isaac(910,hz,.95,J8,J3,J5)+fleche(120,hz,300,14,J8)
@functools.lru_cache(None)
def sol29():
    R=random.Random(191); X=540; hz=850; s=bloc(-60,hz,1200,1500,J6,a=0); y=hz+4.; j=0
    while y<1460:
        h=14+(y-hz)*.10; w=80+(y-hz)*.26; x=-190-(j%2)*w/2
        while x<1160: e=abs(x+w/2-X)/(210+(y-hz)*.30); s+=S([(x+3,y+h*.2),(x+w*.12,y+2),(x+w*.88,y+2),(x+w-3,y+h*.2),(x+w-3,y+h*.8),(x+w*.88,y+h-2),(x+w*.12,y+h-2),(x+3,y+h*.8)],R.choice((J0,J1,J1)) if e<.7 else R.choice((J2,J3)) if e<1.15 else R.choice((J4,J5)) if e<1.6 else R.choice((J6,J7)),n=3); x+=w
        y+=h; j+=1
    return s
def geste29(u,so=0): G=geste_c(u,so); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area); P=np.array(G.exterior.coords); return P*[-1,1]+[1160,154]
# ---- 29 : il s'agenouille et embrasse la terre ; 30 : la feuille
TK0,TK1=71.25,73.45; TP0_,TP1_=73.86,74.60
PAGE=np.array([(-306,-416),(294,-416),(294,384),(-306,384)],float); _r=math.radians(-9); PAGE=PAGE@np.array([[math.cos(_r),math.sin(_r)],[-math.sin(_r),math.cos(_r)]])+np.array([560,600])
@functools.lru_cache(None)
def bureau30():
    R=random.Random(201); return bloc(-900,-900,2900,3400,J5,a=0)+''.join(trait(-900,y,2000,y+R.uniform(-6,6),6,J8,R)+''.join(trait(x,y+R.uniform(20,90),x+R.uniform(60,170),y+R.uniform(20,90),3,J7,R) for x in range(-400,1500,130)) for y in range(-560,2100,118))
def plume30(x,y,a): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f})',S([(8,16,1),(24,-66),(14,-196),(-36,-306,1),(-54,-196),(-30,-76)],J8,.45)+S([(0,-34,1),(16,-90),(4,-206),(-44,-316,1),(-60,-206),(-36,-96)],J1)+S([(0,-34,1),(4,-206),(-44,-316,1),(-60,-206),(-36,-96)],J2)+tr('M0 -30Q-6 -150 -42 -306',J5,5)+D([(-6,-38),(6,-38),(0,2)],J8))
SIG=courbe_=None
def signature(): return SU.courbe([(-190,292),(-160,250),(-142,318),(-112,286),(-92,252),(-78,322),(-50,292),(-18,262),(8,308),(70,276),(120,284)],16)
def page30(t):
    """Le texte est déjà là ; il signe ; le cachet tombe."""
    R=random.Random(5); n=sm(74.15,74.75,t)*13; f=bloc(-120*1,-356,230,16,J8,a=0) if n>.4 else ''; f+=tr(f'M-246 -300V{mix(-300,250,min(1,n/6)):.0f}',RD,5) if n>.1 else ''; y=-286
    for i in range(13):
        q=min(1,max(0,n-i)); L=(470 if i not in (4,9,12) else (250,360,150)[(4,9,12).index(i)])*R.uniform(.9,1); d=R.uniform(-3,3); f+=trait(-220,y,-220+L*max(.02,q),y+d,6,J8,random.Random(i)) if q>0 else ''; y+=40
    sg=signature(); m=int(len(sg)*sm(74.55,75.08,t)); f+=tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in sg[:max(2,m)]),J8,6) if m>2 else ''; z=chute(74.84,75.16,t)
    if z>0: k=mix(2.0,1,z); f+=(el(200,268,58,56,J8,op=.4) if z>=1 else '')+g(f'translate({190+420*(1-z):.1f} {256-1150*(1-z):.1f}) scale({k:.3f}) translate(-190 -256)',S([(190+58*math.cos(a)*(1+.09*math.sin(5*a)),256+56*math.sin(a)*(1+.08*math.cos(4*a))) for a in [2*math.pi*i/22 for i in range(22)]],RD)+el(190,256,39,38,RS)+el(190,256,30,29,RD)+au(190,274,1.5,tulipe(0,0,1.2,RS)))
    pt=sg[min(len(sg)-1,max(0,m-1))]; lv=sm(75.08,75.4,t); en=1-hy4(74.2,74.58,t); f+=plume30(pt[0]+500*lv+620*en,pt[1]-120*lv-160*en,24+18*lv+14*en) if t>74.2 else ''; return g('translate(560 600) rotate(-9)',f)
def plan2930(t):
    c,r0=S29; u=min(GFIN,max(0,(t-TK0)/(TK1-TK0))*GFIN); so=3*math.sin(2.2*t)*sm(TK1,TK1+.3,t)
    pu=1+.05*TH.avance(71.0,74.4,t,.3,.2); Q=lambda q: pose(540,760,pu,540,760,q); v=TH.avance(TP0_,TP1_,t,.45,.45); fa=lambda i: 1500*chute(TP0_+.02*i,TP0_+.62+.02*i,t)
    if t<TP1_+.1:
        ci=el(*c,r0*1.53,r0*1.53,'#d21c32')+el(*c,r0*1.235,r0*1.235,J2)+el(*c,r0*1.235,r0*1.235,'url(#pi)'); s=bureau30()+T_(0,1750*chute(TP0_+.10,TP1_+.08,t),bloc(-300,-300,1700,1750,RD,a=0)) if v>0 else TOUTC(RD); s+=Q(T_(0,fa(4),ci)) ; cl=TOUTC(NN)+O(560,600,560) if v>0 else TOUTC(NN)
    else: s=bureau30(); cl=''
    P=lerp((rond(c,r0,n=240)-np.array([540,760]))*pu+np.array([540,760]),polaire(PAGE,(560,600)),v); D_=chemin_(P)
    feu=(p(chemin_(P+np.array([16,16])*v),J8,op=.6) if v>0 else '')+p(D_,J0)+(Q(tr(chemin_(rond((c[0]+11,c[1]-7),r0)),J8,4.5)) if v<=0 else '')
    dev=lambda i,q: Q(T_(0,fa(i),q)) if fa(i)<1500 else ''; vi=dev(3,ville29()); so_=dev(1,sol29()); lui=dev(0,S([(260,1170),(570,1154),(760,1166),(800,1186),(560,1206),(270,1194)],J8,.75)+p(chemin_(geste29(u,so)),J8))
    s+=(feu+vi+so_+lui) if v<=0 else (vi+so_+feu+lui)
    cl0=O(*c,342)+T_(0,fa(1),p('M-60 850H1140V1500H-60Z',NN)+Z((330,850),(750,850),(900,1130),(1000,1400),(80,1400),(180,1130))); de0=O(*c,520)+T_(0,fa(1),R4_(-60,850,1200,700))
    if v<=0: return [s,TOUTC(NN)+Q(cl0),TOUTC(NN)+Q(de0)]
    if t>74.1: s+=page30(t)+g('scale(1)',T_(0,500*(1-hy4(74.1,74.7,t)),el(1000,1190,96,90,J8)+el(992,1180,84,78,J6)+el(992,1178,52,48,J8)+tr('M924 1150A84 78 0 0 1 984 1104',J2,5)))
    d=t-75.16; sec=(0,9*math.exp(-10*d)*math.cos(50*d)) if d>0 else (0,0); cl=(Q(cl0) if v<.6 else '')+p(D_,BL)+O(570,590,mix(300,520,v)); return [T_(*sec,s),TOUTC(NN)+cl,TOUTC(NN)+O(580,600,mix(500,900,v))+(Q(de0) if v<.6 else '')]
# ---- 31 : on plonge dans la feuille, c'est la neige
TZ0,TZ1=75.36,76.20; H31=430.
@functools.lru_cache(None)
def morc31():
    R=random.Random(12); H=430; ciel=bloc(-300,-1200,1700,1700,J3,a=0)+ciel_(372,322,176)+nuages(((760,150,300),(150,96,260),(900,260,220)))+S([(-300,404,1),(200,396),(420,410),(700,398),(1400,406,1),(1400,H,1),(-300,H,1)],RS)
    camp=''.join(D([(x,H+3),(x,H-17),(x+3,H-23),(x+6,H-17),(x+6,H+3)],J8) for x in range(770,1190,8))+bloc(764,H-10,430,3,J8,a=0); x=900
    camp+=''.join(tr(f'M{x+a} {H}L{x+b} {H-58}',J8,4) for a,b in ((-17,-11),(17,11)))+tr(f'M{x-15} {H-14}L{x+12} {H-44}M{x+15} {H-14}L{x-12} {H-44}',J8,2.4)+bloc(x-17,H-86,34,28,J8,a=0)+D([(x-24,H-84),(x,H-104),(x+24,H-84)],J8)+bloc(x-6,H-79,12,11,RD,a=0)+''.join(D([(a-h*.24,H+4),(a,H-h),(a+h*.24,H+4)],J8) for a,h in ((36,40),(62,58),(84,46),(112,66),(140,44),(600,36),(622,50),(648,40)))
    dunes=''.join(S([(-60,a,1),(300,b+20),(640,c),(1140,d,1),(1140,d+26,1),(700,c+34),(300,b+44),(-60,a+10,1)],t,.75) for a,b,c,d,t in ((560,520,560,610,J1),(720,650,720,760,J1),(980,860,930,1010,J1))); bois=''
    for a,h,w in ((-10,560,150),(96,420,120),(196,250,84),(1092,470,140),(1004,300,96),(930,180,66)): bois+=''.join(D([(a-w*(.30+.13*j),1400-h*(1-.2*(j+1))),(a,1400-h*(1.0-.165*j)),(a+w*(.30+.13*j),1400-h*(1-.2*(j+1)))],J8) for j in range(5))+bloc(a-w*.9,1396,w*1.8,300,J8,a=0)
    return clip(rect(-400,-1300,1500,430),ciel),camp,dunes,bois
TR31=np.array([(838,438),(960,520),(1010,640),(930,772),(760,872),(560,930),(380,968),(200,1000)],float); _tu=np.arange(len(TR31)); TRX,TRY=_P(_tu,TR31[:,0]),_P(_tu,TR31[:,1])
def eux31(t):
    s=''; a=3.1+2.2*max(0,(t-75.9))/3.; k=lambda y: .20+.48*((y-430)/520)
    for i in range(int(a*26)): u=i/26; x,y=float(TRX(u)),float(TRY(u)); z=.35+1.35*((y-430)/500); s+=el(x+(3.6*z if i%2 else -3.6*z),y+(1.6*z if i%2 else -1.6*z),3.4*z,1.7*z,J5)
    for d,f in ((.42,0),(0,1)):
        x,y=float(TRX(a+d)),float(TRY(a+d)); z=k(y)*1.25; cy=(1.25*t+.3*f)%1; q=homme(-90,5,cycle=cy) if not f else g(f'translate(0 {-2.2*abs(math.sin(2*math.pi*1.25*t)):.2f}) rotate({1.4*math.sin(2*math.pi*1.25*t):.2f})',sonia_(-90)); s+=D([(x-9*z,y-2),(x+9*z,y-2),(x+90*z,y+120*z),(x+58*z,y+122*z)],J5,.55)+au(x,y,z,q)
    return s
def neige31(t):
    R=random.Random(8); s=''
    for i in range(110): v=R.uniform(70,190); r=R.uniform(1.6,5); x=(R.uniform(0,1160)-28*t*(.5+r/5)+20*math.sin(1.1*t+i))%1160-40; y=(R.uniform(0,1440)+v*t)%1440-40; s+=el(x,y,r,r,J0 if y<H31 else J1,op=.95)
    return s
SO31=((372.,322.),176.); SO32=((620.,470.),262.)
def plan31(t):
    z=TH.avance(TZ0,TZ1,t,.5,.4); ciel,camp,dunes,bois=morc31(); h=hy4(75.78,76.62,t); s=cl=''
    if z<1: q=plan2930(max(t,75.36)); K=math.exp(math.log(18)*z); Q=lambda x: pose(mix(652,540,z),mix(796,700,z),K,652,796,x); s,cl,de=Q(q[0]),Q(q[1]),Q(q[2])
    else: s,cl,de=TOUTC(J0),PLEIN,PLEIN
    ys=-900*(1-h); fl=T_(0,ys,ciel+camp); w=1+.03*TH.avance(76.4,79.2,t,.3,.2); W=lambda q: pose(540,430,w,540,430,q); s+=(W(clip(rect(-300,-1200,1500,3000),''))+W(fl)) if t>75.78 else ''
    op=sm(75.9,76.5,t); s+=(clip(chemin_(np.array([(-60,1420),(-60,1420-1020*op),(1140,1420-1020*op),(1140,1420)])),'') if False else '')+(W(T_(0,60*(1-op),clip(rect(-60,mix(1420,430,op),1140,1420),dunes))) if op>0 else '')
    if t>76.08: s+=W(clip(rect(-60,-60,1140,1500),(clip(chemin_(rond((760,700),1100*hy4(76.08,76.8,t))),eux31(t)))))
    s+=T_(0,760*(1-hy4(76.0,76.75,t))+900*chute(78.72,79.5,t),bois)+(neige31(t) if t>75.9 else ''); return [s,TOUTC(NN)+cl+(PLEIN if z>=1 else ''),PLEIN if z>=1 else TOUTC(NN)+de]
# ---- 32 : le soleil se lève, la neige fond, c'est le fleuve ; il s'agenouille à ses pieds
TD32=78.62
@functools.lru_cache(None)
def rive32(): 
    hz=640; return S([(-300,hz-20,1),(220,hz-46),(480,hz-22),(760,hz-52),(1400,hz-30,1),(1400,hz+20,1),(-300,hz+20,1)],J8)+''.join(D([(x-8*k,hz-28),(x,hz-28-52*k),(x+8*k,hz-28)],J8) for x,k in ((60,1.),(92,1.3),(128,.9),(170,1.2),(950,1.1),(986,1.4),(1024,1.),(1058,1.2)))+''.join(S([(x-20,hz-28,1),(x-16,hz-52),(x,hz-60),(x+16,hz-52),(x+20,hz-28,1)],J8)+el(x,hz-34,4,6,J1) for x in (360,410,452))
def eau32(t,X):
    hz=640; R=random.Random(221); s=D([(-300,hz+16),(1400,hz+16),(1400,1800),(-300,1800)],J3)+D([(-300,hz+16),(1400,hz+16),(1400,hz+60),(-300,hz+80)],J4)
    for i in range(110): y=hz+26+720*R.random()**1.1; u=(y-hz)/720; w=R.uniform(50,170)*(.6+.7*u); a=R.uniform(-60,1080); ph=R.uniform(0,6.3); c=J5 if R.random()<.6 else J1; s+=trait(a+(8+20*u)*math.sin(.9*t+ph),y+2*math.sin(1.4*t+ph),a+w*(1+.2*math.sin(1.2*t+ph))+(8+20*u)*math.sin(.9*t+ph),y+2*math.sin(1.4*t+ph)+R.uniform(-3,3),3+2.6*u,c,random.Random(i))
    for i in range(44): u=i/44; y=hz+24+640*u**1.2; a=X+R.gauss(0,46+56*u)+(6+16*u)*math.sin(1.6*t+i*2.1); w=R.uniform(50,120)*(1+.6*u)*(1+.28*math.sin(2.1*t+i*1.7)); s+=S([(a-w,y),(a-w*.3,y-4-6*u),(a+w,y),(a+w*.3,y+4+6*u)],RD)
    return s
RY=lambda x: float(np.interp(x,[-60,150,330,520,700,880,980],[1000,966,966,1020,1130,1290,1420]))
def colline32(t):
    R=random.Random(9); s=S([(-460,1040,1),(-60,1000),(150,964),(330,966),(520,1018),(700,1128),(880,1290),(980,1420,1),(980,1900,1),(-460,1900,1)],J8)
    for i in range(110): x=R.choice((R.uniform(-30,80),R.uniform(500,930))); h=R.uniform(30,120); d=R.uniform(-26,30)+(5+h*.06)*math.sin(1.5*t+i*.6); y=RY(x)+12; s+=p(f'M{x-3:.0f} {y:.0f}Q{x+d*.2:.0f} {y-h*.6:.0f} {x+d:.1f} {y-h:.0f}Q{x+d*.2+5:.0f} {y-h*.55:.0f} {x+4:.0f} {y:.0f}Z',J8)
    return s
def eux32(t):
    k=2.35; u=min(GFIN,max(0,(t-80.55)/1.95)*GFIN); u=min(u,1.62); so=5*abs(math.sin(2.6*t))*sm(82.2,82.5,t); G=geste_c(u,so); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area); P=np.array(G.exterior.coords); kk=k*138/540; X=(P-np.array([700,1012]))*kk+np.array([348,972]); ya=sm(80.6,81.6,t); return p(chemin_(X),J8)+g(f'translate(178 972) rotate({5*sm(81.8,82.7,t):.2f})',g(f'scale({k})',sonia_(90)))
def oiseaux32(t):
    s=''
    for i,(x,y,k) in enumerate(((250,250,1.),(330,214,.8),(180,330,.7),(860,190,.9),(930,236,.7))): f=9+5*math.sin(9*t+i*1.7); X,Y=x+34*(t-79),y-7*(t-79); s+=tr(f'M{X:.1f} {Y:.1f}q{11*k:.1f} {-f*k:.1f} {19*k:.1f} {2*k:.1f}q{10*k:.1f} {-(f+2)*k:.1f} {21*k:.1f} {-3*k:.1f}',J8,3.6)
    return s
def plan32(t,simple=0):
    a=TH.avance(TD32,80.0,t,.45,.45); w=1+.03*TH.avance(76.4,79.2,t,.3,.2); c=lerp((540+(SO31[0][0]-540)*w,430+(SO31[0][1]-430)*w),SO32[0],a); r=mix(SO31[1]*w,SO32[1],a); s=cl=''; dl=hy4(79.17,80.12,t)
    if a<1: q=plan31(t); s=q[0]
    if a>0:
        hz=mix(430,640,a); hb=hz+16*a; g_=mix(1.3,3.6,a**1.3); s0=TOUTC(J2)+el(*c,r*1.75,r*1.75,J1)+el(*c,r*1.75,r*1.75,'url(#po)') if a>=1 else ''
        if a<1:                                                  # tout le ciel suit le soleil ; il reste derrière la colline, qui descend avec l'horizon
            rr=r*(.9+5.4*a**1.8); W=lambda q: pose(540,430,w,540,430,q); ci=bloc(-300,-1200,1700,2300,J3,a=0)+ciel_(c[0],c[1],r)+T_(0,hz-430,W(nuages(((760,150,300),(150,96,260),(900,260,220)))))
            s+=clip(rect(-300,-900,1400,hb),ci+el(*c,rr,rr,J2)+el(*c,min(rr,r*1.75),min(rr,r*1.75),J1)+el(*c,min(rr,r*1.75),min(rr,r*1.75),'url(#po)'))
        s+=s0; so=el(*c,r,r,J0)+clip(rect(-900,mix(c[1]+r,c[1]-r-4,sm(78.8,79.6,t)),2000,3000),el(*c,r,r,RD))+tr(chemin_(rond((c[0]+12,c[1]-7),r)),J8,5); s+=clip(rect(-300,-900,1400,hz+10 if a>=1 else hb),so)+(T_(0,520*(1-hy4(79.6,80.8,t)),oiseaux32(t)) if t>79.6 else '')
        if a<1: s+=clip(rect(-300,-900,1400,hb+1),g('scale(1)',neige31(t),1-sm(0,.5,a))+T_(0,hz-430+150*a,W(S([(-300,404,1),(200,396),(420,410),(700,398),(1400,406,1),(1400,430,1),(-300,430,1)],RS)+bloc(-300,429,1700,200,RS,a=0)+morc31()[1])))
        ma=TH.avance(78.72,79.75,t,.5,.4); xs=np.linspace(-300,1400,60); bas=mix(hz+2,1700,ma)+(34*np.sin(xs/120+3*t)+16*np.sin(xs/47-4*t))*(ma<1)*min(1,8*ma); ea=chemin_(np.r_[np.c_[xs,np.full(60,hz+0.)],np.c_[xs,bas][::-1]])
        if ma>0: s+=clip(ea,T_(0,hz-640-16*(1-a),eau32(t,c[0]))) if a<1 else eau32(t,620)
        s+=T_(0,hz-640,g('scale(1)',clip(rect(-300,400,1400,658),T_(0,130*(1-a),rive32()))))
    if dl>0: s+=T_(0,640*(1-dl),colline32(t)+eux32(t))
    return [s,TOUTC(NN)+PLEIN,PLEIN]
def lum32(t):
    k=sm(79.4,80.4,t); return PLEIN
# ---- 33 : c'était vu à travers des barreaux ; son ombre, le chapeau qui tombe
TC33=82.86; FE33=(610.,150.,300.,360.); MUR33=(-900,-900,3000,1060)
@functools.lru_cache(None)
def cellule33():
    R=random.Random(231); s=bloc(-1600,-1600,4300,2700,J8,a=0); X,Y,W,H=FE33
    for j in range(-20,15):
        for i in range(-10,17): x=-70+i*168+(j%2)*84; y=-20+j*74; s+=bloc(x+4,y,160,66,R.choice((J2,J3,J3,J3)),a=0)+(trait(x+R.uniform(10,60),y+R.uniform(14,50),x+R.uniform(80,150),y+R.uniform(14,50),2.4,J5,R) if R.random()<.5 else '')
    fl=bloc(-1600,1060,4300,2600,J4,a=0)+tr('M-1600 1060H2700',J8,9)+''.join(tr(f'M{540+(x-540)*.8:.0f} 1060L{540+(x-540)*2.6:.0f} 1800',J8,4) for x in range(-900,2000,130))+tr('M-1600 1130H2700M-1600 1236H2700M-1600 1400H2700',J8,4); return s,fl
def barreaux33(): X,Y,W,H=FE33; return ''.join(bloc(X+W*u-10,Y-6,20,H+12,J8,a=0)+tr(f'M{X+W*u-6:.0f} {Y}v{H}',J5,2.5) for u in (.2,.4,.6,.8))+bloc(X-6,Y+H*.47,W+12,18,J8,a=0)
def plan33(t):
    X,Y,W,H=FE33; w=TH.avance(TC33,84.45,t,.35,.5); Kb=math.exp(math.log(29)*(1-w)); Ko=Kb*(1+.05*TH.avance(84.2,88.4,t,.3,.05)); cx,cy=X+W/2,Y+H/2; w2=1-(Kb-1)/28 if False else (1-min(1,max(0,(Kb-1)/2.4)))**1; w2=w2*w2*(3-2*w2); px,py0=mix(540,cx,w2),mix(680,cy,w2); py=py0-.24*H*Kb*(Kb/29); si=min(1,max(.5,Kb*.33)); Q=lambda q: pose(px,py,Ko,cx,cy,q); inv=lambda q: pose(cx,cy,1/Ko,px,py,q); ki=mix(1,.36,w); B=plan32(min(t,86.)); f=chemin_(np.array([(X,Y),(X+W,Y),(X+W,Y+H),(X,Y+H)])); mu,fl=cellule33()
    s=mu+fl+tr(f'M{X} {Y}h{W}v{H}h{-W}Z',J8,34)+bloc(X-34,Y+H+16,W+68,20,J4,a=0)
    # la lumière de la fenêtre, en biais sur le mur et couchée par terre, avec l'ombre des barreaux
    G=lambda u,v: (mix(mix(250,760,u),mix(120,900,u),v),mix(1105,1330,v)); s+=D([G(0,0),G(1,0),G(1,1),G(0,1)],J1)+''.join(D([G(u-.03,0),G(u+.03,0),G(u+.03,1),G(u-.03,1)],J8) for u in (.2,.4,.6,.8))+D([G(0,.44),G(1,.44),G(1,.56),G(0,.56)],J8)
    # son ombre immense, coiffée ; au mot « Napoléon », le chapeau tombe
    kO=6.7; xO=292+5*math.sin(1.1*t); yO=1060; tO=86.62; ch=t-tO; tb=TH_y=yO-127.2*kO; pe=sm(86.3,87.4,t)
    ov=p(tete(xO,yO,kO),OMB); ov=g(f'rotate({5.0*pe:.2f} {xO:.0f} {yO})',ov)
    s+=clip(rect(-900,-900,3000,1060),g('scale(1)',ov+(re.sub(J8,OMB,chapeau_n(xO-.6*kO,tb,kO,-2,fil=J3)) if ch<=0 else ''),.86))
    if ch>0:
        T_c=.62; q=min(1,ch/T_c); y1=1222.; x1=505.; xh=mix(xO-.6*kO,x1,q); yh=tb+(y1-tb)*q*q; d=ch-T_c; reb=-46*abs(math.sin(8*d))*math.exp(-5*d) if d>0 else 0; ro=mix(-2,366,q)+(9*math.exp(-5*d)*math.sin(14*d) if d>0 else 0); kh=mix(kO,10.0,q); s+=(S([(x1-262,1224),(x1,1206),(x1+262,1228),(x1+220,1250),(x1-210,1250)],J8,.7*sm(.4,.62,ch)) if q>.5 else '')+g(f'translate({xh:.1f} {yh+reb:.1f}) rotate({ro:.1f}) scale({kh:.3f})',re.sub(J8,teinte(OMB,J8,min(1,ch/.16)),chapeau_n(0,0,1,0,fil=J2)))
    lui=au(925,1150,3.1,homme(-90,5,tete=8+16*pe+1.2*math.sin(1.3*t))); s+=D([(900,1146),(950,1146),(1095,1300),(1005,1300)],J8,.7)+lui
    s+=clip(f,inv(pose(px,py0,si*Ko/Kb,540,mix(680,560,w2),B[0])))+barreaux33()
    lum=Z((-1600,700),(560,60),(560,1060),(-1600,1060)); cl=Z((X-900,Y+260),(X,Y+20),(X,Y+H),(X-40,1060),(-900,1060),(-900,Y+560))+p(f,BL)+Z(G(0,0),G(1,0),G(1,1),G(0,1)); cl+=p(poly([(X+(-1)*0,0),(0,0),(0,0)]),NN)
    de=PLEIN.replace(BL,NN)+O(360,620,760)+Z((-900,1060),(1900,1060),(1900,1900),(-900,1900)); return [Q(s),TOUTC(NN)+Q(cl)+(clip_r(lambda q:q,'','')),TOUTC(NN)+Q(de)]
