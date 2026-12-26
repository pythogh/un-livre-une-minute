"""Chez l'usurière, le soir (plan 8) : UN décor neuf, plus grand que l'image, la lumière dans ses couleurs. Elle compte son or : des piles bien rangées, un coffret qui déborde, des billets, des bijoux.
(640, 250) : le sommet de l'abat-jour, dont les plis répondent à ceux de la cocarde du plan 7."""
import functools
from cage import *
from cage import T,F_,L_,E_,TOUT_,fleur
AX8,AY8=640.,250.
def cone(a,y): return [(AX8-a*(y-AY8)/130,y),(AX8+a*(y-AY8)/130,y)]
@functools.lru_cache(None)
def fond8():
    s=TOUT_(T(N1,0)); h,b=380.,2600.
    s+=F_([(AX8-150,h),(AX8+150,h),(AX8+1700,b),(AX8-1700,b)],T(O3,1))+F_([(AX8-150,h),(AX8+150,h),(AX8+1130,b),(AX8-1130,b)],T(O3))+F_([(AX8-150,h),(AX8+150,h),(AX8+640,b),(AX8-640,b)],T(O2))
    for i in range(-24,44):
        for j in range(-20,16):
            x,y=22+i*62+(j%2)*31,30+j*72; d=abs(x-AX8)-150; e=(y-380)/2220; n=0 if y<330 else 3 if d<490*e else 2 if d<980*e else 1 if d<1550*e else 0
            if 330<y<404 and d<20: continue
            s+=fleur(x,y,2.1,(T(BB,1),'rgb(56,41,38)','rgb(134,99,44)','rgb(176,134,46)')[n])
    # l'étagère des gages : quelques objets nets, chacun son étiquette rouge
    s+=F_([(-900,664),(2000,664),(2000,690),(-900,690)],T(N0,0))+F_([(-900,660),(2000,660),(2000,665),(-900,665)],T(BR,1))+F_([(AX8-330,660),(AX8+330,660),(AX8+330,665),(AX8-330,665)],T(O1))
    n0=T(N0,0); et=lambda x,y: L_([(x,y-26),(x+5,y)],T(BR,1),2)+F_([(x-6,y),(x+16,y-3),(x+20,y+27),(x-2,y+30)],T(RB))
    def pendule(x): return F_([(x-54,660),(x-54,560),(x-40,560),(x-40,520),(x,476),(x+40,520),(x+40,560),(x+54,560),(x+54,660)],n0)+E_(x,556,29,29,T(BR,1))+E_(x,556,24,24,T(N1,0))+L_([(x,556),(x,540)],T(O2,1),3)+L_([(x,556),(x+11,561)],T(O2,1),3)+et(x+30,600)
    def samovar(x): return S([(x-24,660,1),(x-16,640),(x-44,610),(x-46,560),(x-24,528),(x-14,508,1),(x+14,508,1),(x+24,528),(x+46,560),(x+44,610),(x+16,640),(x+24,660,1)],n0)+f'<path d="M{x-46} 566C{x-74} 560 {x-74} 600 {x-46} 596M{x+46} 566C{x+74} 560 {x+74} 600 {x+46} 596" fill="none" stroke="{n0}" stroke-width="7"/>'+E_(x,500,9,9,n0)+F_([(x+30,606),(x+66,606),(x+66,616),(x+58,630),(x+54,616),(x+30,616)],n0)+et(x-30,620)
    def chandelier(x): return F_([(x-30,660),(x-22,648),(x-5,644),(x-5,560),(x-18,552),(x+18,552),(x+5,560),(x+5,644),(x+22,648),(x+30,660)],n0)+F_([(x-7,552),(x-7,500),(x+7,494),(x+7,552)],T(O1,1))
    def icone(x): return F_([(x-44,660),(x-44,520),(x,488),(x+44,520),(x+44,660)],n0)+F_([(x-34,650),(x-34,528),(x,504),(x+34,528),(x+34,650)],T(O3,1))+E_(x,574,24,24,T(O2,1))+E_(x,580,13,16,n0)+F_([(x-24,650),(x-16,606),(x+16,606),(x+24,650)],n0)
    def violon(x): return f'<g transform="translate({x} 660) rotate(9)">'+S([(-26,0,1),(-31,-28),(-15,-52),(-24,-80),(0,-96),(24,-80),(15,-52),(31,-28),(26,0,1)],n0)+F_([(-4,-90),(-3,-166),(3,-166),(4,-90)],n0)+E_(0,-168,8,8,n0)+L_([(-2,-20),(-2,-150)],T(BR,1),1.6)+'</g>'+et(x+18,600)
    for x,f in ((-560,pendule),(-330,samovar),(-120,icone),(80,violon),(236,samovar),(396,chandelier),(870,pendule),(1000,chandelier),(1130,icone),(1290,samovar),(1480,violon),(1700,pendule)): s+=f(x)
    return s
def lampe8():
    """L'abat-jour rouge, plissé : les plis partent de son sommet, un sur deux dans l'ombre."""
    s=L_([(AX8,-2600),(AX8,AY8+10)],T(N0,0),6); P=lambda a,r: (AX8+r*math.sin(a),AY8+r*math.cos(a)); G=math.radians(20); m=math.radians(49.4); bas=lambda a: 130/math.cos(a)
    for i in range(-3,3):
        a,b=max(-m,i*G),min(m,(i+1)*G); s+=F_([P(a,14),P(b,14),P(b,bas(b)),P(a,bas(a))],T(RB if i%2 else RO))
    return s+F_([P(-m,10),P(m,10),P(m,22),P(-m,22)],T(O3))+F_([(AX8-154,376),(AX8+154,376),(AX8+154,386),(AX8-154,386)],T(O2))+E_(AX8,390,40,11,T(IV))
def monnaie(x,y,r,l=2,an=0.,ep=.2,ap=.34):
    """Une pièce d'or couchée : sa tranche striée, son bord relevé, une aigle au milieu."""
    a,b=r,r*ap; e=r*ep; n0=T(N0,0); s=f'<path d="M{-a-1.6:.1f} 0V{e:.1f}A{a+1.6:.1f} {b+1.6:.1f} 0 0 0 {a+1.6:.1f} {e:.1f}V0A{a+1.6:.1f} {b+1.6:.1f} 0 0 0 {-a-1.6:.1f} 0Z" fill="{n0}"/><path d="M{-a:.1f} 0V{e:.1f}A{a:.1f} {b:.1f} 0 0 0 {a:.1f} {e:.1f}V0Z" fill="{T(O3,l)}"/>'
    s+=f'<path d="M{-a:.1f} 0V{e:.1f}A{a:.1f} {b:.1f} 0 0 0 {-a*.35:.1f} {e+b*.94:.1f}V{b*.9:.1f}Z" fill="{T(O2,l)}"/>'
    for q in range(1,12): t_=math.pi*q/12; X=a*math.cos(t_); s+=L_([(X,b*math.sin(t_)+1),(X,b*math.sin(t_)+e-1)],T(BR,l),max(.8,r*.03))
    s+=E_(0,0,a,b,T(O1,l))+E_(0,b*.05,a*.84,b*.84,T(O3,l))+E_(0,b*.1,a*.81,b*.79,T(O2,l))
    s+=f'<g transform="scale({r/40:.3f} {r/40*ap*1.15:.3f})"><path d="M0 -20L4 -12L22 -17L17 -4L24 4L9 5L5 17L0 12L-5 17L-9 5L-24 4L-17 -4L-22 -17L-4 -12Z" fill="{T(O3,l)}"/></g>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({an:.1f})">{s}</g>'
def pile(x,y,n,r,gr,l=2):
    """Une pile comptée ; chaque pièce est posée un peu de travers. (x, y) : le bas."""
    R=random.Random(gr); e=r*.2; return E_(x+r*.28,y+e+3,r*1.2,r*.4,T(N0,0))+''.join(monnaie(x+R.uniform(-2.6,2.6),y-i*e,r,l) for i in range(n))
@functools.lru_cache(None)
def coffret(x,y):
    """Un coffret ferré, ouvert, plein à ras bord ; un collier de perles en déborde. (x, y) : le coin bas gauche."""
    n0=T(N0,0); w,h=330.,136.; R=random.Random(12); s=E_(x+w/2+16,y+6,w*.6,24,n0)
    s+=S([(x+4,y-h,1),(x-10,y-h-96),(x+30,y-h-150),(x+w/2,y-h-164),(x+w-30,y-h-150),(x+w+10,y-h-96),(x+w-4,y-h,1)],n0)+S([(x+22,y-h,1),(x+10,y-h-90),(x+44,y-h-132),(x+w/2,y-h-143),(x+w-44,y-h-132),(x+w-10,y-h-90),(x+w-22,y-h,1)],T(RB))+S([(x+w*.42,y-h,1),(x+w*.45,y-h-141,1),(x+w-46,y-h-131),(x+w-13,y-h-90),(x+w-24,y-h,1)],T(RO))
    for i in range(1,6): a=x+w*i/6; s+=L_([(a,y-h-6),(x+w/2+(a-x-w/2)*.94,y-h-126)],T(RB,1),2.6)
    # le tas : des rangs de pièces, du fond vers nous
    for k in range(5):
        m=9-(k<2)*(2-k); la=w*(.60+.085*k)
        for i in range(m): u=(i+.5)/m*2-1+R.uniform(-.05,.05); s+=monnaie(x+w/2+u*la/2,y-h-46*(1-u*u)*(1-k*.17)-14+k*7,31,2,R.uniform(-20,20),.17,R.uniform(.34,.72))
    s+=F_([(x,y-h+2),(x+w,y-h+2),(x+w-8,y),(x+8,y)],n0)+F_([(x+7,y-h+9),(x+w-7,y-h+9),(x+w-15,y-7),(x+15,y-7)],T(BR))+F_([(x+w*.72,y-h+9),(x+w-7,y-h+9),(x+w-15,y-7),(x+w*.72,y-7)],T(AU))
    for q in range(3): s+=L_([(x+14,y-h+38+q*32),(x+w-14,y-h+38+q*32)],T(AU,1),2.4)
    for a in (.10,.36,.64,.90):
        X=x+w*a; s+=F_([(X-13,y-h+3),(X+13,y-h+3),(X+12,y-1),(X-12,y-1)],n0)+L_([(X-10,y-h+8),(X-9,y-6)],T(O3),2.6)+''.join(E_(X+1,y-h+22+q*31,4.6,4.6,T(O2))+E_(X+2,y-h+23.4+q*31,3,3,T(O3)) for q in range(4))
    s+=L_([(x,y-h+4),(x+w,y-h+4)],T(O2),6); X=x+w/2; s+=F_([(X-26,y-h-3),(X+26,y-h-3),(X+26,y-h+36),(X,y-h+58),(X-26,y-h+36)],n0)+F_([(X-20,y-h+3),(X+20,y-h+3),(X+20,y-h+33),(X,y-h+50),(X-20,y-h+33)],T(O2))+E_(X,y-h+20,5,5,n0)+F_([(X-2,y-h+20),(X+2,y-h+20),(X+4,y-h+36),(X-4,y-h+36)],n0)
    P=[]
    for i in range(27): u=i/26; P.append((x+w*.60+w*.24*u+4*math.sin(9*u),y-h-26+190*4*u*(1-u)*.62-14*u))
    return s+''.join(E_(a,b,8.6,8.6,n0)+E_(a,b,7.2,7.2,T(O1))+E_(a-1.6,b-1.8,4,4,T(IV)) for a,b in P)
def liasse(x,y,w,h,n,an):
    """Une liasse de billets, serrée dans un ruban rouge."""
    s=F_([(4,8),(w+8,8),(w+26,h+10),(20,h+10)],T(N0,0),.75)
    for i in range(n): e=-i*5.; s+=F_([(0,e),(w,e),(w+18,h+e),(12,h+e)],T(O1 if i%2 else IV))+L_([(12,h+e),(w+18,h+e)],T(BR),1.8)
    e=-(n-1)*5.; q=lambda u,v: (u*w+v*(12+6*u),e+v*h); s+=F_([q(.06,.12),q(.94,.12),q(.94,.88),q(.06,.88)],T(O2))+F_([q(.09,.2),q(.91,.2),q(.91,.8),q(.09,.8)],T(IV))+E_(*q(.27,.5),h*.24,h*.2,T(O3))+''.join(L_([q(.68,v),q(.87,v)],T(BR),2) for v in (.34,.5,.66))
    s+=F_([q(.44,0),q(.56,0),q(.56,1),q(.44,1)],T(RO))+F_([(q(.44,1)),(q(.56,1)),(q(.56,1)[0],h+3),(q(.44,1)[0],h+3)],T(RB)); return f'<g transform="translate({x} {y}) rotate({an})">{s}</g>'
@functools.lru_cache(None)
def comptoir_fixe():
    """Le bureau : un tapis rouge bordé d'or, un chant sculpté, des tiroirs à boutons dorés ; dessus, sa fortune."""
    y=1000; n0=T(N0,0); s=F_([(-900,y),(2000,y),(2000,y+214),(-900,y+214)],T(AU,1))+F_([(110,y),(1170,y),(1330,y+214),(-50,y+214)],T(BR))
    s+=F_([(-300,y+16),(1580,y+16),(1700,y+188),(-420,y+188)],T(O3,1))+F_([(-280,y+23),(1560,y+23),(1676,y+178),(-396,y+178)],T(RB,1))+F_([(130,y+16),(1150,y+16),(1270,y+188),(10,y+188)],T(O2))+F_([(124,y+23),(1156,y+23),(1262,y+178),(18,y+178)],T(RB))+F_([(290,y+23),(990,y+23),(1064,y+178),(216,y+178)],T(RO))
    s+=F_([(-900,y+214),(2000,y+214),(2000,y+262),(-900,y+262)],n0)+F_([(-50,y+214),(1330,y+214),(1330,y+221),(-50,y+221)],T(O2))
    for a in range(-896,2000,34): s+=E_(a,y+242,12,12,T(BR if -60<a<1340 else AU,1 if not -60<a<1340 else 2))+E_(a-2,y+239,6,6,T(O3 if -60<a<1340 else BR,1 if not -60<a<1340 else 2))
    s+=F_([(-900,y+262),(2000,y+262),(2000,4200),(-900,4200)],T(AU,1))
    for a in range(-880,2000,330): s+=F_([(a,1290),(a+296,1290),(a+296,1500),(a,1500)],n0)+F_([(a+10,1300),(a+286,1300),(a+286,1490),(a+10,1490)],T(BR,1))+F_([(a+26,1316),(a+270,1316),(a+270,1474),(a+26,1474)],T(AU,1))+E_(a+148,1395,17,17,n0)+E_(a+147,1392,13,13,T(O2))+E_(a+144,1388,5,5,T(O1))
    s+=coffret(70,1096)
    for x,b,n,k in ((792,1062,15,1),(876,1058,20,2),(960,1064,11,3),(1044,1070,16,4)): s+=pile(x,b,n,39,k)
    s+=liasse(800,1122,170,54,7,-3)
    for x,b,n,k in ((492,1118,7,5),(578,1128,11,6),(664,1120,4,7)): s+=pile(x,b,n,41,k)
    for x,b,a in ((1030,1146,0),(1078,1162,0),(1128,1138,0),(420,1150,0),(470,1168,0),(716,1164,0)): s+=E_(x+8,b+12,46,15,n0)+monnaie(x,b,40)
    # une bague, une montre
    s+=f'<ellipse cx="636" cy="1163" rx="19" ry="10" fill="none" stroke="{n0}" stroke-width="8"/><ellipse cx="636" cy="1162" rx="19" ry="10" fill="none" stroke="{T(O1)}" stroke-width="4.4"/>'+F_([(622,1150),(630,1138),(644,1138),(652,1150),(637,1163)],n0)+F_([(626,1150),(632,1142),(642,1142),(648,1150),(637,1159)],T(IV))
    return s
def comptoir8(t): return comptoir_fixe()
def vieille8(t):
    """Elle avance vers son or : elle sort du fond, se penche au-dessus des piles, d'un seul mouvement lent."""
    u=max(0.,min(1.,(t-20.9)/4.6)); u=u*u*(3-2*u); k=mix(5.35,6.05,u); return g(f'translate({mix(-34,30,u):.2f} {mix(-10,22,u)+2*math.sin(2.1*t):.2f}) rotate({mix(-1.,8.,u)+.7*math.sin(1.25*t+.4):.3f} 590 1010)',g(f'translate(590 1204) scale({k:.3f})',usuriere_(90,40)))
def boutique(t): return fond8()+lampe8()+vieille8(t)+comptoir8(t)
