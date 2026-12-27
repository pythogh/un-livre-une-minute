# ================================================================ retouches du 27 décembre, 0 h 35 (lu en dernier par acte3_anim.py)
# ---- 4 → 5 : le même glissement, mais la mer vit : les vagues avancent, montent, s'étirent, et passent avec la rive
def fleuve7(t,e_=1.):
    s=bloc(-20,762,1140,700,RD,a=0)+D([(-20,762),(1100,762),(1100,826),(-20,845)],RS); A_,B_=OU7._lames(); a0=max(0,t-8.93); vie=min(1,a0/1.6); vie=vie*vie*(3-2*vie); av=a0*a0/3.2 if a0<1.6 else a0-.8; e=TH.glisse(t)
    for a,x,w,gr in A_:
        if 6<a<650:
            v=a/640; w=w*(.35+.95*v)*(1+.30*vie*math.sin(1.9*t+gr%13)); X=OU7.AX+x+(2+8*v)*math.sin(1.25*t+gr)-av*(16+62*v)-(174+1580*v)*e; X=(X+260)%1600-260; y=OU7.YH+a+vie*(.8+7*v)*math.sin(1.7*t+gr%11+x/90); s+=trait(X-w/2,y,X+w/2,y+(gr%7-3)*.6*v,(2+3.8*v)*(1+.25*vie*math.sin(2.3*t+gr%5)),J8,random.Random(gr))
    for a,x,w,i in sorted(B_):                                   # le reflet reste sous le soleil ; chaque lame scintille
        if 6<a<650:
            v=a/640; l=180*(1+.8*v); w=180*w*(1+vie*.34*math.sin(2.5*t+i*1.7)); h=(2.4+7.6*v)*(1+vie*.28*math.sin(3.1*t+i*2.9)); X=712+x*l+((5+13*v)+vie*(6+20*v))*math.sin(1.5*t+i*2.1); y=OU7.YH+a+vie*(.6+5*v)*math.sin(1.9*t+i*.8); q=abs(x); s+=S([(X-w,y),(X-w*.3,y-h),(X+w,y),(X+w*.3,y+h)],J0 if q<.30 else J1 if q<.5 else J2)
    return s
import ouverture as OU7
TH.fleuve=fleuve7
# ---- 15 : elle monte, puis part loin en arrière ; elle passe par-dessus et s'abat : presque un quart de tour
HAB,HAW,HAM=np.array([1330,1700,30,28.]),np.array([1092,590,45,28.]),np.array([1010,60,8,27.])
def hache15(t):
    x=t-CP1
    if t<35.18 or x>TEN+.34: return '','',''
    q0=np.array([1085,500,30,28.]); up=1-(1-min(1,(t-35.18)/.52))**2.2; re_=sm(35.58,36.02,t); T0=36.10
    def arc(q): return HAW*(1-q)**2+np.array([HAM[0],HAM[1],0,27.])*2*q*(1-q)+HA2*q*q
    def Q_(q): P=arc(q); P[2]=mix(HAW[2],HA2[2],q); return P
    fr=max(0,min(1,(t-T0)/(CP1-T0)))**1.9; P_=(HAB*(1-up)+q0*up)*(1-re_)+HAW*re_+np.array([10,14,3,0])*sm(35.98,T0,t) if t<T0 else Q_(fr)+np.array([10,14,3,0])*(1-fr)
    if x>=0: b=chute(TEN-.02,TEN+.30,x); P_=P_+np.array([900*b,1200*b,9*math.exp(-9*x)*math.sin(44*x),0])
    H=f'translate({P_[0]:.2f} {P_[1]:.2f}) rotate({P_[2]:.2f}) scale({-P_[3]:.3f} {P_[3]:.3f})'; tn=''
    if fr>.05 and x<.10:
        e=1-max(0,x)/.10; O_=[]; I_=[]
        for i in range(20):
            q=max(0,fr-.42*(1-i/19)) if x<0 else mix(1-.42*e,1,i/19); Pq=Q_(q); r=math.radians(Pq[2]); F_=lambda a_,b: (Pq[0]+math.cos(r)*(-Pq[3]*a_)-math.sin(r)*Pq[3]*b,Pq[1]+math.sin(r)*(-Pq[3]*a_)+math.cos(r)*Pq[3]*b); O_.append(F_(16,-9)); I_.append(F_(15,mix(-9,11,i/19)))
        tn=chemin_(np.array(O_+I_[::-1]))
    return g(H,hache()),SU.fer(H,1),tn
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
TL7=63.93; TS0,TS1=64.00,64.62                                # une vraie chute : elle part, elle file, elle s'arrête net
def plan26(t):
    K0=1+.05*TH.avance(TG2,64.8,t,.3,.1); cam=HD*TH.avance(TS0,TS1,t,.86,.06); x0=t-TC26; se=(11*math.exp(-9*x0)*math.sin(62*x0),7*math.exp(-9*x0)*math.sin(51*x0)) if x0>0 else (0,0)
    P=rond(MIC,MRX,MRY); L_=chemin_(P); zo=lambda q: pose(540,620,K0,540,620,q); Q=lambda q: T_(se[0],se[1]-cam,zo(q)); cad=(lambda G: p(G(62),J8)+p(G(54),J3)+tr(G(44),J1,5)+p(G(20),J5)+p(G(9),J8))(lambda n: chemin_(np.array(MIC)+(P-np.array(MIC))*(1+np.array([n/MRX,n/MRY]))))
    verre=TOUTC(J1)+bandes7(min(t,64.6)); M,F=glace7(); dos=clip(L_,TOUTC(J6)+''.join(bloc(x,0,5,1000,J8,a=0) for x in range(240,900,84))); s=mur25_haut()+cad+dos; reste=[]; tomb=''; ml=p(L_,NN)
    for i,(C,c,H) in enumerate(M):
        R=random.Random(i+40); a=t-(TL7+.13*(1-(c[1]-90)/830)+R.uniform(0,.05))
        if a<=0: reste.append(H); continue
        k=min(1,a/.08); X=c[0]+(c[0]-540)*.22*a+R.uniform(-30,30)*a; Y=c[1]+5200*a*a; ro=(R.uniform(20,75) if c[0]>540 else -R.uniform(20,75))*a*(1+2*a)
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
    v=TH.avance(TS0,TS1,t,.86,.06); sv=math.sin(math.pi*v); push=1+.05*TH.avance(65.0,68.0,t,.3,.1); A=(polaire(C7,(560.,600.))-np.array([540,620]))*K0+np.array([540,620])+np.array(se); B=(polaire(PG27,C27)-np.array([540,640]))*push+np.array([540,640]); D_=lerp(A,B,v); an=math.radians(16*sv); c=D_.mean(0); D_=(D_-c)@np.array([[math.cos(an),math.sin(an)],[-math.sin(an),math.cos(an)]])*(1+.08*sv)+c+np.array([0,70*sv]); dm=chemin_(D_)
    xb=t-TS1; reb=-46*abs(math.sin(13*xb))*math.exp(-8*xb) if xb>0 else 0; D_=D_+np.array([0,reb]); dm=chemin_(D_)
    ch=lerp((CH_N7*7.6+np.array([540,662+3*math.sin(1.1*t)])-np.array([540,620]))*K0+np.array([540,620])+np.array(se),(CH_B*7.6+np.array([534,1566+4*math.sin(1.6*t)])-np.array([540,640]))*push+np.array([540,640]),sm(64.56,65.30,t))+np.array([0,70*sv+reb]); rs=250*sm(64.70,65.36,t); cc=((548-540)*push+540,(560-640)*push+640)
    ce=TOUTC(J1)+T_(*se,zo(bandes7(t,1250*sm(64.50,65.50,t)**1.3)))+(el(*cc,rs,rs,J0) if rs>1 else '')+pose(540,640,push,540,640,T_(-470*(1-sm(64.95,65.62,t)),0,D([(180,200),(420,200),(300,900),(120,900)],J2,.7)))+p(chemin_(ch),J8)
    ga=1-sm(64.40,64.62,t)
    if ga>0: gl=re.search(r"<g transform=\"scale\(1\.22\).*",reflet(63.),re.S).group(0); ce+=g('scale(1)',T_(se[0],se[1]+70*sv+reb,zo(g(f'translate(540 {662+3*math.sin(1.1*t):.1f}) scale(7.6)',gl))),ga)
    e_=1-sm(64.40,64.80,t); co=np.array([7.2,-12.7])*7.6+np.array([540,662+3*math.sin(1.1*t)])
    if e_>.01: ce+=''.join(el((co[0]-540)*K0+540+se[0],(co[1]-620)*K0+620+70*sv+reb+se[1],r*7.6*e_*K0,r*7.6*e_*K0,c_) for r,c_ in ((3.5,J0),(2.7,RD),(1.2,J8)))
    if v>0: s+=p(chemin_(D_+np.array([20,26])*v+np.array([22,30])*sv),J8,op=.55*min(1,v*8))+p(chemin_(D_+np.array([9,13])*v),J3)
    s+=clip(dm,ce)+(tr(dm,teinte(J8,J0,min(1,v*6)),mix(3.4,5,v)*sm(TC26+.05,TC26+.16,t)) if t>TC26+.05 else '')
    lu=Z((330,-20),(900,-20),(980,640),(760,1400),(200,1400),(120,700)); mu=Z((-900,1086),(-900,1082),(-60,760),(1140,300),(1980,-22),(1980,1086))+Z((-900,1084),(1980,1084),(1980,2600),(330,1400),(-60,1230),(-900,1090)); return [s,TOUTC(NN)+Q(mu+ml)+T_(0,HD-cam,clip(rect(-300,yb-HD+60,1400,1700),TOUTC(NN)+pose(540,640,push,540,640,lu)+m0))+p(dm,BL),PLEIN]
# ---- 27 → 28 → 29 : les cercles sortent de derrière l'éclat et s'écartent ; rien ne surgit, la lumière ne saute plus
TD28=67.12
_refait('plan28','acte4_fin.py',[("S([(260,1170),(570,1154),(760,1166),(800,1186),(560,1206),(270,1194)],J8)","OM29"),("if m>.02 else homme(yaw,5))","if m>.02 else debout28(yaw,t))"),
  ("w=TH.avance(70.02,71.0,t,.4,.45)","w=TH.avance(69.85,71.0,t,.45,.45)"),
  ("    if t<68.05: z=mix(.9,4.2,chute(67.44,68.02,t)); s+=el(*c,430*z*1.25,430*z*1.25,J2)+el(*c,430*z,430*z,J1)+el(*c,430*z,430*z,'url(#po)'); cl+=O(*c,430*z*1.25)\n",
   "    if t<68.25: s,cl,de=plan2627(min(t,68.0)); ec28=s; e=TH.avance(TD28,68.25,t,.45,.40); c28=lerp(np.array(C27),np.array(c),u); r1,r2=mix(215,620,e),mix(225,1150,e); s+=el(*c28,r2,r2,J2)+el(*c28,r1,r1,J1)+el(*c28,r1,r1,'url(#po)'); cl+=O(*c28,r2).replace(BL,NN)+O(*c28,r1)\n"),
  ("r=1.35*R0*hy4(67.40,67.95,t); s+=clip(D_,TOUTC(J1)+el(548,560,250,250,J0)+el(*c,r,r,RD)+p(chemin_(ch),J8))","r=1.35*R0*TH.avance(67.36,68.02,t,.4,.4); s+=clip(D_,TOUTC(J1)+clip(chemin_(np.array(PG(B).buffer(-7).exterior.coords)),ec28)+(el(*c28,r,r,RD) if r>1 else '')+p(chemin_(ch),J8))+(tr(D_,J0,5*(1-u)) if u<.98 else '')"),
  ("900*chute(67.50,67.98,t)","900*chute(67.58,68.10,t)"),
  ("J8,5*max(0,1-5*w)+.01) if u>=1 and w<.2","J8,5*max(0,1-5*w)*sm(68.12,68.6,t)+.01) if u>=1 and w<.2"),
  ("a=hy4(70.12,71.0,t); r=S29[1]*a","a=TH.avance(69.98,71.0,t,.45,.45); r=S29[1]*a"),
  ("O(*c,mix(620,350,min(1,w*1.6)))","O(*c,mix(620,342,sm(.50,1,w)))"),("O(*c,mix(1000,520,w))","O(*c,mix(1150,520,sm(.25,1,w)))"),("+(PLEIN if w<.4 else '')","")],globals())
_f4=fin4
def fin4(t): return plan26(t) if t<65.66 else plan28(t) if TD28<=t<67.43 else _f4(t)
