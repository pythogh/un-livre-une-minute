# ================================================================ retouches du 26 décembre, 21 h 25 (lu par acte3_anim.py)
def pu4(t): return math.exp(.042*max(0,min(t,41.5)-CP1))
def avance4(t,q): return pose(540,560,pu4(t),540,560,q)         # la caméra continue d'avancer, du premier coup au second
# ---- 10 → 12 : le manteau s'ouvre d'un seul mouvement ; ses tulipes descendent sur le tapis
TV0,TV1=28.16,31.40; OV0,OV1=28.20,30.30; PL0,PL1=30.12,31.12
def k_manteau(t):
    w=TH.avance(TH.T10,TH.T11,t,.4,.38); k=TH.K9*(TH.KF/TH.K9)**w; q_=(k-TH.K9)/(TH.KF-TH.K9); return k*math.exp(.10*max(0,t-28.05)+.05*max(0,t-29.4)),mix(TH.X9,540,q_)
def feuille_rouge(t,c):
    """Un seul morceau d'étoffe : à plat dans le manteau, puis il se plie, rang de tulipes après rang de tulipes, et ce sont les marches. Renvoie (dessin, contour)."""
    ks=math.exp(.16*(t-28.2)); px=c.pol; R_=[]
    for i in range(-1,NM_+1):
        u=sm(PL0+.018*(NM_-i),PL1-.10+.010*(NM_-i),t); z=Z0+i*GI; h=i*HA; d=max(.20,z-c.z); s_=FO/d; yb=640-FO*(h-c.h)/d; yt=640-FO*(h+HA-c.h)/d; fy=lambda y: 700+(y-700)*ks
        yb0,yt0=fy(1560-i*118),fy(1560-i*118-88); R_.append((u,mix(540,c.vx,u),mix(1500,.62*s_,u**.8),mix(yb0,yb,u),mix(yt0,yt,u),mix(158*ks,PAS_M*s_,u),mix(3.0*ks,HA*.60*s_/31,u)))
    s=''; ct=''; fin_=c(0,HF,ZP); kz=FO/(ZP-c.z); n=len(R_)
    for i in range(n-1,-1,-1):
        u,cx,w,yb,yt,pas,kt=R_[i]
        if i==n-1: q=[(cx-w,yb),(cx+w,yb),(mix(cx+w,c.vx+.62*kz,u),mix(-900,fin_[1],u)),(mix(cx-w,c.vx-.62*kz,u),mix(-900,fin_[1],u))]; s+=D(q,RD); ct+=poly(q); continue
        u2,cx2,w2,yb2,*_=R_[i+1]; q=[(cx-w,yt),(cx+w,yt),(cx2+w2,yb2),(cx2-w2,yb2)]; r=[(cx-w,yb),(cx+w,yb),(cx+w,yt),(cx-w,yt)]; s+=D([(a,b+1.2*(1 if k<2 else -1)) for k,(a,b) in enumerate(q)],RD)+D(r,teinte(RD,RS,u)); ct+=poly(q)+poly(r)
        if yb>-80 and yt<1440: s+=clip(poly(r) if u>.02 else rect(-20,-900,1100,2400),''.join(tulipe(cx+(j+.5)*pas,mix(yt+.60*(yb-yt),yb-.40*(yb-yt),u),kt,teinte(RS,TUL_M,u)) for j in range(-4,4) if -60<cx+(j+.5)*pas<1140))
        if u>.001:                                                # le nez de marche : il naît sans épaisseur et finit exactement là où l'escalier le dessine (marches_)
            dn=max(.2,Z0+(i-1)*GI-c.z); e=FO/max(.195,dn-.005); de_=e-FO/dn; ym=yt-u*(i*HA-c.h)*de_; wm=w+u*.62*de_; e*=u
            s+=D([(cx-wm,ym-.002*e),(cx+wm,ym-.002*e),(cx+wm,ym+.022*e),(cx-wm,ym+.022*e)],J1 if i-1<7 else J2)
    return s,ct
def bord4(t,sg):
    """Le bord du manteau : une seule courbe, du col jusqu'en bas ; elle s'écarte sans jamais s'arrêter."""
    o=2.35*max(0,(t-OV0)/(OV1-OV0))**1.55; ys=np.linspace(-120,1480,44); f=(ys+120)/1600; G=470*(1-np.exp(-3.4*f))*(.25+.75*f**.55)*o+max(0,o-.9)*520; x=540+sg*G+2.2*np.sin(ys/210+1.1)*min(1,8*o); return np.c_[x,ys]
def manteau4(t):
    c=C12(t); red,ct=feuille_rouge(t,c); rr=mix(0,1,sm(PL0,PL1,t)); ro=lambda q: g(f'rotate({c.r*rr:.3f} 560 700)',q); u=sm(PL0,PL1,t); s=cl=de=''
    if u>0: E=escalier(t); s,cl,de=E[0],E[1],E[2]
    s+=ro(red); T=ct; lum=mix(0,2400,sm(29.3,30.2,t)); cl+=ro(clip(T,PLEIN+Z((-900,1500+lum),(2000,640+lum),(2000,4600),(-900,4600)).replace(BL,NN)))if u<=0 else ro(clip(T,PLEIN)); de+=ro(clip(T,PLEIN))
    if u>0 and t>30.70: om=c.rot(AA.ombre12(c,t)); s+=clip_r(ro,T,om)
    if t<OV1+.35:
        L,Rr=bord4(t,-1),bord4(t,1); kk,_=k_manteau(t); K=kk/TH.KF; o=max(0,(t-OV0)/(OV1-OV0))
        # la hache, pendue à son anneau ; il la prend
        ht=1750*chute(29.86,30.34,t); a0=2.4*math.sin(2.3*(t-28.4))*math.exp(-.35*max(0,t-28.4)); K2=math.exp(.16*(t-28.6)); de_=sm(29.92,30.2,t); ax=lambda q: g(f'translate(458 700) scale({K2:.4f}) translate(-540 -700) rotate({a0:.3f} 540 -40)',q)
        if ht<1700: an=f'M534 -60C{mix(500,520,de_):.0f} 200 {mix(470,512,de_):.0f} 340 {mix(474,508,de_):.0f} {mix(470,400,de_):.0f}Q{mix(484,530,de_):.0f} {mix(540,456,de_):.0f} {mix(526,552,de_):.0f} {mix(486,400,de_):.0f}C{mix(552,560,de_):.0f} 360 556 200 548 -60'; s+=ax(tr(an,J8,15)+tr(an,J1,6)+T_(.30*ht,ht,g(f'rotate({ht*.010:.2f} 520 482)','' .join((g('translate(504 486) rotate(5) scale(15.4)',S(SU.OH,J8,.0)),g('translate(500 482) rotate(5) scale(15.4)',hache())))))); cl+=ax(T_(.30*ht,ht,g('translate(500 482) rotate(5) scale(15.4)',SU.fer('scale(1)',1))))
        for sg,P in ((-1,L),(1,Rr)):
            out=np.array([(540+sg*2600,-120),(540+sg*2600,1480)]); pan=chemin_(np.r_[P,out[::-1]]); nx=np.array([-sg,0.]); ep=min(1,6*o)
            om=chemin_(np.r_[P,(P+nx*34*ep)[::-1]]); s+=p(om,J8,op=.42)+p(pan,J8); rv=P-nx*0; w=26*ep
            s+=''.join(p(chemin_(np.r_[P-nx*a,(P-nx*(a+b))[::-1]]),J7) for a,b in ((150,26),(330,44),(560,30)))
            if sg>0:
                s+=''.join(trait(*(P[i]-nx*64),*(P[i+1]-nx*64),2.6,J5) for i in range(0,len(P)-1,2))
                for y_ in TH.BOUT:
                    yb=700+(y_+62)*kk; xb=float(np.interp(yb,P[:,1],P[:,0]))+3.3*kk
                    if -60<yb<1420 and xb<1200: r_=31*K; s+=el(xb+4,yb+5,r_+1,r_+1,J8)+el(xb,yb,r_,r_,J3)+el(xb,yb,r_*.68,r_*.68,'none',J5,4.2)+''.join(el(xb+a*7,yb+b*7,3.6,3.6,J8) for a in (-1,1) for b in (-1,1)); de+=O(xb,yb,r_+2)
            s+=tr(chemin_(P).replace('Z',''),J2,7 if sg>0 or o>0 else 7); de+=tr(chemin_(P).replace('Z',''),BL,9); cl+=p(pan,NN)+''
        de=de if u>0 else de
    X_=k_manteau(t)[1]-540; return [TOUTC(J8)+T_(X_,0,s),TOUTC(NN)+T_(X_,0,cl),TOUTC(NN)+T_(X_,0,de)]
def clip_r(ro,T,q): return ro(clip(T,g(f'rotate({-1:.0f})',''))) if False else q
# ---- les chocs : pas de traits ; les tulipes du mur se décrochent, leurs pétales sautent
PETALE=[(0,-15,1),(8,-6),(7,6),(0,14,1),(-7,6),(-8,-6)]
def petales(t,t0,X,Y,n=20,g0=1.,seed=3):
    x=t-t0
    if not 0<=x<1.25: return ''
    R=random.Random(seed); s=''
    for i in range(n):
        a=2*math.pi*(i+R.uniform(-.35,.35))/n; v=R.uniform(520,1250)*g0; fr=(1-math.exp(-4.2*x))/4.2; px=X+math.cos(a)*(40+v*fr*1.25)+26*math.sin(7*x+i); py=Y+math.sin(a)*(40+v*fr*1.25)-120*fr+760*x*x; k=R.uniform(1.9,3.9)*min(1,.35+x/.06*.65); ro=R.uniform(0,360)+R.uniform(-520,520)*x; pl=abs(math.cos(5.5*x+i))*.75+.25; c=(J1,RD,J0,RD,J2)[i%5]
        s+=g(f'translate({px:.1f} {py:.1f}) rotate({ro:.1f}) scale({k*pl:.3f} {k:.3f})',S(PETALE,J8,1).replace('/>',' transform="translate(1.6 2)"/>')+S(PETALE,c)+tr('M0 11V-5',J8 if c!=J0 else J3,1))
    return s
def maillons(t,X,Y):
    x=t-CP1
    if not 0<=x<1.: return ''
    R=random.Random(12); s=''
    for i in range(9): a=-math.pi*(i+.5)/9+R.uniform(-.2,.2); v=R.uniform(420,900); s+=g(f'translate({X+math.cos(a)*v*x*1.5:.1f} {Y+math.sin(a)*v*x*1.5+1500*x*x:.1f}) rotate({R.uniform(0,180)+700*x:.0f}) scale({abs(math.cos(9*x+i))*.7+.3:.2f} 1)',el(0,0,22,34,'none',J8,17)+el(0,0,22,34,'none',J2,10))
    return s
def eclats(t): return petales(t,IMP18,540,560,24,1.15,5)
def eclats2(t): return petales(t,CP1,540,800,18,.95,9)+maillons(t,540,720)
# ---- 20 : plus d'herbe
def herbe20(t):
    R=random.Random(8); s=S([(-20,1268,1),(240,1262),(560,1280),(880,1262),(1100,1270,1),(1100,1420,1),(-20,1420,1)],J8); L=[R.uniform(232,350) for _ in range(38)]+[R.uniform(752,900) for _ in range(44)]+[R.uniform(340,780) for _ in range(46)]
    for i,x in enumerate(L):
        bo=x<350 or x>752; h=R.uniform(70,235) if bo else R.uniform(34,130); d=R.uniform(-46,50); c=J8 if R.random()<.55 else J3 if R.random()<.7 else J2; t0=44.62+.75*R.random(); q=min(1,max(0,(t-t0)/.95)); k=1-(1-q)**2.4; wd=R.uniform(3,6.5)
        if k>.02: y=1280; w=(4+h*.045)*math.sin(1.7*t+i*.7)*k; hh=h*k; s+=p(f'M{x-wd:.1f} {y}Q{x+d*.2:.1f} {y-hh*.6:.1f} {x+d*k+w:.1f} {y-hh:.1f}Q{x+d*.2+wd:.1f} {y-hh*.55:.1f} {x+wd:.1f} {y}Z',c)
    return s
AA.herbe20=herbe20
# ---- 23 → 24 : la fumée du juge s'enroule toute seule, comme une fougère ; elle se referme : c'est la lune ; puis elle s'ouvre
def fumee4(t,x0,y0):
    """La ligne de fumée : on ne déplace rien, sa courbure augmente. Renvoie (points, demi-largeurs)."""
    N=260; v=sm(52.35,54.05,t); qu=sm(53.35,54.25,t); sv=np.linspace(0,1,N); Lg=mix(760,1500,v); ro=np.clip((sv-.34)/.66,0,1); th=-math.pi/2+(1-v)*(.42*np.sin(9.0*sv-2.4*t)+.26*np.sin(17*sv-3.5*t+1)*sv)+v*(.55*np.sin(3.2*sv-1.3*t)*(1-ro)+ro*2*math.pi*1.85+.30*np.sin(6*sv-2*t)*(1-ro)*(1-v)); dx,dy=np.cos(th),np.sin(th)
    P=np.c_[np.cumsum(dx),np.cumsum(dy)]*Lg/N+np.array([x0,y0]); w=(3.5+22*sv)*(1-.35*v)+0*sv; return P,w,qu
def fumee_t(t,x0,y0,L_=None):
    k,ly=cam24(t); lx,ly_=OX+(LUX-OX)*k,OY+(ly-OY)*k; Rl=LR*k; P,w,qu=fumee4(t,x0,y0); i0=int(.34*len(P)); boucle=P[i0+int(.20*len(P)):]; cb=boucle.mean(0); rb=np.hypot(*(boucle-cb).T).mean(); a=sm(53.15,54.35,t); C=np.array([lx,ly_]); q=(P-cb)*(mix(1,(Rl*.70)/max(20,rb),a))+cb+(C-cb)*a
    q=P*(1-a)+q*a if False else np.array([P[j]*(1-min(1,max(0,(j/len(P)-.0)/.34)))+q[j]*min(1,max(0,(j/len(P))/.34)) for j in range(len(P))]); de=int(min(.36,.40*sm(53.45,54.10,t))*len(P)); w=w*mix(1,1.0,a)+Rl*.36*sm(53.75,54.40,t)*(np.arange(len(P))>de); return q[de:],w[de:],C,Rl
def ruban4(P,w):
    d=np.gradient(P,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.maximum(1e-6,np.hypot(*d.T))[:,None]; G=[]
    for i in range(0,len(P)-6,5): G.append(PG(np.r_[P[i:i+7]+n[i:i+7]*w[i:i+7,None],(P[i:i+7]-n[i:i+7]*w[i:i+7,None])[::-1]]).buffer(1.0))
    G.append(PG(rond(P[-1],max(2,w[-1]),n=40))); return unary_union(G)
def _ch(G): return ''.join(chemin_(np.array(q.exterior.coords))+''.join(chemin_(np.array(i.coords)) for i in q.interiors) for q in getattr(G,'geoms',[G]) if not q.is_empty)
_f22=fumee22
def fumee22(t,x0,y0,k=1.): return '' if t>=52.30 else _f22_4(t,x0,y0)
def _f22_4(t,x0,y0): P,w,_=fumee4(t,x0,y0); return p(_ch(ruban4(P,w)),J0,op=.94)
TF0,TF1=54.42,55.62
def plan2223(t):
    q=scene22(t)
    if t<TD1: w=chute(TD0,TD1,t); C=np.array(CP); T=chemin_((CADRE22-C)*np.array([1+6*w,1+5*w])+C+np.array([(0,520*w),(0,-420*w),(0,0),(0,0)])); q=[TOUTC(J8)+clip(T,q[0]),TOUTC(NN)+clip(T,q[1]),TOUTC(NN)+clip(T,q[2])]
    if t>=52.30:
        P,L=juge_p(t); o=max(0,(t-TF0)/(TF1-TF0)); pts_,w,C,Rl=fumee_t(t,L[6][0]+3,L[6][1]-8)
        if o<=0:
            G=ruban4(pts_,w); pl=sm(54.05,54.42,t); G=G.union(PG(rond(C,Rl*pl,n=120))) if pl>.02 else G; G=G.buffer(4).buffer(-4); q[0]+=p(_ch(G),J0).replace('<path ','<path fill-rule="evenodd" ',1); q[1]+=p(_ch(G),BL).replace('<path ','<path fill-rule="evenodd" ',1); q[2]+=p(_ch(G),BL)
        else:                                                    # le voile de fumée s'écarte de la lune, de plus en plus vite ; derrière, la chambre de Sonia
            e=o**2.2*(.35+.65*o); an=np.linspace(0,2*math.pi,260,endpoint=False); f=lambda r,ph,am: np.c_[C[0]+r*(1+am*np.sin(3*an+1.7*t+ph)+am*.6*np.sin(5*an-2.3*t+2*ph)+am*.35*np.sin(9*an+3*t+ph))*np.cos(an),C[1]+r*1.08*(1+am*np.sin(3*an+1.7*t+ph)+am*.6*np.sin(5*an-2.3*t+2*ph)+am*.35*np.sin(9*an+3*t+ph))*np.sin(an)]
            r=Rl+1750*e; am=.055*min(1,6*o); ep=mix(6,170,min(1,e*3.2)); B=plan24(t); T=chemin_(f(r,0,am)); T2=chemin_(f(r+ep,.35,am*1.15)); T3=chemin_(f(r+ep*1.55,.8,am*1.3))
            v=lambda c_,op: p(T3,c_,op=op*.55)+p(T2,c_,op=op); q[0]+=p(T3,J1)+p(T2,J0); q[1]+=p(T3,BL); q[2]+=p(T3,BL); q=[q[i]+clip(T,B[i]) for i in range(3)]
    return q
def suite3(t):
    if t<TX1: return plan21(t)
    if t<TF1: return plan2223(t)
    if t<TG0: return plan24(t)
    if t<TG2: return plan2425(t)
    return plan25(t)
