"""Crime et Châtiment, planches 5 à 33 dans le style de melange.py (images fixes). python3 suite.py [5 6 … 33]
Le rond de lumière du 4 (712, 404, rayon 214) ne bouge pas : soleil derrière la fenêtre au 5, halo de la lampe au 6, soleil de la bataille au 7."""
import sys; NUM=sys.argv[1:] or [str(n) for n in range(5,34)]
from melange import *
from raskolnikov import bicorne
from femmes import sonia_, juge_
from geste import agenouille, FIN
SX,SY,SR=712,404,214
def R4(x,y,w,h): return Z((x,y),(x+w,y),(x+w,y+h),(x,y+h))
def fer(t,l=0): return g(t,S(OH,BL) if not l else S([(14.9,-10.4,1),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2,1),(13.5,6),(13.8,0),(13.2,-5)],BL))       # la hache, ou son seul tranchant, comme forme de lumière
OH=[(-5,-3.3,1),(2.4,-3.7),(7,-4.4),(14.9,-10.4,1),(17.3,0),(14.6,12.2,1),(6.6,4.2),(2.6,3.6),(2.5,22),(3.3,42.4),(-1.6,44.4),(-.7,22),(-1.6,3.7),(-5,3.3,1)]
LUM.update({5:(O(SX,SY,216)+R4(400,776,248,226),O(SX,SY,418)+Z((330,820),(520,600),(710,820),(690,1060),(350,1060))),
     6:('',''),
     7:(Z((-20,400),(1100,330),(1100,664),(-20,664)),Z((-20,170),(1100,90),(1100,800),(-20,800))+Z((560,690),(870,690),(1010,1010),(400,1010))),
     8:(Z((678,220),(746,220),(842,372),(960,850),(1010,1400),(400,1400),(420,850),(582,372)),Z((678,220),(746,220),(842,372),(1080,850),(1100,1400),(100,1400),(200,850),(582,372))),
     9:(R4(730,234,100,124)+Z((736,880),(836,880),(920,1400),(680,1400)),O(640,400,400,330)+R4(-20,784,1140,640)),
     10:(R4(511,60,10,1360)+R4(1046,190,60,260),O(600,540,620,700)),
     11:(Z((540,130),(724,478),(796,985),(330,790),(382,478)),Z((540,118),(730,474),(872,1400),(212,1400),(300,900),(374,474)))})
def livre(x,y,w,h,t,R):
    """Un livre couché, (x,y) : milieu du bas ; le dos vers nous, deux filets."""
    f=J2 if t not in (J1,J2,J0) else J5; s=bloc(x-w/2,y-h,w,h,t,a=0)+bloc(x-w/2,y-h,w,max(3,h*.13),J1,a=0)
    if R.random()<.35: return s+bloc(x-w/2+7,y-h+h*.2,w-7,h*.6,J0,a=0)+''.join(tr(f'M{x-w/2+10} {y-h*q:.1f}H{x+w/2}',J4,2) for q in (.36,.55))+bloc(x-w/2,y-h*.18,w,h*.18,t,a=0)
    return s+''.join(bloc(x+g_*w*.36-3,y-h*.86,6,h*.86,f,a=0) for g_ in (-1,1))+bloc(x-w*.16,y-h*.62,w*.32,h*.24,f,a=0)
def pile(x,y,haut,w,R,h=(26,44),der=6):
    s=''; y0=y; v=None
    while y0-y<haut-h[0]*.6:
        q=min(R.uniform(*h),haut-(y0-y)); t=R.choice([c_ for c_ in (RD,RS,J3,J5,J6,J4,J1) if c_!=v]); v=t; s+=livre(x+R.uniform(-der,der)*2,y,w*R.uniform(.80,1.06),q,t,R)+tr(f'M{x-w*.4} {y}H{x+w*.4}',J8,3); y-=q
    return s
def lampe(x,y,k,allumee=1):
    """La lampe à pétrole, (x,y) : le pied. Le globe est 100 k au-dessus."""
    s=S([(-34,0,1),(-28,-9),(-9,-14),(-8,-24),(-26,-34),(-26,-46),(-12,-54,1),(12,-54,1),(26,-46),(26,-34),(8,-24),(9,-14),(28,-9),(34,0,1)],J4 if allumee else J8)+tr('M-24 -40H24M-28 -5H28',J1 if allumee else J3,3)+bloc(-13,-64,26,12,J6,a=0)+bloc(-9,-158,18,28,J1 if allumee else J8,a=0)
    s+=soleil(0,-100,40,4,-3) if allumee else el(0,-100,40,40,J8)+tr('M14 -132A36 36 0 0 1 36 -100',J3,4)
    return au(x,y,k,s)
def feuille_(x,y,w,h,r,t=J0,n=5): return g(f'translate({x} {y}) rotate({r})',bloc(-w/2+4,-h/2+5,w,h,J8,.5,a=0)+bloc(-w/2,-h/2,w,h,t,a=0)+''.join(tr(f'M{-w*.36:.0f} {-h*.34+q*h*.68/(n-1):.0f}H{w*(.36 if q%3 else .16):.0f}',J5,2.6) for q in range(n)))
# ------------------------------------------------ 5 : sous les toits, son buste à la lucarne (d'après le plan en ligne) ; le soleil du 4 n'a pas bougé
def cheminee(x,y,w,h,R,l=1):
    s=bloc(x-w/2,y-h,w,h+40,J6,a=0)+bloc(x+w*.18,y-h,w*.32,h+40,J5,a=0)
    for q in range(int(h/22)+2):
        s+=tr(f'M{x-w/2} {y-h+q*22}H{x+w/2}',J8,3)+''.join(tr(f'M{x-w/2+z*w/3+(q%2)*w/6:.0f} {y-h+q*22}v22',J8,3) for z in range(1,3))
    s+=(bloc(x+w/2-5,y-h,5,h+40,J1,a=0) if l else '')+bloc(x-w*.62,y-h-20,w*1.24,22,J8,a=0)+tr(f'M{x-w*.6} {y-h-20}H{x+w*.6}',J1,4)
    return s+''.join(D([(x+a-9,y-h-20),(x+a-7,y-h-48),(x+a+7,y-h-48),(x+a+9,y-h-20)],J8) for a in (-w*.28,w*.28))
def chat(x,y,k,t=J8): return au(x,y,k,S([(-20,0,1),(-24,-22),(-12,-44),(-8,-58),(-9,-74,1),(-3,-67),(4,-67),(10,-74,1),(10,-58),(4,-46),(8,-20),(8,0,1)],t)+tr('M-18 -3C-44 0 -46 -26 -34 -36',t,6))
def buste(x,y,k,r,yaw=90,**a): return clip(r,au(x,y,k,homme(yaw,4,lum=J0,vers=(1.1,-.6),**a)))
def lucarne(R,fen=1):
    """La lucarne, (0,0) : le milieu de l'appui ; la fenêtre fait 330 sur 310."""
    s=D([(-215,-300),(-215,64),(-330,64),(-262,-250)],J8)                                           # la joue, dans l'ombre
    s+=bloc(-215,-330,430,394,J5,a=0)+D([(-215,-326),(0,-520),(215,-326)],J5)+''.join(tr(f'M{x} {-330 if abs(x)>10 else -490}V64',J7,3) for x in (-195,195))
    s+=''.join(trait(x,y,x+R.uniform(-2,2),y+R.uniform(20,60),3,J7,R) for x,y in ((-204,-280),(-206,-160),(-203,-60),(205,-250),(203,-120),(206,-30)))
    s+=el(0,-396,34,34,J8)+tr('M34 -396A34 34 0 0 0 0 -430',J2,4)+''.join(tr(f'M{-w} {y}H{w}',J5,5) for w,y in ((24,-410),(29,-396),(24,-382)))
    s+=D([(-262,-286),(0,-500),(262,-286),(262,-326),(0,-552),(-262,-326)],J8)+tr('M0 -552L262 -326V-290',J0,7)+tr('M0 -552L-262 -326',J3,4)
    s+=bloc(-181,-326,362,326,J8,a=0); r=rect(-165,-310,165,0)
    v=bloc(-180,-320,360,340,J1,a=0)+''.join(tulipe(-150+i*44+(j%2)*22,-290+j*52,.95,J2) for i in range(9) for j in range(7))+D([(-170,-320),(-60,-320),(-170,-130)],J3,.75)
    s+=clip(r,v+au(-70,264,3.35,homme(90,4,lum=J0,vers=(1.4,-.8),tete=6,torse=48)))
    s+=''.join(D([(a,-196),(a+76,-268),(a+76,-244),(a,-172)],J0) for a in (66,))+D([(66,-158),(142,-230),(142,-218),(66,-146)],J0)
    s+=bloc(31,-310,11,310,J8,a=0)+bloc(-165,-279,330,9,J8,a=0)+tr('M42 -308V0',J3,3)
    return s+bloc(-206,0,412,24,J4,a=0)+tr('M-206 1H206',J0,5)+bloc(-206,24,412,8,J8,a=0)
def p5():
    R=random.Random(15); s=ciel_(SX,SY,SR); ry=652; k=.70; Y=1000; co=1066
    for x,y,w in ((250,170,380),(960,130,300)): s+=S([(x-w/2,y,1),(x-w*.1,y-13),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+9),(x-w*.25,y+6)],J0,.8)
    # la ville du 4, derrière le faîte
    s+=toits(range(-20,1130,56),ry-34,(20,86),56,RD,R)+bloc(-20,ry-40,1140,40,RD,a=0)+toits([*range(-30,560,66),1010,1076],ry-6,(8,44),66,J8,R,J1)+isaac(214,ry-10,.86,J8,J3,J5)+fleche(1030,ry,260,12,J8)+fleche(400,ry,150,9,J8)
    q0=len(s)
    # le toit : des ardoises, rang par rang, plus claires vers le soleil
    s+=D([(-20,ry),(1100,ry),(1100,co+20),(-20,co+20)],J7); y=ry; j=0
    while y<co:
        h=21+j*2.6; x=-60-(j%2)*(28+j*1.6); w=56+j*3.2
        while x<1110:
            d=math.hypot((x+w/2-SX-60)/560,(y-ry)/560); u=R.random(); t=J5 if u>.45+d*.75 else J6 if u>d*.75-.25 else J7
            s+=S([(x+2,y,1),(x+w-2,y,1),(x+w-2,y+h-8),(x+w-11,y+h-2),(x+11,y+h-2),(x+2,y+h-8)],t,n=4)+(trait(x+w*.3,y+h*.6,x+w*.7,y+h*.58,2.4,J8 if t!=J7 else J6,R) if R.random()<.3 else ''); x+=w
        s+=tr(f'M-20 {y+h:.0f}H1100',J8,3); y+=h; j+=1
    s+=bloc(-20,ry-10,1140,14,J8,a=0)+tr(f'M-20 {ry-10}H1100',J1,5)
    s+=cheminee(62,ry+30,72,150,R)+cheminee(944,ry+26,60,104,R)+cheminee(1034,ry+34,60,150,R)+fumee(82,ry-180,300,J1,random.Random(4),-.5)+chat(790,ry-8,.84)
    s+=D([(382,Y-250),(392,Y+44),(150,co),(-20,co),(-20,Y-40)],J8,.5)+g(f'translate(520 {Y}) scale({k})',lucarne(R))
    # la corniche, et l'immeuble rouge en dessous : personne d'autre n'est éveillé
    s+=bloc(-20,co-14,1140,18,J8,a=0)+bloc(-20,co+4,1140,22,J4,a=0)+tr(f'M-20 {co+4}H1100',J1,5)+bloc(-20,co+26,1140,340,RS,a=0)+bloc(-20,co+26,1140,14,J8,.8,a=0)+''.join(bloc(x,co+26,15,12,J4,a=0) for x in range(-10,1090,34))
    for q in range(10): s+=''.join(trait(x+R.uniform(-20,20),co+58+q*26,x+R.uniform(40,90),co+58+q*26,2.8,J8,R) for x in range(-10,1080,120))
    for x in range(72,1080,156): s+=bloc(x-48,co+72,96,14,J8,a=0)+tr(f'M{x-48} {co+72}H{x+48}',J3,4)+bloc(x-39,co+86,78,136,J8,a=0)+bloc(x-31,co+94,27,58,J7,a=0)+bloc(x+4,co+94,27,58,J7,a=0)+bloc(x-31,co+158,27,58,J7,a=0)+bloc(x+4,co+158,27,58,J7,a=0)+bloc(x-46,co+222,92,10,J5,a=0)+bloc(x-39,co+276,78,60,J8,a=0)
    C['maison']=s[q0:]
    s+=''.join(tr(f'M{x} {y}q{11*k} {-9*k} {19*k} {2*k}q{10*k} {-11*k} {21*k} {-3*k}',J8,3.4) for x,y,k in ((560,196,1.),(470,268,.8),(608,300,.7),(900,120,.8)))
    return s+poussiere(40,(380,200,1000,800),J0,3)
# ------------------------------------------------ 6 : la nuit, il écrit ; la tour de livres porte la lampe
GRAV=(507.92,725.83,1/12)                                      # l'Empereur, sous ses yeux : c'est la planche 7 en tout petit, on y entrera
def bataille():
    """La planche 7 réduite à ses grandes formes, pour la voir de loin."""
    return ciel7()+bloc(-20,650,1140,760,J7,a=0)+bloc(-20,600,440,60,J8,a=0)+S([(SX-92,722,1),(SX,708),(SX+92,722,1),(SX+168,800),(SX+216,930),(SX+330,1120,1),(SX-430,1120,1),(SX-250,930),(SX-160,800)],J8)+au(SX,716,2.62,homme(0)+bicorne(J0,(1.3,-1),k=.076))
def ciel7():
    """Le ciel de la bataille : rouge d'incendie, en longues bandes ; aucun soleil."""
    b=lambda y,h,t: S([(-60,y,1),(240,y-16),(620,y+10),(1140,y-12,1),(1140,y+h,1),(700,y+h+14),(300,y+h-12),(-60,y+h+6,1)],t)
    return fond(RS)+b(300,420,RD)+b(170,34,RD)+b(236,18,RD)+b(420,20,RS)+b(592,90,J2)+b(566,12,J3)
def cadre_(dedans):
    """Le cadre de la gravure, en unités de la planche 7."""
    return bloc(-206,-190,1540,1820,J8,.5,a=0)+bloc(-236,-230,1552,1820,J8,a=0)+bloc(-216,-210,1512,1780,J4,a=0)+bloc(-180,-174,1440,1708,J8,a=0)+bloc(-164,-158,1408,1676,J1,a=0)+bloc(-40,-40,1160,1440,J5,a=0)+clip(rect(0,0,1080,1360),dedans)
def gravure(x,y,q,dedans=None): return g(f'translate({x} {y}) scale({q:.6f}) translate(-540 -680)',cadre_(dedans or bataille()))
def lampe_rouge(x,y):
    """Sa lampe : un pied, un abat-jour rouge, comme chez l'usurière. (x,y) : le dessous du pied."""
    return bloc(x-40,y-12,80,14,J8,a=0)+bloc(x-36,y-10,72,8,J3,a=0)+bloc(x-9,y-40,18,30,J8,a=0)+bloc(x-5,y-40,10,30,J3,a=0)+D([(x-56,y-142),(x+56,y-142),(x+120,y-30),(x-120,y-30)],J8)+D([(x-52,y-138),(x+52,y-138),(x+114,y-34),(x-114,y-34)],RD)+D([(x-52,y-138),(x-14,y-138),(x-34,y-34),(x-114,y-34)],RS)+bloc(x-54,y-143,108,8,J2,a=0)+bloc(x-117,y-36,234,8,J1,a=0)
def cones6(w=1.):
    """Sa lumière : (vive, pénombre)."""
    c=lambda a: Z((SX-54*a,386),(SX+54*a,386),(SX+250*a,-20),(SX-250*a,-20))+Z((SX-118*a,496),(SX+118*a,496),(SX+400*a,980),(SX+400*a,1046),(SX-430*a,1046),(SX-430*a,980))
    return c(w)+Z((SX-56,384),(SX+56,384),(SX+120,500),(SX-120,500)),c(1.75*w)+Z((-20,978),(1100,978),(1100,1050),(-20,1050))
def p6():
    R=random.Random(21); s=fond(J8)
    s+=fond(J4)+D([(SX-52,392),(SX+52,392),(SX+250,-20),(SX-250,-20)],J2)+D([(SX-116,500),(SX+116,500),(SX+470,1000),(SX-470,1000)],J2)      # la lampe éclaire en haut et en bas de son abat-jour
    for i in range(20):
        for j in range(15):
            x=20+i*58+(j%2)*29; y=40+j*68; d=math.hypot(x-SX,y-SY)
            s+=tulipe(x,y,1.12,J5 if d<620 else J7)
    # la pente du toit : la même chambre
    for a,w in ((560,96),(140,70)): s+=D([(-20,a),(a*1.02,-20),(a*1.02+w*1.3,-20),(-20,a+w*1.27)],J7)+tr(f'M-20 {a+w*1.27:.0f}L{a*1.02+w*1.3:.0f} -20',J3,5)
    for _ in range(16): u=R.random(); x,y=pt((-20,610),(620,-20),u); s+=trait(x,y,x+34,y-33,3,J5,R)
    # épinglés au mur : des pages, et une gravure de l'Empereur
    s+=feuille_(420,372,84,106,-7,J2,6)+feuille_(1000,640,84,104,5,J2,6)
    s+=gravure(*GRAV)
    C['mur6']=s
    # la table et ce qu'elle porte
    T=1010; t=D([(-20,T-30),(1100,T-30),(1100,T+34),(-20,T+34)],J3)+D([(400,T-30),(1040,T-30),(1100,T+34),(330,T+34)],J2)
    for _ in range(26): x=R.uniform(0,1050); y=R.uniform(T-24,T+28); t+=trait(x,y,x+R.uniform(40,120),y,3,J5,R)
    t+=bloc(-20,T+34,1140,40,J5,a=0)+tr(f'M-20 {T+34}H1100',J1,5)+bloc(-20,T+74,1140,400,J8,a=0)+bloc(-20,T+74,1140,16,J7,a=0)+''.join(bloc(x,T+104,w,150,J7,a=0)+tr(f'M{x} {T+104}H{x+w}',J5,4)+bloc(x+16,T+122,w-32,114,J6,a=0)+tr(f'M{x+16} {T+236}V{T+122}H{x+w-16}',J8,4)+el(x+w/2,T+178,13,13,J3)+el(x+w/2-3,T+175,5,5,J0) for x,w in ((640,200),(858,200)))+''.join(trait(x,T+R.uniform(42,66),x+R.uniform(50,120),T+R.uniform(42,66),2.6,J7,R) for x in range(0,1050,70))
    t+=D([(612,T+4),(824,T+4),(900,T+30),(560,T+30)],J6,.7)
    t+=pile(SX,T+8,T+8-530,196,random.Random(38),(32,50),7)+pile(950,T+12,232,190,random.Random(14),(26,42),7)
    t+=lampe_rouge(SX,530)
    t+=D([(392,T-12),(560,T-14),(590,T+14),(384,T+16)],J8,.4)+D([(388,T-17),(556,T-19),(584,T+9),(378,T+11)],J0)+''.join(tr(f'M{400+q*2} {T-11+q*6}H{544+q*6}',J5,2.4) for q in range(3))
    x,y=612,T-16; t+=S([(x-2,y+6,1),(x+14,y-46),(x+4,y-112),(x-22,y-166,1),(x-32,y-108),(x-18,y-46)],J0)+tr(f'M{x-1} {y+6}Q{x+4} {y-80} {x-22} {y-164}',J5,3)
    t+=bloc(598,T-14,28,24,J8,a=0)+bloc(604,T-22,16,9,J8,a=0)+tr(f'M600 {T-13}H624',J2,3)                                                          # l'encrier
    t+=g(f'translate(210 {T+60}) rotate(-8)',D([(-60,-30),(58,-30),(50,96),(-66,96)],J1)+''.join(tr(f'M-46 {-12+q*18}H{40 if q%3 else 8}',J5,3) for q in range(6)))
    # lui : penché sur sa page, coupé par la table
    C['table6']=t; k=6.2; X=318; Y=T+76*k; s+=au(X,Y,k,homme(90,4,lum=J0,vers=(1.2,-.75),tete=17,torse=42))+t
    return s+poussiere(60,(420,180,1000,820),J0,4)
# ------------------------------------------------ 7 : il se voit en Napoléon, au-dessus de son armée
def soldat(t=J6,ep=RD,pl=RD,bl=J3,l=J2,w=3.4):
    """De dos : shako noir bordé de lumière, capote brune, buffleteries croisées, épaulettes, fusil sur l'épaule. (0,0) : la nuque ; jusqu'en bas du cadre."""
    s=tr('M22 34L30 -74',J5,5)+tr('M30 -74L33 -116',J1,3)
    c_=[(-9,-4),(-25,4),(-31,20),(-33,70,1),(-33,260,1),(33,260,1),(33,70,1),(31,20),(25,4),(9,-4)]; s+=g('translate(1.6 -2.4)',S(c_,l))+S(c_,t)+tr('M-33 90V240',J8,3)+tr('M-19 8L17 70M19 8L-17 70',bl,w)+bloc(-13,62,26,20,J8,a=0)+tr('M-13 63H13',l,2.4)
    s+=''.join(S([(g_*17,1,1),(g_*30,6),(g_*36,17,1),(g_*20,12,1)],ep) for g_ in (-1,1))
    sh=lambda c1: el(0,-12,11,13,c1)+D([(-13,-18),(-16.5,-54),(16.5,-54),(13,-18)],c1)
    return s+g('translate(1.8 -2)',sh(l))+sh(J8)+tr('M-13 -21H13',J5,2.6)+S([(-4,-53,1),(-7,-68),(0,-80),(7,-68),(4,-53,1)],pl)
def rang(y,k,R,dx=0,x0=-40,x1=1130,**a):
    s=''; x=x0+dx
    while x<x1: s+=au(x,y+R.uniform(-5,5)*k,k*R.uniform(.96,1.05),soldat(**a),R.uniform(-1.5,1.5)); x+=66*k*R.uniform(.95,1.06)
    return s
def drapeau(x,y,k): return au(x,y,k,tr('M0 0V-250',J8,7)+S([(4,-244,1),(60,-262),(110,-232),(168,-248,1),(158,-190),(166,-142,1),(108,-128),(58,-156),(4,-138,1)],RD)+S([(4,-138,1),(4,-170,1),(58,-186),(108,-160),(163,-172),(166,-142,1),(108,-128),(58,-156)],RS)+S([(-13,-250,1),(-22,-272),(-5,-264),(0,-280),(5,-264),(22,-272),(13,-250,1)],J2))
def fumee(x,y,h,t,R,vent=.42):
    """Une fumée qui monte en volutes et se couche sous le vent."""
    s=''; n=int(h/13)
    for i in range(n): u=i/(n-1); r=7+h*.105*u**.8; s+=el(x-h*vent*u**1.9+math.sin(u*9)*r*.35+R.uniform(-.25,.25)*r,y-h*(u-.18*u*u),r*R.uniform(.8,1.15),r*R.uniform(.75,1),t)
    return s
def p7():
    R=random.Random(33); hz=660; s=ciel7()
    for x,y,w in ((980,130,330),(1010,560,220)): s+=S([(x-w/2,y,1),(x-w*.1,y-12),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+8),(x-w*.25,y+6)],RS)
    # la ville qui brûle, au loin
    s+=fumee(400,hz-20,400,J4,R,.9)+fumee(262,hz-30,560,J5,R,.5)+fumee(110,hz-30,330,J6,R,.45)
    s+=toits(range(-20,470,52),hz,(24,74),52,RS,R)+toits(range(-10,440,60),hz+6,(8,40),60,J8,R,J1)+fleche(196,hz,190,12,J8)
    for x,h in ((60,54),(130,80),(250,70),(330,50),(392,42)): s+=S([(x-20,hz-16,1),(x-22,hz-h*.6),(x-6,hz-h*.9),(x-2,hz-h*1.5,1),(x+10,hz-h),(x+22,hz-h*.6),(x+18,hz-16,1)],RD)+S([(x-9,hz-16,1),(x-9,hz-h*.5),(x+1,hz-h*.95,1),(x+10,hz-h*.5),(x+9,hz-16,1)],J2)
    s+=S([(420,hz+4,1),(620,hz-20),(840,hz-16),(1100,hz-34,1),(1100,hz+60,1),(420,hz+60,1)],J5)+D([(-20,hz),(1100,hz),(1100,1400),(-20,1400)],J3)+tr(f'M-20 {hz}H1100',J8,4)
    # l'armée au loin : des carrés serrés, une forêt de baïonnettes
    for j,(y,k) in enumerate(((704,.17),(732,.21),(766,.27),(806,.34),(856,.44),(918,.56))):
        for x0,x1 in ((-30,300),(340,640),(690,1110)) if j<3 else ((-40,560),(600,1130)): s+=rang(y,k,R,(j%2)*30*k,x0,x1)
        if j in (2,4): s+=drapeau((150,300)[j//4],y,.42+.16*(j-2)/2)+drapeau((930,1000)[j//4],y,.42+.16*(j-2)/2)
    # la butte, un canon, lui
    c1=[(SX-92,722,1),(SX,708),(SX+92,722,1),(SX+168,800),(SX+216,930),(SX+330,1120,1),(SX-430,1120,1),(SX-250,930),(SX-160,800)]; s+=g('translate(3 -6)',S(c1,J1))+S(c1,J8)
    for _ in range(70): x=SX+R.gauss(0,130); y=R.uniform(760,1040); s+=trait(x,y,x+R.uniform(16,60),y+R.uniform(-3,8),3,J5,R)
    for _ in range(26): x=SX+R.uniform(-150,150); y=724+abs(x-SX)**1.3*.10; h=R.uniform(12,26); s+=tr(f'M{x:.0f} {y+8:.0f}q{R.uniform(-4,4):.0f} {-h*.6:.0f} {R.uniform(-9,9):.0f} {-h:.0f}',J8,3)
    s+=au(SX,716,2.62,g('',homme(0,lum=J0,vers=(1.5,-.9)))+bicorne(J0,(1.3,-1),k=.076))
    # les rangs proches, jusqu'en bas
    for y,k in ((1010,.86),(1104,1.12),(1236,1.5)): s+=rang(y,k,R,R.uniform(0,40),-60,1160,t=(J7 if k>1.4 else J6),bl=J4 if k>1 else J3,ep=RD if k<1.4 else RS,l=J2 if k<1.4 else J3)
    return s+poussiere(50,(60,300,1040,900),J0,4)
# ------------------------------------------------ 8 : l'usurière ; ses pièces sont rangées comme l'armée du 7
def usuriere_buste(): return usuriere_(90,40)                 # la tête de profil, les épaules tournées vers nous
def rouleau(x,y,n,r,R):
    """Une pile de pièces, (x,y) : le milieu du bas."""
    h=r*.24; H=n*h; e=r*.32; t=R.choice([J2,J2,J3]); d=f'M{x-r:.1f} {y-H:.1f}V{y:.1f}A{r} {e:.1f} 0 0 0 {x+r:.1f} {y:.1f}V{y-H:.1f}Z'
    s=el(x-r*.35,y+r*.12,r*1.2,r*.36,J8,op=.45)+p(d,J4)+clip(d,bloc(x-r*.1,y-H-r,r*2,H+r*2,J3,a=0)+bloc(x+r*.45,y-H-r,r,H+r*2,J2,a=0)+''.join(p(f'M{x-r:.1f} {y-q*h:.1f}A{r} {e:.1f} 0 0 0 {x+r:.1f} {y-q*h:.1f}','none',J7,max(1.8,r*.045)) for q in range(1,n)))
    return s+el(x,y-H,r,e,J1)+el(x,y-H+r*.03,r*.97,e*.95,t)+el(x,y-H,r*.76,e*.74,'none',J5,max(1.5,r*.035))+el(x,y-H,r*.42,e*.40,t if t!=J2 else J3)
def boutique(R,T):
    """Ses étagères de gages, et la lampe suspendue à la place du soleil. T : où s'arrête la lumière."""
    from planches import objet; s=''
    # les gages, sur trois étagères : tout ce que les autres ont dû laisser
    for j,y in enumerate((214,424,634)):
        x=40+R.uniform(0,30); n=j
        while x<1070:
            r=R.uniform(78,112); d=math.hypot(x-SX,(y-520)*.9); a=J5 if d<430 else J7; b=J3 if d<430 else J5; s+=(au(x,y,1,g('translate(4 -3)',objet(n%6,r,b,b))+objet(n%6,r,a,J2 if d<430 else J5))); n+=R.choice((1,2,5)); x+=r*R.uniform(.95,1.25)
        s+=bloc(-20,y,1140,18,J8,a=0)+tr(f'M-20 {y}H1100',J4 if j<2 else J3,4)
    s+=''.join(bloc(x,-20,22,880,J8,a=0)+tr(f'M{x+22} -20V860',J5,3) for x in (-8,1052))
    # la lampe suspendue, à la place du soleil : un abat-jour rouge et son cône
    s+=D([(SX-116,372),(SX+116,372),(SX+420,T+20),(SX-560,T+20)],J3,.34)+D([(SX-92,372),(SX+92,372),(SX+250,T+20),(SX-360,T+20)],J1,.26)
    s+=tr(f'M{SX} -20V236',J8,7)+S([(SX-30,236,1),(SX+30,236,1),(SX+60,286),(SX+128,372,1),(SX-128,372,1),(SX-60,286)],RD)+S([(SX-30,236,1),(SX-6,236,1),(SX-26,290),(SX-54,372,1),(SX-128,372,1),(SX-60,286)],RS)+bloc(SX-34,224,68,16,J3,a=0)+el(SX,374,124,17,J1)+el(SX,378,44,26,J0)
    return s
def p8():
    R=random.Random(12); T=850; s=fond(J8)+el(SX-60,560,760,700,J7)+el(SX-60,600,560,500,J6)
    s+=boutique(R,T)
    # elle, en buste, derrière son comptoir
    s+=au(586,1204,6.3,usuriere_buste())
    # le comptoir, et les piles de pièces en rangs
    s+=D([(-20,T),(1100,T),(1100,1400),(-20,1400)],J5)+D([(SX-520,T),(SX+330,T),(1100,1160),(1100,1400),(-20,1400),(-20,1010)],J4)+tr(f'M-20 {T}H1100',J1,5)
    for q in range(6): y=T+26+q*q*15+q*28; s+=trait(-20,y,1100,y,3,J7,R)
    s+=rouleau(800,908,27,36,random.Random(1))+rouleau(890,900,15,34,random.Random(2))
    for j,(y,r) in enumerate(((908,25),(956,32),(1016,41),(1092,53),(1192,69),(1318,90))):
        x=-10+(j%2)*r*1.25-R.uniform(0,10)
        while x<1110:
            if not (j==0 and 440<x<940): s+=rouleau(x,y,R.choice((4,5,6,6,7,8)) if j<5 else R.choice((4,5,5)),r,R)
            x+=r*2.5
    return s+poussiere(50,(430,380,960,840),J0,3)
# ------------------------------------------------ la nuit, en bas de chez elle : 9, 10, 11
def facade(x0,x1,y0,y1,k,R,allumee=None,t=J7,l=J6):
    """Un immeuble la nuit : des rangs de fenêtres éteintes ; allumee : (colonne, étage)."""
    s=bloc(x0,y0,x1-x0,y1-y0,t,a=0); s+=''.join(trait(x,y,x+R.uniform(20,70)*k,y,2.6,l if R.random()<.7 else J8,R) for x,y in ((R.uniform(x0,x1),y0+R.randrange(int((y1-y0)/(18*k)))*18*k) for _ in range(int(150/k))))
    for i in range(int((x1-x0)/(150*k))+1):
        for j in range(int((y1-y0)/(210*k))+1):
            x=x0+(75+i*150)*k; y=y0+(40+j*210)*k; on=allumee==(i,j)
            s+=bloc(x-50*k,y-14*k,100*k,14*k,J8,a=0)+tr(f'M{x-50*k:.0f} {y-14*k:.0f}H{x+50*k:.0f}',J5,3)+bloc(x-40*k,y,80*k,130*k,J8,a=0)
            if on: s+=bloc(x-33*k,y+7*k,66*k,116*k,J1,a=0)+D([(x-33*k,y+7*k),(x-10*k,y+7*k),(x-26*k,y+123*k),(x-33*k,y+123*k)],RD)+D([(x+33*k,y+7*k),(x+10*k,y+7*k),(x+26*k,y+123*k),(x+33*k,y+123*k)],RD)+clip(rect(x-33*k,y+7*k,x+33*k,y+123*k),au(x-2*k,y+190*k,.98*k,usuriere_buste()))+tr(f'M{x-33*k:.0f} {y+42*k:.0f}H{x+33*k:.0f}',J8,4*k)
            else: s+=bloc(x-32*k,y+8*k,29*k,114*k,l,a=0)+bloc(x+3*k,y+8*k,29*k,114*k,l,a=0)+tr(f'M{x-32*k:.0f} {y+42*k:.0f}H{x+32*k:.0f}',J8,4*k)
            s+=bloc(x-48*k,y+130*k,96*k,10*k,J3 if on else J5,a=0)
    return s
def p9():
    """« Est-ce que je suis capable de cela ? » : il se penche sur le canal, son reflet le regarde."""
    R=random.Random(19); P=640; W_=712; X,k=452,5.2; s=fond(J8)+facade(-45,1125,-34,P+20,1.,R,(5,1))
    lx,ly=780,296                                                 # sa fenêtre à elle, la seule allumée ; la brume du canal prend la lumière
    s=fond(J8)+facade(-45,1125,-34,P+20,1.,R)+el(640,470,560,470,J5,op=.42)+el(660,440,400,370,J4,op=.42)+el(640,420,330,290,J3,op=.75)
    s+=clip(rect(lx-50,ly-62,lx+50,ly+62),facade(-45,1125,-34,P+20,1.,random.Random(1),(5,1)))
    Yb=P+79.4*k
    corps_=lambda lum,v,**a: homme(90,4,lum=lum,vers=v,tete=20,torse=46,**a)
    lui=lambda: clip(rect(0,0,1080,P+8),au(X,Yb,k,corps_(J0,(1.2,-.7))))
    s+=lui()
    # le quai de granit : le parapet, puis les blocs jusqu'à l'eau
    q=bloc(-20,P,1140,34,J4,a=0)+tr(f'M-20 {P}H1100',J1,5)+bloc(-20,P+34,1140,W_-P-34,J6,a=0)+bloc(-20,P+34,1140,12,J8,.7,a=0)
    for i in range(8): q+=tr(f'M{-60+i*170} {P+42}V{W_}',J8,4)
    q+=''.join(trait(x,y,x+R.uniform(20,60),y+2,2.6,J8 if R.random()<.6 else J4,R) for x,y in ((R.uniform(0,1060),R.uniform(P+44,W_-4)) for _ in range(26)))+el(930,W_-18,18,18,'none',J8,8)+el(930,W_-18,18,18,'none',J3,2.4)
    s+=q
    # l'eau rouge, et tout ce qu'elle renvoie, tranche par tranche
    s+=D([(-20,W_),(1100,W_),(1100,1400),(-20,1400)],RD)
    refl=bloc(-20,W_,1140,W_-P,'#3a2b2d',a=0)+g(f'translate(0 {2*W_}) scale(1 -1)',clip(rect(0,0,1080,P+8),au(X,Yb,k,corps_(J2,(1.1,-.6),traits=0))))
    y=W_; n=0
    while y<1290:
        u=(y-W_)/500; h=11+7*u; dx=math.sin(n*.95)*(1.5+7*u); s+=clip(rect(-20,y,1100,y+h+.6),g(f'translate({dx:.1f} 0)',refl)); y+=h; n+=1
    s+=D([(-20,W_),(1100,W_),(1100,W_+16),(-20,W_+16)],J8,.6)
    for i in range(130):
        u=R.random()**1.1; y=W_+18+560*u; w=R.uniform(40,130)*(.6+.8*u); a=R.uniform(-60,1080); s+=trait(a,y,a+w,y+R.uniform(-3,3),3+3*u,RD if abs(a+w/2-X-20)<190 and y<1090 else J8 if R.random()<.7 else RS,R)
    for i in range(30):
        u=i/29; y=W_+34+470*u; a=lx+R.gauss(0,16+34*u); w=R.uniform(18,44)*(1+u); s+=S([(a-w,y),(a-w*.3,y-3-4*u),(a+w,y),(a+w*.3,y+3+4*u)],J1 if i%3 else J0)
    return s+poussiere(36,(300,120,980,640),J0,3)
def fin(s,q): return re.sub(r'stroke-width="([\d.]+)"',lambda m: f'stroke-width="{float(m[1])*q:.2f}"',s)
X10,K10,Y10=540,16.5,1932
def bouton(x,y,r=15): return el(x+3,y+4,r,r,J8)+el(x,y,r,r,J3)+el(x,y,r*.68,r*.68,'none',J5,3)+el(x-4,y,2.4,2.4,J8)+el(x+4,y,2.4,2.4,J8)
def rue_(R): return fond(J8)+facade(-150,1290,-250,1500,1.9,R,(4,1))+''.join(el(1040,420,r,r,J2,op=o) for r,o in ((520,.09),(360,.12),(230,.14)))
def p10():
    """Le silence : son manteau fermé, un fil d'ocre. La réponse est dedans."""
    R=random.Random(23); s=rue_(R)+el(600,560,700,760,J4,op=.75)+el(660,500,560,600,J3,op=.8)+fin(au(X10,Y10,K10,homme(180,3)),.5)
    for g_ in (-1,1): s+=S([(516+g_*8,70,1),(516+g_*96,96,1),(516+g_*150,250),(516+g_*112,300,1),(516+g_*138,336,1),(516+g_*8,640,1)],J7)+tr(f'M{516+g_*96} 96Q{516+g_*160} 240 {516+g_*112} 300L{516+g_*138} 336L{516+g_*8} 640',J5,5)
    s+=tr('M516 70V1420',J8,16)+tr('M516 70V1420',J2,8)
    s+=''.join(bouton(X10+26,y) for y in (720,880,1040,1200))
    return s+poussiere(40,(560,60,1060,900),J0,4)
def p11():
    """Le manteau s'ouvre : la doublure rouge, la hache pendue à son nœud coulant."""
    R=random.Random(23); s=rue_(R)+fin(au(X10,Y10,K10,homme(180,3,lum=J1,vers=(.62,-.35))),.5)
    s+=bloc(272,500,90,230,J8,a=0); ap=(540,150); G=[ap,(392,480),(312,900),(236,1400)]; Dr=[ap,(712,480),(776,900),(846,1400)]
    o=[]; d=poly([(x,y) for x,y,*_ in [ (*ap,1),*G[1:],*Dr[1:][::-1]]])
    v=fond(RD)+''.join(S([(540+a*.10,200,1),(540+a*.55+R.uniform(-6,6),760),(540+a+w,1420,1),(540+a-w,1420,1),(540+a*.45,760)],RS) for a,w in ((-250,26),(-170,20),(-110,14),(-40,20),(60,14),(130,24),(216,16),(290,22)))
    v+=''.join(tr(f'M{540+a*.14:.0f} 240Q{540+a*.5:.0f} 780 {540+a} 1420',J8,4) for a in (-286,-206,-140,-66,30,104,180,250,320))+D([ap,*G[1:],(330,1420),(400,900),(456,480)],J8,.42)
    # le nœud coulant, cousu sous l'aisselle, et la hache
    v+=g('translate(-14 16)',g('translate(476 556) rotate(4) scale(13.6)',S([(-5,-3.3,1),(2.4,-3.7),(7,-4.4),(14.9,-10.4,1),(17.3,0),(14.6,12.2,1),(6.6,4.2),(2.6,3.6),(2.5,22),(3.3,42.4),(-1.6,44.4),(-.7,22),(-1.6,3.7),(-5,3.3,1)],J8,.35)))+g('translate(476 556) rotate(4) scale(13.6)',hache(.3))
    n_='M540 176C462 300 392 470 398 600Q458 664 524 604C540 470 556 300 548 176'; v+=tr(n_,J8,18)+tr(n_,J1,11)+tr(n_,J4,1.6)
    s+=clip(d,v)
    # les deux pans, retournés, bordés de l'ocre du 10
    for L,sg in ((G,-1),(Dr,1)):
        a=[(x,y) for x,y in L]; b=[(x+sg*w,y) for (x,y),w in zip(L,(4,40,52,60))]; s+=D(a+b[::-1],J7)+tr('M'+'L'.join(f'{x} {y}' for x,y in b),J8,5)+tr('M'+'L'.join(f'{x} {y}' for x,y in a),J2,8)
    s+=''.join(bouton(x,y) for x,y in ((742,560),(780,760),(806,960),(836,1160)))
    return s+poussiere(40,(560,60,1060,900),J0,4)
# ------------------------------------------------ 12 à 16 : on est dans ses yeux (demande de l'artiste). Notre ombre nous précède, on ne le voit plus
def notre_ombre(armee=0):
    """Son contour (x, hauteur de 0 à 1), pour le coucher sur les marches, le mur ou le plancher."""
    from raskolnikov import Corps, Vue, silhouette
    from shapely.geometry import Polygon
    from shapely import affinity
    F=silhouette(Corps(),Vue(0,4)).buffer(1.2).buffer(-1.0)
    if armee: F=F.union(affinity.translate(affinity.rotate(affinity.scale(Polygon(lissage([(x,-y,*r) for x,y,*r in OH],6)),1.0,1.0,origin=(0,0)),-8,origin=(0,0)),25,-64))
    F=max(getattr(F,'geoms',[F]),key=lambda q: q.area); return [(x,-y/138) for x,y in Polygon(F.exterior).exterior.segmentize(.8).coords]
def p12():
    """Il monte chez elle : l'escalier de l'épisode en ligne, son point de fuite, l'ombre qui monte devant nous."""
    R=random.Random(41); VX,VY,W,PF,K=520,318,132,140,9.; P=lambda x,h,k: (VX+x*k,VY+(PF-h)*k); PL=300
    ks=[K*K**(-i/12) for i in range(13)]; s=fond(J8)
    # le mur du fond
    s+=D([P(-W,0,1),P(W,0,1),P(W,PL,1),P(-W,PL,1)],J7)+''.join(tulipe(VX+x,VY+PF-h,.62,J8) for x in range(-118,130,26) for h in range(80,300,30))
    # le plafond et ses poutres
    s+=D([P(-W,PL,1),P(W,PL,1),P(W,PL,K),P(-W,PL,K)],J8)
    for k in (1.12,1.34,1.62,1.98,2.45): s+=D([P(-W,PL,k),P(W,PL,k),P(W,PL-26,k),P(-W,PL-26,k)],J7)+D([P(-W,PL-26,k),P(W,PL-26,k),P(W,PL-26,k*1.05),P(-W,PL-26,k*1.05)],J6)
    # les murs : tapisserie, lambris, main courante ; à gauche, la lumière qui vient de derrière nous
    for sg in (-1,1):
        s+=D([P(sg*W,0,1),P(sg*W,PL,1),P(sg*W,PL,K),P(sg*W,0,K)],J7)
        if sg<0: s+=D([P(-W,70,1.25),P(-W,70,K),P(-W,205,K),P(-W,150,2.2)],J5)+D([P(-W,70,1.7),P(-W,70,K),P(-W,168,K),P(-W,132,2.8)],J3)
        k=1.06
        while k<7:
            for j,h in enumerate(range(92,300,30)):
                kk=k*(1+.10*(j%2)); x,y=P(sg*W,h,kk); q=.0062*kk; lit=sg<0 and h<118+(kk-2.8)*5.8 and kk>2.1
                s+=g(f'matrix({-sg*W*q*(-1):.4f} {(PF-h)*q*(-1 if sg<0 else 1)*(1 if sg>0 else 1):.4f} 0 {kk*.62:.4f} {x:.1f} {y:.1f})' if sg>0 else f'matrix({W*q:.4f} {-(PF-h)*q:.4f} 0 {kk*.62:.4f} {x:.1f} {y:.1f})',tulipe(0,8,.92,J4 if lit else J8))
            k*=1.21
        s+=D([P(sg*W,0,1),P(sg*W,70,1),P(sg*W,70,K),P(sg*W,0,K)],J7 if sg>0 else J6)
        for a,b in zip([1.0,1.16,1.36,1.62,1.96,2.42,3.05,3.95,5.3],[1.13,1.32,1.57,1.9,2.34,2.94,3.8,5.1,7.2]): q=[P(sg*W,12,a),P(sg*W,58,a),P(sg*W,58,b),P(sg*W,12,b)]; s+=D(q,J6 if sg<0 else J8)+tr('M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in q)+'Z',J4 if sg<0 else J5,max(2,1.1*(a+b)/2))
        s+=D([P(sg*W,70,1),P(sg*W,76,1),P(sg*W,76,K),P(sg*W,70,K)],J8)+tr('M%.0f %.0fL%.0f %.0f'%(*P(sg*W,76,1),*P(sg*W,76,K)),J1 if sg<0 else J2,5)
        s+=D([P(sg*(W-9),84,1),P(sg*(W-9),90,1),P(sg*(W-9),90,K),P(sg*(W-9),84,K)],J2 if sg>0 else J1)+D([P(sg*(W-9),80,1),P(sg*(W-9),84,1),P(sg*(W-9),84,K),P(sg*(W-9),80,K)],J5)
    # la porte tout au bout, son filet de lumière ; la sonnette, minuscule
    a,b=VX-26,VX+62; yb=VY+PF; s+=bloc(a-12,yb-206,b-a+22,206,J8,a=0)+bloc(a,yb-196,b-a,196,RS,a=0)+D([(a,yb-196),(b,yb-196),(b,yb-70),(a,yb-150)],RF)+''.join(bloc(a+x,yb-h,30,hh,RD if h<100 else RS,a=0)+tr(f'M{a+x} {yb-h+hh}V{yb-h}H{a+x+30}',J8,2) for x in (10,48) for h,hh in ((180,72),(92,78)))+el(a+8,yb-98,4,4,J1)
    s+=D([(a-11,yb-200),(a-3,yb-200),(a-1,yb),(a-9,yb)],J0)+el(VX-74,yb-118,3,3,J3)+tr(f'M{VX-74} {yb-118}q12 -8 12 6',J3,2.4)+D([(VX-67,yb-110),(VX-57,yb-110),(VX-53,yb-97),(VX-71,yb-97)],J2)
    # les marches : contremarches rouges, nez dorés
    for i in range(12):
        k0,k1=ks[i],ks[i+1]; km=k0+(k1-k0)*.50; e=i/11; tR=[RD,RD,RS,RS][min(3,int(e*4.4))]; tO=[J2,J2,J3,J4][min(3,int(e*4.2))]
        s+=D([P(-W,0,k0),P(W,0,k0),P(W,0,km),P(-W,0,km)],tR)+D([P(-W,0,km),P(W,0,km),P(W,0,k1),P(-W,0,k1)],tO)+tr('M%.0f %.0fL%.0f %.0f'%(*P(-W,0,km),*P(W,0,km)),J0 if e<.7 else J1,1.4+k0*.85)
        for _ in range(4): x=R.uniform(-W*.9,W*.7); q=mix(km,k1,R.uniform(.3,.8)); s+=trait(*P(x,0,q),*P(x+R.uniform(8,22),0,q),1+q*.4,J4 if e<.6 else J5,R)
    s+=D([P(W*.42,0,1),P(W,0,1),P(W,0,K),P(W*.62,0,K)],J8,.45)+D([(a-9,yb),(a-1,yb),(a+30,yb+230),(a-70,yb+230)],J0,.45)
    # notre ombre, cassée par chaque marche
    O=[]
    for x,v in notre_ombre(1):
        t=(1-(1-v)**.92 if 0 else v)*7.6-1.1; i=math.floor(t); f=t-i; k=K*K**(-t/12); jag=(.0 if f<.5 else (f-.5)*2)*7.5*max(0,min(1,(.84-v)/.06))*(1 if x<24 else .25)+4*(v>.8); O.append((VX+34*(1-v)+(x*1.72+jag-3)*k*.84,VY+PF*k))
    s+=D(O,J8)
    return g('translate(540 680) rotate(-5) scale(1.13) translate(-540 -680)',s)+poussiere(50,(250,420,760,900),J0,3)
# ------------------------------------------------ 13 : la sonnette ; lui, de dos, devant la porte rouge
def cloche(k,x,y,a=0):
    b=S([(-13,-40,1),(-20,-26),(-24,0),(-33,17),(-41,25,1),(41,25,1),(33,17),(24,0),(20,-26),(13,-40),(0,-46)],J1)
    o=S([(3,-46),(13,-40),(20,-26),(24,0),(33,17),(41,25,1),(12,25,1),(10,0),(8,-28)],J3)+S([(-15,-30),(-19,0),(-25,14),(-19,14),(-13,0),(-10,-30)],J0)
    return au(x,y,k,el(5,38,10,10,J8)+el(4,37,7,7,J3)+g('translate(0 0)',p(poly(lissage([(-13,-40,1),(-20,-26),(-24,0),(-33,17),(-41,25,1),(41,25,1),(33,17),(24,0),(20,-26),(13,-40),(0,-46)],8)),J8,J8,3)+b+o)+tr('M-29 13Q0 20 29 13',J5,2)+D([(-43,24),(43,24),(43,31),(-43,31)],J8)+D([(-41,25),(41,25),(41,29),(-41,29)],J2),a)
def porte_rouge(x,y,w,h,R):
    s=bloc(x,y,w,h,RD,a=0)
    for _ in range(int(w*h/5200)): a,b=x+R.uniform(8,w-8),y+R.uniform(8,h-80); s+=trait(a,b,a+R.uniform(-3,3),b+R.uniform(40,120),2.8,RS if R.random()<.75 else J8,R)
    return s
def panneau_(x,y,w,h): return bloc(x,y,w,h,J8,a=0)+bloc(x+5,y+5,w-10,h-10,RS,a=0)+bloc(x+20,y+20,w-32,h-32,RD,a=0)+tr(f'M{x+20} {y+h-12}V{y+20}H{x+w-12}',J8,3)+tr(f'M{x+22} {y+h-10}H{x+w-10}V{y+22}',J2,2.4)
def p13():
    """La sonnette tinte, toute faible."""
    R=random.Random(52); s=fond(J5)+el(330,330,560,560,J4)+el(330,330,380,380,J3)
    for i in range(12):
        for j in range(20): x=20+i*56+(j%2)*28; y=30+j*66; d=math.hypot(x-330,y-330); s+=tulipe(x,y,1.1,J4 if d<380 else J5 if d<560 else J7)
    s+=D([(-20,-20),(300,-20),(-20,250)],J8,.45)
    # la porte, son chambranle, le fil de lumière qui vient du 12
    s+=bloc(566,-20,34,1420,J8,a=0)+bloc(600,-20,42,1420,J6,a=0)+tr('M600 -20V1400',J3,5)+bloc(642,-20,14,1420,J0,a=0)+porte_rouge(656,-20,460,1440,R)+panneau_(716,60,300,430)+panneau_(716,560,300,520)
    s+=el(694,640,15,15,J8)+el(694,638,12,12,J2)+bloc(684,676,20,44,J8,a=0)+el(694,690,5,5,J3)+D([(692,690),(696,690),(699,708),(689,708)],J3)
    # la sonnette sur son ressort, le cordon qui tremble
    s+=el(200,176,26,26,J8)+el(200,174,21,21,J4)+el(200,174,8,8,J8)+tr('M200 174C250 110 330 120 332 196C334 236 290 236 294 204C298 176 330 190 330 262',J8,17)+tr('M200 174C250 110 330 120 332 196C334 236 290 236 294 204C298 176 330 190 330 262',J2,8)
    s+=cloche(2.0,336,356,-9)
    for q,o in ((128,J0),(168,J1),(208,J2)): s+=''.join(tr(f'M{340+sg*q*math.cos(.34):.0f} {356-q*math.sin(.34):.0f}A{q} {q} 0 0 {1 if sg>0 else 0} {340+sg*q*math.cos(.30):.0f} {356+q*math.sin(.30):.0f}',o,5) for sg in (-1,1))
    s+=tr('M200 200C196 330 204 420 190 520',J8,7)+tr('M200 200C196 330 204 420 190 520',J1,3)+S([(180,520,1),(200,520,1),(206,548),(200,600,1),(180,600,1),(174,548)],RD)+S([(180,520,1),(188,520,1),(184,548),(186,600,1),(180,600,1),(174,548)],RS)+''.join(tr(f'M{x} 600v20',RD,3) for x in (181,186,191,196,200))
    # la plinthe, et lui, en buste, coupé par le cadre
    s+=bloc(-20,1010,586,390,J7,a=0)+tr('M-20 1010H566',J3,5)+''.join(bloc(x,1046,150,400,J6,a=0)+tr(f'M{x} 1400V1046H{x+150}',J4,3) for x in (10,196,382))
    s+=D([(430+x*9.4,1690-v*138*8.6) for x,v in notre_ombre()],J8,.74)
    return s+poussiere(40,(380,120,640,700),J0,4)
# ------------------------------------------------ 14 : la porte s'entrouvre 
def p14():
    R=random.Random(63); xb,xm=566,842; s=fond(J2)+el(720,470,320,320,J1)
    s+=''.join(tulipe(560+i*52+(j%2)*26,40+j*62,1.05,J3) for i in range(7) for j in range(22))+D([(560,-20),(860,-20),(860,140),(560,330)],J3,.8)+bloc(540,1180,320,240,J5,a=0)+tr('M540 1180H860',J1,5)
    # elle : méfiante, coupée par la porte ; elle regarde vers lui
    s+=g('translate(764 1420) scale(-8 8)',usuriere_buste())
    # le vantail, qui recule vers la chambre ; sa tranche
    v=porte_rouge(-20,-20,600,1420,R)+panneau_(60,110,400,430)+panneau_(60,640,400,520)
    s+=clip(poly([(-20,-20),(xb-22,26),(xb-22,1318),(-20,1400)]),v+D([(-20,-20),(330,-20),(-20,720)],J8,.42))+D([(xb-22,26),(xb+16,30),(xb+16,1304),(xb-22,1318)],J5)+tr(f'M{xb+16} 30V1304',J0,6)+tr(f'M{xb-22} 26V1318',J8,5)+tr(f'M-20 -20L{xb-22} 26',J8,8)
    s+=el(486,600,24,24,J8)+el(486,597,19,19,J2)+el(481,592,6,6,J0)+S([(468,650,1),(504,650,1),(508,690),(500,740,1),(472,740,1),(464,690)],J8)+el(486,680,7,7,J2)+D([(483,682),(489,682),(493,712),(479,712)],J2)
    # le chambranle de droite et le mur du palier, dans l'ombre
    s+=bloc(xm,-20,46,1420,J8,a=0)+tr(f'M{xm} -20V1400',J0,6)+bloc(xm+46,-20,200,1420,J7,a=0)+tr(f'M{xm+46} -20V1400',J4,4)+''.join(tulipe(930+i*58+(j%2)*29,40+j*70,1.1,J8) for i in range(4) for j in range(20))
    # la chaîne, tendue entre les deux
    pl=lambda x,y: bloc(x-20,y-46,40,92,J8,a=0)+bloc(x-15,y-41,30,82,J2,a=0)+el(x,y-26,5,5,J8)+el(x,y+26,5,5,J8)
    s+=pl(520,850)+pl(xm+24,836); P=[(mix(528,xm+16,u),mix(850,836,u)+64*math.sin(math.pi*u)) for u in [q/11 for q in range(12)]]
    for i,(a,b) in enumerate(zip(P,P[1:])):
        an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); s+=au((a[0]+b[0])/2,(a[1]+b[1])/2,1,(el(0,0,20,11,'none',J8,13)+el(0,0,20,11,'none',J2,6)) if i%2==0 else (tr('M-18 0H18',J8,13)+tr('M-18 0H18',J1,6)),an)
    s+=clip(poly([(-20,-20),(xb-22,26),(xb-22,1318),(-20,1400)]),D([(250+x*9.8,1840-v*138*8.6) for x,v in notre_ombre()],J8,.62))
    return s+poussiere(40,(560,120,860,1100),J0,4)
# ------------------------------------------------ 15 : le coup ; la hache seule, les pièces qui volent
def piece(x,y,r,a,e): return au(x,y,1,el(0,r*.12,r,r*e+r*.10,J8)+el(0,r*.08,r,r*e,J4)+el(0,0,r,r*e,J2)+el(0,0,r*.74,r*e*.74,'none',J5,max(2,r*.06))+el(0,0,r*.3,r*e*.3,J3),a)
HX,HY,HA,HK=606,540,164,21.5                                     # le fer du 16
def coup(s): return g(f'translate({HX} {HY}) rotate({HA}) scale({HK} {-HK})',s)
def vers(a,b): c_,s_=math.cos(math.radians(HA)),math.sin(math.radians(HA)); return (HX+HK*(a*c_+b*s_),HY+HK*(a*s_-b*c_))     # a : vers le tranchant, b : vers le manche
OH=[(-5,-3.3,1),(2.4,-3.7),(7,-4.4),(14.9,-10.4,1),(17.3,0),(14.6,12.2,1),(6.6,4.2),(2.6,3.6),(2.5,22),(3.3,42.4),(-1.6,44.4),(-.7,22),(-1.6,3.7),(-5,3.3,1)]
A15='translate(452 566) rotate(124) scale(22.5 -22.5)'
def p15():
    """Et c'est fait. Dans ses yeux, au comptoir du 8 : le fer s'abat, la lampe se balance, les piles volent ; d'elle, il ne reste que le foulard rouge, tombé sur le comptoir."""
    R=random.Random(12); T=850; s=fond(J8)+el(SX-60,560,900,760,J7)+el(SX-40,600,560,520,J6)+g('rotate(11 712 -60)',boutique(R,T+60))
    s+=D([(-20,T),(1100,T),(1100,1400),(-20,1400)],J5)+D([(60,T),(760,T),(1000,1400),(-20,1400),(-20,1000)],J4)+tr(f'M-20 {T}H1100',J1,5)+''.join(trait(-20,y,1100,y,3,J7,R) for y in (900,962,1040,1140,1270))
    # le comptoir se fend sous le fer
    ix,iy=250,930; s+=D([(ix-90,iy-22),(ix-20,iy-30),(ix+90,iy-6),(ix+40,iy+20),(ix-40,iy+18)],J8)+''.join(D(P,J8) for P in ([(ix-60,iy),(ix-150,iy+30),(ix-250,iy+24),(ix-150,iy+44),(ix-40,iy+16)],[(ix+50,iy),(ix+170,iy+40),(ix+230,iy+90),(ix+160,iy+58),(ix+30,iy+16)],[(ix-10,iy+10),(ix+30,iy+110),(ix-20,iy+190),(ix+8,iy+110),(ix-34,iy+14)]))
    for x,y,r,n in ((880,930,34,6),(990,962,40,8),(760,1010,40,3),(940,1072,54,5),(820,1240,70,4),(1020,1262,74,6),(420,1290,76,2)): s+=rouleau(x,y,n,r,R)
    # le fer ; le manche vient de nous, par le bas à droite
    s+=g('translate(26 34)',g(A15,S(OH,J8,.45)))+g(A15,hache(.24))
    for x,y,r,a,e in ((120,800,36,-30,.5),(60,640,28,40,.8),(330,1010,40,14,.4),(180,520,24,-60,.6),(420,900,34,60,.7),(520,1010,38,-22,.42),(600,860,32,34,.85),(90,1090,46,-14,.4),(250,1140,50,8,.36),(330,700,24,20,.9),(560,760,22,75,.5),(700,900,26,-30,.55)): s+=piece(x,y,r,a,e)
    # le foulard, encore en l'air dans la lumière
    ch=[(-120,-46,1),(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(-26,36),(-84,14)]; s+=g('translate(610 1128) rotate(-9) scale(1.12 .8)',S([(x+8,y+14,*r) for x,y,*r in ch],J8,.5)+S(ch,RD)+S([(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(18,20),(0,-20)],RS))
    return s
# ------------------------------------------------ 16 : crac ; le fer dans le plancher
def p16():
    """Crac : le fer planté dans le plancher, qui se fend dans le fil du bois."""
    R=random.Random(88); s=fond(J8); fl=''
    for i in range(11):                                       # les lames, dans l'axe du manche ; la lumière de la lampe au milieu
        x=-560+i*200; y=-900
        while y<1500:
            h=R.uniform(620,1100); t=RD if i in (4,5,6) else RS if i in (3,7) else J7
            fl+=bloc(x+3,y,194,h-4,t,a=0)+''.join((lambda q,w: trait(x+q,y+w,x+q+R.uniform(-4,4),y+w+R.uniform(60,190),3.4,RS if t==RD else J8,R))(R.uniform(12,184),R.uniform(10,h-190)) for _ in range(12))+''.join(tr(f'M{x+R.uniform(50,150):.0f} {y+h*q:.0f}q18 34 0 68q-18 -34 0 -68',J8 if t!=RD else RS,3.4) for q in (.25,.7))+''.join(el(x+a,b,5,5,J8) for a in (20,176) for b in (y+18,y+h-22)); y+=h
    cx,cy=vers(13.2,1); s+=g(f'translate({cx:.0f} {cy:.0f}) rotate({HA})',g('translate(-540 0)',fl))
    # la fente : dans le fil du bois, large sous le fer, puis de plus en plus fine
    U=lambda a,b: vers(13.2+a,b)
    def fente(P,w): return D([U(a-w*k,b) for (a,b),k in P]+[U(a+w*k,b) for (a,b),k in P[::-1]],J8)
    L_=[((0,-30),0),((.8,-26),.3),((-1.2,-21),.5),((.9,-17),.7),((-.6,-12.5),1),((.3,-6),1.25),((0,1),1.35),((-.4,8),1.25),((.8,13.5),1),((-1,18),.8),((.9,23),.6),((-.9,28),.45),((.6,33),.3),((0,40),0)]
    s+=g('translate(-7 -9)',fente(L_,2.1).replace(J8,J1))+fente(L_,2.1)
    for P in ([((-.5,-12),1),((-4,-17),.7),((-3.4,-22),.5),((-7,-28),0)],[((1,9),1),((5,13),.7),((4.4,19),.5),((8,25),0)],[((1,-6),1),((5,-11),.6),((9,-13),0)],[((-.6,16),1),((-4.4,21),.6),((-4,27),0)]): s+=fente(P,.85)
    # les éclats
    for a,b,r,l in ((-6,-15,-40,90),(5,-10,30,84),(-7,-19,70,60),(7,7,-15,76),(6,-18,15,60),(4.5,17,60,60),(9,0,100,54)): x,y=U(a,b); s+=au(x,y,1,D([(-l*.5+7,1),(l*.5+7,8),(-l*.4+7,19)],J8,.6)+D([(-l*.5,-10),(l*.5,-2),(-l*.4,10)],J2)+D([(-l*.5,-10),(l*.5,-2),(-l*.45,0)],J0),r)
    # la hache, au même endroit qu'au 15 ; le tranchant est dans le bois
    s+=g('translate(-34 52)',clip(poly([vers(-60,-60),vers(11,-60),vers(11,80),vers(-60,80)]),coup(S(OH,J8,.42))))
    J_=[(13.6+R.uniform(-.5,.5),-14+q*1.6) for q in range(19)]; s+=clip(poly([vers(-60,-60),vers(13.4,-60)]+[vers(a,b) for a,b in J_]+[vers(13.4,80),vers(-60,80)]),coup(hache(.26)))
    s+=fente([((1.2,-11.5),0),((1.0,-8),.5),((1.3,-3),.7),((1.0,2),.6),((1.3,8),.7),((1.1,13),0)],1.1)
    # ce qui est tombé : une frange du châle, quelques pièces
    s+=''.join(piece(x,y,r,0,.96) for x,y,r in ((130,300,40),(930,250,44),(1000,380,32),(110,1040,42),(960,900,36),(860,120,28)))
    return s+poussiere(40,(200,300,900,1000),J0,4)
# ------------------------------------------------ 17 à 20 : toujours dans ses yeux, jusqu'à la fuite
def ombre_svg(x,y,k,op,t=J8,l=1.): return D([(x+a*k*l,y-v*138*k) for a,v in notre_ombre()],t,op)
def panier_noir():
    """Un panier rond, tout noir, un linge blanc qui dépasse. (0,0) : le milieu du bord."""
    return tr('M-15 1C-16 -24 16 -24 15 1',J8,2.6)+S([(-14,1),(-11,-5),(-4,-7.4),(2,-5.6),(8,-7.6),(13,-3.6),(14,1),(10,3,1),(4,1),(-2,3.4),(-9,1.4)],J0)+S([(-17,-.6,1),(17,-.6,1),(16.6,3),(13.6,12),(9,16.4,1),(-9,16.4,1),(-13.6,12),(-16.6,3)],J8)
DX0,DX1,DY0,DY1=408,672,250,872                                   # la porte ouverte, la même au 17 et au 18
def entree(R,c1,c2,c3):
    """La pièce noire de la vieille, vue du fond ; au bout, la porte ouverte sur le palier. c1, c2, c3 : l'encre de la lumière."""
    s=bloc(-20,-20,1140,DY1+20,J6,a=0)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J7) for i in range(18) for j in range(13))+bloc(-20,DY1-96,1140,96,J7,a=0)+tr(f'M-20 {DY1-96}H1100',J5,4)
    s+=bloc(-20,DY1,1140,520,J5,a=0); e=lambda x,y: (540+(x-540)*(1+(y-DY1)/210),y)
    for i in range(-11,13): a=540+i*44; q=[e(a,DY1),e(a+44,DY1),e(a+44,1400),e(a,1400)]; s+=D(q,c2 if DX0<=a<DX1-20 else J4 if i%3 else J5)+tr('M%.0f %.0fL%.0f %.0f'%(*q[0],*q[3]),J8,4)+''.join((lambda u,x: trait(*e(x,DY1+u),*e(x,DY1+u+R.uniform(30,80)),3,J5 if DX0<=a<DX1-20 else J7,R))(R.uniform(10,400),a+R.uniform(6,38)) for _ in range(3))
    s+=D([(DX0,DY1),(DX1,DY1),e(DX1,1010),e(DX0,1010)],c1)
    s+=bloc(DX0-26,DY0-26,DX1-DX0+52,DY1-DY0+26,J8,a=0)+tr(f'M{DX0-26} {DY1}V{DY0-26}H{DX1+26}V{DY1}',J3,5)+bloc(DX0,DY0,DX1-DX0,DY1-DY0,c1,a=0)+''.join(tulipe(DX0+22+i*48+(j%2)*24,DY0+30+j*58,.95,c3) for i in range(6) for j in range(11) if DX0+22+i*48+(j%2)*24<DX1-12)
    # le vantail rouge, ouvert vers nous
    v=[(DX1,DY0),(DX1+156,DY0-66),(DX1+156,DY1+96),(DX1,DY1)]; w=lambda u,h: (DX1+156*u,mix(mix(DY0,DY0-66,u),mix(DY1,DY1+96,u),h)); s+=D(v,RS)+''.join(D([w(.18,a),w(.84,a),w(.84,b),w(.18,b)],RD)+tr('M%.0f %.0fL%.0f %.0fL%.0f %.0f'%(*w(.18,b),*w(.18,a),*w(.84,a)),J8,3) for a,b in ((.07,.44),(.54,.92)))+D([w(1,0),(DX1+170,DY0-62),(DX1+170,DY1+92),w(1,1)],J3)+el(*w(.92,.5),8,9,J1)
    return s
def p17():
    """Lizaveta rentre trop tôt : on relève la tête, elle est là, dans la lumière de la porte."""
    R=random.Random(91); s=entree(R,J0,J1,J2); k=4.0
    s+=D([(496,882),(584,882),(640,1400),(440,1400)],J8,.78)+au(540,884,k,lizaveta_(-90,-36)+g('translate(-15 -53) scale(.92)',panier_noir()))
    # la hache, encore dans nos mains : le tranchant prend un peu de lumière
    s+=g('translate(836 1120) rotate(28) scale(-21 21)',hache(.24))
    return s+poussiere(50,(360,300,760,1200),J0,3)
LUM[17]=(R4(DX0,DY0,DX1-DX0,DY1-DY0)+Z((DX0,DY1),(DX1,DY1),(760,1010),(320,1010))+fer('translate(836 1120) rotate(28) scale(-21 21)',1),Z((DX0-30,DY0-30),(DX1+30,DY0-30),(DX1+176,DY0-70),(DX1+176,DY1+100),(DX1+30,DY1),(900,1400),(180,1400),(DX0-30,DY1))+fer('translate(836 1120) rotate(28) scale(-21 21)'))
def p18():
    """Il frappe encore : la porte est vide et rouge, le panier est renversé."""
    R=random.Random(91); s=entree(R,RD,RS,RS)
    s+=S([(330,1292),(440,1268),(640,1276),(740,1300),(600,1322),(420,1320)],J8,.55)
    s+=g('translate(560 1196) rotate(112) scale(7.4)',tr('M-15.4 1C-18 -30 18 -30 15.4 1',J8,2.8)+S([(-17,-.6,1),(17,-.6,1),(16.8,3),(14,12.4),(9.4,17,1),(-9.4,17,1),(-14,12.4),(-16.8,3)],J8)+''.join(tr(f'M{-x} {y}Q0 {y+1.8} {x} {y}',RF,.55) for x,y in ((15.6,4),(14.2,8),(12,12)))+''.join(tr(f'M{x} 2.4L{x*.72:.1f} 15.4',RF,.55) for x in (-12,-8,-4,0,4,8,12))+tr('M-16.6 .6H16.6',RS,1))
    # le fer retombe
    H=lambda s_: g('translate(730 474) rotate(-38) scale(-25 25)',s_); s+=g('translate(22 34)',H(S(OH,J8,.5)))+H(hache(.24))
    return s+poussiere(40,(360,300,760,1200),J0,3)
LUM[18]=(R4(DX0,DY0,DX1-DX0,DY1-DY0)+Z((DX0,DY1),(DX1,DY1),(980,1400),(100,1400))+fer('translate(730 474) rotate(-38) scale(-25 25)',1),Z((DX0-30,DY0-30),(DX1+30,DY0-30),(DX1+176,DY0-70),(DX1+176,DY1+100),(DX1+30,DY1),(900,1400),(180,1400),(DX0-30,DY1))+fer('translate(730 474) rotate(-38) scale(-25 25)'))
def fuite(u=.12):
    """Il s'enfuit, dans ses yeux : on court le long du quai. u : de 0 à 1, trois foulées ; les réverbères défilent, l'image monte et descend, elle roule un peu.
    Renvoie (dessin, lumière, pénombre)."""
    R=random.Random(6); ph=3*math.pi*u; haut,lat,rol=38*abs(math.sin(ph)),18*math.sin(ph),-5+2.2*math.sin(ph); hz=640
    T_=lambda q: g(f'translate({lat:.1f} {haut-22:.1f}) rotate({rol:.2f} 540 900) translate(540 680) scale(1.2) translate(-540 -680)',q)
    loin=lambda q: g(f'translate({-40*u:.1f} 0)',q); sx,sy=690,430
    v=ciel_(sx,sy,190)
    for x,y,w in ((250,250,420),(960,190,300)): v+=S([(x-w/2,y,1),(x-w*.1,y-13),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+9),(x-w*.25,y+6)],J0,.8)
    v+=toits(range(-100,1260,62),hz-14,(26,100),62,RD,R)+fleche(940,hz-20,250,13,RD)+toits(range(-100,1260,78),hz-6,(10,46),78,RS,R)+isaac(352,hz-8,1.1,J7,J2,J4)+fleche(110,hz,300,14,J7)+fleche(1010,hz,250,12,J7)+toits(range(-100,1260,96),hz+4,(8,38),96,J8,R,J1)+bloc(-120,hz-2,1400,22,J8,a=0)+tr(f'M-120 {hz+19}H1260',J3,4)
    v+=D([(-120,hz+20),(1260,hz+20),(1260,1000),(-120,1000)],RD)+eau(hz+20,sx,150,R,26,900); s=loin(v)
    # le quai : la grille, puis les dalles, tout en biais ; les traits s'étirent avec la vitesse
    Y=lambda x,h: 900-.13*(x-540)+h; d=1000*u
    s+=''.join(tr(f'M{x:.0f} {Y(x,-150):.0f}V{Y(x,10):.0f}',J8,11)+tr(f'M{x:.0f} {Y(x,-128):.0f}q22 26 0 52q-22 -26 0 -52',J8,6) for x in [(-160+i*58-(d%58)) for i in range(26)])
    s+=D([(-160,Y(-160,-168)),(1260,Y(1260,-168)),(1260,Y(1260,-140)),(-160,Y(-160,-140))],J8)+tr(f'M-160 {Y(-160,-168):.0f}L1260 {Y(1260,-168):.0f}',J3,4)
    s+=D([(-160,Y(-160,0)),(1260,Y(1260,0)),(1260,1700),(-160,1700)],J4)+D([(-160,Y(-160,0)),(1260,Y(1260,0)),(1260,Y(1260,36)),(-160,Y(-160,36))],J8)
    h=36.; q=0
    while h<760:
        e=34+h*.17; x=-400-((d*(1+h/420))%(230+h*.6)); s+=tr(f'M-160 {Y(-160,h+e):.0f}L1260 {Y(1260,h+e):.0f}',J8,3+h*.005)
        while x<1300: w=230+h*.6; s+=(D([(x+4,Y(x,h+3)),(x+w-4,Y(x+w,h+3)),(x+w-26,Y(x+w-26,h+e-3)),(x-22,Y(x-22,h+e-3))],R.choice((J2,J3,J3,J4))))+trait(x+R.uniform(20,90),Y(x+50,h+e*.5),x+R.uniform(140,w),Y(x+150,h+e*.5)-6,2.6+h*.004,J5,R); x+=w
        h+=e; q+=1
    # les réverbères : allumés, tout proches, ils filent vers la gauche
    L0=L1=''
    for x0,k in ((286,1.),(1196,1.06),(2150,1.12)):
        x=x0-(620*u+560*u*u); y=Y(x,250)+30*(k-1); G_=lambda q_: g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})',q_)
        if not -500<x<1500: continue
        vit=poly([(-46,-792),(-78,-968),(78,-968),(46,-792)])
        s+=G_(D([(-30,-6),(30,-6),(-190,330),(-370,330)],J8,.75)+D([(-15,0),(15,0),(11,-790),(-11,-790)],J8)+D([(-36,14),(36,14),(26,-150),(-26,-150)],J8)+el(0,-180,26,10,J8)+el(0,-470,20,8,J8)+D([(-60,-782),(60,-782),(96,-984),(-96,-984)],J8)+p(vit,J1)+el(0,-866,34,58,J0)+tr('M-24 -968L-14 -792M24 -968L14 -792',J8,7)+D([(-142,-980),(0,-1074),(142,-980)],J8)+el(0,-1086,12,14,J8))
        L0+=G_(p(vit,BL)+el(20,40,330,92,BL)); L1+=G_(el(0,-866,250,250,BL)+el(20,60,640,210,BL))
    clair=T_(loin(O(sx,sy,192)+Z((sx-90,hz+20),(sx+90,hz+20),(sx+140,900),(sx-140,900)))+L0); demi=T_(loin(O(sx,sy,372)+R4(-120,hz+20,1400,260))+L1)
    return T_(s),clair,demi
def p19(): return fuite()[0]
LUM[19]=fuite()[1:]
def mouvement():
    """Le mouvement de la fuite, en cinq instants : pour juger l'idée avant de l'animer."""
    from PIL import Image,ImageDraw,ImageFont
    o=Image.new('RGB',(5*520+24,730),'#f4eedf'); d=ImageDraw.Draw(o); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',23)
    for i,(u,t) in enumerate(((0,'on part'),(.17,'on monte'),(.34,'on retombe'),(.52,'on remonte'),(.70,'on retombe'))):
        q=fuite(u); rend_nuit('_f',*q); o.paste(Image.open(f'{SORTIE}/_f.jpg').resize((500,630),Image.LANCZOS),(22+i*520,66)); d.text((22+i*520,34),f'{i+1} · {t}',fill='#231d20',font=F,anchor='lm')
    os.remove(f'{SORTIE}/_f.jpg'); o.save(f'{SORTIE}/fuite-mouvement.jpg',quality=92)
def p20():
    """Le butin sous la pierre : elle au premier plan, lui déjà loin, sous le porche."""
    R=random.Random(103); s=bloc(-20,-20,1140,800,J6,a=0)
    for j in range(17):
        for i in range(9): x=-60+i*140+(j%2)*70; s+=bloc(x+3,-14+j*46,134,40,R.choice([J6,J6,J5,J7]),a=0)
    for x,y in ((150,120),(350,120),(790,120),(970,120)): s+=bloc(x-52,y-14,104,14,J8,a=0)+bloc(x-42,y,84,150,J8,a=0)+bloc(x-34,y+8,30,134,J7,a=0)+bloc(x+4,y+8,30,134,J7,a=0)+bloc(x-50,y+150,100,11,J4,a=0)
    # le porche, la rue claire derrière
    a,b,yt,yb=446,690,356,770; arc=f'M{a} {yb}V{yt+122}A122 122 0 0 1 {b} {yt+122}V{yb}Z'; s+=p(arc,'none',J8,60)+p(arc,'none',J4,7)+p(arc,J1)+clip(arc,el(596,520,92,92,J0)+tr('M516 520a92 92 0 1 0 184 0a92 92 0 1 0 -184 0',J8,4)+toits(range(430,720,46),yb-28,(20,60),46,RD,R)+toits(range(440,720,54),yb,(6,28),54,J8,R,J2))
    # la cour
    s+=bloc(-20,yb,1140,640,J6,a=0); y=yb+2.; j=0
    while y<1390:
        h=13+(y-yb)*.085; x=-80-(j%2)*40; w=62+(y-yb)*.12
        while x<1110: e=abs(x+w/2-568)/(118+(y-yb)*.40); s+=S([(x+3,y+h*.2),(x+w*.2,y+2),(x+w*.8,y+2),(x+w-3,y+h*.2),(x+w-3,y+h*.8),(x+w*.8,y+h-2),(x+w*.2,y+h-2),(x+3,y+h*.8)],(R.choice([J0,J1,J1]) if y<930 else R.choice([J1,J2,J2])) if e<.9 else R.choice([J4,J5]) if e<1.3 else R.choice([J6,J7]),n=4); x+=w
        y+=h; j+=1
    s+=au(566,818,1.72,g('scale(1 1)',ombre(0,40,vers=(-.06,-1),long=1.9,op=.8))+homme(0,lum=J0,vers=(1.8,-.9)))
    # la pierre, énorme ; dessous, la bourse, la chaîne, l'or
    s+=S([(80,1290),(300,1236),(760,1250),(1000,1300),(860,1360),(200,1360)],J8)
    P_=[(116,1240,1),(170,1064),(300,962,1),(560,926),(760,980,1),(900,1090),(956,1226,1),(700,1262),(420,1250)]; s+=g('translate(6 -7)',S(P_,J1))+S(P_,J6)+D([(300,962),(560,926),(760,980),(620,1056),(390,1050)],J4)+D([(760,980),(900,1090),(956,1226),(720,1258),(620,1056)],J5)+tr('M390 1050L620 1056L720 1258M300 962L390 1050L330 1246',J8,5)+tr('M560 926L760 980L900 1090',J0,4)
    for _ in range(60): x,yy=R.uniform(180,880),R.uniform(1000,1230); s+=trait(x,yy,x+R.uniform(14,60),yy+R.uniform(-10,10),2.8,J8 if R.random()<.65 else J4,R)
    s+=S([(380,1256,1),(396,1240),(470,1236),(560,1240),(640,1246,1),(676,1284),(620,1322),(430,1322),(366,1292)],J8)+S([(430,1310,1),(418,1282),(446,1262),(476,1256),(506,1262),(534,1284),(520,1310,1)],RD)+S([(476,1256),(506,1262),(534,1284),(520,1310,1),(488,1310,1),(494,1280)],RS)+tr('M452 1262Q476 1270 500 1260',J2,5)
    s+=''.join(piece(x,y,r,a,e) for x,y,r,a,e in ((560,1302,17,8,.5),(592,1290,15,-12,.55),(612,1308,16,0,.45),(402,1306,14,10,.5)))
    s+=''.join(tr(f'M{x} {y}q{d} {-h*.6:.0f} {d*2} {-h}',J8,5) for x,y,d,h in ((110,1262,-6,60),(130,1262,4,80),(96,1264,-10,44),(946,1250,8,70),(966,1250,14,52),(926,1252,2,90)))
    return s+poussiere(40,(420,420,760,1000),J0,3)
LUM[20]=(Z((446,770),(446,470),(480,390),(568,354),(656,390),(690,470),(690,770),(740,940),(396,940))+O(520,1290,170,44),O(568,560,230,270)+Z((420,770),(716,770),(1010,1240),(1010,1400),(70,1400),(70,1240)))
LUM[6]=cones6()
LUM.update({12:(Z((430,180),(476,180),(470,430),(590,900),(600,1400),(280,1400),(350,900),(440,430)),Z((420,170),(590,170),(590,430),(800,760),(1000,1400),(60,1400),(220,760),(400,430))),
     13:(O(336,330,196)+R4(640,-20,20,1420),O(336,340,350)+Z((600,-20),(830,-20),(760,1400),(600,1400))),
     14:(R4(566,-20,284,1420),Z((420,-20),(560,-20),(560,1400),(330,1400))+R4(566,-20,350,1420)),
     15:(g('rotate(11 712 -60)',Z((678,220),(746,220),(842,372),(1010,960),(1060,1500),(300,1500),(400,960),(582,372)))+fer(A15,1),g('rotate(11 712 -60)',Z((678,220),(746,220),(842,372),(1200,960),(1300,1500),(60,1500),(220,960),(582,372)))+fer(A15)),
     16:(Z((120,-20),(560,-20),(760,560),(700,860),(470,1400),(300,1400),(330,800)),Z((-20,-20),(740,-20),(900,520),(1000,1400),(160,1400),(120,700)))})
# ------------------------------------------------ 21 : la fièvre ; il ouvre les yeux, sa chambre ondule
def p21():
    R=random.Random(111); C=(540,640); s=fond(J7)+el(*C,900,900,J6)+el(*C,640,640,RS)+el(*C,460,460,RD)+el(*C,330,330,J3)+el(*C,330,330,'url(#pi)')+soleil(*C,196)
    for q,r in enumerate((250,392,520,680,850)):                  # la tapisserie se détache et tourne autour du soleil
        n=10+q*4
        for i in range(n): a=2*math.pi*(i+(q%2)*.5)/n+q*.2; x,y=C[0]+r*math.cos(a),C[1]+r*math.sin(a); s+=au(x,y,1.5+q*.75,tulipe(0,8,1,J8 if q else J5),math.degrees(a)+90)
    s+=toits(range(330,760,56),806,(20,60),56,RS,random.Random(3))+toits(range(330,760,64),816,(6,30),64,J8,random.Random(4),J1) if False else ''
    return s
def ondule(im):
    """Tout ondule et se dédouble ; puis ses paupières, lourdes, aux bords de l'image."""
    h,w=im.shape[:2]; y,x=np.mgrid[0:h,0:w].astype('float32'); dx,dy=x-540,y-640; r=np.sqrt(dx*dx+dy*dy)+1; d=20*np.sin(r/38)*np.clip(r/240-.5,0,1.5); t=.34*np.exp(-r/520)
    X=540+(dx*np.cos(t)-dy*np.sin(t))*(1+d/r)+12*np.sin(y/58); Y=640+(dx*np.sin(t)+dy*np.cos(t))*(1+d/r)+9*np.sin(x/72)
    a=cv2.remap(im,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); b=np.roll(np.roll(a,34,1),-14,0); a=cv2.addWeighted(a,.66,b,.34,0)
    oeil=trame_('<rect width="1080" height="1360" fill="#000000"/>'+p('M-160 700C120 330 360 214 560 214C800 214 1010 360 1240 640C1010 960 790 1096 540 1096C300 1096 90 960 -160 700Z',BL))[...,:1]/255
    bord=trame_('<rect width="1080" height="1360" fill="#000000"/>'+p('M-160 700C120 280 350 158 560 158C820 158 1030 320 1240 640C1030 1000 800 1146 540 1146C290 1146 80 1000 -160 700Z',BL))[...,:1]/255
    nuit_=np.array([18,14,17],'float32'); return (a*oeil+(a*.22+nuit_*.6)*(bord-oeil)+nuit_*(1-bord)).clip(0,255).astype('uint8')
LUM[21]=(O(540,640,470),O(540,640,700))
# ------------------------------------------------ 22 et 23 : le juge
def cigarette(x,y,sg,k=1,fumee_=1):
    return D([(x,y-4*k),(x+sg*46*k,y-9*k),(x+sg*46*k,y-1*k),(x,y+4*k)],J0)+D([(x+sg*40*k,y-8.4*k),(x+sg*50*k,y-9.4*k),(x+sg*50*k,y-.6*k),(x+sg*40*k,y-1.4*k)],RD)+el(x+sg*50*k,y-5*k,6*k,5.4*k,RG)
def courbe(P,n=14):
    """Une ligne souple qui passe par tous les points, ouverte."""
    o=[]
    for i in range(len(P)-1):
        a,b,c_,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n): t=k/n; o.append(tuple(.5*(2*q+(r-p_)*t+(2*p_-5*q+4*r-s_)*t*t+(3*q-p_-3*r+s_)*t**3) for p_,q,r,s_ in zip(a,b,c_,d)))
    return o+[tuple(P[-1])]
def ruban(Q,L):
    """Un ruban de largeur variable le long d'une ligne."""
    A=[];B_=[]; n=len(Q)
    for i,((x,y),e) in enumerate(zip(Q,L)):
        a=Q[max(0,i-1)]; b=Q[min(n-1,i+1)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; A.append((x-(b[1]-a[1])/d*e,y+(b[0]-a[0])/d*e)); B_.append((x+(b[1]-a[1])/d*e,y-(b[0]-a[0])/d*e))
    return A+B_[::-1]
def volute(P,w,t,op=1):
    Q=courbe(P); n=len(Q); return D(ruban(Q,[w*(.12+math.sin(math.pi*i/(n-1))**.8+.2*math.sin(i*.33)) for i in range(n)]),t,op)
def p22():
    """Le juge Porphyre ne l'arrête pas : entre eux deux, la porte reste grande ouverte."""
    R=random.Random(121); s=fond(J7)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J8) for i in range(18) for j in range(14)); a,b,yt,yb=404,676,176,900
    s+=el(540,560,560,660,J4)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J7) for i in range(18) for j in range(14) if math.hypot((24+i*62+(j%2)*31-540)/520,(20+j*72-560)/620)<1.2)
    s+=bloc(a-30,yt-30,b-a+60,yb-yt+30,J8,a=0)+tr(f'M{a-30} {yb}V{yt-30}H{b+30}V{yb}',J3,5)+bloc(a,yt,b-a,yb-yt,J1,a=0)+clip(rect(a,yt,b,yb),el(540,430,96,96,J0)+tr('M454 424a96 96 0 1 0 192 0a96 96 0 1 0 -192 0',J8,4)+toits(range(380,720,50),700,(20,64),50,RD,R)+toits(range(380,720,58),730,(6,28),58,J8,R,J2)+bloc(a,724,b-a,200,J4,a=0))
    v=[(b,yt),(b+150,yt-56),(b+150,yb+90),(b,yb)]; s+=D(v,RS)+D([(b+26,yt+40),(b+126,yt+8),(b+126,yt+330),(b+26,yt+326)],RD)+D([(b+26,yt+390),(b+126,yt+404),(b+126,yb+26),(b+26,yb-28)],RD)+D([(b+150,yt-56),(b+162,yt-52),(b+162,yb+88),(b+150,yb+90)],J3)+el(b+134,yt+372,8,9,J1)
    # eux : face à face, coupés par le bureau
    T=968; k=5.6; s+=au(338,T+74*k,k,homme(90,4,tete=10,torse=44))+au(748,T+68*k,k*1.02,juge_(-90,-40))
    x,y=748-11.4*k*1.02,T+68*k-117.4*k*1.02; s+=cigarette(x+4,y,-1,1.0)
    s+=volute([(x-48,y-14),(x-66,y-70),(x-30,y-130),(x-70,y-200),(x-40,y-280),(x-84,y-350),(x-60,y-420)],8,J3)
    s+=D([(-20,T-26),(1100,T-26),(1100,T+30),(-20,T+30)],J4)+D([(300,T-26),(780,T-26),(900,T+30),(180,T+30)],J2)+tr(f'M-20 {T+30}H1100',J1,5)+bloc(-20,T+30,1140,400,J7,a=0)+''.join(bloc(x,T+74,w,270,J6,a=0)+tr(f'M{x} {T+344}V{T+74}H{x+w}',J8,4) for x,w in ((40,300),(390,300),(740,300)))
    # sur le bureau, rien contre lui : un dossier fermé, un encrier
    s+=D([(486,T-18),(626,T-18),(650,T+14),(470,T+14)],J0)+D([(486,T-18),(626,T-18),(628,T-12),(484,T-12)],J2)+tr(f'M520 {T}H600',J5,3)
    return s
LUM[22]=(R4(404,176,272,724)+Z((404,900),(676,900),(800,998),(280,998)),O(540,560,540,640)+Z((300,900),(780,900),(1100,998),(1100,1400),(-20,1400),(-20,998)))
def p23():
    """Il bavarde, il plaisante, il attend : sa fumée fait le tour de lui, comme une corde."""
    R=random.Random(131); s=fond(J7)+el(560,600,760,760,J4)+el(520,560,470,470,J3)
    s+=''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J5) for i in range(18) for j in range(17))
    T=1130; k=7.4; X=430; an=lambda y,rx,ry,dev: (p(f'M{X-rx} {y}A{rx} {ry} 0 0 {1 if dev<0 else 0} {X+rx} {y}','none'))
    HEL=[(X+(262+34*math.sin(q*.7)+q*6)*math.cos(q),T-452+q*23+(84+q*2)*math.sin(q)+12*math.sin(q*1.7)) for q in [z*.09 for z in range(4,150)]]; N=len(HEL); LG=[(6+15*abs(math.sin(i*.047+.6))+5*math.sin(i*.19))*min(1,(N-i)/22+.05) for i in range(N)]
    dv=lambda i: math.sin((i+4)*.09)>-.02
    def bouts(av):
        o=''; i=0
        while i<N:
            j_=i
            while j_<N and dv(j_)==av: j_+=1
            if j_-i>2: a_,b_=max(0,i-1),min(N,j_+2); o+=D(ruban(HEL[a_:b_],LG[a_:b_]),J0 if av else J2)
            i=max(j_,i+1)
        return o
    s+=bouts(False)+au(X,T+70*k,k,homme(90,4,tete=20,torse=44))+bouts(True)
    # le juge, au bord du cadre : une masse noire, et la braise
    kk=8.6; s+=au(1010,T+62*kk,kk,juge_(-90,-30)); x,y=1010-11.6*kk,T+62*kk-117.4*kk; s+=cigarette(x+8,y,-1,1.4)+volute([(x-60,y-10),(x-96,y-60),(x-60,y-120),(x-120,y-170),(HEL[0][0],HEL[0][1])],12,J0)
    s+=D([(-20,T),(1100,T),(1100,T+44),(-20,T+44)],J4)+D([(120,T),(800,T),(900,T+44),(40,T+44)],J3)+tr(f'M-20 {T+44}H1100',J1,5)+bloc(-20,T+44,1140,300,J8,a=0)
    # le cendrier plein : il a tout son temps
    s+=S([(700,T+6,1),(836,T+6,1),(816,T+34),(720,T+34)],J8)+''.join(D([(718+i*15,T+8),(727+i*15,T+8),(731+i*15+h,T-16-h),(722+i*15+h,T-17-h)],J0 if i%2 else J1) for i,h in enumerate((2,8,-4,10,0,6,-2)))
    return s
LUM[23]=(O(520,560,330),O(560,600,600,640)+R4(-20,1130,1140,44))
# ------------------------------------------------ 24 : l'aveu à Sonia (d'après le plan en ligne : la fenêtre, la lune, la bougie entre eux)
def p24():
    R=random.Random(141); a,b,yt,yb=300,780,120,730; mx,my,mr=540,372,150; T=960
    s=fond(J7)+el(540,800,760,640,J4)+el(540,820,520,430,J3)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J5) for i in range(18) for j in range(14))
    s+=bloc(a-34,yt-34,b-a+68,yb-yt+68,J8,a=0)+tr(f'M{a-34} {yb+34}V{yt-34}H{b+34}V{yb+34}',J3,4)+clip(rect(a,yt,b,yb),bloc(a,yt,b-a,yb-yt,RD,a=0)+el(mx,my,250,250,RG)+soleil(mx,my,mr)+toits(range(280,820,50),640,(24,84),50,RS,R)+isaac(420,652,.52,J8,J3,J5)+toits(range(280,820,60),660,(10,40),60,J8,R,J1)+bloc(a,654,b-a,100,J8,a=0))
    s+=bloc(530,yt,20,yb-yt,J8,a=0)+bloc(a,500,b-a,16,J8,a=0)+bloc(a-56,yb+26,b-a+112,24,J4,a=0)+tr(f'M{a-56} {yb+26}H{b+56}',J2,4)
    k=5.7; s+=au(200,T+72*k,k,homme(90,4,tete=24,torse=46))+au(886,T+70*k,k*.98,sonia_(-90,-40))
    s+=D([(-20,T),(1100,T),(1100,T+46),(-20,T+46)],J4)+D([(250,T),(830,T),(940,T+46),(140,T+46)],J2)+tr(f'M-20 {T+46}H1100',J1,5)+bloc(-20,T+46,1140,400,J8,a=0)
    # la bougie ; ce qu'elle gagne pour les siens : un pain, trois pièces
    s+=S([(490,T+18,1),(590,T+18,1),(574,T+34),(506,T+34)],J8)+bloc(524,T-128,32,148,J0,a=0)+bloc(544,T-128,12,148,J2,a=0)+S([(520,T-128,1),(528,T-134),(556,T-132,1),(556,T-96),(550,T-88),(546,T-112)],J0)+tr(f'M540 {T-130}V{T-146}',J8,4)+S([(540,T-216,1),(556,T-184),(554,T-156),(540,T-144),(526,T-156),(524,T-184)],J2)+S([(540,T-192,1),(548,T-172),(546,T-156),(540,T-150),(534,T-156),(532,T-172)],J0)
    s+=S([(642,T+28,1),(650,T+4),(688,T-12),(726,T+2),(736,T+28,1)],J8)+S([(646,T+25,1),(654,T+6),(688,T-8),(722,T+5),(732,T+25,1)],J3)+''.join(tr(f'M{x} {T+2}q8 6 6 14',J5,4) for x in (668,686,704))+''.join(piece(x,T+y,13,0,.42) for x,y in ((420,24),(446,30),(396,32)))
    return bloc(-20,-20,1140,140,J7,a=0)+g('translate(-54 34) scale(1.1)',s)
LUM[24]=tuple(g('translate(-54 34) scale(1.1)',q) for q in (R4(300,120,230,380)+R4(550,120,230,380)+R4(300,516,230,130)+R4(550,516,230,130)+O(540,820,250)+Z((250,960),(830,960),(940,1008),(140,1008)),O(540,800,560,480)+R4(266,86,548,690)+R4(-20,960,1140,50)))
# ------------------------------------------------ 25 : créature tremblante, ou le droit ? le miroir lui montre Napoléon
def p25():
    R=random.Random(151); X,Y,rx,ry=560,520,270,360; s=fond(J7)+el(X,Y+60,620,760,J4)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J8) for i in range(18) for j in range(20))
    o=lambda a,b: f'M{X-a} {Y}A{a} {b} 0 1 1 {X+a} {Y}A{a} {b} 0 1 1 {X-a} {Y}Z'
    s+=el(X+18,Y+26,rx+46,ry+46,J8,op=.6)+el(X,Y,rx+44,ry+44,J8)+el(X,Y,rx+38,ry+38,J3)+el(X-6,Y-8,rx+26,ry+26,J2)+el(X,Y,rx+16,ry+16,J5)+el(X,Y,rx+5,ry+5,J8)
    s+=''.join(au(X+(rx+31)*math.cos(q),Y+(ry+31)*math.sin(q),1.3,tulipe(0,8,1,J5),math.degrees(q)+90) for q in [2*math.pi*i/22 for i in range(22)])
    k=5.7; m=fond(J1)+el(X,Y-20,250,250,J0)+D([(200,-20),(520,-20),(180,760),(-20,760)],J2,.7)+D([(600,-20),(660,-20),(300,900),(240,900)],J0,.55)+au(X+44,Y+84*k,k,homme(180,4)+bicorne(k=.082))
    s+=clip(o(rx,ry),m)+S([(X-46,Y-ry-34,1),(X-60,Y-ry-70),(X-20,Y-ry-64),(X,Y-ry-92),(X+20,Y-ry-64),(X+60,Y-ry-70),(X+46,Y-ry-34,1)],J8)+S([(X-38,Y-ry-38,1),(X-50,Y-ry-62),(X-16,Y-ry-56),(X,Y-ry-80),(X+16,Y-ry-56),(X+50,Y-ry-62),(X+38,Y-ry-38,1)],J2)
    # lui, tête nue, de dos devant la glace
    return s+au(318,1690,7.6,homme(30,4,tete=6))
LUM[25]=(p('M290 520A270 360 0 1 1 830 520A270 360 0 1 1 290 520Z',BL),O(560,520,318,408)+O(560,580,540,680))
APRES={'21':ondule}
# ------------------------------------------------ 26 et 27 : le miroir cède
def eclats(P,n,graine):
    """Un polygone en morceaux francs, comme du verre."""
    from shapely.geometry import MultiPoint,Polygon
    from shapely.ops import voronoi_diagram
    R=random.Random(graine); G=Polygon(P); a,b,c_,d=G.bounds; Q=[]
    while len(Q)<n: x,y=(a+c_)/2+R.gauss(0,.24)*(c_-a),(b+d)/2+R.gauss(0,.26)*(d-b); Q.append((x,y))
    return [q.intersection(G) for q in voronoi_diagram(MultiPoint(Q),envelope=G).geoms if q.intersection(G).area>200]
def image_miroir(X,Y):
    k=5.7; return fond(J1)+el(X,Y-20,250,250,J0)+D([(200,-20),(520,-20),(180,760),(-20,760)],J2,.7)+au(X+44,Y+84*k,k,homme(180,4)+bicorne(k=.082))
def p26():
    """Puis il s'effondre : Napoléon tombe en morceaux ; lui, tête baissée, n'est plus qu'une ombre en bas."""
    R=random.Random(161); X,Y,rx,ry=560,470,270,360; s=fond(J7)+el(X,Y+60,620,760,J4)+''.join(tulipe(24+i*62+(j%2)*31,20+j*72,1.15,J8) for i in range(18) for j in range(20))
    s+=el(X+18,Y+26,rx+46,ry+46,J8,op=.6)+el(X,Y,rx+44,ry+44,J8)+el(X,Y,rx+38,ry+38,J3)+el(X-6,Y-8,rx+26,ry+26,J2)+el(X,Y,rx+16,ry+16,J5)+el(X,Y,rx+5,ry+5,J8)+''.join(au(X+(rx+31)*math.cos(q),Y+(ry+31)*math.sin(q),1.3,tulipe(0,8,1,J5),math.degrees(q)+90) for q in [2*math.pi*i/22 for i in range(22)])
    s+=S([(X-46,Y-ry-34,1),(X-60,Y-ry-70),(X-20,Y-ry-64),(X,Y-ry-92),(X+20,Y-ry-64),(X+60,Y-ry-70),(X+46,Y-ry-34,1)],J8)+S([(X-38,Y-ry-38,1),(X-50,Y-ry-62),(X-16,Y-ry-56),(X,Y-ry-80),(X+16,Y-ry-56),(X+50,Y-ry-62),(X+38,Y-ry-38,1)],J2)
    E=eclats([(X+rx*math.cos(a),Y+ry*math.sin(a)) for a in [2*math.pi*i/60 for i in range(60)]],24,7); m=image_miroir(X,Y); clair=''
    for q in sorted(E,key=lambda q:q.centroid.y):
        cx,cy=q.centroid.x,q.centroid.y; u=max(0,(cy-(Y-150))/(ry+150)); f=u**1.5
        dx=(cx-X)*(.05+.55*f)+R.uniform(-8,8); dy=(R.uniform(.55,1.25)*f*640 if u>.12 else R.uniform(0,8)); r=R.uniform(-1,1)*(2+75*f); k_=1-.12*f
        d='M'+'L'.join('%.1f %.1f'%c for c in q.buffer(-2.5).exterior.coords)+'Z' if not q.buffer(-2.5).is_empty and q.buffer(-2.5).geom_type=='Polygon' else ''
        if not d: continue
        t=f'translate({dx:.1f} {dy:.1f}) rotate({r:.1f} {cx:.1f} {cy:.1f})'; s+=g('translate(9 12)',g(t,p(d,J8,op=.55)))+g(t,clip(d,m)+p(d,'none',J8,2.4)+p(d,'none',J0,1.1)); clair+=g(t,p(d,BL))
    s+=au(286,1700,7.6,homme(60,4,tete=46,torse=20)); LUM[26]=(clair,O(560,520,560,700))
    return s
p26()
LUM[27]=None
def p27():
    """« C'est moi que j'ai tué » : le plancher du 16, la même fente ; dans l'éclat, c'est lui, et la fente lui passe sur le cou."""
    R=random.Random(171); s=fond(J8); fl=''
    for i in range(11):
        x=-560+i*200; y=-900
        while y<1500:
            h=R.uniform(620,1100); t=RD if i in (4,5,6) else RS if i in (3,7) else J7
            fl+=bloc(x+3,y,194,h-4,t,a=0)+''.join((lambda q,w: trait(x+q,y+w,x+q+R.uniform(-4,4),y+w+R.uniform(60,190),3.4,RS if t==RD else J8,R))(R.uniform(12,184),R.uniform(10,h-190)) for _ in range(12))+''.join(el(x+a,b,5,5,J8) for a in (20,176) for b in (y+18,y+h-22)); y+=h
    s+=g('translate(540 640) rotate(-17)',g('translate(-540 0)',fl))
    P=[(300,300),(610,210),(840,420),(800,780),(560,960),(330,860),(220,560)]; dP=poly(P)
    lui=fond(J1)+el(560,560,250,250,J0)+D([(180,200),(420,200),(300,900),(120,900)],J2,.8)+au(534,1566,7.6,homme(90,3,tete=8,torse=40))
    s+=g('translate(20 26)',p(dP,J8,op=.6))+D([(x+9,y+13) for x,y in P],J3)+clip(dP,lui)+p(dP,'none',J0,5)
    # la fente traverse le bois et le verre
    F=[(-40,980),(120,900),(250,850),(330,770),(430,776),(500,716),(590,730),(660,660),(760,650),(850,560),(960,540),(1120,440)]; w=[10,24,30,24,17,13,13,13,18,30,24,10]
    f=D([(x-3,y-q) for (x,y),q in zip(F,w)]+[(x+3,y+q) for (x,y),q in list(zip(F,w))[::-1]],J8); s+=g('translate(-4 -7)',f.replace(J8,J0))+f+''.join(D(q,J8) for q in ([(590,730),(640,800),(650,880),(660,880),(656,794),(612,722)],[(330,770),(300,690),(240,640),(244,632),(312,682),(346,768)]))
    # les autres morceaux : dans l'un, la corne du bicorne
    clair=p(dP,BL)
    for (cx,cy,r,z),q in zip(((170,300,20,96),(930,300,-30,110),(960,820,12,120),(180,1120,-16,130),(660,1120,30,86),(420,120,50,60),(900,1130,70,74)),range(7)):
        rr=random.Random(200+q); A=sorted(rr.uniform(0,2*math.pi) for _ in range(5)); Q=[(z*math.cos(2*math.pi*i/5+rr.uniform(-.35,.35)),z*rr.uniform(.6,1)*math.sin(2*math.pi*i/5+rr.uniform(-.35,.35))) for i in range(5)]; d=poly(Q)
        s+=au(cx,cy,1,g('translate(10 13)',p(d,J8,op=.6))+clip(d,g('translate(-540 -640)',fond(J1 if q%2 else J0))+(g('translate(6 1290) scale(9.4)',bicorne()) if q==3 else ''))+p(d,'none',J0,3),r); clair+=au(cx,cy,1,p(d,BL),r)
    LUM[27]=(Z((330,-20),(900,-20),(980,640),(760,1400),(200,1400),(120,700)),O(540,640,560,860)+clair)
    return s
p27()
# ------------------------------------------------ 28 : à tous ; les mêmes corps, coiffés autrement
def coiffe(n,t):
    if n==0: return D([(-9.4,-130),(-10.6,-157),(10.6,-157),(9.4,-130)],t)+D([(-16,-131.6),(16,-131.6),(15,-128),(-15,-128)],t)                                  # haut-de-forme
    if n==1: return S([(-9.6,-130,1),(-9.4,-139),(0,-144.6),(9.4,-139),(9.6,-130,1)],t)+S([(-15.5,-131.6),(0,-129),(15.5,-131.6),(14,-127.6),(0,-126.4),(-14,-127.6)],t)     # melon
    if n==2: return S([(-10.4,-130,1),(-12,-138),(0,-142),(12,-138),(10.4,-130,1)],t)+S([(-4,-131,1),(14,-131,1),(18,-127.4),(8,-127.8)],t)                             # casquette
    return ''
FOND28=[(-20,640,1),(110,610,6),(232,588,0),(352,616,9),(470,580,2),(596,596,0),(716,624,6),(836,584,1),(960,612,0),(1070,600,9)]      # les places et les chapeaux de la version en ligne
RANG28=[(30,740,0),(190,772,6),(344,730,1),(500,780,6),(640,736,0),(796,768,2),(944,726,1),(1086,770,6)]
def rang28(L,k,t): return ''.join(au(x,y+131*k,k,juge_(180,encre=t)+S([(-23,-92,1),(-15,-110),(-12.6,-124),(-13,-139),(-7,-150),(0,-152.5),(7,-150),(13,-139),(12.6,-124),(15,-110),(23,-92,1)],t) if n==6 else homme(180,3,encre=t)+coiffe(n,t)) for x,y,n in L)
def p28():
    """Demander pardon à tous, d'après la version en ligne : le soleil derrière, la foule comme un mur, et lui seul dans l'allée vide."""
    X=540; s=fond(J2)+el(X,470,620,620,J1)+el(X,470,620,620,'url(#po)')+el(X,470,430,430,RD)+tr(f'M{X+12-430} 463a430 430 0 1 0 860 0a430 430 0 1 0 -860 0',J8,5)
    a=rang28(FOND28,3.5,RF)+bloc(-20,775,1140,300,RF,a=0); b=rang28(RANG28,4.6,J8)+bloc(-20,915,1140,500,J8,a=0)
    s+=a+b+D([(508,1010),(572,1010),(860,1400),(220,1400)],J1)+D([(526,1230),(554,1230),(636,1400),(444,1400)],J8)+au(X,1234,1.12,homme(0,6))
    nuit=lambda q: re.sub(r'#[0-9a-fA-F]{6}','#000000',q); LUM[28]=(O(X,470,432)+nuit(a+b)+Z((508,1010),(572,1010),(860,1400),(220,1400)),O(X,470,620)+R4(-20,560,1140,420)+nuit(b)+Z((508,1010),(572,1010),(860,1400),(220,1400)))
    return s
LUM[28]=None; p28()
def prostre(u=FIN,souffle=0): return g('translate(1010 1026) scale(-1 1) translate(0 -1012)',agenouille(u,J8,souffle))
def p29(u=FIN):
    """Sur la place, il embrasse la terre : le front par terre, devant un soleil immense."""
    R=random.Random(191); X,Y=540,620; hz=850; s=fond(RD)+el(X,Y,520,520,RG)+el(X,Y,420,420,J2)+el(X,Y,420,420,'url(#pi)')+soleil(X,Y,340)
    s+=toits(range(-20,1130,60),hz,(40,130),60,RS,R)+toits(range(-20,1130,74),hz+4,(16,64),74,RF,R,J1)+isaac(910,hz,.95,J8,J3,J5)+fleche(120,hz,300,14,J8)
    s+=bloc(-20,hz,1140,560,J6,a=0); y=hz+4.; j=0
    while y<1390:
        h=14+(y-hz)*.10; w=80+(y-hz)*.26; x=-140-(j%2)*w/2
        while x<1110:
            e=abs(x+w/2-X)/(210+(y-hz)*.30); s+=S([(x+3,y+h*.2),(x+w*.12,y+2),(x+w*.88,y+2),(x+w-3,y+h*.2),(x+w-3,y+h*.8),(x+w*.88,y+h-2),(x+w*.12,y+h-2),(x+3,y+h*.8)],R.choice((J0,J1,J1)) if e<.7 else R.choice((J2,J3)) if e<1.15 else R.choice((J4,J5)) if e<1.6 else R.choice((J6,J7)),n=3); x+=w
        y+=h; j+=1
    s+=g('translate(70 0)',S([(190,1170),(500,1154),(840,1166),(880,1186),(540,1206),(200,1194)],J8,.75))+g('translate(150 140)',prostre(u))
    return s
LUM[29]=(O(540,620,342)+Z((330,850),(750,850),(900,1130),(1000,1400),(80,1400),(180,1130)),O(540,620,520)+R4(-20,850,1140,560))
def p30():
    """Puis il se dénonce : une feuille, sa plume, un cachet rouge ; son ombre est penchée dessus."""
    R=random.Random(201); s=fond(J6)+''.join(trait(-20,y,1100,y+R.uniform(-6,6),5,J8,R)+''.join(trait(x,y+R.uniform(20,90),x+R.uniform(60,170),y+R.uniform(20,90),3,J7,R) for x in range(0,1050,130)) for y in range(30,1380,118))+el(600,560,520,520,J3)+''.join(trait(R.uniform(140,1000),y,R.uniform(140,1000),y+4,3,J5,R) for y in range(120,1050,44))
    f=bloc(-290,-400,600,800,J8,.6,a=0)+bloc(-306,-416,600,800,J0,a=0)+D([(-306,-416),(294,-416),(294,-396),(-306,-396)],J1)+bloc(-120,-356,230,16,J8,a=0)+tr('M-246 -300V250',RD,5)
    y=-286
    for i in range(13): f+=trait(-220,y,-220+(470 if i not in (4,9,12) else (250,360,150)[(4,9,12).index(i)])*R.uniform(.9,1),y+R.uniform(-3,3),6,J8,R); y+=40
    f+=tr('M-190 290C-150 240 -140 330 -110 286C-90 256 -80 320 -50 292C-20 270 0 316 60 280',J8,6)+el(190,268,58,56,J8,op=.4)+S([(190+58*math.cos(a)*(1+.09*math.sin(5*a)),256+56*math.sin(a)*(1+.08*math.cos(4*a))) for a in [2*math.pi*i/22 for i in range(22)]],RD)+el(190,256,39,38,RS)+el(190,256,30,29,RD)+au(190,274,1.5,tulipe(0,0,1.2,RS))
    s+=g('translate(560 600) rotate(-9)',f)
    # la plume, posée après avoir signé ; l'encrier
    s+=g('translate(880 1010) rotate(24)',S([(6,20,1),(20,-60),(10,-190),(-40,-300,1),(-58,-190),(-34,-70)],J8,.5)+S([(0,8,1),(16,-70),(4,-196),(-44,-306,1),(-60,-196),(-36,-76)],J1)+tr('M0 26Q-6 -140 -42 -300',J5,5)+D([(-4,4),(5,2),(2,40)],J8))
    s+=el(916,330,84,80,J8)+el(908,320,74,70,J6)+el(908,318,46,43,J8)+tr('M846 296A74 70 0 0 1 900 252',J2,5)
    s+=D([(230+x*9.6,1930-v*138*8.4) for x,v in notre_ombre()],J8,.86)
    return s
LUM[30]=(O(600,560,400),O(600,580,560,640))
# ------------------------------------------------ 31 : la Sibérie ; 32 : le fleuve ; 33 : le bagne, ou le bicorne ?
def p31():
    """Huit ans de bagne : la nuit polaire, la neige, le camp ; lui devant, elle le suit."""
    R=random.Random(211); hz=560; X,Y=330,372; s=fond(J7)+el(X,Y,470,470,J5)+el(X,Y,330,330,J3)+el(X,Y,330,330,'url(#po)')+soleil(X,Y,188)
    s+=''.join(el(R.uniform(480,1070),R.uniform(20,330),r,r,J1) for r in [R.uniform(1.6,3.6) for _ in range(34)])
    # le camp : une palissade, deux miradors, des toits sous la neige
    for x,h in ((760,176),(1010,206)): s+=''.join(bloc(x+a,hz-h+40,9,h,J8,a=0) for a in (-30,22))+tr(f'M{x-28} {hz-h+60}L{x+28} {hz-20}M{x+28} {hz-h+60}L{x-28} {hz-20}',J8,6)+bloc(x-42,hz-h-16,84,58,J8,a=0)+bloc(x-13,hz-h,26,22,J0,a=0)+D([(x-58,hz-h-12),(x,hz-h-56),(x+58,hz-h-12)],J8)+D([(x-52,hz-h-18),(x,hz-h-58),(x+52,hz-h-18),(x+30,hz-h-24),(x,hz-h-46),(x-30,hz-h-24)],J0)
    for x,w in ((640,90),(880,120)): s+=D([(x-w/2,hz),(x-w/2,hz-34),(x,hz-70),(x+w/2,hz-34),(x+w/2,hz)],J8)+D([(x-w/2-6,hz-34),(x,hz-78),(x+w/2+6,hz-34),(x,hz-62)],J0)
    x=560
    while x<1100: h=R.uniform(48,60); s+=D([(x,hz+8),(x,hz-h),(x+6,hz-h-10),(x+12,hz-h),(x+12,hz+8)],J8); x+=13
    # la plaine
    s+=S([(-40,hz-4,1),(300,hz-10),(700,hz+4),(1120,hz-4,1),(1120,1420,1),(-40,1420,1)],J1)+D([(X-150,hz),(X+150,hz),(X+420,1400),(X-420,1400)],J0)+S([(-40,760,1),(200,730),(520,770),(300,800),(-40,820,1)],J2)+S([(1120,900,1),(820,890),(560,930),(860,960),(1120,980,1)],J2)+S([(-40,1130,1),(400,1080),(1120,1150,1),(1120,1420,1),(-40,1420,1)],J2)+tr('M-40 1128Q400 1078 1120 1148',J0,6)
    q=lambda u: ((1-u)**2*742+2*u*(1-u)*1010+u*u*462,(1-u)**2*(hz+12)+2*u*(1-u)*800+u*u*962)
    for i in range(62): u=(i/62)**.8; a,b=q(u); z=mix(.35,1.5,u); s+=el(a,b+(3 if i%2 else -3)*z,5*z,2.2*z,J5)
    s+=au(356,960,1.18,ombre(-90,26,vers=(.25,-1),long=1.4,cycle=.05,op=.8)+homme(-90,5,cycle=.05))+au(476,958,1.12,sonia_(-90).replace('#f6ead0','#b98d2c'))+D([(462,960),(490,960),(520,1080),(494,1084)],J8,.75)
    return s+''.join(el(R.uniform(0,1080),R.uniform(0,1300),r,r,J0) for r in [R.uniform(2,5) for _ in range(30)])
LUM[31]=(O(330,372,190)+Z((250,556),(410,556),(560,1010),(700,1400),(60,1400),(200,1010))+R4(747,383,28,24)+R4(997,353,28,24),O(330,372,330)+R4(-20,548,1140,860))
def p32():
    """Un matin, au bord du fleuve, il pleure enfin à ses pieds : eux deux, tout petits, devant le premier vrai soleil."""
    R=random.Random(221); X,Y,hz=620,470,640; s=fond(J3)+el(X,Y,640,640,J2)+el(X,Y,470,470,J1)+el(X,Y,470,470,'url(#po)')+el(X,Y,270,270,RD)+tr(f'M{X+12-270} {Y-7}a270 270 0 1 0 540 0a270 270 0 1 0 -540 0',J8,5)
    for x,y,w in ((220,200,380),(930,250,300),(160,420,300)): s+=S([(x-w/2,y,1),(x-w*.1,y-12),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+8),(x-w*.25,y+6)],J0)
    s+=S([(-40,hz-20,1),(220,hz-46),(480,hz-22),(760,hz-52),(1120,hz-30,1),(1120,hz+20,1),(-40,hz+20,1)],J8)+''.join(D([(x-8*k,hz-28),(x,hz-28-52*k),(x+8*k,hz-28)],J8) for x,k in ((60,1.),(92,1.3),(128,.9),(170,1.2),(950,1.1),(986,1.4),(1024,1.),(1058,1.2)))
    s+=''.join(S([(x-20,hz-28,1),(x-16,hz-52),(x,hz-60),(x+16,hz-52),(x+20,hz-28,1)],J8)+el(x,hz-34,4,6,J1) for x in (360,410,452))
    s+=D([(-20,hz+16),(1100,hz+16),(1100,1400),(-20,1400)],J3)+D([(-20,hz+16),(1100,hz+16),(1100,hz+60),(-20,hz+80)],J4)
    for i in range(120): y=hz+26+720*R.random()**1.1; u=(y-hz)/720; w=R.uniform(50,170)*(.6+.7*u); a=R.uniform(-60,1080); s+=trait(a,y,a+w,y+R.uniform(-3,3),3+2.6*u,J5 if R.random()<.6 else J1,R)
    for i in range(44): u=i/44; y=hz+24+640*u**1.2; a=X+R.gauss(0,50+60*u); w=R.uniform(50,120)*(1+.6*u); s+=S([(a-w,y),(a-w*.3,y-4-6*u),(a+w,y),(a+w*.3,y+4+6*u)],RD if i%3 else RG)
    s+=S([(-40,1000,1),(150,968),(330,972),(520,1024),(700,1130),(880,1290),(960,1420,1),(-40,1420,1)],J8)
    ry=lambda x: float(np.interp(x,[-40,150,330,520,700,880,960],[1000,968,972,1024,1130,1290,1420]))
    for _ in range(90): x=R.choice((R.uniform(-10,110),R.uniform(470,900))); h=R.uniform(30,110); d=R.uniform(-26,30); y=ry(x)+10; s+=p(f'M{x-3:.0f} {y:.0f}Q{x+d*.2:.0f} {y-h*.6:.0f} {x+d:.0f} {y-h:.0f}Q{x+d*.2+5:.0f} {y-h*.55:.0f} {x+4:.0f} {y:.0f}Z',J8)
    k=2.25; return s+au(166,974,k,sonia_(90))+g('translate(226 976) rotate(8) scale(-.42 .42) translate(-800 -1026)',prostre())
LUM[32]=(O(620,470,272)+Z((500,656),(740,656),(900,1400),(420,1400)),O(620,470,560)+R4(-20,650,1140,760))
def p33():
    """Son châtiment, c'est le bagne, ou de découvrir qu'il n'était pas Napoléon ? La lumière des barreaux tombe sur le bicorne."""
    R=random.Random(231); s=fond(J7)
    for j in range(15):
        for i in range(8): x=-70+i*168+(j%2)*84; s+=bloc(x+4,-20+j*74,160,66,(R.choice((J3,J3,J4)) if math.hypot(x+80-330,-20+j*74+33-640)<470 else R.choice((J6,J6,J5,J7))),a=0)
    a,b,yt,yb=560,820,120,440; s+=bloc(a-34,yt-34,b-a+68,yb-yt+68,J8,a=0)+clip(rect(a,yt,b,yb),bloc(a,yt,b-a,yb-yt,J1,a=0)+soleil(690,290,104))+''.join(bloc(x-9,yt,18,yb-yt,J8,a=0) for x in (612,664,716,768))+bloc(a,270,b-a,16,J8,a=0)+bloc(a-40,yb+34,b-a+80,16,J4,a=0)
    s+=bloc(-20,1010,1140,400,J5,a=0)+tr('M-20 1010H1100',J8,8)+''.join(tr(f'M{540+(x-540)*.8:.0f} 1010L{540+(x-540)*1.9:.0f} 1400',J8,4) for x in range(-300,1400,130))+tr('M-20 1090H1100M-20 1210H1100',J8,4)
    # le faisceau, puis les barreaux couchés au sol
    s+=D([(a,yt),(b,yb),(870,1290),(250,1290),(a,yb)],J1,.16)
    G=lambda u,v: (mix(mix(330,790,u),mix(230,880,u),v),mix(1060,1300,v)); s+=D([G(0,0),G(1,0),G(1,1),G(0,1)],J1)
    for u in (.2,.4,.6,.8): s+=D([G(u-.034,0),G(u+.034,0),G(u+.034,1),G(u-.034,1)],J8)
    s+=D([G(0,.46),G(1,.46),G(1,.58),G(0,.58)],J8)
    # le bicorne, par terre, vide
    B=lambda q: g(f'translate(585 1212) rotate(7) scale({q})',bicorne(k=1).replace('stroke-width=".7"','stroke-width="7"'))
    s+=S([(330,1226),(560,1196),(840,1230),(800,1262),(560,1270),(360,1256)],J8,.7)+g('translate(590 1296) rotate(6) scale(.78) translate(0 -20)',S([(-296,34,1),(-262,-4),(-206,-52),(-138,-116),(-66,-160),(0,-172),(66,-160),(138,-116),(206,-52),(262,-4),(296,34,1),(262,44),(196,26),(110,6),(0,0),(-110,6),(-196,26),(-262,44)],J8)+tr('M-262 8C-206 -36 -150 -92 -74 -122C-26 -138 26 -138 74 -122C150 -92 206 -36 262 8',J2,8)+el(76,-44,31,31,RD)+el(76,-44,20,20,J0)+el(76,-44,9,9,J8))
    return s+au(196,1010+44*7,7,homme(90,3,tete=30,torse=40))
LUM[33]=(R4(560,120,260,320)+Z((330,1060),(790,1060),(880,1300),(230,1300)),Z((540,90),(840,90),(840,450),(900,1010),(980,1400),(120,1400),(240,1010),(530,450))+O(330,640,400,480))
def mouvement29():
    """Le geste en huit instants : debout, un genou, l'autre, les manches au sol, le front."""
    from PIL import Image,ImageDraw,ImageFont
    U=((0,'debout'),(.34,'il plie'),(.58,'un genou'),(.9,'les deux'),(1.2,'il se penche'),(1.46,'vers le sol'),(1.7,'plus bas'),(FIN,'le front à terre'))
    o=Image.new('RGB',(4*520+24,1420),'#f4eedf'); d=ImageDraw.Draw(o); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',23)
    for i,(u,t) in enumerate(U):
        x,y=22+i%4*520,34+i//4*700; rend_nuit('_g',p29(u),*LUM[29]); o.paste(Image.open(f'{SORTIE}/_g.jpg').resize((500,630),Image.LANCZOS),(x,y+26)); d.text((x,y),f'{i+1} · {t}',fill='#231d20',font=F,anchor='lm')
    os.remove(f'{SORTIE}/_g.jpg'); o.save(f'{SORTIE}/agenouille-mouvement.jpg',quality=92)
def feuille(nom,L,C):
    """Quatre planches côte à côte, et ce qui les relie."""
    from PIL import Image,ImageDraw,ImageFont
    F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
    o=Image.new('RGB',(28+843*len(L),1183),'#f4eedf'); d=ImageDraw.Draw(o)
    for i,(n,t) in enumerate(L): x=24+i*843; o.paste(Image.open(f'{SORTIE}/melange-{n}.jpg').resize((819,1031),Image.LANCZOS),(x,70)); d.text((x,37),f'{n} · {t}',fill='#231d20',font=F(29),anchor='lm')
    for i,t in enumerate(C): d.text((24+(i+1)*843-12,1138),t,fill='#8f1526',font=F(25,0),anchor='mm')
    o.save(f'{SORTIE}/{nom}.jpg',quality=92)
if __name__=='__main__':
    for n in NUM: rend_nuit(f'melange-{n}',globals()['p'+n](),*LUM[int(n)],APRES.get(n))
    feuille('melange',((1,'Il tue une vieille femme.'),(2,'Pas pour l’argent : pour vérifier une idée.'),(3,'Personne n’aura besoin de l’arrêter.'),(4,'Saint-Pétersbourg, un été étouffant.')),('1 → 2 : on passe la porte, on monte au plafond','2 → 3 : la porte lumineuse devient celle de la prison','3 → 4 : on glisse le long du mur, vers le fleuve'))
    feuille('suite-5-7',((4,'Saint-Pétersbourg, un été étouffant.'),(5,'Il vit sous les toits.'),(6,'Il s’y est construit une théorie.'),(7,'Comme Napoléon, le droit de tuer.')),('4 → 5 : le soleil reste, les toits montent','5 → 6 : on entre par la lucarne, le soleil devient la lampe','6 → 7 : la lampe devient le soleil, la tour de livres devient la butte'))
    feuille('suite-8-11',((8,'Il choisit une vieille usurière.'),(9,'« Suis-je capable de cela ? »'),(10,'(silence)'),(11,'Une hache sous son manteau.')),('8 → 9 : on recule par sa fenêtre, jusqu’à la rue','9 → 10 : on s’approche de lui, jusqu’au manteau','10 → 11 : le fil d’ocre s’ouvre, la hache est dessous'))
    feuille('suite-12-16',((12,'Il monte chez elle.'),(13,'La sonnette tinte, toute faible.'),(14,'La porte s’entrouvre…'),(15,'…et c’est fait.'),(16,'(crac)')),('12 → 13 : on avance jusqu’à la porte','13 → 14 : la porte s’ouvre','14 → 15 : la porte cède, on est au comptoir','15 → 16 : la hache tombe, on baisse les yeux'))
    feuille('suite-17-20',((17,'Lizaveta rentre trop tôt.'),(18,'Il frappe encore.'),(19,'Puis il s’enfuit,'),(20,'cache le butin sous une pierre.')),('17 → 18 : la même porte, vidée, passe au rouge','18 → 19 : on sort par la porte, on court','19 → 20 : un mur noir passe, le porche s’ouvre'))
    feuille('suite-21-25',((21,'La fièvre le dévore.'),(22,'Le juge ne l’arrête pas.'),(23,'Il attend qu’il craque.'),(24,'À Sonia, il avoue.'),(25,'« Ou si j’avais le droit ? »')),('21 → 22 : ses yeux se ferment, le juge allume sa cigarette','22 → 23 : on s’approche, la fumée l’entoure','23 → 24 : un rond de fumée devient la lune','24 → 25 : la lune s’étire, c’est le miroir'))
    feuille('suite-26-29',((26,'Puis il s’effondre.'),(27,'« C’est moi que j’ai tué ».'),(28,'Demander pardon à tous.'),(29,'Il embrasse la terre.')),('26 → 27 : un éclat tombe, on le suit au sol','27 → 28 : la fente du plancher s’ouvre, c’est le chemin','28 → 29 : le soleil reste, la foule descend'))
    feuille('suite-30-33',((30,'Puis il se dénonce.'),(31,'Huit ans de bagne.'),(32,'Il pleure enfin à ses pieds.'),(33,'Le bagne ? Ou Napoléon ?')),('30 → 31 : on plonge dans la feuille, c’est la neige','31 → 32 : le soleil reste, la neige devient le fleuve','32 → 33 : le soleil passe derrière les barreaux'))
    if '19' in NUM: mouvement()
    if '29' in NUM: mouvement29()
