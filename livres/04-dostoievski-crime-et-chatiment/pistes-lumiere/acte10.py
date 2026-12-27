# ================================================================ retouches du 27 décembre, 1 h 53 (lu en dernier par acte3_anim.py)
# ---- 16 → 17 : planche A : la nuit tombe sur la pièce ; un fil de lumière sous la porte, deux pieds viennent le couper ; la porte s'ouvre : c'est elle
def echarpe3(t): return ''                                       # plus de foulard, ni ici ni devant Lizaveta
TL0,TL1=37.68,38.34; NU0,NU1=CP1+TEN+.02,CP1+TEN+.44
_lp=liz_pos
def liz_pos(t):
    _,an,bp,dy=_lp(max(t,38.0)); u=1-(1-min(1,max(0,(t-TL0)/1.35)))**1.7; return mix(566,548,u),an,bp,0
def pieds16(t):
    """Les deux pieds, derrière la porte : elle arrive par la droite, un pas, puis l'autre."""
    a=800-150*sm(36.94,37.12,t)-148*sm(37.30,37.52,t); b=800-222*sm(37.10,37.32,t); return ((a,a+31),(b,b+31))
def piece16(t):
    o=sm(TL0,TL1,t); nu=sm(NU0,NU1,t); y=mix(-1700,2700,nu); bt,vb,xe=battant(o); s=cl=de=''; N=chemin_(np.array([(-1500,-3000),(2600,-3000),(2600,y-650),(-1500,y+650)]))
    if nu<1: s+=piece_(1)+bt; cl+=PLEIN+OMBR; de+=PLEIN
    if nu<=0: return s,cl,de
    f=lambda x,y_: (540+(x-540)*(1+(y_-DY1)/210*.62),y_); FI=DY1+300; n=piece_(0); xa=max(DX0,min(DX1,xe)); R=random.Random(16)
    li=lambda a,b: [(a,DY1),(b,DY1),f(b,FI),f(a,FI)]; m1=m2=''
    if xa<DX1-2:
        n+=D(li(xa,DX1),J1)+''.join(tr('M%.1f %.1fL%.1f %.1f'%(*f(x,DY1),*f(x,FI)),J3,3) for x in range(DX0+22,DX1,44) if x>xa)+''.join(trait(*f(x,DY1+q),*f(x,DY1+q+40),2.4,J3,R) for x,q in ((430,60),(476,180),(560,110),(604,220),(652,70)) if x>xa); m1+=p(poly(li(xa,DX1)),BL); m2+=p(poly([(DX0-70,DY1-20),(DX1+70,DY1-20),f(DX1+110,FI+110),f(DX0-110,FI+110)]),BL)
        for a,b in pieds16(t):
            a,b=max(a,xa),min(b,DX1)
            if b>a+1: q=[(a,DY1),(b,DY1),f(b+7,FI+2),f(a-7,FI+2)]; n+=D(q,J7); m1+=p(poly(q),NN)
    if o>.004: m1+=p(poly(vb[:4]),NN); m2=re.sub('XX','',m2)
    if o>.004:
        u=(xa-DX0)/(DX1-DX0); L=1400; ou=[(DX0,DY0),(xa,DY0),(xa,DY1),ef(xa,L),ef(DX0,L),(DX0,DY1)]; n+=clip(poly(ou),entree_(False)); FL=[(DX0,DY1),(xa,DY1),(xa+89*u,1010),(DX0-88,1010)]; x,an,bp,dy=liz_pos(t)
        n+=clip(poly(ou),ombre_liz(x,4.0))+clip(rect(DX0,DY0,xa,DY1+20),g(f'translate({x:.1f} 886) skewX({-an:.2f}) scale(4)',liz3(bp))); m1+=Z((DX0,DY0),(xa,DY0),(xa,DY1),(DX0,DY1))+Z(*FL); w=sm(0,.5,o); m2+=Z((DX0-30*w,DY0-30*w),(xa+30*w,DY0-30*w),(xa+30*w,DY1),(xa+229*u,1400),(DX0-228*u,1400),(DX0-30*w,DY1))
    m2+=p(poly(vb),BL); n+=bt; m1+=p(poly(vb[:4]),NN) if o>.004 else ''
    if o<.05: h=11*(1-o/.05); n+=bloc(xa,DY1-h,DX1-xa,h+1,J0,a=0)+''.join(bloc(max(a,xa),DY1-h-1,max(0,min(b,DX1)-max(a,xa)),h+3,J8,a=0) for a,b in pieds16(t) if min(b,DX1)>max(a,xa)); m1+=bloc(xa,DY1-h,DX1-xa,h+1,BL,a=0)
    H=hache3(t)
    if H: n+=g(H,hache()); m1+=SU.fer(H,1); m2+=SU.fer(H)
    if nu>=1: return n,m1,m2
    return s+clip(N,n),cl+clip(N,TOUTC(NN)+m1),de+clip(N,TOUTC(NN)+m2)
AA.fond15=lambda: ((_pc(1) if TREEL[0]<CP1 else piece_(1))+battant(0)[0]); fond15=AA.fond15
def ZA(t):                                                       # la caméra va jusqu'au bas de la porte, puis recule quand elle s'ouvre
    return TH.avance(36.70,37.52,t,.45,.35)*(1-TH.avance(37.48,39.30,t,.40,.50))
def entre3(t_):
    t=TREEL[0]; E=escalier(t_); z=sm(35.36,35.86,t_)
    if z<=0: return E
    c=C12(t_); a,b,c_,d=rect_porte(c); K=math.exp(z*math.log(3.2)); mx,my=(a+c_)/2,(b+d)/2; q=lambda s: pose(mix(mx,540,z),mix(my,640,z),K,mx,my,s); bd=lambda u,v: (mix(mx,540,z)+K*(u-mx),mix(my,640,z)+K*(v-my)); x0,y0=bd(a,b); x1,y1=bd(c_,d)
    F=mix(474,770,max(0,(leaf(t_)-.62)/.38)) if leaf(t_)>.62 else 288+186*leaf(t_)/.62; xf=x0+(x1-x0)*(F-20-286)/514; T=poly([(x0,y0),(xf,y0),(xf,y1),(x0,y1)]); pi=lambda s: pose(mix((x0+x1)/2,540,z),mix(y1-60,680,z),mix(.62,1,z),540,mix(1140,680,z),s); I=piece16(t)
    return q(E[0])+clip(T,pi(I[0])),q(E[1])+clip(T,TOUTC(NN)+pi(I[1])),q(E[2])+clip(T,TOUTC(NN)+pi(I[2]))
_refait('porte6','acte6.py',[("ec=petales(t,CP1,500,500,24,1.15,5)+maillons(t,470,620)","ec=T_(0,1500*chute(36.82,37.20,t),petales(t,CP1,500,500,24,1.15,5)+maillons(t,470,620)) if t<37.2 else ''")],globals())
zoA=lambda t,q,Y=872.: pose(540,Y-150*ZA(t),1+.78*ZA(t),540,Y,q)
def porte3(t): r=porte6(t); return [zoA(t,q) for q in r] if t>36.70 else r
_ch10=chambre3
def chambre3(t):
    if t>=39.90: return _ch10(t)
    pu=pu4(t); z=ZA(t); inv=lambda q: g(f'translate(540 560) scale({1/pu:.6f}) translate(-540 -560)',q); return [inv(zoA(t,avance4(t,q))) if i==0 else TOUTC(NN)+inv(zoA(t,avance4(t,q))) for i,q in enumerate(piece16(t))]
