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
# ------------------------------------------------ 5 : le réduit sous les toits, le soleil du 4 derrière la fenêtre
def p5():
    R=random.Random(15); V=(640,560); e=lambda p_,s_: (V[0]+(p_[0]-V[0])*s_,V[1]+(p_[1]-V[1])*s_); F=lambda x,s_: e((x,930),s_)
    A,B_,C,D_,E=(130,930),(130,640),(640,120),(1010,120),(1010,930); mur=poly([A,B_,C,D_,E]); L=3.
    s=fond(J8)+D([A,E,e(E,L),e(A,L)],J6)
    # le mur du fond : la tapisserie, plus claire autour de la fenêtre
    m=fond(J5)+el(732,450,420,430,J4)+''.join(tulipe(150+i*56+(j%2)*28,150+j*66,1.05,J6) for i in range(16) for j in range(13))+D([(-20,300),(330,300),(250,960),(-20,960)],J8,.35)
    m+=S([(962,110,1),(1010,110,1),(1010,196,1),(992,204),(972,188)],J7)+S([(962,110,1),(972,188),(992,204,1),(966,214),(944,186),(946,140)],J3)                                   # un coin de tapisserie décollé
    m+=bloc(100,900,940,40,J7,a=0)+tr('M100 900H1040',J3,3)
    # la fenêtre
    f=rect(560,228,905,664); v=ciel_(SX,SY,SR)+toits(range(520,960,52),668,(30,74),52,RD,random.Random(3))+toits(range(540,960,64),672,(6,34),64,J8,random.Random(5),J1)+fleche(610,660,150,9,J8)
    m+=bloc(530,198,405,496,J7,a=0)+bloc(540,208,385,476,J5,a=0)+clip(f,v)+bloc(560,228,14,436,J1,a=0)+''.join(bloc(x,228,w,436,J8,a=0) for x,w in ((554,9),(724,16),(902,9)))+''.join(bloc(554,y,357,h,J8,a=0) for y,h in ((222,9),(360,11),(660,9)))+bloc(516,690,434,20,J4,a=0)+tr('M516 690H950',J1,5)
    s+=clip(mur,m)
    # le toit en pente, ses planches et ses poutres ; le mur de droite dans l'ombre
    s+=D([B_,C,e(C,L),e(B_,L)],J7)+D([C,D_,e(D_,L),e(C,L)],J8)+D([D_,E,e(E,L),e(D_,L)],J8)+D([A,B_,e(B_,L),e(A,L)],J8)
    for q in range(1,9): a=pt(B_,C,q/9); s+=tr('M%.0f %.0fL%.0f %.0f'%(*a,*e(a,L)),J8,4)
    for _ in range(46): a=pt(B_,C,R.random()); q=R.uniform(1.05,2.1); s+=trait(*e(a,q),*e(a,q+R.uniform(.06,.16)),3,J5 if R.random()<.45 else J8,R)
    for q,w in ((1.0,.055),(1.30,.075),(1.72,.10)):
        a,b,c1,d=e(B_,q),e(C,q),e(C,q+w),e(B_,q+w); s+=D([(x+16*q,y+20*q) for x,y in (a,b,c1,d)],J8,.6)+D([a,b,c1,d],J6)+tr('M%.0f %.0fL%.0f %.0f'%(*a,*b),J3,5)+tr('M%.0f %.0fL%.0f %.0fL%.0f %.0f'%(*b,*e(D_,q),*e(E,q)),J6,12*q)
    # le plancher ; le soleil s'y couche avec l'ombre des croisillons
    for i in range(-3,17):
        x=130+i*62; s+=D([F(x,1),F(x+62,1),F(x+62,L),F(x,L)],R.choice([J6,J6,J7,J5]))
        for _ in range(4): q=R.uniform(1.03,2.1); a=x+R.uniform(8,54); s+=trait(*F(a,q),*F(a,q+R.uniform(.06,.15)),3,J8,R)
    lum=lambda u,v: F(560+345*u-190*v,1.08+.80*v); pan=[lum(0,0),lum(1,0),lum(1,1),lum(0,1)]
    s+=D(pan,J2)+D([lum(.02,.02),lum(.98,.02),lum(.98,.34),lum(.02,.34)],J1)+clip(poly(pan),''.join(trait(*lum(R.random(),q),*lum(R.random(),q+.0),0,J5,R) for q in ())+''.join(trait(*F(x,1.1+R.random()*.6),*F(x,1.2+R.random()*.7),3,J5,R) for x in range(300,1000,31)))
    for i in range(-3,17): s+=tr('M%.0f %.0fL%.0f %.0f'%(*F(130+i*62,1),*F(130+i*62,L)),J8,4)
    s+=D([lum(.47,0),lum(.53,0),lum(.53,1),lum(.47,1)],J6)+D([lum(0,.62),lum(1,.62),lum(1,.69),lum(0,.69)],J6)
    # la petite table : deux livres, la lampe éteinte, une assiette vide
    tb='';tb+=D([(770,1004),(1010,1004),(960,1050),(690,1050)],J8,.5)+''.join(bloc(x,836,13,y-836,J7,a=0) for x,y in ((800,990),(990,990),(776,1016),(1012,1016)))+D([(782,812),(1010,812),(1034,840),(760,840)],J3)+bloc(760,840,274,18,J5,a=0)+tr('M760 840H1034',J1,4)
    tb+=lampe(960,828,.92,0)+livre(845,830,98,20,RD,R)+livre(850,810,86,18,J5,R)+livre(838,792,92,15,J1,random.Random(1))
    s+=g('translate(-46 0)',tb)
    # le lit de fer, la couverture rouge, l'oreiller
    y0=1068; lit=D([(-20,1060),(400,1060),(330,1120),(-20,1120)],J8,.6)+tr(f'M28 {y0+10}V800M28 812H-30M352 {y0}V930',J6,11)+tr(f'M24 {y0+10}V800',J4,3)+bloc(-20,934,376,34,J1,a=0)+bloc(-20,962,376,16,J8,a=0)
    lit+=S([(-30,898,1),(40,888),(110,896),(128,920),(118,938,1),(-30,938,1)],J0)+tr('M100 902Q84 916 96 934',J4,4)
    lit+=S([(140,928,1),(240,922),(360,926,1),(362,1010,1),(300,1022),(236,1008),(180,1024),(134,1012,1)],RD)+S([(140,928,1),(172,926),(166,1022),(134,1012,1)],RS)+''.join(tr(f'M{x} 936Q{x-6} 976 {x+3} 1010',RS,4) for x in (214,262,312))
    s+=g('translate(26 0)',D([(-120,1060),(0,1060),(0,1120),(-120,1120)],J8,.6)+bloc(-110,934,100,34,J1,a=0)+bloc(-110,962,100,16,J8,a=0)+lit)
    # lui, assis au bout du lit, sous la poutre
    a=dict(yaw=90,pose='assis'); s+=au(404,1068,4.25,ombre(vers=(-.9,-.55),long=.7,haut=20,op=.7,**a)+homme(lum=J0,vers=(1.4,-.8),**a))
    # ce qui traîne : des feuilles, une bottine de livres
    s+=feuille_(640,1150,74,50,-14,J1,4)+feuille_(716,1112,66,44,22,J0,4)+pile(116,1196,66,150,random.Random(6),(18,26))
    return s+poussiere(60,(380,300,820,1100),J0,3)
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
    feuille('suite-5-7',((4,'Saint-Pétersbourg, un été étouffant.'),(5,'Un réduit sous les toits.'),(6,'Il s’y est construit une théorie.'),(7,'Comme Napoléon, le droit de tuer.')),('4 → 5 : le soleil reste, la chambre se ferme autour','5 → 6 : la nuit tombe, la lampe prend sa place','6 → 7 : la lampe devient le soleil, la tour de livres devient la butte'))
