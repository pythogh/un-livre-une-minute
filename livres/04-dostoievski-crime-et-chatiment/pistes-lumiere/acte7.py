# ================================================================ retouches du 27 décembre, 0 h 35 (lu en dernier par acte3_anim.py)
# ---- 4 → 5 : le soleil, la ville et la mer ne bougent plus ; sa maison monte devant, d'un seul mouvement
_refait('plan567','theorie.py',[
  ("D_=1240*(1-e)*h; mais=lambda q: pose(hx+D_,hy,h,520,888,q)","D_=0; DY=1440*(1-e)*h; hy=hy+DY; mais=lambda q: pose(hx,hy,h,520,888,q)"),
  ("loin=lambda q: T_(-174*e,0,q)","loin=lambda q: q"),("T_(-40*e,0,L['nuages'])","L['nuages']"),
  ("-430*e,3.4*math.sin(1.9*t)",",3.4*math.sin(1.9*t)"),("(T_(-1750*e,0,noir(butte())) if n==1 and e<1 else '')","(noir(butte()) if n==1 and e<1 else '')"),
  ("T_(D_/h*.375/zc/.3*1.0 if D_>1 else 0,0,chambre6(zc,t,n))","T_(0,DY,chambre6(zc,t,n))"),
  ("        so,no=maison5(); so=flanc()+so\n        if n==0: q+=mais(so)","        so,no=maison5(); so=flanc()+so\n        if n==0 and e<1: q+=homme_fin(t)+butte()+T_(0,-620*e*(2-e),L['saule'])\n        if n==0: q+=mais(so)"),
  ("            if e<1: q+=T_(-1750*e,0,homme_fin(t)+butte())+T_(-1500*e,0,L['saule'])\n","            pass\n")],TH.__dict__)
TH.glisse=lambda t: TH.avance(11.0,13.45,t,.45,.55)
# ---- 15 : la hache part de plus bas ; le bout du manche ne se voit jamais
HA0,HA1=np.array([1330,1760,48,24.]),np.array([1052,455,18,28.])
# ---- 26 : la glace casse en grands morceaux ; ils se détachent l'un après l'autre et tombent, sans se plier
C7=np.array([(286,640),(330,520),(430,420),(570,392),(712,440),(792,560),(808,690),(712,772),(540,800),(372,776)],float); I7=np.array([548.,590.])
def coeur26(): return C7
@functools.lru_cache(None)
def glace7():
    """(morceaux, fêlures) : dix fêlures partent des coins du morceau du milieu ; chaque secteur est coupé en deux ou trois."""
    R=random.Random(11); ov=PG(rond(MIC,MRX,MRY)); n=len(C7); ray=[]; F=[np.r_[C7,C7[:1]]]; o=[]; co=PG(C7)
    for q in C7:
        d=(q-I7)/np.hypot(*(q-I7)); nrm=np.array([-d[1],d[0]]); ray.append(np.array([q]+[q+d*r+nrm*R.uniform(-26,26) for r in (110,240,380)]+[q+d*900])); F.append(ray[-1])
    def ajoute(G):
        G=G.buffer(0).intersection(ov).difference(co)
        for H in getattr(G,'geoms',[G]):
            if H.area>150: o.append((np.array(H.exterior.coords),np.array(H.centroid.coords[0]),H))
    for i in range(n):
        a,b=ray[i],ray[(i+1)%n]; S1=PG(np.r_[a,b[::-1]]).buffer(0); u=R.uniform(.35,.8); v=R.uniform(.35,.8); L=lambda P,x: P[1]*(1-x)+P[2]*x; c0,c1=L(a,u),L(b,v); m=(c0+c1)/2+np.array([R.uniform(-22,22),R.uniform(-22,22)]); cut=np.array([c0,m,c1]); F.append(cut)
        bas=PG(np.r_[[a[0]],[a[1]],cut,[b[1]],[b[0]]]).buffer(0); ajoute(S1.intersection(bas)); ajoute(S1.difference(bas))
    return o,F
bandes7=lambda t,dx=0: (lambda x: D([(x,1000),(x+230,1000),(x+760,-40),(x+530,-40)],J0)+D([(x+290,1000),(x+340,1000),(x+870,-40),(x+820,-40)],J0))(-420+110*(t-58.4)+dx)
_refait('plan2627','acte4_fin.py',[("if sol: return Sl(sol27())+morc,PLEIN,PLEIN","if sol: return Sl(sol27())+morc,cl[len(p(trou,BL)):],PLEIN")],globals())
TL7=64.00
def plan26(t):
    K0=1+.05*TH.avance(TG2,64.8,t,.3,.1); cam=HD*TH.avance(TS0,TS1,t,.50,.42); x0=t-TC26; se=(11*math.exp(-9*x0)*math.sin(62*x0),7*math.exp(-9*x0)*math.sin(51*x0)) if x0>0 else (0,0)
    P=rond(MIC,MRX,MRY); L_=chemin_(P); zo=lambda q: pose(540,620,K0,540,620,q); Q=lambda q: T_(se[0],se[1]-cam,zo(q)); cad=(lambda G: p(G(62),J8)+p(G(54),J3)+tr(G(44),J1,5)+p(G(20),J5)+p(G(9),J8))(lambda n: chemin_(np.array(MIC)+(P-np.array(MIC))*(1+np.array([n/MRX,n/MRY]))))
    verre=TOUTC(J1)+bandes7(min(t,64.6)); M,F=glace7(); dos=clip(L_,TOUTC(J6)+''.join(bloc(x,0,5,1000,J8,a=0) for x in range(240,900,84))); s=mur25_haut()+cad+dos; reste=[]; tomb=''; ml=p(L_,NN)
    for i,(C,c,H) in enumerate(M):
        R=random.Random(i+40); a=t-(TL7+.20*(1-(c[1]-90)/830)+R.uniform(0,.10))
        if a<=0: reste.append(H); continue
        k=min(1,a/.14); X=c[0]+(c[0]-540)*.22*a+R.uniform(-30,30)*a; Y=c[1]+1450*a*a; ro=(R.uniform(16,60) if c[0]>540 else -R.uniform(16,60))*a*(1+a)
        if Y>1500: continue
        d_=chemin_(C); G_=lambda q,dx=0,dy=0: g(f'translate({X+dx:.1f} {Y+dy:.1f}) rotate({ro:.2f}) translate({-c[0]:.1f} {-c[1]:.1f})',q)
        tomb+=G_(p(d_,J8,op=.45),18*k,24*k)+G_(p(d_,J3)+tr(d_,J8,3),5*k,7*k)+G_(clip(d_,verre)+tr(d_,J8,3)); ml+=G_(p(d_,BL))
    U=unary_union([H.buffer(.6) for H in reste]+([PG(C7)] if t<TS0 else [])) if reste or t<TS0 else None
    if U is not None and not U.is_empty:
        T=''.join(chemin_(np.array(q.exterior.coords))+''.join(chemin_(np.array(i.coords)) for i in q.interiors) for q in getattr(U,'geoms',[U])); f='<path fill-rule="evenodd" d="%s" fill="%s"/>'; ml+=(f%(T,BL)); s+=clip(L_,clip(T,verre) if all(not list(q.interiors) for q in getattr(U,'geoms',[U])) else ''.join(clip(chemin_(np.array(H.buffer(.8).exterior.coords)),verre) for H in reste))
        rr=760*(1-(1-min(1,max(0,x0)/.24))**2)
        if rr>1:
            ln=lambda P_: 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in P_); s+=clip(L_,clip(chemin_(rond(I7,rr)),''.join(tr(ln(P_+np.array([2.,2.6])),J0,2.2) for P_ in F)+''.join(tr(ln(P_),J8,3.4) for P_ in F))) if len(reste)==len(M) else ''.join(tr(chemin_(np.array(H.exterior.coords)),J8,3.2) for H in reste)
    s+=tomb+table25_()+el(560,1150,300,26,J8,op=.7)+g('translate(540 1120) rotate(-4) scale(9.6)',reflet(0)); s=Q(s)
    # sous la table, le plancher rouge et les morceaux déjà tombés
    yb=(1470-620)*K0+620; f0,m0,_=plan2627(max(65.40,t),1); s+=T_(0,HD-cam,clip(rect(-300,yb-HD,1400,1700),f0))+T_(0,yb-cam,bloc(-300,-60,1700,120,J8,a=0)+bloc(-300,-62,1700,8,J2,a=0)+p(poly([(-300,60),(1400,60),(1400,150),(-300,210)]),J8,op=.55))
    # le morceau du milieu : on le suit jusqu'en bas
    v=TH.avance(TS0-.02,TS1,t,.40,.45); sv=math.sin(math.pi*v); push=1+.05*TH.avance(65.0,68.0,t,.3,.1); A=(polaire(C7,(560.,600.))-np.array([540,620]))*K0+np.array([540,620])+np.array(se); B=(polaire(PG27,C27)-np.array([540,640]))*push+np.array([540,640]); D_=lerp(A,B,v); an=math.radians(16*sv); c=D_.mean(0); D_=(D_-c)@np.array([[math.cos(an),math.sin(an)],[-math.sin(an),math.cos(an)]])*(1+.08*sv)+c+np.array([0,70*sv]); dm=chemin_(D_)
    ch=lerp((CH_N7*7.6+np.array([540,662+3*math.sin(1.1*t)])-np.array([540,620]))*K0+np.array([540,620])+np.array(se),(CH_B*7.6+np.array([534,1566+4*math.sin(1.6*t)])-np.array([540,640]))*push+np.array([540,640]),sm(64.45,65.30,t))+np.array([0,70*sv]); rs=250*sm(64.70,65.36,t); cc=((548-540)*push+540,(560-640)*push+640)
    ce=TOUTC(J1)+T_(*se,zo(bandes7(t,1250*sm(64.50,65.50,t)**1.3)))+(el(*cc,rs,rs,J0) if rs>1 else '')+pose(540,640,push,540,640,T_(-470*(1-sm(64.95,65.62,t)),0,D([(180,200),(420,200),(300,900),(120,900)],J2,.7)))+p(chemin_(ch),J8)
    ga=1-sm(64.15,64.42,t)
    if ga>0: gl=re.search(r"<g transform=\"scale\(1\.22\).*",reflet(63.),re.S).group(0); ce+=g('scale(1)',T_(se[0],se[1]+70*sv,zo(g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',gl))),ga)
    e_=1-sm(TS0,64.72,t); co=np.array([7.2,-12.7])*7.6+np.array([540,662+3*math.sin(1.1*t)])
    if e_>.01: ce+=''.join(el((co[0]-540)*K0+540+se[0],(co[1]-620)*K0+620+70*sv+se[1],r*7.6*e_*K0,r*7.6*e_*K0,c_) for r,c_ in ((3.5,J0),(2.7,RD),(1.2,J8)))
    if v>0: s+=p(chemin_(D_+np.array([20,26])*v+np.array([22,30])*sv),J8,op=.55*min(1,v*8))+p(chemin_(D_+np.array([9,13])*v),J3)
    s+=clip(dm,ce)+(tr(dm,teinte(J8,J0,min(1,v*6)),mix(3.4,5,v)*sm(TC26+.05,TC26+.16,t)) if t>TC26+.05 else '')
    lu=Z((330,-20),(900,-20),(980,640),(760,1400),(200,1400),(120,700)); mu=Z((-900,1086),(-900,1082),(-60,760),(1140,300),(1980,-22),(1980,1086))+Z((-900,1084),(1980,1084),(1980,2600),(330,1400),(-60,1230),(-900,1090)); return [s,TOUTC(NN)+Q(mu+ml)+T_(0,HD-cam,clip(rect(-300,yb-HD+60,1400,1700),TOUTC(NN)+pose(540,640,push,540,640,lu)+m0))+p(dm,BL),PLEIN]
_f4=fin4
def fin4(t): return plan26(t) if t<65.66 else _f4(t)
# 4 : il s'en va à pied, par la gauche, avant qu'on le retrouve chez lui
import passages as PA4
def homme7(t):
    if t<10.40: return PA4.homme4(t)
    if t>12.75: return ''
    n=2.15; u=TH.avance(10.62,12.50,t,.25,.02); c=n*u; X=PA4.XL-c*82*PA4.KL; f=lambda x: PA4.RD_(max(x,0))+(1029-1050)*0*x; q=PA4.qrive(PA4.XL,t); y=mix(PA4.YL,PA4.RD_(PA4.XL)+4,q)+(f(X)-f(PA4.XL))*q*sm(0,.12,u); yw=-90*sm(10.40,10.78,t)
    return au(X,y,PA4.KL,homme(yw,5,cycle=(.29+c)%1,m=sm(10.60,10.80,t),tete=5))
TH.homme_fin=homme7
