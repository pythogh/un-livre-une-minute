"""Crime et Châtiment, morceau 2 animé (plans 5 à 11), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
4 → 5 : le soleil ne bouge pas ; on glisse le long de la rive, la rive sort à gauche, son toit entre à droite.
5 → 7 : on entre par sa lucarne, puis dans la gravure de l'Empereur qu'il a sous les yeux.
7 → 9 : on recule : la même gravure est en gage chez l'usurière ; sa fenêtre est la seule allumée de l'immeuble ; il est dans la rue, de dos, et la surveille.
9 → 11 : on avance vers lui, on plonge sur son dos : la rainure et les boutons du manteau, qui s'ouvre sur la hache."""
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
TG0,TG1=11.0,13.75; T5,T7=12.9,20.0                             # le glissement ; l'entrée
def prof(t): return 1.25*math.exp(-math.log(1.25*12/.375)*avance(T5,T7,t,.25,.32))        # la distance à la gravure ; 1.25 : la planche 5
_CA=lambda v: (507.92+(571.7-507.92)*(v-1/12)/(1/.3-1/12),725.83+(36.7-725.83)*(v-1/12)/(1/.3-1/12))      # la caméra : une droite, de la lucarne à la gravure
def glisse(t): return avance(TG0,TG1,t,.35,.35)
def plan_b(zc,dz,xe,ye,ech):
    """Un plan placé à dz devant le mur de la chambre ; (xe, ye) et ech : son point de repère et son échelle quand zc=1.25."""
    k=(1.25-dz)/(zc-dz); a,b=_CA(1/.3); c,d=_CA(zc/.375); X=(xe-540)*(1.25-dz)/.375+a; Y=(ye-680)*(1.25-dz)/.375+b; return ech*k,540+(X-c)*.375/(zc-dz),680+(Y-d)*.375/(zc-dz)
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
    a,b=13.0,14.05; u=max(0,min(1,(t-a)/(b-a))); x=-150+468*(u*1.25-.25*u**4 if u<1 else 1); x=min(x,318); m=1-S_(b-.3,b+.1,t); w=S_(b-.2,b+.75,t); n=.6*math.sin(1.7*t)
    return au(x,1010+76*6.2,6.2,homme(90,4,cycle=((x+150)/6.2/82)%1,m=m,tete=6+11*w+n,torse=12+30*w))
def chambre6(zc,t,n):
    """La chambre par la lucarne : le mur, puis lui et sa table, plus près de nous, qui passent sur les côtés."""
    c=.375/zc; cx,cy=_CA(1/c); mur,table=couches6(); grand=c/12>.055; q=c*GRAV[2]; mu=lambda s: pose(540,680,c,cx,cy,s); gr=lambda s: pose(540+(GRAV[0]-cx)*c,680+(GRAV[1]-cy)*c,q,540,680,s)
    kn=.295/(zc-.08) if zc>.085 else 99.; pr=lambda s: pose(540-(cx-540)*.375/(zc-.08),680-(cy-680)*.375/(zc-.08),kn,540,680,s)
    if n==0: return mu(TOUT(J8)+papier()+mur)+(gr(cadre_(dedans7(t,1))) if grand else '')+(pr(lui6(t)+table+bloc(-900,1080,900,1900,J8,a=0)+bloc(1100,1080,900,1900,J8,a=0)+bloc(-900,1390,2900,1900,J8,a=0)) if kn<9 else '')
    # la lumière : la lampe remplit la fenêtre de loin ; en entrant, on voit que le reste est dans l'ombre
    r=mix(216,1500,S_(.32,1.15,zc)); s=mu(O(712,404,r)+Z((602,540),(822,540),(822,1019),(602,1019)) if n==1 else O(712,404,max(640,r*1.3))+Z((-20,978),(1100,978),(1100,1050),(-20,1050))+Z((500,560),(1000,560),(1100,980),(330,980)))
    w=p('M-164 -158H1244V1518H-164Z',BL) if n==2 else ''
    return s+gr(p('M0 0H1080V1360H0Z',NN)+clip(rect(0,0,1080,1360),LUM[7][n-1])) if n==1 else s+gr(w+p('M0 0H1080V1360H0Z',NN)+clip(rect(0,0,1080,1360),LUM[7][1]))
@functools.lru_cache(None)
def papier():
    """Le mur, au-delà du cadre de la planche 6."""
    return bloc(-900,-900,2900,2300,J4,a=0)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J7) for i in range(-6,26) for j in range(-10,1))+D([(-900,-900),(1500,-900),(900,-300),(560,0),(-20,520),(-900,1320)],J8,.55)
def vitre():
    """Le châssis et ses reflets, devant la chambre."""
    k=.7; q=lambda s: g('translate(520 1000) scale(.7)',s)
    return q(D([(66,-196),(142,-268),(142,-244),(66,-172)],J0,.5)+bloc(31,-310,11,310,J8,a=0)+bloc(-165,-279,330,9,J8,a=0)+tr('M42 -308V0',J3,3))
def flanc():
    """Le côté gauche de sa maison, qu'on ne voit qu'en passant."""
    return D([(-20,652),(-20,1400),(-96,1400),(-96,700)],J8)+tr('M-96 1400V700L-20 652',J4,4)+bloc(-74,560,46,150,J8,a=0)+bloc(-80,552,58,14,J4,a=0)
def plan567(t):
    zc=prof(t); zw=zc-.25; R_=[]
    if zw<.105: return [chambre6(zc,t,n) for n in (0,1,2)]                                      # on est entré
    e=glisse(t); h,hx,hy=plan_b(zc,.25,520,888,1.); D_=1240*(1-e)*h; mais=lambda q: pose(hx+D_,hy,h,520,888,q)
    cam=(SF,AX,OEIL1); loin=lambda q: T_(-174*e,0,q)
    for n in (0,1,2):
        if n==0:
            L=ville4(t); q=L['ciel']+T_(-40*e,0,L['nuages'])+fleuve(t,1.)+loin(L['ville']+rue5(cam,0))+L['oiseaux']+T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6))-430*e,3.4*math.sin(1.9*t),L['barque'])
        else: q=LUM[4][n-1]+loin(rue5(cam,n))
        so,no=maison5(); so=flanc()+so
        if n==0: q+=mais(so)
        elif n==1: q+=mais(D([(-96,700),(-20,652),(-20,1400),(-96,1400)],NN)+bloc(-80,550,58,160,NN,a=0)+no)
        else: q+=mais(D([(-96,700),(-20,652),(-20,1400),(-96,1400)],NN)+bloc(-80,550,58,160,NN,a=0)+no)+clip(poly([(hx+D_+(a-520)*h,hy+(b-888)*h) for a,b in ((-20,642),(337,642),(520,520),(703,642),(1100,642),(1100,1092),(-20,1092))]),O(712,404,418)+mais(Z((330,820),(520,600),(710,820),(690,1060),(350,1060))))
        q+=clip(poly([(hx+D_+(a-520)*h,hy+(b-888)*h) for a,b in ((404.5,783),(635.5,783),(635.5,1000),(404.5,1000))]),(TOUT(NN) if n else '')+T_(D_/h*.375/zc/.3*1.0 if D_>1 else 0,0,chambre6(zc,t,n)))
        if n==0:
            q+=mais(vitre())
            if e<1: q+=T_(-1750*e,0,arrive(t)+L['rive'])+T_(-1500*e,0,L['saule'])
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
def compte(t):
    """Elle compte : elle se balance, se penche à chaque pièce ; la pièce saute de sa main sur la pile."""
    P=.72; n=max(0,math.floor((t-21.3)/P)); f=((t-21.3)/P)%1 if t>21.3 else 0.; s=''; haut=713.6; R=lambda i: random.Random(i)
    m=min(n,9); s+=rouleau(800,haut,m,30,R(3)) if m else ''
    if t>21.3 and n<9 and f>.42: u=(f-.42)/.58; s+=rouleau(mix(672,800,u),mix(742,haut-m*7.2,u)-420*u*(1-u),1,30,R(4))
    a=2.0*math.sin(1.9*t)+2.6*math.exp(-((f-.45)/.16)**2)*(t>21.3); return s+g(f'translate(0 {3*math.sin(3.8*t):.2f}) rotate({a:.3f} 560 1010)',au(586,1204,6.3,usuriere_buste()))
def boutique_(u,t,n):
    f,d=boutique8(); c=1/u; vue=lambda s: pose(540,680,c,CX8(u),CY8(u),s); gr=lambda s: pose(LX,LY,1/16,540,680,s); grand=c>.8
    if n==0:
        elle=compte(t)
        if c>1.6 and u<.09: return vue(gr(cadre_(dedans7(t,1))))
        return vue(f+gr(cadre_(dedans7(t,1) if grand else bataille()))+elle+d)
    return vue(LUM[8][n-1]+(Z((100,1390),(1100,1390),(1340,2300),(-160,2300)) if n==2 else Z((400,1390),(1010,1390),(1060,2300),(300,2300)))+gr((p('M-164 -158H1244V1518H-164Z',BL) if n==2 else '')+p('M0 0H1080V1360H0Z',NN)+clip(rect(0,0,1080,1360),LUM[7][n-1])))
FE=(747,223,813,339); RUE=690.                                  # l'ouverture de sa fenêtre ; le pied de l'immeuble
X9,Y9,K9=640.,1216.,2.5                                         # lui, de dos, dans la lumière tombée de la fenêtre
@functools.lru_cache(None)
def immeuble9():
    """L'immeuble de la vieille : toutes les fenêtres éteintes, sauf la sienne, qui est un trou. (le mur, ce qui est posé dessus)"""
    R=random.Random(91); s=bloc(-1300,-1500,3900,RUE+1500,J6,a=0)
    for y in range(-1500,int(RUE)-60,20): s+=tr(f'M-1300 {y}H2600',J7,2.2)+''.join(tr(f'M{x+R.uniform(-9,9):.0f} {y}v20',J7,2) for x in range(-1290+(y//20%2)*30,2600,120) if R.random()<.5)
    f=''
    for j in range(-5,3):
        for i in range(-12,17):
            x,y=30+i*150,-34+j*250
            if (i,j)==(5,1): continue
            f+=bloc(x-42,y-2,84,134,J5,a=0)+bloc(x-37,y+4,74,122,J8,a=0)+bloc(x-31,y+9,28,34,J7,a=0)+bloc(x+3,y+9,28,34,J7,a=0)+bloc(x-31,y+49,28,72,J7,a=0)+bloc(x+3,y+49,28,72,J7,a=0)+D([(x-31,y+120),(x-31,y+88),(x-5,y+62),(x-5,y+94)],J6)+D([(x+3,y+88),(x+3,y+56),(x+18,y+49),(x+31,y+49),(x+31,y+60)],J6)
            f+=bloc(x-50,y-16,100,14,J8,a=0)+bloc(x-50,y-16,100,3,J4,a=0)+bloc(x-48,y+130,96,10,J8,a=0)+bloc(x-48,y+130,96,3,J4,a=0)
    # la gouttière, le soubassement, la porte
    f+=tr(f'M405 -1500V{RUE}',J8,13)+tr(f'M401 -1500V{RUE}',J5,2)+''.join(bloc(396,y,20,7,J5,a=0) for y in range(-1400,680,240))+bloc(-1300,RUE-52,3900,52,J7,a=0)+bloc(-1300,RUE-58,3900,8,J8,a=0)+bloc(-1300,RUE-58,3900,2.5,J4,a=0)
    f+=p(f'M880 {RUE}V452Q880 402 930 402Q980 402 980 452V{RUE}Z',J8)+p(f'M889 {RUE}V455Q889 411 930 411Q971 411 971 455V{RUE}Z',RS)+bloc(928,411,4,RUE-411,J8,a=0)+''.join(tr(f'M{x} {y}h26v{h}h-26Z',J8,3) for x in (896,938) for y,h in ((478,74),(566,92)))+el(923,574,3.5,3.5,J2)+el(937,574,3.5,3.5,J2)
    return s,f
def halo9(v=1.):
    """La lueur autour de sa fenêtre : des cercles, centrés sur elle ; elle prend toute sa force quand les autres sont éteintes."""
    return el(780,281,330,330,J5,op=.55*v)+el(780,281,232,232,J4,op=.55*v)+el(780,281,146,146,J3,op=.6*v)
def fenetre9():
    x,y=780,216; return D([(x-33,y+7),(x-14,y+7),(x-25,y+123),(x-33,y+123)],RD)+D([(x+33,y+7),(x+14,y+7),(x+25,y+123),(x+33,y+123)],RD)+tr(f'M{x-33} {y+22}H{x+33}',J8,2)+bloc(x-40,y,7,130,J8,a=0)+bloc(x+33,y,7,130,J8,a=0)+bloc(x-40,y,80,7,J8,a=0)+bloc(x-50,y-14,100,14,J8,a=0)+bloc(x-48,y+130,96,10,J2,a=0)
@functools.lru_cache(None)
def eteintes():
    """Les autres fenêtres : (x, y, teinte, l'heure où elle s'éteint). Plus on recule, plus il y en a d'éteintes ; à la fin, il ne reste que la sienne."""
    R=random.Random(97); dans_=[(i,j) for j in range(3) for i in range(8) if (i,j) not in ((5,1),(6,2))]; R.shuffle(dans_); o=[]
    for n_,(i,j) in enumerate(dans_): o.append((30+i*150,-34+j*250,R.choice((J1,J2,J2,J3)),23.75+n_*.098))
    for j in range(-5,3):
        for i in range(-12,17):
            if not(0<=j<3 and 0<=i<8) and R.random()<.7: o.append((30+i*150,-34+j*250,R.choice((J1,J2,J2,J3)),23.6+1.7*R.random()))
    return o
def allumees(t,n):
    s=''
    for x,y,c_,h in eteintes():
        if t<h:
            if n: s+=R4(x-31,y+9,62,112)
            else: s+=bloc(x-31,y+9,28,34,c_,a=0)+bloc(x+3,y+9,28,34,c_,a=0)+bloc(x-31,y+49,28,72,c_,a=0)+bloc(x+3,y+49,28,72,c_,a=0)+D([(x-31,y+9),(x-14,y+9),(x-24,y+121),(x-31,y+121)],J4)+D([(x+31,y+9),(x+14,y+9),(x+24,y+121),(x+31,y+121)],J4)+bloc(x-31,y+43,62,6,J8,a=0)+bloc(x-3,y+9,6,112,J8,a=0)
    return s
PV=(700.,380.)                                                  # le point de fuite de la rue
AXE9=lambda y: (mix(752,596,(y-RUE)/710),mix(74,262,(y-RUE)/710))      # la lumière de sa fenêtre par terre : son milieu, sa demi-largeur
@functools.lru_cache(None)
def paves9():
    """La rue, comme devant la prison : des pavés ronds, en perspective ; la lumière est dans leur couleur, pas dans un cadre."""
    R=random.Random(93); s=bloc(-1300,RUE,3900,2600,J8,a=0)+bloc(-1300,RUE,3900,20,J6,a=0)+bloc(-1300,RUE,3900,3,J3,a=0); y=RUE+26.; j=0
    while y<2300:
        k=(y-PV[1])/(RUE-PV[1]); h=15*k*k; k1=(y+h-PV[1])/(RUE-PV[1]); X=-2100-(j%2)*32
        while X<1700:
            w=R.uniform(56,78); a,b,c_,d=PV[0]+X*k,PV[0]+(X+w)*k,PV[0]+(X+w)*k1,PV[0]+X*k1; X+=w
            if b<-500 or a>1700: continue
            xc,l=AXE9(y+h/2); e=abs((a+b)/2-xc)/l; q=(y-RUE)/710; t=R.choice(((J0,J0,J1),(J1,J0,J1),(J1,J2,J1),(J2,J2,J3))[max(0,min(3,int(q*4)))]) if e<.8 else R.choice((J2,J3,J4)) if e<1.15 else R.choice((J5,J5,J4)) if e<1.6 else R.choice((J6,J6,J7))
            m=2.0*k; s+=S([(a+m,y+h*.24),(a+(b-a)*.14,y+m*.7),(b-(b-a)*.14,y+m*.7),(b-m,y+h*.24),(c_-m,y+h*.78),(c_-(c_-d)*.14,y+h-m*.7),(d+(c_-d)*.14,y+h-m*.7),(d+m,y+h*.78)],t)
        y+=h; j+=1
    return s
def ombre9(): return D([(X9-19,Y9-2),(X9+17,Y9),(X9-40,1700),(X9-210,1700)],J8)
def eclaire9(l,bas): P=[(AXE9(y),y) for y in (RUE+20,bas)]; return Z((P[0][0][0]-P[0][0][1]*l,P[0][1]),(P[0][0][0]+P[0][0][1]*l,P[0][1]),(P[1][0][0]+P[1][0][1]*l,P[1][1]),(P[1][0][0]-P[1][0][1]*l,P[1][1]))
def lui9(t,yaw=0.,tete=0.): return au(X9,Y9,K9,g(f'scale(1 {1+.004*math.sin(2.1*t):.5f})',homme(yaw,5,tete=tete,torse=0)))
def rue9(t):
    """Tout ce qui est devant sa fenêtre : la façade (percée), la rue ; un seul ensemble."""
    x0,y0,x1,y1=FE; m,f=immeuble9(); return f'<clipPath id="trou9"><path clip-rule="evenodd" d="M-3000 -3000H5000V5000H-3000ZM{x0} {y0}V{y1}H{x1}V{y0}Z"/></clipPath><g clip-path="url(#trou9)">{m+halo9(mix(.3,1.,S_(23.8,26.0,t)))+f+allumees(t,0)}</g>'+fenetre9()+paves9()+ombre9()
def lune9(n,t):
    """La lumière de la rue : la fenêtre et ce qu'elle jette par terre ; un rai de lune sur la façade."""
    x0,y0,x1,y1=FE; plein=f'<path fill-rule="evenodd" d="M-3000 -3000H5000V5000H-3000ZM{x0} {y0}V{y1}H{x1}V{y0}Z" fill="{NN}"/>'
    if n==1: return plein+allumees(t,1)+eclaire9(.86,1110)
    return plein+f'<clipPath id="tr9"><path clip-rule="evenodd" d="M-3000 -3000H5000V5000H-3000ZM{x0} {y0}V{y1}H{x1}V{y0}Z"/></clipPath><g clip-path="url(#tr9)">{O(780,281,332)+Z((-1300,1500),(-1300,420),(1500,-1500),(2600,-1500),(2600,-900))}</g>'+bloc(-1300,1040,3900,2600,NN,a=0)+eclaire9(1.25,1420)
def plan789(t):
    u=recul(t); W=plan_a(u,1.18); R_=[]
    for n in (0,1,2):
        s=boutique_(u,t,n)
        if W: s+=W(rue9(t)+lui9(t) if n==0 else lune9(n,t))
        R_.append(s)
    return R_
# ================================================ 9 → 11 : vers lui ; le fil s'ouvre
T10,T11=26.45,28.75
@functools.lru_cache(None)
def boutique_fixe():
    a,b=boutique8(); return clip(rect(*FE),pose(540,680,1/UE,CX8(UE),CY8(UE),a+compte(26.5)+b))
T10,T11=26.45,27.75; KF=46.                                      # on plonge sur son dos : à la fin, il n'y a plus que le manteau, sa rainure et ses boutons
BOUT=(-84.5,-77,-69.5,-62,-54.5,-47)
def dos_(n):
    """En unités du corps : la rainure et les boutons, dans son dos depuis le début."""
    if n==0: return S([(-7,-104),(-9.5,-80),(-8,-52),(-10,-33),(-8.6,-33),(-6.8,-52),(-8.2,-80)],J7)+S([(8,-104),(10.5,-80),(9,-52),(11,-33),(9.6,-33),(7.8,-52),(9.2,-80)],J7)+bloc(-.42,-109,.84,76,J8,a=0)+tr('M0 -109V-33',J2,.26)+tr('M-1.1 -108V-33',J5,.1).replace('/>',' stroke-dasharray="1 .7"/>')
    return R4(-.3,-109,.6,76) if n==1 else R4(-3,-109,9,76)
def boutons_(o):
    s=''
    for y in BOUT:
        dx=o*(ouv_x(700+(y+62)*KF)-540)/KF; x=3.3+dx*1.02; s+=el(x+.1,y+.14,.72,.72,J8)+el(x,y,.68,.68,J3)+el(x,y,.47,.47,'none',J5,.1)+el(x-.17,y,.1,.1,J8)+el(x+.17,y,.1,.1,J8)
    return s
def ouv_x(y): return float(np.interp(y,[60,430,880,1420],[540,770,880,950]))                       # le bord droit de l'ouverture, une fois le manteau ouvert
def bords(o):
    Y=(60,430,880,1420); d_=[(540+(ouv_x(y)-540)*o,y) for y in Y]; return [(1080-x,y) for x,y in d_],d_
def hache_noire():
    """La hache de l'épisode, en silhouette : toute noire, le tranchant d'ivoire."""
    M_=[(-1.6,-6.2,1),(1.5,-6.2,1),(1.5,8),(2.5,22),(1.7,35),(3.3,42.4),(2,45.2),(-1.6,44.4,1),(-1.5,36),(-.7,22),(-1.6,8)]
    T_h=[(-5,-3.3,1),(-2.4,-3.9),(2.4,-3.7),(7,-4.4),(11.6,-7),(14.9,-10.4,1),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2,1),(11.2,7.4),(6.6,4.2),(2.2,3.6),(-2.4,3.9),(-5,3.3,1)]
    B_h=[(14.9,-10.4,1),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2,1),(14.3,6),(14.7,0),(14.1,-5)]
    return S(M_,J8)+S(T_h,J8)+S(B_h,J0)+tr('M.7 10Q1.7 20 1.4 30T2.4 42',J3,.28)
@functools.lru_cache(None)
def doublure():
    """Dans le manteau : le rouge du 7, son rond de lumière, les tulipes du papier peint."""
    s=fond(RS)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,RF) for i in range(18) for j in range(20))
    return s+el(CXH,CYH,372,372,J2)+el(CXH,CYH,372,372,'url(#po)')+el(CXH,CYH,262,262,RD)+tr(f'M{CXH+12-262} {CYH-7}a262 262 0 1 0 524 0a262 262 0 1 0 -524 0',J8,4.5)
CXH,CYH=540,560
def manteau(t,o):
    g_,d_=bords(o); P=poly([*g_,*d_[::-1]]); a_=2.8*math.sin(2.3*(t-28.5))*math.exp(-.3*max(0,t-28.5))
    v=doublure()+g(f'rotate({a_:.3f} 540 60)',tr('M540 40C500 220 452 360 440 470Q470 560 528 512C545 400 552 240 548 40',J8,13)+tr('M540 40C500 220 452 360 440 470Q470 560 528 512C545 400 552 240 548 40',J1,5)+g('translate(484 482) rotate(5) scale(15.4)',hache_noire()))
    s=clip(P,v)
    for L_,sg in ((g_,-1),(d_,1)):
        b=[(x+sg*w*o,y) for (x,y),w in zip(L_,(3,44,60,70))]; s+=D(L_+b[::-1],J7)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in b),J5,2.5)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L_),J2,7)
    return s
def plan1011(t):
    if recul(t)<UE-1e-6 and avance(T10,T11,t,.4,.38)<.002: return plan789(t)
    w=avance(T10,T11,t,.4,.38); k=K9*(KF/K9)**w; q_=(k-K9)/(KF-K9); X,Y=mix(X9,540,q_),mix(Y9,700+62*KF,q_); q=k/K9; loin=lambda s: pose(X,Y,q,X9,Y9,s); corps=lambda s: g(f'translate({X:.2f} {Y:.2f}) scale({k:.4f})',s)
    o=max((lambda u: u*u*(3-2*u))(min(1,max(0,(t-28.0)/1.25))),.030*math.sin(math.pi*min(1,max(0,(t-27.6)/.85))));      # il respire : le manteau s'entrouvre à peine, puis s'ouvre
    gl=1+.075*max(0,t-27.4)/(FIN2-27.4); R_=[]; dans_=k>42
    for n in (0,1,2):
        if n==0:
            s=fond(J8) if dans_ else loin((boutique_fixe() if q<3 else '')+(rue9(t) if q<4 else paves9()+ombre9()))+au(X,Y,k,homme(0,5,tete=0,torse=0))
            s+=corps(dos_(0))+(manteau(t,o) if o>.001 else '')+corps(boutons_(o))
        else:
            s='' if dans_ else loin((pose(540,680,1/UE,CX8(UE),CY8(UE),LUM[8][n-1]) if q<3 else '')+lune9(n,t))+corps(homme(0,5,tete=0,torse=0,encre=NN))
            s+=corps(dos_(n))
            if n==2: s+=corps(''.join(el(3.3,y,.9,.9,BL) for y in BOUT)) if o<.02 else ''
            if o>.001:
                g_,d_=bords(o); P=poly([*g_,*d_[::-1]])
                s+=p(P,NN)+(clip(P,O(CXH,CYH,374)+Z((300,560),(780,560),(900,1100),(180,1100))) if n==1 else p(P,BL))
                for L_ in (g_,d_): s+=Z(*[(x-5,y) for x,y in L_],*[(x+5,y) for x,y in L_[::-1]])
                if n==2: s+=corps(''.join(el(3.3+o*(ouv_x(700+(y+62)*KF)-540)/KF*1.02,y,.9,.9,BL) for y in BOUT))
        R_.append(pose(540,560,gl,540,560,s))
    return R_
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
