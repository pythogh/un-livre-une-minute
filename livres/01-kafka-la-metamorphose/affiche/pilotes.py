"""Livre 1 · plans pilotes en affiche : 1-2 (le lit), 4 → 5 (le costume, la montre, le train), 22 (le costume tombe).
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/pilotes.py [instants…]   sans argument : rendu complet"""
import math, random, sys
from functools import lru_cache
import numpy as np
from affiche import *
from affiche import _f

OR, VT, PAP, INK = '#ff6c2f', '#00a35a', '#f6e8cb', '#241e21'
ORF, VF, VN, SAB = '#b8431a', '#0b5a3c', '#12352a', '#e6d0a4'
S, C = math.sin, math.cos
OUT = 'out/kafka-pilotes'


# ------------------------------------------------------------ éléments récurrents
def patte(x, y, a, s=1, col=INK, larg=1):
    """Une patte articulée. a : angles (degrés) de la cuisse, du tibia, du tarse ; longueurs fixes."""
    q = ''; L = (150*s, 205*s, 105*s); W_ = ((21, 30, 17), (17, 13, 8), (8, 7, 4)); P = [(x, y)]
    for l, b in zip(L, a): P.append((P[-1][0]+l*C(math.radians(b)), P[-1][1]+l*S(math.radians(b))))
    for i, (l, b) in enumerate(zip(L, a)):
        ux, uy = C(math.radians(b)), S(math.radians(b)); f = lambda u, v: (P[i][0]+ux*u*l-uy*v*s*larg, P[i][1]+uy*u*l+ux*v*s*larg); w0, w1, w2 = W_[i]
        q += p(poly(lissage([f(-.03, w0*.8), f(.4, w1), f(1, w2), f(1.03, 0), f(1, -w2), f(.4, -w1), f(-.03, -w0*.8)], 8)), col)
        if i == 1:
            sg = 1 if ((a[1]-a[0]+180) % 360)-180 > 0 else -1
            for u in (.3, .5, .7, .88): q += p(poly([f(u-.045, -sg*8), f(u+.09, -sg*32), f(u+.045, -sg*6)]), col)
        if i == 2:
            for u in (.3, .62): q += p(poly([f(u-.05, 9), f(u+.04, 13), f(u+.08, 0), f(u+.04, -13), f(u-.05, -9)]), col)
            q += fil([f(1, 0), f(1.22, 11)], col, 5*s)+fil([f(1, 0), f(1.22, -11)], col, 5*s)
    return q


@lru_cache(None)
def veines(x0, x1, y0, y1, n, seed, c, op):
    r = random.Random(seed); q = ''
    for _ in range(n):
        x, y, l = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(60, 260); d = r.uniform(-7, 7)
        q += tr(f'M{x:.0f} {y:.0f}q{d:.0f} {l/2:.0f} 0 {l:.0f}', c, r.choice((3, 4, 5)), op)
    return q


def motif(x, y, c, k=1):
    """Le papier peint de la famille Samsa : une tige, deux feuilles, trois baies."""
    return g(f'translate({x} {y}) scale({k})', p('M-4 46V-6H4V46Z', c)+p('M0 34C-34 30 -42 4 -38 -12C-14 -8 0 10 0 34Z', c)+p('M0 34C34 30 42 4 38 -12C14 -8 0 10 0 34Z', c)+el(0, -22, 10, 13, c)+el(-22, -34, 7, 7, c)+el(22, -34, 7, 7, c))


@lru_cache(None)
def mur(fond_, trait, x0, x1, y0, y1):
    q = p(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', fond_); j = 0
    for y in range(y0+60, y1, 150):
        for x in range(x0+60+(75 if j % 2 else 0), x1, 150): q += motif(x, y, trait, .9)
        j += 1
    return q


# ------------------------------------------------------------ 1 et 2 : le lit vu d'en haut
CX, Y0, Y1 = 540, 442, 1262
def bord(v, f, k, t):
    """Un point de la couverture. v : du haut vers le bas ; f : de -1 à 1 ; k : 0 = couverture, 1 = carapace."""
    a = 296+6*S(9*v+1)+5*S(23*v)-(26*max(0, (v-.95)/.05)**2); e = max(0., S(math.pi*(.17+.83*v)))**.47*338
    gonfle = 1+.012*S(2.6*t)+.05*rampe(1.75, 2.6, t)*S(math.pi*v)
    x = CX+f*mix(a, e, k)*gonfle; y = mix(Y0, Y1, v)
    return x, y+mix(9*S(f*5+2)*v, 62*f*f*(1-v)**2-14*(1-v), k)


def bande(f0, f1, k, t, c, n=34):
    V = np.linspace(0, 1, n); return p(poly([bord(v, f0, k, t) for v in V]+[bord(v, f1, k, t) for v in V[::-1]]), c)


# côté, hauteur de la hanche, angles repliés → ouverts, instant du départ
PATTES = [(1, .15, (-50, 40, 95), (-32, -70, -38), 2.70), (-1, .15, (-50, 40, 95), (-30, -74, -46), 2.84), (1, .40, (-90, 95, 180), (-22, 30, 4), 2.98),
          (-1, .38, (-90, 95, 180), (-26, 24, 0), 3.14), (-1, .66, (-60, 120, 200), (26, 74, 50), 3.30), (1, .68, (-60, 120, 200), (30, 68, 40), 3.42)]


def rabat(t, k):
    F = np.linspace(-1, 1, 24)
    haut = [(bord(0, f*1.02, k, t)[0], bord(0, f, k, t)[1]-mix(30, 34, k)+6*S(4*f)) for f in F]
    bas = [(bord(.075, f*1.02, k, t)[0], bord(.075, f, k, t)[1]+5*S(6*f+1)) for f in F]
    return haut, bas


def lit(t):
    k = sort(2.45, 3.35, t)
    s = p('M-200 -200H1300V1600H-200Z', OR)
    for i in range(-4, 14): s += tr(f'M{i*124-68} -200L{i*124+40} 1600', ORF, 6)
    for i, (x, y) in enumerate([(70, 210), (190, 980), (930, 420), (1000, 1110), (60, 1240), (880, 90)]): s += tr(f'M{x-58} {y}l120 -8', ORF, 6)
    s += veines(-20, 1100, 0, 1300, 26, 3, ORF, .5)
    q = p('M262 118H858V1370H262Z', ORF)                                            # ombre du lit au sol
    q += p('M226 70H854V126H226Z', INK)+p('M248 120H832V1322H248Z', SAB)+p('M226 1306H854V1366H226Z', INK)+tr('M246 84H834', OR, 4)+tr('M246 1320H834', OR, 4)
    q += tr('M292 160Q320 240 288 330M792 170Q770 260 796 372', '#c9ae7c', 5)
    ry = 1+.02*S(2.6*t)
    q += p(poly(lissage([(322, 176), (430, 158), (650, 160), (764, 180), (780, 280), (758, 400), (640, 412), (430, 414), (324, 396), (304, 284)], 8)), '#c9ae7c')
    q += p(poly(lissage([(316, 166), (430, 150), (650, 150), (758, 170), (770, 270), (748, 388), (640, 400), (430, 402), (320, 384), (300, 274)], 8)), '#fdf5e2')
    q += tr('M344 200Q392 226 432 228M352 356Q400 338 436 332M730 196Q690 222 652 226M722 352Q684 340 650 332', SAB, 6)
    hoche = 5*S(1.3*t)*(1-k)+3*S(5*t)*k
    an = sort(3.3, 4.0, t)                                                            # deux mèches s'allongent
    tete = ''
    for sg in (-1, 1): 
        n = [(540+sg*(24+90*u*an+34*u*u*an), 236-205*an*u+70*an*u*u+(7*S(6*t+4*u+sg))*u*an) for u in np.linspace(0, 1, 16)]
        tete += fil(n, INK, 9)
    tete += p(poly(lissage([(540, 214), (592, 222), (628, 262), (640, 322), (630, 392), (600, 440), (480, 440), (450, 392), (440, 322), (452, 262), (488, 222)], 8)), INK)
    tete += tr('M548 226Q560 268 552 330', SAB, 5)+tr('M482 262Q466 300 470 350M596 258Q614 296 612 344', '#4b4140', 5)
    q += g(f'rotate({hoche:.2f} 540 430)', tete)
    pt = om = ''
    for sg, v, A0, A1, d in PATTES:
        o = sort(d, d+.5, t); tard = d == 2.70
        if tard: o = max(o, .62*sort(2.0, 2.4, t))
        if o <= 0: continue
        x, y = bord(v, .60*sg, k, t); x -= sg*150*(1-o)
        b = [mix(a0, a1, min(1, o*1.02))+ (9, 15, 22)[i]*S(4.3*t+d*9+i*.9)*rampe(d+.35, d+.8, t) for i, (a0, a1) in enumerate(zip(A0, A1))]
        if sg < 0: b = [180-c for c in b]
        pt += patte(x, y, b, 1.12); om += patte(x+26, y+34, b, 1.12, '#8f3515')
    q += om+pt
    V = np.linspace(0, 1, 40); F = np.linspace(-1, 1, 24)
    tour = [bord(v, -1, k, t) for v in V]+[bord(1, f, k, t) for f in F]+[bord(v, 1, k, t) for v in V[::-1]]+[bord(0, f, k, t) for f in F[::-1]]
    q += g('translate(18 24)', p(poly(tour), '#8f3515'), .85)
    q += p(poly(tour), VT)
    B = np.linspace(-1, 1, 16)
    for i in range(0, 15, 2): q += bande(B[i], B[i+1], k, t, VF)
    o = rampe(2.55, 3.2, t); lx = [bord(v, 0, k, t) for v in V]                        # le pli du milieu devient la fente des élytres
    q += p(poly([(x-3-3*o-9*o*v**3, y) for (x, y), v in zip(lx, V)]+[(x+3+3*o+9*o*v**3, y) for (x, y), v in zip(lx[::-1], V[::-1])]), INK)
    q += g('', p(poly([bord(v, -.80, k, t) for v in np.linspace(.12, .62, 20)]+[bord(v, -.80+.13*S(math.pi*(v-.12)/.5), k, t) for v in np.linspace(.62, .12, 20)]), PAP), rampe(3.0, 3.6, t))
    haut, bas = rabat(t, k)                                                            # le rabat du drap
    q += p(poly(haut+[(x, y+13) for x, y in bas[::-1]]), INK, op=.35)+p(poly(haut+bas[::-1]), '#fdf5e2')+fil([(x, y-16) for x, y in bas], SAB, 5)
    s += g('rotate(-7 540 690)', q)
    # le jour traverse la chambre ; le coin sombre ne part jamais tout à fait
    d = mix(620, -90, douce(.0, 2.3, t))-30*rampe(2.6, 4.86, t)
    s += p(f'M-210 -210H1300V{d-54:.0f}L-210 {d+804:.0f}Z', INK, op=.74)
    z = 1.10-.13*douce(0, 3.0, t)-.02*rampe(2.6, 4.86, t); return g(f'translate(540 690) scale({z:.4f}) translate(-540 -690)', s)


# ------------------------------------------------------------ le costume, dessiné une fois pour 4 et 22
HX, HY = 400, 372                                          # le col du costume, dans la chambre
VESTE = [(-46, -22, 1), (-96, 8), (-168, 44), (-206, 104), (-222, 260), (-226, 420), (-218, 532, 1), (-156, 540, 1), (-150, 610), (-146, 668, 1), (-70, 682), (0, 676), (70, 682), (146, 668, 1), (150, 610), (156, 540, 1), (218, 532, 1), (226, 420), (222, 260), (206, 104), (168, 44), (96, 8), (46, -22, 1)]
MELON = [(-150, 0, 1), (-134, -20), (-100, -20, 1), (-98, -78), (-66, -128), (0, -144), (66, -128), (98, -78), (100, -20, 1), (134, -20), (150, 0, 1), (100, 17), (0, 22), (-100, 17)]


def costume(F, gilet=1, lum=1):
    """F déplace chaque point : le tissu tombe point par point."""
    P = lambda pts, c, n=10: p(poly([F(*q) for q in lissage(pts, n)]), c)
    T = lambda pts, c, w: fil([F(x, y) for x, y in pts], c, w)
    seg = lambda *a: [tuple(np.array(a[i])*(1-u)+np.array(a[i+1])*u) for i in range(len(a)-1) for u in np.linspace(0, 1, 10)]
    cl = lambda c: teinte(INK, c, lum)
    s = P(VESTE, INK)
    s += P([(-44, -22, 1), (44, -22, 1), (62, 120), (54, 330), (34, 452, 1), (0, 494, 1), (-34, 452, 1), (-54, 330), (-62, 120)], cl(OR))
    for x in (-36, -18, 18, 36): s += T(seg((x*.9, 150), (x*.95, 440)), cl(ORF), 5)
    s += T(seg((0, 236), (0, 486)), cl(ORF), 6)
    for y in (286, 346, 406): s += P([(5, y), (12, y-7), (19, y), (12, y+7)], INK, 4)
    s += P([(-44, -26, 1), (44, -26, 1), (40, 90), (0, 236, 1), (-40, 90)], cl(PAP))
    s += P([(-15, 6, 1), (15, 6, 1), (11, 34, 1), (23, 160, 1), (0, 206, 1), (-23, 160, 1), (-11, 34, 1)], INK)
    s += P([(-46, -30, 1), (0, 10, 1), (-26, 44, 1), (-58, -6, 1)], cl('#fdf5e2'))+P([(46, -30, 1), (0, 10, 1), (26, 44, 1), (58, -6, 1)], cl('#fdf5e2'))
    for g_ in (-1, 1):                                         # revers, manches, poche : de rares filets clairs
        s += P([(g_*50, -22, 1), (g_*92, 18, 1), (g_*108, 96, 1), (g_*82, 112, 1), (g_*98, 148, 1), (g_*44, 330, 1), (g_*56, 120)], '#3b3134')
        s += T(seg((g_*98, 148), (g_*44, 330)), cl('#8a6a55'), 4)
        s += T(seg((g_*150, 170), (g_*158, 360), (g_*156, 540)), '#54474a', 5)
    s += T(seg((-206, 112), (-219, 300), (-221, 420), (-214, 526)), cl(OR), 5)+T(seg((74, 440), (128, 432)), '#54474a', 5)
    return s


def melon(x, y, a=0, k=1, lum=1):
    q = p(poly(lissage(MELON, 8)), INK)+p('M-100 -44Q0 -28 100 -44V-20Q0 -4 -100 -20Z', teinte(INK, OR, lum))+tr('M-78 -78Q-62 -112 -28 -124', teinte(INK, PAP, lum*.8), 6)
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k})', q)


def battant3d(hx, hz, phi, w, h, T, oeil, F, sol=0, clair=VT, sombre='#075c3c', trait=VF, bord=1., barres=(125, 161, 745, 781), plaque=440, n=6):
    """Un battant de porte qui a une épaisseur : ses deux faces et ses deux tranches, vues de l'œil. Le même calcul pour toutes les portes du livre.
    (hx, hz) : le gond, z vers le fond. phi : direction du battant (degrés, 0 = vers la droite). T : épaisseur, à 90 degrés du battant. oeil : (x, y), à la distance F.
    Renvoie (dessin, proj) ; proj(u, q, y) : u du gond au bord libre, q dans l'épaisseur, y hauteur."""
    a = math.radians(phi); ox, oy = oeil; sg = 1 if T > 0 else -1
    M3 = lambda u, q, y: (hx+u*C(a)-q*S(a), sol-y, hz+u*S(a)+q*C(a))
    def pr(u, q, y): X, Y, Z = M3(u, q, y); k = F/(F+Z); return ox+(X-ox)*k, oy+(Y-oy)*k
    vu = lambda P0, N: (ox-P0[0])*N[0]+(-F-P0[2])*N[1] > 0       # la face regarde-t-elle l'œil ?
    d = ''; W2 = max(3, 5*h/915)
    for q, N in ((0, (sg*S(a), -sg*C(a))), (T, (-sg*S(a), sg*C(a)))):
        if not vu(M3(0, q, 0), N): continue
        jour = abs(C(a)); d += p(poly([pr(0, q, h), pr(w, q, h), pr(w, q, 0), pr(0, q, 0)]), teinte(sombre, clair, jour))
        for i in range(1, n): d += fil([pr(w*i/n, q, h), pr(w*i/n, q, 0)], trait, W2)
        for y in barres: d += fil([pr(0, q, y), pr(w, q, y)], INK, W2+1)
        if plaque:
            c, r, b = pr(w*.893, q, plaque), pr(w*.893+10, q, plaque), pr(w*.893, q, plaque-10); K = LK*h/915*.72
            d += g(f'matrix({(r[0]-c[0])/10:.4f} {(r[1]-c[1])/10:.4f} {(b[0]-c[0])/10:.4f} {(b[1]-c[1])/10:.4f} {c[0]:.1f} {c[1]:.1f})', g(f'scale({K/LK:.4f}) translate({-LX} {-LY})', serrure()))
        d += tr(poly([pr(0, q, h), pr(w, q, h), pr(w, q, 0), pr(0, q, 0)]), INK, W2+1)
    for u, N in ((w, (C(a), S(a))), (0, (-C(a), -S(a)))):          # les tranches : du bois clair, un filet, la têtière de la serrure
        if not vu(M3(u, 0, 0), N): continue
        Q_ = [pr(u, 0, h), pr(u, T, h), pr(u, T, 0), pr(u, 0, 0)]; d += p(poly(Q_), teinte(VT, PAP, .42*bord))+p(poly([pr(u, T*.68, h), pr(u, T, h), pr(u, T, 0), pr(u, T*.68, 0)]), teinte(VT, PAP, .12*bord))
        if u and plaque: d += p(poly([pr(u, T*.22, plaque+58), pr(u, T*.78, plaque+58), pr(u, T*.78, plaque-58), pr(u, T*.22, plaque-58)]), OR)+fil([pr(u, T*.5, plaque+18), pr(u, T*.5, plaque-18)], INK, W2+2)
        if not u:
            for y in (h*.86, h*.16): d += p(poly([pr(u, 0, y+46), pr(u, T*.62, y+46), pr(u, T*.62, y-46), pr(u, 0, y-46)]), INK)
        d += tr(poly(Q_), INK, W2+1)
    return d, pr


OV = [(math.sin(a)*(228+18*math.cos(a)), 330-math.cos(a)*372) for a in np.linspace(0, 2*math.pi, 90)[:-1]]   # la carapace
_v, _o = contour(lissage(VESTE, 10)), contour(OV)
_m = contour(lissage(MELON, 8)); _t = contour([(98*S(a), -62-82*C(a)) for a in np.linspace(0, 2*math.pi, 60)[:-1]])
OMB = [(1, 90, (-90, 60, 120), (-58, -92, -70)), (-1, 90, (-90, 60, 120), (-44, -80, -52)), (1, 300, (-90, 95, 170), (-38, 66, 84)), (-1, 300, (-90, 95, 170), (-22, 30, 6)), (1, 520, (-60, 120, 200), (12, 98, 76)), (-1, 520, (-60, 120, 200), (28, 72, 46))]


def ombre(K, k, t, c, bal=0, F=None, chapeau=(0, 0, 0)):
    """L'ombre du costume. k : 0 = costume, 1 = insecte ; K : ouverture de chaque patte."""
    q = ''; dy = 118*k
    for (sg, y, A0, A1), o in zip(OMB, K):
        if o <= .01: continue
        b = [mix(a0, a1, o)+(5, 9, 14)[i]*S(3.7*t+y*.02+sg+i)*o for i, (a0, a1) in enumerate(zip(A0, A1))]
        if sg < 0: b = [180-u for u in b]
        q += patte(sg*(170-130*(1-o)), y+20, b, 1.12, c, 1.1)
    J = mix(_v, _o, k); q += p(poly([F(*u) for u in J] if F else J), c)
    M = mix(_m, _t, k); hx, hy, ha = chapeau
    if k > .3:
        for sg in (-1, 1): q += fil([(sg*(34+70*u*(k-.3)/.7+55*u*u*(k-.3)/.7)+5*S(4*t+3*u)*u, -120+dy-150*u*(k-.3)/.7+50*u*u) for u in np.linspace(0, 1, 14)], c, 11)
    return q+g(f'translate({hx:.1f} {-96+dy+hy:.1f}) rotate({ha:.1f})', p(poly(M), c))


# ------------------------------------------------------------ la chambre : la porte, le mur, le plancher
def chambre(n=0, large=False, oeil=None):
    """n : 0 = matin, 1 = nuit."""
    c = lambda a, b: teinte(a, b, n); vt, vf, or_, orf = c(VT, '#0b5f40'), c(VF, '#0b3d2c'), c(OR, '#8c3414'), c(ORF, '#5a2412'); s = ''
    s += mur(orf, or_, -900, 2100, -900, 1700) if large else ''
    if large: s += p('M-900 -900H2100V1700H-900Z', '#0b3527', op=.72)
    s += p('M-126 1700V-330H1034V1700Z', INK)+p('M-108 1700V-312H1016V1700Z', c('#0b6b46', '#0a4230'))+p('M-62 1700V-272H970V1700Z', INK)+p('M-50 1700V-260H958V1700Z', vt)
    for i in range(1, 8): s += tr(f'M{-50+i*126} -260V1700', vf, 5)
    s += veines(-34, 944, -240, 1560, 84, 8, vf, .8)
    for y in (150, 1250): s += p(f'M-50 {y}H958V{y+74}H-50Z', vt)+tr(f'M-50 {y}H958', INK, 9)+tr(f'M-50 {y+74}H958', INK, 9)+tr(f'M-50 {y+13}H958', c('#6fcf9b', '#1c8a5c'), 4)
    s += serrure(oeil, n)
    if large:
        s += p('M-900 1700H2100V2500H-900Z', c('#7a2d12', '#2c1710'))+p('M-900 1690H2100V1712H-900Z', INK)
        for i in range(-12, 26): s += tr(f'M{540+(i-6)*120} 1712L{540+(i-6)*260} 2500', INK, 6)
    return s


LX, LY, LK = 902, 800, 1/8.2                                # la serrure dans la chambre
def almande(n=24, o=1):
    """L'œil : paupière du haut, paupière du bas. o : ouverture."""
    X = np.linspace(-218, 218, n); return [(x, -112*o*(1-(abs(x)/218)**2.1)+14*x/218) for x in X], [(x, 88*o*(1-(abs(x)/218)**2.3)+14*x/218) for x in X]


def serrure(oeil=None, n=0):
    """La plaque de la porte. oeil : (ouverture, regard x, regard y) de celui qui nous observe, ou None."""
    c = lambda a, b: teinte(a, b, n); o_, of = c(OR, '#8c3414'), c(ORF, '#5a2412'); trou = 'M-86 190A205 205 0 1 1 86 190L150 500H-150Z'
    q = p('M-318 -430Q-318 -480 -268 -480H268Q318 -480 318 -430V600Q318 650 268 650H-268Q-318 650 -318 600Z', INK)+p('M-296 -426Q-296 -458 -264 -458H264Q296 -458 296 -426V596Q296 628 264 628H-264Q-296 628 -296 596Z', o_)
    q += tr('M-262 -424H262V594H-262Z', of, 9)
    for y in (-382, 552): q += el(0, y, 27, 27, INK)+el(0, y, 19, 19, of)+tr(f'M-11 {y-9}L11 {y+9}', INK, 7)
    q += g('scale(1.09 1.06)', p(trou, INK))+p(trou, INK)
    if oeil:
        o, rx, ry = oeil; h, b = almande(24, max(.02, o)); d = p('M-300 -300H300V600H-300Z', '#8f3515')+tr('M-230 -118Q-60 -232 190 -136', INK, 20)
        d += p(poly(h+b[::-1]), '#fdf5e2')+clip(poly(h+b[::-1]), el(rx, ry, 92, 92, INK)+el(rx, ry, 82, 82, OR)+el(rx, ry, 62, 62, 'none', ORF, 7)+el(rx, ry, 42, 42, INK)+el(rx+26, ry-28, 15, 15, '#ffffff')+p(poly(h+[(x, y+26) for x, y in h[::-1]]), INK, op=.28))
        d += fil(h, INK, 17)+fil(b, INK, 7)+tr('M-150 128Q0 178 150 126', '#5c200c', 8); q += clip(trou, d)
    return g(f'translate({LX} {LY}) scale({LK:.5f})', q)


def patere(n=0, Y=(118, 268)):
    c = teinte(OR, '#d9683a', n); q = ''
    for x, y in ((HX, v) for v in Y): q += p(f'M{x-26} {y-34}H{x+26}V{y+34}H{x-26}Z', INK)+p(f'M{x-19} {y-27}H{x+19}V{y+27}H{x-19}Z', c)+el(x, y-14, 5, 5, INK)
    return q


CINTRE = lambda c: tr(f'M{HX} 282C{HX+30} 290 {HX+22} 326 {HX} 322V342', c, 9)


# ------------------------------------------------------------ 4 → 5 : la porte était celle d'un wagon
FIN_TRAIN = 3010
@lru_cache(None)
def passager(i):
    tete = 'M-44 -96Q-46 -168 0 -170Q46 -168 44 -96Q42 -52 0 -44Q-42 -52 -44 -96Z'
    ch = ('M-78 -128H78V-116H-78ZM-46 -122V-206H46V-122Z', 'M-64 -122Q-60 -196 0 -200Q60 -196 64 -122Z', 'M20 -160a30 28 0 1 0 60 0a30 28 0 1 0 -60 0Z', 'M-84 -124Q0 -146 84 -124L70 -112H-70ZM-48 -128Q-44 -190 0 -192Q44 -190 48 -128Z')[i % 4]
    return p('M-112 60Q-108 -30 -30 -46H30Q108 -30 112 60Z', INK)+p(tete, INK)+p(ch, INK)


@lru_cache(None)
def wagons():
    """Le flanc du train, dans le prolongement exact de la porte de la chambre."""
    s = ''
    for a, b in ((-1500, 1560), (1632, FIN_TRAIN)):
        s += p(f'M{a} 1700V-330H{b}V1700Z', INK)+p(f'M{a} 1700V-318H{b-12}V1700Z', '#0b6b46')
        for x in range(a+40, b-20, 84): s += tr(f'M{x} -318V1700', VF, 5)
        s += p(f'M{a} -330Q{a+10} -398 {a+90} -400H{b-90}Q{b-10} -398 {b} -330Z', INK)+tr(f'M{a+80} -384H{b-90}', OR, 6)+p(f'M{max(a, 1130)} 640H{b-12}V676H{max(a, 1130)}Z', OR)+tr(f'M{max(a, 1130)} 640H{b-12}V676H{max(a, 1130)}Z', INK, 6)
    for i, x in enumerate((-720, 1140, 1712, 2146, 2580)):
        w = 340; s += p(f'M{x-20} 4H{x+w+20}V584H{x-20}Z', INK)+p(f'M{x} 24H{x+w}V564H{x}Z', PAP)+clip(f'M{x} 24H{x+w}V564H{x}Z', p(f'M{x} 24H{x+w}V160L{x} 330Z', SAB)+g(f'translate({x+(120 if i % 2 else 210)} 652) scale(1.35)', passager(i)))+p(f'M{x-34} 566H{x+w+34}V592H{x-34}Z', '#fdf5e2')+tr(f'M{x-34} 592H{x+w+34}', INK, 6)
    return s+p(f'M1552 860H1640V900H1552Z', INK)+p(f'M{FIN_TRAIN-10} 700H{FIN_TRAIN+70}V716H{FIN_TRAIN-10}Z', INK)+el(FIN_TRAIN+84, 720, 40, 46, INK)+el(FIN_TRAIN+84, 720, 28, 34, OR)


def potence(x):
    """Le bras de fer du poteau : le cintre y pend, le chapeau est posé sur son bouton. Sans lui, le costume flotterait une fois la porte partie."""
    a = 290; q = ''
    for w, c in ((26, INK), (8, '#5a464b')): q += tr(f'M{x-8} {a}H352Q322 {a} 322 {a-26}Q322 {a-46} 342 {a-46}', c, w)+tr(f'M{x-8} {a+190}Q{x-20} {a+40} {x-190} {a+8}', c, 20 if w > 10 else 6)
    q += tr(f'M{HX-4} {a-6}V200', INK, 18)
    return q+''.join(p(f'M{x-18} {y-22}H{x+18}V{y+22}H{x-18}Z', INK)+el(x, y, 6, 6, OR) for y in (a, a+190))


@lru_cache(None)
def herbe():
    """Le talus, jusqu'au bas du cadre : des touffes, et de petites fleurs orange. De plus en plus grandes vers nous."""
    r = random.Random(4); q = p('M-900 1010Q-200 930 540 1000Q1300 1060 2200 960V2200H-900Z', '#0a4f35'); T = sorted(((r.uniform(815, 1560), r.uniform(-700, 1700)) for _ in range(900)))
    for i, (y, x) in enumerate(T):
        h = r.uniform(9, 15)*(1+(y-815)/520); k = h/15; q += tr(f'M{x:.0f} {y:.0f}q{-3*k:.1f} {-h*.6:.1f} {-8*k:.1f} {-h:.1f}M{x:.0f} {y:.0f}q{k:.1f} {-h*.8:.1f} {3*k:.1f} {-h*1.3:.1f}M{x:.0f} {y:.0f}q{4*k:.1f} {-h*.5:.1f} {10*k:.1f} {-h*.9:.1f}', '#137a50', round(2.2+k*.5, 1))
        if i % 8 == 0 and y > 850: q += tr(f'M{x+16*k:.0f} {y:.0f}q{2*k:.1f} {-h*.8:.1f} 0 {-h*1.5:.1f}', '#137a50', round(2+k*.4, 1))+el(round(x+16*k), round(y-h*1.55), round(3.6*k, 1), round(3*k, 1), OR)
    return q


def horloge(x, y, r, t):
    """L'horloge du quai : 5 h 32. Le train de 5 heures est parti."""
    m = 31+sort(10.98, 11.08, t)+amorti(t-11.08, .16, 12, 44); am, ah = math.radians(6*m), math.radians(150+m/2)
    s = p(f'M{x-13} {y}H{x+13}V1800H{x-13}Z', INK)+p(f'M{x-r*.5:.0f} {y+r+6}H{x+r*.5:.0f}V{y+r+26}H{x-r*.5:.0f}Z', INK)+el(x, y, r+22, r+22, INK)+el(x, y, r+8, r+8, VT)+el(x, y, r, r, PAP)
    for i in range(12): a = math.radians(30*i); s += fil([(x+r*(.72 if i % 3 == 0 else .82)*S(a), y-r*(.72 if i % 3 == 0 else .82)*C(a)), (x+r*.92*S(a), y-r*.92*C(a))], INK, 13 if i % 3 == 0 else 7)
    s += potence(x)
    return s+fil([(x-r*.12*S(ah), y+r*.12*C(ah)), (x+r*.52*S(ah), y-r*.52*C(ah))], INK, 17)+fil([(x-r*.15*S(am), y+r*.15*C(am)), (x+r*.80*S(am), y-r*.80*C(am))], INK, 10)+el(x, y, 13, 13, OR)


def quai(t):
    """Ce que le train cachait : le petit jour, la campagne, un quai vide."""
    s = p('M-900 -1400H2200V2200H-900Z', OR)+el(560, 420, 330, 330, PAP)
    s += p('M-900 640Q-500 520 -120 610Q260 700 620 600Q980 510 1400 640Q1700 720 2200 600V2200H-900Z', ORF)+p('M-900 800Q-400 700 100 780Q640 860 1100 760Q1600 680 2200 800V2200H-900Z', VF)+herbe()
    for x in (-330, 40, 1010): s += tr(f'M{x} 800V130', INK, 11)+tr(f'M{x-52} 176H{x+52}M{x-42} 216H{x+42}', INK, 9)
    for y in (166, 206): s += tr(f'M-900 {y+30}Q-615 {y+70} -330 {y}Q-145 {y+44} 40 {y}Q525 {y+100} 1010 {y}Q1400 {y+80} 1800 {y}', INK, 4)
    for i in range(7):                                      # la fumée qu'il laisse
        x = 1500-250*i-420*(t-10.4)*(1+.1*i); s += el(x, -190+34*S(i*2.1), 150+12*i, 74+7*i, '#ffb184')
    return s


KV = .30; POING = (188, 560)                                 # la valise : son échelle, et où la manche tient la poignée
def paniq(t): return rampe(13.60, 13.95, t)*(1-.35*rampe(15.0, 15.4, t))
def tenue(F, t, bal):
    """La valise du voyageur de commerce, au bout de la manche droite, du plan 4 au plan 6. Elle pend et se balance sur sa poignée ; sur « panique », elle tremble."""
    from lot1 import valise
    pn = paniq(t); b = -1.6*bal*(1-rampe(11.0, 12.0, t))+rampe(11.6, 12.6, t)*2.4*S(1.9*(t-11.6))*(1-.4*pn)+pn*(5.6*S(5.6*(t-13.6))+.9*S(31*t))
    x, y = F(*POING); m = poly([F(158, 540), F(219, 535), F(217, 562), F(160, 566)])
    s = g(f'translate({x+pn*1.5*S(37*t):.2f} {y+pn*1.2*S(43*t+1):.2f}) scale({KV}) rotate({b:.3f}) translate(-540 -330)', valise(t, b))
    return s+p(poly([F(157, 440), F(226, 420), F(222, 538), F(156, 544)]), INK)+p(m, '#fdf5e2')+tr(m, INK, 3)+el(*F(206, 549), 3.4, 3.4, OR)


AVANCE = (10.85, 12.45)                                      # 5 → 6 : un seul mouvement, vers la valise
def cam56(t):
    a = .80*(1+.03*_f(10.2, 11.5, t)); b = .98/KV*(1+.03*_f(12.0, 15.6, t)); v = _f(*AVANCE, t); k = mix(v, rampe(0, 1, v), .6)
    z = a*(b/a)**k; u = (1/a-1/z)/(1/a-1/b); return z, mix(520, HX+POING[0], u), mix(330, HY+POING[1]+KV*360, u)


def plan45(t, oeil=None, cam=None):
    s = ''; bal = 1.7*S(2.5*(t-6.3))*math.exp(-.35*(t-6.3))+.5*S(1.9*t)
    lune = rampe(6.3, 9.0, t); ferme = rampe(9.30, 10.34, t); k = rampe(8.22, 8.54, t)*(1-ferme)
    K = [sort(8.30+.03*j, 8.54+.03*j, t)*(1-rampe(9.04+.13*o, 9.62+.13*o, t)) for j, o in enumerate((0, 1, 2, 3, 4, 5))]   # une patte après l'autre, pendant que le train démarre
    u = max(0., (t-9.16)/1.76); dep = 3330*u**2.3                                  # le train démarre lentement, puis s'en va
    if u > 0: bal += 1.6*S(7*(t-9.16))*math.exp(-1.2*(t-9.16))+1.3*S(9*t)*rampe(9.9, 10.5, t)*(1-rampe(10.9, 11.3, t))
    bal += paniq(t)*.45*S(5.6*(t-13.6)+.5)
    if t > 9.0: s += quai(t)+horloge(880, -110, 158, t)
    tr_ = wagons()+chambre(oeil=oeil)+patere() if dep < 1500 else wagons()
    s += g(f'translate({-dep:.1f} 0)', tr_) if dep < 3320 else ''
    bout = FIN_TRAIN-12-dep
    if bout > 200: s += clip(f'M-1500 -330H{bout:.0f}V1700H-1500Z', g(f'translate({HX+206+10*lune:.1f} {HY+52}) rotate({bal*1.5:.2f} 0 -110) scale(.98)', ombre(K, k, t, '#06402c')+(g(f'translate(150 500) scale({1-k:.3f}) translate(-150 -500) translate({POING[0]} {POING[1]}) scale({KV}) translate(-540 -330)', p('M112 470Q112 420 162 420H392V372Q392 322 442 322H638Q688 322 688 372V420H918Q968 420 968 470V1050Q968 1100 918 1100H162Q112 1100 112 1050ZM430 420H650V376Q650 360 634 360H446Q430 360 430 376Z', '#06402c')) if k < .98 else '')))
    o = .78*(1-rampe(9.0, 9.5, t))
    if o > 0: s += p(f'M-10 -400H1300V{mix(-60, 80, lune):.0f}L-10 {mix(330, 470, lune):.0f}Z', '#08281d', op=round(o, 3))
    F = lambda x, y: (HX+x+(y+90)*math.tan(math.radians(-bal)), HY+y)
    s += CINTRE(INK)+costume(F)+melon(HX-4+3*bal, 196, -5+bal*.8, 1.0)
    n = [(mix(F(-46, 292)[0], F(46, 292)[0], v), mix(F(-46, 292)[1], F(46, 292)[1], v)+184*v*(1-v)) for v in np.linspace(0, 1, 60)]
    s += fil(n, INK, 17)+''.join(el(x, y, 5.5, 5.5, PAP) for x, y in regulier(n, 9))+fil([F(26, 288), F(56, 288)], INK, 9)+tenue(F, t, bal)
    if t > AVANCE[0] and not cam: z, cx, cy = cam56(t); return g(f'translate(540 640) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
    q = douce(9.0, 10.2, t); z = mix(1.02+.05*rampe(6.3, 9.2, t), .80, q)*(1+.03*_f(10.2, 11.5, t)); cx, cy = mix(540, 520, q), mix(640, 330, q)
    return g(cam or f'translate(540 640) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', s)


# ------------------------------------------------------------ 22 : le costume tombe
SOL = 1755
def chute(t):
    """Chaque point tombe à la même vitesse ; ceux du bas touchent le sol d'abord, le reste s'affaisse dessus."""
    u = max(0., t-54.16); h = 2300*u*u
    def F(x, y):
        Y = HY+y; r = max(0., min(1., (690-y)/715))             # rang du point dans le tas : l'ourlet dessous, le col dessus
        X2 = x*(1.50-.62*r)+88*S(5.2*r)*r+12; fin = SOL+14-235*r**.72-40*S(math.pi*r)*S(x*.016+1)
        y2 = Y+h; k = _f(fin-330, fin+60, y2); k = k*k*(3-2*k)
        return HX+mix(x, X2, k), min(y2, fin)
    return F


def plan22(t, jour=0, pousse=0, tourne=0, dessus='', dessous='', dehors='', cam=None, clair=1):
    """clair : la lune, 0 à 1. jour : 1 = le matin du plan 23. pousse, tourne : le tas balayé. dessus, dessous : ce qui passe devant et derrière le tas."""
    tn = t; t = min(t, 55.88)
    s = chambre(1-jour, True); K = [1-rampe(a, a+.26, t) for a in (52.86, 53.02, 53.20, 53.38, 53.58, 53.78)]
    k = 1-rampe(53.66, 54.10, t); bal = .7*S(1.7*t)*(1-rampe(53.50, 54.12, t))
    F = chute(t); u = max(0., t-54.16)
    # le rayon de lune, avec la croix de la fenêtre
    lune = 'M60 -60L1010 90V1712H60Z'
    sol_ = 'M60 1712H1010L1330 2500H-60Z'
    s += clip(lune, p('M-900 -900H2100V2500H-900Z', teinte('#1f9265', '#ffe3bd', jour), op=round((.60-.32*jour)*clair, 3)))+clip(sol_, p('M-900 1700H2100V2500H-900Z', teinte('#a8613a', OR, jour), op=round((.62+.3*jour)*clair, 3)))
    Fo = (lambda x, y: (lambda q: (q[0]-HX, q[1]-HY))(F(x, y))) if u else None
    hu = max(0., t-54.24); hh = min(2300*hu*hu, 1470); saut = 0
    if hh >= 1470: a = t-54.24-(1470/2300)**.5; saut = 70*abs(S(7.5*a))*math.exp(-4.2*a)
    roule = sort(55.02, 55.9, t); hx, hy, ha = 300*rampe(54.9, 55.7, t), hh-saut, 24*rampe(54.3, 55.0, t)+10*roule
    s += clip('M-900 -900H2100V1700H-900Z', g(f'translate({HX+206+pousse*1.15:.0f} {HY+52}) rotate({bal*1.5:.2f} 0 -110) scale(.98)', ombre(K, k, t, '#05231a', F=Fo, chapeau=(hx*.6, hy, ha))))
    # la croisée de la fenêtre et la nuit autour
    s += p('M516 12L548 17V1712H516Z', INK, op=round(.55-.33*jour, 3))+p('M60 800L1010 860V900L60 840Z', INK, op=round(.55-.33*jour, 3))+p('M516 1712H548L640 2500H596Z', INK, op=round(.55-.33*jour, 3))
    s += p('M-900 -900H2100V2500H-900ZM60 -60V1712L-60 2500H1330L1010 1712V90Z', '#171214', op=round(.80-.46*jour, 3)).replace('<path ', '<path fill-rule="evenodd" ')
    nu = rampe(55.0, 55.88, t)                                 # un nuage passe : la lune baisse
    if nu: s += p('M-900 -900H2100V2500H-900Z', '#171214', op=round(.38*nu*(1-jour), 3))
    s += patere(.35)+CINTRE(INK)
    tas_ = (el(HX+20, SOL+8, 60+330*rampe(54.5, 54.9, t), 26, INK, op=round(.8*rampe(54.16, 54.62, t), 3)) if u else '')+dessous
    tas_ += costume((lambda x, y: (HX+x+(y+90)*math.tan(math.radians(-bal)), HY+y)) if not u else F)+melon(HX-4+hx, 196+hy, -5+bal*.5+ha+tourne*2.2)
    s += g(f'translate({pousse:.1f} {-60*S(math.pi*min(1, abs(pousse)/900)) if pousse else 0:.1f})', tas_)+dessus
    z = mix(.665, .70, _f(52.24, 58.6, tn)*1.7); cy = mix(800, 975, douce(54.2, 55.1, t)); return fond(INK)+g(cam or f'translate(540 640) scale({z:.4f}) translate(-454 {-cy:.1f})', s+dehors)


def dessin(t):
    if t < 4.86: return lit(t)
    if 6.3 <= t < 11.5: return plan45(t)
    if 52.24 <= t < 55.88: return plan22(t)
    return fond(INK)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else:
        for a, b in ((0, 4.86), (6.3, 11.5), (52.24, 55.88)): rendre(dessin, OUT, a, b)
