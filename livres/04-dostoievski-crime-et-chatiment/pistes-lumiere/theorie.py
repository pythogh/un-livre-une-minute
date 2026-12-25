"""Crime et Châtiment, morceau 2 animé (plans 5 à 11), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
Trois grands mouvements, un seul à la fois :
5 → 7 : la caméra avance tout droit : le fleuve, sa maison, sa lucarne, et la gravure de l'Empereur qu'il a sous les yeux ; on y entre.
7 → 9 : elle recule tout droit : la même gravure est en gage chez l'usurière, sa boutique est derrière une fenêtre, la fenêtre est au-dessus du canal.
9 → 11 : elle avance vers lui, il se tourne vers nous, le fil d'ocre du manteau s'ouvre."""
import sys; ARG2=sys.argv[1:]; sys.argv=['x']
from ouverture import *
import ouverture as OU, melange as M
from suite import p6,p7,p8,p9,facade as immeuble,rue_,fin,bouton,cadre_,bataille,GRAV,X10,Y10,K10,R4,rouleau,usuriere_buste,boutique,hache
DEB,FIN2=11.1,30.86
def avance(a,b,t,r0,r1):
    """0 à 1 : départ doux (part r0 du temps), vitesse constante, arrivée douce (part r1)."""
    u=max(0.,min(1.,(t-a)/(b-a))); v=1/(1-r0/2-r1/2)
    return v*u*u/(2*r0) if u<r0 else 1-v*(1-u)**2/(2*r1) if u>1-r1 else v*(u-r0/2)
S_=lambda a,b,t: sort(a,b,t)
# ================================================ 5 → 7 : tout droit vers la gravure
FX2,FY2=505.,730.; T5,T7=11.05,20.0
Z50=.375/12*math.exp(math.log(14.536/(.375/12)))
def prof(t): return 14.536*math.exp(-math.log(14.536*12/.375)*avance(T5,T7,t,.13,.30))      # la distance à la gravure
def vers2(k,s): return pose(FX2,FY2,k,FX2,FY2,s)
@functools.lru_cache(None)
def couches6():
    p6(); return M.C['mur6'],M.C['table6']
@functools.lru_cache(None)
def planche7(): return p7()
def corbeaux(t,L,t0=0,v=(40,-6)):
    o=''
    for i,(x,y,k) in enumerate(L):
        b=math.cos(2*math.pi*(1.4+.17*i)*t+i*1.9); X=x+(t-t0)*v[0]; Y=y+(t-t0)*v[1]+5*math.sin(1.2*t+i*2); o+=tr(f'M{X-21*k:.1f} {Y-(3+9*b)*k:.1f}Q{X-9*k:.1f} {Y-(9+4*b)*k:.1f} {X:.1f} {Y:.1f}Q{X+9*k:.1f} {Y-(9+4*b)*k:.1f} {X+21*k:.1f} {Y-(3+9*b)*k:.1f}',J8,3.6)
    return o
def dedans7(t,grand): return (planche7() if grand else bataille())+corbeaux(t,((520,250,1.1),(440,310,.85),(610,170,.75),(900,300,.8)),18.6,(34,-7))
def lui6(t):
    """Il entre dans sa chambre, s'assied à sa table, se penche : seulement son buste."""
    a,b=12.7,13.75; u=max(0,min(1,(t-a)/(b-a))); x=-150+468*(u*1.25-.25*u**4 if u<1 else 1); x=min(x,318); m=1-S_(b-.3,b+.1,t); w=S_(b-.2,b+.75,t); n=.6*math.sin(1.7*t)
    return au(x,1010+76*6.2,6.2,homme(90,4,cycle=((x+150)/6.2/82)%1,m=m,tete=6+11*w+n,torse=12+30*w))
def chambre6(zc,t,n):
    """La chambre par la lucarne : le mur, puis lui et sa table, plus près de nous, qui passent sur les côtés."""
    c=.375/zc; near=.295/(zc-.08) if zc>.085 else 99.; mur,table=couches6(); grand=c/12>.055
    q=c*GRAV[2]; X=FX2+(GRAV[0]-FX2)*c; Y=FY2+(GRAV[1]-FY2)*c; gr=lambda s: pose(X,Y,q,540,680,s)
    if n==0: return vers2(c,TOUT(J8)+el(712,404,1500,1500,J6)+mur if c<1.02 else mur)+(gr(cadre_(dedans7(t,1))) if grand else '')+(vers2(near,lui6(t)+table+bloc(-900,1080,900,900,J8,a=0)+bloc(1100,1080,900,900,J8,a=0)) if near<9 else '')
    # la lumière : la lampe remplit la fenêtre de loin ; en entrant, on voit que le reste est dans l'ombre
    r=mix(216,1500,S_(.32,1.15,zc)); s=vers2(c,(O(712,404,r)+Z((602,540),(822,540),(822,1019),(602,1019)) if n==1 else O(712,404,max(640,r*1.3))+Z((-20,978),(1100,978),(1100,1050),(-20,1050))+Z((500,560),(1000,560),(1100,980),(330,980))))
    w=p('M-164 -158H1244V1518H-164Z',BL) if n==2 else ''
    return s+gr(p('M0 0H1080V1360H0Z',NN)+clip(rect(0,0,1080,1360),LUM[7][n-1])) if n==1 else s+gr(w+p('M0 0H1080V1360H0Z',NN)+clip(rect(0,0,1080,1360),LUM[7][1]))
def vitre():
    """Le châssis et ses reflets, devant la chambre."""
    k=.7; q=lambda s: g('translate(520 1000) scale(.7)',s)
    return q(D([(66,-196),(142,-268),(142,-244),(66,-172)],J0,.5)+bloc(31,-310,11,310,J8,a=0)+bloc(-165,-279,330,9,J8,a=0)+tr('M42 -308V0',J3,3))
def plan567(t):
    zc=prof(t); zw=zc-.25; R_=[]
    if zw<.105: return [chambre6(zc,t,n) for n in (0,1,2)]                                      # on est entré
    h=1/zw; s=h*SF/.07; xd=FX2+(AX-FX2)*s/SF; H_=(730-YH)/s+(YH+OEIL1*SF-730)/SF; cam=(s,xd,H_); z=F_/s; D_=9000.; e=(F_/SF+D_)/(z+D_); zz=z+LF
    m=(Z1-1500)/(zz-1500) if zz>1620 else 99.; mb=(Z1-900)/(zz-900) if zz>1000 else 99.; mw=min(14.,(Z1-300)/(zz-300)) if zz>520 else 14.
    ville=lambda q: pose(FX2,730+34.6*0,e,FX2,730,q); mais=lambda q: pose(FX2,FY2,h,520,888,q)
    for n in (0,1,2):
        if n==0:
            q=''
            if h<9:
                L=ville4(t); q=L['ciel']+L['nuages']+pose(712,YH,mw,712,YH,L['eau']+D([(1090,762),(1500,762),(1500,1400),(1090,1400)],RS))+ville(L['ville'])+L['oiseaux']
        else: q=(LUM[4][n-1]+(pose(712,YH,mw,712,YH,Z((600,761),(824,761),(960,1400),(470,1400))) if n==1 else ''))
        if h<1.3: q+=rue5(cam,n)
        so,no=maison5()
        if n==0: q+=mais(so)
        elif n==1: q+=mais(no)
        else: q+=mais(no)+clip(poly([(FX2+(a-520)*h,FY2+(b-888)*h) for a,b in ((-20,642),(337,642),(520,520),(703,642),(1100,642),(1100,1092),(-20,1092))]),O(712,404,418)+mais(Z((330,820),(520,600),(710,820),(690,1060),(350,1060))))
        q+=clip(poly([(FX2+(a-520)*h,FY2+(b-888)*h) for a,b in ((404.5,783),(635.5,783),(635.5,1000),(404.5,1000))]),(TOUT(NN) if n else '')+chambre6(zc,t,n))
        if n==0: q+=mais(vitre())
        if n==0:
            if mb<8: q+=vers2(mb,T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6)),3.4*math.sin(1.9*t),L['barque']))
            if m<12: q+=vers2(m,arrive(t)+L['rive']+L['saule'])
        R_.append(q)
    return R_
def rue5(cam,n):
    """Le quai et les maisons voisines, comme à la fin du morceau 1."""
    s,xd,H_=cam; yb=YH+H_*s; mur=lambda q: g(f'translate({xd-560*s:.3f} {yb-930*s:.3f}) scale({s:.5f})',q); av=min(478,F_/s-24); v_=voisines(); y0=730+34.6*1.0
    pr=xd-300*s<1080
    if n:
        o=bloc(-20,YH-8,1140,max(1,yb-YH+10),NN,a=0)+mur(v_[1]+(D([(240,936),(262,-130),(1170,-130),(1170,936)],NN) if pr else '')+(v_[2] if n==2 else ''))
        if av>-55: o+=ferme(cam,[(GA,-60),(DR,-60),(DR,av),(GA,av)],NN)+ferme(cam,[(GA,av),(DR,av),(DR,av,-70),(GA,av,-70)],NN)
        if pr: o+=mur(Z((462,932),(462,730),(490,660),(560,632),(630,660),(658,730),(658,932)) if n==1 else O(560,800,230,270)+''.join(Z((x-34,y),(x+34,y),(x+34,y+102),(x-34,y+102)) for x,y in ((728,60),(392,232),(896,404),(560,232))))
        if av>0:
            f=lambda *P: p('M'+'L'.join('%.1f %.1f'%sol_(cam,*q) for q in P)+'Z',BL)
            o+=f((455,0),(665,0),(740,min(av,260)),(380,min(av,260))) if n==1 else f((420,0),(700,0),(900,av),(220,av))+f((-420,0),(80,0),(260,av),(-560,av))      # la porte de la prison, et la lueur de sa lucarne sur les pavés
        return o
    o=''
    if av>-55: o+=ferme(cam,[(GA,-60),(DR,-60),(DR,av),(GA,av)],J8)+ferme(cam,[(GA,av),(DR,av),(DR,av,-70),(GA,av,-70)],J8)
    o+=bloc(-20,YH-8,1140,max(1,yb-YH+10),J8,a=0)+mur(v_[0]+(OU.facade()+pose(560,283,ZR*LF/(F_/SF+LF)/SF,WX,WY,'')+bloc(526,232,68,102,J3,a=0)+OU.barreaux() if pr else ''))
    if av>0:
        for a,b,d0,d1,c_ in dalles()+paves_():
            if d0<av-2: o+=ferme(cam,[(a,d0),(b,d0),(b,min(d1,av)),(a,min(d1,av))],c_)
        o+=tr('M%.1f %.1fL%.1f %.1f'%(*sol_(cam,GA,av),*sol_(cam,DR,av)),J4,max(1.2,3*F_/(F_/s-av)*.6))
    return o
@functools.lru_cache(None)
def paves_():
    """Les mêmes pavés, devant sa maison."""
    R=random.Random(46); o=[]; d=2.; j=0
    while d<478:
        x=-1500-(j%2)*36
        while x<-250: w=R.uniform(58,84); o.append((x+2,min(x+w,-250)-2,d+1.6,d+32.4,R.choice((J5,J5,J6) if abs(x+190)<300+d*.3 else (J6,J7,J7)))); x+=w
        d+=34; j+=1
    return o
# ================================================ 7 → 9 : tout droit en arrière, par la fenêtre de l'usurière
UE=6.427; T8,T9=19.95,26.75
def _traj(a,b,tau,ramp):
    u=np.linspace(0,40,8001); w=np.clip((u-a)/ramp,0,1); v=w*w*(3-2*w)*np.exp(-np.clip(u-a,0,None)/tau); q=np.clip((b-u)/3.2,0,1); v*=q*q*(3-2*q); x=np.r_[0,np.cumsum((v[1:]+v[:-1])/2)]; return u,x/x[-1]
_V=_traj(T8,T9,3.6,1.1)
def recul(t): return math.exp(mix(math.log(1/16),math.log(UE),float(np.interp(t,*_V))))
def _quad(P):
    c_=np.polyfit([a for a,_ in P],[b for _,b in P],2); return lambda u: float(np.polyval(c_,u))
CX8=_quad(((1/16,905),(1,500),(UE,-860))); CY8=_quad(((1/16,366),(1,690),(UE,2965)))              # la trajectoire de la caméra : un arc, sans retour
def plan_a(u,uw):
    """Un plan placé à la distance uw devant la boutique : sa pose à l'image ; à la fin, l'identité."""
    K=UE-uw; d=u-uw
    if d<=.02: return None
    q=K/d; return lambda s: pose(540+(CX8(UE)-CX8(u))/d,680+(CY8(UE)-CY8(u))/d,q,540,680,s)
@functools.lru_cache(None)
def boutique8():
    """La planche 8 sans elle, un peu plus large, avec la gravure en gage sur l'étagère."""
    M.PERSO=1; s=p8(); a=au(586,1204,6.3,usuriere_buste()); assert s.count(a)==1; f,d=s.split(a); T=850; R=random.Random(55)
    ext=bloc(-700,T,680,1400,J5,a=0)+bloc(1100,T,700,1400,J5,a=0)+bloc(-700,1399,2500,900,J5,a=0)+tr(f'M-700 {T}H-20M1100 {T}H1800',J1,5)
    for y,r in ((908,25),(956,32),(1016,41),(1092,53),(1192,69),(1318,90),(1470,112),(1660,140)):
        x=-560.
        while x<1700:
            if x<-20-r or x>1112+r or y>1400: ext+=rouleau(x,y,R.choice((4,5,6,7)),r,R)
            x+=r*2.5
    M.PERSO=0; return TOUT(J8)+f,d+ext
LX,LY=905.,366.
def boutique_(u,t,n):
    f,d=boutique8(); c=1/u; vue=lambda s: pose(540,680,c,CX8(u),CY8(u),s); gr=lambda s: pose(LX,LY,1/16,540,680,s); grand=c>.8
    if n==0:
        elle=g(f'rotate({1.1*math.sin(1.5*t):.3f} 586 1000)',au(586,1204,6.3,usuriere_buste()))
        if c>1.6 and u<.09: return vue(gr(cadre_(dedans7(t,1))))
        return vue(f+gr(cadre_(dedans7(t,1) if grand else bataille()))+elle+d)
    return vue(LUM[8][n-1]+(Z((100,1390),(1100,1390),(1340,2300),(-160,2300)) if n==2 else Z((400,1390),(1010,1390),(1060,2300),(300,2300)))+gr((p('M-164 -158H1244V1518H-164Z',BL) if n==2 else '')+p('M0 0H1080V1360H0Z',NN)+clip(rect(0,0,1080,1360),LUM[7][n-1])))
PQ,WQ=640,712                                                   # le parapet, l'eau
@functools.lru_cache(None)
def mur9():
    """L'immeuble de la vieille, la nuit ; sa fenêtre est un trou."""
    return bloc(-400,-600,2000,2300,J7,a=0)+immeuble(-45,1125,-34,1080,1.,random.Random(1),(5,1))
def brume(w,v=1.):
    L=((640,470,560,470,J5,.42),(660,440,400,370,J4,.42),(640,420,330,290,J3,.75)); N=((600,560,760,820,J5,.42),(600,560,700,760,J4,.75),(660,500,560,600,J3,.8))
    return ''.join(el(*[mix(a,b,w) for a,b in zip(p_[:4],q_[:4])],p_[4],op=v*mix(p_[5],q_[5],w)) for p_,q_ in zip(L,N))
FE=(747,223,813,339)                                            # l'ouverture de la fenêtre
def fenetre9(): 
    x,y=780,216; return D([(x-33,y+7),(x-14,y+7),(x-25,y+123),(x-33,y+123)],RD)+D([(x+33,y+7),(x+14,y+7),(x+25,y+123),(x+33,y+123)],RD)+tr(f'M{x-33} {y+42}H{x+33}',J8,4)+bloc(x-40,y,7,130,J8,a=0)+bloc(x+33,y,7,130,J8,a=0)+bloc(x-40,y,80,7,J8,a=0)+bloc(x-50,y-14,100,14,J8,a=0)+bloc(x-48,y+130,96,10,J3,a=0)
def corps9(t):
    """Il longe le quai, s'arrête, se penche sur l'eau. (x, réglages du corps)"""
    a,b=24.9,26.35; u=max(0,min(1,(t-a)/(b-a))); x=-190+642*(u*1.3-.3*u**4.333 if u<1 else 1); x=min(x,452.); w=S_(b-.1,b+.9,t); return x,dict(cycle=((x+190)/5.2/82)%1,m=1-S_(b-.35,b+.05,t),tete=5+15*w,torse=10+36*w)
def quai9(t,n):
    """Le parapet, l'eau et son reflet."""
    if n==1: return bloc(-900,PQ,2900,2600,NN,a=0)+Z((736,880),(836,880),(920,1400),(680,1400))
    if n==2: return bloc(-900,PQ,2900,2600,NN,a=0)+R4(-900,784,2900,2400)
    R=random.Random(19); lx=780; x,a=corps9(t); Yb=PQ+79.4*5.2
    s=bloc(-900,PQ,2900,34,J4,a=0)+tr(f'M-900 {PQ}H2000',J1,5)+bloc(-900,PQ+34,2900,WQ-PQ-34,J6,a=0)+bloc(-900,PQ+34,2900,12,J8,.7,a=0)+''.join(tr(f'M{-60+i*170} {PQ+42}V{WQ}',J8,4) for i in range(-4,13))
    s+=''.join(trait(X,Y,X+R.uniform(20,60),Y+2,2.6,J8 if R.random()<.6 else J4,R) for X,Y in ((R.uniform(-300,1400),R.uniform(PQ+44,WQ-4)) for _ in range(40)))+el(930,WQ-18,18,18,'none',J8,8)+el(930,WQ-18,18,18,'none',J3,2.4)
    s+=bloc(-900,WQ,2900,2600,RD,a=0)
    refl=bloc(-900,WQ,2900,WQ-PQ,'#3a2b2d',a=0)+(g(f'translate(0 {2*WQ}) scale(1 -1)',clip(rect(-300,-200,1400,PQ+8),au(x,Yb,5.2,homme(90,4,**a)))) if x>-180 else ''); y=WQ; n_=0
    while y<1290:
        u=(y-WQ)/500; h=11+7*u; dx=math.sin(n_*.95+1.6*t)*(1.5+7*u); s+=clip(rect(-900,y,2000,y+h+.6),g(f'translate({dx:.1f} 0)',refl)); y+=h; n_+=1
    s+=bloc(-900,WQ,2900,16,J8,.6,a=0)
    for i in range(230):
        u=R.random()**1.1; y=WQ+18+600*u; w=R.uniform(40,130)*(.6+.8*u); X=R.uniform(-600,1700); s+=trait(X+(4+10*u)*math.sin(1.4*t+i),y,X+w+(4+10*u)*math.sin(1.4*t+i),y+R.uniform(-3,3),3+3*u,RD if abs(X+w/2-472)<190 and y<1090 else J8 if R.random()<.7 else RS,R)
    for i in range(30):
        u=i/29; y=WQ+34+470*u; X=lx+R.gauss(0,16+34*u)+(3+9*u)*math.sin(1.7*t+i*2.3); w=R.uniform(18,44)*(1+u); s+=S([(X-w,y),(X-w*.3,y-3-4*u),(X+w,y),(X+w*.3,y+3+4*u)],J1 if i%3 else J0)
    return s
def plan789(t):
    u=recul(t); W=plan_a(u,1.18); Q=plan_a(u,4.3); R_=[]
    for n in (0,1,2):
        s=boutique_(u,t,n)
        if W:
            x0,y0,x1,y1=FE; trou=f'M-3000 -3000H5000V5000H-3000ZM{x0} {y0}V{y1}H{x1}V{y0}Z'
            if n==0: s+=W(f'<g clip-path="url(#trou9)">{mur9()+brume(0,S_(1.8,6.2,u))}</g>'.replace('<g clip-path="url(#trou9)">',f'<clipPath id="trou9"><path clip-rule="evenodd" d="{trou}"/></clipPath><g clip-path="url(#trou9)">')+fenetre9())
            else: s+=W(f'<path fill-rule="evenodd" d="{trou}" fill="{NN}"/>'+(R4(738,216,84,150) if n==1 and 0 else '')+(f'<clipPath id="tr9"><path clip-rule="evenodd" d="{trou}"/></clipPath><g clip-path="url(#tr9)">{O(640,400,400,330)+R4(730,214,100,146)}</g>' if n==2 else ''))
        if Q:
            if n==0: x,a=corps9(t); s+=Q((au(x,PQ+79.4*5.2,5.2,homme(90,4,**a)) if x>-180 else '')+quai9(t,0))
            else: s+=Q(quai9(t,n))
        R_.append(s)
    return R_
# ================================================ 9 → 11 : vers lui ; le fil s'ouvre
T10,T11=26.45,28.75
def plan1011(t):
    if recul(t)<UE-1e-6 and avance(T10,T11,t,.4,.45)<.004: return plan789(t)
    w=avance(T10,T11,t,.4,.45); k=5.2*(K10/5.2)**w; q_=(k-5.2)/(K10-5.2); q=1.9**w; f=(q-1)/.9; tx,ty=mix(0,-350,f),mix(0,-185,f); loin=lambda s: g(f'translate({tx:.2f} {ty:.2f}) scale({q:.4f})',s)
    X,Y=mix(452,X10,q_),mix(PQ+79.4*5.2,Y10,q_); yaw=90+90*S_(T10+.14,T11-.25,t); v=S_(T10+.1,T11-.2,t); gl=1+.035*max(0,t-T11+.6)/(FIN2-T11+.6)
    x9,a9=corps9(t); m=1+14*w**2.2; pq=lambda s: pose(560,560,m,560,560,s)
    o=S_(28.45,29.75,t); L=lambda a,b: mix(a,b,o); cote=math.sin(math.radians(yaw)); tour=max(0.,-math.cos(math.radians(yaw)))
    dev=lambda s: g(f'translate({X+9.4*k*cote:.2f} {Y:.2f}) scale({k/K10*max(tour,.001):.5f} {k/K10:.5f}) translate({-X10} {-Y10})',s)
    ap=(L(516,540),L(70,150)); G=[ap]+[(L(516,x),y) for x,y in ((392,480),(312,900),(236,1400))]; Dr=[ap]+[(L(516,x),y) for x,y in ((712,480),(776,900),(846,1400))]; ouv=[*G,*Dr[1:][::-1]]
    R_=[]
    for n in (0,1,2):
        if n==0:
            s=loin(mur9())+brume(v)+loin(fenetre_eclairee())+''.join(el(1040,420,r,r,J2,op=o_*v) for r,o_ in ((520,.09),(360,.12),(230,.14)))+au(X,Y,k,homme(yaw,mix(4,3,v),tete=mix(a9['tete'],5,v),torse=mix(a9['torse'],0,v)))
            if tour>.02:
                c_=''.join(S([(516+g_*8,70,1),(516+g_*96,96,1),(516+g_*150,250),(516+g_*112,300,1),(516+g_*138,336,1),(516+g_*8,640,1)],J7)+tr(f'M{516+g_*96} 96Q{516+g_*160} 240 {516+g_*112} 300L{516+g_*138} 336L{516+g_*8} 640',J5,5) for g_ in (-1,1))
                if o<=.001: c_+=tr('M516 70V1420',J8,16)+tr('M516 70V1420',J2,8)
                else: c_+=manteau(t,o,ap,G,Dr)
                c_+=''.join(bouton(L(X10+26,x),L(a,b)) for a,x,b in ((720,742,560),(880,780,760),(1040,806,960),(1200,836,1160))); s+=dev(c_)
            if m<40 and PQ*m-560*(m-1)<1400: s+=pq(quai9(t,0))
        elif n==1:
            s=loin(clip(rect(*FE),pose(540,680,1/UE,CX8(UE),CY8(UE),LUM[8][0])))+(dev(R4(511,60,10,1360) if o<=.001 else Z(*[(L(516,x),y) for x,y in ((540,130),(724,478),(796,985),(330,790),(382,478))])+Z(*[(x-5,y) for x,y in G],*[(x+5,y) for x,y in G[::-1]])+Z(*[(x-5,y) for x,y in Dr],*[(x+5,y) for x,y in Dr[::-1]])) if tour>.02 else '')
            if PQ*m-560*(m-1)<1400: s+=pq(quai9(t,1))
        else:
            r=1-S_(28.5,30.1,t)*.98; s=O(mix(640,600,v),mix(400,540,v),mix(400,620,v)*r,mix(330,700,v)*r)+loin(p(rect(*FE),NN)+clip(rect(*FE),pose(540,680,1/UE,CX8(UE),CY8(UE),LUM[8][1])))+(dev(Z(*ouv)) if o>.001 else '')
            if PQ*m-560*(m-1)<1400: s+=pq(quai9(t,2))
        R_.append(pose(540,560,gl,540,560,s))
    return R_
@functools.lru_cache(None)
def fenetre_eclairee():
    """Sa fenêtre, vue du quai : la boutique telle que le recul l'a laissée."""
    return clip(rect(*FE),pose(540,680,1/UE,CX8(UE),CY8(UE),boutique8()[0]+au(586,1204,6.3,usuriere_buste())+boutique8()[1]))+fenetre9()
def manteau(t,o,ap,G,Dr):
    """La doublure rouge, le nœud coulant, la hache qui se balance un peu ; les deux pans."""
    R=random.Random(23); d=poly([*G,*Dr[1:][::-1]]); a_=2.6*math.sin(2.3*(t-28.6))*math.exp(-.35*max(0,t-28.6))
    v=fond(RD)+''.join(S([(540+a*.10,200,1),(540+a*.55+R.uniform(-6,6),760),(540+a+w,1420,1),(540+a-w,1420,1),(540+a*.45,760)],RS) for a,w in ((-250,26),(-170,20),(-110,14),(-40,20),(60,14),(130,24),(216,16),(290,22)))
    v+=''.join(tr(f'M{540+a*.14:.0f} 240Q{540+a*.5:.0f} 780 {540+a} 1420',J8,4) for a in (-286,-206,-140,-66,30,104,180,250,320))+D([(540,150),(392,480),(312,900),(236,1400),(330,1420),(400,900),(456,480)],J8,.42)
    h=g('translate(-14 16)',g('translate(476 556) rotate(4) scale(13.6)',S(OH,J8,.35)))+g('translate(476 556) rotate(4) scale(13.6)',hache(.3)); n_='M540 176C462 300 392 470 398 600Q458 664 524 604C540 470 556 300 548 176'
    v+=g(f'rotate({a_:.3f} 544 176)',h+tr(n_,J8,18)+tr(n_,J1,11)+tr(n_,J4,1.6)); s=clip(d,v)
    for L_,sg in ((G,-1),(Dr,1)):
        b=[(x+sg*w*o,y) for (x,y),w in zip(L_,(4,40,52,60))]; s+=D(L_+b[::-1],J7)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in b),J8,5)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L_),J2,8)
    return s
# ================================================ tout
def scene2(t): return plan567(t) if t<T8 else plan789(t) if t<T10 else plan1011(t)
def image2(t):
    s,a,b=scene2(t); return rend_nuit(None,s,a,b)
SO2=Path(B)/'out/crime-theorie'
def une2(i): cv2.imwrite(f'{SO2}/{i:04}.jpg',cv2.cvtColor(image2(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite2(t): return t,cv2.resize(image2(t),(270,340),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex:
        if ARG2[0]=='planche':
            pas=float(ARG2[1]) if len(ARG2)>1 else .5; a,b=(float(ARG2[2]),float(ARG2[3])) if len(ARG2)>3 else (DEB,FIN2); I=list(ex.map(petite2,[a+pas*i for i in range(int((b-a)/pas+.001)+1)])); c_=9
            o=np.full((-(-len(I)//c_)*362,c_*274,3),255,'uint8')
            for i,(t,im) in enumerate(I): x,y=i%c_*274,i//c_*362; o[y+20:y+360,x:x+270]=im; cv2.putText(o,f'{t:.2f}',(x+4,y+15),0,.5,(0,0,0),1,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.png',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SO2.mkdir(parents=True,exist_ok=True); a,b=(float(ARG2[1]),float(ARG2[2])) if len(ARG2)>2 else (DEB,FIN2); list(ex.map(une2,range(round(a*15),round(b*15)),chunksize=3))
