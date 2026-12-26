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
    s+=g('translate(0 -6)',S(B,J3))+S(B,NR)+herbes(ry,[R.uniform(-10,190) for _ in range(34)]+[R.uniform(290,350) for _ in range(12)],R,24,80)
    # le chemin de lumière du soleil : ce sont les pièces
    P=[]
    for i in range(210):
        u=R.random()**.8; y=hz+26+u*650; c_=mix(SX,640,u); w=70+190*u; x=c_+R.gauss(0,.42)*w; P.append((y,x,u,abs(x-c_)/w))
    # le coffre renversé, au bout de la rive : elles en tombent
    for i in range(70): u=R.random(); x=470+u*120+R.gauss(0,12); y=846+u*u*110+R.gauss(0,9); P.append((y,x,.35,.2))
    for y,x,u,e in sorted(P): r_=6+17*u; t=J0 if e<.3 else J1 if e<.6 else J2; s+=el(x+2,y+r_*.34,r_*1.05,r_*.42,J8,op=.55)+el(x,y,r_,r_*.44,t)+el(x,y,r_*.62,r_*.25,'none',J3,max(1.4,r_*.12))
    s+=g('translate(440 838) rotate(19)',D([(-116,-66),(44,-66),(44,8),(-116,8)],J8)+S([(-120,-66,1),(-120,-92),(-104,-108),(30,-108),(48,-92),(48,-66,1)],J8)+tr('M-118 -66H46',J2,4)+''.join(bloc(a,-106,8,112,J4,a=0) for a in (-92,14))+bloc(-46,-76,18,24,J2,a=0)+el(-37,-62,3,4,J8)+D([(44,-58),(52,-58),(52,4),(44,4)],J3))
    s+=au(X,Y,k,homme(-28,4))
    s+=''.join(branche(P_,R,NR,J3) for P_ in ((-30,-60,70,110,60,330),(60,-60,190,60,230,210),(-40,30,30,230,10,470)))
    return s
# ------------------------------------------------ 3 : la patrouille s'en va, il monte tout seul vers la forteresse
def forteresse(x,y,k):
    """La forteresse Pierre-et-Paul, la prison de la ville : de longs murs bas, nus, et une seule flèche très fine."""
    B4=lambda a,b,w,h,t=J8: bloc(x+a*k,y+b*k,w*k,h*k,t,a=0)
    s=D([(x-300*k,y+60*k),(x-276*k,y-74*k),(x+250*k,y-74*k),(x+280*k,y+60*k)],J8)+B4(-284,-80,542,9)+D([(x-330*k,y+70*k),(x-306*k,y-30*k),(x-190*k,y-30*k),(x-170*k,y+70*k)],J8)+D([(x+150*k,y+70*k),(x+168*k,y-30*k),(x+290*k,y-30*k),(x+312*k,y+70*k)],J8)
    s+=B4(-66,-104,132,40)+B4(-30,-190,60,96)+B4(-36,-194,72,8)+S([(x-24*k,y-192*k,1),(x-22*k,y-214*k),(x-10*k,y-228*k),(x+10*k,y-228*k),(x+22*k,y-214*k),(x+24*k,y-192*k,1)],J8)+B4(-10,-254,20,30)+D([(x-9*k,y-252*k),(x,y-452*k),(x+9*k,y-252*k)],J8)+tr(f'M{x} {y-448*k}V{y-474*k}M{x-7*k} {y-464*k}H{x+7*k}',J8,3)
    for a in (-236,-196,-156,-116,96,136,216): s+=B4(a,-46,17,24,J2 if a in (-156,216) else J5)+B4(a+7,-46,3,24)
    d=f'M{x-25*k} {y+34*k}V{y-14*k}A{25*k} {25*k} 0 0 1 {x+25*k} {y-14*k}V{y+34*k}Z'; return s+p(d,J0)+D([(x+27*k,y-10*k),(x+50*k,y+2*k),(x+50*k,y+46*k),(x+27*k,y+34*k)],RS)
CH=[(712,664,20),(714,700,24),(694,748,31),(650,802,44),(612,862,64),(610,932,86),(640,1012,110),(650,1112,140),(600,1232,182),(500,1400,245)]
def chemin_(L,t,dx=0,q=1.):
    n=40; from marche import lissage
    c=lissage([(a,b) for a,b,_ in L],10,ferme=False) if 0 else None
    I=np.linspace(0,len(L)-1,140); K=np.arange(len(L)); f=lambda j: np.array([spl(K,[l[j] for l in L],i) for i in I]); x,y,w=f(0),f(1),f(2); return D([(a-d*q+dx,b) for a,b,d in zip(x,y,w)]+[(a+d*q+dx,b) for a,b,d in zip(x[::-1],y[::-1],w[::-1])],t)
def spl(K,V,t):
    i=min(len(V)-2,int(t)); u=t-i; a,b,c_,d=V[max(0,i-1)],V[i],V[i+1],V[min(len(V)-1,i+2)]; return .5*(2*b+(c_-a)*u+(2*a-5*b+4*c_-d)*u*u+(3*b-a-3*c_+d)*u**3)
def soldat3(x,y,k,cyc):
    """Un homme de la patrouille : képi, fusil à l'épaule."""
    kep=S([(-9.6,-133,1),(-10,-146),(-6,-148.6),(7,-146),(9,-133,1)],J8)+S([(-18.5,-129,1),(-8,-134,1),(-8,-130,1),(-17.5,-126.4,1)],J8); return au(x,y,k,tr('M9 -70L20 -176',J8,3.4)+homme(-90,4,cycle=cyc,m=.9)+kep)
def p3():
    R=random.Random(14); s=ciel_(SX,SY,SR)+nuages(((230,240,430),(960,170,300),(180,470,300)))+oiseaux(((430,300,1.),(520,250,.8),(352,356,.7),(930,470,.8)))
    s+=toits(range(-20,470,56),700,(16,56),56,RD,R)+isaac(170,704,.62,RS,RS,RS)+S([(-20,690,1),(200,700),(420,690),(560,700,1),(560,800,1),(-20,800,1)],RD)+''.join(trait(R.uniform(-20,380),712+i*7,R.uniform(60,470),712+i*7,3,J8 if i%3 else J1,R) for i in range(11))
    # la colline de la forteresse, derrière elle le soleil
    s+=S([(330,860,1),(430,770),(560,690),(640,664),(712,656),(800,660),(910,676),(1010,690),(1110,700,1),(1110,900,1),(330,900,1)],J8)+forteresse(712,640,1.)
    c1=[(-20,812,1),(160,790),(330,800),(520,824),(760,800),(960,812),(1110,850,1),(1110,1420,1),(-20,1420,1)]; s+=g('translate(0 -5)',S(c1,J4))+S(c1,J7)
    c2=[(-20,980,1),(120,930),(280,930),(420,970),(620,1040),(860,1010),(1110,950,1),(1110,1420,1),(-20,1420,1)]; s+=g('translate(0 -5)',S(c2,J4))+S(c2,J8)
    # le chemin, clair comme le soleil ; un second s'en va vers la gauche
    s+=chemin_([(600,842,20),(500,838,17),(360,826,15),(200,814,13),(-60,822,12)],J4)+chemin_(CH,J4)+chemin_([(a,b,w*.78*(1-i/8)) for i,(a,b,w) in enumerate(CH[:9])],J3)+chemin_([(a,b,w*.78*(1-i/5)) for i,(a,b,w) in enumerate(CH[:6])],J1)
    for i in range(150):
        u=R.uniform(3.4,8.8); x,y,w=[spl(None,[l[j] for l in CH],u) for j in (0,1,2)]; a=x+R.uniform(-.9,.9)*w; h=w*R.uniform(.12,.3); s+=trait(a-h,y,a+h,y+R.uniform(-2,2),1.5+w*.022,J6 if R.random()<.7 else J2,R)
    for x,y,k,h in ((986,800,1.,250),(1040,830,1.3,330),(1100,900,1.5,360)): s+=S([(x-7*k,y+20,1),(x-3*k,y-h*.5),(x,y-h),(x+3*k,y-h*.5),(x+8*k,y+20,1)],J8)+''.join(S([(x,y-h*q,1),(x+sg*34*k*(1.25-q),y-h*q+4),(x+sg*62*k*(1.25-q),y-h*q+30,1),(x+sg*24*k*(1.25-q),y-h*q+26),(x,y-h*q+18,1)],J8) for q in (.35,.47,.58,.68,.78,.87,.95) for sg in (-1,1))
    s+=''.join(soldat3(392-i*74,806-i*1.5+(i%2)*3,1.12,(.08+.23*i)%1) for i in range(5))
    ry=lambda x: float(np.interp(x,[-20,120,280,420,620,860,1110],[980,930,930,970,1040,1010,950])); s+=herbes(ry,[R.uniform(-10,90) for _ in range(20)]+[R.uniform(800,1090) for _ in range(46)],R,20,70)
    # lui, tout seul, de dos, son ombre vers nous
    s+=au(628,1078,1.6,ombre(0,30,vers=(-.25,-1),long=1.25,cycle=.05,m=.8,op=.8)+homme(0,8,cycle=.05,m=.8))
    ry2=lambda x: 1390.; s+=S([(-20,1250,1),(120,1262),(260,1330),(330,1420,1),(-20,1420,1)],J8)+S([(1110,1200,1),(980,1240),(860,1330),(800,1420,1),(1110,1420,1)],J8)
    return s+herbes(lambda x: float(np.interp(x,[-20,120,260,330],[1250,1262,1330,1420])),[R.uniform(-10,290) for _ in range(40)],R,30,110)+herbes(lambda x: float(np.interp(x,[800,860,980,1110],[1420,1330,1240,1200])),[R.uniform(840,1090) for _ in range(40)],R,30,110)
D0=O(SX,SY,SR+2); D1=O(SX,SY,418)
LU={1:(D0+O(566,1204,392,112)+S([(1140,-40,1),(750,-40,1),(762,120),(810,330),(890,520),(960,640,1),(1140,640,1)],'#000000')+S([(1140,640,1),(962,640,1),(930,760),(904,930),(894,1130,1),(1140,1130,1)],'#000000'),Z((150,-20),(930,-20),(930,952),(150,952))+Z((-20,-20),(1100,-20),(1100,1140),(-20,1140))+O(566,1204,460,170)),
    2:(D0+Z((590,690),(834,690),(930,1400),(390,1400)),D1+Z((-20,640),(1100,640),(1100,1400),(-20,1400))),
    3:(D0+chemin_(CH,BL)+Z((670,560),(754,560),(754,700),(670,700)),D1+Z((-20,640),(1100,640),(1100,1400),(-20,1400)))}
if __name__=='__main__':
    for n in map(int,ARG or (1,2,3)): rend_nuit(f'couchant-{n}',globals()[f'p{n}'](),*LU[n])
