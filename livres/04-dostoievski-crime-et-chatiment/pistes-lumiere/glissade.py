"""Crime et Châtiment, plans 1 à 4 animés d'après couchant.py (idée A), calés sur la voix. Remplace ouverture.py pour l'image.
    python3 glissade.py planche [pas] [debut fin]     une planche contact      python3 glissade.py rendre [debut fin]     les images, 15 par seconde
UNE caméra, sans coupe : elle passe entre eux deux, sort par la fenêtre, puis glisse vers la droite. Le soleil est à l'infini : il ne bouge jamais.
Chaque chose posée au sol défile selon la hauteur de son pied dans l'image (F_y) : ce qui est loin va lentement, ce qui est près va vite."""
import sys; ARG3=sys.argv[1:]; sys.argv=['x']
from ouverture import *
import ouverture as OU, melange as M
import couchant as CO
from couchant import SX,SY,SR,rideau,geranium,herbes,tronc,TR
from raskolnikov import bicorne
from scipy.interpolate import PchipInterpolator as _P
FIN3=11.1; SO3=Path(B)/'out/crime-glissade'
noir=lambda s: re.sub(r'rgb\([^)]*\)|#[0-9a-fA-F]{6}|url\(#\w+\)',NN,s)
blanc=lambda s: re.sub(r'rgb\([^)]*\)|#[0-9a-fA-F]{6}|url\(#\w+\)',BL,s)
FY_=lambda y: (y-690)/233.                                       # 1 : le rang des troncs
# ------------------------------------------------ la caméra
_V=_P([0,1.0,1.6,2.05,2.5,3.1,3.75,4.5,5.2,6.05,6.8,7.35,7.8,8.1,8.6,9.5,11.,12.],[0,0,400,560,175,150,790,790,330,330,950,950,380,95,25,8,0,0])
_T=np.linspace(0,12,2401); _U=np.r_[0,np.cumsum((_V(_T)[1:]+_V(_T)[:-1])/2*(_T[1]-_T[0]))]
def U_(t): return float(np.interp(t,_T,_U))
T2,T3=2.95,5.7; UF=U_(11.5)
def zoom(t): return math.exp(float(_P([0,1.0,1.3,2.35,3.],[0,.045,.13,1.80,2.6])(min(t,3.))))      # le grossissement de la fenêtre : on avance dès la première image
FX3,FY3=578.,640.
def pousse_(d,t,s):
    """Un objet de la chambre à la distance d (la fenêtre : 3)."""
    a=3*(1-1/zoom(t)); 
    if a>d-.22: return ''
    k=d/(d-a); return pose(FX3,FY3-46,k,FX3,FY3+6,s)
def trap(t):
    """Le chemin de lumière, toujours sous le soleil ; il s'élargit un peu dans la clairière."""
    e=sort(3.7,5.0,t)-sort(6.3,7.8,t); return [(mix(600,566,e),761),(mix(824,858,e),761),(mix(960,905,e),1400),(mix(470,215,e),1400)]
# ------------------------------------------------ l'horizon : une seule rive, de la campagne à la ville
@functools.lru_cache(None)
def rive_loin():
    R=random.Random(77); hz=742; a=toits(range(-430,-150,56),hz-8,(2,18),52,RD,R)+toits(range(-150,-20,62),hz-14,(16,62),62,RD,R)+toits(range(1130,1500,62),hz-14,(26,90),62,RD,R)
    a+=toits(range(-186,-30,78),hz-6,(6,34),78,RS,R)+toits(range(1130,1500,78),hz-6,(10,44),78,RS,R)+toits(range(-60,-36,96),hz+4,(4,12),80,J8,R)+toits(range(1140,1560,96),hz+4,(8,36),96,J8,R,J1)
    c=S([(-2200,744,1),(-1700,732),(-1350,742),(-1050,734),(-800,742),(-560,736),(-330,744,1),(-330,764,1),(-2200,764,1)],RS)+S([(-900,764,1),(-600,756),(-300,752),(-100,742),(-20,738,1),(-20,764,1)],J8)
    return c+a+bloc(-2200,hz+13,2190,9,J8,a=0)+bloc(1110,hz-2,500,22,J8,a=0)+tr(f'M-2200 {hz+19}H-18M1098 {hz+19}H1600',J3,4)
FL560=fleche(560,722,170,9,RD)
def ville_large(t): return rive_loin()+FL560+ville4(t)['ville']+bloc(-90,746,140,15,J8,a=0)
# ------------------------------------------------ l'eau : les lames filent, le reflet reste sous le soleil ; sur « l'argent », chaque éclat devient une pièce
@functools.lru_cache(None)
def pieces():
    R=random.Random(9); A_,B_=OU._lames(); o=[]
    for a,x,w,i in B_:                                          # les éclats du plan 4 : les mêmes, à la même place
        if 6<a<650: o.append((a,x,w,i,R.random()))
    for i in range(190): o.append((26+610*R.random()**.8,R.gauss(0,.42),0.,1000+i,R.random()))
    return sorted(o)
def eclats(t):
    s=''; T0_=lambda q: 1.75+.75*q; T1_=lambda q: 3.7+1.3*q
    for a,x,w,i,q in pieces():
        e=sort(T0_(q),T0_(q)+.5,t)-sort(T1_(q),T1_(q)+.6,t); v=a/640; l=180*(1+.8*v); X=712+x*l+(5+13*v)*math.sin(1.5*t+i*2.1)*(1-.6*e); y=YH+a
        if w==0 and e<.02: continue
        r_=(6+17*v)*(1 if w else e); lw=180*w; h=2.4+7.6*v; W=mix(lw,r_,e); h_=mix(h if w else 0,r_*.44,e); m=abs(x); c=J0 if m<.30 else J1 if m<.5 else J2
        if e<.04: s+=S([(X-lw,y),(X-lw*.3,y-h),(X+lw,y),(X+lw*.3,y+h)],c); continue
        s+=(el(X+2,y+h_*.7,W*1.05,h_*.95,J8,op=.55*e))+el(X,y,W,h_,c)+(el(X,y,r_*.62*e,r_*.25*e,'none',J3,max(1.2,r_*.12)) if e>.5 else '')
    return s
def eau_(t,V):
    s=bloc(-20,762,1140,700,RD,a=0)+D([(-20,762),(1100,762),(1100,826),(-20,845)],RS); A_,_=OU._lames()
    for a,x,w,gr in A_:
        if 6<a<650:
            v=a/640; w=w*(.35+.95*v); y=YH+a; X=AX+x+(2+8*v)*math.sin(1.25*t+gr)+V*FY_(y); X=(X+260)%1600-260
            s+=trait(X-w/2,y,X+w/2,y+(gr%7-3)*.6*v,2+3.8*v,J8,random.Random(gr))
    return s+eclats(t)
# ------------------------------------------------ 1 : chez elle
@functools.lru_cache(None)
def chambre1():
    R=random.Random(5); YB=952; rouge='rgb(200,24,44)'
    toits_=toits(range(-160,1300,70),YB+10,(34,66),64,RD,R)+fleche(560,YB+10,150,10,RD)+toits(range(-160,1300,92),YB+16,(6,26),84,RS,R,J2)+bloc(-600,YB,2300,1500,RS,a=0)
    cad=bloc(150,-900,20,YB+900,J8,a=0)+bloc(910,-900,20,YB+900,J8,a=0)+bloc(452,-900,13,YB+900,J8,a=0)+bloc(150,690,310,11,J8,a=0)
    mur=bloc(-700,YB,2500,120,J7,a=0)+bloc(120,YB-8,840,22,J5,a=0)+tr(f'M120 {YB-8}H960',J1,4)+bloc(-700,1052,2500,20,J8,a=0); sol=D([(-700,1072),(1800,1072),(1800,2400),(-700,2400)],J6)
    cote=bloc(-900,-900,1052,1960,J7,a=0)+bloc(928,-900,1000,1960,J7,a=0)
    for i in range(-9,18): xa,xb=540+(i-4)*92,540+(i-4)*150; s_=(xb-xa)/328; sol+=tr(f'M{xa} 1072L{xa+s_*1300:.0f} 2372',J8,3.5)+''.join(trait(mix(xa,xb,u)+R.uniform(10,70),1072+328*u,mix(xa,xb,u+.12)+R.uniform(14,74),1072+328*(u+.12),3,J7,R) for u in (R.uniform(0,.3),R.uniform(.4,.8)))
    tapis=S([(180,1196),(300,1112),(560,1092),(830,1108),(960,1190),(880,1300),(560,1340),(250,1302)],J8,.5)+el(566,1204,392,112,RS)+el(566,1204,368,102,RD)+p('M226 1204a340 90 0 1 0 680 0a340 90 0 1 0 -680 0','none',J2,5)+el(566,1204,170,46,RS)+el(566,1204,150,39,J3)
    return toits_,cad,mur,sol,cote,tapis
def rideaux(t):
    """Le même tissu ; l'air du soir le fait à peine bouger."""
    o=''
    for sg in (-1,1): a=.55*math.sin(1.5*t+sg); x=0 if sg<0 else 1080; o+=g(f'translate({x} -40) skewX({a:.3f}) translate({-x} 40)',rideau(sg)+(bloc(-900,-900,850,2100,RS,a=0) if sg<0 else bloc(1130,-900,900,2100,RS,a=0)))
    return o
def lui1(t):
    """Un seul pas vers elle : le pied posé ne bouge pas, puis il s'arrête."""
    c=.27*sort(.05,1.05,t); k=3.7; x=770+(.27-c)*82*k; m=1-sort(.62,1.1,t)
    return au(x,1222,k,ombre(yaw=-90,vers=(.25,-1),long=.7,op=.7,cycle=.02+c,m=m)+g('translate(10.5 -84) rotate(-9) scale(1.12)',hache())+homme(-90,5,cycle=.02+c,m=m,tete=5))
def elle1(t): return au(372,1204,3.55,CO.ombre_f()+g(f'rotate({.5*math.sin(1.6*t):.3f})',usuriere_(-70,24,rouge='rgb(200,24,44)')))
def plan1_(t):
    if zoom(t)>13: return '','',''
    to,cad,mur,sol,cote,tap=chambre1(); P=pousse_; ger=geranium(566,944,.74,random.Random(5))
    s=P(3.6,t,to)+P(3.,t,cote+cad+mur+sol+ger)+P(2.45,t,tap)+P(2.45,t,elle1(t)+lui1(t))+P(2.86,t,rideaux(t))
    tapb=O(566,1204,392,112); f=noir(elle1(t)+lui1(t))
    cl=P(3.6,t,noir(to))+P(3.,t,noir(cote+cad+mur+sol))+P(2.45,t,tapb)+P(2.86,t,noir(rideaux(t)))
    de=P(3.6,t,blanc(to))+P(3.,t,blanc(cote+mur)+noir(sol)+bloc(-700,1072,2500,68,BL,a=0))+P(2.45,t,O(566,1204,460,170))+P(2.86,t,blanc(rideaux(t)))
    return s,cl,de
# ------------------------------------------------ 2 : lui sur sa langue de terre, son reflet coiffé
F2=2.5; DY2=50
@functools.lru_cache(None)
def terre2():
    R=random.Random(9); B_=[(-470,900,1),(-380,852),(-200,830),(-20,826),(120,800),(300,806),(440,838),(520,876),(500,902),(380,922),(180,934),(-20,936),(-260,930),(-470,908,1)]; ry=lambda x: float(np.interp(x,[-470,-380,-200,-20,120,300,440,520],[900,852,830,826,800,806,838,876]))
    return g('translate(0 -6)',S(B_,J3))+S(B_,NR)+herbes(ry,[R.uniform(-400,190) for _ in range(66)]+[R.uniform(290,480) for _ in range(24)],R,24,80)
def plan2_(t):
    dx=-(U_(t)-U_(T2))*F2
    if not -720<dx<1600: return ''
    X,Y,k=230,812,2.5; b=1+.004*math.sin(1.9*t); rf=re.sub(r'stroke="#cfa63f"','stroke="none"',homme(-28,4)+bicorne(k=.082)); s=''
    q=au(X,Y+96,1.,g(f'scale({k*1.0} {-k*1.0})',rf)); n=11                                     # le reflet, brisé en bandes qui ondulent
    for i in range(n): y0,y1=900+i*36,900+(i+1)*36+.6; s+=g(f'translate({(1.5+.9*i)*math.sin(1.9*t+i*.95):.2f} 0)',clip(rect(-60,y0,560,y1),q))
    R=random.Random(4)
    for i,(y,w) in enumerate(((1000,70),(1062,96),(1120,60),(1168,84),(1204,50))): a=X+R.uniform(-50,50)+9*math.sin(1.6*t+i*2); s+=trait(a-w,y,a+w,y+2,5,RD,R)
    s+=terre2()+au(X,Y,k,g(f'scale(1 {b:.5f})',homme(-28,4)))
    feu=''.join(branche(P_,random.Random(30+i),NR,J3) for i,P_ in enumerate(((-30,-60,70,110,60,330),(60,-60,190,60,230,210),(-40,-60,30,190,10,450),(-160,-60,-60,110,-90,380))))
    return T_(dx,DY2,s)+T_(dx*1.12,0,feu)
# ------------------------------------------------ 3 : seul entre les troncs ; il marche, ils passent devant lui comme des barreaux
YR=852.; TRX=tuple(TR[:-2])+((1004,44,0),)
def rx3(xw,y): return FX5+(xw-FX5)*FY_(y)/FY_(YR)
FX5=640.; XO,XE_=-70.,1064.                                    # d'où à où va le bois, au rang de la rive
@functools.lru_cache(None)
def bois():
    R=random.Random(21); T3_=[]
    for x,w,br in TRX: o,b=tronc(x,w,R); T3_.append((x,w,b,o,br))
    F=[]; H_=[]
    for i in range(170): u=R.random(); y=YR+18+530*u; F.append((R.uniform(-1.6,2.6)*1080,y,u,R.uniform(-40,40),R.choice((J1,J2,J0)),R.random()))
    for i in range(330): H_.append((R.uniform(XO+30,XE_-30),R.uniform(20,60),R.uniform(-22,24),R.random()<.78))
    S__=[(R.uniform(-1700,2700),YR+14+540*R.random(),R.uniform(20,90),R.choice((J8,RD,RS,RD))) for _ in range(360)]
    return T3_,F,H_,S__
def bord3(sg,u):
    """Le bout du bois : la berge tourne et revient vers nous, sans ligne droite."""
    o=[]
    for i in range(15): y=YR+(1420-YR)*(i/14)**1.4; x=(XO if sg<0 else XE_)+9*math.sin(i*.9+sg); o.append((640+(x-640)*1.-u*FY_(y)+sg*(y-YR)*.55,y))
    return o
def plan3_(t):
    u=U_(t)-U_(T3); W_=bord3(-1,u); E__=bord3(1,u)
    if W_[0][0]>1130 or E__[0][0]<-60 and max(x for x,_ in E__)<-20: return '','',''
    dessus=[(W_[0][0]-18,YR+16)]+[(W_[0][0]+(E__[0][0]-W_[0][0])*i/40,YR+3.5*math.sin(i*1.3)) for i in range(41)]+[(E__[0][0]+18,YR+16)]; sol=[(x,y,1) for x,y in dessus]+[(x,y,1) for x,y in E__[1:]]+[(x,y,1) for x,y in W_[:0:-1]]; d=poly([(a,b) for a,b,_ in sol])
    T3_,F,H_,S__=bois(); s=g('translate(0 -5)',p(d,J3)); q=p(d,RS)+D(trap(t),RD); X=lambda x,y: x-u*FY_(y)
    fu=lambda x,y,y0: x+(x-SX)*(y-y0)/430
    for x,w,b,o,_ in T3_:
        x_=X(x,b-10)
        if -900<x_<1980: q+=D([(x_-w*.5,b-4),(x_+w*.5,b-4),(fu(x_+w*.62,1420,b-60),1420),(fu(x_-w*.62,1420,b-60),1420)],J8,.9)
    for x,y,l,c in S__:
        x_=X(x,y)
        if -120<x_<1120: v=(y-YR)/540; q+=trait(x_,y,x_+l*(.5+v),y,2+3*v,c,random.Random(int(x)))
    for x,y,v,a,c,_ in F:
        x_=X(x,y); m=mix(SX,560,v)
        if -40<x_<1120: q+=g(f'translate({x_:.1f} {y:.1f}) rotate({a:.0f}) scale({.5+v:.2f})',S([(-15,0,1),(-4,-5),(15,0,1),(-4,5)],c if abs(x_-m)<150+230*v else RD))
    c_=(t-T3)*1.1; KH,YH3=1.45,968.; xh=700+c_*82*KH; q+=au(X(xh,YH3),YH3,KH,ombre(yaw=90,haut=22,vers=(-.12,-1),long=1.5,cycle=c_%1,m=1.,op=.85)) if t>3.6 else ''
    s+=clip(d,q); hb=''
    for sg,Q in ((-1,W_),(1,E__)):
        o=[(x+sg*(60*(y-YR)/568+7*math.sin(i*1.3)*min(1,i/4)),y+8) for i,(x,y) in enumerate(Q)]; s+=S([(x-sg*(78+60*(y-YR)/568)*min(1,.25+i/5),y) for i,(x,y) in enumerate(Q)]+[(x,y) for x,y in o[::-1]],J8)+(herbes(lambda a: float(np.interp(a,[c for c,_ in sorted(o)],[c for _,c in sorted(o)]))-14,[mix(o[i][0],o[i+1][0],.5)-sg*8 for i in range(1,12)]+[mix(o[i][0],o[i+1][0],.1)-sg*16 for i in range(1,12)],random.Random(3+sg),22,60) if 0 else '')
    for x,h,dd,n_ in H_:                                       # l'herbe de la berge, à contre-jour
        x_=X(x,YR)
        if -30<x_<1110 and W_[0][0]<x_<E__[0][0]: y=YR+9; w_=2.5*math.sin(1.7*t+x*.01); hb+=p(f'M{x_-3:.1f} {y:.1f}Q{x_+dd*.2:.1f} {y-h*.6:.1f} {x_+dd+w_:.1f} {y-h:.1f}Q{x_+dd*.2+5:.1f} {y-h*.55:.1f} {x_+4:.1f} {y:.1f}Z',NR if n_ else J3)
    s+=hb+(au(X(xh,YH3),YH3,KH,homme(90,6,cycle=c_%1,m=1.)) if t>3.6 else '')
    for x,w,b,o,br in sorted(T3_,key=lambda q_:q_[2]):
        dx=X(x,b-10)-x
        if -420<x+dx<1500:
            r_=''
            if br:
                r_=S([(x-6,150,1),(x+60,70),(x+150,20),(x+190,-30,1),(x+150,-30,1),(x+70,40),(x-2,110,1)],J8)
            R=random.Random(int(x)+5000); v=1.1*math.sin(1.1*t+x); r_+=''.join(g(f'rotate({v:.3f} {x+a} -60)',branche((x+a,-60,x+b_,70,x+c,e_),random.Random(int(x)+7000+j),NR,J3)) for j,(a,b_,c,e_) in enumerate(((-30,-70,-90,R.uniform(180,360)),(50,120,130,R.uniform(130,300)))) if j==0 or br)
            y0=b-26; hh=''.join(p(f'M{x+a-3:.0f} {b+12:.0f}Q{x+a*1.2:.0f} {b-h*.5:.0f} {x+a*1.5+h*.1:.0f} {b-h:.0f}Q{x+a*1.2+5:.0f} {b-h*.5:.0f} {x+a+4:.0f} {b+12:.0f}Z',NR if j%4 else J3) for j,(a,h) in enumerate((R.uniform(-w*1.1,w*1.1),R.uniform(20,58)) for _ in range(9)))
            s+=T_(dx,0,o+r_+hh)
    return s,'',p(d,BL)
# ------------------------------------------------ 4 : la Neva
F4R=1.72; TM=10.68
@functools.lru_cache(None)
def butte():
    """La rive du 4, prolongée vers la gauche : elle monte doucement depuis le bois."""
    R=random.Random(61); L=''.join(q for q in re.findall(r'<g .*?</g>|<path[^>]*/>',ville4(11.)['rive'],re.S) if not re.search(r'M-?1[0-9]{3}\.?0* 1[0-9]{3}',q)); B_=[(-2300,1430,1),(-1900,1330),(-1500,1220),(-1050,1110),(-560,1050),(-10,1029),(40,1031,1),(40,1430,1)]; ry=lambda x: float(np.interp(x,[-2300,-1900,-1500,-1050,-560,-10],[1430,1330,1220,1110,1050,1029]))
    return L+g('translate(0 -6)',S(B_[:-2]+[(24,1032,1),(24,1430,1)],J3))+S(B_,NR)+herbes(ry,[R.uniform(-2200,-20) for _ in range(130)],R)+D([(-2300,1420),(1400,1420),(1400,1600),(-2300,1600)],J8)
def arrive4(t,V):
    """Il marche derrière la caméra ; elle ralentit, il la rattrape, entre par la gauche, s'arrête et se tourne vers le fleuve."""
    if t<8.1: return ''
    cd=1.08; c=cd*(TM-t-.175) if t<TM-.35 else cd*max(0,TM-t)**2/.7; x=262-c*82*1.95; X=x+V*F4R
    if X<-120: return ''
    m=1-sort(TM-.42,TM+.02,t); y_=90*(1-rampe(TM-.1,TM+.38,t)); a=(RD_(x+20)-RD_(x-20))/40 if x>0 else .08; yy=RD_(x)+4 if x>-20 else float(np.interp(x,[-560,-10],[1050,1029]))+8
    return g(f'matrix(1 {a:.4f} 0 1 {X:.2f} {yy:.2f}) scale(1.95)',homme(y_,6,cycle=(.29-c)%1,m=m))
def scene3(t):
    V=UF-U_(t); L=ville4(t); far=V*FY_(764)
    s=L['ciel']+T_(V*.03,0,L['nuages'])+T_(far,0,ville_large(t))+eau_(t,V)+L['oiseaux']
    tz=trap(t); cl=O(SX,SY,216)+(Z(*tz) if tz else ''); de=O(SX,SY,418+900*(1-sort(1.3,2.7,t)))+Z((-20,761),(1100,761),(1100,1400),(-20,1400))
    cl+=T_(far,0,bloc(-2200,740,3800,22,NN,a=0))
    if t<4.6: s+=plan2_(t)
    if 3.0<t<9.2: a,b,c=plan3_(t); s+=a; cl+=b; de+=c
    if V*F4R<2400 and t>5.5:
        s+=T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6))+V*FY_(968),3.4*math.sin(1.9*t),L['barque']) if t>7. else ''
        q4=T_(V*F4R,0,butte()); s+=arrive4(t,V)+q4; cl+=noir(q4)
        s+=T_(V*2.1,0,L['saule'])
    if t<3.: a,b,c=plan1_(t); s+=a; cl+=b; de+=c
    return s,cl,de
def image3(t):
    s,a,b=scene3(t); return rend_nuit(None,s,a,b)
def une3(i): cv2.imwrite(f'{SO3}/{i:04}.jpg',cv2.cvtColor(image3(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite3(t): return t,cv2.resize(image3(t),(270,340),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex:
        if ARG3[0]=='planche':
            pas=float(ARG3[1]) if len(ARG3)>1 else .3; a,b=(float(ARG3[2]),float(ARG3[3])) if len(ARG3)>3 else (0,FIN3); I=list(ex.map(petite3,[a+pas*i for i in range(int((b-a)/pas+.001)+1)])); c_=9
            o=np.full((-(-len(I)//c_)*362,c_*274,3),255,'uint8')
            for i,(t,im) in enumerate(I): x,y=i%c_*274,i//c_*362; o[y+20:y+360,x:x+270]=im; cv2.putText(o,f'{t:.2f}',(x+4,y+15),0,.5,(0,0,0),1,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.png',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SO3.mkdir(parents=True,exist_ok=True); a,b=(float(ARG3[1]),float(ARG3[2])) if len(ARG3)>2 else (0,FIN3); list(ex.map(une3,range(round(a*15),round(b*15)),chunksize=3))
