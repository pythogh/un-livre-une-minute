"""Nouvelles images fixes (26 décembre, 19 h 30) d'après les idées de la vidéo en ligne, dans le style des plans 1 à 4 : 7, 8, 12, 13, 14, 15, 16, 20, 22, 31.
    python3 acte2.py [numéros]     → acte2-NN.jpg ; sans numéro : toutes, et la feuille acte2.jpg"""
import sys; ARG=[a for a in sys.argv[1:]] if __name__=='__main__' else []; sys.argv=['x']
from plan2 import *
from rouble import chapeau_n, piece
from femmes import lizaveta_, juge_
from couchant import nuages
from scipy.interpolate import PchipInterpolator as _P
PL=((0,0),(1080,0),(1080,1360),(0,1360)); TOUT=Z(*PL)
def murT(x0,y0,x1,y1,c,t,pas=92,k=1.5,dx=0):
    """Le papier à tulipes de l'épisode."""
    s=bloc(x0,y0,x1-x0,y1-y0,c,a=0); j=0; y=y0+pas*.6
    while y<y1+20:
        x=x0+dx+(pas*.5 if j%2 else 0)+10
        while x<x1+20: s+=tulipe(x,y,k,t); x+=pas
        y+=pas*.92; j+=1
    return clip(rect(x0,y0,x1,y1),s)
def planches(y0,vx,vy,c,n=22,ec=150,t=J8,seed=3):
    R=random.Random(seed); s=bloc(-20,y0,1120,1400-y0,c,a=0)
    for i in range(-n,n): x1=vx+i*ec; k=(y0-vy)/(1400-vy); x0=vx+(x1-vx)*k; s+=tr(f'M{x0:.0f} {y0}L{x1:.0f} 1400',t,3.4); u=R.uniform(.2,.9); s+=trait(mix(x0,x1,u)+20,mix(y0,1400,u),mix(x0,x1,u+.08)+22,mix(y0,1400,u+.08),3,t,R)
    return s
def lampe(x,y,k=1.):
    """Une petite lampe à pétrole : le pied, le réservoir, le verre, la flamme."""
    q=lambda P: [(x+a*k,y+b*k,*r) for a,b,*r in P]
    return S(q([(-34,0,1),(34,0,1),(26,-10),(9,-18),(7,-34),(-7,-34),(-9,-18),(-26,-10)]),J8)+S(q([(-30,-52),(0,-74),(30,-52),(24,-34),(0,-28),(-24,-34)]),J8)+bloc(x-13*k,y-84*k,26*k,14*k,J2,a=0)+S(q([(-13,-84,1),(-22,-112),(-13,-146),(-11,-176,1),(11,-176,1),(13,-146),(22,-112),(13,-84,1)]),J1,.55)+S(q([(0,-146,1),(9,-118),(7,-98),(0,-92),(-7,-98),(-9,-118)]),J0)
def livres(x,y,L):
    s=''
    for w,h,c,d in L: y-=h; s+=bloc(x+d,y,w,h-2,c,a=0)+bloc(x+d+10,y+4,7,h-10,J2 if c!=J2 else RS,a=0)+bloc(x+d+w-13,y+3,13,h-8,J0,a=0)
    return s
# ------------------------------------------------ 7 : lui, tout petit ; son ombre, immense, porte le chapeau
OMB='#5b3a1c'
def p7():
    XO,KO=668.,12.4; YO=300+138*KO; s=murT(-20,-20,1100,1140,J2,J3,96,1.7)
    s+=S([(-20,-20,1),(760,-20,1),(-20,560,1)],J7)+tr('M768 -20L-20 566',J5,10)                       # le toit en pente
    o=p(tete(XO,YO,KO),OMB)+re.sub(J8,OMB,chapeau_n(XO-.6*KO,YO-127.2*KO,KO,-2,fil=J3))            # l'ombre et le chapeau : un seul bloc, d'aplomb sur le crâne
    s+=g('scale(1)',o,.80)
    s+=bloc(-20,1128,1140,300,J6,a=0)+bloc(-20,1128,1140,9,J2,a=0)+''.join(trait(x,1170+i*46,x+260,1172+i*46,3,J8,random.Random(i)) for i,x in enumerate((60,420,200,640)))
    s+=au(318,1128+62*2.7,2.7,clip(rect(-60,-160,60,-62),homme(-90,5,torse=40,tete=14)))
    s+=lampe(128,1130,1.05)+livres(560,1130,((190,26,RS,0),(160,22,J6,12),(176,24,RD,4)))+D([(196,1118),(286,1118),(300,1129),(186,1129)],J0)
    return s,Z((-20,560),(560,146),(1100,330),(1100,1128),(-20,1128))+O(150,1000,900),TOUT
# ------------------------------------------------ 8 : sa fenêtre à elle ; les autres s'éteignent
def fenetre_ext(x,y,w,h,vit,o=1):
    s=bloc(x-26,y-26,w+52,h+52,J7,a=0)+bloc(x-46,y-54,w+92,30,J6,a=0)+bloc(x-52,y-60,w+104,9,J5,a=0)+vit
    s+=bloc(x+w*.70,y,11,h,J8,a=0)+bloc(x,y+h*.24,w,11,J8,a=0)+tr(f'M{x} {y}h{w}v{h}h{-w}Z',J8,12)+bloc(x-52,y+h+8,w+104,26,J5,a=0)+bloc(x-44,y+h+34,w+88,14,J8,a=0); return s
def p8():
    s=bloc(-20,-20,1140,1420,J6,a=0); R=random.Random(4)
    for y in (108,1172): s+=bloc(-20,y,1140,34,J7,a=0)+bloc(-20,y-7,1140,8,J5,a=0)
    for i in range(60): x,y=R.uniform(-20,1000),R.uniform(150,1160); s+=trait(x,y,x+R.uniform(30,90),y+2,2.4,J7,R)
    X,Y,W,H=324,250,432,640
    for x,y in ((-300,250),(948,250),(-300,1290),(324,1290),(948,1290),(-300,-620),(324,-620),(948,-620)): s+=fenetre_ext(x,y,W,H,bloc(x,y,W,H,J8,a=0)+D([(x+30,y+H),(x+190,y),(x+260,y),(x+100,y+H)],J7,.6))
    v=murT(X,Y,X+W,Y+H,J1,J2,84,1.5)+D([(X,Y),(X+W,Y),(X+W,Y+70),(X,Y+330)],J3,.55)
    v+=au(X+126,Y+128+138*6.3,6.3,usuriere_(90,-34)); s+=fenetre_ext(X,Y,W,H,clip(rect(X,Y,X+W,Y+H),v))
    s+=geranium(X+W-58,Y+H+8,.62,random.Random(5))
    for i,(x,n) in enumerate(((396,7),(446,4),(350,3))):                                    # ses roubles, en piles sur l'appui
        for j in range(n): s+=el(x,Y+H+4-j*9+4,22,6.5,J5)+el(x,Y+H+4-j*9,22,6.5,J2 if j<n-1 else J1)
    fen=Z((X,Y),(X+W,Y),(X+W,Y+H),(X,Y+H)); cl=fen+Z((X-52,Y+H+8),(X+W+52,Y+H+8),(X+W+52,Y+H+34),(X-52,Y+H+34))
    return s,cl,fen+Z((-20,760),(1100,190),(1100,1400),(-20,1400))+O(540,570,470)
# ------------------------------------------------ 12 : l'escalier, dans ses yeux ; son ombre et la hache montent devant lui
VX,VY,FO=560.,640.,1010.
def P3(x,h,z): return VX+FO*x/z,VY-FO*(h-1.62)/z
NM,GI,HA,Z0=13,.30,.165,1.05
def p12():
    lar=1.18; Zf=Z0+NM*GI; Hf=NM*HA; q=lambda *L: [P3(*a) for a in L]; s=''; HP=4.7
    # les murs, le papier, le lambris, la rampe ; le fond, la porte
    s+=bloc(-300,-300,1700,1900,J8,a=0); zf=Zf+1.25
    fond=q((-lar,Hf,zf),(lar,Hf,zf),(lar,HP,zf),(-lar,HP,zf)); s+=D(fond,J5)
    for sg in (-1,1):
        s+=D(q((sg*lar,-1,.55),(sg*lar,Hf-.2,zf),(sg*lar,HP,zf),(sg*lar,HP,.55)),J3 if sg<0 else J4)
        for j in range(9):
            for i in range(17):
                z=.9+i*.27+(.13 if j%2 else 0); h=(z-Z0)/GI*HA+1.35+j*.34
                if h<HP-.1 and .8<z<zf-.05: x_,y_=P3(sg*lar,h,z); k=1.25/z*3.4; s+=g(f'translate({x_:.1f} {y_:.1f}) scale({k*.55:.2f} {k:.2f})',tulipe(0,0,1,J5 if sg<0 else J6))
        b=lambda h0,h1,c: D(q((sg*lar*.995,(.55-Z0)/GI*HA+h0,.55),(sg*lar*.995,Hf+h0,Zf),(sg*lar*.995,Hf+h0,zf),(sg*lar*.995,Hf+h1,zf),(sg*lar*.995,Hf+h1,Zf),(sg*lar*.995,(.55-Z0)/GI*HA+h1,.55)),c)
        s+=b(-.6,.98,J7)+b(.98,1.05,J2)
        for i in range(-1,14): z=Z0+i*GI+.08; h=(z-Z0)/GI*HA; s+=D(q((sg*lar*.99,h+.24,z),(sg*lar*.99,h+.24+.12,z+.2),(sg*lar*.99,h+.86+.12,z+.2),(sg*lar*.99,h+.86,z)),J6)
    # la porte rouge, sur le palier
    s+=D(q((-.52,Hf,zf-.01),(.52,Hf,zf-.01),(.52,Hf+2.12,zf-.01),(-.52,Hf+2.12,zf-.01)),J8)+D(q((-.43,Hf,zf-.02),(.43,Hf,zf-.02),(.43,Hf+2.02,zf-.02),(-.43,Hf+2.02,zf-.02)),RD)
    for h0,h1 in ((.18,.92),(1.06,1.86)): s+=D(q((-.29,Hf+h0,zf-.03),(.29,Hf+h0,zf-.03),(.29,Hf+h1,zf-.03),(-.29,Hf+h1,zf-.03)),RS)
    a=P3(-.72,Hf+1.62,zf-.05); s+=tr(f'M{a[0]-10:.0f} {a[1]-16:.0f}h10v8',J2,3)+S([(a[0]-9,a[1]+8,1),(a[0]-5,a[1]-6),(a[0]+5,a[1]-6),(a[0]+9,a[1]+8,1)],J1)
    # les marches : une contremarche dans l'ombre, un dessus éclairé
    for i in range(NM-1,-1,-1):
        z=Z0+i*GI; h=i*HA
        s+=D(q((-lar,h+HA,z),(lar,h+HA,z),(lar,h+HA,z+GI),(-lar,h+HA,z+GI)),J2)+D(q((-lar,h,z),(lar,h,z),(lar,h+HA,z),(-lar,h+HA,z)),J5)
        s+=D(q((-.62,h+HA,z),(.62,h+HA,z),(.62,h+HA,z+GI),(-.62,h+HA,z+GI)),RD)+D(q((-.62,h,z),(.62,h,z),(.62,h+HA,z),(-.62,h+HA,z)),RS)
        s+=D(q((-lar,h+HA-.022,z-.005),(lar,h+HA-.022,z-.005),(lar,h+HA+.002,z-.005),(-lar,h+HA+.002,z-.005)),J1 if i<7 else J2)
    # son ombre, pliée par les marches
    C=points(homme(180,5)); Hc=np.array([(-1.5,-6),(1.5,-6),(1.5,8),(2.5,22),(1.7,35),(3.3,43),(-1.6,44),(-1.5,36),(-.7,22),(-1.5,5),(-5,3.3),(-5,-3.3),(2.4,-3.7),(7,-4.4),(11.6,-7),(14.9,-10.4),(17.3,0),(14.6,12.2),(11.2,7.4),(6.6,4.2),(2.2,3.6)])
    def ombre12(P,op=.86,tete_=0):
        P=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],1600); X=np.interp(u,d,P[:,0]); Y=np.interp(u,d,P[:,1]); o=[]
        for x,y in zip(X,Y):
            l=-y*.0235+.02; n=GI+HA; i=math.floor(l/n); r=l-i*n                                    # le long du profil : d'abord la contremarche, puis le dessus
            h,z=(i*HA+r,Z0+i*GI) if r<HA else ((i+1)*HA,Z0+i*GI+r-HA)
            if y<-100 and tete_: e=min(1,(-100-y)/8); h,z=mix(h,(l/n+.42)*HA,e),mix(z,Z0+(l/n+.05)*GI,e)          # la tête reste d'un seul morceau
            o.append(P3(x*.0150+.02,h,max(.62,z)))
        return p('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in o)+'Z',J8,op=op)
    a=math.radians(-58); Hp=Hc*1.05; Hp=np.c_[Hp[:,0]*math.cos(a)-Hp[:,1]*math.sin(a),Hp[:,0]*math.sin(a)+Hp[:,1]*math.cos(a)]*[-1,1]; Hp=Hp+[40,-78]
    s+=ombre12(C,tete_=1)+ombre12(Hp)
    s=g('rotate(-5 560 700) translate(560 700) scale(1.09) translate(-560 -700)',s); rot=lambda P: g('rotate(-5 560 700) translate(560 700) scale(1.09) translate(-560 -700)',Z(*P))
    # la lumière vient de derrière nous, en biais
    cl=rot(q((-.95,-.6,.62),(.80,-.6,.62),(.62,Hf+.02,Zf),(-.62,Hf+.02,Zf)))+rot(q((-.46,Hf,zf),(.46,Hf,zf),(.46,Hf+1.35,zf),(-.46,Hf+1.05,zf)))
    de=rot(q((-lar,-1,.55),(lar,-1,.55),(lar,Hf,Zf),(lar,Hf+1.6,zf),(-lar,Hf+2.6,zf),(-lar,Hf+1.6,Zf),(-lar,1.9,.55)))
    return s,cl,de
# ------------------------------------------------ 13, 14 : la même porte qu'aux plans 17 et 18, à la même place
def porte_(x0,y0,x1,y1,c=RD,c2=RS):
    w,h=x1-x0,y1-y0; s=bloc(x0-30,y0-30,w+60,h+30,J8,a=0)+tr(f'M{x0-30} {y1}V{y0-30}H{x1+30}V{y1}',J3,5)+bloc(x0,y0,w,h,c,a=0)
    for a,b in ((.06,.42),(.50,.94)): s+=bloc(x0+w*.14,y0+h*a,w*.72,h*(b-a),J8,a=0)+bloc(x0+w*.14+5,y0+h*a+6,w*.72-5,h*(b-a)-6,c2,a=0)
    return s
def cloche(x,y,k,a=0):
    """Une vraie petite cloche de porte : l'équerre au mur, le ressort, la jupe de bronze, le battant, le cordon."""
    q=lambda P: [(u*k,v*k,*r) for u,v,*r in P]
    b=S(q([(-7,0,1),(7,0,1),(17,9),(23,30),(27,58),(40,80,1),(-40,80,1),(-27,58),(-23,30),(-17,9)]),J1)+S(q([(7,0,1),(17,9),(23,30),(27,58),(40,80,1),(14,80,1),(10,50),(8,20)]),J3)+S(q([(-14,12),(-18,34),(-21,58),(-14,58),(-11,34),(-8,12)]),J0)
    b+=S(q([(-42,79,1),(42,79,1),(38,88),(0,92),(-38,88)]),J8)+el(0,94*k,9*k,9*k,J2)+tr(f'M{-29*k} {60*k}Q0 {66*k} {29*k} {60*k}',J5,3*k)
    s=bloc(x-88*k,y-74*k,16*k,64*k,J8,a=0)+p(f'M{x-80*k} {y-50*k}H{x-20*k}Q{x} {y-50*k} {x} {y-26*k}V{y-8*k}','none',J2,6*k)+p(f'M{x-80*k} {y-20*k}Q{x-52*k} {y-22*k} {x-40*k} {y-48*k}','none',J2,4*k)
    return s+g(f'translate({x} {y-8*k}) rotate({a})',b)+tr(f'M{x} {y+92*k}q{4*k} {60*k} {-2*k} {170*k}',RD,5*k)+el(x-2*k,y+270*k,7*k,14*k,RD)
def palier(): return murT(-20,-20,1100,700,J3,J5,92,1.55)+bloc(-20,640,1140,232,J7,a=0)+bloc(-20,632,1140,13,J2,a=0)+''.join(bloc(x,672,118,168,J8,a=0)+bloc(x+5,678,113,162,J6,a=0) for x in range(-90,1100,150))+bloc(-20,856,1140,18,J8,a=0)+planches(872,540,560,J6)
DR=(408,248,671,872)
def p13():
    s=palier()+porte_(*DR)+el(640,575,9,9,J2)+cloche(256,372,1.35,9)
    for r in (86,112): s+=''.join(tr(f'M{256+sg*r} {372+sg*0+18}q{sg*16} 34 0 68',J1,3.4) for sg in (-1,1))
    o=au(600,1546,7.2,homme(0)+g('translate(27 -58) rotate(34) scale(1.2 1.2)',re.sub(J0+'|'+J3,J8,hache())))      # l'ombre de lui et de la hache, sur la porte
    s+=g('scale(1)',clip(rect(-20,-20,1100,1400),o),.80)
    lum=Z((-20,250),(1100,-60),(1100,1400),(-20,1400)); return s,Z((90,300),(850,96),(850,872),(1010,1400),(-60,1400),(90,872)),lum
def p14():
    X0,Y0,X1,Y1=286,96,800,1232; F=474; s=murT(-20,-20,1100,900,J3,J5,150,2.5)+bloc(-20,810,1140,430,J7,a=0)+bloc(-20,800,1140,18,J2,a=0)+planches(1232,540,700,J6)
    s+=bloc(X0-44,Y0-44,X1-X0+88,Y1-Y0+44,J8,a=0)+tr(f'M{X0-44} {Y1}V{Y0-44}H{X1+44}V{Y1}',J3,7)
    v=murT(X0,Y0,X1,Y1,J0,J2,112,1.9)+au(444,268+138*5.9,5.9,usuriere_(-90,34))+D([(322,1030),(520,1030),(520,1236),(296,1236),(313,1090)],J8); s+=clip(rect(X0,Y0,X1,Y1),v)
    e=22; q=lambda u,w: (mix(X1,F,u),mix(Y0,Y1,w)+(e*u*(1-2*w)))                                  # le battant s'ouvre vers l'intérieur
    P=lambda a,b,c,d,t: D([q(a,b),q(c,b),q(c,d),q(a,d)],t); s+=P(0,0,1,1,RD)+''.join(P(.15,b,.85,d,J8)+P(.165,b+.007,.84,d,RS) for b,d in ((.05,.42),(.50,.95)))
    s+=D([q(1,0),(F-20,q(1,0)[1]-3),(F-20,q(1,1)[1]+3),q(1,1)],J3)+el(F+42,700,17,17,J2)+el(F+42,700,17,17,'none',J8,4)
    # la chaîne : de vrais maillons, un de face, un de profil
    A,B=(X0-22,560),(F+46,540); s+=''.join(bloc(x-19,y-30,38,60,J2,a=4)+el(x,y-18,4,4,J8)+el(x,y+18,4,4,J8) for x,y in (A,B)); n=15; L=[(mix(A[0],B[0],i/n),mix(A[1],B[1],i/n)+92*4*(i/n)*(1-i/n)) for i in range(n+1)]
    for i in range(n):
        (x,y),(x2,y2)=L[i],L[i+1]; a=math.degrees(math.atan2(y2-y,x2-x)); l=math.hypot(x2-x,y2-y); s+=en_o((x+x2)/2,(y+y2)/2,a,l*.74,8.6 if i%2 else 2.2)
    fan=[(X0,Y1),(F-20,Y1),(470,1400),(60,1400)]; s+=D(fan,J1)
    return s,Z((X0,Y0),(F,Y0),(F,Y1),(X0,Y1))+Z(*fan)+Z((A[0]-20,A[1]-32),(A[0]+22,A[1]-32),(A[0]+22,A[1]+32),(A[0]-20,A[1]+32)),Z((-20,560),(1100,250),(1100,1400),(-20,1400))
def en_o(x,y,a,l,h): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f})',el(0,0,l+3.4,h+3.4,'none',J8,9)+el(0,0,l+3.4,h+3.4,'none',J1,4.6) if h>5 else S([(-l-5,-4),(l+5,-4),(l+8,0),(l+5,4),(-l-5,4),(-l-8,0)],J8)+S([(-l-3,-2),(l+3,-2),(l+3,1.6),(-l-3,1.6)],J2))
# ------------------------------------------------ 15 : sur le mur, l'ombre de la hache ; l'écharpe tombe
def echarpe_(x,y,k,a): return g(f'translate({x} {y}) rotate({a}) scale({k})',S([(-60,-14,1),(-20,-30),(24,-12),(66,-34,1),(74,0),(40,18),(52,64,1),(16,58),(4,20),(-30,16),(-66,34,1),(-72,8)],RD)+S([(-20,-30),(24,-12),(40,18),(4,20),(-30,16),(-6,-4)],RS))
def p15():
    s=murT(-20,-20,1100,1140,J2,J3,96,1.7)+bloc(-20,1120,1140,26,J8,a=0)+bloc(-20,1112,1140,10,J1,a=0)+planches(1146,540,900,RD,ec=190,t=J8)
    o=g('translate(740 640) rotate(-118) scale(-20.5 20.5)',re.sub(J0+'|'+J3,J8,hache())); s+=g('scale(1)',re.sub(J8,OMB,o),.86)
    s+=echarpe_(300,1010,1.35,-24)
    for x,y,r,w,f,a in ((520,985,40,.62,1,-14),(640,1058,34,.30,0,20),(196,860,30,.78,1,30)): s+=g(f'rotate({a} {x} {y})',piece(f,x,y,r,w))
    return s,Z((-20,470),(1100,60),(1100,1400),(-20,1400)),TOUT
# ------------------------------------------------ 16 : la vraie hache, dans le plancher
def p16():
    R=random.Random(6); s=bloc(-20,-20,1140,1420,RD,a=0)
    for i in range(-3,14): x=i*118; s+=tr(f'M{x} -20L{x-250} 1400',J8,5); [None for _ in [0]]; s+=''.join(trait(x+R.uniform(20,96)-250*(y/1400),y,x+R.uniform(20,96)-250*(y/1400)-14,y+R.uniform(50,150),3.2,RS,R) for y in [R.uniform(0,1250) for _ in range(5)])
    F=[(560,770,1),(520,850,1),(566,905,1),(486,1000,1),(530,1070,1),(430,1200,1),(450,1270,1),(360,1420,1),(470,1420,1),(548,1290,1),(530,1220,1),(610,1090,1),(574,1010,1),(640,920,1),(600,860,1),(640,775,1)]
    s+=T_(-7,-3,S(F,J2))+S(F,J8)
    for P in ([(520,985,1),(420,960,1),(370,1000,1),(250,985,1),(372,1024,1),(430,990,1),(500,1012,1)],[(610,1085,1),(700,1060,1),(760,1110,1),(890,1090,1),(766,1138,1),(700,1090,1),(600,1118,1)],[(610,850,1),(720,800,1),(790,822,1),(720,828,1),(640,884,1)]): s+=T_(-4,-2,S(P,J2))+S(P,J8)
    s+=g('translate(700 330) rotate(62) scale(26 26)',hache())
    for x,y,a,l in ((470,720,-40,60),(700,740,30,74),(400,800,-70,44),(760,860,60,50),(520,690,-12,38)): s+=g(f'translate({x} {y}) rotate({a})',S([(0,0,1),(l*.5,-7),(l,0,1),(l*.5,6)],J1))
    return s,Z((-20,760),(1100,330),(1100,980),(-20,1400)),TOUT
# ------------------------------------------------ 20 : le butin sous la pierre
def p20():
    R=random.Random(8); s=bloc(-20,-20,1140,1420,J8,a=0); cx=560; A=f'M250 960V470A310 330 0 0 1 870 470V960Z'
    v=bloc(200,100,720,900,J1,a=0)+el(560,372,150,150,RD)+tr('M414 366a150 150 0 1 0 300 0a150 150 0 1 0 -300 0',J8,4)
    for x,y,w,c in ((226,250,190,J3),(700,230,190,J3),(410,452,296,J4)):
        v+=bloc(x,y,w,760-y+60,c,a=0)+bloc(x-8,y-12,w+16,16,J8,a=0); n=max(2,w//62)
        for i in range(n):
            for j in range(9): a=x+(i+.5)*w/n-13; b=y+34+j*66; v+=bloc(a,b,26,40,J8,a=0) if b<740 else ''
    v+=D([(396,452),(430,404),(686,404),(720,452)],J8)+bloc(600,372,26,40,J8,a=0)
    v+=bloc(200,770,720,230,J5,a=0)
    s+=clip(A,v); PV=[]
    for j in range(10):                                                                         # les pavés, du porche jusqu'à nous
        y0=770+j*j*5.2+j*14; y1=770+(j+1)**2*5.2+(j+1)*14; f=(y0-560)/210
        for i in range(-7,8): w=88*f; x=560+(i+(.5 if j%2 else 0))*w; PV.append((x-w*.46,y0+2,x+w*.46,y1-3))
    s+=''.join(S([(a+4,b+3),((a+c)/2,b),(c-4,b+4),(c,(b+d)/2),(c-5,d-3),((a+c)/2,d),(a+5,d-2),(a,(b+d)/2)],J3 if R.random()<.6 else J4) for a,b,c,d in PV)
    s+=p('M-20 -20H1100V1400H-20Z'+A.replace('V960Z','V1400H250Z').replace('M250 960','M250 1400'),J8).replace('<path ','<path fill-rule="evenodd" ')+tr('M236 1400V470A324 344 0 0 1 884 470V1400',J4,6)
    # la pièce, à demi prise sous la pierre
    s+=el(556,1262,330,30,J8,op=.8)+g('rotate(-24 330 1150)',piece(1,330,1150,110))
    q=[(330,1240),(306,1050),(420,872),(640,816),(800,900),(850,1080),(812,1262)]; s+=D(q,J8)
    s+=D([(420,872),(640,816),(800,900),(566,968)],J2)+D([(420,872),(566,968),(520,1250),(336,1240),(312,1050)],J5)+D([(566,968),(800,900),(850,1080),(812,1262),(520,1250)],J7)+tr('M420 872L566 968L800 900M566 968L520 1250',J8,4)
    for i in range(12): a=R.uniform(0,1); s+=trait(mix(450,760,a),mix(880,900,a)-R.uniform(-20,30),mix(450,760,a)+40,mix(880,900,a)-R.uniform(-20,30)+4,3,J3,R)
    s+=S([(-20,1268,1),(240,1262),(560,1280),(880,1262),(1100,1270,1),(1100,1420,1),(-20,1420,1)],J8)+herbes(lambda x:1272,[R.uniform(230,330) for _ in range(12)]+[R.uniform(780,900) for _ in range(18)]+[R.uniform(360,760) for _ in range(12)],R,30,96)
    return s,clip(A,Z((200,100),(920,100),(920,770),(200,770)))+Z((470,770),(800,770),(850,1080),(640,816),(420,872),(306,1050),(330,1240),(206,1290))+O(330,1150,112)+p(poly([(330,1240),(306,1050),(420,872),(640,816),(800,900),(850,1080),(812,1262)]),NN)+Z((420,872),(640,816),(800,900),(566,968)),Z((236,120),(884,120),(884,1400),(236,1400))
# ------------------------------------------------ 22, 23 : le juge, énorme ; lui, tout petit, sur sa chaise, devant la porte ouverte
JUGE=[(-20,150,1),(110,132),(250,150),(348,214),(398,300),(414,392),(408,440),(424,470),(462,520),(470,546),(440,562),(424,570),(434,594),(452,612),(438,626),(446,648),(430,664),(420,690),(428,730),(404,772),(350,792),(330,806),(372,850),(396,900),(380,952),(432,1010),(560,1110),(640,1240),(668,1420,1),(-20,1420,1)]
def p22():
    s=murT(-20,-20,1100,1130,J1,J2,104,1.8)+bloc(-20,1112,1140,20,J8,a=0)+planches(1130,850,900,J5,ec=170)
    X0,Y0,X1,Y1=736,716,934,1130; s+=bloc(X0-26,Y0-26,X1-X0+52,Y1-Y0+26,RD,a=0)+tr(f'M{X0-26} {Y1}V{Y0-26}H{X1+26}V{Y1}',J8,4)+bloc(X0,Y0,X1-X0,Y1-Y0,J0,a=0)
    s+=D([(X1,Y0),(X1+92,Y0-34),(X1+92,Y1+44),(X1,Y1)],RS)+D([(X1+84,Y0-32),(X1+94,Y0-35),(X1+94,Y1+45),(X1+84,Y1+41)],J3)+el(X1+72,936,6,6,J2)
    fan=[(X0,Y1),(X1,Y1),(X1+30,1400),(X0-330,1400)]; s+=D(fan,J1)
    k=1.62; ch=lambda x,y: bloc(x-20,y-80,6,80,J8,a=0)+bloc(x-46,y-138,7,138,J8,a=0)+bloc(x-48,y-56,34,6,J8,a=0)
    s+=D([(808,Y1),(872,Y1),(800,1400),(640,1400)],J5,.85)+bloc(830,Y1-51,64,7,J8,a=0)+bloc(833,Y1-46,6,48,J8,a=0)+bloc(886,Y1-46,6,48,J8,a=0)+bloc(886,Y1-140,7,142,J8,a=0)+bloc(880,Y1-140,14,7,J8,a=0)+au(826,Y1,k,homme(-90,4,pose='assis'))
    s+=S(JUGE,J8)
    s+=g('rotate(-14 440 604)',bloc(436,598,96,12,J0,a=2)+bloc(526,598,14,12,RD,a=2))
    F=[(536,574),(560,520),(530,470),(560,410),(604,350),(580,280),(610,200),(660,130),(650,40),(690,-40)]; w=[5,8,11,13,15,18,20,24,28,32]
    G_=[(x-a,y,1) if i==0 else (x-a,y) for i,((x,y),a) in enumerate(zip(F,w))]+[(x+a,y) for (x,y),a in list(zip(F,w))[::-1]]; s+=S(G_,J0,.92)
    return s,Z((-20,560),(1100,150),(1100,1130),(-20,1130))+Z(*fan)+Z((430,560),(550,560),(550,620),(430,640)),TOUT
# ------------------------------------------------ 31 : la Sibérie, immense
def p31():
    R=random.Random(12); H=430; s=ciel_(372,322,176)+nuages(((760,150,300),(150,96,260),(900,260,220)))+S([(-20,404,1),(200,396),(420,410),(700,398),(1100,406,1),(1100,470,1),(-20,470,1)],RS)
    s+=bloc(-20,H,1140,1000,J0,a=0)
    for a,b,c,d,t in ((560,520,560,610,J1),(720,650,720,760,J1),(980,860,930,1010,J1)): s+=S([(-20,a,1),(300,b+20),(640,c),(1100,d,1),(1100,d+26,1),(700,c+34),(300,b+44),(-20,a+10,1)],t,.75)
    # le camp, minuscule, sur la ligne d'horizon
    s+=''.join(D([(x,H+3),(x,H-17),(x+3,H-23),(x+6,H-17),(x+6,H+3)],J8) for x in range(770,1090,8))+bloc(764,H-10,330,3,J8,a=0)
    x=900; s+=''.join(tr(f'M{x+a} {H}L{x+b} {H-58}',J8,4) for a,b in ((-17,-11),(17,11)))+tr(f'M{x-15} {H-14}L{x+12} {H-44}M{x+15} {H-14}L{x-12} {H-44}',J8,2.4)+bloc(x-17,H-86,34,28,J8,a=0)+D([(x-24,H-84),(x,H-104),(x+24,H-84)],J8)+bloc(x-6,H-79,12,11,RD,a=0)
    for a,h in ((36,40),(62,58),(84,46),(112,66),(140,44),(600,36),(622,50),(648,40)): s+=D([(a-h*.24,H+4),(a,H-h),(a+h*.24,H+4)],J8)
    # leurs traces : une seule grande courbe
    T=[(838,H+8),(960,520),(1010,640),(930,772),(760,872),(560,930)]; t_=np.linspace(0,1,150); Q=np.array(T); u=np.linspace(0,len(T)-1,150); X=_P(range(len(T)),Q[:,0])(u); Y=_P(range(len(T)),Q[:,1])(u)
    for i,(a,b) in enumerate(zip(X,Y)): k=.35+1.35*((b-H)/500); s+=el(a+(3.6*k if i%2 else -3.6*k),b+(1.6*k if i%2 else -1.6*k),3.4*k,1.7*k,J5)
    for x,y,k,f in ((452,962,.46,homme(-90,5,cycle=.05,m=.9)),(546,936,.44,sonia_n())): s+=au(x,y,k,ombre(yaw=-90,vers=(.55,-1),long=1.9,op=.5)+f)
    for i in range(90): a,b=R.uniform(0,1080),R.uniform(40,1340); r=R.uniform(1.4,4.4); s+=el(a,b,r,r,J0 if b<H else J1,op=.9)
    # au premier plan, la forêt noire qu'ils ont quittée
    for a,h,w in ((-10,560,150),(96,420,120),(196,250,84),(1092,470,140),(1004,300,96),(930,180,66)):
        y=1400; s+=''.join(D([(a-w*(.30+.13*j),y-h*(1-.2*(j+1))),(a,y-h*(1.0-.165*j)),(a+w*(.30+.13*j),y-h*(1-.2*(j+1)))],J8) for j in range(5))
    return s,O(372,322,178)+Z((-20,H),(1100,H),(1100,1160),(-20,1290)),TOUT
def sonia_n():
    from femmes import sonia_; return sonia_(-90)
PLANS={7:p7,8:p8,12:p12,13:p13,14:p14,15:p15,16:p16,20:p20,22:p22,31:p31}
def une_(n): cv2.imwrite(f'{SORTIE}/acte2-{n:02d}.jpg',im(PLANS[n]()),[1,94]); return n
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(une_,[int(a) for a in ARG] or list(PLANS)))
    I=[cv2.resize(cv2.imread(f'{SORTIE}/acte2-{n:02d}.jpg'),(540,680),interpolation=cv2.INTER_AREA) for n in PLANS if Path(f'{SORTIE}/acte2-{n:02d}.jpg').exists()]
    while len(I)%5: I.append(np.full_like(I[0],255))
    cv2.imwrite('/tmp/ac.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]))
