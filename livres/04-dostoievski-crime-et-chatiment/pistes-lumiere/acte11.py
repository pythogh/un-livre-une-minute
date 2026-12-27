# ================================================================ retouches du 27 décembre, 2 h 03 (lu en dernier par acte3_anim.py)
# ---- 20 : le rouble est un seul objet : un rebord en relief tout autour de la face, une tranche lisse finement striée, éclairée comme la face
from rouble import revers as _rev
EP20=17.
_FACE=None
def face20():
    global _FACE
    if _FACE is None: _FACE=el(0,0,100,100,J2)+el(-1.2,-1.6,97.5,97.5,J0)+el(0,0,91.5,91.5,J3)+el(1.3,1.8,90.5,90.5,J1)+g('scale(.93)',clip(chemin_(rond((0,0),96)),_rev()))
    return _FACE
def rouble3(x,sol,r,lacet,tangage,roule):
    a,b=math.radians(lacet),math.radians(tangage); u=np.array([math.cos(a),math.sin(a)*math.sin(b)]); v=np.array([0,math.cos(b)]); n=np.array([-abs(math.sin(a)),-math.cos(a)*math.sin(b)])*EP20; N=180
    q=np.linspace(0,2*math.pi,N+1); F=np.outer(np.cos(q),u)*r+np.outer(np.sin(q),v)*r; A=F-n; H=PG(F).union(PG(A)).convex_hull; dy=sol-H.bounds[3]; hu=np.array(H.exterior.coords)+[x,dy]; F=F+[x,dy]; A=A+[x,dy]
    s=p(chemin_(np.array(PG(hu).buffer(2.4).exterior.coords)),J8)+p(chemin_(hu),J3)
    for i in range(N):                                           # la tranche : un petit pan par strie ; le haut prend la lumière, le bas est dans l'ombre
        t_=(q[i]+q[i+1])/2; e=F[i+1]-F[i]
        if e[0]*(-n[1])-e[1]*(-n[0])<=0: h=math.sin(t_); c=(J1,J2) if h<-.55 else (J2,J3) if h<.25 else (J3,J4) if h<.75 else (J4,J5); s+=D([tuple(F[i]),tuple(F[i+1]+(F[i+1]-F[i])*.15),tuple(A[i+1]+(A[i+1]-A[i])*.15),tuple(A[i])],c[i%2])
    s+=p(chemin_(F),'none',1).replace('/>',f' stroke="{J8}" stroke-width="1.6"/>') if False else tr(chemin_(F[:-1]),J5,2.2)
    c,d=math.cos(math.radians(roule)),math.sin(math.radians(roule)); M=(u*c+v*d,-u*d+v*c); k=r/100
    return s+g(f'matrix({M[0][0]*k:.5f} {M[0][1]*k:.5f} {M[1][0]*k:.5f} {M[1][1]*k:.5f} {x:.2f} {dy:.2f})',face20()),p(chemin_(np.array(PG(hu).buffer(6).exterior.coords)),BL)
# ---- 17 : une seule lumière sur le plancher, du fil sous la porte à la porte grande ouverte ; l'ombre du battant glisse avec lui
TL0,TL1=37.66,38.92
def liz_pos(t):
    """Elle ouvre, entre d'un pas, s'arrête ; elle ne tremble pas. À 39,45 s elle voit : elle se redresse, le panier se balance une fois."""
    u=1-(1-min(1,max(0,(t-TL0)/1.5)))**1.7; w=max(0,t-39.45); return mix(560,548,u),.7*(1-u)*math.sin(2*math.pi*1.2*(t-TL0))-1.6*sm(39.45,39.85,t),4*math.exp(-1.7*max(0,t-38.4))*math.sin(4.2*(t-TL0))*sm(37.7,38.3,t)+6.5*math.exp(-1.5*w)*math.sin(4.6*w),0
_hem=[a for a,b in contour_liz()[0] if b>-4]; HEM=(min(_hem)*4*.97,max(_hem)*4*.97)
FL1=PG([(DX0,DY1),(DX1,DY1),(DX1+89,1010),(DX0-88,1010)]); FL2=PG([(DX0-30,DY1),(DX1+30,DY1),(DX1+229,1400),(DX0-228,1400)]); YC=DY1-210
_cg=lambda G: ''.join(chemin_(np.array(q.exterior.coords)) for q in getattr(G,'geoms',[G]) if q.geom_type=='Polygon' and q.area>2)
batt=lambda vb: p(poly(vb[:4]),BL)+p(poly([vb[1],(vb[4][0],vb[1][1]),vb[4],vb[2]]),BL)      # le battant, d'une seule teinte
def piece16(t):
    o=sm(TL0,TL1,t); nu=sm(NU0,NU1,t); y=mix(-1700,2700,nu); bt,vb,xe=battant(o); s=cl=de=''; N=chemin_(np.array([(-1500,-3000),(2600,-3000),(2600,y-650),(-1500,y+650)]))
    if nu<1: s+=piece_(1)+bt; cl+=PLEIN+OMBR; de+=PLEIN
    if nu<=0: return s,cl,de
    Ex,Ey=vb[2]; ray=lambda Y: 540+(Ex-540)*(Y-YC)/(Ey-YC); G_=PG([(-4000,DY1-1),(ray(DY1-1),DY1-1),(ray(1500),1500),(-4000,1500)]).buffer(0); Dr=PG([(ray(DY1-1),DY1-1),(4000,DY1-1),(4000,1500),(ray(1500),1500)]).buffer(0)
    w=sm(.45,1,o); o1,o2=FL1.intersection(G_),FL2.intersection(G_); f1=FL1.intersection(Dr).intersection(PG([(DX0,DY1),(DX1,DY1),ef(DX1,1400),ef(DX0,1400)])); f2=FL2.intersection(Dr).intersection(PG([(-900,DY1-1),(2000,DY1-1),(2000,1190),(-900,1190)])); ou=PG([(DX0,DY1),(DX1,DY1),ef(DX1,1400),ef(DX0,1400)])
    n=piece_(0); c1=entree_(False); sol=_cg(unary_union([o1,o2.intersection(ou),f1,f2.intersection(ou)]).buffer(.6)); n+=clip(sol,c1); m1=p(_cg(o1),BL)+p(_cg(f1),BL); m2=(p(_cg(o2),BL) if o2.area>2 else '')+p(_cg(f2),BL)
    x,an,bp,dy=liz_pos(t); (a,a2),(b,b2)=pieds16(t); h0,h1=x+HEM[0],x+HEM[1]; m_=(h0+h1)/2; q=sm(.0,.30,o); B=sorted([(a,a2),(b,b2)]); B=[(mix(B[0][0],h0,q),mix(B[0][1],m_+1,q)),(mix(B[1][0],m_-1,q),mix(B[1][1],h1,q))]
    if o<1:                                                      # derrière le battant : ses pieds ; la robe les rejoint quand la porte s'ouvre
        n+=clip(_cg(Dr.intersection(ou)) or 'M0 0Z',''.join(D([(i,DY1-1),(j,DY1-1),ef(j,1400),ef(i,1400)],J8,.93) for i,j in ((max(DX0,i),min(DX1,j)) for i,j in B) if j>i))
    if o>.004:
        n+=clip(poly([(DX0,DY0),(DX1,DY0),(DX1,DY1),(DX0,DY1)]),c1)+clip(_cg(G_.intersection(ou)) or 'M0 0Z',ombre_liz(x,4.0))+clip(rect(DX0,DY0,max(DX0+1,min(DX1,Ex)),DY1+20),g(f'translate({x:.1f} 886) skewX({-an:.2f}) scale(4)',liz3(bp)))
        m1+=Z((DX0,DY0),(DX1,DY0),(DX1,DY1),(DX0,DY1))+p(poly(vb[:4]),NN); m2+=Z((DX0-30*w,DY0-30*w),(DX1+30*w,DY0-30*w),(DX1+30*w,DY1),(DX0-30*w,DY1))
    m2+=batt(vb); n+=bt
    if o<.05: h=11*(1-o/.05); n+=bloc(DX0,DY1-h,DX1-DX0,h+1,J0,a=0)+''.join(bloc(max(i,DX0),DY1-h-1,max(0,min(j,DX1)-max(i,DX0)),h+2,J8,a=0) for i,j in B if min(j,DX1)>max(i,DX0)); m1+=bloc(DX0,DY1-h,DX1-DX0,h+1,BL,a=0)
    H=hache3(t)
    if H: n+=g(H,hache()); m1+=SU.fer(H,1); m2+=SU.fer(H)
    if nu>=1: return n,m1,m2
    return s+clip(N,n),cl+clip(N,TOUTC(NN)+m1),de+clip(N,TOUTC(NN)+m2)
def chambre3(t):
    if t>=40.10: return frappe3(t)
    pu=pu4(t); inv=lambda q: g(f'translate(540 560) scale({1/pu:.6f}) translate(-540 -560)',q); return [inv(zoA(t,avance4(t,q))) if i==0 else TOUTC(NN)+inv(zoA(t,avance4(t,q))) for i,q in enumerate(piece16(t))]
# ---- 18 : plus de tremblement : quand la hache se lève, elle a un seul mouvement de recul, tout le buste, et le panier suit avec un temps de retard
_refait('frappe3','acte3_retouches.py',[("g(f'translate({lx-26*peur:.1f} 884) rotate({an-5*peur+.5*peur*math.sin(38*t):.2f}) scale(4)',liz3(bp+6*peur*math.sin(17*t)))","g(f'translate({lx:.1f} 886) skewX({-an-5.2*peur:.2f}) scale(4)',liz3(bp-9*sm(40.28,40.62,t)+3*sm(40.60,40.90,t)))"),
  ("{lx-26-60*min(1,x/.05)-1300*y_*y_-160*y_:.1f} {884+500*y_*y_:.1f}","{lx-60*min(1,x/.05)-1300*y_*y_-160*y_:.1f} {886+500*y_*y_:.1f}"),("p(poly(vb),BL)","batt(vb)"),("peur=sm(40.20,40.55,t)","peur=TH.avance(40.18,40.72,t,.35,.6)"),("A1=np.array([1000,250,24,26.])","A1=np.array([1062,250,22,26.])")],globals())
