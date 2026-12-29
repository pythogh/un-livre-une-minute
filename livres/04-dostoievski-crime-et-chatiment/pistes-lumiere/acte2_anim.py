"""Crime et Châtiment, plans 5 à 20 animés (26 décembre au soir), d'après les planches fixes d'acte2.py et les planches gardées 17, 18 et 19. Calé sur la voix.
    python3 acte2_anim.py planche pas debut fin [colonnes]     python3 acte2_anim.py rendre debut fin      (images dans out/crime-acte2)
5 : theorie.py (la rive, le toit) ; sa chambre est maintenant celle de la planche 7.   6 → 7 : lui, petit ; son ombre grandit, le chapeau tombe droit sur « Napoléon ».
7 → 8 : on recule, le mur était derrière une fenêtre ; l'ombre devient la vieille ; les autres fenêtres s'éteignent.   8 → 9 : on recule jusqu'à la rue, il est là, de dos.
9 → 11 : theorie.py (il se retourne, le manteau s'ouvre).   11 → 12 : la hache sort ; la doublure rouge se plie en marches.   12 → 14 : un seul escalier, une seule caméra, jusqu'à la porte.
15 : la chaîne casse, l'ombre de la hache.   16 : le plancher.   16 → 17 : la fente s'ouvre, c'est la porte.   18 : tout passe au rouge.   18 → 19 : ce rouge est le fleuve.   20 : la pièce roule, vacille, le rocher l'écrase."""
import sys; ARGA=sys.argv[1:]; sys.argv=['x']
from acte2 import *
import acte2 as A2, theorie as TH, suite as SU, passages as PA
from ouverture import pose
from scipy.interpolate import PchipInterpolator as _P
TOUTC=lambda c: p('M-4000 -4000H6000V6000H-4000Z',c)
PLEIN=TOUTC(BL)
sm=lambda a,b,t: (lambda u: u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
chute=lambda a,b,t: min(1.,max(0.,(t-a)/(b-a)))**2
def nettoie(q): return [re.sub(r'(NaN|nan)','0',z) for z in q]
# ================================================================ 5 à 7 : sa chambre
ZF=.452; TH._PR=_P([12.9,13.6,14.5,15.4,16.1,21.,30.],[-math.log(1.25/.375),-1.10,-.74,-.33,-math.log(ZF/.375),-math.log(ZF/.375),-math.log(ZF/.375)])
@functools.lru_cache(None)
def mur7():
    s=murT(-1100,-900,2300,2300,J2,J3,96,1.7,dx=8); return s+S([(-1100,-900,1),(1960,-900,1),(-1100,1354,1)],J7)+tr('M1970 -900L-1100 1360',J5,10)
@functools.lru_cache(None)
def table7(): return bloc(-1100,1128,3400,900,J6,a=0)+bloc(-1100,1128,3400,9,J2,a=0)+''.join(trait(x,1170+i*46,x+260,1172+i*46,3,J8,random.Random(i)) for i,x in enumerate((60,420,200,640)))+livres(560,1130,((190,26,RS,0),(160,22,J6,12),(176,24,RD,4)))+D([(196,1118),(286,1118),(300,1129),(186,1129)],J0)
T_CH=18.92                                                      # le chapeau touche la tête, sur « Napoléon »
def etat7(t):
    """L'ombre : (x, échelle, y du chapeau au-dessus de la tête, tassement)."""
    e=sm(16.0,17.7,t); v=e*(1-sm(20.5,21.1,t)); k=mix(4.4,12.4,e)*(1+.012*math.sin(2.1*t)*v); x=mix(452,668,e)+10*math.sin(1.3*t)*v; ha=-680*(1-chute(18.42,T_CH,t)) if t<T_CH else 0; d=t-T_CH; cg=14*math.exp(-7*d)*math.cos(20*d) if d>0 else 0
    return x,k,ha,cg
def ombre7(t):
    x,k,ha,cg=etat7(t); y=mix(700+0,300,sm(16.0,17.7,t))+138*k+cg; h=''
    if t>18.40: h=re.sub(J8,OMB,chapeau_n(x-.6*k,y-127.2*k+ha,k,-2+(1-chute(18.42,T_CH,t))*5,fil=J3))
    return g('scale(1)',p(tete(x,y,k),OMB)+h,.80)
def fl2(t): return (.6*math.sin(5.1*t)+.4*math.sin(8.7*t+1))*(1-sm(20.5,21.0,t))      # la flamme bouge, la limite de la lumière aussi
def lui7(t):
    pense=sm(15.9,16.5,t)*(1-sm(17.5,18.1,t))+.55*sm(19.6,20.2,t); ecrit=1-pense; te=mix(17,-7,pense)+2.5*math.sin(2.3*t)*ecrit; pen=mix(2.5,-3.5,pense)+.9*math.sin(1.25*t)
    return g(f'translate(318 1128) rotate({-pen:.2f}) scale(1 {1+.008*math.sin(1.9*t):.4f}) translate(-318 -1128)',au(318,1128+62*2.7,2.7,clip(rect(-60,-160,60,-60),homme(-90,5,torse=40,tete=te))))
def pousse7(t): return 1+.085*TH.avance(14.6,20.85,t,.35,.25)
def chambre7(t): P=pousse7(t); return [pose(660,640,P,660,640,q) for q in chambre7_(t)]
def chambre7_(t):
    fl=1+.10*math.sin(9*t)+.05*math.sin(23*t); w=.8*math.sin(1.9*t)
    lui=lui7(t)
    la=lampe(128,1130,1.05)+S([(128,1130-(146+8*fl)*1.05,1),(128+9*fl,1130-118*1.05),(128+7,1130-98*1.05),(128,1130-92*1.05),(128-7,1130-98*1.05),(128-9*fl,1130-118*1.05)],J0)
    return mur7()+ombre7(t)+lui+table7()+la,Z((-900,1207),(-20,560),(560+18*fl2(t),146-13*fl2(t)),(1100,330+34*fl2(t)),(2300,740+100*fl2(t)),(2300,1128),(-900,1128)),PLEIN
def chambre6_(zc,t,n):
    k=ZF/zc; k0=ZF/1.25; w=max(0,(k-k0)/(1-k0)); e=TH.glisse(t); h,hx,hy=TH.plan_b(zc,TH.DZW,520,888,1.); D_=1240*(1-e)*h; sh=D_/h*.375/zc/.3 if D_>1 else 0
    X=mix(hx+D_,300,w)-sh; Y=mix(hy,1000,w); q=chambre7(t)[n]; return (TOUTC(NN) if n else '')+pose(X,Y,k,300,1000,q)
TH.chambre6=chambre6_
# ================================================================ 7 → 9 : on recule ; la fenêtre, l'immeuble, la rue
WX,WY,WW,WH=324,250,432,640; CF=(540.,570.)                     # sa fenêtre, dans les points de la planche 8
T7R=20.75; KR9=.27; CX9,CY9=752.,372.; PX,PY=960,1300; RUE8=570+(690-CY9)/KR9      # à la fin : l'échelle de la façade, le milieu de sa fenêtre, l'écart des fenêtres, le niveau de la rue
_KF=_P([20.0,20.75,21.0,21.4,21.8,22.15,22.6,23.2,23.8,24.5,25.2,25.9,26.6,30.],[1.974,1.974,1.863,1.23,.48,.16,-.02,-.19,-.42,-.76,-1.06,-1.24,math.log(.27),math.log(.27)])
def kf(t):
    """La taille de la façade : un seul recul, de sa fenêtre jusqu'à la rue ; il ralentit devant elle, il ne s'arrête jamais."""
    return math.exp(float(_KF(t)))
def cf(t): k=kf(t); u=max(0,(1/k-1/.932)/(1/KR9-1/.932)); return mix(540,CX9,u),mix(570,CY9,u)
def pas_v(t):
    """Elle fait deux petits pas vers la droite, dans sa fenêtre."""
    a=sm(22.0,22.6,t)*(1-sm(24.6,25.2,t)); return 44*TH.avance(22.0,25.1,t,.35,.45),-3.2*a*abs(math.sin(math.pi*1.25*(t-22.0))),(1.6*a*math.sin(math.pi*1.25*(t-22.0))+.7*math.sin(1.5*(t-22.0))*sm(22.3,23.2,t)*(1-sm(26.4,27.2,t)))
def kr(k): return min(1.,1.664/(1/k+1.521))
def FA(t,q): x,y=cf(t); return pose(x,y,kf(t),*CF,q)
def mur8(t,q):
    k=kr(kf(t)); x,y=cf(t); w=min(1,max(0,(1-k)/.34)); return pose(mix(660,x,w),mix(640,y,w),k*pousse7(t),660,640,q)
def pts(P,n=700):
    P=np.asarray(P,float); P=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],n,endpoint=False); Q=np.c_[np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])]
    a=np.sum(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]); Q=Q if a>0 else Q[::-1]; return np.roll(Q,-int(np.argmin(Q[:,1])),axis=0)
@functools.lru_cache(None)
def contour_ombre():
    from shapely.geometry import Polygon as PG
    from shapely.ops import unary_union as UU
    k=12.4; x,y=668,300+138*k; a=PG([(u*k+x,v*k+y) for u,v in buste()]).buffer(0); m=lambda P: P+[(-u,v) for u,v in P[-2::-1]]; r=math.radians(-2); H=lisse_c(m(A2_CHAP)); H=[(x-.6*k+k*(u*math.cos(r)-v*math.sin(r)),y-127.2*k+k*(u*math.sin(r)+v*math.cos(r))) for u,v in H]
    G=UU([a,PG(H).buffer(0)]).intersection(PG([(-2000,-2000),(3000,-2000),(3000,1128),(-2000,1128)])); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area); return pts(G.exterior.coords)
from rouble import CHAP as A2_CHAP
def lisse_c(P): return [(float(a),float(b)) for a,b in np.array(P)]+[(15,2.0),(0,-.3),(-15,2.0)]
@functools.lru_cache(None)
def contours_elle():
    """(la vieille, son écharpe) en points de la façade."""
    V='rgb(1,2,3)'; z=usuriere_(90,-34,rouge=V); L=re.findall(r'<path d="([^"]*)" fill="([^"]*)"',z); from shapely.geometry import Polygon as PG; from shapely.ops import unary_union as UU
    def poly_s(d): return UU([PG([(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+) (-?[\d.]+)',q)]).buffer(0) for q in d.split('Z') if q.count('L')>2])
    noir_=UU([poly_s(d) for d,c in L if c!=V]+[poly_s(d) for d,c in L if c==V]); r=[poly_s(d) for d,c in L if c==V][0]; bas=PG([(-90,-200),(90,-200),(90,-16.5),(-90,-16.5)])
    f=lambda G: pts([(WX+126+a*6.3,WY+128+138*6.3+b*6.3) for a,b in max(getattr(G,'geoms',[G]),key=lambda q:q.area).exterior.coords]); return f(noir_.intersection(bas)),f(r)
def reperes(P,n=140):
    """Le contour, découpé aux mêmes repères : bas gauche, cou, sommet, cou, bas droit. Deux silhouettes se transforment alors sans fondre."""
    P=np.asarray(P,float); y1,y0=P[:,1].max(),P[:,1].min(); H=y1-y0; b=P[P[:,1]>y1-.012*H]; bl,br=b[b[:,0].argmin()],b[b[:,0].argmax()]; m=None
    for y in np.linspace(y0+.26*H,y0+.60*H,60):
        q=P[np.abs(P[:,1]-y)<.012*H]
        if len(q)>1 and (m is None or np.ptp(q[:,0])<m[0]): m=(np.ptp(q[:,0]),q[q[:,0].argmin()],q[q[:,0].argmax()])
    ix=lambda q: int(np.argmin(np.hypot(*(P-q).T))); I=[ix(bl),ix(m[1]),int(P[:,1].argmin()),ix(m[2]),ix(br)]
    if (I[1]-I[0])%len(P)>(I[4]-I[0])%len(P): P=P[::-1]; I=[len(P)-1-i for i in I]
    o=[]
    for a,b in zip(I,I[1:]+I[:1]):
        s_=np.roll(P,-a,0)[:(b-a)%len(P)+1]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(s_,axis=0).T))]; u=np.linspace(0,d[-1],n,endpoint=False); o.append(np.c_[np.interp(u,d,s_[:,0]),np.interp(u,d,s_[:,1])])
    return np.vstack(o)
def ecran(P,k,X,Y,x0,y0): return np.c_[X+k*(P[:,0]-x0),Y+k*(P[:,1]-y0)]
def chemin_(P): return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in P)+'Z'
def teinte(a,b,u): f=lambda h: [int(h[i:i+2],16) for i in (1,3,5)]; return '#%02x%02x%02x'%tuple(round(mix(p_,q_,u)) for p_,q_ in zip(f(a),f(b)))
def ombre_elle(t):
    """L'ombre au chapeau devient la vieille : le même contour qui se tasse ; la cocarde devient l'écharpe."""
    u=sm(21.15,22.35,t); k0=kr(kf(t)); k=k0*pousse7(t); x,y=cf(t); w=min(1,max(0,(1-k0)/.34)); A=ecran(reperes(contour_ombre()),k,mix(660,x,w),mix(640,y,w),660,640); E,R_=contours_elle(); vx,vy,an_=pas_v(t); r_=math.radians(an_); O0=np.array([WX+126,WY+128+138*6.3]); T_v=lambda P: (P-O0)@np.array([[math.cos(r_),math.sin(r_)],[-math.sin(r_),math.cos(r_)]])+O0+np.array([vx,vy]); B_=ecran(T_v(reperes(E)),kf(t),x,y,*CF); C=ecran(T_v(R_),kf(t),x,y,*CF)
    if u>=1: return FA(t,au(WX+126+vx,WY+128+138*6.3+vy,6.3,g(f'rotate({pas_v(t)[2]:.2f})',usuriere_(90,-34))))
    P=A*(1-u)+B_*u; c=A.mean(0); an=np.linspace(0,2*math.pi,700,endpoint=False)-math.pi/2; kk=12.4*k; cx,cy=ecran(np.array([[668-.6*12.4+5.9*12.4,300+138*12.4-127.2*12.4-11.2*12.4]]),k,mix(660,x,w),mix(640,y,w),660,640)[0]
    r0=np.c_[cx+2.05*kk*np.cos(an),cy+2.05*kk*np.sin(an)]; Q=r0*(1-u)+C*u; s=p(chemin_(P),teinte(OMB,J8,u),op=mix(.80,1,u))
    if u<.3: s+=g('scale(1)',mur8(t,re.sub('fill="'+J8+'"','fill="none"',chapeau_n(668-.6*12.4,300+138*12.4-127.2*12.4,12.4,-2,fil=J3))),1-u/.3)
    if u<.35: s+=p(chemin_(np.c_[cx+2.75*kk*np.cos(an),cy+2.75*kk*np.sin(an)]*(1-u)+C*u),J0,op=1-u/.35)
    return s+p(chemin_(Q),RD)
BIAIS=lambda: D([(WX-900,WY-900),(WX+WW+900,WY-900),(WX+WW+900,WY-472),(WX-900,WY+872)],J3,.4)      # le haut de la pièce, dans l'ombre
def interieur8(): return murT(WX-900,WY-900,WX+WW+900,WY+WH+900,J1,J2,84,1.5)+BIAIS()
AUTRES=[(i,j) for i in range(-5,5) for j in range(-3,1) if (i,j)!=(0,0)]
def eteint(i,j):
    return {(1,0):24.15,(-1,0):24.5,(0,-1):24.95,(-1,-1):25.25,(-2,0):24.8,(1,-1):24.7,(-2,-1):25.0,(-3,0):24.9}.get((i,j),0.)
@functools.lru_cache(None)
def facade8():
    """La façade, percée d'une seule fenêtre : peu de fenêtres, grandes ; en bas, le soubassement et la porte rouge."""
    x0,x1,y0,y1=-5600,6700,-6400,RUE8; s=bloc(x0,y0,x1-x0,y1-y0,J5,a=0); R=random.Random(4)
    for j in range(-3,1): s+=bloc(x0,60+j*PY,x1-x0,38,J6,a=0)+bloc(x0,52+j*PY,x1-x0,9,J4,a=0)
    for i in range(520): x,y=R.uniform(-3000,2400),R.uniform(-1500,1500); s+=trait(x,y,x+R.uniform(40,130),y+2,2.6,J6,R)
    for i,j in AUTRES: x,y=WX+i*PX,WY+j*PY; s+=fenetre_ext(x,y,WW,WH,bloc(x,y,WW,WH,J8,a=0)+D([(x+30,y+WH),(x+190,y),(x+260,y),(x+100,y+WH)],J7,.6))
    yb=1130; s+=bloc(x0,yb,x1-x0,y1-yb,J6,a=0)+bloc(x0,yb-22,x1-x0,24,J4,a=0)
    for k in range(1,5): y=yb+k*(y1-yb)/5; s+=tr(f'M{x0} {y:.0f}H{x1}',J8,6)
    for k in range(5):
        for x in range(-3000+(k%2)*170,2400,340): s+=tr(f'M{x} {yb+k*(y1-yb)/5:.0f}v{(y1-yb)/5:.0f}',J8,6)
    return s
def allumees8(t,n):
    s=''
    for i,j in AUTRES:
        if t<eteint(i,j):
            x,y=WX+i*PX,WY+j*PY
            if n: s+=bloc(x,y,WW,WH,BL,a=0)
            else: c=(J1,J2,J2)[(i*3+j)%3]; s+=bloc(x,y,WW,WH,c,a=0)+D([(x,y),(x+110,y),(x+60,y+WH),(x,y+WH)],J4)+D([(x+WW,y),(x+WW-110,y),(x+WW-60,y+WH),(x+WW,y+WH)],J4)+bloc(x+WW*.70,y,11,WH,J8,a=0)+bloc(x,y+WH*.24,WW,11,J8,a=0)+tr(f'M{x} {y}h{WW}v{WH}h{-WW}Z',J8,12)
    return s
X9,Y9,K9=TH.X9,TH.Y9,TH.K9
def RU(t,q):
    """La rue est dans le même plan que la façade : ses points sont ceux de la dernière image (theorie.py)."""
    x,y=cf(t); return pose(x,y,kf(t)/KR9,CX9,CY9,q)
TROU=lambda q: f'<clipPath id="trou8"><path clip-rule="evenodd" d="M-9000 -9000H9000V9000H-9000ZM{WX} {WY}V{WY+WH}H{WX+WW}V{WY}Z"/></clipPath><g clip-path="url(#trou8)">{q}</g>'
def appui(t):
    X,Y,W,H=WX,WY,WW,WH; s=geranium(X+W-58,Y+H+8,.62,random.Random(5)); m=t*1.4
    for i,(x,n) in enumerate(((396,7),(446,4),(350,3))):
        for j in range(n): s+=el(x,Y+H+8-j*9,22,6.5,J5)+el(x,Y+H+4-j*9,22,6.5,J2 if j<n-1 else J1)
    return s
def cadre8(): X,Y,W,H=WX,WY,WW,WH; return bloc(X+W*.70,Y,11,H,J8,a=0)+bloc(X,Y+H*.24,W,11,J8,a=0)+tr(f'M{X} {Y}h{W}v{H}h{-W}Z',J8,12)
def bord8(): X,Y,W,H=WX,WY,WW,WH; return bloc(X-46,Y-54,W+92,30,J6,a=0)+bloc(X-52,Y-60,W+104,9,J5,a=0)+bloc(X-26,Y-26,W+52,20,J7,a=0)+bloc(X-52,Y+H+8,W+104,26,J5,a=0)+bloc(X-44,Y+H+34,W+88,14,J8,a=0)
def lui9(t,yaw=0.): v=1-sm(26.8,27.2,t); return au(X9,Y9,K9,g(f'rotate({.5*math.sin(1.1*t)*v:.2f}) scale(1 {1+.006*math.sin(2.1*t):.5f})',homme(yaw+5*math.sin(.8*t)*v,5,tete=0,torse=0)))
def decor9(t,lui=1):
    """La façade percée, la rue, lui : tout devant sa fenêtre."""
    return FA(t,TROU(facade8()+allumees8(t,0))+cadre8()+bord8()+appui(t))+(RU(t,TH.paves9()+TH.ombre9()) if kf(t)<.92 else '')+(RU(t,lui9(t)) if lui and kf(t)<.92 else '')
def lum9(t,n):
    X,Y,W,H=WX,WY,WW,WH; f=Z((X,Y),(X+W,Y),(X+W,Y+H),(X,Y+H)); s=TOUTC(NN)
    if n==1: s+=FA(t,f+Z((X-52,Y+H+8),(X+W+52,Y+H+8),(X+W+52,Y+H+34),(X-52,Y+H+34))+allumees8(t,1))+(RU(t,TH.eclaire9(.86,1110)) if kf(t)<.92 else '')
    else: s+=FA(t,Z((-6000,3806),(-20,760),(1100,190),(7000,-2800),(7000,3100),(-6000,3100))+O(540,570,mix(470,1150,sm(23.0,24.8,t)))+f+allumees8(t,1))+(RU(t,bloc(-3000,692,6000,3000,NN,a=0)+TH.eclaire9(1.25,1420)) if kf(t)<.92 else '')
    return s
def plan79(t):
    if t<T7R: return chambre7(t)
    a,b,c=chambre7_(t)
    k=kf(t); X,Y=cf(t); u=sm(21.3,22.3,t); fen=chemin_(ecran(np.array([(WX,WY),(WX+WW,WY),(WX+WW,WY+WH),(WX,WY+WH)],float),k,X,Y,*CF))
    if t<22.36: 
        m=mur8(t,mur7()); s=clip(fen,m+(FA(t,g('scale(1)',interieur8(),1)) if u>=1 else (clip(chemin_(volet(t)),FA(t,interieur8())) if u>0 else ''))+(mur8(t,ombre7(t)) if t<21.15 else ombre_elle(t))+mur8(t,T_(0,900*sm(21.25,22.3,t),lui7(t)+table7()+chambre_bas(t))))
    else: s=clip(fen,FA(t,interieur8())+ombre_elle(t))
    s+=decor9(t); cl=lum9(t,1)
    if t<22.36: cl+=clip(fen,PLEIN.replace(BL,NN)+mur8(t,b)+(clip(chemin_(volet(t)),PLEIN) if u>0 else ''))
    return s,cl,lum9(t,2)
def volet(t):
    """Son papier à elle remplace le sien : la limite est le bord de la lumière, qui traverse la pièce en biais."""
    u=sm(21.3,22.3,t); y=mix(1700,-900,u); return np.array([(-600,y+260),(1700,y-260),(1700,2600),(-600,2600)],float)
def chambre_bas(t): return lampe(128,1130,1.05)
# ================================================================ 9 → 11 : la suite existante, dans la nouvelle rue
TH.boutique_fixe=lambda: ''
TH.rue9=lambda t: pose(CX9,CY9,KR9,*CF,facade8()+bloc(WX,WY,WW,WH,J1,a=0)+interieur_c()+clip(rect(WX,WY,WX+WW,WY+WH),au(WX+126+44,WY+128+138*6.3,6.3,usuriere_(90,-34)))+cadre8()+bord8()+appui(t))+TH.paves9()+TH.ombre9()
@functools.lru_cache(None)
def interieur_c(): return clip(rect(WX,WY,WX+WW,WY+WH),interieur8())
def _lune(n,t): return pose(0,0,1,0,0,re.sub('^$','',lum_fixe(n)))
@functools.lru_cache(None)
def lum_fixe(n): return lum9(TH.T10,n)
TH.lune9=_lune
def plan1011_(t):
    r=TH.plan1011(t); return r
# ================================================================ 11 → 14 : l'escalier, une seule caméra
FO=1010.*1.09
NM_=13; ZP=Z0+NM_*GI+1.25; HF=NM_*HA; LAR=1.18; HP=7.          # la porte ; le palier
PRF=NM_*(GI+HA)                                                # la longueur dépliée des marches
_ZA=ZP-3.56
_CZ=_P([30.0,30.45,31.1,31.9,32.7,33.4,34.1,34.8,35.25,40.],[0,.004,.18*_ZA,.50*_ZA,.80*_ZA,_ZA,_ZA+.62,_ZA+1.30,_ZA+1.60,_ZA+1.60])
def cam12(t):
    """(z, hauteur de l'œil, inclinaison, x, y du point de fuite). Il monte sans jamais s'arrêter ; il ralentit seulement en approchant de la porte."""
    z=float(_CZ(t)); a=min(1,z/_ZA); b=min(1,max(0,(z-_ZA)/1.6)); h=mix(mix(1.62,HF+.75,a),HF+1.055,b)+.022*abs(math.sin(math.pi*2.0*(t-30.55)))*sm(30.5,30.8,t)*(1-.55*sm(33.0,34.0,t))*(1-sm(34.5,35.2,t))
    return z,h,mix(-5,0,sm(31.2,33.6,t)),mix(560,540,a)
class C12:
    def __init__(s,t): s.z,s.h,s.r,s.vx=cam12(t)
    def __call__(s,x,h,z): d=max(.16,z-s.z); return s.vx+FO*(x-.0)/d,640-FO*(h-s.h)/d
    def pol(s,*L): return [s(*a) for a in L]
    def rot(s,q): return g(f'rotate({s.r:.2f} 560 700)',q) if abs(s.r)>.01 else q
TUL_M='#5f0f1a'; PAS_M=.2066
def tulipes_m(c,h,z):
    X,Y=c(0,h+HA*.40,z); k=FO/(z-c.z); return ''.join(tulipe(X+(j+.5)*PAS_M*k,Y,HA*.60*k/31,TUL_M) for j in range(-3,3))
def marches_(c,n=0):
    s=''
    for i in range(NM_-1,-1,-1):
        z=Z0+i*GI; h=i*HA
        if z+GI<c.z+.18: continue
        q=c.pol; T3=lambda a,b,cc,w0,w1: D(q((w0,a,b),(w1,a,b),(w1,a,cc),(w0,a,cc)),0)
        s+=D(q((-LAR,h+HA,z),(LAR,h+HA,z),(LAR,h+HA,z+GI),(-LAR,h+HA,z+GI)),J2)+(D(q((-LAR,h,z),(LAR,h,z),(LAR,h+HA,z),(-LAR,h+HA,z)),J5) if z>c.z+.18 else '')
        s+=D(q((-.62,h+HA,z),(.62,h+HA,z),(.62,h+HA,z+GI),(-.62,h+HA,z+GI)),RD)+((D(q((-.62,h,z),(.62,h,z),(.62,h+HA,z),(-.62,h+HA,z)),RS)+tulipes_m(c,h,z)+D(q((-LAR,h+HA-.022,z-.005),(LAR,h+HA-.022,z-.005),(LAR,h+HA+.002,z-.005),(-LAR,h+HA+.002,z-.005)),J1 if i<7 else J2)) if z>c.z+.18 else '')
    return s
def palier_(c):
    q=c.pol; z0=ZP-1.25; s=D(q((-LAR,HF,z0),(LAR,HF,z0),(LAR,HF,ZP),(-LAR,HF,ZP)),J4)
    for i in range(1,9): z=mix(z0,ZP,i/9); a,b=q((-LAR,HF,z),(LAR,HF,z)); s+=tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}',J8,2.4)
    return s+D(q((-.62,HF,z0),(.62,HF,z0),(.62,HF,ZP),(-.62,HF,ZP)),RD)
def rect_porte(c):
    a=c(-.4275,HF+2.02,ZP); b=c(.4275,HF,ZP); return a[0],a[1],b[0],b[1]
PM=2*LAR*309/8                                                 # l'écart des tulipes : le même sur les trois murs, et il tourne juste dans les angles
RANGS=[374+84*j for j in range(40)]                             # les hauteurs des rangs au-dessus du palier (309 points par mètre)
def fond12(c,t):
    """Le mur du palier : le papier, le lambris (à la hauteur des murs de côté), la cloche."""
    k=FO/(ZP-c.z); x0,y0=c(0,HF,ZP); W=lambda q: g(f'translate({x0:.2f} {y0:.2f}) scale({k/309:.5f})',q); L=LAR*309
    s=bloc(-L,-2200,2*L,2200,J5,a=0)+''.join(tulipe(-L+PM*(i+(.75 if j%2 else .25)),-y,1.55,J7) for j,y in enumerate(RANGS) if y<2150 for i in range(8))
    s+=bloc(-L,-303,2*L,303,J7,a=0)+bloc(-L,-324,2*L,21,J5,a=0)+''.join(bloc(x,-262,96,214,J8,a=0)+bloc(x+5,-256,91,208,J6,a=0) for x in (-L+14,-L+124,L-220,L-110))+bloc(-L,-18,2*L,18,J8,a=0)
    ph=t-32.3; an=(20*math.exp(-.8*ph)*math.sin(2*math.pi*2.1*ph) if ph>0 else 0)
    s+=cloche(-262,-560,1.05,an)
    if ph>0:
        for i in range(4):
            d=(ph-i*.38)
            if 0<d<.7: s+=''.join(tr(f'M{-262+sg*(66+70*d):.0f} {-530:.0f}q{sg*14} 28 0 56',J1,3.2*(1-d/.7)+.01) for sg in (-1,1))
    return W(s)
def cloche_m(c,t):
    k=FO/(ZP-c.z); x0,y0=c(0,HF,ZP); ph=t-32.3; an=(20*math.exp(-.8*ph)*math.sin(2*math.pi*2.1*ph) if ph>0 else 0); return g(f'translate({x0:.2f} {y0:.2f}) scale({k/309:.5f})',re.sub('#[0-9a-fA-F]{6}',BL,cloche(-262,-560,1.05,an)))
def tulipe_mur(c,sg,h,z,t_):
    """Une tulipe posée sur un mur de côté, dans la vraie perspective."""
    d=z-c.z; u=1.55/309; X,Y=c(sg*LAR,h,z); return g(f'matrix({FO*LAR/d/d*u*1.0:.5f} {-sg*FO*(h-c.h)/d/d*u*-1:.5f} 0 {FO/d*u:.5f} {X:.1f} {Y:.1f})',tulipe(0,0,1,t_))
def leaf(t): return sm(34.36,34.9,t)*.62+.38*sm(35.30,35.62,t)
def porte14(c,t):
    """La porte, dans les points de la planche 14 (286-800 × 96-1232), posée sur le mur. Elle s'ouvre vers l'intérieur ; la chaîne se tend, puis casse."""
    X0,Y0,X1,Y1=286,96,800,1232; a,b,c_,d=rect_porte(c); k=(d-b)/(Y1-Y0); o=leaf(t); F=mix(X0+2,474,min(1,o/.62)) if o<=.62 else mix(474,X1-30,(o-.62)/.38); e=22*min(1,o/.62)+20*max(0,(o-.62)/.38)
    W=lambda q: g(f'translate({(a+c_)/2:.2f} {d:.2f}) scale({k:.5f}) translate(-543 -1232)',q)
    s=bloc(X0-44,Y0-44,X1-X0+88,Y1-Y0+44,J8,a=0)
    if o>.002:
        a0,b0,c0,d0=rect_porte(C12(35.36)); k0=(d0-b0)/(Y1-Y0); v=pose(543,Y1-60/k0,.62/k0,540,1140,fond15())      # la même pièce que celle où l'on entre
        if t<35.36: v+=vieille14(t)
        s+=clip(rect(X0,Y0,X1,Y1),v)
    q=lambda u,w: (mix(X1,F,u),mix(Y0,Y1,w)+(e*u*(1-2*w))); P=lambda a_,b_,c2,d_,tt: D([q(a_,b_),q(c2,b_),q(c2,d_),q(a_,d_)],tt); s+=P(0,0,1,1,RD)+''.join(P(.15,b_,.85,d_,J8)+P(.165,b_+.007,.84,d_,RS) for b_,d_ in ((.05,.42),(.50,.95)))
    if o>.01: s+=D([q(1,0),(F-20*min(1,o*3),q(1,0)[1]-3),(F-20*min(1,o*3),q(1,1)[1]+3),q(1,1)],J3)
    bx=mix(X1,F,.875); s+=el(bx,700,17*abs(X1-F)/326 if F>474 else 17,17,J2)+el(bx,700,17*abs(X1-F)/326 if F>474 else 17,17,'none',J8,4)
    if o>.05: s+=chaine14(t,F)
    return W(s),k,F,W
def vieille14(t):
    """Elle ne glisse pas : elle est là, dans l'ombre de la porte, et avance la tête pour voir."""
    a=-3.4*sm(34.75,35.15,t)+2.2*(1-sm(34.45,34.8,t))+5*chute(35.30,35.7,t); return g(f'rotate({a+.4*math.sin(3*t):.2f} 420 1236)',au(444,268+138*5.9,5.9,usuriere_(-90,34))+D([(322,1030),(520,1030),(520,1236),(296,1236),(313,1090)],J8))
def chaine14(t,F):
    X0=286; A,B=(X0-22,560),(F+46,540); x=t-35.30; pl=lambda X,Y: bloc(X-19,Y-30,38,60,J2,a=4)+el(X,Y-18,4,4,J8)+el(X,Y+18,4,4,J8); s=pl(*A)
    m=lambda P: ''.join(en_o((a+c)/2,(b+d)/2,math.degrees(math.atan2(d-b,c-a)),math.hypot(c-a,d-b)*.74,8.6 if i%2 else 2.2) for i,((a,b),(c,d)) in enumerate(zip(P,P[1:])))
    if x<=0:
        n=15; L=math.hypot(B[0]-A[0],B[1]-A[1]); fl=max(18,math.sqrt(max(0,300**2-L*L))*.62); s+=pl(*B)+m([(mix(A[0],B[0],i/n),mix(A[1],B[1],i/n)+fl*4*(i/n)*(1-i/n)) for i in range(n+1)])
    else:
        th=mix(.1,math.pi/2,min(1,(x/.16)**1.4))+.7*math.exp(-3*x)*math.sin(12*x); P=[A]
        for i in range(8): P.append((P[-1][0]+19*math.cos(th+.05*i*math.exp(-3*x)),P[-1][1]+19*math.sin(th)))
        s+=m(P)
    return s
C_LUI=points(homme(180,5)); _hc=np.array([(-1.5,-6),(1.5,-6),(1.5,8),(2.5,22),(1.7,35),(3.3,43),(-1.6,44),(-1.5,36),(-.7,22),(-1.5,5),(-5,3.3),(-5,-3.3),(2.4,-3.7),(7,-4.4),(11.6,-7),(14.9,-10.4),(17.3,0),(14.6,12.2),(11.2,7.4),(6.6,4.2),(2.2,3.6)])*1.05
_a=math.radians(-58); H_HA=np.c_[_hc[:,0]*math.cos(_a)-_hc[:,1]*math.sin(_a),_hc[:,0]*math.sin(_a)+_hc[:,1]*math.cos(_a)]*[-1,1]+[40,-78]
def profil(l):
    """Un point du sol déplié : les marches, le palier, puis le mur."""
    n=GI+HA
    if l<PRF: i=math.floor(l/n); r=l-i*n; return (i*HA+r,Z0+i*GI) if r<HA else ((i+1)*HA,Z0+i*GI+r-HA)
    l-=PRF
    return (HF,Z0+NM_*GI+l) if l<1.25 else (HF+l-1.25,ZP-.01)
def l_de_z(z):
    if z<Z0+NM_*GI: return (z-Z0)/GI*(GI+HA)
    return PRF+z-Z0-NM_*GI
def ombre12(c,t):
    """Son ombre et celle de la hache, devant lui : elles montent les marches, puis la porte."""
    base=l_de_z(c.z+Z0)+.02; dx=.30*sm(33.8,34.8,t); bal=.05*math.sin(math.pi*2.1*(t-30.55))*(1-sm(34.0,34.9,t))+.02*math.sin(2.2*t)*sm(34.0,34.6,t); S_=''
    for P,tt in ((C_LUI,1),(H_HA,0)):
        P=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],1500); X=np.interp(u,d,P[:,0]); Y=np.interp(u,d,P[:,1]); o=[]; e12=sm(31.6,33.0,t); kl=mix(mix(.0235,.0300,e12),.0178,sm(33.75,34.7,t))
        for x,y in zip(X,Y):
            l=base-y*kl; h,z=profil(l)
            if tt and y<-100 and l<PRF-.1: e=min(1,(-100-y)/8); h,z=mix(h,(l/(GI+HA)+.42)*HA,e),mix(z,Z0+(l/(GI+HA)+.05)*GI,e)
            if z-c.z<.2: h,z=c.h-1.62,c.z+.2
            o.append(c(x*.0150+.02+bal+dx,h,z))
        S_+=p(chemin_(o),J8,op=.84)
    return S_
def escalier(t):
    c=C12(t); q=c.pol; s=TOUTC(J8); zf=ZP; Zf=Z0+NM_*GI; cz=c.z+.18
    for sg in (-1,1):
        s+=D(q((sg*LAR,-1,cz),(sg*LAR,HF-.2,zf),(sg*LAR,HP,zf),(sg*LAR,HP,cz)),J6 if sg<0 else J7)
        for j in range(-26,40):
            h=HF+(374+84*j)/309
            if h>HP-.08: break
            for i in range(28):
                z=ZP-PM/309*(i+((.25 if j%2 else .75) if sg<0 else (.75 if (j+1)%2 else .25)))
                if z<cz+.22: break
                if h>min(HF,(z-Z0)/GI*HA)+1.17: s+=tulipe_mur(c,sg,h,z,J7 if sg<0 else J8)
        zb=max(cz,.55); H_=lambda z: min(HF,(z-Z0)/GI*HA); b=lambda h0,h1,cc: D(q((sg*LAR*.995,H_(zb)+h0,zb),(sg*LAR*.995,HF+h0,max(Zf,zb)),(sg*LAR*.995,HF+h0,zf),(sg*LAR*.995,HF+h1,zf),(sg*LAR*.995,HF+h1,max(Zf,zb)),(sg*LAR*.995,H_(zb)+h1,zb)),cc)
        s+=b(-.6,.98,J8)+b(.98,1.05,J5)
        for i in range(-1,17):
            z=Z0+i*GI+.08
            if z>cz: h=H_(z); h2=H_(z+.2); s+=D(q((sg*LAR*.99,h+.24,z),(sg*LAR*.99,h2+.24,z+.2),(sg*LAR*.99,h2+.86,z+.2),(sg*LAR*.99,h+.86,z)),J6)
    s+=fond12(c,t)+D([(-3000,-3000),(4000,-3000),(4000,4000),(-3000,4000)],J8,.50*sm(31.6,34.2,t)); po,k,F,W=porte14(c,t); s+=po+palier_(c)+marches_(c)
    if t<35.4: s+=ombre12(c,t)
    a,b,c_,d=rect_porte(c); o=leaf(t); fan=''; Lm=''
    if o>.01:                                                   # la lumière de la fente, sur le palier
        x0=-.4275; x1=mix(x0,x0+.855*(F-20-286)/514,1); P=q((x0,HF,ZP),(x1,HF,ZP),(x1-.02,HF,max(cz,ZP-1.2)),(x0-.35,HF,max(cz,ZP-1.2))); s+=D(P,J1,.9) if t<35.4 else D(P,J1); fan=Z(*P); Lm=W(Z((286,96),(F,96),(F,1232),(286,1232)))
    # la lumière : un seul faisceau étroit, sur le tapis ; puis il se resserre sur la porte et la cloche ; tout le reste est la nuit
    v=sm(31.4,33.0,t); sp=sm(33.7,34.5,t); vac=.02*math.sin(6.1*t)+.015*math.sin(10.3*t); ser=sm(32.6,34.2,t); zh=max(Zf,cz); hh=H_(cz)-.1 if cz<Zf else HF
    cl=Z(*q((-.62,hh,cz),(.62,hh,cz),(.55,HF+.02,zh),(.50,HF+.02,ZP),(-.50,HF+.02,ZP),(-.55,HF+.02,zh)))
    pg,pd=-.4275,.4275; bas=lambda a,b: Z(*q((pg,HF,ZP),(pd,HF,ZP),(pd,HF+b,ZP),(pg,HF+a,ZP)))
    cl+=bas(mix(.75,1.55,v)-.55*sp+vac,mix(1.0,2.0,v)-.55*sp+vac)
    if sp>0: cl=clip(rect(-900,mix(-900,1500,sp),2000,2600),cl) if sp<1 else ''
    cl+=fan+Lm
    de=Z(*q((-.95,hh-.6,cz),(.95,hh-.6,cz),(.80,HF,zh),(.80,HF,ZP),(-.80,HF,ZP),(-.80,HF,zh)))+bas(2.02,2.02)+cloche_m(c,t)+fan+Lm
    return c.rot(s),TOUTC(NN)+c.rot(cl),TOUTC(NN)+c.rot(de)
# ---- 11 → 12 : il sort la hache, la doublure se plie en marches
TM0,TM1=29.85,30.95
def plan1112(t):
    """La doublure rouge du manteau et le tapis ont la même forme : elle se plie, marche après marche, d'en bas jusqu'à la porte ; puis les pans du manteau s'écartent."""
    M=TH.plan1011(t); E=escalier(max(t,30.4) if t<30.4 else t)
    fold=sm(TM0+.12,TM0+.72,t); ouvre=sm(TM0+.50,TM1+.12,t); y=mix(1420,330,fold); c=C12(max(t,30.4)); q=c.pol; r=math.radians(c.r)
    R2=lambda P: [(560+(a-560)*math.cos(r)-(b-700)*math.sin(r),700+(a-560)*math.sin(r)+(b-700)*math.cos(r)) for a,b in P]
    g_,d_=TH.bords(1.); gl=1+.075*max(0,t-27.4)/(TH.FIN2-27.4); G=lambda P: [(540+(a-540)*gl,560+(b-560)*gl) for a,b in P]; g_,d_=G(g_),G(d_)
    H_=lambda z: (z-Z0)/GI*HA; zz=[Z0+NM_*GI,3.4,2.0,.62]; T1=R2(q(*[(-.62,H_(z),z) for z in zz])); T2=R2(q(*[(.62,H_(z),z) for z in zz])); u=sm(TM0,TM0+.62,t)
    m=lambda A,B,v: [(mix(a[0],b[0],v),mix(a[1],b[1],v)) for a,b in zip(A,B)]; L_=m(g_,T1,u); Rr=m(d_,T2,u); w=1500*ouvre**1.6; L_=[(a-w*(.35+.65*i/3),b) for i,(a,b) in enumerate(L_)]; Rr=[(a+w*(.35+.65*i/3),b) for i,(a,b) in enumerate(Rr)]
    top=[(L_[0][0],L_[0][1]-1400*ouvre),(Rr[0][0],Rr[0][1]-1400*ouvre)]; trou=[*Rr[::-1],top[1],top[0],*L_]; T=poly(trou); ht=1700*chute(TM0-.20,TM0+.30,t)
    el_=sm(TM0-.12,TM0+.12,t); ba=(1-math.exp(-6*max(0,t-TM0)))*3.2*math.sin(7*(t-TM0)); m2=lambda a,b: mix(a,b,el_); bo=f'M540 40C{m2(500,512):.0f} 220 {m2(452,496):.0f} {m2(360,340):.0f} {m2(440,492):.0f} {m2(470,430):.0f}Q{m2(470,520):.0f} {m2(560,520):.0f} {m2(528,556):.0f} {m2(512,430):.0f}C{m2(545,566):.0f} {m2(400,340):.0f} 552 240 548 40'
    a0=2.8*math.sin(2.3*(t-28.9))*math.exp(-.3*max(0,t-28.9)); lien=g(f'rotate({a0+ba:.2f} 540 60)',tr(bo,J8,13)+tr(bo,J1,5))
    dou=pose(540,560,gl,540,560,TH.doublure()+lien+T_(0,ht,g(f'rotate({a0:.3f} 540 60)',g('translate(484 482) rotate(5) scale(15.4)',hache())))) if fold<1 else ''
    s=TOUTC(J8)+clip(T,(dou if fold<1 else '')+clip(rect(-3000,y,4000,3000),E[0]) if fold<1 else E[0])
    bt=''; 
    for y_ in TH.BOUT:
        yb=700+(y_+62)*TH.KF; xb=540+3.3*TH.KF+(TH.ouv_x(yb)-540)*1.02; (xb,yb),=G([(xb,yb)]); xb+=-120*u+w; 
        if xb<1200: s+=el(xb+5,yb+6,33,33,J8)+el(xb,yb,31,31,J3)+el(xb,yb,21,21,'none',J5,4.6)+el(xb-8,yb,4.6,4.6,J8)+el(xb+8,yb,4.6,4.6,J8); bt+=O(xb,yb,42)
    if ouvre<.9: s+=tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in [top[0]]+L_),J2,7)+tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in [top[1]]+Rr),J2,7)
    bas=clip(rect(-3000,y,4000,3000),E[1]) if fold<1 else E[1]; cl=TOUTC(NN)+clip(T,(clip(rect(-3000,-3000,4000,y),Z((540,40),(760,40),(960,820),(330,1120),(250,760))) if fold<1 else '')+bas); de=TOUTC(NN)+clip(T,(clip(rect(-3000,-3000,4000,y),PLEIN) if fold<1 else '')+(clip(rect(-3000,y,4000,3000),E[2]) if fold<1 else E[2]))
    for P_ in (L_,Rr): de+=Z(*[(a-5,b) for a,b in P_],*[(a+5,b) for a,b in P_[::-1]])
    return s,cl,de+bt
# ================================================================ 15, 16 : le mur, l'ombre de la hache ; le plancher
CHOC=36.28; TP0,TP1=36.36,36.92; PLANTE=36.86
def fond15(): return murT(-404,-20-12*96*.92,1484,1140,J1,J2,96,1.7)+bloc(-404,1120,1888,26,J8,a=0)+bloc(-404,1112,1888,10,J0,a=0)+planches(1146,540,900,RS,ec=190,t=J8)
def mur15(t):
    s=fond15()
    # l'ombre se lève, énorme, au milieu ; elle s'arrête ; elle s'abat
    lev=1-(1-min(1,max(0,(t-35.50)/.42)))**2.2; ab=chute(36.08,CHOC,t); an=mix(mix(58,0,lev)+5*sm(35.86,36.08,t),-31,ab); P=(1500,1480)
    o=g(f'translate({P[0]} {P[1]}) rotate({an:.2f}) translate({-P[0]} {-P[1]}) translate(680 420) rotate(-37) scale(-29 29)',re.sub(J0+'|'+J3,J8,hache())); return s+g('scale(1)',re.sub(J8,OMB,o),.88)
def foulard15(t):
    """Son écharpe : elle entre par la droite au moment du coup, vole, retombe lentement et se pose sur le plancher. (en points du mur ; le plancher continue dessous)"""
    x=t-CHOC+.06
    if x<=0: return ''
    u=min(1,x/.78); X=mix(1220,300,1-(1-u)**1.7)+26*math.sin(9*u)*(1-u); Y=mix(470,1360+1130,u**1.75)-150*math.sin(math.pi*min(1,u*1.6))*(u<.625); a=mix(70,-14,u)+24*math.sin(8*u)*(1-u)
    return (g(f'translate({X+60*(1-u)*9+10:.1f} {Y+90*(1-u)*9+16:.1f}) rotate({a:.1f}) scale(1.75)',re.sub('#[0-9a-fA-F]{6}',J8,echarpe_(0,0,1,0)),.5) if u>.8 else '')+echarpe_(X,Y,1.75,a)
def p16_(t):
    R=random.Random(6); s=bloc(-20,-20,1140,1420,RS,a=0)
    LX=lambda i,y: 540+190*i*(y+1360-900)/500                 # les mêmes lames que sous le mur du 15 : le plancher continue
    for i in range(-7,8): s+=tr(f'M{LX(i,-20):.0f} -20L{LX(i,1400):.0f} 1400',J8,5)+''.join((lambda y,v: trait(LX(i+v,y),y,LX(i+v,y+90),y+90,3.4,J6,R))(R.uniform(0,1280),R.uniform(.1,.9)) for _ in range(5))
    u=sm(PLANTE-.01,PLANTE+.14,t); w=sm(36.98,37.42,t)
    if u>0:
        F=np.array([(560,770),(520,850),(566,905),(486,1000),(530,1070),(430,1200),(450,1270),(360,1420),(470,1420),(548,1290),(530,1220),(610,1090),(574,1010),(640,920),(600,860),(640,775)],float); c=np.array([590.,790.]); G_=c+(F-c)*u
        for P in ([(520,985),(420,960),(370,1000),(250,985),(372,1024),(430,990),(500,1012)],[(610,1085),(700,1060),(760,1110),(890,1090),(766,1138),(700,1090),(600,1118)],[(610,850),(720,800),(790,822),(720,828),(640,884)]): Q=c+(np.array(P,float)-c)*u; s+=T_(-4,-2,D(Q,J2))+D(Q,J8)
        s+=T_(-7,-3,D(G_,J2))+D(G_,J8)
    a=chute(PLANTE-.27,PLANTE,t); b=chute(37.22,37.62,t); h=(1-a)*2000+b*1900; v=2.2*math.exp(-8*(t-PLANTE))*math.sin(48*(t-PLANTE)) if t>PLANTE else 0
    s+=T_(.55*h,-h,g(f'translate(700 330) rotate({62+v:.2f}) scale(26 26)',hache()))
    x=t-PLANTE
    if 0<x<.8:
        for X,Y,vx,vy,l,aa in ((600,790,-900,-700,60,-40),(640,800,700,-900,74,30),(590,800,-1300,-200,44,-70),(660,810,900,-300,50,60),(600,780,-300,-1100,38,-12),(650,790,300,-1300,56,80)): s+=g(f'translate({X+vx*x:.0f} {Y+vy*x+2600*x*x:.0f}) rotate({aa+700*x:.0f})',S([(0,0,1),(l*.5,-7),(l,0,1),(l*.5,6)],J1))
    return s
FENTE=np.array([(560,770),(520,850),(566,905),(486,1000),(530,1070),(430,1200),(450,1270),(360,1420),(470,1420),(548,1290),(530,1220),(610,1090),(574,1010),(640,920),(600,860),(640,775)],float)
def plan1417(t):
    """14 → 15 : la porte cède, on entre ; le mur éclairé remplit l'image. 15 → 16 : on suit la hache jusqu'au plancher."""
    if t<35.86:
        E=escalier(t); z=sm(35.36,35.86,t)
        if z<=0: return E
        c=C12(t); a,b,c_,d=rect_porte(c); P0=np.array([(a,b),(c_,b),(c_,d),(a,d)]); P1=np.array([(-60,-60),(1140,-60),(1140,1420),(-60,1420)],float); K=math.exp(z*math.log(3.2)); X,Y=mix((a+c_)/2-30,540,z),mix((b+d)/2,680,z); q=lambda s: pose(mix((a+c_)/2,540,z),mix((b+d)/2,640,z),K,(a+c_)/2,(b+d)/2,s)
        # derrière la porte : la pièce, déjà à sa place finale
        x0,y0,k=mix(286,0,0),0,0; bord=P0*1.; bord=np.array([(mix((a+c_)/2,540,z)+K*(u-(a+c_)/2),mix((b+d)/2,640,z)+K*(v-(b+d)/2)) for u,v in P0]); xf=mix(bord[0][0],bord[1][0],1)
        lf=leaf(t); F=mix(474,770,max(0,(lf-.62)/.38)); xf=bord[0][0]+(bord[1][0]-bord[0][0])*(F-20-286)/514; T=poly([(bord[0][0],bord[0][1]),(xf,bord[0][1]),(xf,bord[2][1]),(bord[0][0],bord[2][1])]); m=mur15(t); pi=pose(mix(bord[0][0]*.5+bord[1][0]*.5,540,z),mix(bord[2][1]-60,680+0,z),mix(.62,1,z),540,mix(1140,680,z),m)
        s=q(E[0])+(clip(T,pi+q(porte14(c,t)[3](elle15(t)))) if z>0 else ''); li=Z((bord[0][0],bord[0][1]),(xf,bord[0][1]),(xf,bord[2][1]),(bord[0][0],bord[2][1])); de=q(E[2])+li
        bi=clip(T,pose(mix(bord[0][0]*.5+bord[1][0]*.5,540,z),mix(bord[2][1]-60,680+0,z),mix(.62,1,z),540,mix(1140,680,z),T_(0,-1700*(1-sm(35.36,35.86,t)),Z((-900,-2900),(2000,-2900),(2000,-268),(-900,792)).replace(BL,NN)))); return s,q(E[1])+li+g('scale(1)',bi,1),de
    m=t-CHOC; sec=(14*math.exp(-10*m)*math.sin(75*m),18*math.exp(-9*m)*math.cos(60*m)) if m>0 else (0,0); L15=Z((-20,470),(1100,60),(1100,1400),(-20,1400))
    if t<TP0: return T_(*sec,mur15(t)+foulard15(t)),PLEIN+Z((-900,-900),(2000,-900),(2000,-268),(-900,792)).replace(BL,NN),PLEIN
    e=TH.avance(TP0,TP1,t,.3,.5); y=1360*e;  L16=PLEIN+Z((-900,1757),(2000,595),(2000,2600),(-900,2600)).replace(BL,NN)
    x=t-PLANTE; sec=(16*math.exp(-10*x)*math.sin(75*x),22*math.exp(-9*x)*math.cos(60*x)) if x>0 else (0,0); w=t-37.18
    if e<1: return T_(0,-y,mur15(t))+T_(0,1360-y,p16_(t))+T_(0,-y,foulard15(t)),TOUTC(NN)+T_(0,-y,clip(rect(-900,-900,2000,1361),PLEIN+Z((-900,-900),(2000,-900),(2000,-268),(-900,792)).replace(BL,NN)))+T_(0,1360-y,clip(rect(-900,0,2000,2000),L16)),PLEIN
    s=T_(*sec,p16_(t)+T_(0,-1360,foulard15(t))); cl,de=L16,PLEIN
    if w<=0: return s,cl,de
    # 16 → 17 : la fente s'écarte, son bord devient celui de la porte ; la nuit se referme autour
    v=sm(37.18,37.84,t); R4_=np.array([(408,248),(671,248),(671,872),(408,872)],float); A=pts(FENTE,400); B_=pts(R4_,400); Q=A*(1-v)+B_*v; T=chemin_(Q); E17=plan17(t); n=sm(37.25,37.75,t); r2=chute(37.62,38.06,t)
    noir_=TOUTC(NN); s+=clip(T,TOUTC(J8)+E17[0] if v>.02 else TOUTC(J8))
    cl=cl+g('scale(1)',noir_,n)+(clip(T,noir_+E17[1]) if v>.02 else ''); de=de+g('scale(1)',noir_,n)+(clip(T,noir_+E17[2]) if v>.02 else '')
    if r2>0:
        c=np.array([540.,560.]); an=np.linspace(0,2*math.pi,400,endpoint=False); big=(B_-c)*(1+7*r2)*(1+.20*(2/np.pi)*np.arcsin(np.sin(11*an+1))+.10*(2/np.pi)*np.arcsin(np.sin(5*an)))[:,None]+c; T2=chemin_(big); s+=clip(T2,E17[0]); cl+=clip(T2,noir_+E17[1]); de+=clip(T2,noir_+E17[2])
    return s,cl,de
def elle15(t):
    x=t-35.36; ex=1900*x*x+160*x; return T_(ex,0,vieille14(t)) if ex<1100 else ''
# ================================================================ 17, 18 : les planches gardées
IMP18=40.94
def liz(t):
    """Lizaveta entre par la droite, avance, voit, se fige."""
    u=1-(1-min(1,max(0,(t-38.08)/1.15)))**1.6; x=mix(820,540,u); pas=(1-u)*math.sin(2*math.pi*1.9*(t-38.05)); fi=.5*math.sin(34*t)*math.exp(-1.6*(t-39.5)) if t>39.5 else 0
    return x,1.4*pas+fi,7*pas+3*fi+1.2*math.sin(1.7*t)
def plan17(t):
    rouge=t>=IMP18; s=entree_(rouge); x,an,bp=liz(t); FL=Z((408,872),(671,872),(760,1010),(320,1010))
    if not rouge and t>38.05:
        k=4.0; pr=clip(rect(408,248,671,892),g(f'translate({x:.1f} 884) rotate({an:.2f}) scale({k})',lizaveta_(-90,-36)+g(f'translate(-15 -53) rotate({bp:.1f} 0 -14) scale(.92)',SU.panier_noir()))); om=clip(poly([(408,872),(671,872),(903,1400),(177,1400)]),D([(x-44,882),(x+44,882),(x+100+(x-540)*1.4,1400),(x-100+(x-540)*1.4,1400)],J8,.78)); s+=om+pr
    # la hache
    ent=TH.avance(38.35,39.0,t,.2,.7); fr=chute(40.64,IMP18,t); lev=max(0,(t-40.16)/.46)**1.8; H17='translate(836 1120) rotate(28) scale(-21 21)'; FE=''; FE2=''
    if t>38.3 and t<40.63:
        T1=f'translate({260*(1-ent)+620*lev:.1f} {620*(1-ent)-1500*lev+11*math.sin(2.3*t):.1f}) rotate({-30*lev+1.2*math.sin(1.7*t):.2f} 836 1120)'; s+=g(T1,g(H17,hache(.24))); FE=g(T1,SU.fer(H17,1)); FE2=g(T1,SU.fer(H17))
    if t>=40.63:
        q=min(1,fr) if t<IMP18 else 1; d=t-IMP18; reb=(5*math.exp(-8*d)*math.sin(40*d) if d>0 else 0); T1=f'translate({640*(1-q):.1f} {-820*(1-q):.1f}) rotate({-62*(1-q)+reb:.2f} 730 474)'; H18='translate(730 474) rotate(-38) scale(-25 25)'; s+=pan18(t)+g(T1,g('translate(22 34)',g(H18,S(SU.OH,J8,.5)))+g(H18,hache(.24))); FE=g(T1,SU.fer(H18,1)); FE2=g(T1,SU.fer(H18))
    P_=Z((408,248),(671,248),(671,872),(408,872)); d=t-IMP18; sec=(12*math.exp(-10*d)*math.sin(75*d),16*math.exp(-9*d)*math.cos(60*d)) if d>0 else (0,0)
    cl=P_+(Z((408,872),(671,872),(980,1400),(100,1400)) if rouge else FL)+FE; de=Z((378,218),(701,218),(847,180),(847,972),(701,872),(900,1400),(180,1400),(378,872))+FE2
    return T_(*sec,s),TOUTC(NN)+T_(*sec,cl),TOUTC(NN)+T_(*sec,de)
@functools.lru_cache(None)
def entree_(r): return SU.entree(random.Random(91),RD,RS,RS) if r else SU.entree(random.Random(91),J0,J1,J2)
def pan18(t):
    """Le panier tombe, roule et se couche."""
    x=t-IMP18-.02
    if x<=0: return ''
    q=1-math.exp(-x/.17); X,Y=mix(640,560,q),mix(700,1196,min(1,(x/.20))**2)-70*abs(math.sin(9*x))*math.exp(-5.5*x)*(x>.2); an=mix(-60,112,q); RF_=SU.RF
    return (S([(330,1292),(440,1268),(640,1276),(740,1300),(600,1322),(420,1320)],J8,.55) if x>.15 else '')+g(f'translate({X:.1f} {Y:.1f}) rotate({an:.1f}) scale(7.4)',tr('M-15.4 1C-18 -30 18 -30 15.4 1',J8,2.8)+S([(-17,-.6,1),(17,-.6,1),(16.8,3),(14,12.4),(9.4,17,1),(-9.4,17,1),(-14,12.4),(-16.8,3)],J8)+''.join(tr(f'M{-a} {b}Q0 {b+1.8} {a} {b}',RF_,.55) for a,b in ((15.6,4),(14.2,8),(12,12)))+''.join(tr(f'M{a} 2.4L{a*.72:.1f} 15.4',RF_,.55) for a in (-12,-8,-4,0,4,8,12))+tr('M-16.6 .6H16.6',RS,1))
# ================================================================ 18 → 19 → 20
T19=41.72; T20=42.74
def plan1920(t):
    if t<T19:
        a=plan17(t); z=chute(41.34,41.66,t); K=math.exp(2.32*z); q=lambda s: pose(mix(500,540,z),mix(340,680,z),K,500,340,s); return [q(s) for s in a]
    u=(t-T19)/1.14; z=1-sm(T19,T19+.5,t); k=math.exp(2.75*z); F=[pose(540,680,k,mix(540,391,z),mix(680,702,z),q) for q in SU.fuite(u)]
    if z>0: F[1]=F[1]+O(540,680,1500*z**1.5)
    e=TH.avance(T20,43.26,t,.25,.5)
    if e<=0: return F
    A=plan20(t); x=1130*(1-e); 
    if e>=1: return A
    return clip(rect(-900,-900,x,2300),T_(-420*e,0,F[0]))+T_(x,0,clip(rect(0,-20,1200,1400),A[0])),clip(rect(-900,-900,x,2300),T_(-420*e,0,F[1]))+T_(x,0,clip(rect(0,-20,1200,1400),A[1])),clip(rect(-900,-900,x,2300),T_(-420*e,0,F[2]))+T_(x,0,clip(rect(0,-20,1200,1400),A[2]))
ROC=[(330,1240),(306,1050),(420,872),(640,816),(800,900),(850,1080),(812,1262)]; T_ROC=44.42; SOL20=1262.
PORCHE='M250 960V470A310 330 0 0 1 870 470V960Z'
@functools.lru_cache(None)
def cour():
    """Le porche et la cour, sans la pierre ni la pièce."""
    import inspect
    src=inspect.getsource(A2.p20); i=src.index("    # la pièce, à demi prise"); ns=dict(vars(A2)); exec(src[:i].replace('def p20():','def c20():')+"    return s\n",ns); q=ns['c20'](); return q[:q.rindex('<path')]
def roc(): 
    R=random.Random(9); s=D(ROC,J8)+D([(420,872),(640,816),(800,900),(566,968)],J2)+D([(420,872),(566,968),(520,1250),(336,1240),(312,1050)],J5)+D([(566,968),(800,900),(850,1080),(812,1262),(520,1250)],J7)+tr('M420 872L566 968L800 900M566 968L520 1250',J8,4)
    for i in range(12): a=R.uniform(0,1); s+=trait(mix(450,760,a),mix(880,900,a)-R.uniform(-20,30),mix(450,760,a)+40,mix(880,900,a)-R.uniform(-20,30)+4,3,J3,R)
    return s
RP2=92.
def piece20(t):
    """Elle entre par la droite en roulant, ralentit, vacille et commence à tomber à plat : le rocher l'écrase. (dessin, lumière)"""
    if t>T_ROC+.02: return '',''
    u=min(1,max(0,(t-43.05)/1.0)); x=1240-670*(1-(1-u)**1.9); r=RP2; cy=1246-r
    ch=max(0,(t-43.98)/.52); v=.10*math.sin(17*(t-43.75))*sm(43.75,43.95,t)*(1-sm(44.05,44.2,t)); f=max(.30,math.cos(min(1.27,1.27*ch**1.8)+abs(v)))          # elle tourne sur sa tranche, puis se couche
    an=-math.degrees((1240-x)/r); y=1246-r*f; q=g(f'translate({x:.1f} {y:.1f}) scale(1 {f:.4f}) rotate({an:.1f})',piece(1,0,0,r))
    ep=el(x+3,y+13*(1-f)+5,r,r*f,J5) if f<.97 else el(x+6,y+4,r,r,J5)
    return el(x+8,1250,r*(1.0),13,J8,op=.7)+ep+q,g('scale(1)',el(x,y,r+7,r*f+8,BL),1)
def herbe20(t):
    R=random.Random(8); s=S([(-20,1268,1),(240,1262),(560,1280),(880,1262),(1100,1270,1),(1100,1420,1),(-20,1420,1)],J8); L=[R.uniform(236,340) for _ in range(16)]+[R.uniform(770,900) for _ in range(20)]+[R.uniform(350,770) for _ in range(16)]
    for i,x in enumerate(L):
        h=R.uniform(34,120); d=R.uniform(-26,30); c=NR if R.random()<.62 else J3; k=doux(44.75+.9*R.random(),45.5+.9*R.random()*.4+.3,t) 
        if k>.02: y=1276; w=3*math.sin(1.6*t+i); h*=k; s+=p(f'M{x-3:.1f} {y}Q{x+d*.2:.1f} {y-h*.6:.1f} {x+d*k+w:.1f} {y-h:.1f}Q{x+d*.2+5:.1f} {y-h*.55:.1f} {x+4:.1f} {y}Z',c)
    return s
def plan20(t):
    s=cour(); pc,lp=piece20(t); y=-1500*(1-chute(T_ROC-.26,T_ROC,t)); d=t-T_ROC; sec=(10*math.exp(-9*d)*math.sin(70*d),24*math.exp(-8*d)*math.cos(55*d)) if d>0 else (0,0); s+=pc; rk=''
    if t>T_ROC-.27: s+=(el(576,1258,290*chute(T_ROC-.26,T_ROC,t)**.5,20*chute(T_ROC-.26,T_ROC,t)**.5,J8,op=.75))+T_(0,y,roc()); rk=T_(0,y,p(poly(ROC),NN)+Z((420,872),(640,816),(800,900),(566,968)))
    if 0<d<.8:
        for i in range(12): R=random.Random(i); a=R.uniform(0,1); sg=-1 if i%2 else 1; X=576+sg*(230+R.uniform(120,560)*(1-math.exp(-d/.22))); Y=1250-R.uniform(40,260)*(1-math.exp(-d/.16))+900*d*d*R.uniform(.4,1); rr=R.uniform(6,20)*(1-d/.8); s+=el(X,Y,rr,rr*.8,(J3,J5,J2)[i%3])
    s+=herbe20(t); A=PORCHE; Lc=clip(A,Z((200,100),(920,100),(920,770),(200,770)))+Z((470,770),(800,770),(880,1400),(330,1400)); cl=Lc+lp+rk; cl+=Z((-20,1268),(1100,1268),(1100,1420),(-20,1420)).replace(BL,NN)
    de=Z((236,120),(884,120),(884,1400),(236,1400))+lp; z=1+.05*TH.avance(44.5,47.,t,.3,.1); Q=lambda q: pose(560+sec[0],900+sec[1],z,560,900,q); return Q(s),TOUTC(NN)+Q(cl),TOUTC(NN)+Q(de)
# ================================================================ tout
def sceneA(t):
    if t<T7R: return TH.plan567(t) if t<16.1 else chambre7(t)
    if t<TH.T10: return plan79(t)
    if t<TM0-.2: return plan1011_(t)
    if t<TM1+.12: return plan1112(t)
    if t<35.36: return escalier(t)
    if t<38.1: return plan1417(t)
    if t<41.28: return plan17(t)
    if t<43.26: return plan1920(t)
    return plan20(t)
def imageA(t): return rend_nuit(None,*sceneA(t))
SOA=Path(B)/'out/crime-acte2'
def uneA(i): cv2.imwrite(f'{SOA}/{i:04}.jpg',cv2.cvtColor(imageA(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petiteA(t):
    try: return t,cv2.resize(imageA(t),(270,340),interpolation=cv2.INTER_AREA)
    except Exception as e: print(t,repr(e)[:200]); return t,np.zeros((340,270,3),'uint8')
if __name__=='__main__':
    import concurrent.futures as futurs
    with futurs.ProcessPoolExecutor(2) as ex:
        if ARGA[0]=='planche':
            pas,a,b=map(float,ARGA[1:4]); c_=int(ARGA[4]) if len(ARGA)>4 else 9; I=list(ex.map(petiteA,[a+pas*i for i in range(int((b-a)/pas+.001)+1)])); o=np.full((-(-len(I)//c_)*342,c_*272,3),255,'uint8')
            for i,(t,im_) in enumerate(I): x,y=i%c_*272,i//c_*342; o[y:y+340,x:x+270]=im_; cv2.putText(o,f'{t:.2f}',(x+5,y+22),0,.65,(255,255,255),2,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.jpg',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SOA.mkdir(parents=True,exist_ok=True); a,b=float(ARGA[1]),float(ARGA[2]); list(ex.map(uneA,range(round(a*15),round(b*15)),chunksize=2))
