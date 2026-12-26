"""« Le couchant » : nouvelles compositions des plans 1 à 3 (images fixes), dans le monde du plan 4. python3 couchant.py [1 2 3]
Le soleil du 4 ne bouge pas, du 1 au 4 : même place, même taille ; le monde change autour de lui."""
import sys; ARG=sys.argv[1:]; sys.argv=['x']
from melange import *
from raskolnikov import bicorne
from femmes import usuriere_
SX,SY,SR=712,404,214
def nuages(L): return ''.join(S([(x-w/2,y,1),(x-w*.1,y-13),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+9),(x-w*.25,y+6)],J0,.8) for x,y,w in L)
def oiseaux(L): return ''.join(tr(f'M{x} {y}q{11*k} {-9*k} {19*k} {2*k}q{10*k} {-11*k} {21*k} {-3*k}',J8,3.4) for x,y,k in L)
def herbes(ry,xs,R,h0=26,h1=96,c=J3):
    s=''
    for x in xs: h=R.uniform(h0,h1); d=R.uniform(-26,30); y=ry(x)+10; s+=p(f'M{x-3:.0f} {y:.0f}Q{x+d*.2:.0f} {y-h*.6:.0f} {x+d:.0f} {y-h:.0f}Q{x+d*.2+5:.0f} {y-h*.55:.0f} {x+4:.0f} {y:.0f}Z',NR if R.random()<.8 else c)
    return s
# ------------------------------------------------ 1 : chez elle, au couchant ; elle regarde le soir, il est derrière elle
def rideau(sg):
    """Un lourd rideau rouge, retenu par une embrasse ; sg : -1 à gauche, 1 à droite."""
    X=lambda x: x if sg<0 else 1080-x; q=lambda P,t,o=1: S([(X(a),b,*r) for a,b,*r in P],t,o)
    s=q([(-60,-40,1),(330,-40,1),(318,120),(270,330),(190,520),(120,640,1),(-60,640,1)],RD)+q([(-60,640,1),(118,640,1),(150,760),(176,930),(186,1130,1),(-60,1130,1)],RD)
    for a,b,c_,t in ((262,196,96,RS),(150,110,62,RS),(56,30,22,RS)): s+=q([(a,-40,1),(a+44,-40,1),(a+22,140),(b+30,380),(c_+14,632,1),(c_,632,1),(b,370),(a-6,140)],t)
    for a,b in ((84,128),(40,58),(4,0)): s+=q([(a,652,1),(a+13,652,1),(b+26,860),(b+34,1130,1),(b,1130,1),(a+8,850)],RS)
    s+=''.join(tr(f'M{X(a)} -30Q{X(a-14)} 260 {X(b)} 626',J8,3) for a,b in ((306,112),(214,82),(104,42)))+''.join(tr(f'M{X(a)} 662Q{X(b)} 860 {X(b+12)} 1126',J8,3) for a,b in ((104,140),(62,84),(22,30)))
    s+=q([(-60,618),(60,628),(132,622),(140,640),(130,660),(50,668),(-60,662)],J2)+q([(100,652,1),(128,650,1),(134,742,1),(120,752),(98,744,1)],J2)+''.join(tr(f'M{X(104+i*8)} 690V{742}',J5,2.4) for i in range(4))
    return s
def geranium(x,y,k,R):
    s=S([(x-34*k,y-52*k,1),(x+34*k,y-52*k,1),(x+25*k,y,1),(x-25*k,y,1)],J8)+bloc(x-39*k,y-62*k,78*k,14*k,J8,a=0)
    for i in range(9): a=-1.15+i*.29; l=R.uniform(72,128)*k; X,Y=x+math.sin(a)*l,y-60*k-math.cos(a)*l; s+=tr(f'M{x} {y-58*k:.0f}Q{x+math.sin(a)*l*.3:.0f} {y-60*k-l*.6:.0f} {X:.0f} {Y:.0f}',J8,4*k)+(''.join(el(X+math.cos(q*1.05)*10*k,Y+math.sin(q*1.05)*9*k,8.5*k,8.5*k,RD if q%2 else RS) for q in range(6))+el(X,Y,6*k,6*k,RD) if i%2 else S([(X-20*k,Y+4*k),(X-14*k,Y-12*k),(X,Y-17*k),(X+14*k,Y-12*k),(X+20*k,Y+4*k),(X+6*k,Y+12*k),(X-6*k,Y+12*k)],J8))
    for i in range(7): X,Y=x+R.uniform(-46,46)*k,y-R.uniform(66,104)*k; s+=el(X,Y,17*k,13*k,J8)
    return s
def p1():
    R=random.Random(5); YB=952; s=ciel_(SX,SY,SR)+nuages(((420,300,330),(890,214,280),(470,640,260)))+oiseaux(((470,250,.9),(560,196,.7),(610,330,.8)))
    # les toits de la ville, plus bas que sa fenêtre
    s+=toits(range(40,1060,70),YB,(34,66),64,RD,R)+fleche(560,YB,250,11,RD)+toits(range(10,1080,92),YB+6,(6,26),84,RS,R,J2)
    # la fenêtre : un seul cadre fin, il ne coupe pas le soleil
    s+=bloc(150,-20,20,YB+20,J8,a=0)+bloc(910,-20,20,YB+20,J8,a=0)+bloc(452,-20,13,YB+20,J8,a=0)+bloc(150,690,310,11,J8,a=0)
    # le mur sous la fenêtre, le sol
    s+=bloc(-20,YB,1140,120,J7,a=0)+bloc(120,YB-8,840,22,J5,a=0)+tr(f'M120 {YB-8}H960',J1,4)+bloc(-20,1052,1140,20,J8,a=0)+D([(-20,1072),(1100,1072),(1100,1400),(-20,1400)],J6)
    for i in range(-9,18): xa,xb=540+(i-4)*92,540+(i-4)*150; s+=tr(f'M{xa} 1072L{xb} 1400',J8,3.5)+''.join(trait(mix(xa,xb,u)+R.uniform(10,70),1072+328*u,mix(xa,xb,u+.12)+R.uniform(14,74),1072+328*(u+.12),3,J7,R) for u in (R.uniform(0,.3),R.uniform(.4,.8)))
    # le tapis, posé dans la lumière
    s+=S([(180,1196),(300,1112),(560,1092),(830,1108),(960,1190),(880,1300),(560,1340),(250,1302)],J8,.5)+el(566,1204,392,112,RS)+el(566,1204,368,102,RD)+p('M226 1204a340 90 0 1 0 680 0a340 90 0 1 0 -680 0','none',J2,5)+el(566,1204,170,46,RS)+el(566,1204,150,39,J3)
    s+=geranium(566,YB-8,.74,R)
    # elle, tournée vers le soir ; lui, derrière elle
    s+=au(372,1204,3.55,ombre_f()+usuriere_(-70,24))
    s+=au(770,1222,3.7,ombre(yaw=-90,vers=(.25,-1),long=.7,op=.7)+g('translate(10.5 -84) rotate(-9) scale(1.12)',hache())+homme(-90,5))
    return s+rideau(-1)+rideau(1)
def ombre_f(): return S([(-22,-2),(20,-2),(34,26),(40,58),(16,70),(-6,58),(-14,28)],J8,.7)
# ------------------------------------------------ 2 : l'or coule dans le fleuve, il lui tourne le dos ; son reflet a le bicorne
def p2():
    R=random.Random(9); hz=690; s=ciel_(SX,SY,SR)+nuages(((180,180,420),(960,560,300),(330,470,300)))+oiseaux(((330,330,1.),(410,280,.8),(250,392,.7)))
    s+=S([(-20,640,1),(150,628),(330,650),(520,668),(720,660),(900,640),(1100,652,1),(1100,700,1),(-20,700,1)],RS)+S([(-20,668,1),(200,672),(460,686),(700,684),(1100,676,1),(1100,700,1),(-20,700,1)],J8)
    s+=eau(hz,SX,150,R,14)
    # la rive : une langue noire qui entre par la gauche
    B=[(-20,826,1),(120,800),(300,806),(440,838),(520,876),(500,902),(380,922),(180,934),(-20,936,1)]; ry=lambda x: float(np.interp(x,[-20,120,300,440,520],[826,800,806,838,876]))
    # son reflet, coiffé
    X,Y,k=230,812,2.5; rf=g(f'translate({X} {Y+96}) scale({k*1.12} {-k*1.12})',homme(-28,4)+bicorne(k=.082))
    s+=re.sub(r'stroke="#cfa63f"','stroke="none"',rf)
    for y,w in ((1000,70),(1062,96),(1120,60),(1168,84),(1204,50)): a=X+R.uniform(-60,60); s+=trait(a-w,y,a+w,y+R.uniform(-3,3),5,RD,R)
    s+=g('translate(0 -6)',S(B,J3))+S(B,NR)+herbes(ry,[R.uniform(-10,190) for _ in range(34)]+[R.uniform(290,480) for _ in range(24)],R,24,80)
    # le chemin de lumière du soleil : ce sont les pièces
    P=[]
    for i in range(250):
        u=R.random()**.8; y=hz+26+u*650; c_=mix(SX,640,u); w=70+190*u; x=c_+R.gauss(0,.42)*w; P.append((y,x,u,abs(x-c_)/w))
    for y,x,u,e in sorted(P): r_=6+17*u; t=J0 if e<.3 else J1 if e<.6 else J2; s+=el(x+2,y+r_*.34,r_*1.05,r_*.42,J8,op=.55)+el(x,y,r_,r_*.44,t)+el(x,y,r_*.62,r_*.25,'none',J3,max(1.4,r_*.12))
    s+=au(X,Y,k,homme(-28,4))
    s+=''.join(branche(P_,R,NR,J3) for P_ in ((-30,-60,70,110,60,330),(60,-60,190,60,230,210),(-40,30,30,230,10,470)))
    return s
# ------------------------------------------------ 3a : seul entre les troncs, noirs et droits comme des barreaux
TR=((-14,74,1),(118,58,0),(236,80,1),(352,44,0),(470,62,1),(588,36,0),(806,46,0),(922,70,1),(1034,54,0),(1108,60,1))
HZ3=770
def tronc(x,w,R):
    """Un tronc noir, à peine penché, qui sort de l'image par le haut ; son pied s'évase dans l'herbe."""
    d=R.uniform(-16,16); b=HZ3+70+w*1.5; o=S([(x+d-w*.34,-60,1),(x+d+w*.34,-60,1),(x+w*.40+d*.4,b*.45),(x+w*.44,b-90),(x+w*.62,b-22),(x+w*.98,b+10,1),(x-w*.98,b+10,1),(x-w*.62,b-22),(x-w*.44,b-90),(x-w*.38+d*.4,b*.45)],J8)
    return o,b
def p3():
    R=random.Random(21); s=ciel_(SX,SY,SR)+nuages(((250,300,380),(960,560,300)))+oiseaux(((640,300,.9),(700,250,.7)))
    s+=toits(range(-20,1120,64),HZ3-58,(14,48),64,RD,R)+fleche(300,HZ3-58,190,10,RD)+bloc(-20,HZ3-60,1140,70,RS,a=0)+''.join(trait(R.uniform(-20,1000),HZ3-52+i*4,R.uniform(80,1100),HZ3-52+i*4,2.6,(J8,J1,RD)[i%3],R) for i in range(14))
    # la clairière : la terre rouge, la lumière du soleil couchée dessus
    s+=D([(-20,HZ3),(1100,HZ3),(1100,1400),(-20,1400)],RS)+D([(SX-150,HZ3),(SX+150,HZ3),(900,1400),(180,1400)],RD)
    # les ombres des troncs viennent vers nous, en éventail
    fu=lambda x,y: x+(x-SX)*(y-HZ3)/430
    T_=[(x,w)+tronc(x,w,R) for x,w,_ in TR]
    for x,w,o,b in T_: s+=D([(x-w*.5,b-4),(x+w*.5,b-4),(fu(x+w*.62,1400)+0,1400),(fu(x-w*.62,1400),1400)],J8,.9)
    for i in range(120): y=HZ3+20+610*R.random(); x=R.uniform(-20,1100); u=(y-HZ3)/600; s+=trait(x,y,x+R.uniform(20,90)*(.5+u),y+R.uniform(-3,3),2+3*u,R.choice((J8,RD,RS,J2 if abs(x-SX+u*150)<120 else RD)),R)
    # quelques feuilles tombées, de l'ocre et de l'ivoire dans la lumière
    for i in range(46): u=R.random(); y=HZ3+30+560*u; x=mix(SX,560,u)+R.gauss(0,.4)*(150+240*u); k=.5+u; s+=g(f'translate({x:.0f} {y:.0f}) rotate({R.uniform(-40,40):.0f}) scale({k:.2f})',S([(-15,0,1),(-4,-5),(15,0,1),(-4,5)],R.choice((J1,J2,J0))))
    # lui, de dos, tout petit, dans le seul jour entre les troncs
    s+=au(700,926,1.62,ombre(0,30,vers=(-.12,-1),long=1.55,cycle=.05,m=.8,op=.85)+homme(0,8,cycle=.05,m=.8))
    for x,w,o,b in sorted(T_,key=lambda q:q[3]): s+=o
    # les branches : le saule du 4 est déjà là
    for x,w,o,b in T_[1:-1:2]: s+=S([(x-6,150,1),(x+60,70),(x+150,20),(x+190,-30,1),(x+150,-30,1),(x+70,40),(x-2,110,1)],J8)
    s+=''.join(branche(P_,R,NR,J3) for P_ in ((-30,-60,60,150,40,430),(60,-60,170,90,190,300),(180,-60,290,40,300,210),(860,-60,960,60,970,260),(1010,-60,1060,110,1040,360),(400,-60,470,10,480,120)))
    ry=lambda x: HZ3+90+(abs(x-SX)/9); s+=herbes(ry,[R.uniform(-10,560) for _ in range(60)]+[R.uniform(830,1090) for _ in range(34)],R,22,64)
    return s+S([(-20,1300,1),(160,1296),(330,1350),(420,1420,1),(-20,1420,1)],J8)+herbes(lambda x: float(np.interp(x,[-20,160,330,420],[1300,1296,1350,1420])),[R.uniform(-10,370) for _ in range(44)],R,30,120)
# ------------------------------------------------ 3b : il traverse le fleuve tout seul, vers la prison
def p4b():
    R=random.Random(17); hz=640; s=ciel_(SX,SY,SR)+nuages(((220,210,420),(960,150,280),(260,440,300)))+oiseaux(((360,290,1.),(450,240,.8),(290,350,.7)))
    s+=toits(range(-20,1120,58),hz-6,(8,36),58,RD,R)
    # la prison : un long mur bas et noir sur l'autre rive, une seule porte allumée, dans le chemin du soleil
    s+=D([(400,hz+14),(414,hz-62),(1010,hz-62),(1024,hz+14)],J8)+bloc(404,hz-70,616,12,J8,a=0)+bloc(520,hz-104,120,44,J8,a=0)+bloc(784,hz-104,120,44,J8,a=0)
    s+=''.join(bloc(x,hz-42,12,18,J4,a=0)+bloc(x+5,hz-42,2.6,18,J8,a=0) for x in (446,486,526,566,606,820,860,900,940,980))+p(f'M694 {hz+12}V{hz-26}A18 18 0 0 1 730 {hz-26}V{hz+12}Z',J0)
    s+=bloc(-20,hz,1140,16,J8,a=0)+tr(f'M-20 {hz+15}H1100',J3,3)+eau(hz+14,SX,150,R,44)
    # la barque, et lui debout, de dos ; son sillage vient jusqu'à nous
    x,y=640,1010
    for sg in (-1,1): s+=''.join(S([(a-w,b+w*.16*-sg,1),(a,b-3-i*.5),(a+w,b-w*.16*-sg*-1 if 0 else b+w*.16*sg,1),(a,b+3+i*.5)],J1 if i%3 else J0) for i in range(8) for a,b,w in ((x+sg*(104+i*24),y+42+i*40,34+i*7),))
    s+=''.join(trait(x-w,y+34+i*19,x+w,y+34+i*19,6,J8,R) for i,w in enumerate((92,70,84,54,40)))
    s+=au(x,y+4,1.75,homme(0,8))+S([(x-112,y-34,1),(x-60,y-16),(x,y-10),(x+60,y-16),(x+112,y-34,1),(x+84,y+22),(x+40,y+38),(x-40,y+38),(x-84,y+22)],J8)+tr(f'M{x-108} {y-32}Q{x} {y+6} {x+108} {y-32}',J3,3.4)
    return s+''.join(branche(P_,R,NR,J3) for P_ in ((-30,-60,50,120,30,340),(50,-60,170,50,200,200)))
D0=O(SX,SY,SR+2); D1=O(SX,SY,418)
LU={1:(D0+O(566,1204,392,112)+S([(1140,-40,1),(750,-40,1),(762,120),(810,330),(890,520),(960,640,1),(1140,640,1)],'#000000')+S([(1140,640,1),(962,640,1),(930,760),(904,930),(894,1130,1),(1140,1130,1)],'#000000'),Z((150,-20),(930,-20),(930,952),(150,952))+Z((-20,-20),(1100,-20),(1100,1140),(-20,1140))+O(566,1204,460,170)),
    2:(D0+Z((590,690),(834,690),(930,1400),(390,1400)),D1+Z((-20,672),(1100,672),(1100,1400),(-20,1400))),
    3:(D0+Z((SX-150,HZ3),(SX+150,HZ3),(900,1400),(180,1400)),D1+Z((-20,HZ3-60),(1100,HZ3-60),(1100,1400),(-20,1400))),
    4:(D0+Z((590,654),(834,654),(960,1400),(420,1400))+Z((690,590),(734,590),(734,656),(690,656)),D1+Z((-20,640),(1100,640),(1100,1400),(-20,1400)))}
if __name__=='__main__':
    for n in map(int,ARG or (1,2,3,4)): rend_nuit('couchant-'+{3:'3a',4:'3b'}.get(n,str(n)),{1:p1,2:p2,3:p3,4:p4b}[n](),*LU[n])
