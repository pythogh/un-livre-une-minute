"""Livre 10, plans 11 à 13 : la cour, la bougie, les mirabelles, sa chevelure. Dessin validé, gardé."""
from plat import *


BX, BY = 742, 706                                                          # le pied de la mèche
def flamme(x, y, t, k=1, vent=0.):
    """Une goutte de lumière qui respire. vent : le souffle qui la couche."""
    if k < .03: return ''
    a = (4*S(t*7)+2.5*S(t*12.7))*(1+2*vent)+62*vent*k; h = (88+5*S(t*9))*k*(1-.35*vent); l = 19*k
    g_ = lambda e, dy, c: p(f'M{x} {y+3*k-dy:.1f}C{x-l*1.25*e:.1f} {y-2*k-dy:.1f} {x-l*1.05*e+a*.18:.1f} {y-h*.42*e-dy:.1f} {x+a*.55*e:.1f} {y-h*.72*e-dy:.1f}Q{x+a*.8*e:.1f} {y-h*.88*e-dy:.1f} {x+a*e:.1f} {y-h*e-dy:.1f}Q{x+a*.7*e+l*.5*e:.1f} {y-h*.74*e-dy:.1f} {x+l*.95*e+a*.22:.1f} {y-h*.40*e-dy:.1f}C{x+l*1.25*e:.1f} {y-h*.12*e-dy:.1f} {x+l*.9*e:.1f} {y+2*k-dy:.1f} {x} {y+3*k-dy:.1f}Z', c)
    return lueur(x, y-h*.45, 120*k, .8)+g_(1, 0, '#ef9a78')+g_(.78, 1.5*k, PA)+g_(.40, 1*k, '#f3b79c')
def bougie(t, k=1, lum=1, vent=0., braise=0.):
    """Un bougeoir de laiton, une chandelle qui a coulé. (BX, BY) : la pointe de la mèche. braise : le rouge qui reste au bout."""
    q = lambda c: eteins(c, 1-lum) if lum < 1 else c; X = BX
    s = tr(f'M{X+70} 866Q{X+122} 846 {X+116} 876Q{X+108} 898 {X+60} 880', q(RM), 11)+tr(f'M{X+70} 863Q{X+118} 845 {X+113} 871', q(RD), 4)
    s += el(X, 874, 90, 17, q(BOR))+el(X, 868, 90, 17, q(RM))+el(X, 866, 74, 12, q('#6e352d'))+p(f'M{X-90} 868A90 17 0 0 1 {X-10} 851A74 12 0 0 0 {X-74} 866Z', q(RD))
    s += p(f'M{X-33} 838V862Q{X} 873 {X+33} 862V838Z', q(RM))+p(f'M{X-33} 838V862Q{X-24} 866 {X-16} 867V838Z', q(RD))+el(X, 838, 35, 8, q(RD))+el(X, 838, 28, 6, q('#6e352d'))
    s += p(f'M{X-23} 838V734Q{X-24} 726 {X-13} 727Q{X} 733 {X+12} 725Q{X+24} 723 {X+23} 734V838Q{X} 845 {X-23} 838Z', q(PA))+p(f'M{X+6} 730Q{X+22} 722 {X+23} 734V838Q{X+14} 842 {X+7} 842Z', q(RL))+p(f'M{X-23} 742Q{X-31} 748 {X-29} 772Q{X-28} 790 {X-23} 788ZM{X+23} 736Q{X+32} 742 {X+31} 782Q{X+30} 806 {X+23} 802Z', q(PA))+p(f'M{X+23} 760Q{X+28} 772 {X+26} 800L{X+23} 802Z', q(RL))+el(X, 730, 17, 4.6, q('#f3cbb8'))
    s += tr(f'M{X} 731Q{X-2} 718 {X} {BY}', NN if braise <= 0 else teinte(NN, '#5a2a27', .6), 5)
    if braise > 0: s += lueur(X, BY, 54, .9*braise, 'lueurr')+el(X, BY+1, 4.6, 6, teinte(NN, '#ef6a4a', braise))
    return s+flamme(X, BY+2, t, k, vent)
MIR = [(560, 866, 25), (604, 876, 27), (586, 838, 25), (632, 850, 24), (888, 872, 27), (934, 880, 25), (966, 866, 26), (912, 846, 25), (946, 838, 24), (520, 880, 24)]
def mirabelle(x, y, r, a=0, lum=1): q = lambda c: teinte(NN, c, lum); return el(x+5, y+r-3, r, 6, NN, op=.6)+g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f})', el(0, 0, r, r*.96, q(RD))+p(forme([(-r*.2, -r*.9), (r*.7, -r*.6), (r*.88, .1*r), (r*.3, r*.72), (r*.1, -.1*r)]), q(RS))+el(r*.42, -r*.4, r*.17, r*.17, q(PA))+tr(f'M0 {-r*.9:.1f}Q3 {-r*1.25:.1f} 10 {-r*1.4:.1f}', q(RB), 4))
def chevelure(t, k=1):
    """Sa chevelure, de dos : une seule masse souple, qui finit en voile et sort du cadre vers nous."""
    v = 7*S(t*1.4); M = forme([(396, 366), (322, 388), (284, 452), (292, 540), (300, 604), (262, 690), (238+v, 790), (262+v, 880), (300+v*1.4, 985), (356+v*1.6, 930), (404+v*1.5, 1010), (452+v*1.3, 940), (500+v, 985), (532+v*.6, 870), (548, 750), (524, 664), (488, 596), (504, 530), (508, 450), (466, 386)])
    s = p(M, CA)+clip(M, ''.join(voile(onde(spline([(400+dx*.3, 372), (396+dx, 470), (392+dx*1.45, 640), (396+dx*1.7+v, 820), (400+dx*1.5+v*1.4, 1030)], 50), t, 6, 5, 1.6, i), w, t, co, 5, 20+i, .55, 1.0, bouts=(.5, .6)) for i, (dx, w, co) in enumerate(((-84, 90, (CF, CA, CF, CA, CF)), (-46, 84, (CA, CV, CA, CF, CV)), (4, 90, VIF), (52, 84, (CV, '#e8505a', CV, CA, CV)), (88, 62, ('#f07f7a', CV, '#e8505a', CV, RS))))))
    return s
def queue(t):
    """La mèche qui sort du cadre : c'est elle qu'on suivait dans la ruelle."""
    v = 7*S(t*1.4); P = spline([(440+v, 860), (470+v, 1000), (400, 1130), (520, 1260), (420, 1420), (600, 1560)], 90); return onde(P, t, 14, 6), np.linspace(200, 150, 90)
def cour(t, sans=False, table=True):
    s = rect(-900, -700, 2900, 2800, '#2a0c10')
    s += p(cale([(-900, 120), (2000, 120), (2000, 1010), (-900, 1010)], 4, 101), '#7a2f28')+lueur(BX, BY-40, 640, .95)
    r = random.Random(17)
    for i in range(38): x, y = r.uniform(-200, 1180), r.uniform(190, 830); w = r.uniform(60, 130); s += p(cale([(x, y), (x+w, y+r.uniform(-4, 4)), (x+w, y+r.uniform(30, 46)), (x, y+38)], 5, 110+i), r.choice((BF, BF, RM, '#8d3b31')), op=.5)
    s += boite(-60, 330, 190, 460, '#1b080b', 5, 151)+boite(-60, 310, 214, 26, '#43171a', 4, 152)         # une porte, dans l'ombre
    if not sans and t > 28.55: s += ombre_mur(t)
    s += p(cale([(-900, -700), (2000, -700), (2000, 96), (-900, 96)], 3, 160), '#1a070b')
    s += p(cale([(-300, 40), (1380, 40), (1240, 214), (-160, 214)], 5, 161), '#3c1417')+''.join(p(cale([(-260+i*118, 40), (-206+i*118, 40), (-126+i*104, 210), (-172+i*104, 210)], 4, 162+i), '#54201d') for i in range(13))
    s += boite(-300, 206, 1700, 34, RB, 5, 180)+boite(-300, 230, 1700, 10, RD, 3, 181)
    for x in (24, 1010): s += boite(x, 220, 44, 800, '#2a0d10', 4, 182+x)+boite(x+(36 if x < 500 else -2), 240, 8, 640, RD, 2, 184+x)
    if table:
        s += p(cale([(150, 872), (1120, 862), (1300, 1000), (30, 1010)], 4, 190), RM)+p(cale([(420, 868), (1080, 862), (1200, 960), (360, 968)], 6, 191), RD)+boite(20, 1002, 1300, 44, RB, 4, 192)+rect(-900, 1040, 2900, 1200, '#170609')
        s += ''.join(p(cale([(60+i*250, 1046), (120+i*250, 1046), (110+i*250, 1400), (70+i*250, 1400)], 3, 193+i), '#240a0d') for i in (0, 4))
        s += p(forme([(840, 878), (860, 912, 1), (990, 912, 1), (1012, 876), (930, 892)]), RB)
        for i, (x, y, q) in enumerate(MIR): s += mirabelle(x, y, q)
        x, y, a = roule(t); s += mirabelle(x, y, 27, a) if t < 31 else ''
        s += bougie(t)
    return s
def roule(t):
    """Une mirabelle roule au bord et tombe."""
    u = max(0, t-28.95); x = 660+90*rampe(0, 1.0, u)*u; y = 884+128*_f(0, .85, u)**1.5; a = (y-884)*2.1+(x-660)*1.4
    if u > .85: v = u-.85; y = 1012+120*v+1500*v*v; a += v*300
    return x, y, a
def elle(t):
    """De dos, sans âge : des épaules, un fichu clair, sa chevelure."""
    b = 3*S(t*1.8); s = p(forme([(330, 640+b), (232, 668+b), (176, 742), (160, 880), (150, 1060), (60, 2300, 1), (760, 2300, 1), (650, 1060), (640, 880), (618, 740), (560, 664+b), (470, 638+b)]), '#2c0b10')
    s += p(forme([(560, 664+b), (618, 740), (640, 880), (650, 1060), (640, 1064), (631, 892), (610, 746), (552, 668+b)]), RS)
    return s+p(forme([(330, 640+b), (262, 668+b), (240, 720), (390, 800), (560, 716), (530, 662+b), (470, 638+b)]), RV)
def ombre_mur(t):
    """Il se dresse derrière elle : son ombre monte sur le mur et finit par le couvrir."""
    e = zoom(860, 3400, rampe(29.45, 30.35, t)); y = mix(1960, 1190, rampe(28.55, 29.5, t))+1150*rampe(29.45, 30.35, t); return groupe(dos(mix(742, 600, rampe(29.4, 30.35, t)), y, e, NN), .95)
