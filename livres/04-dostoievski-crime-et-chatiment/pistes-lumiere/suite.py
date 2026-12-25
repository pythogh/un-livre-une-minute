"""Crime et Châtiment, planches 5 à 20 dans le style de melange.py (images fixes). python3 suite.py [5 6 … 20]
Le rond de lumière du 4 (712, 404, rayon 214) ne bouge pas : soleil derrière la fenêtre au 5, halo de la lampe au 6, soleil de la bataille au 7."""
import sys; NUM=sys.argv[1:] or [str(n) for n in range(5,21)]
from melange import *
from raskolnikov import bicorne
SX,SY,SR=712,404,214
def R4(x,y,w,h): return Z((x,y),(x+w,y),(x+w,y+h),(x,y+h))
def fer(t,l=0): return g(t,S(OH,BL) if not l else S([(14.9,-10.4,1),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2,1),(13.5,6),(13.8,0),(13.2,-5)],BL))       # la hache, ou son seul tranchant, comme forme de lumière
OH=[(-5,-3.3,1),(2.4,-3.7),(7,-4.4),(14.9,-10.4,1),(17.3,0),(14.6,12.2,1),(6.6,4.2),(2.6,3.6),(2.5,22),(3.3,42.4),(-1.6,44.4),(-.7,22),(-1.6,3.7),(-5,3.3,1)]
LUM.update({5:(O(SX,SY,216)+R4(400,776,248,226),O(SX,SY,418)+Z((330,820),(520,600),(710,820),(690,1060),(350,1060))),
     6:(O(SX,SY,216)+Z((602,540),(822,540),(822,1019),(602,1019)),O(SX,SY,430)+Z((-20,978),(1100,978),(1100,1050),(-20,1050))+Z((500,560),(1000,560),(1100,980),(330,980))),
     7:(O(SX,SY,216),O(SX,SY,350)+Z((-20,500),(480,560),(1100,600),(1100,790),(-20,790))+Z((560,690),(870,690),(1010,1010),(400,1010))),
     8:(Z((678,220),(746,220),(842,372),(960,850),(1010,1400),(400,1400),(420,850),(582,372)),Z((678,220),(746,220),(842,372),(1080,850),(1100,1400),(100,1400),(200,850),(582,372))),
     9:(R4(730,234,100,124)+Z((736,880),(836,880),(920,1400),(680,1400)),O(730,390,290,270)+R4(-20,784,1140,640)),
     10:(R4(511,60,10,1360)+R4(1046,190,60,260),Z((528,-20),(1100,-20),(1100,900),(880,1400),(528,1400))),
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
    s+=''.join(tr(f'M{x} {y}q{11*k} {-9*k} {19*k} {2*k}q{10*k} {-11*k} {21*k} {-3*k}',J8,3.4) for x,y,k in ((560,196,1.),(470,268,.8),(608,300,.7),(900,120,.8)))
    return s+poussiere(40,(380,200,1000,800),J0,3)
# ------------------------------------------------ 6 : la nuit, il écrit ; la tour de livres porte la lampe
def p6():
    R=random.Random(21); s=fond(J8)
    for r_,t in ((900,J7),(640,J6),(400,J5)): s+=el(SX,SY,r_,r_,t)
    for i in range(20):
        for j in range(15):
            x=20+i*58+(j%2)*29; y=40+j*68; d=math.hypot(x-SX,y-SY)
            if 236<d<880: s+=tulipe(x,y,1.12,J7 if d<620 else J8)
    s+=el(SX,SY,640,640,'url(#ha)',op=.22)+el(SX,SY,SR,SR,J2)+el(SX,SY,SR,SR,'url(#pi)')+tr(f'M{SX+11-SR} {SY-7}a{SR} {SR} 0 1 0 {2*SR} 0a{SR} {SR} 0 1 0 {-2*SR} 0',J8,4.5)+el(SX,SY,132,132,J1)
    # la pente du toit : la même chambre
    for a,w in ((560,96),(140,70)): s+=D([(-20,a),(a*1.02,-20),(a*1.02+w*1.3,-20),(-20,a+w*1.27)],J7)+tr(f'M-20 {a+w*1.27:.0f}L{a*1.02+w*1.3:.0f} -20',J3,5)
    for _ in range(16): u=R.random(); x,y=pt((-20,610),(620,-20),u); s+=trait(x,y,x+34,y-33,3,J5,R)
    # épinglés au mur : des pages, et une gravure de l'Empereur
    s+=feuille_(420,372,84,106,-7,J2,6)+feuille_(1000,640,84,104,5,J2,6)
    s+=g('translate(1002 236) rotate(3)',bloc(-54,-66,116,146,J8,.5,a=0)+bloc(-60,-72,116,146,J1,a=0)+tr('M-50 -62H46V64H-50Z',J5,3)+au(-2,141,1.12,S([(-24,-86,1),(-20,-104),(-7,-110),(-6,-118),(6,-118),(7,-110),(20,-104),(24,-86,1)],J8)+el(0,-124,8,10,J8)+bicorne(lum=J3)))
    # la table et ce qu'elle porte
    T=1010; t=D([(-20,T-30),(1100,T-30),(1100,T+34),(-20,T+34)],J3)+D([(400,T-30),(1040,T-30),(1100,T+34),(330,T+34)],J2)
    for _ in range(26): x=R.uniform(0,1050); y=R.uniform(T-24,T+28); t+=trait(x,y,x+R.uniform(40,120),y,3,J5,R)
    t+=bloc(-20,T+34,1140,40,J5,a=0)+tr(f'M-20 {T+34}H1100',J1,5)+bloc(-20,T+74,1140,400,J8,a=0)+bloc(-20,T+74,1140,16,J7,a=0)+''.join(bloc(x,T+104,w,150,J7,a=0)+tr(f'M{x} {T+104}H{x+w}',J5,4)+bloc(x+16,T+122,w-32,114,J6,a=0)+tr(f'M{x+16} {T+236}V{T+122}H{x+w-16}',J8,4)+el(x+w/2,T+178,13,13,J3)+el(x+w/2-3,T+175,5,5,J0) for x,w in ((640,200),(858,200)))+''.join(trait(x,T+R.uniform(42,66),x+R.uniform(50,120),T+R.uniform(42,66),2.6,J7,R) for x in range(0,1050,70))
    t+=D([(612,T+4),(824,T+4),(900,T+30),(560,T+30)],J6,.7)
    t+=pile(SX,T+8,T+8-530,196,random.Random(38),(32,50),7)+pile(950,T+12,232,190,random.Random(14),(26,42),7)
    t+=lampe(SX,530,1.26)
    t+=D([(392,T-12),(560,T-14),(590,T+14),(384,T+16)],J8,.4)+D([(388,T-17),(556,T-19),(584,T+9),(378,T+11)],J0)+''.join(tr(f'M{400+q*2} {T-11+q*6}H{544+q*6}',J5,2.4) for q in range(3))
    x,y=612,T-16; t+=S([(x-2,y+6,1),(x+14,y-46),(x+4,y-112),(x-22,y-166,1),(x-32,y-108),(x-18,y-46)],J0)+tr(f'M{x-1} {y+6}Q{x+4} {y-80} {x-22} {y-164}',J5,3)
    t+=bloc(598,T-14,28,24,J8,a=0)+bloc(604,T-22,16,9,J8,a=0)+tr(f'M600 {T-13}H624',J2,3)                                                          # l'encrier
    t+=g(f'translate(210 {T+60}) rotate(-8)',D([(-60,-30),(58,-30),(50,96),(-66,96)],J1)+''.join(tr(f'M-46 {-12+q*18}H{40 if q%3 else 8}',J5,3) for q in range(6)))
    # lui : penché sur sa page, coupé par la table
    k=6.2; X=318; Y=T+76*k; s+=au(X,Y,k,homme(90,4,lum=J0,vers=(1.2,-.75),tete=17,torse=42))+t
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
    R=random.Random(33); hz=660; s=fond(J2)+el(SX,SY,SR*2.5,SR*2.5,J1)+el(SX,SY,SR*2.5,SR*2.5,'url(#po)')+el(SX,SY,SR*1.55,SR*1.55,J0)+el(SX,SY,SR*1.55,SR*1.55,'url(#po)')+el(SX,SY,SR,SR,RD)+tr(f'M{SX+11-SR} {SY-7}a{SR} {SR} 0 1 0 {2*SR} 0a{SR} {SR} 0 1 0 {-2*SR} 0',J8,4.5)
    for x,y,w in ((980,130,330),(1010,560,220)): s+=S([(x-w/2,y,1),(x-w*.1,y-12),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+8),(x-w*.25,y+6)],J0)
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
def usuriere_buste(lum=J1):
    """De profil, voûtée : le chignon et le châle rouge du 1. Même repère que homme()."""
    H=[(4,-111,1),(7,-113.4),(9.4,-115.2),(9.7,-117.4),(8.6,-119),(9.1,-120.4),(8.7,-121.4),(9.3,-122.6),(9.3,-123.6),(12.0,-124.4),(12.2,-125.8),(10.6,-128.2),(9.4,-130),(9.4,-132),(7.8,-135.4),(3,-138),(-3,-138),(-8,-135),(-10,-130),(-9.4,-124),(-7.4,-118),(-7,-108,1)]
    C=[(-6,-113),(-14,-111),(-21,-103),(-25,-90),(-27,-70),(-28,-40,1),(22,-40,1),(20,-66),(15,-86),(9,-102),(5,-110)]
    t=lambda c1: S(H,c1)+el(-12.6,-132.6,5.8,5.6,c1)
    s=g('translate(1.2 -.7)',t(lum)+S(C,lum))+t(J8)+tr('M-9.4 -135.6Q-7.4 -132 -8.6 -128.6',J4,.8)+tr('M-5 -135.4Q1 -132 2 -127M1 -136Q5 -134 6.6 -130.6',J5,.7)
    s+=S(C,RD)+S([(-6,-113),(-14,-111),(-21,-103),(-25,-90),(-27,-70),(-28,-40,1),(-15,-40,1),(-14,-70),(-10,-94)],RS)+S([(9,-102),(5,-110),(-6,-113),(-3,-107),(4,-103)],RS)
    return s+''.join(el(x,y,1.3,1.3,J2) for x,y in ((-8,-88),(0,-94),(6,-84),(-4,-76),(4,-70),(12,-72),(-9,-64),(0,-58),(10,-58)))+tr('M-4 -104Q8 -84 12 -56',RS,1.1)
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
    s+=au(424,1126,4.9,usuriere_buste(J0))
    # le comptoir, et les piles de pièces en rangs
    s+=D([(-20,T),(1100,T),(1100,1400),(-20,1400)],J5)+D([(SX-520,T),(SX+330,T),(1100,1160),(1100,1400),(-20,1400),(-20,1010)],J4)+tr(f'M-20 {T}H1100',J1,5)
    for q in range(6): y=T+26+q*q*15+q*28; s+=trait(-20,y,1100,y,3,J7,R)
    s+=rouleau(604,908,30,36,random.Random(1))+rouleau(694,900,17,34,random.Random(2))
    for j,(y,r) in enumerate(((908,25),(956,32),(1016,41),(1092,53),(1192,69),(1318,90))):
        x=-10+(j%2)*r*1.25-R.uniform(0,10)
        while x<1110:
            if not (j==0 and 330<x<760): s+=rouleau(x,y,R.choice((4,5,6,6,7,8)) if j<5 else R.choice((4,5,5)),r,R)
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
            if on: s+=bloc(x-33*k,y+7*k,66*k,116*k,J1,a=0)+D([(x-33*k,y+7*k),(x-10*k,y+7*k),(x-26*k,y+123*k),(x-33*k,y+123*k)],RD)+D([(x+33*k,y+7*k),(x+10*k,y+7*k),(x+26*k,y+123*k),(x+33*k,y+123*k)],RD)+clip(rect(x-33*k,y+7*k,x+33*k,y+123*k),au(x-2*k,y+190*k,.98*k,usuriere_buste(None or J1)))+tr(f'M{x-33*k:.0f} {y+42*k:.0f}H{x+33*k:.0f}',J8,4*k)
            else: s+=bloc(x-32*k,y+8*k,29*k,114*k,l,a=0)+bloc(x+3*k,y+8*k,29*k,114*k,l,a=0)+tr(f'M{x-32*k:.0f} {y+42*k:.0f}H{x+32*k:.0f}',J8,4*k)
            s+=bloc(x-48*k,y+130*k,96*k,10*k,J3 if on else J5,a=0)
    return s
def p9():
    """« Est-ce que je suis capable de cela ? » : il se penche sur le canal, son reflet le regarde."""
    R=random.Random(19); P=640; W_=712; X,k=452,5.2; s=fond(J8)+facade(-45,1125,-34,P+20,1.,R,(5,1))
    lx,ly=780,296                                                 # sa fenêtre à elle, la seule allumée ; la brume du canal prend la lumière
    s=fond(J8)+facade(-45,1125,-34,P+20,1.,R)+el(640,470,560,470,J5,op=.42)+el(660,440,400,370,J4,op=.42)+el(690,400,270,250,J3,op=.42)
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
    R=random.Random(23); s=rue_(R)+fin(au(X10,Y10,K10,homme(180,3,lum=J1,vers=(.62,-.35))),.5)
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
    s+=g('translate(752 1296) scale(-7.4 7.4)',S([(-28,-46,1),(22,-46,1),(30,30,1),(-36,30,1)],J8)+usuriere_buste(J0)+''.join(tr(f'M{x} -40v5',RD,1.3) for x in range(-27,24,4)))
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
def p15():
    """Et c'est fait. On est dans ses yeux : elle a le dos tourné, comme dans le livre ; la hache est levée devant nous."""
    R=random.Random(12); T=1000; X=296; s=fond(J8)+el(X-40,560,900,760,J7)+el(X,600,540,520,J6)+g(f'translate({X-SX} 0)',boutique(R,T))
    s+=bloc(640,-20,470,1040,J8,a=0)+bloc(640,-20,14,1040,J5,a=0)+bloc(678,-20,440,1020,J7,a=0)+''.join(tulipe(712+i*58+(j%2)*29,30+j*70,1.1,J8) for i in range(8) for j in range(14))
    # le plancher, qui file vers elle
    s+=bloc(-20,T,1140,420,J5,a=0)
    for i in range(-9,12): a,b=X+i*74-37,X+i*150-75; s+=D([(a,T),(a+74,T),(b+150,1400),(b,1400)],J3 if -2<=i<=1 else J4 if -4<=i<=3 else J6)+tr(f'M{a} {T}L{b} 1400',J8,4)+''.join(trait(mix(a,b,u)+R.uniform(14,60),T+400*u,mix(a,b,u+.12)+R.uniform(14,60),T+400*(u+.12),3,J5 if -4<=i<=3 else J7,R) for u in (R.uniform(.02,.8),R.uniform(.02,.8)))
    s+=tr(f'M-20 {T}H1100',J2,5)
    # elle, de dos, sous la lampe ; son ombre vient vers nous
    s+=D([(X-56,1130),(X+56,1130),(X+190,1400),(X-120,1400)],J8,.6)+au(X,1140,5.0,g('translate(1.2 -.8)',usuriere(J0))+usuriere())
    # la hache levée ; le manche sort par le bas, là où sont nos mains
    H=lambda s_: g('translate(842 330) rotate(-7) scale(-24.5 24.5)',s_)
    s+=g('translate(26 30)',H(S(OH,J8,.4)))+H(hache(.24))
    for r,w,l,o in ((1180,7,24,.95),(1060,11,32,.8)):          # l'air fendu, derrière le fer
        q=[(r+sg*w*math.sin(math.pi*u**.7),math.radians(-88+l*u+5)) for sg in (1,-1) for u in ([z/14 for z in range(15)] if sg>0 else [z/14 for z in range(14,-1,-1)])]; s+=D([(1010+a*math.cos(b),1430+a*math.sin(b)) for a,b in q],J0,o)
    return s+poussiere(40,(180,400,700,980),J0,3)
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
def lizaveta(lum=J0):
    """De face, grande, un fichu noué, un panier : on ne voit que sa forme."""
    J=[(-13,-84),(-20,-46),(-25,0,1),(25,0,1),(20,-46),(13,-84)]; C=[(-6,-112),(-16,-106),(-21,-90),(-21,-64,1),(0,-52),(21,-64,1),(21,-90),(16,-106),(6,-112)]
    V=[(-3,-110,1),(-6,-113.4),(-7.4,-115.6),(-7.4,-118),(-6.9,-119.8),(-7.7,-121.2),(-7.3,-122.8),(-9.4,-123.8),(-9.4,-125.2),(-7.8,-128),(-7.6,-131),(-4,-136),(4,-134),(6,-110,1)]
    F=[(-7.2,-131.4,1),(-5.6,-137),(0,-140.4),(6.4,-138.6),(10.2,-132.6),(10.6,-125),(9,-117.6),(13.6,-110.6,1),(7,-111.6),(1.4,-113.4),(-3.2,-114.4,1),(-.6,-119),(-1.6,-126)]
    a=lambda c1: S(J,c1)+S(C,c1)+S(V,c1)+S(F,c1)
    s=g('translate(1.2 -.7)',a(lum))+g('translate(-1.1 -.5)',a(J2))+S(J,J8)+D([(-9,-60),(9,-60),(14,-3),(-14,-3)],J6)+S(C,J5)+S([(0,-110),(6,-112),(16,-106),(21,-90),(21,-64,1),(0,-52,1)],J6)+S(V,J8)+S(F,J3)+S([(2,-140),(6.4,-138.6),(10.2,-132.6),(10.6,-125),(9,-117.6),(13.6,-110.6,1),(7,-111.6),(5,-120),(6,-131)],J4)+tr('M-1.6 -126Q-.6 -119 -3.2 -114.4',J8,.8)
    return s+''.join(tr(f'M{x} {-63+(1-abs(x)/21)*10:.1f}v5',J4,1.1) for x in range(-20,21,4))
def panier(k=1,plein=1):
    s=tr('M-15 -9C-15 -30 15 -30 15 -9',J8,4)+tr('M-15 -9C-15 -30 15 -30 15 -9',J3,2.2)+(''.join(el(x,y,4.6,4.4,t) for x,y,t in ((-8,-10,RD),(0,-12.4,RS),(8,-10,RD))) if plein else '')
    return au(0,0,k,s+S([(-17,-9,1),(17,-9,1),(13.6,8,1),(-13.6,8,1)],J8)+S([(-16,-8,1),(16,-8,1),(12.8,7,1),(-12.8,7,1)],J4)+''.join(tr(f'M{-15.4+q*.9} {-4.4+q*3.7}H{15.4-q*.9}',J8,.8) for q in range(3))+''.join(tr(f'M{x} -8L{x*.8:.1f} 7',J8,.7) for x in (-10,-5,0,5,10))+tr('M-16.6 -8.6H16.6',J2,2.2))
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
    s+=D([(496,882),(584,882),(640,1400),(440,1400)],J8,.78)+au(540,884,k,lizaveta(J1)+g('translate(17 -44)',panier(.72)))
    # la hache, encore dans nos mains : le tranchant prend un peu de lumière
    s+=g('translate(836 1120) rotate(28) scale(-21 21)',hache(.24))
    return s+poussiere(50,(360,300,760,1200),J0,3)
LUM[17]=(R4(DX0,DY0,DX1-DX0,DY1-DY0)+Z((DX0,DY1),(DX1,DY1),(760,1010),(320,1010))+fer('translate(836 1120) rotate(28) scale(-21 21)',1),Z((DX0-30,DY0-30),(DX1+30,DY0-30),(DX1+176,DY0-70),(DX1+176,DY1+100),(DX1+30,DY1),(900,1400),(180,1400),(DX0-30,DY1))+fer('translate(836 1120) rotate(28) scale(-21 21)'))
def p18():
    """Il frappe encore : la porte est vide et rouge, le panier roule vers nous."""
    R=random.Random(91); s=entree(R,RD,RS,RS)
    s+=D([(500,1236),(330,1180),(250,1236),(420,1290)],J8,.7)+g('translate(372 1180) rotate(-72)',panier(6.4,0))
    for x,y,r,t in ((560,1130,33,RD),(650,1226,41,RD),(520,1290,37,RS),(470,1016,23,RD),(700,1060,25,RS),(800,1150,30,RD)): s+=el(x-10,y+r*.9,r*1.1,r*.28,J8,op=.6)+el(x,y,r,r*.94,J8)+el(x,y-1,r*.93,r*.87,t)+S([(x-r*.1,y-r*.8),(x+r*.5,y-r*.62),(x+r*.78,y-r*.1),(x+r*.4,y-r*.3)],J1,.9)+tr(f'M{x} {y-r*.7}q{r*.1} {-r*.4} {r*.36} {-r*.5}',J8,4)
    # le fer retombe
    H=lambda s_: g('translate(730 474) rotate(-38) scale(-25 25)',s_); s+=g('translate(22 34)',H(S(OH,J8,.5)))+H(hache(.24))
    return s+poussiere(40,(360,300,760,1200),J0,3)
LUM[18]=(R4(DX0,DY0,DX1-DX0,DY1-DY0)+Z((DX0,DY1),(DX1,DY1),(760,1010),(320,1010))+fer('translate(730 474) rotate(-38) scale(-25 25)',1),Z((DX0-30,DY0-30),(DX1+30,DY0-30),(DX1+176,DY0-70),(DX1+176,DY1+100),(DX1+30,DY1),(900,1400),(180,1400),(DX0-30,DY1))+fer('translate(730 474) rotate(-38) scale(-25 25)'))
def p19():
    """Il s'enfuit : la rue file, tout penche, notre ombre court devant."""
    R=random.Random(97); V=(560,560); s=fond(J7)+el(*V,430,430,J6)+el(*V,300,300,J5)+el(*V,180,180,J3)+el(*V,180,180,'url(#pi)')+soleil(*V,112)
    P=lambda x,h,k: (V[0]+x*k,V[1]+(46-h)*k)
    for sg in (-1,1):                                         # les façades, une par une, jusqu'au bout de la rue
        ks=[9.5,5.4,3.5,2.45,1.8,1.38,1.08]
        for i in range(len(ks)-1,0,-1):
            a,b=ks[i],ks[i-1]; w=92+((i*37+(sg>0)*19)%23); H=330+((i*53+(sg>0)*31)%90); t=[J8,J7,J6,J7,J6,J5][min(5,i-1)]
            s+=D([P(sg*w,0,a),P(sg*w,H,a),P(sg*w,H,b),P(sg*w,0,b)],t)+tr('M%.0f %.0fL%.0f %.0f'%(*P(sg*w,H,a),*P(sg*w,H,b)),J4,3)+tr('M%.0f %.0fL%.0f %.0f'%(*P(sg*w,0,a),*P(sg*w,H,a)),J8,4)
            n=3
            for c_ in range(n):
                k0,k1=(a*(b/a)**((c_+.24)/n),a*(b/a)**((c_+.76)/n))
                for e in range(4): h=52+e*70; on=(i,c_,e,sg) in ((3,1,1,-1),(2,0,2,1),(4,2,0,1)); q=[P(sg*w,h,k0),P(sg*w,h+40,k0),P(sg*w,h+40,k1),P(sg*w,h,k1)]; s+=D(q,J1 if on else J8)+tr('M%.0f %.0fL%.0f %.0f'%(*q[0],*q[3]),J2 if on else J5,3)
    # les pavés mouillés : le reflet du disque file vers nous
    s+=D([P(-92,0,1.08),P(92,0,1.08),P(92,0,9.5),P(-92,0,9.5)],J6); k=1.08; j=0
    while k<17:
        k1=k*1.075; n=13
        for i in range(-n,n):
            x0=(i+(j%2)*.5)*7.4; e=abs(x0+3.7)/(5+4.2*k**.62); t=R.choice([J0,J1]) if e<.55 else R.choice([J1,J2]) if e<1 else R.choice([J3,J4]) if e<1.7 else R.choice([J5,J6,J6]); q=[P(x0+.5,0,k*1.006),P(x0+6.9,0,k*1.006),P(x0+6.9,0,k1*.994),P(x0+.5,0,k1*.994)]
            if abs(x0)<92: s+=D(q,t)
        k=k1; j+=1
    # un réverbère de chaque côté, éteint
    for x,k in ((-66,2.7),(70,3.9)): a,b=P(x,0,k),P(x,96,k); s+=tr('M%.0f %.0fL%.0f %.0f'%(*a,*b),J8,3.2*k)+D([(b[0]-6*k,b[1]),(b[0]+6*k,b[1]),(b[0]+9*k,b[1]-20*k),(b[0]-9*k,b[1]-20*k)],J8)+D([(b[0]-4*k,b[1]-2*k),(b[0]+4*k,b[1]-2*k),(b[0]+6.4*k,b[1]-17*k),(b[0]-6.4*k,b[1]-17*k)],J4)+D([(b[0]-11*k,b[1]-20*k),(b[0],b[1]-29*k),(b[0]+11*k,b[1]-20*k)],J8)
    s+=D([(600+a*(3.4+5.6*(1-v)),1500-v*650) for a,v in notre_ombre()],J8,.93)
    return g('translate(540 680) rotate(-8) scale(1.2) translate(-540 -680)',s)+poussiere(40,(300,300,800,900),J0,3)
LUM[19]=(O(566,533,140)+Z((500,640),(640,640),(800,1100),(560,1400),(380,1400)),O(566,533,230)+Z((380,620),(780,600),(1100,1230),(1100,1400),(160,1400)))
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
LUM.update({12:(Z((430,180),(476,180),(470,430),(590,900),(600,1400),(280,1400),(350,900),(440,430)),Z((420,170),(590,170),(590,430),(800,760),(1000,1400),(60,1400),(220,760),(400,430))),
     13:(O(336,330,196)+R4(640,-20,20,1420),O(336,340,350)+Z((600,-20),(830,-20),(760,1400),(600,1400))),
     14:(R4(566,-20,284,1420),Z((420,-20),(560,-20),(560,1400),(330,1400))+R4(566,-20,350,1420)),
     15:(Z((262,200),(330,200),(424,350),(560,1000),(680,1400),(-60,1400),(20,1000),(168,350))+fer('translate(842 330) rotate(-7) scale(-24.5 24.5)',1),Z((262,200),(330,200),(424,350),(700,1000),(820,1400),(-20,1400),(-20,940),(168,350))+fer('translate(842 330) rotate(-7) scale(-24.5 24.5)')),
     16:(Z((120,-20),(560,-20),(760,560),(700,860),(470,1400),(300,1400),(330,800)),Z((-20,-20),(740,-20),(900,520),(1000,1400),(160,1400),(120,700)))})
def feuille(nom,L,C):
    """Quatre planches côte à côte, et ce qui les relie."""
    from PIL import Image,ImageDraw,ImageFont
    F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
    o=Image.new('RGB',(28+843*len(L),1183),'#f4eedf'); d=ImageDraw.Draw(o)
    for i,(n,t) in enumerate(L): x=24+i*843; o.paste(Image.open(f'{SORTIE}/melange-{n}.jpg').resize((819,1031),Image.LANCZOS),(x,70)); d.text((x,37),f'{n} · {t}',fill='#231d20',font=F(29),anchor='lm')
    for i,t in enumerate(C): d.text((24+(i+1)*843-12,1138),t,fill='#8f1526',font=F(25,0),anchor='mm')
    o.save(f'{SORTIE}/{nom}.jpg',quality=92)
if __name__=='__main__':
    for n in NUM: rend_nuit(f'melange-{n}',globals()['p'+n](),*LUM[int(n)])
    feuille('melange',((1,'Il tue une vieille femme.'),(2,'Pas pour l’argent : pour vérifier une idée.'),(3,'Personne n’aura besoin de l’arrêter.'),(4,'Saint-Pétersbourg, un été étouffant.')),('1 → 2 : on passe la porte, on monte au plafond','2 → 3 : la porte lumineuse devient celle de la prison','3 → 4 : on glisse le long du mur, vers le fleuve'))
    feuille('suite-5-7',((4,'Saint-Pétersbourg, un été étouffant.'),(5,'Il vit sous les toits.'),(6,'Il s’y est construit une théorie.'),(7,'Comme Napoléon, le droit de tuer.')),('4 → 5 : le soleil reste, les toits montent','5 → 6 : on entre par la lucarne, le soleil devient la lampe','6 → 7 : la lampe devient le soleil, la tour de livres devient la butte'))
    feuille('suite-8-11',((8,'Il choisit une vieille usurière.'),(9,'« Suis-je capable de cela ? »'),(10,'(silence)'),(11,'Une hache sous son manteau.')),('8 → 9 : on recule par sa fenêtre, jusqu’à la rue','9 → 10 : on s’approche de lui, jusqu’au manteau','10 → 11 : le fil d’ocre s’ouvre, la hache est dessous'))
    feuille('suite-12-16',((12,'Il monte chez elle.'),(13,'La sonnette tinte, toute faible.'),(14,'La porte s’entrouvre…'),(15,'…et c’est fait.'),(16,'(crac)')),('12 → 13 : on avance jusqu’à la porte','13 → 14 : la porte s’ouvre','14 → 15 : on entre, elle se retourne','15 → 16 : la hache tombe, on baisse les yeux'))
    feuille('suite-17-20',((17,'Lizaveta rentre trop tôt.'),(18,'Il frappe encore.'),(19,'Puis il s’enfuit,'),(20,'cache le butin sous une pierre.')),('17 → 18 : la même porte, vidée, passe au rouge','18 → 19 : on sort par la porte, la rue file','19 → 20 : le bout de la rue devient le porche'))
