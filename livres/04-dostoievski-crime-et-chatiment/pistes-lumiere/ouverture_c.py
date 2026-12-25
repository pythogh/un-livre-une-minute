"""Ouverture, planches 2 et 3 : des scènes qu'on comprend tout de suite (images fixes). python3 ouverture_c.py [2a 2b 3]
La 1 est dans ouverture_b.py. Le rond de lumière reste à la même place."""
import sys; CHOIX=sys.argv[1:] or ['2a','2b','3']
from ouverture_b import *
def lattes(xg,xd,y,n,R,lum):
    """Un plancher simple : quelques lames qui filent vers le fond ; lum(u) dit la couleur, u de -1 à 1."""
    s=''
    for i in range(n):
        a,b=i/n,(i+1)/n; f=lambda q,yy: (mix(xg,xd,q) if yy==y else mix(-900,1980,q)); s+=D([(f(a,y)+1,y),(f(b,y)-1,y),(f(b,1400)-5,1400),(f(a,1400)+5,1400)],lum((a+b)*1-1))
    return s
def monceau(R,haut,n=760,r=33,y0=1400):
    """Un tas d'or au premier plan ; haut(x) donne la crête."""
    P=[]
    for _ in range(n):
        x=R.uniform(-30,1110); h=haut(x); P.append((h+(y0-h)*R.random()**1.05,x))
    s=''
    xs=range(-40,1141,20); s+=D([(x,haut(x)+14) for x in xs]+[(1140,1420),(-40,1420)],'#4a2410')
    for y,x in sorted(P):
        q=max(0,min(1,(y-haut(x))/300)); a=R.uniform(-24,24); e=R.uniform(.30,.62); k=r*(.86+.35*q)
        c1,c2,c3=teinte(IV,'#a8741f',min(1,q*1.5)),teinte(OC,'#8a5a18',q),teinte(OD,'#4a2a10',q)
        s+=g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f})',el(0,k*.20,k,k*e,'#3a1a0c')+el(0,k*.13,k,k*e,c3)+el(0,0,k,k*e,c1)+el(0,0,k*.84,k*e*.82,c2)+el(0,0,k*.60,k*e*.58,c3)+el(0,k*.03,k*.55,k*e*.52,c2))
    return s
def p2a():
    """Il s'en va ; tout l'or est resté sur la table."""
    R=random.Random(4); s=fond('#1d080c')+halo(540,520,820,C4,7,.075,1.05); x0,x1,y0,y1=352,728,150,884
    # le papier peint, à peine
    for j in range(11):
        for i in range(16):
            x,y=34+i*70+(j%2)*35,60+j*78; d=math.hypot(x-540,(y-500)*.8); t=math.exp(-(max(0,d-250)/210)**2)
            if not x0-60<x<x1+60 and t>.06: s+=D([(x,y-17),(x+9,y),(x,y+17),(x-9,y)],C4,.75*t)
    s+=D([(-20,y1-34),(1100,y1-34),(1100,y1),(-20,y1)],'#3a0b14')+tr(f'M-20 {y1-34}H1100',C5,4)
    s+=lattes(120,960,y1,14,R,lambda u: R.choice([C1,C2]) if abs(u)<.42 else R.choice([C3,'#ec8a62']) if abs(u)<.56 else R.choice([C5,C4]) if abs(u)<.72 else R.choice([C7,C8,'#22090e']))
    # la porte grande ouverte, le palier en pleine lumière
    s+=bloc(x0-40,y0-40,x1-x0+80,y1-y0+40,C5,a=0)+bloc(x0-40,y0-40,12,y1-y0+40,C3,a=0)+bloc(x0-12,y0-12,x1-x0+24,y1-y0+12,C8,a=0)
    v=fond('#e4573f')+ellipse_(DX,DY,DR,((2.6,'#ec8a62'),(2.0,'#f2b48c'),(1.5,'#f5cfae'),(1.0,C1)))+D([(300,780),(800,780),(800,900),(300,900)],C2)+tr('M300 780H800',C3,4)
    s+=clip(poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]),v)
    # le battant, ouvert vers nous, avec sa tranche
    B=[(x1+2,y0),(948,y0-74),(948,y1+88),(x1+2,y1)]; f=lambda u,w: (mix(B[0][0],B[1][0],u),mix(mix(B[0][1],B[1][1],u),mix(B[3][1],B[2][1],u),w)); s+=D(B,'#4a0d17')+D([(948,y0-74),(966,y0-70),(966,y1+84),(948,y1+88)],C3)
    for a,b in ((.06,.44),(.52,.94)): s+=D([f(.18,a),f(.84,a),f(.84,b),f(.18,b)],C6)+D([f(.25,a+.03),f(.78,a+.03),f(.78,b-.03),f(.25,b-.03)],'#6d1420')
    x,y=f(.90,.50); s+=el(x,y,13,13,OC)
    # lui, qui passe la porte
    s+=D([(505,892),(575,892),(690,1400),(390,1400)],C8,.9)+lui(540,898,2.35,C1)
    # la table et le tas d'or, au premier plan : personne n'y a touché
    crete=lambda x: 1138+60*math.exp(-((x-540)/150)**2)-118*math.exp(-((x-140)/190)**2)-92*math.exp(-((x-950)/170)**2)
    s+=monceau(R,crete)
    # un collier et une montre, pris dans l'or
    P=[(60+25*q,1092+34*math.sin(q*.55)+q*5) for q in range(12)]; s+=''.join(el(a,b+4,14,14,'#3a1a0c')+el(a,b,14,14,'#e9cfae')+el(a-4,b-5,4.5,4.5,'#ffffff') for a,b in P)
    s+=g('translate(872 1104) rotate(14)',el(0,6,62,62,'#3a1a0c')+el(0,0,62,62,OD)+el(0,0,52,52,IV)+tr('M0 0V-34M0 0L22 12',C8,6)+''.join(el(42*math.cos(a*math.pi/6),42*math.sin(a*math.pi/6),3.2,3.2,C8) for a in range(12))+el(0,-74,12,14,'none',OD,7))
    return s
def feuille(x,y,w,h,r,R,t=C1):
    s=D([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],t); n=int(h/15)
    return g(f'translate({x:.0f} {y:.0f}) rotate({r:.1f})',g('translate(4 6)',D([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],C8,.6))+s+''.join(tr(f'M{-w*.36:.0f} {-h/2+14+q*13}H{w*(.36 if q%4!=3 else R.uniform(-.1,.2)):.0f}',C5,3) for q in range(n-1)))
def p2b():
    """Son idée : il l'écrit, dans son réduit, du sol au plafond. La bourse est par terre."""
    R=random.Random(9); s=fond('#1d080c'); y1=900
    s+=D([(210,y1),(210,430),(380,120),(700,120),(870,430),(870,y1)],'#571019')+halo(540,430,560,C4,6,.10)
    for a,b in (((210,430),(-60,240)),((870,430),(1140,240)),((380,120),(250,-60)),((700,120),(830,-60))): s+=tr(f'M{a[0]} {a[1]}L{b[0]} {b[1]}',C6,16)+tr(f'M{a[0]} {a[1]-7}L{b[0]} {b[1]-7}',C5,3)
    s+=lattes(210,870,y1,12,R,lambda u: R.choice([C1,C2]) if abs(u)<.30 else R.choice([C3,'#ec8a62']) if abs(u)<.45 else R.choice([C5,C4]) if abs(u)<.62 else R.choice([C7,C8]))
    # la lucarne ronde
    s+=el(DX,DY,DR+30,DR+30,C5)+el(DX,DY,DR+12,DR+12,C8)+el(DX,DY,DR,DR,C1)+tr(f'M{DX} {DY-DR}V{DY+DR}M{DX-DR} {DY}H{DX+DR}',C8,12)
    for x,y,r in ((268,520,-5),(330,640,4),(262,700,-3),(330,790,6),(812,520,5),(752,640,-4),(818,720,3),(748,790,-6),(296,392,-7),(784,392,8),(462,176,3),(618,180,-4),(262,830,4)): s+=feuille(x,y,72,94,r,R,teinte(C2,C1,R.random()))
    # la table, la lampe éteinte, les piles de papiers, lui assis de dos
    s+=bloc(262,868,556,24,'#8a1424',a=0)+tr('M262 869H818',C2,4)+bloc(286,892,20,150,C8,a=0)+bloc(774,892,20,150,C8,a=0)
    for x,n in ((336,9),(724,13)): s+=''.join(D([(x-54+R.uniform(-6,6),868-q*9),(x+54+R.uniform(-6,6),868-q*9),(x+52,860-q*9),(x-52,860-q*9)],C1 if q%2 else C2)+tr(f'M{x-52} {868-q*9}H{x+52}',C5,1.6) for q in range(n))
    dos=[(500,690,1),(486,716),(420,742),(392,800),(384,900),(396,984,1),(684,984,1),(696,900),(688,800),(660,742),(594,716),(580,690,1)]; tete_=[(500,704,1),(492,664),(482,628),(490,586),(520,562),(556,560),(590,584),(600,628),(590,664),(580,704,1)]
    lui_=''.join(g(f'translate({dx} {-2 if dx else 0})',S(dos,t)+S(tete_,t)) for dx,t in ((-4,C1),(4,C1),(0,NR)))
    lui_+=bloc(410,880,260,16,'#2f0a11',a=0)+''.join(bloc(x,880,16,150,'#2f0a11',a=0) for x in (412,466,524,582,652))+bloc(400,1024,280,26,C6,a=0)+tr('M402 1025H678',C3,4)+bloc(404,1050,20,130,NR,a=0)+bloc(656,1050,20,130,NR,a=0); s+=D([(442,1176),(638,1176),(770,1400),(310,1400)],C8,.86)+g('translate(540 1180) scale(.80) translate(-540 -1180)',lui_)
    for x,y,r in ((210,1080,18),(330,1230,-22),(120,1270,-9),(812,1110,-16),(740,1270,24)): s+=g(f'translate({x} {y}) scale(1 .6) translate({-x} {-y})',feuille(x,y,120,150,r,R))
    # l'argent, oublié dans un coin
    s+=S([(872,1330,1),(858,1270),(900,1218),(930,1196,1),(918,1172,1),(990,1172,1),(978,1196,1),(1010,1218),(1050,1270),(1036,1330,1)],C6)+tr('M926 1198H984',OC,8)+''.join(el(x,y+4,24,10,'#3a1a0c')+el(x,y,24,10,OC)+el(x,y,15,6,OD) for x,y in ((842,1336),(880,1352),(936,1346),(806,1318),(990,1356)))
    return s
def p3():
    """Au commissariat : il tend lui-même les poignets ; l'officier n'a même pas levé la tête."""
    R=random.Random(6); s=fond('#1d080c')+halo(540,470,820,C4,7,.075,1.05); y1=1096; x0,x1,ya,yb=288,792,150,800
    s+=D([(-20,y1-190),(1100,y1-190),(1100,y1),(-20,y1)],'#2f0a11')+tr(f'M-20 {y1-190}H1100',C5,8)+''.join(tr(f'M{x} {y1-176}V{y1-14}',C7,5) for x in range(40,1080,125))
    s+=lattes(-60,1140,y1,13,R,lambda u: R.choice([C1,C2,C2]) if abs(u)<.34 else R.choice([C3,'#ec8a62']) if abs(u)<.52 else R.choice([C5,C4]) if abs(u)<.7 else R.choice([C7,C8]))
    # la fenêtre à barreaux, la seule lumière
    s+=bloc(x0-40,ya-40,x1-x0+80,yb-ya+80,C5,a=0)+bloc(x0-14,ya-14,x1-x0+28,yb-ya+28,C8,a=0)
    s+=clip(poly([(x0,ya),(x1,ya),(x1,yb),(x0,yb)]),fond(C4)+ellipse_(DX,DY,DR,((2.6,'#d8382f'),(2.0,C3),(1.55,'#ec8a62'),(1.22,C2),(1.0,C1)))+''.join(tr(f'M{x0+q*(x1-x0)/6:.0f} {ya}V{yb}',C8,20) for q in range(1,6))+tr(f'M{x0} 330H{x1}M{x0} 620H{x1}',C8,16))
    s+=D([(x0-62,yb+40),(x1+62,yb+40),(x1+62,yb+66),(x0-62,yb+66)],C3)
    for q in range(1,6): x=x0+q*(x1-x0)/6; s+=D([(540+(x-540)*1.0-9,y1),(540+(x-540)+9,y1),(540+(x-540)*2.1+22,1400),(540+(x-540)*2.1-22,1400)],C8,.8)
    # lui, de profil, les deux poignets tendus
    def il(t): return figure(.29,pose=1,face=0,c=t)+membre([(1,-101),(17,-84),(38,-93)],(6.2,4.8,2.9),t)+membre([(3,-99),(20,-80),(41,-89)],(6.2,4.8,2.9),t)+S([(36,-95),(42,-99),(49,-99),(51,-96),(45,-93),(40,-90)],t)+S([(39,-91),(46,-94),(53,-93),(54,-90),(48,-87),(42,-86)],t)
    s+=D([(262,1130),(372,1130),(330,1400),(60,1400)],C8,.8)
    s+=au(318,1136,4.0,g('translate(1.1 -.9)',il(C1))+il(NR))
    # l'officier, assis à son bureau, casquette sur la tête, le nez dans son registre
    o=[(772,1000,1),(770,900),(786,828),(824,788),(872,776),(930,792),(968,850),(982,940),(984,1010,1)]
    h=[(822,792,1),(818,770),(796,764),(780,750,1),(786,734),(780,716),(788,690),(838,672),(884,690),(894,730),(884,770),(892,796,1)]
    cas=[(776,704,1),(756,716,1),(758,704),(782,690),(776,660),(800,634),(850,622),(900,640),(908,664),(894,692,1)]
    for dx,t in ((-5,C1),(0,NR)): s+=g(f'translate({dx} {-3 if dx else 0})',S(o,t)+S(h,t)+S(cas,t)+membre([(846,828),(790,912),(716,936)],(27,21,13),t))
    s+=tr('M782 688L893 690',C4,9)+D([(838,794),(906,800),(914,818),(840,812)],OC)+''.join(el(806+q*3,850+q*36,6,6,OC) for q in range(3))
    # le bureau : le registre, l'encrier, les menottes restées là
    s+=D([(590,956),(1100,956),(1100,984),(572,984)],C3)+D([(590,956),(840,956),(836,968),(582,968)],C2)+bloc(604,984,520,190,'#3a0b14',a=0)+bloc(604,984,10,190,C4,a=0)+''.join(bloc(640+q*160,1012,130,134,'#571019',a=0)+el(705+q*160,1040,9,9,OC) for q in range(3))
    s+=D([(640,956),(652,938),(716,946),(780,938),(792,956)],C1)+tr('M716 946V956',C5,3)+tr('M722 938L752 884',NR,6)+bloc(852,926,34,30,NR,a=0)
    s+=D([(596,1174),(1100,1174),(1100,1230),(560,1230)],C8,.75)
    return s
if __name__=='__main__':
    for n in CHOIX: rend(f'ouverture-{n}c',globals()['p'+n]())
