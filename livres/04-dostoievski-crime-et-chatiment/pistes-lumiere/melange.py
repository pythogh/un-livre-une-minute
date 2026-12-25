"""Crime et Châtiment, le mélange des deux styles (images fixes). python3 melange.py [1 2 3 4]
De l'épisode en ligne : quatre encres en aplat (rouge, ocre, ivoire, noir aubergine), le trait à l'encre, la trame de points, le contour décalé du soleil, la tapisserie fleurie.
Des planches de jaune.py : la composition, la profondeur, une seule lumière, les petites silhouettes bordées."""
import sys; CJ=sys.argv[1:] or ['1','2','3','4']
from planches import *
from raskolnikov import homme, ombre
J0,J1,J2,J3,J4,J5,J6,J7,J8='#f8f0d8','#f5dc92','#ecc04a','#cf9b25','#9c6d18','#654512','#3b290d','#211708','#0e0a06'
import re
ENCRES=((0,'#1b1619'),(22,'#231d20'),(40,'#3a2b2d'),(72,'#55403c'),(112,'#7d5c43'),(152,'#b98d2c'),(188,'#cfa63f'),(214,'#e2c47c'),(238,'#f6ead0'),(256,'#f6ead0'))
def encre(m):
    """Ramène une teinte à l'encre la plus proche ; les rouges ne bougent pas."""
    h=m.group(0); a,b,c_=(int(h[k:k+2],16) for k in (1,3,5))
    if a>1.9*b and a>1.6*c_ and a>70 and b<80 and c_>.35*b and (b-c_)<18: return h
    l=.30*a+.59*b+.11*c_; return min(ENCRES,key=lambda e: abs(e[0]-l))[1]
DEFS='<defs>'+''.join(f'<pattern id="{i}" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="5.5" cy="5.5" r="{r_}" fill="{t}"/></pattern>' for i,r_,t in (('po',2.3,'#cfa63f'),('pi',2.4,'#f6ead0'),('pn',2.7,'#231d20'),('pr',2.6,'#a01426')))+'<pattern id="ha" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="3.2" height="10" fill="#231d20"/></pattern></defs>'
_rend=rend
def rend(n,s): return _rend(n,DEFS+re.sub(r'#[0-9a-fA-F]{6}',encre,s))
# ------------------------------------------------ la nuit (demande de l'artiste, 25 décembre) : peu de lumière, une seule source ; pénombre, puis noir
PENOMBRE={'#f6ead0':'#c79a3c','#e2c47c':'#94692c','#cfa63f':'#7a5626','#b98d2c':'#5d4226','#7d5c43':'#3f2e2a','#55403c':'#2e2325','#3a2b2d':'#231b1e','#231d20':'#191417','#1b1619':'#151114'}
NUIT={'#f6ead0':'#6b4b2a','#e2c47c':'#44302a','#cfa63f':'#35272a','#b98d2c':'#2a2023','#7d5c43':'#211a1d','#55403c':'#1c1619','#3a2b2d':'#181316','#231d20':'#141013','#1b1619':'#120e11'}
def sombre(s,T,k):
    def f(m):
        h=m.group(0).lower()
        if h in T: return T[h]
        return '#'+''.join('%02x'%int(b+(int(h[i:i+2],16)-b)*k) for i,b in ((1,18),(3,14),(5,17)))
    return re.sub(r'#[0-9a-fA-F]{6}',f,s)
def trame_(svg):
    import io,resvg_py,affiche
    from PIL import Image
    return np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{svg}</svg>',width=1080,height=1360))).convert('RGB')).astype('float32')
PERSO=1; C={}                                             # anim.py : PERSO=0 enlève Raskolnikov, C garde les couches de la dernière planche dessinée
def rend_nuit(n,s,clair,demi,apres=None):
    """Le même dessin en trois encrages : la lumière (clair), la pénombre (demi), la nuit partout ailleurs. clair, demi : des formes SVG, bords francs."""
    import affiche
    s=plat(affiche.trames()+DEFS+re.sub(r'#[0-9a-fA-F]{6}',encre,s)); m=lambda q: trame_('<rect width="1080" height="1360" fill="#000000"/>'+q)[...,:1]/255
    a,b=m(clair),m(demi); im=trame_(sombre(s,NUIT,.26)); im=im*(1-b)+trame_(sombre(s,PENOMBRE,.56))*b; im=im*(1-a)+trame_(s)*a
    im=im.clip(0,255).astype('uint8'); im=apres(im) if apres else im; im=affiche.foulage(im)
    if n is None: return im                                # anim.py : l'image sans la matière du lecteur
    cv2.imwrite(f'{SORTIE}/{n}.jpg',MT(cv2.cvtColor(im,cv2.COLOR_RGB2BGR),0),[1,94])
BL='#ffffff'
def poussiere(*a,**k): return ''                          # plus de grains : ils tombaient sur les visages
def Z(*P): return poly_(P)
def poly_(P): return p('M'+'L'.join(f'{x} {y}' for x,y in P)+'Z',BL)
def O(x,y,r,ry=None): return el(x,y,r,ry or r,BL)
LUM={1:(Z((424,190),(656,190),(656,610),(690,800),(380,800),(424,610))+O(540,370,176,196),O(540,430,330,420)+Z((330,610),(750,610),(930,1400),(150,1400))),
     2:(Z((462,-20),(658,-20),(664,110),(720,560),(400,560),(456,110)),Z((440,-20),(680,-20),(700,110),(1050,1400),(70,1400),(420,110))),
     3:(Z((462,930),(462,730),(490,660),(560,632),(630,660),(658,730),(658,930),(720,1120),(400,1120))+O(214,470,152),O(560,800,230,270)+Z((440,930),(680,930),(860,1400),(260,1400))+O(214,470,292)+Z((-20,790),(296,790),(270,1010),(-20,1010))+''.join(Z((x-34,y),(x+34,y),(x+34,y+102),(x-34,y+102)) for x,y in ((728,60),(392,232),(896,404)))),
     4:(O(712,404,216)+Z((600,761),(824,761),(960,1400),(470,1400)),O(712,404,418)+Z((-20,761),(1100,761),(1100,1400),(-20,1400)))}
def trait(x0,y0,x1,y1,w,t=J8,R=random.Random(1)):
    """Un trait d'encre : jamais tout à fait droit, il s'amincit au bout."""
    m=((x0+x1)/2+R.uniform(-3,3),(y0+y1)/2+R.uniform(-3,3)); d=math.hypot(x1-x0,y1-y0) or 1; nx,ny=-(y1-y0)/d*w/2,(x1-x0)/d*w/2
    return p(f'M{x0:.1f} {y0:.1f}Q{m[0]+nx*2:.1f} {m[1]+ny*2:.1f} {x1:.1f} {y1:.1f}Q{m[0]-nx*2:.1f} {m[1]-ny*2:.1f} {x0:.1f} {y0:.1f}Z',t)
def tulipe(x,y,k,t): return S([(x,y-16*k,1),(x+5*k,y-7*k),(x,y,1),(x-5*k,y-7*k)],t)+S([(x+1*k,y,1),(x+9*k,y-5*k),(x+13*k,y-13*k,1),(x+9*k,y+3*k),(x+1*k,y+6*k,1)],t)+S([(x-1*k,y,1),(x-9*k,y-5*k),(x-13*k,y-13*k,1),(x-9*k,y+3*k),(x-1*k,y+6*k,1)],t)+tr(f'M{x} {y}V{y+15*k}',t,2*k)
def soleil(x,y,r,dx=11,dy=-7): return el(x,y,r,r,J0)+tr(f'M{x+dx-r} {y+dy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0',J8,4.5)
RD='#c8182c'; RS='#8f1526'
def rect(x0,y0,x1,y1): return poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def bord(f,c1,dx,dy=-3): return g(f'translate({dx} {dy})',f(c1))+f(J8)
def anneau(x,y,L): return ''.join(el(x,y,r,r,t) for r,t in L)
def pt(a,b,u): return (mix(a[0],b[0],u),mix(a[1],b[1],u))
def lampe_(x,y,r,o=.07,n=6): return halo(x,y,r,J1,n,o,1.05)
def penombre(x,y,L,rx=1.,ry=1.):
    """Assombrit tout ce qui est loin de (x,y), par paliers francs."""
    return ''.join(p(f'M-40 -40H1120V1440H-40ZM{x-a*rx} {y}A{a*rx} {a*ry} 0 0 0 {x+a*rx} {y}A{a*rx} {a*ry} 0 0 0 {x-a*rx} {y}Z',J8,op=o) for a,o in L)
def hache(cerne=.45,lum=1):
    """LA hache de l'épisode : le fer en haut, le tranchant à droite, le manche un peu courbe. (0,0) : l'œil du manche ; 45 de long."""
    M=[(-1.6,-6.2,1),(1.5,-6.2,1),(1.5,8),(2.5,22),(1.7,35),(3.3,42.4),(2,45.2),(-1.6,44.4,1),(-1.5,36),(-.7,22),(-1.6,8)]
    T=[(-5,-3.3,1),(-2.4,-3.9),(2.4,-3.7),(7,-4.4),(11.6,-7),(14.9,-10.4,1),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2,1),(11.2,7.4),(6.6,4.2),(2.2,3.6),(-2.4,3.9),(-5,3.3,1)]
    B=[(14.9,-10.4,1),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2,1),(13.9,6),(14.2,0),(13.6,-5)]; H=[(-5,-3.3,1),(-2.4,-3.9),(2.4,-3.7),(7,-4.4),(11.6,-7),(14.9,-10.4,1),(14.2,-3,1),(8,-1.2),(2,-.6),(-5,-.4,1)]
    c=lambda P: p(poly(lissage([(x,y,*r) for x,y,*r in P],8)),J8,J8,2*cerne)
    s=c(M)+S(M,J3)+S([(-1.6,-6.2,1),(-.5,-6.2,1),(-.5,8),(.5,22),(-.3,36),(-.2,44.7,1),(-1.6,44.4,1),(-1.5,36),(-.7,22),(-1.6,8)],J5)+tr('M.6 10Q1.6 20 1.3 30',J1,.35)+tr('M.2 14Q1 24 .5 33',J5,.25)
    return s+c(T)+S(T,J5)+S(H,J4)+S(B,J0)+tr('M-2.7 -3.6V3.6M2.6 -3.4V3.4',J8,.35)+(tr('M-4.8 -3.2L-2.4 -3.7L2.4 -3.5Q9 -4.4 14.6 -9.9',J1,.4) if lum else '')+bloc(-1.6,-6.2,3.1,2.4,J3,a=0)+tr('M-1.6 -5H1.5',J8,.3)
# ------------------------------------------------ 1 : l'escalier, elle ouvre, il cache la hache dans son dos
from femmes import usuriere_, lizaveta_
def usuriere(): return usuriere_(0)                          # de dos
def vantail(o):
    """Le battant tourne sur ses gonds, à gauche ; o : 0 presque fermé, 1 comme sur la planche."""
    e=mix(150,46,o); X=lambda u: 424+e*u; h=26*(1-((e-46)/232)); q=lambda a,b,c_,d,t: D([(X(a),b+h*a),(X(c_),b+h*c_),(X(c_),d),(X(a),d)],t); m=8/e
    return q(0,214,1,610,J5)+q(1-m,214,1,610,J2)+q(.13,297,.70,430,J6)+q(.13,460,.70,592,J6)
def p1(ouvre=1.,plus=0):
    R=random.Random(3); s=fond(J8); N=13
    # la cage d'escalier : deux murs qui montent vers la porte
    A=(330,610); B=(750,610); s+=D([(-20,-20),(330,-20),A,(-20,1230)],J7)+D([(1100,-20),(750,-20),B,(1100,1230)],J7)+D([(330,-20),(750,-20),B,A],J6)
    s+=bloc(330,-20,420,630,J4,a=0)+el(540,420,330,390,J3)+clip(rect(330,-20,750,610),el(540,420,330,390,J3)+el(540,420,235,300,J2))
    RT=random.Random(8)
    s+=D([(-20,-20),(330,-20),A,(-20,1230)],J6)+D([(1100,-20),(750,-20),B,(1100,1230)],J6)
    for i in range(10):                                       # la tapisserie fleurie de l'épisode, sur le mur du fond
        for j in range(12):
            x=352+i*44+(j%2)*22; y=30+j*52
            if x<740 and not (386<x<694 and y>176): s+=tulipe(x,y,.95,J5)
    for sg in (-1,1):                                         # les murs de côté : l'ombre est hachurée, elle s'ouvre vers la porte
        for q in range(34): u=q/34; xa=540+sg*mix(214,560,u); s+=trait(xa,mix(-20,-20,u),xa+sg*2,mix(440,790,u),mix(1.5,5,u),J7,RT)
        s+=D([(540+sg*560,-20),(540+sg*330,-20),(540+sg*400,1230),(540+sg*560,1230)],J8,.55)
    for sg in (-1,1):                                         # la main courante et le lambris suivent la pente
        a0=(540+sg*210,610); a1=(540+sg*560,1230)
        for u in [q/9 for q in range(1,10)]:
            x,y=pt(a0,a1,u**1.5); h=mix(150,430,u**1.5); s+=tr(f'M{x:.0f} {y:.0f}V{y-h:.0f}',teinte(J5,J7,u),mix(5,16,u))
        s+=D([(a0[0],a0[1]-150),(a1[0],a1[1]-430),(a1[0],a1[1]-396),(a0[0],a0[1]-139)],J5)+tr(f'M{a0[0]} {a0[1]-150}L{a1[0]} {a1[1]-430}',J2,5)
    # les marches : le nez prend la lumière, la contremarche reste sombre
    Y=lambda u: 610+790*u**1.55; W=lambda u: 210+430*u**1.35
    for q in range(N+plus):
        u,v=q/N,(q+1)/N; y0,y1=Y(u),Y(v); m=mix(y0,y1,.52); w0,w1=W(u),W(v); e=1-u*.72
        s+=D([(540-w0,y0),(540+w0,y0),(540+w1,m),(540-w1,m)],teinte(J6,J4,e))+D([(540-w1,m),(540+w1,m),(540+w1,y1),(540-w1,y1)],teinte(J8,J6,e))
        l0,l1=118+120*u,118+120*v; s+=D([(540-l0,y0),(540+l0,y0),(540+l1,m),(540-l1,m)],(RD if q<9 else RS))+D([(540-l1,m),(540+l1,m),(540+l1,y1),(540-l1,y1)],RS)
        s+=tr(f'M{540-w1:.0f} {m:.0f}H{540+w1:.0f}',teinte(J5,J2,e),2.5+2*u)
        for g_ in (-1,1):                                     # le galon ocre du tapis, puis le bois veiné à l'encre
            s+=D([(540+g_*l0*.86,y0),(540+g_*l0,y0),(540+g_*l1,m),(540+g_*l1*.86,m)],J2 if q<9 else J3)+D([(540+g_*l1*.86,m),(540+g_*l1,m),(540+g_*l1,y1),(540+g_*l1*.86,y1)],J4)
            for z in range(3): xa=540+g_*RT.uniform(l1*1.1,w0*.8); yy=mix(y0,m,RT.uniform(.25,.8)); s+=trait(xa,yy,xa+g_*RT.uniform(30,90)*(.6+u),yy,1.6+2.4*u,J7,RT)
    # la porte ouverte vers l'intérieur, la lampe derrière elle
    s+=bloc(400,190,280,420,J5,a=0)+bloc(400,190,12,420,J3,a=0)+tr('M396 190H684',J2,6)+bloc(424,214,232,396,J8,a=0)
    s+=clip(rect(424,214,656,610),fond(J2)+el(540,366,210,210,'url(#pi)')+soleil(540,366,128)+(vantail(ouvre) if ouvre<1 else D([(424,214),(470,240),(470,610),(424,610)],J5)+D([(462,240),(470,240),(470,610),(462,610)],J2)+D([(430,300),(456,310),(456,430),(430,430)],J6)+D([(430,460),(456,460),(456,590),(430,596)],J6)))
    s+=D([(500,612),(580,612),(620,1010),(460,1010)],J8,.62)+au(548,610,1.72,usuriere())
    s+=penombre(540,430,((400,.34),(640,.42)),.92,1.18)
    # lui : trois marches plus bas, la hache derrière le dos
    if PERSO: s+=D([(350,1322),(620,1322),(670,1400),(280,1400)],J8,.8)
    # la hache est glissée dans la martingale, au bas du dos : aucun bras à montrer
    if not PERSO: return s
    s+=au(486,1352,5.0,homme(0)+martingale())
    return s
def martingale():
    mt=bloc(-13,-73,26,6.4,J8,a=0)+tr('M-13 -73H13M-13 -66.6H13',J4,.7)+el(-10.4,-69.8,1.3,1.3,J2)+el(10.4,-69.8,1.3,1.3,J2)
    return g('translate(4.6 -43) rotate(-12) scale(.88 -.88)',hache(.5))+mt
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
                k=0 if e<.245 else 1 if e<.33 else 2 if e<.43 else 3; t=[[J0,J1,J2,J3][min(3,int(d*4.4))],[J2,J3,J3,J4][min(3,int(d*4.4))],J5,J6][k]
                s+=bloc(x+2,y0-.6,66,y1-y0+1.2,t,a=0)
            for z in range(4): xa=x+R.uniform(12,58); ya=y+R.uniform(10,h*.6); s+=trait(xa,ya,xa+R.uniform(-3,3),ya+R.uniform(50,130),2.6,J8 if z%2 else J6,R)
            if R.random()<.4: ya=y+h*.5; s+=tr(f'M{x+35} {ya-24:.0f}q13 24 0 48q-13 -24 0 -48M{x+35} {ya-11:.0f}q5 11 0 22',J7,2.4)
            s+=tr(f'M{x+2} {y+h:.0f}H{x+68}',J8,4); y+=h
        s+=tr(f'M{x} -20V1400',J8,4)
    # le mur du haut, son épaisseur, et l'embrasure en pleine lumière
    s+=bloc(-20,-20,1140,128,J8,a=0)+bloc(-20,96,1140,14,J5,a=0)+bloc(462,-20,196,134,J0,a=0)+bloc(448,-20,14,134,J4,a=0)+bloc(658,-20,14,134,J4,a=0)+g('translate(660 104) rotate(24)',bloc(0,-9,190,18,J5,a=0)+bloc(0,-9,190,6,J2,a=0)+el(172,14,8,8,J2))
    # le tapis rond, la table et la lampe à droite, la chaise renversée
    s+=g('translate(930 560)',el(8,14,196,196,J8,op=.55)+el(0,0,190,190,RS)+el(0,0,174,174,RD)+tr('M-152 0a152 152 0 1 0 304 0a152 152 0 1 0 -304 0',J2,5)+''.join(g(f'rotate({q*30}) translate(0 -134)',tulipe(0,4,.9,RS)) for q in range(12))+el(0,0,84,84,J2)+el(0,0,84,84,'url(#pi)')+el(0,0,48,48,J1)+el(0,0,30,30,J5)+el(0,0,20,20,J0)+g('translate(-104 78) rotate(-28)',bloc(-34,-24,68,48,J0,a=0)+tr('M-24 -10H24M-24 2H24M-24 13H8',J4,3))+el(-118,-46,26,26,J1)+el(-118,-46,17,17,J5))
    s+=g('translate(706 830) rotate(32)',D([(-52,-34),(60,-34),(60,58),(-52,58)],J8,.5)+''.join(bloc(a,-112,9,120,J5,a=0) for a in (-46,37))+bloc(-46,-112,92,12,J5,a=0)+bloc(-46,-84,92,8,J4,a=0)+bloc(-50,-40,100,88,J4,a=0)+bloc(-42,-32,84,72,J3,a=0)+tr('M-50 -40H50',J2,4)+bloc(-50,46,10,34,J5,a=0)+bloc(40,46,10,34,J5,a=0))
    # son châle, tombé
    ch=[(-120,-46,1),(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(-26,36),(-84,14)]
    s+=g('translate(664 1110) rotate(-13) scale(1.05)',S([(x+8,y+12,*r) for x,y,*r in ch],J8,.5)+S(ch,RG)+S([(-40,-62),(46,-44),(128,-58,1),(92,6),(40,30),(8,92,1),(18,20),(0,-20)],RF)+tr('M-96 -38Q-40 -20 -6 60M-30 -52Q4 -10 8 70M60 -44Q40 0 16 60',RN,3.4))
    # le coffre, plein, et ce qui en a débordé
    P=[]
    for _ in range(170):
        a=R.uniform(0,2*math.pi); d=abs(R.gauss(0,1)); x,y=300+math.cos(a)*(120+120*d),980+math.sin(a)*(100+95*d)
        if y<1385 and x>-10 and not (500<x<830 and 1010<y<1230) and not (600<x<830 and 690<y<950): P.append((x,y))
    s+=''.join(sou(x,y,R.uniform(17,23),R) for x,y in P)
    cf=D([(-190,-128),(190,-128),(190,150),(-190,150)],J8,.55)+bloc(-184,-262,368,136,J6,a=0)+bloc(-172,-250,344,118,J5,a=0)+''.join(bloc(q,-262,24,136,J3,a=0) for q in (-128,-12,104))+bloc(-184,-134,368,268,J5,a=0)+bloc(-184,-134,368,8,J2,a=0)+bloc(-160,-110,320,220,J8,a=0)
    dd=rect(-160,-110,160,110); cf+=clip(dd,''.join(sou(R.uniform(-165,165),R.uniform(-112,112),R.uniform(19,25),R) for _ in range(190)))
    per=[(-120+22*q,-10+44*math.sin(q*.75)) for q in range(12)]; cf+=''.join(el(a+3,b+4,10,10,J7,op=.6)+el(a,b,10,10,J0)+el(a-3,b-3,3,3,'#ffffff') for a,b in per)+g('translate(76 66)',el(4,6,36,36,J7,op=.6)+el(0,0,36,36,J4)+el(0,0,29,29,J0)+tr('M0 0V-20M0 0L13 7',J8,4)+el(0,-43,7,8,'none',J4,5))
    s+=g('translate(300 980) rotate(-11)',cf)
    # l'ombre de la pièce : elle a le bord droit de la lumière qui entre par la porte
    s+=''.join(D([(560+g_*.36*410,110),(560+g_*.36*1720,1420),(560+g_*1200,1420),(560+g_*1200,110)],t,o) for g_ in (-1,1) for t,o in ((J8,.50),('url(#ha)',.55)))
    # lui, vu d'en haut : la tête, les épaules, un pied en avant ; son ombre revient vers nous
    a=dict(yaw=0,haut=90,cycle=.05,m=.42)
    if PERSO: s+=au(552,262,3.7,ombre(vers=(0,-1),long=.82,op=.66,**a)+homme(lum=J0,vers=(.5,-1.6),**a))
    return s+poussiere(60,(330,160,820,900),J0,5)
# ------------------------------------------------ la ville au bord de la Neva, la même au 3 et au 4
def isaac(x,y,k,t,l,l2):
    """Saint-Isaac en silhouette ; l : la lumière sur les nervures et les colonnes."""
    s=bloc(x-150*k,y-70*k,300*k,74*k,t,a=0)+D([(x-86*k,y-70*k),(x,y-112*k),(x+86*k,y-70*k)],t)+''.join(bloc(x+(-74+q*21)*k,y-58*k,7*k,58*k,l2,a=0) for q in range(8))
    s+=''.join(bloc(x+g_*118*k-18*k,y-104*k,36*k,40*k,t,a=0)+S([(x+g_*118*k-19*k,y-102*k,1),(x+g_*118*k-15*k,y-122*k),(x+g_*118*k,y-134*k),(x+g_*118*k+15*k,y-122*k),(x+g_*118*k+19*k,y-102*k,1)],t)+tr(f'M{x+g_*118*k} {y-132*k}v{-14*k}',t,3*k) for g_ in (-1,1))
    s+=bloc(x-96*k,y-104*k,192*k,40*k,t,a=0)+bloc(x-80*k,y-118*k,160*k,18*k,t,a=0)                # le socle : la coupole est posée sur le toit
    s+=bloc(x-66*k,y-186*k,132*k,80*k,t,a=0)+bloc(x-74*k,y-190*k,148*k,9*k,t,a=0)+''.join(bloc(x+(-58+q*17.4)*k,y-174*k,6*k,58*k,l if q>3 else l2,a=0) for q in range(7))
    s+=S([(x-68*k,y-188*k,1),(x-68*k,y-222*k),(x-46*k,y-262*k),(x-14*k,y-280*k),(x+14*k,y-280*k),(x+46*k,y-262*k),(x+68*k,y-222*k),(x+68*k,y-188*k,1)],t)
    s+=''.join(tr(f'M{x+a*k:.1f} {y-276*k:.1f}Q{x+b*k:.1f} {y-250*k:.1f} {x+b*k:.1f} {y-192*k:.1f}',c_,3*k) for a,b,c_ in ((4,14,l2),(9,34,l),(14,52,l)))
    return s+bloc(x-13*k,y-310*k,26*k,34*k,t,a=0)+S([(x-15*k,y-308*k,1),(x-8*k,y-322*k),(x,y-332*k),(x+8*k,y-322*k),(x+15*k,y-308*k,1)],t)+tr(f'M{x} {y-330*k}V{y-358*k}M{x-8*k} {y-348*k}H{x+8*k}',t,max(3,3.4*k))
def fleche(x,y,h,w,t): return D([(x-w,y+4),(x-w,y-h*.42),(x+w,y-h*.42),(x+w,y+4)],t)+S([(x-w*1.5,y-h*.42,1),(x-w*1.1,y-h*.50),(x,y-h*.56),(x+w*1.1,y-h*.50),(x+w*1.5,y-h*.42,1)],t)+D([(x-w*.55,y-h*.54),(x,y-h),(x+w*.55,y-h*.54)],t)
def toits(xs,y,h,w,t,R,vit=None):
    s=''
    for x in xs:
        q=R.uniform(*h); s+=D([(x-w/2,y+6),(x-w/2,y-q),(x-w*.62,y-q),(x-w*.18,y-q-w*.34),(x+w*.18,y-q-w*.34),(x+w*.62,y-q),(x+w/2,y-q),(x+w/2,y+6)],t)+bloc(x+w*.2,y-q-w*.5,w*.12,w*.3,t,a=0)
        if vit: s+=''.join(bloc(x-w*.30+z*w*.24,y-q+w*.16,w*.10,w*.17,vit,a=0) for z in range(3) if R.random()<.8)
    return s
def ciel_(x,y,r): return fond(J3)+el(x,y,r*2.7,r*2.7,J2)+el(x,y,r*1.95,r*1.95,J1)+el(x,y,r*1.95,r*1.95,'url(#po)')+el(x,y,r*1.4,r*1.4,J1)+el(x,y,r*1.4,r*1.4,'url(#pi)')+soleil(x,y,r)
def eau(hz,x,l,R,n=40,bas=1400,onde=0):
    """Le fleuve rouge, gravé au trait ; le reflet du soleil en lames d'ocre et d'ivoire."""
    s=D([(-20,hz),(1100,hz),(1100,bas),(-20,bas)],RD)+D([(-20,hz),(1100,hz),(1100,hz+(bas-hz)*.10),(-20,hz+(bas-hz)*.13)],RS)
    for i in range(int(150*(bas-hz)/640)):
        y=hz+8+(bas-hz)*R.random()**1.15; u=(y-hz)/(bas-hz); w=R.uniform(50,170)*(.55+.7*u); a=R.uniform(-60,1080)
        if abs(a+w/2-x)>l*(.8+.5*u) or R.random()<.25: s+=trait(a,y,a+w,y+R.uniform(-4,3),3+2.6*u,J8,R)
    for i in range(n):
        y=hz+6+(bas-hz)*(i/n)**1.3; u=(y-hz)/(bas-hz); a=x+R.gauss(0,.36)*l*(1+.8*u); w=l*R.uniform(.26,.62); h=3+7*u; e=abs(a-x)/(l*(1+.8*u)); a+=(5+13*u)*math.sin(1.5*onde+i*2.1) if onde else 0       # onde : l'heure, les reflets vont et viennent
        s+=S([(a-w,y),(a-w*.3,y-h),(a+w,y),(a+w*.3,y+h)],J0 if e<.30 else J1 if e<.5 else J2)
    return s
# ------------------------------------------------ 3 : la prison au bord du fleuve ; la porte est ouverte, il y va seul, de dos, tout noir devant la porte
def p3():
    R=random.Random(12); hz=800; s=ciel_(214,470,150)
    s+=toits(range(-10,330,46),hz,(20,60),46,RD,R)+isaac(66,hz-6,.62,J6,J3,J5)+toits(range(-20,330,58),hz+2,(6,26),58,J7,R,J2)+eau(hz,190,74,R,22,1010)
    # le mur : énorme, il sort du cadre ; quelques pierres seulement, une corniche, des fenêtres à barreaux
    C['fond']=s; X=296; YS=930; s+=D([(X,-20),(1100,-20),(1100,YS),(X-26,YS)],J8)
    for j in range(15):
        y=-20+j*64
        for i in range(8):
            x=X+14+(j%2)*58+i*116
            if R.random()<.62: d=math.hypot(x+55-560,(y+30-720)*.9); s+=bloc(x+3,y+3,110,58,teinte('#171006',J6,min(.62,max(0,1-d/560)*R.uniform(.6,1))),a=0)
    for q in range(70):                                       # la pierre, griffée à l'encre et à la lumière
        xa,ya=R.uniform(X+20,1060),R.uniform(0,YS-20); s+=trait(xa,ya,xa+R.uniform(20,70),ya+R.uniform(-3,3),2.6,J5 if q%3 else J8,R)
    s+=D([(X-4,-20),(X+10,-20),(X-16,YS),(X-30,YS)],J2)
    for j,y in enumerate((60,232,404)):
        for i,x in enumerate((392,560,728,896)):
            on=(i,j) in ((2,0),(0,1),(3,2)); s+=bloc(x-46,y-14,92,128,'#080503',a=0)+bloc(x-34,y,68,102,J2 if on else J6,a=0)+(D([(x-34,y+102),(x-34,y+50),(x+34,y+16),(x+34,y+102)],J3) if on else '')+''.join(tr(f'M{x+q} {y}V{y+102}',J8,8) for q in (-20,0,20))+tr(f'M{x-34} {y+50}H{x+34}',J8,7)+bloc(x-50,y+112,100,11,J5 if not on else J3,a=0)
    s+=bloc(X-20,548,1100,20,J6,a=0)+tr(f'M{X-22} 548H1100',J4,4)
    # la porte : même place, même largeur que celle de la chambre au 2
    a,b,yt=462,658,640; arc=f'M{a} {YS}V{yt+90}A98 98 0 0 1 {b} {yt+90}V{YS}Z'
    s+=el(560,800,250,290,J5,op=.6)+el(560,800,250,290,'url(#ha)',op=.5)+p(arc,'none',J5,64)+p(arc,'none',J3,7)+p(arc,'none',J8,26)+p(arc,J0)+clip(arc,D([(a,YS),(a,600),(a+44,600),(a+44,YS)],J1))
    C['facade']=s[len(C['fond']):]; q1=len(s)
    # les pavés
    s+=D([(-20,YS),(1100,YS),(1100,1400),(-20,1400)],J8); y=YS+2.; j=0
    while y<1390:
        h=16+52*((y-YS)/440); x=-40-(j%2)*50; m=.35+1.35*(y-YS)/440
        while x<1110:
            w=R.uniform(74,104)*(.62+.75*(y-YS)/440); e=abs(x+w/2-560)/(98+(y-YS)*.62); q=(y-YS)/440
            t=R.choice([[J0,J0,J1],[J1,J1,J0],[J1,J2,J2],[J2,J2,J3]][min(3,int(q*4))]) if e<.78 else R.choice([J3,J4,J2] if q<.4 else [J4,J5,J4]) if e<1.08 else R.choice([J6,J6,J5]) if e<1.4 else R.choice([J7,'#1a1206',J7])
            s+=S([(x+4,y+h*.2),(x+w*.2,y+3),(x+w*.8,y+3),(x+w-4,y+h*.2),(x+w-4,y+h*.8),(x+w*.8,y+h-3),(x+w*.2,y+h-3),(x+4,y+h*.8)],t,n=4)+(trait(x+w*.25,y+h*.62,x+w*.7,y+h*.58,2+3*q,J5 if e<1.08 else J8,R) if R.random()<.55 else ''); x+=w
        y+=h; j+=1
    q2=len(s)
    # la grille, ouverte vers nous ; sa tranche, ses gonds
    G=lambda u,v: (b+4+u*112,mix(yt+66-u*44,YS+u*70,v)); L=lambda P,w: tr('M'+'L'.join('%.1f %.1f'%q for q in P),J8,w)+tr('M'+'L'.join('%.1f %.1f'%(q[0]-w*.32,q[1]) for q in P),J2,max(2,w*.24))
    s+=''.join(L([G(u,0),G(u,1)],10+4*u) for u in (0,.25,.5,.75,1))+''.join(L([G(0,v),G(1,v)],11) for v in (.02,.36,.98))
    # la guérite, vide : le seul rouge
    x,y=936,YS+22; s+=D([(x-66,y+4),(x+66,y+4),(x+190,y+34),(x+40,y+34)],'#060402',.8)+bloc(x-54,y-236,108,240,J5,a=0)
    s+=clip(rect(x-54,y-236,x+54,y+4),''.join(D([(x-54,y-236+q*46),(x+54,y-290+q*46),(x+54,y-267+q*46),(x-54,y-213+q*46)],RG if q%2 else J1) for q in range(0,8))+D([(x+54,y+4),(x+54,y-236),(x+16,y-236),(x+16,y+4)],J8,.5))
    s+=p(f'M{x-33} {y+4}V{y-140}A33 36 0 0 1 {x+33} {y-140}V{y+4}Z',J8)+tr(f'M{x+33} {y+2}V{y-140}A33 36 0 0 0 {x+8} {y-174}',J3,4)+D([(x-68,y-234),(x,y-296),(x+68,y-234)],J5)+D([(x-68,y-234),(x,y-296),(x-8,y-234)],J4)+tr(f'M{x} {y-296}L{x+68} {y-234}H{x-68}',J2,4)
    # lui, de profil, qui marche vers la porte ; son ombre s'allonge derrière lui
    C['mur']=s[len(C['fond']):]; C['grille']=s[q2:]
    if PERSO: s+=au(560,1150,2.5,ombre(0,34,vers=(0,-1),long=1.5,cycle=.05,m=.7,op=.86)+homme(0,8,cycle=.05,m=.7))
    return s+poussiere(60,(380,560,820,1240),J0,4)
# ------------------------------------------------ 4 : la Neva, un soir d'été
def branche(P,R,t,l):
    """Une branche de saule : une tige souple, des feuilles longues qui pendent."""
    s=tr('M%.0f %.0fQ%.0f %.0f %.0f %.0f'%P,t,5); (x0,y0,x1,y1,x2,y2)=P
    for i in range(17):
        u=i/16; x=(1-u)**2*x0+2*u*(1-u)*x1+u*u*x2; y=(1-u)**2*y0+2*u*(1-u)*y1+u*u*y2; sg=1 if i%2 else -1; a=R.uniform(.25,.8)*sg; L_=R.uniform(84,136)*(1-.3*u); dx,dy=math.sin(a)*L_,math.cos(a)*L_
        pts=[(x,y,1),(x+dx*.45-dy*.13,y+dy*.45+dx*.13),(x+dx,y+dy,1),(x+dx*.45+dy*.13,y+dy*.45-dx*.13)]; s+=(g('translate(2.5 -2)',S(pts,l)) if R.random()<.5 else '')+S(pts,t)
    return s
def p4(onde=0,vent=0):
    R=random.Random(6); sx,sy,sr,hz=712,404,214,742; s=ciel_(sx,sy,sr); q0=len(s)
    for x,y,w in ((250,236,420),(930,150,330),(150,470,300)): s+=S([(x-w/2,y,1),(x-w*.1,y-13),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+9),(x-w*.25,y+6)],J0,.8)
    C['nuages']=s[q0:]; q0=len(s)
    s+=toits(range(-20,1130,62),hz-14,(26,100),62,RD,R)+fleche(930,hz-20,250,13,RD)+fleche(560,hz-20,170,9,RD)
    s+=toits(range(-30,1130,78),hz-6,(10,46),78,RS,R)+isaac(388,hz-8,1.18,J7,J2,J4)+fleche(150,hz,330,14,J7)+fleche(1004,hz,250,12,J7)
    s+=toits(range(-36,1140,96),hz+4,(8,38),96,J8,R,J1)+bloc(-20,hz-2,1140,22,J8,a=0)+tr(f'M-20 {hz+19}H1100',J3,4)
    C['ville']=s[q0:]; q0=len(s)
    # le fleuve, le reflet, l'ombre de la ville sur l'eau
    s+=eau(hz+20,sx,180,R,46,onde=onde)+''.join(tr(f'M{388+R.gauss(0,1)*70:.0f} {hz+30+q*9}h{R.uniform(40,130)*(1-q/26):.0f}',J8,5,.75) for q in range(20))
    # une barque à voile rouge, posée sur son reflet
    C['eau']=s[q0:]; q0=len(s); x,y=894,968; s+=''.join(S([(x-w,y+16+q*15),(x-w*.2,y+12+q*15),(x+w,y+16+q*15),(x+w*.2,y+20+q*15)],J0 if q%2==0 else J1,.9) for q,w in enumerate((40,30,34,20,15)))
    s+=S([(x-62,y-8,1),(x+66,y-10,1),(x+44,y+14),(x-40,y+14)],J8)+tr(f'M{x} {y-8}V{y-150}',J8,5)+S([(x+5,y-146,1),(x+44,y-80),(x+58,y-20,1),(x+5,y-20,1)],J0)+S([(x+5,y-146,1),(x+20,y-80),(x+24,y-20,1),(x+5,y-20,1)],J1)+S([(x-5,y-132,1),(x-24,y-74),(x-42,y-20,1),(x-5,y-20,1)],J2)+S([(x-36,y-8,1),(x-34,y-26),(x-26,y-34),(x-18,y-26),(x-16,y-8,1)],J8)+el(x-26,y-40,7,8,J8)
    # la rive noire, les herbes, lui assis ? non : debout, de dos, tout petit devant la ville
    C['barque']=s[q0:]; q0=len(s); B=[(-20,1030,1),(120,1040),(300,1084),(470,1176),(640,1282),(860,1340),(1100,1352,1),(1100,1420,1),(-20,1420,1)]; s+=g('translate(0 -6)',S(B,J3))+S(B,NR)
    ry=lambda x: float(np.interp(x,[-20,120,300,470,640,860,1100],[1030,1040,1084,1176,1282,1340,1352]))
    for _ in range(120):
        x=R.choice([R.uniform(-10,150),R.uniform(380,760),R.uniform(700,1090)]); h=R.uniform(26,96); d=R.uniform(-26,30); y=ry(x)+10; t=NR if R.random()<.8 else J3; s+=p(f'M{x-3:.0f} {y:.0f}Q{x+d*.2:.0f} {y-h*.6:.0f} {x+d:.0f} {y-h:.0f}Q{x+d*.2+5:.0f} {y-h*.55:.0f} {x+4:.0f} {y:.0f}Z',t)
    if PERSO: s+=au(262,1086,1.95,homme(0,lum=J1,vers=(1.7,-.8)))
    C['rive']=s[q0:]
    s+=''.join(tr(f'M{x} {y}q{11*k} {-9*k} {19*k} {2*k}q{10*k} {-11*k} {21*k} {-3*k}',J8,3.4) for x,y,k in ((560,196,1.),(470,268,.8),(608,300,.7),(900,120,.8)))
    q0=len(s)
    for i_,P in enumerate(((-30,-60,60,150,40,430),(30,-60,150,120,150,330),(110,-60,240,70,262,228),(200,-60,330,30,372,150),(-40,40,10,260,-6,560),(300,-60,430,-10,478,70))): s+=g(f'rotate({vent*math.sin(1.1*onde+i_*1.3):.3f} {P[0]} {P[1]})',branche(P,R,NR,J3)) if vent else branche(P,R,NR,J3)
    C['saule']=s[q0:]
    return s+poussiere(50,(420,250,1000,1100),J0,4)
if __name__=='__main__':
    for n in CJ: rend_nuit(f'melange-{n}',globals()['p'+n](),*LUM[int(n)])
