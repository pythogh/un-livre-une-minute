"""Crime et Châtiment, morceau 2 animé (plans 5 à 11), calé sur la voix. Mêmes commandes que ouverture.py : planche [pas] [debut fin], rendre [debut fin].
4 → 5 : le soleil ne bouge pas ; on glisse le long de la rive, la rive sort à gauche, son toit entre à droite.
5 → 7 : on entre par sa lucarne, puis dans la gravure de l'Empereur qu'il a sous les yeux.
7 → 9 : on recule : la même gravure est en gage chez l'usurière ; sa fenêtre est la seule allumée de l'immeuble ; il est dans la rue, de dos, et la surveille.
9 → 11 : on avance vers lui, il se retourne, le fil d'ocre du manteau s'ouvre."""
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
            L=ville4(t); q=L['ciel']+T_(-40*e,0,L['nuages'])+L['eau']+D([(1090,762),(1500,762),(1500,1400),(1090,1400)],RS)+loin(L['ville']+rue5(cam,0))+L['oiseaux']+T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6))-430*e,3.4*math.sin(1.9*t),L['barque'])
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
def boutique_(u,t,n):
    f,d=boutique8(); c=1/u; vue=lambda s: pose(540,680,c,CX8(u),CY8(u),s); gr=lambda s: pose(LX,LY,1/16,540,680,s); grand=c>.8
    if n==0:
        elle=g(f'rotate({1.1*math.sin(1.5*t):.3f} 586 1000)',au(586,1204,6.3,usuriere_buste()))
        if c>1.6 and u<.09: return vue(gr(cadre_(dedans7(t,1))))
        return vue(f+gr(cadre_(dedans7(t,1) if grand else bataille()))+elle+d)
    return vue(LUM[8][n-1]+(Z((100,1390),(1100,1390),(1340,2300),(-160,2300)) if n==2 else Z((400,1390),(1010,1390),(1060,2300),(300,2300)))+gr((p('M-164 -158H1244V1518H-164Z',BL) if n==2 else '')+p('M0 0H1080V1360H0Z',NN)+clip(rect(0,0,1080,1360),LUM[7][n-1])))
FE=(747,223,813,339); RUE=690.                                  # l'ouverture de sa fenêtre ; le pied de l'immeuble
X9,Y9,K9=640.,1216.,2.5                                         # lui, de dos, dans la lumière tombée de la fenêtre
LUEUR=((622,740),(818,740),(850,1420),(300,1420))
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
def halo9():
    """La lueur autour de sa fenêtre : des cercles, centrés sur elle."""
    return el(780,281,330,330,J5,op=.55)+el(780,281,232,232,J4,op=.55)+el(780,281,146,146,J3,op=.6)
def fenetre9():
    x,y=780,216; return D([(x-33,y+7),(x-14,y+7),(x-25,y+123),(x-33,y+123)],RD)+D([(x+33,y+7),(x+14,y+7),(x+25,y+123),(x+33,y+123)],RD)+tr(f'M{x-33} {y+22}H{x+33}',J8,2)+bloc(x-40,y,7,130,J8,a=0)+bloc(x+33,y,7,130,J8,a=0)+bloc(x-40,y,80,7,J8,a=0)+bloc(x-50,y-14,100,14,J8,a=0)+bloc(x-48,y+130,96,10,J2,a=0)
@functools.lru_cache(None)
def paves9():
    """La rue : le trottoir, les pavés en perspective, et la lumière de sa fenêtre par terre."""
    R=random.Random(93); s=bloc(-1300,RUE,3900,2600,J8,a=0)+bloc(-1300,RUE,3900,20,J5,a=0)+bloc(-1300,RUE,3900,3,J3,a=0); y=RUE+28; h=13.; P=[]; j=0
    while y<2700:
        k=(y-RUE+90)/118; w=58*k; x=560-int(2300/w)*w-(j%2)*w/2
        while x<2500: P.append((x+1.4*k,y+1.2*k,w-2.8*k,h-2.4*k)); x+=w
        y+=h; h*=1.17; j+=1
    b=lambda T_: ''.join(bloc(x,y,w,h,R.choice(T_),a=0) for x,y,w,h in P)
    m=lambda u,v: (mix(mix(LUEUR[0][0],LUEUR[1][0],u),mix(LUEUR[3][0],LUEUR[2][0],u),v),mix(740,1420,v))
    return s+b((J6,J6,J7,J5))+clip(poly(LUEUR),bloc(0,700,1080,800,J4,a=0)+b((J2,J2,J2,J3)))+D([m(.80,0),m(.84,0),m(.84,1),m(.80,1)],J6)+D([m(0,.12),m(1,.12),m(1,.145),m(0,.145)],J6)
def ombre9(): return D([(X9-19,Y9-2),(X9+17,Y9),(X9-70,1700),(X9-250,1700)],J8)
def lui9(t,yaw=0.,tete=0.): return au(X9,Y9,K9,g(f'scale(1 {1+.004*math.sin(2.1*t):.5f})',homme(yaw,5,tete=tete,torse=0)))
def rue9(t):
    """Tout ce qui est devant sa fenêtre : la façade (percée), la rue ; un seul ensemble."""
    x0,y0,x1,y1=FE; m,f=immeuble9(); return f'<clipPath id="trou9"><path clip-rule="evenodd" d="M-3000 -3000H5000V5000H-3000ZM{x0} {y0}V{y1}H{x1}V{y0}Z"/></clipPath><g clip-path="url(#trou9)">{m+halo9()+f}</g>'+fenetre9()+paves9()+ombre9()
def lune9(n):
    """La lumière de la rue : la fenêtre et ce qu'elle jette par terre ; un rai de lune sur la façade."""
    x0,y0,x1,y1=FE; plein=f'<path fill-rule="evenodd" d="M-3000 -3000H5000V5000H-3000ZM{x0} {y0}V{y1}H{x1}V{y0}Z" fill="{NN}"/>'
    if n==1: return plein+Z(*LUEUR)
    return plein+f'<clipPath id="tr9"><path clip-rule="evenodd" d="M-3000 -3000H5000V5000H-3000ZM{x0} {y0}V{y1}H{x1}V{y0}Z"/></clipPath><g clip-path="url(#tr9)">{O(780,281,332)+Z((-1300,1500),(-1300,420),(1500,-1500),(2600,-1500),(2600,-900))}</g>'+bloc(-1300,1040,3900,2600,NN,a=0)+Z(*LUEUR)
def plan789(t):
    u=recul(t); W=plan_a(u,1.18); R_=[]
    for n in (0,1,2):
        s=boutique_(u,t,n)
        if W: s+=W(rue9(t)+lui9(t) if n==0 else lune9(n))
        R_.append(s)
    return R_
# ================================================ 9 → 11 : vers lui ; le fil s'ouvre
T10,T11=26.45,28.75
@functools.lru_cache(None)
def boutique_fixe():
    a,b=boutique8(); return clip(rect(*FE),pose(540,680,1/UE,CX8(UE),CY8(UE),a+au(586,1204,6.3,usuriere_buste())+b))
T10,T11=26.5,28.75
def plan1011(t):
    w=avance(T10,T11,t,.4,.45); k=K9*(K10/K9)**w; q_=(k-K9)/(K10-K9); X,Y=mix(X9,X10,q_),mix(Y9,Y10,q_); q=k/K9; loin=lambda s: pose(X,Y,q,X9,Y9,s)
    yaw=180*S_(T10+.45,T11-.3,t); v=S_(T10+.1,T11-.2,t); gl=1+.035*max(0,t-T11+.6)/(FIN2-T11+.6)
    o=S_(28.45,29.75,t); L=lambda a,b: mix(a,b,o); cote=math.sin(math.radians(yaw)); tour=max(0.,-math.cos(math.radians(yaw)))
    dev=lambda s: g(f'translate({X+9.4*k*cote:.2f} {Y:.2f}) scale({k/K10*max(tour,.001):.5f} {k/K10:.5f}) translate({-X10} {-Y10})',s)
    ap=(L(516,540),L(70,150)); G=[ap]+[(L(516,x),y) for x,y in ((392,480),(312,900),(236,1400))]; Dr=[ap]+[(L(516,x),y) for x,y in ((712,480),(776,900),(846,1400))]; ouv=[*G,*Dr[1:][::-1]]
    r=1400*(1-S_(28.4,30.0,t)); R_=[]
    for n in (0,1,2):
        if n==0:
            s=loin((boutique_fixe() if q<3 else '')+rue9(t))+au(X,Y,k,g(f'scale(1 {1+.004*(1-v)*math.sin(2.1*t):.5f})',homme(yaw,mix(5,3,v),tete=5*v,torse=0)))
            if tour>.02:
                c_=''.join(S([(516+g_*8,70,1),(516+g_*96,96,1),(516+g_*150,250),(516+g_*112,300,1),(516+g_*138,336,1),(516+g_*8,640,1)],J7)+tr(f'M{516+g_*96} 96Q{516+g_*160} 240 {516+g_*112} 300L{516+g_*138} 336L{516+g_*8} 640',J5,5) for g_ in (-1,1))
                if o<=.001: c_+=tr('M516 70V1420',J8,16)+tr('M516 70V1420',J2,8)
                else: c_+=manteau(t,o,ap,G,Dr)
                c_+=''.join(bouton(L(X10+26,x),L(a,b)) for a,x,b in ((720,742,560),(880,780,760),(1040,806,960),(1200,836,1160))); s+=dev(c_)
        else:
            base=pose(540,680,1/UE,CX8(UE),CY8(UE),LUM[8][n-1]) if q<3 else ''; s=loin(base+lune9(n)) if r>2 else ''
            if r<1390: s=clip(f'M{540-r:.1f} 640a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z',s) if r>2 else ''      # la lumière se referme sur lui
            if n==1 and tour>.02: s+=dev(R4(511,60,10,1360) if o<=.001 else Z(*[(L(516,x),y) for x,y in ((540,130),(724,478),(796,985),(330,790),(382,478))])+Z(*[(x-5,y) for x,y in G],*[(x+5,y) for x,y in G[::-1]])+Z(*[(x-5,y) for x,y in Dr],*[(x+5,y) for x,y in Dr[::-1]]))
            if n==2 and o>.001: s+=dev(Z(*ouv))
        R_.append(pose(540,560,gl,540,560,s))
    return R_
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
