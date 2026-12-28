"""Livre 7 · pilotes en images fixes : 9, 15, 20 (la façade du 2 est dans facade.py).
PYTHONPATH=outils python3 livres/07-orwell-1984/affiche/pilotes.py [9 15 20]"""
import sys
import numpy as np
from shapely.geometry import LineString, Polygon, box, Point
from shapely.ops import unary_union
from commun import *
from commun import _pts
from affiche import _f
from PIL import Image
OMB = '#0b2f34'


def surf(G, c, f=lambda q: q, **k):
    """Forme shapely → tracé, chaque point passant par f."""
    s = ''
    for h in getattr(G, 'geoms', [G]):
        if h.is_empty or h.geom_type != 'Polygon': continue
        d = ''.join(poly([f(q) for q in r.coords]) for r in (h.exterior, *h.interiors)); s += p(d, c, **k).replace('<path ', '<path fill-rule="evenodd" ')
    return s


# ------------------------------------------------------------ 20 : la salle carrelée ; l'homme du Parti est derrière nous, on ne voit que son ombre
W_, H_, ZB, FO, OE, HZ = 3.7, 6.3, 10., 1270, 1.65, 905
def V3(x, y, z): return 540+FO*x/z, HZ-FO*(y-OE)/z
def pli(q):
    """Ombre projetée : au sol sous 0, sur le mur, puis elle se casse au plafond."""
    x, y = q
    if y > H_: return V3(x*(1-(y-H_)*.02), H_, ZB-(y-H_)*1.25)
    if y < 0: return V3(x, 0, ZB+y*1.9)
    return V3(x, y, ZB)
def bras20(u, doigts):
    """Le bras se lève comme un vrai bras : l'épaule l'écarte du corps, le coude plie, l'avant-bras monte, puis les doigts s'ouvrent. u : de 0 (le long du corps) à 1 (levé)."""
    from shapely import affinity
    ss = lambda k: k*k*(3-2*k); a1 = math.radians(mix(263, 183, ss(_f(0, .72, u)))); a2 = math.radians(mix(266, 104.5, ss(_f(.16, 1, u)))); E0 = np.array((-.36, 2.80)); L1, L2 = 1.44, 1.33
    c = E0+L1*np.array((math.cos(a1), math.sin(a1))); w = c+L2*np.array((math.cos(a2), math.sin(a2)))
    def manche(a, b, ra, rb): n = 12; return unary_union([Point(*(a+(b-a)*i/n)).buffer(ra+(rb-ra)*i/n) for i in range(n+1)])
    G = unary_union([manche(E0, c, .56, .43), manche(c, w, .43, .33)]); r = math.degrees(a2)-104.5
    paume = Polygon(lissage([(-2.46, 3.86), (-1.80, 3.86), (-1.66, 4.2), (-1.56, 4.66), (-1.66, 5.0), (-2.62, 5.04), (-2.72, 4.66), (-2.60, 4.2)], 8)); D = [((-2.54, 4.8), (-3.02, 6.45), .15), ((-2.29, 4.8), (-2.5, 7.0), .165), ((-2.01, 4.8), (-1.94, 7.08), .165), ((-1.73, 4.8), (-1.38, 6.6), .155)]
    m = [paume]+[LineString([a, (mix(a[0], z[0], k), mix(a[1], z[1], k))]).buffer(q) for (a, z, q), k in zip(D, [mix(.13, 1, ss(_f(i*.2, i*.2+.4, doigts))) for i in range(4)])]
    M = affinity.rotate(affinity.translate(unary_union(m), w[0]+2.13, w[1]-4.0), r, origin=(w[0], w[1]))
    return unary_union([G.buffer(.16).buffer(-.16), M.buffer(.05).buffer(-.10).buffer(.05)])
def silhouette_party(bras_=1., doigts=1., dx=0., sorti=1.):
    """bras_ : 0 le long du corps, 1 levé ; doigts : ils se déplient un à un."""
    b = lambda P, r: LineString(P).buffer(r)
    tete = Polygon(lissage([(1.02, 3.9), (.93, 4.7), (1.0, 5.3), (1.4, 5.78), (2.0, 5.86), (2.55, 5.7), (2.86, 5.2), (2.9, 4.6), (2.78, 3.9)], 8)); oreilles = Point(.92, 4.62).buffer(.2).union(Point(2.96, 4.62).buffer(.2))
    buste = Polygon(lissage([(.75, 3.98), (.2, 3.62), (-.5, 3.42), (-.98, 3.0), (-1.02, 2.4), (-.62, 1.3), (-.55, 0, 1), (-.9, -4.4, 1), (4.9, -4.4, 1), (4.6, 0, 1), (4.7, 2.8), (4.1, 3.4), (3.4, 3.66), (2.95, 3.98)], 8))
    from shapely import affinity
    return affinity.translate(unary_union([tete, oreilles, buste, bras20(bras_, doigts)]), dx)
def plan20(t=0, bras_=1., doigts=1., monte=0., dx=0., double=0., fort=0., mange=0., ruban=True, verres=1., lui=True, gros=1., noir=False, sorti=1.):
    """monte : l'ombre entre par le bas ; dx : la lumière tourne ; double : une seconde lampe, cinq doigts ; fort : lumière plus dure ; mange : l'ombre couvre tout."""
    r = random.Random(3); s = fond(TN)
    q = lambda P, c, **k: p(poly([V3(*a) for a in P]), c, **k)
    def carreaux(ombre):
        """Mur du fond, plafond et sol : la même céramique, éclairée ou dans l'ombre."""
        r = random.Random(3); K = ('#0f3f45', '#0d3a40', '#124950', '#0c343a') if ombre else tuple(teinte(c, PA, .6*fort) for c in (TC, '#b7e2e0', '#9ad5d3', '#c6e8e6')); j = '#0a2b30' if ombre else '#63bcbb'; o = q([(-W_, 0, ZB), (W_, 0, ZB), (W_, H_, ZB), (-W_, H_, ZB)], j)
        a = W_*2/11; m = .035
        for l in range(10):
            for c in range(11):
                x, y = -W_+c*a, l*H_/10; k = r.choice(K); o += q([(x+m, y+m, ZB), (x+a-m, y+m, ZB), (x+a-m, y+H_/10-m, ZB), (x+m, y+H_/10-m, ZB)], k)
                if not ombre and r.random() < .28: o += q([(x+.09, y+H_/10-.1, ZB), (x+.3, y+H_/10-.1, ZB), (x+.09, y+H_/10-.3, ZB)], PA)
        o += q([(-W_, H_, ZB), (W_, H_, ZB), (W_, H_, 3), (-W_, H_, 3)], '#0c363b' if ombre else TU)
        for z in (8.6, 7.4, 6.4, 5.5): o += q([(-W_, H_, z), (W_, H_, z), (W_, H_, z-.07), (-W_, H_, z-.07)], '#0a2b30' if ombre else TF)
        o += q([(-W_, 0, ZB), (W_, 0, ZB), (W_, 0, 2), (-W_, 0, 2)], '#0a2024' if ombre else TF)
        for a_ in range(14):
            for b_ in range(12):
                if (a_+b_) % 2: x, z = -W_+a_*W_/7, ZB-b_*.68; o += q([(x, 0, z), (x+W_/7, 0, z), (x+W_/7, 0, z-.68), (x, 0, z-.68)], '#0d2a2f' if ombre else '#2a9a9c')
        return o+q([(-W_, 0, ZB), (W_, 0, ZB), (W_, .28, ZB), (-W_, .28, ZB)], '#081d21' if ombre else TF)+q([(-W_, 0, ZB), (W_, 0, ZB), (W_, .05, ZB), (-W_, .05, ZB)], NO)
    s += carreaux(False)
    # la lumière décroît vers les bords : trames, pas de halo
    cx, cy = V3(-1.5, 3.2, ZB)
    for k, R in enumerate((430, 560, 700, 860)): s += p(f'M-10 -10H1100V1400H-10Z{rond(cx, cy, R)}', f'url(#c{k})', op=.9).replace('<path ', '<path fill-rule="evenodd" ')
    cotes = ''.join(q([(x*W_, 0, ZB), (x*W_, H_, ZB), (x*W_, H_, 2), (x*W_, 0, 2)], NO)+q([(x*W_, 0, ZB), (x*W_, H_, ZB), (x*W_, H_, 8.9), (x*W_, 0, 8.9)], TN) for x in (-1, 1)); s += cotes
    # l'ombre immense, pliée au sol et au plafond
    from shapely import affinity
    zones = (box(-9, -9, 9, 0), box(-9, 0, 9, H_), box(-9, H_, 9, 12.4)); M = affinity.translate(silhouette_party(bras_, doigts, dx, sorti), 0, -monte)
    if gros > 1: M = affinity.scale(M, gros, gros, origin=(2.0, .6))
    net = 1 if gros <= 1 else max(0, 1-(gros-1)/.35)         # sa taille normale retrouvée : lunettes, ombre de Winston
    def trace(M):
        d = ''
        if mange > 0: M = M.buffer(7*mange, quad_segs=6)
        for Z in zones:
            I = M.intersection(Z).intersection(box(-W_, -4.2, W_, 20))
            for h in getattr(I, 'geoms', [I]):
                if h.geom_type == 'Polygon' and not h.is_empty: d += poly([pli(a) for a in h.segmentize(.3).exterior.coords])
        return d
    # son ombre à lui est toujours là, au sol et au mur ; la grande ombre la recouvre
    x, z = -2.0, 8.2; X, Y = V3(x, 0, z); k = FO/z*1.76/400
    wx, wy = V3(x*1.03+.35*dx, 0, ZB); s += '' if noir else p(poly([V3(x-.2, 0, z), V3(x+.2, 0, z), V3(x*1.03+.26+.35*dx, 0, ZB), V3(x*1.03-.26+.35*dx, 0, ZB)]), OMB)
    s += '' if noir else g(f'translate({wx+10:.2f} {wy:.2f}) scale({k*1.02:.4f})', p(OMBRE_LUI, TF))
    if double > 0: s += p(trace(affinity.translate(silhouette_party(bras_, doigts, dx), .315*double, -monte)), TF)
    s = carreaux(True)+cotes if noir else s+clip(trace(M), carreaux(True))
    net *= 1-rampe(0, .11, mange)
    if net > 0 and not noir:
        for x in (1.36, 2.12): s += p(poly(lissage([V3(x+u+dx, y-monte, ZB) for u, y in ((0, 4.42), (0, 4.82), (.1, 4.9), (.5, 4.9), (.58, 4.8), (.54, 4.44), (.42, 4.32), (.12, 4.32))], 6)), teinte('#0d3a40', teinte(TU, PA, .5*fort), net)) if monte < 4 else ''
        s += tr('M%.0f %.0fL%.0f %.0f' % (*V3(1.92+dx, 4.78-monte, ZB), *V3(2.14+dx, 4.78-monte, ZB)), teinte('#0d3a40', TU, net), 6) if monte < 4 else ''
    # Winston, minuscule, seul dans la lumière
    if lui: s += g(f'translate({X:.2f} {Y:.2f}) scale({k:.4f})', winston(ruban=t)+lisere(TC))
    # la grille d'évacuation et la lampe éteinte, contre le mur
    s += q([(1.0, 0, 6.6), (2.2, 0, 6.6), (2.2, 0, 5.9), (1.0, 0, 5.9)], NO)+''.join(q([(1.1+i*.2, 0, 6.5), (1.2+i*.2, 0, 6.5), (1.2+i*.2, 0, 6.0), (1.1+i*.2, 0, 6.0)], '#1b4a50') for i in range(5))
    return s


# ------------------------------------------------------------ 15 : le presse-papiers ; la chambre se courbe dans le verre
X0, Y0, R0 = 540, 600, 424
def lentille(q):
    x, y = q[0]/500, q[1]/500; d = math.hypot(x, y)
    if d < 1e-6: return X0, Y0
    k = math.sin(min(d, 1.35)/1.35*math.pi/2)/d; return X0+x*k*R0, Y0+y*k*R0
def L(P, c, **k): return p(poly([lentille(a) for a in Polygon(P).segmentize(24).exterior.coords]), c, **k)
def T(P, c, e): return tr('M'+'L'.join('%.1f %.1f' % lentille(a) for a in LineString(P).segmentize(24).coords), c, e)
def R_(x, y, w, h, c, **k): return L([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], c, **k)
def etreinte(t=0):
    """Deux silhouettes front contre front, coupées à la taille par le lit."""
    lui = [(-150, 250, 1), (-158, 120), (-150, 20), (-120, -34), (-84, -52), (-76, -74), (-92, -104), (-90, -146), (-56, -170), (-22, -158), (-10, -132), (-4, -118, 1), (4, -106, 1), (-8, -98), (-6, -88), (-12, -78), (-26, -66), (-36, -44), (-8, -14), (40, 30), (52, 70), (40, 100), (20, 110), (10, 250, 1)]
    elle = [(-6, 250, 1), (-2, 150), (-12, 90), (4, 30), (18, -12), (30, -34), (24, -48), (12, -56), (10, -66), (14, -74), (2, -88, 1), (10, -104), (16, -128), (40, -146), (74, -138), (90, -106), (86, -66), (96, -30), (92, 6), (112, 50), (116, 110), (104, 160), (124, 250, 1)]
    sw = 4*math.sin(1.7*t); P = lambda l, c: p(poly([lentille(a) for a in lissage([(x+10+sw*(250-y)/420, y+66+1.5*math.sin(2*t)*(250-y)/420)+tuple(z) for x, y, *z in l], 8)]), c)
    s = P(elle, NO)+P(lui, NO)
    s += P([(-94, -108), (-96, -150), (-58, -176), (-22, -164), (-12, -140), (-34, -146), (-52, -128), (-58, -98), (-78, -84)], PA)
    s += P([(-2, 122, 1), (54, 134), (112, 124, 1), (108, 148, 1), (54, 158), (-4, 146, 1)], VE)+P([(-150, 20), (-140, -10), (-118, -30), (-128, 0), (-138, 60), (-142, 150), (-152, 120)], '#5a1a12')
    return s+P([(98, 0), (112, 46), (116, 100), (104, 52)], '#5a1a12')
def corail(x, y, k):
    r = random.Random(11); B = []
    def br(x, y, a, l, w, n):
        x2, y2 = x+l*math.sin(a), y-l*math.cos(a); B.append((x, y, x2, y2, w))
        if n: [br(x2, y2, a+d+r.uniform(-.12, .12), l*r.uniform(.66, .84), w*.74, n-1) for d in (-.48, .42)]
    for a in (-.62, -.05, .5): br(0, 0, a, 74, 30, 3)
    s = ''.join(tr(f'M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}', VF, w+7) for a, b, c, d, w in B)+''.join(tr(f'M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}', VE, w) for a, b, c, d, w in B)
    s += ''.join(tr(f'M{a-w*.2:.0f} {b-4:.0f}L{c-w*.2:.0f} {d:.0f}', '#f08a72', max(3, w*.2)) for a, b, c, d, w in B if w > 14)
    return g(f'translate({x} {y}) scale({k})', s)
PORTE_FOND = p('M-900 1130H2200V2200H-900Z', '#240c09')+p('M-900 1112H2200V1136H-900Z', '#5c2015')+p('M1262 492H1558V1130H1262Z', '#0b0608')+p('M1286 516H1534V1130H1286Z', '#6d180b')+p('M1286 516H1534L1286 900Z', '#8a2413')
TROU = (247, -419, 578, 490)                                    # l'ouverture du cadre : le poste y tient tout juste
def baguette():
    """Le cadre noir et sa ficelle, pendu à un clou. Milieu en (536, -174)."""
    x, y, w, h = TROU; trou = f'M226 -440h620v532h-620ZM{x} {y}v{h}h{w}v{-h}Z'
    return tr('M536 -540L330 -432M536 -540L742 -432', '#0b0608', 5)+el(536, -540, 9, 9, '#c9a48f')+p(trou, NO).replace('<path ', '<path fill-rule="evenodd" ')+p('M846 -426h14v532h-620v-14h606Z', '#0c0e13')+carre(226, -440, 620, 7, '#39404d')+tr(f'M{x} {y+h}V{y}H{x+w}', '#05070a', 5)
def image_tableau(l=0., pup=0., rx=0., ry=0.):
    """La vieille église de Londres, sous verre. l : la lumière qui vient de derrière, par la lune et les fenêtres ; pup : la lune devient une pupille ; rx, ry : où elle regarde."""
    c = teinte('#e7c4b0', '#d9f3f1', l); s = carre(*TROU, '#c9a48f')+carre(270, -396, 532, 444, VF)+p('M270 -396H802V-250L270 -60Z', '#b52c19')
    if l > 0: s += lueur(676-46, -296-46, 92, 92, 150, 'gT', round(l, 3))
    s += el(676, -296, 46, 46, c); d = 'M270 48V-10L300 -34V-10H336V-46L362 -72L388 -46V-6H420V-24L436 -52V-196H428V-218H442L460 -318L478 -218H492V-196H484V-52L508 -24V4H548V-30H590V-62H606V-30H640V-8L676 -34L712 -8V-26H752V-2L802 -20V48Z'
    if pup > 0: s += el(676, -296, 46, 46, TU, op=round(pup, 3))+tr(f'M676 -342a46 46 0 1 0 .1 0Z', '#d9f3f1', 5)+el(round(676+rx, 2), round(-296+ry, 2), round(23*pup, 2), round(23*pup, 2), NO)+el(round(668+rx*.6, 2), round(-306+ry*.6, 2), round(6*pup, 2), round(6*pup, 2), PA)
    s += p(d, VN)+p(d, 'url(#hr)')+p('M446 -164H474V-112Q460 -128 446 -112Z', c)+el(460, -76, 13, 13, c)+tr('M460 -318V-350M450 -340H470', VN, 6)+''.join(p(f'M{x} {y}h9v14h-9Z', c) for x, y in ((312, 10), (352, -24), (370, 8), (524, 18), (562, -8), (600, 12), (668, 6), (690, 22), (730, -4), (772, 18)))
    return s+p('M270 -396L520 -396L270 -110Z', PA, op=.10)
def gravure(): return image_tableau()+baguette()
KG15 = 1.3; GRAV = (-1150-536*KG15, 470+201.5*KG15)              # le tableau est seul sur un pan de mur nu, à gauche de la fenêtre
def plan15(t=0, tableau='', derriere='', boule=True, dessus='', avant=None):
    """tableau : transformation de la gravure ; derriere : ce qu'elle cache ; boule : False une fois brisée."""
    r = random.Random(8); s = p('M-2800 -1200H2200V2600H-2800Z', '#5a1c11')
    for i in range(-15, 12): s += carre(i*188-30, -1200, 188, 3800, ('#5a1c11', '#641f13', '#521910')[i % 3])+carre(i*188-34, -1200, 9, 3800, '#2a0c08')+carre(i*188-25, -1200, 3, 3800, '#7a2a1c')      # les planches de la mansarde
    for _ in range(46): x, y = r.uniform(-2700, 2000), r.uniform(-900, 1650); s += el(round(x), round(y), 22, 11, '#3a120c')+tr(f'M{x-60:.0f} {y-22:.0f}Q{x:.0f} {y-34:.0f} {x+60:.0f} {y-20:.0f}', '#451509', 3)
    s += p('M-900 -1200H1700L-900 1600Z', VF, op=.0)+g(f'translate({GRAV[0]:.1f} {GRAV[1]:.1f}) scale({KG15})', derriere+g(tableau or 'translate(0 0)', gravure()))+dessus
    if avant is not None: return s+avant
    # la table de bois
    s += p('M-240 940H-190V1700H-240ZM1130 940H1180V1700H1130Z', '#0b0608')+p('M-260 900H1200V1420H-260Z', '#1d1012')+p('M-260 900H1200V916H-260Z', '#7a2a1c')
    for i in range(20):
        y = 930+i*i*1.1+i*7; a = r.uniform(-60, 400); s += tr(f'M{a:.0f} {y:.0f}C{a+200:.0f} {y+r.uniform(-9, 9):.0f} {a+420:.0f} {y+r.uniform(-9, 9):.0f} {a+r.uniform(500, 900):.0f} {y+r.uniform(-4, 6):.0f}', '#331a19', 4)
    if not boule: return s
    s += el(600, 1016, 470, 62, '#0b0608')+p('M716 1052C860 1030 990 1050 1040 1086C940 1112 790 1108 716 1052Z', '#3b1815')+p('M800 1066C880 1056 950 1068 976 1084C910 1096 840 1092 800 1066Z', '#57231b')     # la lumière que le verre concentre
    # la chambre, dans le verre
    b = rond(X0, Y0, R0); m1, m2 = teinte(PA, VE, .22), teinte(PA, VE, .32); q = R_(-700, -700, 1400, 1400, m1)
    for i in range(-7, 8): q += R_(i*84-20, -700, 38, 900, m2)
    q += L([(-700, 200), (700, 200), (700, 700), (-700, 700)], '#6f2115')+''.join(T([(i*90, 200), (i*230, 700)], '#4f170e', 5) for i in range(-6, 7))+R_(-700, 186, 1400, 18, PA)
    q += R_(-196, -390, 392, 420, NO)+R_(-176, -370, 352, 380, VE)+L([(-176, -120), (-176, -370), (176, -370), (176, -200)], '#f0644a')
    x, y = lentille((84, -262+9*(t-36.5 if t else 0))); q += el(x, y, 56, 56, PA)
    q += L([(-176, 10), (-176, -96), (-120, -96), (-120, -140), (-96, -140), (-96, -90), (-30, -120), (30, -84), (60, -84), (60, -130), (84, -130), (84, -76), (176, -110), (176, 10)], VF)+T([(-176, -190), (0, -168), (176, -196)], NO, 4)
    for x in (-130, -70, 60, 118): w_ = 7*math.sin(2.3*t+x*.03); q += L([(x-20, -182), (x+22, -180), (x+16+w_, -124), (x-14+w_, -126)], PA if x != 60 else NO)       # le linge sur le fil
    q += R_(-9, -380, 18, 400, NO)+R_(-180, -230, 360, 14, NO)+R_(-224, 18, 448, 26, PA)+R_(-224, 44, 448, 10, VF)
    for sg in (-1, 1):
        for i in range(4): q += L([(sg*(176+i*22), -410), (sg*(200+i*22), -410), (sg*(214+i*24), 120), (sg*(182+i*27), 120)], (VF, '#b52c19')[i % 2])
    q += R_(-330, -430, 660, 20, NO)
    x, y = lentille((388, -150)); q += el(x, y, 44, 48, NO)+el(x, y, 34, 38, PA)+tr(f'M{x} {y}V{y-24}M{x} {y}L{x+18*math.cos(.5+t):.1f} {y+18*math.sin(.5+t):.1f}', NO, 6)                 # l'horloge à douze heures
    q += R_(-440, 60, 110, 180, '#3a120c')+R_(-454, 50, 138, 16, NO)+L([(-400, 50), (-370, 50), (-376, 14), (-394, 14)], NO)+L([(-414, 14), (-356, 14), (-366, -52), (-404, -52)], '#f0a48f')    # la lampe à pétrole
    q += etreinte(t)
    q += L([(-300, 250), (330, 250), (430, 380), (-390, 380)], PA)+L([(-60, 250), (330, 250), (430, 380), (40, 380)], PO)+L([(-390, 380), (430, 380), (420, 520), (-380, 520)], '#b9b4a8')+L([(-390, 380), (430, 380), (428, 408), (-388, 408)], 'url(#hr)', op=.5)
    q += L([(-290, 226), (-130, 226), (-120, 268), (-312, 268)], '#ffffff')+T([(-250, 330), (-60, 300), (90, 344), (300, 312)], '#c9c6ba', 5)+T([(-200, 360), (20, 336), (240, 366)], '#c9c6ba', 5)
    # épaisseur du verre
    q += p(f'{b}{rond(X0+16, Y0-22, R0-26)}', NO, op=.30).replace('<path ', '<path fill-rule="evenodd" ')+p(f'{b}{rond(X0+36, Y0-52, R0-34)}', VF, op=.42).replace('<path ', '<path fill-rule="evenodd" ')
    q += corail(556, 1012, .96)
    s += clip(b, q)+tr(b, '#0b0608', 5)
    s += tr(f'M{X0-R0+14} {Y0+40}A{R0-14} {R0-14} 0 0 1 {X0+190} {Y0-R0+58}', PA, 7)+tr(f'M{X0+R0-26} {Y0+150}A{R0-10} {R0-10} 0 0 1 {X0+120} {Y0+R0-22}', '#f0a48f', 9)
    s += p('M196 520C214 396 288 300 384 250C318 320 262 420 246 524C240 552 196 548 196 520Z', PA)+p('M206 588C208 574 238 572 240 588C242 612 240 626 224 628C208 626 204 610 206 588Z', PA)
    return s


# ------------------------------------------------------------ 9 : l'encre quitte la page
HAUT = [(26, -10, 1), (34, -76), (12, -160), (-46, -232, 1), (-52, -190, 1), (-80, -190, 1), (-76, -148, 1), (-106, -140, 1), (-94, -102, 1), (-122, -88, 1), (-100, -56, 1), (-118, -36, 1), (-80, -8, 1), (-40, 14, 1)]
BAS = [(26, -4, 1), (24, 56), (-8, 124), (-72, 182, 1), (-74, 146, 1), (-100, 142, 1), (-92, 106, 1), (-120, 92, 1), (-102, 64, 1), (-124, 46, 1), (-100, 26, 1), (-108, 10, 1), (-74, 6, 1), (-40, 14, 1)]
def aile(k, c, c2):
    """k de 0 (haute) à 1 (basse) ; plumes découpées, couvertures plus claires."""
    P = [(mix(a[0], b[0], k), mix(a[1], b[1], k))+tuple(a[2:]) for a, b in zip(HAUT, BAS)]; cv = P[:3]+[tuple(mix(P[3][i], P[4][i], .3) for i in (0, 1))+(1,)]+[(mix(P[n][0], P[1][0], .42), mix(P[n][1], P[1][1], .42)) for n in (6, 8, 10)]+[P[-1]]
    return p(poly(lissage(P, 6)), c2)+p(poly(lissage(cv, 6)), c)
def oiseau_vol(k, noir=None):
    c1, c2, c3 = (noir,)*3 if noir else (VE, VF, '#6d180b')
    s = g('translate(30 -6) scale(.84 .9) skewX(-14)', aile(k, c2, c3))
    s += p('M108 -8L84 -18C68 -34 42 -30 20 -20C-16 -10 -60 2 -104 6L-168 -14L-146 10L-176 26L-104 26C-52 38 10 32 52 12C70 4 80 0 88 -4Z', c1)
    if not noir: s += p('M70 4C36 28 -40 34 -104 26C-60 18 -10 16 36 4C50 0 62 0 70 4Z', VF)+el(72, -15, 5, 5, NO)+p('M108 -8L88 -14L88 -5Z', PA)
    return s+aile(k, '#ea5236' if not noir else noir, c1 if not noir else noir)
OUV = [1.]                                                     # ouverture du cahier : 0 fermé et debout, 1 à plat
def _art(sg, a, b, d):
    """Point de contrôle : tourne autour de la reliure, du cahier fermé (a) au cahier ouvert (b)."""
    k = OUV[0]; ra, ta = math.hypot(*a), math.atan2(a[0], a[1]); rb, tb = math.hypot(*b), math.atan2(b[0], b[1]); r_, t_ = mix(ra, rb, k), mix(ta, tb, k); return 540+sg*r_*math.sin(t_), 900+d-r_*math.cos(t_)
def bord(d, sg, k=1.):
    f = 1-d/262*0; O = ((70*k, 200+.10*d), (290, 288+.14*d), (570, 200+.20*d)); e = d*.10+6; F_ = ((e, 200), (e+4, 420), (e, 640))
    return ((540, 900+min(d, 379)+max(0, d-379)*.35),)+tuple(_art(sg, a, b, d) for a, b in zip(F_, O))
def pt(d, sg, t):
    a, b, c, e = bord(d, sg); u = 1-t; return tuple(u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*e[i] for i in (0, 1))
def _bande(d0, d1, sg): return 'M%.0f %.0fC%.0f %.0f %.0f %.0f %.0f %.0fL%.0f %.0fC%.0f %.0f %.0f %.0f %.0f %.0fZ' % tuple(v for q in (*bord(d0, sg), *bord(d1, sg)[::-1]) for v in q)
def _arc(d, sg): return 'M%.0f %.0fC%.0f %.0f %.0f %.0f %.0f %.0f' % tuple(v for a in bord(d, sg) for v in a)


def cahier(o=1., encre=1.):
    """Le journal de Winston, vu du pied : dos rouge, plats marbrés. o : ouverture ; encre : lignes déjà écrites, de 0 à 1."""
    OUV[0] = o; s = ''
    for sg in (-1, 1):
        G = _bande(368, 462, sg); s += p(_bande(400, 504, sg), '#4a140c')+p(G, VF); mb = ''
        for n, d in enumerate(range(376, 470, 14)):
            P = [pt(d+11*math.sin(i*.9+n*1.3)+6*math.sin(i*2.3+n), sg, .10+i*.030) for i in range(31)]; mb += tr('M'+'L'.join('%.0f %.0f' % a for a in lissage(P, 3)[:-3]), [VN, VE, '#b83a26', VN][n % 4], 5 if n % 4 != 1 else 7)
        s += clip(G, mb)
    s += p('M492 1176C516 1198 530 1214 540 1232C550 1214 564 1198 588 1176L592 1262L562 1302H518L488 1262Z', VE)+tr('M502 1200L518 1284M578 1200L562 1284', VF, 6)
    for sg in (-1, 1):
        for k in range(13, -1, -1): s += p(_bande(0, 262+k*9*mix(.4, 1, o), sg), ([PA, PO, '#b9bdb4'] if sg < 0 else [PO, '#b4b8af', '#989d95'])[k % 3])
        page_ = _bande(0, 262, sg); q = p(page_, PA if sg < 0 else PO)
        for m, (t0, i) in enumerate(((.42, 0), (.30, 1), (.20, 2))):                                          # le creux de la reliure s'assombrit
            P = [pt(d, sg, t0+.05*math.sin(d/50)) for d in range(0, 280, 20)]; q += p(poly([(540, 880), *P, (540, 1180)]), 'url(#g%d)' % i)
        for d in range(44, 262, 31): q += tr(_arc(d, sg), '#8fcccb' if sg < 0 else '#79b3b3', 4)
        s += clip(page_, q)+tr(_arc(0, sg), '#ffffff' if sg < 0 else PA, 4)
    def ligne(d, t0, t1, n, a, b, c=NO, w=4):
        m_ = _f(a, b, encre); P = []
        for i in range(n*6+1):
            t = mix(t0, t1, i/(n*6)); x, y = pt(d, -1, t); h = 7+4*math.sin(i*1.7)+(11 if i % 11 == 0 else 0); P.append((x, y-5-h*(i % 2)))
        P = P[:int(len(P)*m_)]; t = ''; i = 0; R = random.Random(int(d))
        while i < len(P)-4:                                     # des mots, séparés par des blancs
            m = R.choice((6, 9, 12, 16)); K = P[i:i+m]; i += m+3
            t += 'M%.0f %.0f' % K[0]+''.join('Q%.0f %.0f %.0f %.0f' % (K[n][0]+3, K[n][1], (K[n][0]+K[n+1][0])/2, (K[n][1]+K[n+1][1])/2) for n in range(1, len(K)-1))
        return tr(t, c, w) if t else ''
    return s+(ligne(75, .97, .34, 15, 0, .4)+ligne(106, .97, .38, 14, .4, .75)+ligne(137, .97, .64, 8, .75, 1) if encre > 0 and o > .9 else '')


def porte_plume(): return g('translate(716 1262) rotate(-9)', p('M-10 10H300V30H-10Z', '#05070a')+p('M0 -8H250L300 0V6L250 12H0C-14 10 -14 -6 0 -8Z', '#2a3140')+p('M0 -8H250L300 -1H0Z', '#4a5468')+p('M-6 -9H-44L-92 2L-44 13H-6Z', PO)+tr('M-88 2H-48', NO, 4)+carre(-8, -10, 22, 24, VE))
def sous_pente(lum=1.):
    s = p('M-900 -900H2000V2300H-900Z', '#10131b')
    for i in range(-6, 16): s += p(f'M{i*140-60} -1000H{i*140-52}L{i*150-90} 1000H{i*150-100}Z', '#1b2029')
    s += p('M780 -1000H2000V1400H1010Z', TF)+p('M780 -1000H1100V1400H1010Z', 'url(#l1)')+p('M766 -1000H786L1016 1400H996Z', TC)+p('M850 -1000H2000V1400H1070Z', TU) if lum else ''
    return s+p('M-900 1130C250 1080 830 1080 2000 1130V2300H-900Z', '#0a0c11')+el(540, 1270, 640, 90, '#05070a')


ENCRE = [(30, 880), (110, 846), (180, 868), (262, 832), (330, 790), (384, 720), (404, 640), (398, 575)]
def plan9():
    s = sous_pente()+cahier()+porte_plume()
    P = lissage([(30, 880, 1)]+ENCRE[1:-1]+[(398, 590, 1)], 10)[:-9]; s += fil(P, NO, 15)+fil(P, VE, 11)
    O = [(424, 540, .70, -16, .04), (716, 520, .80, -4, .92), (262, 236, 1.06, -10, .98), (690, 290, 1.24, -12, .06)]
    for x, y, k, a, m in O: s += g(f'translate({x} {y}) rotate({a}) scale({k})', oiseau_vol(m))
    return s


M9 = MOTIFS+'<defs>'+''.join(_pts(f'g{k}', '#8a9a98', 11, r) for k, r in enumerate((1.7, 2.8, 4.0)))+'</defs>'
if __name__ == '__main__':
    P = {'9': plan9, '15': plan15, '20': plan20}; O = Path('out/orwell-pilotes'); O.mkdir(parents=True, exist_ok=True); N = sys.argv[1:] or list(P)
    for n in N: Image.fromarray(image(P[n](), M9)).save(O/f'{n}.jpg', quality=95)
