"""Chez l'usurière, le soir (plan 8) : UN décor neuf, plus grand que l'image, la lumière dans ses couleurs. Elle pèse ce qu'on lui laisse en gage ; pas de tas de pièces.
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
def comptoir8(t):
    """La table, le registre, la balance qui hésite, une montre en gage."""
    y=1010; s=F_([(-900,y),(2000,y),(2000,y+190),(-900,y+190)],T(BB,1))+F_([(180,y),(1100,y),(1210,y+190),(70,y+190)],T(BR))+F_([(392,y),(888,y),(930,y+190),(350,y+190)],'rgb(150,113,70)')
    s+=L_([(-900,y),(2000,y)],T(BR,1),4)+L_([(180,y),(1100,y)],T(O1),5)+F_([(-900,y+190),(2000,y+190),(2000,y+222),(-900,y+222)],T(N0,0))+F_([(-900,y+222),(2000,y+222),(2000,4200),(-900,4200)],T(AU,1))+L_([(70,y+191),(1210,y+191)],T(O2),4)
    for x in range(-840,2000,300): s+=F_([(x,1270),(x+240,1270),(x+240,2000),(x,2000)],T(N1,1))+L_([(x,2000),(x,1270),(x+240,1270)],T(BR,1),3)
    # le registre
    s+=F_([(236,1080),(396,1066),(556,1080),(576,1146),(396,1132),(212,1148)],T(N0,0))+F_([(244,1076),(394,1062),(394,1122),(224,1138)],T(IV))+F_([(398,1062),(548,1076),(566,1138),(398,1122)],T(O1))+''.join(L_([(258-q*4,1087+q*11),(380,1076+q*11)],T(BR),2)+L_([(412,1076+q*11),(538+q*3,1087+q*11)],T(BR),2) for q in range(4))
    # la balance
    n0=T(N0,0); a=math.radians(7*math.sin(1.7*t)*math.exp(-.10*max(0,t-21))+4*math.sin(.9*t)); x,h=858.,800.; B=150; s+=F_([(x-74,1132),(x-58,1112),(x+58,1112),(x+74,1132)],n0)+F_([(x-7,1112),(x-5,h),(x+5,h),(x+7,1112)],n0)+L_([(x-62,1114),(x+62,1114)],T(O2),3)+L_([(x-2,1106),(x-1,h+16)],T(O2),2.4)
    e=[(x-B*math.cos(a),h-B*math.sin(a)),(x+B*math.cos(a),h+B*math.sin(a))]; s+=L_(e,n0,13)+L_([(p_[0],p_[1]-3) for p_ in e],T(O2),2.6)+E_(x,h,12,12,T(O2))+E_(x,h,5,5,n0)+F_([(x-4,h-10),(x,h-46),(x+4,h-10)],n0)
    for i,(u,v) in enumerate(e):
        s+=L_([(u-52,v+176),(u,v),(u+52,v+176)],n0,2.6)+f'<path d="M{u-62:.1f} {v+176:.1f}H{u+62:.1f}C{u+50:.1f} {v+206:.1f} {u-50:.1f} {v+206:.1f} {u-62:.1f} {v+176:.1f}Z" fill="{T(O3)}"/><path d="M{u-62:.1f} {v+176:.1f}H{u+62:.1f}" stroke="{T(O1)}" stroke-width="4"/>'
        if i: s+=F_([(u-24,v+174),(u-20,v+144),(u+4,v+144),(u+8,v+174)],n0)+E_(u-8,v+142,7,5,n0)+F_([(u+14,v+174),(u+16,v+156),(u+32,v+156),(u+34,v+174)],n0)
        else: s+=E_(u,v+150,25,25,n0)+E_(u,v+150,20,20,T(IV))+L_([(u,v+150),(u,v+137)],n0,3)+L_([(u,v+150),(u+9,v+154)],n0,3)+E_(u,v+122,5,5,T(O2))
    return s
def vieille8(t):
    """Elle suit la balance des yeux : elle se penche, attend, se redresse."""
    return g(f'translate(0 {2.5*math.sin(2.1*t):.2f}) rotate({2.6*math.sin(1.25*t+.4):.3f} 560 1010)',g('translate(560 1204) scale(6.3)',usuriere_(90,40)))
def boutique(t): return fond8()+lampe8()+vieille8(t)+comptoir8(t)
