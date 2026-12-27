# ================================================================ retouches du 27 décembre, 1 h 44 (lu en dernier par acte3_anim.py)
# ---- 27 → 28 : le bord de l'éclat n'est plus redessiné par-dessus la fissure
_refait('plan28','acte4_fin.py',[("S([(260,1170),(570,1154),(760,1166),(800,1186),(560,1206),(270,1194)],J8)","OM29"),("if m>.02 else homme(yaw,5))","if m>.02 else debout28(yaw,t))"),
  ("w=TH.avance(70.02,71.0,t,.4,.45)","w=TH.avance(69.85,71.0,t,.45,.45)"),
  ("    if t<68.05: z=mix(.9,4.2,chute(67.44,68.02,t)); s+=el(*c,430*z*1.25,430*z*1.25,J2)+el(*c,430*z,430*z,J1)+el(*c,430*z,430*z,'url(#po)'); cl+=O(*c,430*z*1.25)\n",
   "    if t<68.25: s,cl,de=plan2627(min(t,68.0)); ec28=s; e=TH.avance(TD28,68.25,t,.45,.40); c28=lerp(np.array(C27),np.array(c),u); r1,r2=mix(215,620,e),mix(225,1150,e); s+=el(*c28,r2,r2,J2)+el(*c28,r1,r1,J1)+el(*c28,r1,r1,'url(#po)'); cl+=O(*c28,r2).replace(BL,NN)+O(*c28,r1)\n"),
  ("r=1.35*R0*hy4(67.40,67.95,t); s+=clip(D_,TOUTC(J1)+el(548,560,250,250,J0)+el(*c,r,r,RD)+p(chemin_(ch),J8))","r=1.35*R0*TH.avance(67.36,68.02,t,.4,.4); ch0=chemin_(np.array(PG(ch-np.array([0,900*chute(67.58,68.10,t)])).buffer(0).buffer(7).exterior.coords)); s+=p(D_,J1)+clip(chemin_(np.array(PG(B).buffer(3).exterior.coords)),ec28+(p(ch0,J1) if t>67.58 else ''))+clip(D_,(el(*c28,r,r,RD) if r>1 else '')+(p(chemin_(ch),J8) if t>67.58 else clip(ch0,ec28) if r>1 else ''))"),
  ("900*chute(67.50,67.98,t)","900*chute(67.58,68.10,t)"),
  ("J8,5*max(0,1-5*w)+.01) if u>=1 and w<.2","J8,5*max(0,1-5*w)*sm(68.12,68.6,t)+.01) if u>=1 and w<.2"),
  ("a=hy4(70.12,71.0,t); r=S29[1]*a","a=TH.avance(69.98,71.0,t,.45,.45); r=S29[1]*a"),
  ("O(*c,mix(620,350,min(1,w*1.6)))","O(*c,mix(620,342,sm(.50,1,w)))"),("O(*c,mix(1000,520,w))","O(*c,mix(1150,520,sm(.25,1,w)))"),("+(PLEIN if w<.4 else '')","")],globals())
# ---- 20 : le rouble a une vraie épaisseur : une tranche cannelée, qu'on voit quand il roule et quand il se couche
EP20=24.
def rouble3(x,sol,r,lacet,tangage,roule):
    """Un cylindre : la face, la tranche, l'arrière. lacet : il est un peu de trois quarts ; tangage : il se couche ; il touche toujours le sol."""
    a,b=math.radians(lacet),math.radians(tangage); u=np.array([math.cos(a),math.sin(a)*math.sin(b)]); v=np.array([0,math.cos(b)]); n=np.array([math.sin(a),-math.cos(a)*math.sin(b)])*EP20      # n : de l'arrière vers la face
    n=np.array([-abs(n[0]),n[1]]); q=np.linspace(0,2*math.pi,121)[:-1]; F=np.outer(np.cos(q),u)*r+np.outer(np.sin(q),v)*r; A=F-n; H=PG(F).union(PG(A)).convex_hull; dy=sol-H.bounds[3]; hu=np.array(H.exterior.coords)+[x,dy]; F=F+[x,dy]; A=A+[x,dy]
    s=p(chemin_(np.array(PG(hu).buffer(2.2).exterior.coords)),J8)+p(chemin_(hu),J4); vis=PG(F).buffer(-.5)
    for i in range(0,120,2):
        if not vis.contains(Point5(*(A[i]))): s+=tr(f'M{F[i][0]:.1f} {F[i][1]:.1f}L{A[i][0]:.1f} {A[i][1]:.1f}',J2 if i%4 else J1,2.1)
    c,d=math.cos(math.radians(roule)),math.sin(math.radians(roule)); M=(u*c+v*d,-u*d+v*c); return s+g(f'matrix({M[0][0]:.5f} {M[0][1]:.5f} {M[1][0]:.5f} {M[1][1]:.5f} {x:.2f} {dy:.2f})',piece(1,0,0,r)),p(chemin_(np.array(PG(hu).buffer(6).exterior.coords)),BL)
from rouble import piece
def piece20(t):
    if t>AA.T_ROC+.02: return '',''
    u=min(1,max(0,(t-43.05)/1.0)); x=1260-690*(1-(1-u)**1.9); r=AA.RP2; ch=min(1,max(0,(t-43.98)/.52)); v=8*math.sin(17*(t-43.75))*sm(43.75,43.95,t)*(1-sm(44.05,44.25,t)); s,l=rouble3(x,1252,r,33-13*ch+v,68*ch**1.8+4,-math.degrees((1260-x)/r)); return el(x+14,1252,r*(.95+.15*ch),12,J8,op=.7)+s,l
AA.piece20=piece20
# ---- 14 → 15 : elle entrouvre, elle avance la tête, elle cherche qui est là ; elle ne voit rien venir : la hache n'est à l'image que pendant le coup
def vieille14f(t_):
    t=TREEL[0]
    if t>=CP1: return vieille14e(t_)
    av=TH.avance(34.95,36.25,t,.4,.4); re=.6*math.sin(2.6*t); return T_(62+16*av,-6*av,g(f'rotate({-3.0*sm(34.75,35.15,t)+2.2*(1-sm(34.45,34.8,t))-1.6*av+re*.5:.2f} 420 1236)',au(444,268+138*5.9,5.9,usuriere_(-90,34))+D([(322,1030),(520,1030),(520,1236),(296,1236),(313,1090)],J8)))
AA.vieille14=vieille14f; vieille14=vieille14f
T15=36.07
def hache15(t):
    x=t-CP1
    if t<T15 or x>TEN+.34: return '','',''
    W0=np.array([1740,360,24,28.])
    def Q_(q): P=W0*(1-q)**2+np.array([1090,20,0,27.5])*2*q*(1-q)+HA2*q*q; P[2]=mix(W0[2],HA2[2],q); return P
    fr=max(0,min(1,(t-T15)/(CP1-T15)))**1.45; P_=Q_(fr)
    if x>=0: b=chute(TEN-.02,TEN+.30,x); P_=P_+np.array([900*b,1200*b,9*math.exp(-9*x)*math.sin(44*x),0])
    H=f'translate({P_[0]:.2f} {P_[1]:.2f}) rotate({P_[2]:.2f}) scale({-P_[3]:.3f} {P_[3]:.3f})'; tn=''
    if fr>.05 and x<.10:
        e=1-max(0,x)/.10; O_=[]; I_=[]
        for i in range(20):
            q=max(0,fr-.42*(1-i/19)) if x<0 else mix(1-.42*e,1,i/19); Pq=Q_(q); r=math.radians(Pq[2]); F_=lambda a_,b: (Pq[0]+math.cos(r)*(-Pq[3]*a_)-math.sin(r)*Pq[3]*b,Pq[1]+math.sin(r)*(-Pq[3]*a_)+math.cos(r)*Pq[3]*b); O_.append(F_(16,-9)); I_.append(F_(15,mix(-9,11,i/19)))
        tn=chemin_(np.array(O_+I_[::-1]))
    return g(H,hache()),SU.fer(H,1),tn
