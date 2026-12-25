"""Crime et Châtiment, planches 5 à 7 dans le style de melange.py (images fixes). python3 suite.py [5 6 7]
Le rond de lumière du 4 (712, 404, rayon 214) ne bouge pas : soleil derrière la fenêtre au 5, halo de la lampe au 6, soleil de la bataille au 7."""
import sys; NUM=sys.argv[1:] or ['5','6','7']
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
    s+=clip(r,v+au(-78,366,4.72,homme(90,4,lum=J0,vers=(1.2,-.7),tete=4,bras={1:((7,17.5,81.5),(23,10,81),(29,8,80.5)),-1:((9,-17,81.5),(23,-9,81),(29,-7,80.5))})))
    s+=''.join(D([(a,-196),(a+76,-268),(a+76,-244),(a,-172)],J0) for a in (66,))+D([(66,-158),(142,-230),(142,-218),(66,-146)],J0)
    s+=bloc(31,-310,11,310,J8,a=0)+bloc(-165,-279,330,9,J8,a=0)+tr('M42 -308V0',J3,3)
    return s+bloc(-206,0,412,24,J4,a=0)+tr('M-206 1H206',J0,5)+bloc(-206,24,412,8,J8,a=0)
def p5():
    R=random.Random(15); s=ciel_(SX,SY,SR); ry=590
    for x,y,w in ((250,170,380),(960,130,300)): s+=S([(x-w/2,y,1),(x-w*.1,y-13),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+9),(x-w*.25,y+6)],J0,.8)
    # la ville du 4, derrière le faîte
    s+=toits(range(-20,1130,62),ry-20,(20,80),62,RD,R)+toits([*range(-30,640,78),960,1038,1116],ry-4,(6,40),78,J8,R,J1)+isaac(226,ry-6,.62,J8,J3,J5)+fleche(1010,ry,190,11,J8)
    # le toit : des ardoises, rang par rang, plus claires vers le soleil
    s+=D([(-20,ry),(1100,ry),(1100,1150),(-20,1150)],J7); y=ry; j=0
    while y<1130:
        h=30+j*5.2; x=-60-(j%2)*(40+j*3); w=80+j*6
        while x<1110:
            d=math.hypot((x+w/2-SX-60)/560,(y-ry)/640); u=R.random(); t=J5 if u>.45+d*.75 else J6 if u>d*.75-.25 else J7
            s+=S([(x+3,y,1),(x+w-3,y,1),(x+w-3,y+h-10),(x+w-14,y+h-2),(x+14,y+h-2),(x+3,y+h-10)],t,n=4)+(trait(x+w*.3,y+h*.6,x+w*.7,y+h*.58,2.6,J8 if t!=J7 else J6,R) if R.random()<.45 else ''); x+=w
        s+=tr(f'M-20 {y+h:.0f}H1100',J8,3); y+=h; j+=1
    s+=bloc(-20,ry-12,1140,16,J8,a=0)+tr(f'M-20 {ry-12}H1100',J1,5)
    s+=cheminee(50,ry+36,92,190,R)+cheminee(976,ry+30,74,120,R)
    s+=fumee(74,ry-222,250,J1,random.Random(4),-.5)+chat(812,ry-10,1.15)
    # l'ombre de la lucarne sur les ardoises, puis la lucarne
    s+=D([(300,620),(330,1066),(60,1150),(-20,1150),(-20,980)],J8,.55)+g('translate(512 1000) scale(1.06)',lucarne(R))
    # la corniche, et l'immeuble rouge en dessous
    s+=bloc(-20,1112,1140,22,J8,a=0)+bloc(-20,1134,1140,30,J4,a=0)+tr('M-20 1134H1100',J1,5)+''.join(bloc(x,1164,20,16,J4,a=0) for x in range(-10,1090,44))+bloc(-20,1180,1140,240,RS,a=0)+bloc(-20,1164,1140,16,J8,.8,a=0)
    for q in range(6): s+=''.join(trait(x,1200+q*32,x+R.uniform(40,110),1200+q*32,3,J8,R) for x in range(-10,1080,150))
    for x in (90,315,540,765,990): s+=bloc(x-66,1222,132,18,J8,a=0)+tr(f'M{x-66} 1222H{x+66}',J3,4)+bloc(x-54,1240,108,170,J8,a=0)+bloc(x-42,1252,38,170,J7,a=0)+bloc(x+4,1252,38,170,J7,a=0)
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
    t+=bloc(598,T-14,28,24,J8,a=0)+bloc(604,T-22,16,9,J8,a=0)+tr(f'M600 {T-13}H624',J2,3)                                                          # l'encrier
    t+=g(f'translate(210 {T+60}) rotate(-8)',D([(-60,-30),(58,-30),(50,96),(-66,96)],J1)+''.join(tr(f'M-46 {-12+q*18}H{40 if q%3 else 8}',J5,3) for q in range(6)))
    # lui : penché, il écrit ; le bras passe devant la table
    k=6.5; X=322; Y=T+44*k; br={1:((2,17,46.5),(17,9,46.2),(23.5,6,46.6)),-1:((4,-17,47),(16,-10,47),(22,-8,47))}
    s+=au(X,Y,k,homme(90,5,pose='assis',lum=J0,vers=(1.2,-.75),bras=br,devant=(1,au(-X/k,-Y/k,1/k,t)),tete=14))
    x,y=X+24*k,Y-48*k; s+=S([(x-2,y+14,1),(x+10,y-40),(x-4,y-112),(x-34,y-168,1),(x-40,y-110),(x-24,y-48)],J0)+tr(f'M{x-2} {y+14}Q{x} {y-80} {x-34} {y-166}',J5,3)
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
    s+=au(SX,716,2.62,g('',homme(0,lum=J0,vers=(1.5,-.9),bras={1:((-2,24,79),(-11,8,68),(-13.5,1.5,66.5)),-1:((-2,-24,79),(-11,-8,67),(-13,-1.5,65.5))}))+bicorne(J0,(1.3,-1),k=.076))
    # les rangs proches, jusqu'en bas
    for y,k in ((1010,.86),(1104,1.12),(1236,1.5)): s+=rang(y,k,R,R.uniform(0,40),-60,1160,t=(J7 if k>1.4 else J6),bl=J4 if k>1 else J3,ep=RD if k<1.4 else RS,l=J2 if k<1.4 else J3)
    return s+poussiere(50,(60,300,1040,900),J0,4)
def feuille(nom,L,C):
    """Quatre planches côte à côte, et ce qui les relie."""
    from PIL import Image,ImageDraw,ImageFont
    F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
    o=Image.new('RGB',(3400,1183),'#f4eedf'); d=ImageDraw.Draw(o)
    for i,(n,t) in enumerate(L): x=24+i*843; o.paste(Image.open(f'{SORTIE}/melange-{n}.jpg').resize((819,1031),Image.LANCZOS),(x,70)); d.text((x,37),f'{n} · {t}',fill='#231d20',font=F(29),anchor='lm')
    for i,t in enumerate(C): d.text((24+(i+1)*843-12,1138),t,fill='#8f1526',font=F(25,0),anchor='mm')
    o.save(f'{SORTIE}/{nom}.jpg',quality=92)
if __name__=='__main__':
    for n in NUM: rend(f'melange-{n}',globals()['p'+n]())
    feuille('melange',((1,'Il tue une vieille femme.'),(2,'Pas pour l’argent : pour vérifier une idée.'),(3,'Personne n’aura besoin de l’arrêter.'),(4,'Saint-Pétersbourg, un été étouffant.')),('1 → 2 : on passe la porte, on monte au plafond','2 → 3 : la porte lumineuse devient celle de la prison','3 → 4 : on glisse le long du mur, vers le fleuve'))
    feuille('suite-5-7',((4,'Saint-Pétersbourg, un été étouffant.'),(5,'Il vit sous les toits.'),(6,'Il s’y est construit une théorie.'),(7,'Comme Napoléon, le droit de tuer.')),('4 → 5 : le soleil reste, les toits montent','5 → 6 : on entre par la lucarne, le soleil devient la lampe','6 → 7 : la lampe devient le soleil, la tour de livres devient la butte'))
