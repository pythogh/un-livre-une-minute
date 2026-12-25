"""Crime et Châtiment dans la direction des livres 8, 10 et 11 (images fixes). python3 jaune.py [1 2 3 4]
Une seule couleur, l'ocre, de l'ivoire au presque noir ; le rouge ne sert qu'à une petite chose par planche."""
import sys; CJ=sys.argv[1:] or ['1','2','3','4']
from planches import *
from scene import membre
J0,J1,J2,J3,J4,J5,J6,J7,J8='#f8f0d8','#f5dc92','#ecc04a','#cf9b25','#9c6d18','#654512','#3b290d','#211708','#0e0a06'
def rect(x0,y0,x1,y1): return poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def bord(f,c1,dx,dy=-3): return g(f'translate({dx} {dy})',f(c1))+f(J8)
def anneau(x,y,L): return ''.join(el(x,y,r,r,t) for r,t in L)
def pt(a,b,u): return (mix(a[0],b[0],u),mix(a[1],b[1],u))
def lampe_(x,y,r,o=.07,n=6): return halo(x,y,r,J1,n,o,1.05)
# ------------------------------------------------ 1 : l'escalier, elle ouvre, il cache la hache dans son dos
def usuriere(t=J8):
    s=S([(-15,-82),(-23,-44),(-28,0,1),(28,0,1),(23,-44),(15,-82)],t)+el(0,-122,10,12,t)+el(0,-134,6.4,5.6,t)
    ch=[(-8,-112),(-21,-103),(-26,-84),(-27,-60,1),(-12,-54),(0,-36,1),(12,-54),(27,-60,1),(26,-84),(21,-103),(8,-112)]
    s+=S(ch,RG)+S([(8,-112),(21,-103),(26,-84),(27,-60,1),(12,-54),(5,-44),(9,-80)],RF)+tr('M-8 -112Q0 -98 8 -112',RF,3)
    return s+''.join(tr(f'M{x} {y}v6',J1,1.5) for x,y in ((-26,-60),(-19,-57),(-12,-53),(-6,-44),(0,-35),(6,-44),(12,-53),(19,-57),(26,-60)))
def p1():
    R=random.Random(3); s=fond(J8); N=13
    # la cage d'escalier : deux murs qui montent vers la porte
    A=(330,610); B=(750,610); s+=D([(-20,-20),(330,-20),A,(-20,1230)],J7)+D([(1100,-20),(750,-20),B,(1100,1230)],J7)+D([(330,-20),(750,-20),B,A],J6)
    s+=halo(540,420,620,'#d8811c',9,.06,1.05)
    for i in range(12):                                       # le papier peint, usé, seulement près de la lumière
        for j in range(13):
            x=344+i*36+(j%2)*18; y=26+j*46; d=math.hypot(x-540,y-420)
            if x<742 and not (420<x<660 and y>200): s+=S([(x,y-13),(x+7,y),(x,y+13),(x-7,y)],J5 if d>250 else J4,n=5)
    for sg in (-1,1):                                         # la main courante et le lambris suivent la pente
        a0=(540+sg*210,610); a1=(540+sg*560,1230)
        for u in [q/9 for q in range(1,10)]:
            x,y=pt(a0,a1,u**1.5); h=mix(150,430,u**1.5); s+=tr(f'M{x:.0f} {y:.0f}V{y-h:.0f}',teinte(J5,J7,u),mix(5,16,u))
        s+=D([(a0[0],a0[1]-150),(a1[0],a1[1]-430),(a1[0],a1[1]-396),(a0[0],a0[1]-139)],J5)+tr(f'M{a0[0]} {a0[1]-150}L{a1[0]} {a1[1]-430}',J2,5)
    # les marches : le nez prend la lumière, la contremarche reste sombre
    Y=lambda u: 610+790*u**1.55; W=lambda u: 210+430*u**1.35
    for q in range(N):
        u,v=q/N,(q+1)/N; y0,y1=Y(u),Y(v); m=mix(y0,y1,.52); w0,w1=W(u),W(v); e=1-u*.72
        s+=D([(540-w0,y0),(540+w0,y0),(540+w1,m),(540-w1,m)],teinte(J6,J4,e))+D([(540-w1,m),(540+w1,m),(540+w1,y1),(540-w1,y1)],teinte(J8,J6,e))
        l0,l1=118+120*u,118+120*v; s+=D([(540-l0,y0),(540+l0,y0),(540+l1,m),(540-l1,m)],[J0,J1,J1,J2,J2,J2,J3,J3,J3,J3,J4,J4,J4][q])+D([(540-l1,m),(540+l1,m),(540+l1,y1),(540-l1,y1)],[J2,J3,J3,J3,J4,J4,J4,J4,J5,J5,J5,J5,J6][q])
        s+=tr(f'M{540-w1:.0f} {m:.0f}H{540+w1:.0f}',teinte(J6,J3,e),2.5+2*u)
    # la porte ouverte vers l'intérieur, la lampe derrière elle
    s+=bloc(400,190,280,420,J5,a=0)+bloc(400,190,12,420,J3,a=0)+tr('M396 190H684',J2,6)+bloc(424,214,232,396,J8,a=0)
    s+=clip(rect(424,214,656,610),fond(J3)+anneau(540,366,((250,J2),(190,J1),(128,J0)))+D([(424,214),(470,240),(470,610),(424,610)],J5)+D([(462,240),(470,240),(470,610),(462,610)],J2)+D([(430,300),(456,310),(456,430),(430,430)],J6)+D([(430,460),(456,460),(456,590),(430,596)],J6))
    s+=D([(500,612),(580,612),(620,1010),(460,1010)],'#4a2c08',.62)+au(548,610,1.72,g('translate(1.4 -1)',usuriere(J0))+usuriere())
    # lui : trois marches plus bas, la hache derrière le dos
    f=lambda t: figure(.29,pose=1,face=1,c=t)
    s+=D([(190,1322),(470,1322),(520,1400),(100,1400)],J8,.8)+au(330,1352,5.1,bord(f,J2,1.0,-.7))
    m=[(-24,-78,1),(-17,-83)]
    hx=g('translate(4 -66) rotate(-14)',tr('M0 -14V44',J8,8.4)+tr('M0 -14V44',J3,5.4)+tr('M-1.6 -12V42',J1,1.3)+p('M-5 37H5V53H-5Z',J8)+p('M4 38C14 37 20 31 26 27Q34 44 26 62C20 57 14 52 4 52Z',J8)+p('M3 39.5C13 38.6 19 33 25 29.6Q31.6 44 25 59.4C19 55 13 50.6 3 50.4Z',J1)+p('M25 29.6Q31.6 44 25 59.4L20.5 55.6Q26 44 20.5 33.4Z',J0)+p('M-6 38.6H4V51.4H-6Z',J4))
    bras=lambda t: membre([(14.5,-99),(27,-76),(6,-66)],(8,6.6,4.8),t)+el(4,-65.5,5,4.4,t)
    s+=au(330,1352,5.1,hx+g('translate(.9 -.8)',bras(J3))+bras(J8))
    return s+poussiere(70,(260,120,820,1100),J0,3)
# ------------------------------------------------ 2 : la chambre vue du plafond ; l'or reste, il est déjà à la porte
def sou(x,y,r,R): t=R.choice([J1,J2,J2,J3]); return el(x+r*.18,y+r*.24,r,r,J7,op=.6)+el(x,y,r,r,t)+el(x,y,r*.70,r*.70,'none',teinte(t,J5,.55),max(1.6,r*.12))+el(x-r*.1,y-r*.1,r*.2,r*.2,teinte(t,J5,.4))
def p2():
    R=random.Random(11); s=fond(J7); ang=lambda x,y: (x-560)/(y+300)
    # le plancher : la lumière de la porte s'ouvre en éventail
    for i in range(16):
        x=-20+i*70; y=-R.uniform(0,300)
        while y<1400:
            h=R.uniform(230,420); n=6
            for q in range(n):                                  # chaque lame, morceau par morceau, selon la lumière
                y0,y1=y+h*q/n,y+h*(q+1)/n; e=abs(ang(x+35,(y0+y1)/2)); d=(y0+y1)/2/1400
                k=0 if e<.245 else 1 if e<.33 else 2 if e<.43 else 3; t=[[J0,J1,J2][min(2,int(d*3.0))],[J1,J2,J3][min(2,int(d*3))],J4,J6][k]
                s+=bloc(x+2,y0-.6,66,y1-y0+1.2,t,a=0)
            s+=tr(f'M{x+2} {y+h:.0f}H{x+68}',J8,4); y+=h
        s+=tr(f'M{x} -20V1400',J8,4)
    # le mur du haut, son épaisseur, et l'embrasure en pleine lumière
    s+=bloc(-20,-20,1140,128,J8,a=0)+bloc(-20,96,1140,14,J5,a=0)+bloc(462,-20,196,134,J0,a=0)+bloc(448,-20,14,134,J4,a=0)+bloc(658,-20,14,134,J4,a=0)+g('translate(660 104) rotate(24)',bloc(0,-9,190,18,J5,a=0)+bloc(0,-9,190,6,J2,a=0)+el(172,14,8,8,J2))
    # le tapis rond, la table et la lampe à droite, la chaise renversée
    s+=g('translate(930 560)',el(8,14,196,196,J8,op=.55)+el(0,0,190,190,J5)+el(0,0,174,174,J4)+el(0,0,120,120,J3)+el(0,0,72,72,J2)+el(0,0,44,44,J1)+el(0,0,30,30,J5)+el(0,0,20,20,J0)+g('translate(-104 78) rotate(-28)',bloc(-34,-24,68,48,J0,a=0)+tr('M-24 -10H24M-24 2H24M-24 13H8',J4,3))+el(-118,-46,26,26,J1)+el(-118,-46,17,17,J5))
    s+=g('translate(706 830) rotate(32)',D([(-52,-34),(60,-34),(60,58),(-52,58)],J8,.5)+''.join(bloc(a,-112,9,120,J5,a=0) for a in (-46,37))+bloc(-46,-112,92,12,J5,a=0)+bloc(-46,-84,92,8,J4,a=0)+bloc(-50,-40,100,88,J4,a=0)+bloc(-42,-32,84,72,J3,a=0)+tr('M-50 -40H50',J2,4)+bloc(-50,46,10,34,J5,a=0)+bloc(40,46,10,34,J5,a=0))
    # son châle, tombé
    ch=[(-120,-46,1),(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(-26,36),(-84,14)]
    s+=g('translate(664 1110) rotate(-13) scale(1.05)',S([(x+8,y+12,*r) for x,y,*r in ch],J8,.5)+''.join(tr(f'M{mix(a,b,u):.0f} {mix(c1,d1,u):.0f}l{dx} {dy}',J1,3.2) for a,c1,b,d1,dx,dy in ((-120,-46,8,92,-9,14),(8,92,128,-58,10,13)) for u in [q/11 for q in range(12)])+S(ch,RG)+S([(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(18,20),(0,-20)],RF)+tr('M-96 -38Q-40 -20 -6 60M-30 -52Q4 -10 8 70M60 -44Q40 0 16 60',RN,3.4)+''.join(el(x,y,6,6,J2) for x,y in ((-66,-26),(-18,-34),(34,-22),(82,-32),(4,8),(48,4),(-34,6))))
    # le coffre, plein, et ce qui en a débordé
    P=[]
    for _ in range(170):
        a=R.uniform(0,2*math.pi); d=abs(R.gauss(0,1)); x,y=300+math.cos(a)*(120+120*d),980+math.sin(a)*(100+95*d)
        if y<1385 and x>-10 and not (500<x<830 and 1010<y<1230): P.append((x,y))
    s+=''.join(sou(x,y,R.uniform(17,23),R) for x,y in P)
    cf=D([(-190,-128),(190,-128),(190,150),(-190,150)],J8,.55)+bloc(-184,-262,368,136,J6,a=0)+bloc(-172,-250,344,118,J5,a=0)+''.join(bloc(q,-262,24,136,J3,a=0) for q in (-128,-12,104))+bloc(-184,-134,368,268,J5,a=0)+bloc(-184,-134,368,8,J2,a=0)+bloc(-160,-110,320,220,J8,a=0)
    dd=rect(-160,-110,160,110); cf+=clip(dd,''.join(sou(R.uniform(-165,165),R.uniform(-112,112),R.uniform(19,25),R) for _ in range(190)))
    per=[(-120+22*q,-10+44*math.sin(q*.75)) for q in range(12)]; cf+=''.join(el(a+3,b+4,10,10,J7,op=.6)+el(a,b,10,10,J0)+el(a-3,b-3,3,3,'#ffffff') for a,b in per)+g('translate(76 66)',el(4,6,36,36,J7,op=.6)+el(0,0,36,36,J4)+el(0,0,29,29,J0)+tr('M0 0V-20M0 0L13 7',J8,4)+el(0,-43,7,8,'none',J4,5))
    s+=g('translate(300 980) rotate(-11)',cf)
    # lui, vu d'en haut : la tête, les épaules, un pied en avant ; son ombre revient vers nous
    x,y=548,268; s+=D([(x-42,y+4),(x+42,y+4),(x+76,y+300),(x+74,y+318),(x+44,y+330),(x+34,y+372),(x-20,y+374),(x-32,y+330),(x-62,y+318),(x-64,y+300)],'#4a2c08',.72)
    h=lambda t: el(16,-40,13,24,t)+el(-17,34,12,20,t)+S([(-74,2),(-62,-24),(-26,-32),(26,-32),(62,-24),(74,2),(60,26),(22,30),(-22,30),(-60,26)],t)
    s+=g(f'translate({x} {y})',g('translate(0 -4)',h(J0))+h(J8)+S([(-26,-6),(-22,-27),(2,-34),(23,-26),(27,-4),(20,18),(-2,24),(-21,17)],J6)+tr('M-14 -20Q2 -28 16 -18M-18 -4Q0 -14 20 -4',J5,3))
    return s+poussiere(60,(330,160,820,900),J0,5)
# ------------------------------------------------ 3 : au poste ; l'un joue, l'autre dort, et lui arrive tout seul
def p3():
    R=random.Random(5); s=fond(J8)+halo(540,480,760,'#c07018',7,.075,1.05); X0,X1,YT,YB_=196,884,120,850
    V=f'M{X0} {YB_}V330C{X0} 190 340 {YT} 540 {YT}C740 {YT} {X1} 190 {X1} 330V{YB_}Z'
    v=fond(J3)+anneau(540,380,((560,'#d9a932'),(430,J2),(320,'#f0cf6c'),(232,J1),(156,J0)))
    # la rue : deux rangées de façades qui fuient, la coupole au bout
    v+=D([(400,640),(400,560),(430,540),(470,540),(500,560),(500,640)],J3)+S([(452,540,1),(446,500),(470,462),(490,452),(510,462),(534,500),(528,540,1)],J3)+tr('M490 452V424M481 434H499',J3,4)+D([(560,640),(560,580),(600,556),(660,580),(660,640)],J3)
    for sg in (-1,1):
        for q,(a,b,h0,h1,t) in enumerate(((92,132,150,214,'#b98a22'),(132,196,238,330,J4),(196,300,330,500,'#7d5614'),(300,470,560,860,J5))):
            f=lambda u,w: (540+sg*mix(a,b,u),mix(642+(mix(a,b,u)-92)*.62,642-mix(h0,h1,u)+0,w)); v+=D([f(0,0),f(1,0),f(1,1),f(0,1)],t)+tr('M%.0f %.0fL%.0f %.0f'%(*f(0,1),*f(1,1)),teinte(t,J1,.45),3+q)
            nf=2+(q>1); ne=3+(q>0)
            for i in range(nf):
                for j in range(ne):
                    u0=(i+.24)/nf; u1=(i+.74)/nf; w0=(j+.30)/ne; w1=(j+.76)/ne; v+=D([f(u0,w0),f(u1,w0),f(u1,w1),f(u0,w1)],J1 if R.random()<.16 else teinte(t,J8,.5))
    # les pavés, lumineux au milieu
    v+=D([(448,642),(632,642),(1100,980),(-20,980)],J6); y=644; j=0
    while y<880:
        h=6+30*((y-640)/240); w=92+(y-642)*1.62; n=9; o=(j%2)*.5
        for i in range(-1,n+1):
            a,b=(i+o)/n*2-1,(i+1+o)/n*2-1; m=abs(a+b)/2; w1=92+(y+h-642)*1.62; e=2+.02*(y-640)
            if m<1.12: v+=S([(540+a*w+e,y+e*.6),(540+b*w-e,y+e*.6),(540+b*w1-e,y+h-e*.6),(540+a*w1+e,y+h-e*.6)],R.choice([J0,J0,J1]) if m<.24 else R.choice([J1,J2]) if m<.42 else R.choice([J3,J2,J4]) if m<.62 else R.choice([J5,J4,J5]),n=4)
        y+=h; j+=1
    hom=lambda t: figure(.29,pose=1,face=1,c=t)
    v+=D([(522,762),(558,762),(600,900),(480,900)],'#4a2c08',.9)+au(540,766,1.52,bord(hom,J0,1.4,-1))
    # la fenêtre
    s+=p(V,'none',J5,66)+p(V,'none',J3,8)+p(V,'none',J8,30)+clip(V,v)+tr(f'M368 150V{YB_}M712 150V{YB_}M{X0} 330H{X1}',J8,13)
    s+=bloc(X0-46,YB_,X1-X0+92,22,J2,a=0)+bloc(X0-46,YB_+22,X1-X0+92,20,J5,a=0)
    # au mur : deux sabres à gauche, l'horloge à droite
    s+=el(72,330,46,46,J8)+el(72,330,40,40,J4)+el(72,330,32,32,J1)+tr('M72 330V308M72 330L88 338',J8,5)
    for x in (986,1036): s+=tr(f'M{x} 250Q{x+20} 420 {x-4} 600',J8,16)+tr(f'M{x} 250Q{x+20} 420 {x-4} 600',J4,8)+tr(f'M{x-16} 262H{x+18}M{x} 232V256',J2,7)
    # la table, la lampe, les cartes
    s+=D([(120,1130),(960,1130),(1100,1240),(1100,1400),(-20,1400),(-20,1240)],J5)+D([(300,1130),(780,1130),(850,1230),(230,1230)],J3)+D([(400,1130),(680,1130),(716,1230),(364,1230)],J2)+D([(-20,1240),(1100,1240),(1100,1400),(-20,1400)],J7)+tr('M-20 1240H1100',J2,6)+tr('M120 1130H960',J1,4)
    def eventail(x,y,r,rouge): return g(f'translate({x} {y}) rotate({r})',bloc(-25,-46,54,80,J7,a=0)+bloc(-27,-48,54,80,J0,a=0)+D([(-17,-42),(-10,-32),(-17,-22),(-24,-32)],RG if rouge else J8))
    def carte(x,y,r,rouge,k=1.): return g(f'translate({x} {y}) rotate({r}) scale({k})',bloc(-25,-36,54,76,J7,a=0)+bloc(-27,-38,54,76,J0,a=0)+(D([(0,-15),(11,0),(0,15),(-11,0)],RG) if rouge else D([(0,-15),(11,0),(0,15),(-11,0)],J8)))
    s+=g('translate(0 1186) scale(1 .5) translate(0 -1186)',''.join(carte(x,y,r,c_) for x,y,r,c_ in ((470,1186,-14,0),(540,1200,6,1),(612,1176,22,0),(420,1230,40,0))))+el(700,1194,34,10,J7)+D([(676,1150),(724,1150),(716,1194),(684,1194)],J1)+D([(680,1168),(720,1168),(716,1194),(684,1194)],J4)
    # celui de gauche tient ses cartes, le dos à moitié tourné à la rue
    def g1(t):
        s=S([(-60,1420,1),(-60,1000),(-20,900),(60,850),(150,842),(228,868),(286,960),(306,1100),(312,1420,1)],t)+S([(96,870,1),(92,820),(70,780),(66,720),(90,672),(146,650),(208,664),(236,706),(238,736),(258,770,1),(238,782),(240,808),(226,832),(190,838),(188,880,1)],t)
        return s+membre([(216,930),(322,1090),(404,1040)],(52,42,26),t)+el(410,1032,26,24,t)
    k1=lambda t: S([(56,716,1),(50,650),(74,612),(150,594),(226,612),(246,652),(242,700),(298,716,1),(244,726),(150,716)],t)
    s+=''.join(eventail(430+q*24,994-abs(q-1.5)*6+q*3,-28+q*18,q==2) for q in range(4))+bord(g1,J2,4)+bord(k1,J2,4)+p('M55 700Q150 676 243 692L243 670Q150 652 53 676Z',RG)+tr('M128 850Q160 872 216 862',J3,8)
    # l'autre, en face : barbu, tête nue, tout aussi absorbé
    def barbe(t): return S([(214,770,1),(262,790),(276,850),(248,906),(204,916),(170,880),(160,820,1)],t)+S([(60,760,1),(56,690),(82,628),(150,608),(214,622),(242,668),(230,700,1),(150,690),(120,760,1)],t)
    s+=g('translate(1112 34) scale(-1 1)',''.join(eventail(430+q*24,996-abs(q-1.5)*6+q*3,-28+q*18,q==1) for q in range(4))+bord(lambda t: g1(t)+barbe(t),J2,4)+tr('M128 850Q160 872 216 862',J3,8))
    return s+poussiere(50,(260,200,820,1000),J0,4)
# ------------------------------------------------ 4 : la place au Foin, en plein été
def passant(t,k,R):
    """Un passant de dos : buste et coiffure."""
    a=S([(-34,112,1),(-31,40),(-30,-2),(-22,-20),(-8,-27),(8,-27),(22,-20),(30,-2),(31,40),(34,112,1)],t)+el(0,-42,11.5,14,t)+tr('M0 -34V-24',t,9)
    if k==0: a+=bloc(-10,-74,20,24,t,a=0)+el(0,-51,18,3.6,t)                                    # haut-de-forme
    if k==1: a+=S([(-14,-47,1),(-13,-57),(0,-61),(14,-57),(19,-47,1)],t)                         # casquette
    if k==2: a+=S([(-13,-30,1),(-14,-46),(-8,-57),(0,-59),(8,-57),(14,-46),(13,-30,1),(0,-20,1)],t)  # fichu
    if k==3: a+=el(0,-50,25,5,t)+S([(-12,-50,1),(-10,-62),(0,-65),(10,-62),(12,-50,1)],t)         # chapeau de paille
    return a
def ombrelle(t,o): return tr('M14 -10L20 -92',J8,2.6)+S([(-24,-74,1),(-8,-98),(22,-108),(54,-94),(66,-70,1),(52,-77),(37,-69,1),(21,-77),(6,-69,1),(-9,-77)],o)+tr('M22 -108L6 -70M22 -108L37 -70M22 -108V-77',teinte(o,J5,.4),1.8)
def p4():
    R=random.Random(9); s=fond(J3)+anneau(540,410,((860,J3),(690,'#d8a62e'),(540,'#e2b43c'),(420,J2),(330,'#f0cd66'),(262,J1),(204,J0)))
    # au fond : la coupole et les toits, mangés par la lumière
    s+=D([(330,800),(330,650),(470,650),(470,800)],J2)+bloc(352,596,96,60,J2,a=0)+S([(348,598,1),(346,548),(368,508),(400,492),(432,508),(454,548),(452,598,1)],J2)+tr('M400 492V456M389 468H411',J2,6)+D([(470,800),(470,700),(530,668),(590,700),(590,800)],'#e2b43c')+D([(590,800),(590,664),(700,664),(700,800)],J2)
    # deux murs de façades, trois profondeurs
    for sg in (-1,1):
        for q,(a,b,ya,yb_,t) in enumerate(((176,262,500,420,'#c08f22'),(262,392,350,170,J4),(392,580,110,-240,J5))):
            f=lambda u,w: (540+sg*mix(a,b,u),mix(812+q*10,mix(ya,yb_,u),w)); s+=D([f(0,0),f(1,0),f(1,1),f(0,1)],t)+tr('M%.0f %.0fL%.0f %.0f'%(*f(0,1),*f(1,1)),teinte(t,J1,.5),4+2*q)+tr('M%.0f %.0fL%.0f %.0f'%(*f(0,0),*f(0,1)),teinte(t,J1,.5),3+q)
            nf,ne=2+(q>0),4+q
            for i in range(nf):
                for j in range(1,ne):
                    u0,u1=(i+.25)/nf,(i+.70)/nf; w0,w1=(j+.16)/ne,(j+.70)/ne; o_=R.random()<.14; s+=D([f(u0,w0),f(u1,w0),f(u1,w1),f(u0,w1)],J1 if o_ else teinte(t,J8,.45))+tr('M%.0f %.0fL%.0f %.0f'%(*f(u0-.03,w0),*f(u1+.03,w0)),teinte(t,J1,.4),3+q)
    # le linge, qui pend sans bouger
    for (xa,ya),(xb,yb_),n,sc in (((190,262),(890,238),7,1.),((312,452),(772,446),6,.62)):
        s+=tr(f'M{xa} {ya}Q{(xa+xb)/2} {(ya+yb_)/2+46*sc} {xb} {yb_}',J7,3.4)
        for i in range(n):
            u=(i+.7)/(n+.5); x=mix(xa,xb,u); y=mix(ya,yb_,u)+4*u*(1-u)*23*sc; w,h=R.uniform(50,74)*sc,R.uniform(74,112)*sc; rg=sc==1 and i==4
            c1,c2=(RG,RF) if rg else R.choice([(J0,J1),(J1,J2),(J0,J1)])
            s+=S([(x-w/2,y,1),(x+w/2,y+1,1),(x+w/2-2,y+h*.6),(x+w/2,y+h,1),(x,y+h-7),(x-w/2,y+h+2,1),(x-w/2+3,y+h*.5)],c1)+S([(x+w*.12,y,1),(x+w/2,y+1,1),(x+w/2-2,y+h*.6),(x+w/2,y+h,1),(x+w*.2,y+h-6,1),(x+w*.08,y+h*.5)],c2)
    # les étals et leurs auvents rayés
    s+=D([(-20,812),(1100,812),(1100,1400),(-20,1400)],J5)+D([(470,806),(610,806),(900,1400),(180,1400)],J1)+D([(500,806),(580,806),(690,1400),(390,1400)],J0)
    for sg in (-1,1):
        for a,b,y,h,l in ((112,250,772,44,6),(250,520,740,84,7)):
            for i in range(l):
                u,v=i/l,(i+1)/l; xa,xb=540+sg*mix(a,b,u),540+sg*mix(a,b,v); ox=sg*h*.34; s+=D([(xa+ox,y-h*.62),(xb+ox,y-h*.62),(xb,y),(xa,y)],J0 if i%2 else J3)+S([(xa,y,1),(xb,y,1),(xb,y+h*.16),((xa+xb)/2,y+h*.30),(xa,y+h*.16)],J1 if i%2 else J4)
            s+=bloc(min(540+sg*a,540+sg*b),y+h*.2,b-a,90,J7,a=0)
    # la foule : plus claire au loin, noire et bordée de lumière près de nous ; elle laisse une trouée de lumière
    rg=[(838,.62,J4,26),(872,.80,'#80591a',24),(916,1.02,J5,20),(972,1.32,'#4f370f',17)]
    for y,k,t,n in rg:
        for i in range(n):
            x=-30+1140*(i+.5+R.uniform(-.25,.25))/n; tr_=46+(y-806)*.30
            if abs(x-540)>tr_+26*k: s+=au(x,y+R.uniform(-6,6)*k,k,g('translate(0 -2.4)',passant(teinte(t,J1,.55),0,R)) if 0 else '')
            if abs(x-540)>tr_+26*k:
                z=R.choice([0,1,1,2,2,3,3]); yy=y+R.uniform(-6,6)*k; s+=au(x,yy,k,(ombrelle(t,R.choice([J0,J1,J2])) if R.random()<.13 else '')+g('translate(%.1f -2.2)'%(1.6 if x<540 else -1.6),passant(J1,z,R))+passant(t,z,R))
    hom=lambda t: figure(.29,pose=1,face=1,c=t)
    s+=D([(518,1046),(562,1046),(618,1400),(462,1400)],'#4a2c08',.85)+au(540,1050,2.0,bord(hom,J0,1.2,-.8))
    for y,k,n in ((1070,1.95,11),(1196,2.7,9),(1352,3.7,7)):
        for i in range(n):
            x=-60+1200*(i+.5+R.uniform(-.2,.2))/n
            if abs(x-540)>92+(y-1000)*.42+20*k:
                z=R.choice([0,1,2,2,3,3]); yy=y+R.uniform(-8,8)*k; s+=au(x,yy,k,(ombrelle(J8,R.choice([J0,J1,J3])) if R.random()<.24 else '')+g('translate(%.1f -1.6)'%(1.2 if x<540 else -1.2),passant(J1 if z!=3 else J0,z,R))+passant(J8,z,R)+(el(0,-50,25,5,J3)+S([(-12,-50,1),(-10,-62),(0,-65),(10,-62),(12,-50,1)],J3)+tr('M-12 -52H12',J8,3) if z==3 else ''))
    return s+poussiere(60,(120,300,960,1000),J0,4)
if __name__=='__main__':
    for n in CJ: rend(f'jaune-{n}',globals()['p'+n]())
