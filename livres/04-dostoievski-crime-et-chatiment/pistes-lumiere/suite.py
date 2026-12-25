"""Crime et Châtiment, planches 5 à 16 dans le style de melange.py (images fixes). python3 suite.py [5 6 … 16]
Le rond de lumière du 4 (712, 404, rayon 214) ne bouge pas : soleil derrière la fenêtre au 5, halo de la lampe au 6, soleil de la bataille au 7."""
import sys; NUM=sys.argv[1:] or [str(n) for n in range(5,17)]
from melange import *
from raskolnikov import bicorne
SX,SY,SR=712,404,214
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
def p8():
    from planches import objet
    R=random.Random(12); T=850; s=fond(J8)+el(SX-60,560,760,700,J7)+el(SX-60,600,560,500,J6)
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
# ------------------------------------------------ 12 : l'escalier de côté, tout en haut sa porte
def volee(a,b,n,t=J8):
    """Une volée de marches de a (bas) à b (haut), vue de côté ; le tapis rouge, la rampe."""
    (x0,y0),(x1,y1)=a,b; dx,dy=(x1-x0)/n,(y1-y0)/n; P=[(x0,y0)]
    for i in range(n): P+=[(x0+i*dx,y0+(i+1)*dy),(x0+(i+1)*dx,y0+(i+1)*dy)]
    s=D(P+[(x1,y1+58),(x0,y0+58)],t)+tr(f'M{x0} {y0+58}L{x1} {y1+58}',J5,4)+tr('M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in P),RD,13)+''.join(tr(f'M{x0+i*dx:.0f} {y0+(i+1)*dy-7:.0f}H{x0+(i+1)*dx:.0f}',J2,3.4) for i in range(n))
    r=''.join(tr(f'M{x0+(i+.5)*dx:.0f} {y0+(i+1)*dy-6:.0f}V{y0+(i+1)*dy-92-dy*.5:.0f}',J8,6) for i in range(n))+tr(f'M{x0} {y0-94+dy*.5:.0f}L{x1} {y1-94+dy*.5:.0f}',J8,15)+tr(f'M{x0} {y0-100+dy*.5:.0f}L{x1} {y1-100+dy*.5:.0f}',J3,4)
    return s,r
def p12():
    """Il monte chez elle : on suit les volées des yeux, jusqu'au fil de lumière."""
    R=random.Random(41); s=fond(J8)+bloc(40,-20,1000,1440,J7,a=0)
    s+=D([(742,150),(742,520),(40,1010),(40,320)],J6)+D([(742,170),(742,520),(300,830),(210,480)],J5)
    s+=''.join(tulipe(70+i*66+(j%2)*33,30+j*76,1.15,J8 if (70+i*66)>740 or j*76>1000-(70+i*66)*.7 else J7) for i in range(15) for j in range(18))
    pal=lambda x0,x1,y: bloc(x0,y,x1-x0,58,J8,a=0)+bloc(x0,y-7,x1-x0,13,RD,a=0)+tr(f'M{x0} {y-7}H{x1}',J2,3.4)+tr(f'M{x0} {y+58}H{x1}',J5,4)
    # la porte de l'usurière, entre deux filets de lumière
    s+=bloc(706,176,196,344,J8,a=0)+tr('M706 176H902',J5,5)+bloc(742,196,148,318,RS,a=0)+bloc(764,226,50,112,RD,a=0)+bloc(828,226,46,112,RD,a=0)+bloc(764,366,50,118,RD,a=0)+bloc(828,366,46,118,RD,a=0)+el(872,352,7,7,J1)+D([(728,196),(742,196),(742,514),(728,514)],J0)+D([(728,506),(890,506),(890,514),(728,514)],J1)
    s+=el(660,330,16,20,J3)+tr('M660 350V420',J3,4)+el(660,428,8,11,RD)                       # sa sonnette, à côté
    v3,r3=volee((150,800),(640,520),11); s+=pal(640,1060,520)+pal(20,150,800)+v3
    s+=au(414,641,1.72,homme(90,4,cycle=.05,m=.75,lum=J0,vers=(1.9,-1)))+r3+tr('M640 426V520',J8,13)+el(640,418,12,12,J8)+tr('M632 412A12 12 0 0 1 648 412',J2,4)
    v2,r2=volee((930,1090),(150,800),15); s+=pal(930,1060,1090)+v2+r2+tr('M150 694V800',J8,13)+el(150,688,12,12,J8)
    v1,r1=volee((110,1392),(930,1090),16); s+=v1+r1+tr('M930 984V1090',J8,13)+el(930,978,12,12,J8)
    # deux portes éteintes, plus bas
    for x,y in ((962,1090),): s+=bloc(x,y-262,86,255,J8,a=0)+bloc(x+12,y-248,62,240,J6,a=0)+el(x+22,y-120,5,5,J4)
    s+=bloc(-20,-20,60,1440,J8,a=0)+bloc(1040,-20,60,1440,J8,a=0)+tr('M40 -20V1400M1040 -20V1400',J5,4)+D([(728,210),(728,510),(300,770),(330,520)],J1,.12)
    return s+poussiere(60,(240,240,760,760),J0,3)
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
    s+=au(404,1672,6.4,homme(28,4,lum=J0,vers=(1.0,-.55)))
    return s+poussiere(40,(380,120,640,700),J0,4)
# ------------------------------------------------ 14 : la porte s'entrouvre
def p14():
    R=random.Random(63); xb,xm=566,842; s=fond(J2)+el(720,470,320,320,J1)
    s+=''.join(tulipe(560+i*52+(j%2)*26,40+j*62,1.05,J3) for i in range(7) for j in range(22))+D([(560,-20),(860,-20),(860,140),(560,330)],J3,.8)+bloc(540,1180,320,240,J5,a=0)+tr('M540 1180H860',J1,5)
    # elle : méfiante, coupée par la porte ; elle regarde vers lui
    s+=g('translate(752 1096) scale(-5.4 5.4)',S([(-26,-46,1),(20,-46,1),(26,0),(30,60,1),(-36,60,1),(-31,0)],J8)+usuriere_buste(J0)+''.join(tr(f'M{x} -40v5',RD,1.3) for x in range(-26,22,4)))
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
    s+=D([(xb+16,1304),(xm,1290),(xm+60,1400),(xb-60,1400)],J1,.0)
    return s+poussiere(40,(560,120,860,1100),J0,4)
# ------------------------------------------------ 15 : le coup ; la hache seule, les pièces qui volent
def piece(x,y,r,a,e): return au(x,y,1,el(0,r*.12,r,r*e+r*.10,J8)+el(0,r*.08,r,r*e,J4)+el(0,0,r,r*e,J2)+el(0,0,r*.74,r*e*.74,'none',J5,max(2,r*.06))+el(0,0,r*.3,r*e*.3,J3),a)
HX,HY,HA,HK=404,664,62,21.5                                      # le fer au 15 et au 16 : même place, même angle, même taille
def coup(s): return g(f'translate({HX} {HY}) rotate({HA}) scale({HK} {-HK})',s)
def vers(a,b): c_,s_=math.cos(math.radians(HA)),math.sin(math.radians(HA)); return (HX+HK*(a*c_+b*s_),HY+HK*(a*s_-b*c_))     # a : vers le tranchant, b : vers le manche
OH=[(-5,-3.3,1),(2.4,-3.7),(7,-4.4),(14.9,-10.4,1),(17.3,0),(14.6,12.2,1),(6.6,4.2),(2.6,3.6),(2.5,22),(3.3,42.4),(-1.6,44.4),(-.7,22),(-1.6,3.7),(-5,3.3,1)]
def p15():
    """Et c'est fait. Ni bras, ni corps, ni sang : le fer tombe dans la lumière de la lampe, ses piles s'envolent."""
    R=random.Random(77); tu=lambda t: ''.join(tulipe(20+i*62+(j%2)*31,20+j*74,1.2,t) for i in range(-1,18) for j in range(14)); cone=[(SX-150,-20),(SX+90,-20),(1120,1010),(-120,1010)]
    s=fond(RD)+tu(RS)+D(cone,J3)+D([(SX-90,-20),(SX+40,-20),(860,1010),(40,1010)],J1)+clip(poly(cone),tu(J2))
    # le comptoir, et ce qui tient encore debout
    s+=D([(-20,1010),(1100,1010),(1100,1400),(-20,1400)],J5)+D([(-20,1010),(1100,1010),(1100,1210),(-20,1210)],J4)+tr('M-20 1010H1100',J0,6)+''.join(trait(-20,y,1100,y,3,J7,R) for y in (1050,1112,1204,1310))
    for x,y,r,n in ((60,1062,34,6),(168,1090,38,4),(930,1066,36,7),(1040,1100,40,5),(96,1220,58,5),(262,1250,60,3),(840,1232,60,4),(1000,1262,64,6)): s+=rouleau(x,y,n,r,R)
    # la trace du coup : trois filets, sur le cercle que le fer vient de décrire
    pv=vers(0,46); a0=math.atan2(HY-pv[1],HX-pv[0])
    for r,w,l,t in ((57,7,30,J0),(50.5,11,42,J0),(38,6,24,J0)):
        q=[(r*HK+sg*w*math.sin(math.pi*u**.6),a0+.11+math.radians(l)*u) for sg in (1,-1) for u in ([z/14 for z in range(15)] if sg>0 else [z/14 for z in range(14,-1,-1)])]; s+=D([(pv[0]+a*math.cos(b),pv[1]+a*math.sin(b)) for a,b in q],t)
    s+=g('translate(20 24)',coup(S(OH,J8,.35)))+coup(hache(.26))
    # les pièces
    for x,y,r,a,e in ((214,1010,44,-30,.5),(190,860,38,40,.8),(300,1130,50,14,.36),(110,700,30,-60,.6),(742,1010,40,60,.7),(720,1110,46,-22,.42),(760,930,36,34,.85),(880,820,32,-48,.55),(960,680,27,20,.9),(250,620,25,75,.5),(60,560,21,10,.75),(1030,540,20,-30,.5),(600,1190,54,-8,.34),(330,960,26,-70,.6)): s+=piece(x,y,r,a,e)
    return s+poussiere(40,(200,300,900,960),J0,4)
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
    s+=''.join(piece(x,y,r,0,.96) for x,y,r in ((150,250,40),(930,1010,44),(1010,1120,34),(110,1010,42),(700,1290,36),(330,1260,30),(560,150,32)))
    return s+poussiere(40,(200,300,900,1000),J0,4)
def feuille(nom,L,C):
    """Quatre planches côte à côte, et ce qui les relie."""
    from PIL import Image,ImageDraw,ImageFont
    F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
    o=Image.new('RGB',(28+843*len(L),1183),'#f4eedf'); d=ImageDraw.Draw(o)
    for i,(n,t) in enumerate(L): x=24+i*843; o.paste(Image.open(f'{SORTIE}/melange-{n}.jpg').resize((819,1031),Image.LANCZOS),(x,70)); d.text((x,37),f'{n} · {t}',fill='#231d20',font=F(29),anchor='lm')
    for i,t in enumerate(C): d.text((24+(i+1)*843-12,1138),t,fill='#8f1526',font=F(25,0),anchor='mm')
    o.save(f'{SORTIE}/{nom}.jpg',quality=92)
if __name__=='__main__':
    for n in NUM: rend(f'melange-{n}',globals()['p'+n]())
    feuille('melange',((1,'Il tue une vieille femme.'),(2,'Pas pour l’argent : pour vérifier une idée.'),(3,'Personne n’aura besoin de l’arrêter.'),(4,'Saint-Pétersbourg, un été étouffant.')),('1 → 2 : on passe la porte, on monte au plafond','2 → 3 : la porte lumineuse devient celle de la prison','3 → 4 : on glisse le long du mur, vers le fleuve'))
    feuille('suite-5-7',((4,'Saint-Pétersbourg, un été étouffant.'),(5,'Il vit sous les toits.'),(6,'Il s’y est construit une théorie.'),(7,'Comme Napoléon, le droit de tuer.')),('4 → 5 : le soleil reste, les toits montent','5 → 6 : on entre par la lucarne, le soleil devient la lampe','6 → 7 : la lampe devient le soleil, la tour de livres devient la butte'))
    feuille('suite-8-11',((8,'Il choisit une vieille usurière.'),(9,'« Suis-je capable de cela ? »'),(10,'(silence)'),(11,'Une hache sous son manteau.')),('8 → 9 : on recule par sa fenêtre, jusqu’à la rue','9 → 10 : on s’approche de lui, jusqu’au manteau','10 → 11 : le fil d’ocre s’ouvre, la hache est dessous'))
    feuille('suite-12-16',((12,'Il monte chez elle.'),(13,'La sonnette tinte, toute faible.'),(14,'La porte s’entrouvre…'),(15,'…et c’est fait.'),(16,'(crac)')),('12 → 13 : on monte jusqu’à la sonnette','13 → 14 : on glisse sur la porte, elle s’ouvre','14 → 15 : la lumière de la fente remplit la pièce','15 → 16 : la hache ne bouge pas, le plancher arrive'))
