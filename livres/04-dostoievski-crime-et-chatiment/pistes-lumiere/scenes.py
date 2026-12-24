"""Scènes clés « la lumière traverse » : 4, 12, 25, 29, 31 (images fixes). python3 scenes.py [numéros]"""
import sys; NUM=sys.argv[1:]
from planches import *
sys.path.insert(0,B+'/livres/04-dostoievski-crime-et-chatiment/recomposition')
import corps as CO
RC,RM='#e0483a','#9a1626'
U29=1.2
def lui(x,y,k,rim=OC,**kw):
    f=lambda c_: figure(.29,pose=1,face=1,c=c_,**kw); return au(x,y,k,g('translate(-1.5 -.7)',f(rim))+g('translate(1.5 -.7)',f(rim))+f(NR))
def dome(x,y,r,col,cr=None):
    """Bulbe orthodoxe et sa croix ; y = base du tambour."""
    s=bloc(x-r*.62,y-r*.8,r*1.24,r*.82,col,a=0)+S([(x-r*.62,y-r*.78,1),(x-r*.98,y-r*1.35),(x-r*.62,y-r*2.0),(x-r*.10,y-r*2.45),(x,y-r*2.8,1),(x+r*.10,y-r*2.45),(x+r*.62,y-r*2.0),(x+r*.98,y-r*1.35),(x+r*.62,y-r*.78,1)],col)
    t=y-r*2.75; return s+tr(f'M{x} {t+4:.1f}V{t-r*.75:.1f}M{x-r*.22:.1f} {t-r*.5:.1f}H{x+r*.22:.1f}M{x-r*.13:.1f} {t-r*.63:.1f}H{x+r*.13:.1f}M{x-r*.14:.1f} {t-r*.30:.1f}L{x+r*.14:.1f} {t-r*.20:.1f}',cr or col,max(2.4,r*.075))
def ciel(cx,cy,coul,rayons):
    R=random.Random(3); s=fond(coul[0])
    for c_,r in zip(coul[1:],rayons): s+=S([(cx+r*(1+R.uniform(-.018,.018))*math.cos(a*math.pi/12),cy+r*(1+R.uniform(-.018,.018))*math.sin(a*math.pi/12)) for a in range(24)],c_)
    return s
def brume(x,y,w,h,c_,op=1): return S([(x-w/2,y),(x-w*.28,y-h*.5),(x-w*.02,y-h*.25),(x+w*.22,y-h*.7),(x+w/2,y),(x+w*.2,y+h*.28),(x-w*.2,y+h*.3)],c_,op)

def p4():
    """Saint-Pétersbourg : un canal, un soleil énorme, lui sur le pont."""
    cx,hz=540,770; C=Cam(cx,hz,900,3.2); R=random.Random(11)
    s=ciel(cx,520,['#6d101d','#86142a','#a01a2a','#b92630','#cc3b34','#d9603a','#e08a45'],[900,760,640,530,430,345])
    for x,y,w,h,o in ((180,150,620,60,.5),(900,235,560,54,.45),(140,360,420,40,.35),(960,420,380,36,.3)): s+=brume(x,y,w,h,'#5a0d19',o)
    s+=el(cx,520,250,250,IV)+D([(cx-250,470),(cx+250,452),(cx+250,462),(cx-250,482)],'#efd48c',.7)+D([(cx-240,585),(cx+240,570),(cx+240,584),(cx-240,600)],'#efd48c',.8)
    # la cathédrale devant le soleil, la ville lointaine
    v='#4a0d17'; s+=bloc(cx-120,hz-120,240,130,v,a=0)+''.join(bloc(cx-108+i*31,hz-114,9,84,'#7c1220',a=0) for i in range(8))+D([(cx-134,hz-118),(cx,hz-162),(cx+134,hz-118)],v)
    s+=dome(cx,hz-138,72,v)+dome(cx-104,hz-112,24,v)+dome(cx+104,hz-112,24,v)
    for x,h in ((-330,58),(-280,86),(-226,60),(-176,74),(176,70),(226,92),(280,62),(330,84)): s+=D([(cx+x-30,hz+6),(cx+x-30,hz-h),(cx+x,hz-h-24),(cx+x+30,hz-h),(cx+x+30,hz+6)],'#5a0d19')
    # l'eau : le soleil s'y couche en taches
    s+=D([(-20,hz),(1100,hz),(1100,1400),(-20,1400)],'#4a0a15')
    y=hz+5; j=0
    while y<1330:
        u=(y-hz)/560; w=70+250*u
        for q in range(5):
            x=cx+R.uniform(-1,1)*w; l=R.uniform(34,100)*(.45+1.3*u); e=abs(x-cx)/w; s+=S([(x-l,y),(x-l*.3,y-4-7*u),(x+l*.5,y-3-5*u),(x+l,y),(x+l*.3,y+4+7*u),(x-l*.5,y+3+5*u)],R.choice([IV,'#efd48c']) if e<.42 else OC if e<.75 else RC)
        for q in range(3): x=R.uniform(-20,1100); s+=tr(f'M{x:.0f} {y:.0f}h{R.uniform(30,110):.0f}','#7c1220' if q else '#2c060d',3+2*u)
        y+=11+20*u; j+=1
    # les quais et les façades, qui fuient vers la lumière
    for g_ in (-1,1):
        s+=D([C(g_*2.7,0,30),C(g_*2.7,0,1.2),C(g_*2.7,.75,1.2),C(g_*2.7,.75,30)],'#25080c')+D([C(g_*2.7,.75,30),C(g_*2.7,.75,1.2),C(g_*3.9,.75,1.2),C(g_*3.9,.75,30)],'#5a1a1c')+tr('M%.1f %.1fL%.1f %.1f'%(*C(g_*2.7,.75,30),*C(g_*2.7,.75,2)),OD,4)
        z=30.; i=0
        while z>2.4:
            z0=max(2.0,z*R.uniform(.74,.80)); h=R.uniform(6.6,8.6)+(.6 if i%2 else 0); f=(z-2)/28; m=teinte('#1c070b','#6b1420',min(1,f*1.5)); x=g_*3.9
            s+=D([C(x,.75,z),C(x,h,z),C(x,h,z0),C(x,.75,z0)],m)+D([C(x-g_*.18,h,z),C(x-g_*.18,h+.32,z),C(x-g_*.18,h+.32,z0),C(x-g_*.18,h,z0)],teinte(m,NR,.35))+tr('M%.1f %.1fL%.1f %.1f'%(*C(x,h,z),*C(x,.75,z)),teinte(m,OC,.55),max(1.6,26/z))
            n=max(2,round((z-z0)/.95))
            for a in range(n):
                za,zb=(z+(z0-z)*(a+q)/n for q in (.28,.68)); 
                for e,yy in enumerate((1.5,3.3,5.1)):
                    lum=R.random()<.30; s+=D([C(x,yy,za),C(x,yy+1.15,za),C(x,yy+1.15,zb),C(x,yy,zb)],(OC if f<.5 else '#e08a45') if lum else teinte(m,NR,.55))+tr('M%.1f %.1fL%.1f %.1f'%(*C(x,yy,za),*C(x,yy+1.15,za)),teinte(m,OC,.5),max(1.2,14/z))
            z=z0; i+=1
    for x0,x1,w in ((-90,60,90),(90,1010,90),(0,540,110)): s+=D([(cx+x0-26,560),(cx+x0+26,560),(x1+w,1400),(x1-w,1400)],IV,.055)
    # le pont, au premier plan, et lui
    P=lambda x: 1150-74*(1-((x-540)/620)**2)
    xs=np.linspace(-40,1120,50); s+=D([(x,P(x)) for x in xs]+[(1120,1400),(-40,1400)],'#140608')
    s+=lui(540,P(540)+74,1.95)+D([(x,P(x)) for x in xs]+[(x,P(x)+104) for x in xs[::-1]],'#140608')
    s+=D([(x,P(x)-6) for x in xs]+[(x,P(x)+12) for x in xs[::-1]],NR)+tr('M'+'L'.join(f'{x:.0f} {P(x)-6:.1f}' for x in xs),OC,4)
    s+=tr('M'+'L'.join(f'{x:.0f} {P(x)+98:.1f}' for x in xs),'#7a4a1a',5)
    for q in range(17):
        x=-28+q*71; y=P(x)+12; s+=tr(f'M{x} {y:.0f}V{y+86:.0f}','#3a1713',9)+el(x+35.5,P(x+35)+55,25,31,'none','#3a1713',7)+tr(f'M{x+14} {P(x)+36:.0f}q21 -20 43 0',OD,2.6)
    s+=D([(-20,1290),(1100,1290),(1100,1400),(-20,1400)],NR,.0)
    return s+poussiere(60,(200,250,900,1000),IV,6)

def p12():
    """L'escalier : tout en haut, la porte s'est entrouverte."""
    C=Cam(540,800,900,1.5); N_=17; dz,dy=.27,.17; z0=1.45; W_=1.28; R=random.Random(2); s=fond(NR)
    zt=z0+N_*dz; yt=N_*dy; Q=lambda x,y,z: C(x,y,z)
    for z,t in ((zt+.9,'#3f0e16'),):                          # le mur du palier
        s+=D([Q(-W_,yt,z),Q(W_,yt,z),Q(W_,yt+2.9,z),Q(-W_,yt+2.9,z)],t)
        for i in range(9):
            for j in range(9): x,y=Q(-W_+.16+i*.29+(j%2)*.14,yt+.2+j*.32,z); s+=D([(x,y-8),(x+5,y),(x,y+8),(x-5,y)],'#5c1520')
    zp=zt+.88; x,y=Q(0,yt+1.1,zp); s+=halo(x,y,330,RG,6,.09,1.1)+halo(x,y,190,OC,5,.09,1.15)
    # la porte entrouverte et l'usurière derrière
    a,b=.46,2.05; s+=D([Q(-a-.09,yt,zp),Q(a+.09,yt,zp),Q(a+.09,yt+b+.09,zp),Q(-a-.09,yt+b+.09,zp)],'#6b3a16')+D([Q(-a,yt,zp),Q(a,yt,zp),Q(a,yt+b,zp),Q(-a,yt+b,zp)],IV)
    X,Y=Q(-.235,yt,zp); s+=clip(poly([Q(-a,yt,zp),Q(a,yt,zp),Q(a,yt+b,zp),Q(-a,yt+b,zp)]),au(X,Y+6,1.62,S([(-15,-82),(-24,-44),(-29,0,1),(29,0,1),(24,-44),(15,-82)],NR)+S([(-7,-113),(-20,-104),(-25,-84),(-26,-58,1),(26,-58,1),(25,-84),(20,-104),(7,-113)],RF)+el(0,-123,11,12.4,NR)+el(-9,-131,7,7,NR)+tr('M0 -108V-116',NR,8)))
    s+=D([Q(-.02,yt,zp),Q(a,yt,zp-.02),Q(a,yt+b,zp-.02),Q(-.02,yt+b,zp)],'#2a0c10')+D([Q(.05,yt+.2,zp),Q(a-.07,yt+.2,zp),Q(a-.07,yt+.95,zp),Q(.05,yt+.95,zp)],'#4a1218')+D([Q(.05,yt+1.1,zp),Q(a-.07,yt+1.1,zp),Q(a-.07,yt+b-.12,zp),Q(.05,yt+b-.12,zp)],'#4a1218')+tr('M%.1f %.1fL%.1f %.1f'%(*Q(-.02,yt,zp),*Q(-.02,yt+b,zp)),OC,4)
    X,Y=Q(.035,yt+1.02,zp); s+=el(X+3,Y,4.5,4.5,OC)
    # les murs, avec leur lambris qui grimpe
    for g_ in (-1,1):
        s+=D([Q(g_*W_,yt,zt+.9),Q(g_*W_,yt+2.9,zt+.9),Q(g_*W_,3.9,.7),Q(g_*W_,-.8,.7)],'#21090d')
        for q in range(12): zz=zt+.6-q*.42; yy=(zz-z0)/dz*dy; s+=D([Q(g_*W_,yy+.18,zz),Q(g_*W_,yy+.86,zz),Q(g_*W_,yy+.86-.19,zz-.30),Q(g_*W_,yy+.18-.19,zz-.30)],teinte('#2c0c10','#6b1a20',max(0,(zz-1.6)/5)))+tr('M%.1f %.1fL%.1f %.1f'%(*Q(g_*W_,yy+.18,zz),*Q(g_*W_,yy+.86,zz)),teinte('#3a1713',OD,max(0,min(1,(zz-2)/4))),2.4) if zz>1.0 else ''
        s+=D([Q(g_*W_,yt+1.02,zt+.9),Q(g_*W_,yt+.94,zt+.9),Q(g_*W_,-.8+.94,.72),Q(g_*W_,-.8+1.10,.72)],'#6b3a16')
    # des arcs de plus en plus sombres vers nous
    for zz,t in ((zt+.2,'#35101a'),(5.0,'#2a0c12'),(4.0,'#200a0e'),(3.1,'#17080b'),(2.35,NR)):
        yy=(zz-z0)/dz*dy; A,B_=Q(-W_,yy+1.9,zz),Q(W_,yy+1.9,zz); T=Q(0,yy+2.75,zz); L0,L1=Q(-W_,yy-3,zz),Q(W_,yy-3,zz)
        d=f'M-20 -20H1100V1420H-20ZM{L0[0]:.1f} {L0[1]:.1f}V{A[1]:.1f}C{A[0]:.1f} {mix(A[1],T[1],.8):.1f} {mix(A[0],T[0],.45):.1f} {T[1]:.1f} {T[0]:.1f} {T[1]:.1f}C{mix(B_[0],T[0],.45):.1f} {T[1]:.1f} {B_[0]:.1f} {mix(B_[1],T[1],.8):.1f} {B_[0]:.1f} {B_[1]:.1f}V{L1[1]:.1f}Z'
        s+=f'<path d="{d}" fill="{t}" fill-rule="evenodd"/>'+tr(d.split('Z',1)[1],teinte(t,OD,.45 if zz>3 else .28),max(2.4,12/zz))
    # les marches, et la lame de lumière qui descend jusqu'à nous
    for n in range(N_,-4,-1):
        za,zb,ya,yb=z0+n*dz,z0+(n+1)*dz,n*dy,(n+1)*dy
        if za<.62: continue
        u=1-n/N_; l0,l1=-.40-.10*u,.02+.34*u; f=max(0,min(1,(za-.8)/4.6))
        if n<N_: s+=D([Q(-W_,ya,zb),Q(W_,ya,zb),Q(W_,yb,zb),Q(-W_,yb,zb)],teinte('#16070a','#3a0f17',f))+D([Q(l0,ya,zb),Q(l1,ya,zb),Q(l1,yb,zb),Q(l0,yb,zb)],teinte('#8f6420',OD,f))
        s+=D([Q(-W_,ya,za),Q(W_,ya,za),Q(W_,ya,zb),Q(-W_,ya,zb)],teinte('#260b10','#5c1520',f))+D([Q(l0,ya,za),Q(l1,ya,za),Q(l1,ya,zb),Q(l0,ya,zb)],teinte(OC,IV,f))
        if n<N_: s+=tr('M%.1f %.1fL%.1f %.1f'%(*Q(-W_,ya,za),*Q(W_,ya,za)),teinte('#3a1713',OF,f),2.6)+tr('M%.1f %.1fL%.1f %.1f'%(*Q(l0,ya,za),*Q(l1,ya,za)),IV,3)
    # la rampe
    for g_ in (-1,1):
        x=g_*1.05
        for n in range(N_,-1,-1):
            zz=z0+(n+.5)*dz; yy=n*dy; f=max(0,min(1,(zz-1.2)/4.6)); s+=tr('M%.1f %.1fL%.1f %.1f'%(*Q(x,yy,zz),*Q(x,yy+.80,zz)),teinte('#0f0608','#4a2415',f),max(3,26/zz))+tr('M%.1f %.1fL%.1f %.1f'%(*Q(x-g_*.012,yy+.05,zz),*Q(x-g_*.012,yy+.78,zz)),teinte('#2a1410',OD,f),max(1.2,6/zz))
        P0,P1=Q(x,yt+.86,zt),Q(x,-.42+.86,z0-2.4*dz-.1); s+=tr('M%.1f %.1fL%.1f %.1f'%(*P0,*P1),NR,17)+tr('M%.1f %.1fL%.1f %.1f'%(P0[0]-g_*3,P0[1]-4,P1[0]-g_*7,P1[1]-7),OD,3.4)
    # lui, sur une marche basse ; son ombre redescend vers nous
    n=4; X,Y=Q(-.12,n*dy,z0+(n+.55)*dz); s+=D([(X-26,Y-3),(X+26,Y-3),(X+86,1400),(X-104,1400)],NR,.84)+lui(X,Y,2.15)
    return s+poussiere(60,(330,330,760,1150),IV,8)

def boutet(x,y,k,c_,rim=None):
    """Napoléon de face, en ombre : bicorne, épaulettes, redingote, main dans le gilet."""
    C_=S([(-9,-112),(-22,-107),(-29,-98,1),(-31,-90),(-26,-88),(-24,-62),(-27,-28,1),(-15,-26),(-13,0,1),(-2,0,1),(-1.5,-26,1),(1.5,-26,1),(2,0,1),(13,0,1),(15,-26),(27,-28,1),(24,-62),(26,-88),(31,-90),(29,-98,1),(22,-107),(9,-112)],c_)+el(0,-122,9.4,11.6,c_)+tr('M0 -106V-116',c_,9)
    b=S([(-33,-124,1),(-25,-134),(-14,-139),(-6,-148),(0,-150),(6,-148),(14,-139),(25,-134),(33,-124,1),(20,-126),(0,-129),(-20,-126)],c_)
    s=C_+b
    if rim: s=g('translate(0 -1.4)',s.replace(c_,rim))+s+tr('M7 -145L10 -133',OC,2.2)+tr('M-31 -92v7M-28.5 -91v7M-26 -90v7M31 -92v7M28.5 -91v7M26 -90v7',OC,1.4)+tr('M-19 -106L12 -58',RG,4)+tr('M-5 -100L-5 -44M5 -100L5 -44','#4a2415',1)+''.join(el(0,yy,1.3,1.3,OC) for yy in (-98,-88,-78,-50))
    return au(x,y,k,s)
def p25():
    """Le miroir : il est petit et seul ; le reflet, lui, est un empereur."""
    C=Cam(540,560,1100,1.5); R=random.Random(5); s=fond(NR)
    # la mansarde : pente du toit, poutres, papier peint éteint
    s+=D([C(-1.95,0,5),C(1.95,0,5),C(1.95,2.2,5),C(1.1,3.5,5),C(-1.1,3.5,5),C(-1.95,2.2,5)],'#2f0c13')
    for i in range(14):
        for j in range(9): x,y=C(-1.85+i*.285+(j%2)*.14,.2+j*.38,5); s+=D([(x,y-12),(x+7,y),(x,y+12),(x-7,y)],'#471219')
    for g_ in (-1,1):
        s+=D([C(g_*1.95,0,5),C(g_*1.95,2.2,5),C(g_*1.95,2.2,.7),C(g_*1.95,0,.7)],RX)+D([C(g_*1.95,2.2,5),C(g_*1.1,3.5,5),C(g_*1.1,3.5,.7),C(g_*1.95,2.2,.7)],'#140709')
        z=5
        while z>1.3: s+=D([C(g_*1.95,2.2,z),C(g_*1.1,3.5,z),C(g_*1.02,3.36,z),C(g_*1.82,2.12,z)],'#2c1210')+D([C(g_*1.95,0,z),C(g_*1.95,2.2,z),C(g_*1.82,2.12,z),C(g_*1.82,0,z)],'#241010')+tr('M%.1f %.1fL%.1f %.1fL%.1f %.1f'%(*C(g_*1.82,0,z),*C(g_*1.82,2.12,z),*C(g_*1.02,3.36,z)),OF,max(2,11/z)); z*=.76
    s+=sol(lambda x,z,i,j,R_:(R_.choice([IV,'#efd48c',OC] if z>3.4 else [OC,'#d0a13c',OD] if z>2 else [OD,'#8f6420']) if abs(x)<.56+.10*(5-z) else R_.choice([RG,RF]) if abs(x)<.74+.10*(5-z) and z>1.8 else R_.choice([RN,RX,'#210a0d'])),R)
    s+=halo(540,520,600,RG,7,.075,1.05)
    # la glace : un ciel de bataille, un soleil, l'empereur
    x0,x1,y0,yb=344,736,300,878; d=f'M{x0} {yb}V{y0}C{x0} {y0-120} {x0+90} {y0-196} 540 {y0-196}C{x1-90} {y0-196} {x1} {y0-120} {x1} {y0}V{yb}Z'
    s+=tr(d,'#3a1f0c',62)+tr(d,OD,46)+tr(d,'#8f6420',26)+tr(d,OC,7)
    s+=''.join(el(x_,y_,11,11,OC)+el(x_,y_,5,5,'#6b3a16') for x_ in (x0,x1) for y_ in range(330,880,68))
    s+=au(540,88,1,S([(-92,20,1),(-60,-14),(-24,-10),(0,-46),(24,-10),(60,-14),(92,20,1),(0,6)],OC)+el(0,-6,13,13,RG)+tr('M-74 6Q-44 -10 -22 2M74 6Q44 -10 22 2','#6b3a16',4))
    v=ciel(540,430,['#8a1526','#a81c2c','#c43430','#d9603a','#e8a24e'],[420,330,262,214])+el(540,430,166,166,IV)
    for x,y,w,h in ((400,250,330,36),(690,330,300,34),(380,620,280,26)): v+=brume(x,y,w,h,'#6d101d',.55)
    v+=S([(300,772,1),(420,744),(540,756),(660,740),(780,768,1),(780,900,1),(300,900,1)],'#4a0d17')
    for q in range(26): x=340+q*16; h=26+(q*37)%30; v+=tr(f'M{x} 770V{752-h}','#3a0a12',3.4)+(D([(x,752-h),(x+17,758-h),(x,765-h)],'#3a0a12') if q%5==2 else '')
    v+=S([(300,832,1),(540,806),(780,832,1),(780,900,1),(300,900,1)],'#2c060d')+boutet(540,858,3.62,NR,OC)
    v+=D([(x0-20,560),(x0+150,60),(x0+210,60),(x0+20,620)],'#fff',.13)+D([(x0+40,640),(x0+246,60),(x0+266,60),(x0+62,640)],'#fff',.12)
    v+=tr('M736 640L664 610L690 556L622 528M664 610L628 660M690 556L736 530',IV,3.4)
    s+=clip(d,v)+D([(x0-40,yb+4),(x1+40,yb+4),(x1+62,yb+34),(x0-62,yb+34)],'#6b3a16')+tr(f'M{x0-40} {yb+5}H{x1+40}',OC,4)
    # la lumière sort de la glace ; lui, minuscule, et une ombre qui n'est pas la sienne
    for a,x_,w,o in ((-120,130,130,.06),(-30,430,110,.07),(40,700,110,.07),(120,980,130,.06)): s+=D([(540+a-30,560),(540+a+30,560),(x_+w,1400),(x_-w,1400)],IV,o)
    x,y=C(0,0,3.75); s+=D([(x-24,y-4),(x+24,y-4),(x+92,1330),(x-92,1330)],NR,.86)+S([(x-190,1322,1),(x-104,1292),(x+104,1292),(x+190,1322,1),(x+112,1352),(x+40,1392),(x-40,1392),(x-112,1352)],NR,.86)
    s+=lui(x,y,1.62)
    return s+poussiere(70,(200,300,880,1150),IV,9)

TY=['foulard','casquette','haut','chignon','toque','foulard','nu','casquette']
def tete_r(t,c_):
    b=el(0,-14,23,27,c_)+tr('M0 4V26',c_,24)
    if t=='foulard': return b+S([(0,-46),(-25,-34),(-31,-6),(-26,22,1),(0,42,1),(26,22,1),(31,-6),(25,-34)],c_)
    if t=='casquette': return b+S([(-29,-24),(-34,-38),(-12,-52),(18,-50),(35,-36),(28,-24)],c_)
    if t=='haut': return b+D([(-22,-28),(-25,-86),(25,-86),(22,-28)],c_)+S([(-40,-30),(0,-36),(40,-30),(0,-20)],c_)
    if t=='toque': return b+S([(-30,-20),(-34,-46),(0,-56),(34,-46),(30,-20)],c_)
    if t=='chignon': return b+el(0,-46,14,13,c_)
    return b
def dos(x,y,k,t,c_,rim,cote,h=700):
    q=lambda a: S([(-14,16),(14,16),(48,36),(64,68),(66,130),(60,h*.52),(74,h-(16 if t in('foulard','chignon') else 74),1),(-74,h-(16 if t in('foulard','chignon') else 74),1),(-60,h*.52),(-66,130),(-64,68),(-48,36)],a)+tete_r(t,a)+(bloc(-34,h-80,26,78,a,a=0)+bloc(8,h-80,26,78,a,a=0)+S([(-44,h,1),(-38,h-14),(-8,h-14),(-6,h,1)],a)+S([(44,h,1),(38,h-14),(8,h-14),(6,h,1)],a) if t not in('foulard','chignon') else '')
    s=g(f'translate({cote*3.6:.1f} -2.4)',q(rim))+q(c_)
    if t=='foulard': s+=tr('M-15 24Q0 34 15 24',teinte(c_,RG,.6),4)
    return au(x,y,k,s)
def a_genoux(c_):
    """De dos, à genoux, courbé : les semelles, la redingote étalée, le dos rond, la nuque baissée."""
    return S([(-17,-1,1),(-20,-7),(-12,-11),(-6,-6),(-7,-1,1)],c_)+S([(17,-1,1),(20,-7),(12,-11),(6,-6),(7,-1,1)],c_)+S([(-29,-3,1),(-27,-18),(-22,-34),(-23,-52),(-18,-64),(-8,-70),(8,-70),(18,-64),(23,-52),(22,-34),(27,-18),(29,-3,1),(12,-6),(0,-3),(-12,-6)],c_)+el(0,-73,9.6,9.4,c_)
def p29():
    """La place : tout le monde est debout, lui seul est à genoux dans la lumière."""
    cx,hz=540,640; C=Cam(cx,hz,820,2.1); R=random.Random(8)
    s=ciel(cx,430,['#5a0d19','#74111f','#901827','#ab222c','#c43a33','#d9683c','#e59a4b'],[880,740,620,510,410,322])+el(cx,430,216,216,IV)
    for x,y,w,h,o in ((170,120,600,56,.5),(930,190,520,50,.45),(110,330,360,36,.35),(1000,390,330,32,.3)): s+=brume(x,y,w,h,'#45091a',o)
    v='#35090f'; s+=''.join(D([(x-46,hz+10),(x-46,hz-h),(x-20,hz-h-34),(x+30,hz-h-34),(x+52,hz-h),(x+52,hz+10)],'#4a0d17')+''.join(bloc(x-28+q*30,hz-h+24,12,22,OC if (int(x)+q)%3==0 else '#25060b',a=0) for q in range(2)) for x,h in ((30,120),(136,150),(240,108),(840,112),(944,154),(1050,122)))
    s+=bloc(cx-132,hz-150,264,164,v,a=0)+dome(cx,hz-146,62,v)+dome(cx-92,hz-140,36,v)+dome(cx+92,hz-140,36,v)+D([(cx-34,hz+10),(cx-34,hz-60),(cx,hz-96),(cx+34,hz-60),(cx+34,hz+10)],OC)+D([(cx-22,hz+10),(cx-22,hz-56),(cx,hz-82),(cx+22,hz-56),(cx+22,hz+10)],IV)+''.join(D([(x-9,hz-34),(x-9,hz-76),(x,hz-92),(x+9,hz-76),(x+9,hz-34)],OC) for x in (cx-92,cx+92))
    # les pavés : une allée de lumière, de l'église jusqu'à nous
    s+=D([(-20,hz+6),(1100,hz+6),(1100,1400),(-20,1400)],'#2a080e')
    for j in range(34):
        z0=1.55*1.066**j; z1=z0*1.066
        for i in range(-14,15):
            a=i*.30+(j%2)*.15; mz=(z0+z1)/2
            if abs(a)*820/mz>600: continue
            e=abs(a)/(.62+.10*(9-min(9,mz))); w=R.random(); q=(IV if w<.5 else '#efd48c') if e<.42 else ('#efd48c' if w<.35 else OC) if e<.8 else (OD if w<.6 else RC) if e<1.08 else (RM if w<.5 else RF) if e<1.5 else ('#45101a' if w<.5 else '#380c14')
            if mz<2.4 and e<1.08: q=teinte(q,OD,.45)
            (xa,ya),(xb,yb)=C(a-.142,0,z0*1.005),C(a+.142,0,z0*1.005); (xc,yc),(xd,yd)=C(a+.142,0,z1),C(a-.142,0,z1); m=.12*(xb-xa); s+=S([(xa+m,ya),(xb-m,yb),(xb,mix(yb,yc,.4)),(xc-m,yc),(xd+m,yd),(xa,mix(ya,yd,.4))],q,n=3)
    for a,x_,w,o in ((-90,150,110,.06),(-20,440,100,.08),(30,660,100,.08),(90,940,110,.06)): s+=D([(cx+a-24,430),(cx+a+24,430),(x_+w,1400),(x_-w,1400)],IV,o)
    # la foule s'est écartée
    for n,(z,k0,cc,rim) in enumerate(((6.4,.42,'#3a0b13',OC),(5.0,.56,'#2a080e',OC),(3.7,.78,'#1b070a',OC),(2.65,1.12,NR,OD),(1.95,1.62,NR,'#8f6420'))):
        for g_ in (-1,1):
            for i in range(7):
                a=g_*(1.42+.05*n+i*.60)+R.uniform(-.07,.07); x,y=C(a,1.62+R.uniform(-.10,.10),z)
                if -150<x<1230: k1=k0*.80; s+=dos(x,y,k1,TY[(i*3+n*2+(g_>0))%8],cc,rim,-g_,(C(a,0,z)[1]-y)/k1)
    x,y=C(0,0,3.5); K=.50; q=p(CO.chemin(CO.silhouette(U29,0)),'COUL'); o=lambda c_: g(f'translate({x+6} {y}) scale({K}) translate(-660 -1012)',q.replace('COUL',c_))
    s+=D([(x-8,y-4),(x+84,y-4),(x+176,1400),(x-120,1400)],NR,.84)+g('translate(-2.4 -3)',o(OC))+g('translate(2.6 -2)',o(OC))+o(NR)
    return s+poussiere(80,(230,300,850,1150),IV,4)

def p31():
    """La Sibérie : la porte du bagne s'ouvre sur du blanc, sans fin."""
    cx,hz=540,610; R=random.Random(6)
    s=ciel(cx,560,['#d9c9a6','#e2d3b0','#ead9b2','#f0dcae','#f2d79c','#efc27e'],[820,640,480,340,220])+el(cx,560,58,58,RG)
    for x,y,w,h in ((250,250,640,40),(840,330,560,36),(420,430,420,22)): s+=brume(x,y,w,h,'#cdbb96',.6)
    s+=D([(-20,hz),(1100,hz),(1100,1400),(-20,1400)],'#efe5cc')
    s+=S([(-20,hz+2,1),(120,hz-14),(300,hz-4),(480,hz-12),(700,hz-3),(900,hz-16),(1100,hz-2,1),(1100,hz+30,1),(-20,hz+30,1)],'#ddcfae')
    s+=''.join(D([(x-w,hz+2),(x,hz-h),(x+w,hz+2)],'#9c8a68') for x,w,h in ((250,6,30),(262,7,38),(276,6,28),(800,6,30),(813,8,42),(828,6,30),(842,7,36),(858,5,26)))
    # de longues vagues de neige, bleuies par rien : seulement l'ivoire et son ombre
    for y,c_,a in ((680,'#e4d7b8',14),(760,'#f6eeda',18),(860,'#e0d2b0',24),(985,'#f4ead2',30),(1130,'#d8c8a2',34)): s+=S([(-20,y+a,1)]+[(x,y+a*math.sin(x/190+y*.7)) for x in range(80,1040,120)]+[(1100,y+a*.4,1),(1100,1420,1),(-20,1420,1)],c_)
    s+=D([(cx-34,hz+8),(cx+34,hz+8),(cx+240,1400),(cx-240,1400)],'#f6d9a4',.55)+D([(cx-13,hz+8),(cx+13,hz+8),(cx+96,1400),(cx-96,1400)],'#efa07a',.35)
    # la file des forçats, minuscule, et le baraquement au loin
    s+=D([(676,hz+34),(676,hz+16),(690,hz+6),(752,hz+6),(764,hz+16),(764,hz+34)],'#4a2a20')+D([(670,hz+17),(688,hz+4),(754,hz+4),(770,hz+17)],'#f6eeda')+el(700,hz+25,3,3,RG)+tr(f'M744 {hz+4}v-12',"#4a2a20",5)+tr(f'M812 {hz+34}V{hz-16}M826 {hz+34}V{hz-16}',"#4a2a20",3.4)+D([(804,hz-14),(804,hz-32),(819,hz-46),(834,hz-32),(834,hz-14)],'#4a2a20')
    for q in range(9): u=q/8; x=mix(330,470,u); y=mix(hz+104,hz+58,u); s+=au(x,y,.40-.15*u,figure(.29+q*.23,c='#2a1210',penche=0))+D([(x-3,y),(x+3,y),(x-20,y+24),(x-30,y+24)],'#b9a884',.7)
    # ses pas dans la neige, jusqu'à lui
    for q in range(17): u=(q/16)**1.6; y=mix(918,1372,u); k=mix(.55,2.0,u); s+=el(cx+(-1)**q*mix(9,34,u),y,8*k,3.6*k,'#a8956f')+el(cx+(-1)**q*mix(9,34,u)+1.5*k,y+1.2*k,6*k,2.2*k,'#7d6a4b')
    s+=D([(cx-18,900),(cx+18,900),(cx+92,1400),(cx-92,1400)],'#8c7a58',.55)+lui(cx,906,1.36,'#f6eeda')
    # la palissade du bagne, noire, ouverte
    for g_ in (-1,1):
        for q in range(8):
            z=mix(1,.52,q/7); x=cx+g_*(604-352*(q/7)**.8); w=62*z; top=70+ (1-z)*560+R.uniform(-14,14); bas=1420-(1-z)*1110; col=teinte(NR,'#2c0f10',q/7)
            s+=D([(x-w/2,bas),(x-w/2,top+34*z),(x,top-26*z),(x+w/2,top+34*z),(x+w/2,bas)],col)+D([(x-g_*w*.50,bas),(x-g_*w*.50,top+34*z),(x,top-26*z),(x-g_*w*.34,top+34*z),(x-g_*w*.34,bas)],teinte('#6b4a30','#c79a62',q/7))+tr(f'M{x+g_*w*.12:.0f} {top+80*z:.0f}V{bas-60*z:.0f}',teinte('#241011','#4a2415',q/7),2.4)
            s+=S([(x-w*.42,top+22*z),(x,top-34*z),(x+w*.42,top+22*z),(x+w*.16,top+13*z),(x-w*.12,top+19*z)],'#f6eeda')
        s+=D([(cx+g_*640,470),(cx+g_*232,634),(cx+g_*232,652),(cx+g_*640,520)],'#1a0b0b')+D([(cx+g_*640,1080),(cx+g_*232,806),(cx+g_*232,826),(cx+g_*640,1136)],'#1a0b0b')
        s+=S([(cx+g_*600,1010,1),(cx+g_*470,985),(cx+g_*350,905),(cx+g_*262,858),(cx+g_*190,866,1),(cx+g_*250,1010),(cx+g_*330,1190),(cx+g_*400,1420,1),(cx+g_*600,1420,1)],'#cdbb93')
        s+=S([(cx+g_*600,1030,1),(cx+g_*470,1010),(cx+g_*350,930),(cx+g_*262,876),(cx+g_*204,872,1),(cx+g_*300,1010),(cx+g_*400,1180),(cx+g_*480,1420,1),(cx+g_*600,1420,1)],'#f6eeda')
    R=random.Random(4); s+=''.join(el(R.uniform(0,1080),R.uniform(0,1350),q,q,'#ffffff',op=.9) for q in (R.uniform(1.8,5.5) for _ in range(150)))
    return s
SC={'4':p4,'12':p12,'25':p25,'29':p29,'31':p31}
if __name__=='__main__':
    L=[rend(f'planche-{n}-lumiere',SC[n]()) for n in (NUM or SC)]
    cv2.imwrite('/tmp/pistes2/clef.jpg',np.hstack([cv2.resize(x,(800,1007),interpolation=cv2.INTER_AREA) for x in L[:3]]))
    if len(L)>3: cv2.imwrite('/tmp/pistes2/clef2.jpg',np.hstack([cv2.resize(x,(800,1007),interpolation=cv2.INTER_AREA) for x in L[3:]]))
