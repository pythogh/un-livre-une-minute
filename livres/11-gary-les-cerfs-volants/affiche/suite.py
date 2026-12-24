"""Plans 5 à 11, d'un seul tenant. À chaque passage, une seule chose reste et un seul mouvement a lieu :
5 → 6 les lilas s'ouvrent ; 6 → 7 on s'approche ; 7 → 8 le cerf-volant passe devant nous et nous emmène ;
8 → 11 un seul vol au-dessus des champs, sous un astre qui ne bouge pas : la guerre, le manoir, la chaumière."""
import functools, json
import planches as P
from planches import *
from marche import en_marche, figure, manches, JOINT
_m = json.loads((Path(__file__).resolve().parents[3]/'voix/11-gary-les-cerfs-volants.timings.json').read_text())
DEB = [0.]+[next(w for w in m if w)[0] for m in _m['words'][1:]]+[79.15]
C5, C6, C7, C8, C9, C10, C11 = DEB[5:12]
def R_(t, a, b): return rampe(a, b, t)
@functools.lru_cache(None)
def fixe5():
    s = dict(TEMPS); TEMPS.update(u=None); s.pop('t', None); vt = TEMPS.pop('t', None); L = dict(couches(P.p05())); TEMPS.update(s)
    if vt is not None: TEMPS['t'] = vt
    return L['ciel'], L['sol']
@functools.lru_cache(None)
def arbres5():
    s = dict(TEMPS); TEMPS.update(u=None); L = dict(couches(bois(640, '', clair=1, near=0, g_=3))); TEMPS.update(s)
    return [(L[k], y) for k, y in (('b1g', 1020), ('b1d', 1020), ('t1g', 898), ('t1d', 898), ('b3g', 1280), ('b3d', 1280), ('t3g', 1158), ('t3d', 1158))], ''.join(re.findall(r'<g transform.*?</g>', L['feuillage'])[::2])

# ------------------------------------------------------------ Ludo à dix ans, de profil, sur la marche de la série
def gamin(c):
    def f(q):
        a, d = q['pan']; s = manches(q, c)
        s += S([(-9, -62, 1), (9.5, -62, 1), (12.5+.4*d, -35, 1), (0, -33.6), (-12.5+.4*a, -35, 1)], c)
        s += S([(-4, -106), (-11, -99), (-12, -80), (-13.6, -65), (-9.6, -57, 1), (10.4, -57, 1), (12.4, -66), (9.6, -82), (9.4, -97), (5, -106)], c)
        t = S([(-4, -104, 1), (-5, -112, 1), (5, -112, 1), (5, -104, 1)], c)+S([(-4, -108), (-10, -112), (-13, -121), (-11, -131), (0, -137), (9, -134), (12.4, -127), (12.8, -122.6), (16.6, -118.8), (13, -116.8), (12.8, -112.4), (9, -108.6), (3, -107)], c)
        t += S([(-14.4, -124.4), (-15.4, -134), (-5, -143), (8, -142), (15, -134.6), (25, -128.6, 1), (24, -125.4, 1), (12, -128), (0, -126.4)], c)
        return s+g(f"rotate({q['tete']-4:.2f} 0 -108)", t)
    return f
def ludo_marche(t, x0, x1, a, b, sol, taille, lum=I, corps=DN):
    x = [en_marche(t, x0, x1, a, b, sol, taille, elan=0, costume=gamin(c), c=c, largeur=.92) for c in (lum, corps)]
    s = g('translate(-2.6 -1)', x[0][1])+x[1][1]; v = R_(t, b-.5, b+.2)
    return x[0][0], (au(x[0][0], sol, taille/138, vivre(g(f'scale({138/taille:.5f}) translate({-x[0][0]:.2f} {-sol:.2f})', s), .7, 1.9*v)) if v > 0 else s)

# ------------------------------------------------------------ 6 et 7 : la clairière
PANIER, XL, XG = (540, 906), 650, 430                                        # au milieu, le panier ; elle à droite, lui à gauche
def scene67(t):
    """Le sol, le soleil et Lila sont ceux du plan 5. Il arrive, il s'arrête ; puis la caméra avance vers le panier."""
    u = t-(C5-.75); q = max(0., u-.0); k = q*q/2/.9 if q < .9 else q-.45; zz = math.exp(.092*k); z = math.exp(.034*(min(t, C5-.75)-DEB[4]+.7))*zz*math.exp(.034*max(0, u)*max(0, 1-max(0, u)/1.8)); G = (540, 640+(PANIER[1]-640)*z)
    T_ = f'translate({G[0]-PANIER[0]*z:.3f} {G[1]-PANIER[1]*z:.3f}) scale({z:.5f})'; za = zz**.55; Ta = f'translate({540*(1-za):.2f} {760*(1-za):.2f}) scale({za:.5f})'
    ci, so = fixe5(); A_, F_ = arbres5(); v = lambda i: R_(t, C5-.55+.05*i, C5+.45+.05*i); r = 196*zz**.30; sy = 640
    s = D([(-2500, -2500), (3600, -2500), (3600, 3900), (-2500, 3900)], '#7aa01c')+ci+el(540, sy, r, r, I)
    s += g(Ta, P.eclore(F_, R_(t, C5-.3, C5+.9))+''.join(P.pousse(x, v(i), y0) for i, (x, y0) in enumerate(A_)))
    xl, lu = ludo_marche(t, -64, XG, C5-.45, C5+2.85, 903, 262)
    f = ombre(XL, 900, 17, XL+42, 1330, 74, VN, .8)+ombre(xl, 903, 15, xl-42*R_(t, C5, C5+2.6), 1330, 66, VN, .8*R_(t, C5-.4, C5))
    return s+g(T_, D([(-3000, 1390), (4000, 1390), (4000, 4000), (-3000, 4000)], VS)+so+f+panier67()+au(XL, 900, 2.45*102/138, lila_age(0.))+lu)
def panier67(): return ombre(PANIER[0], PANIER[1]+4, 34, PANIER[0]-14, 1120, 60, VN, .7)+au(*PANIER, .62, P.panier7())

# ------------------------------------------------------------ 8 à 11 : on vole. Le sol est un plan vu de haut ; tout y est posé à sa distance
FX, FY, FO, HO = 540, 120, 900, 5.4                                              # le point de fuite, la focale, notre altitude
ASTRE = (806, 128, 100); LOIN = 24
D1, D2 = 27., 47.                                                                # le chemin jusqu'au manoir, puis jusqu'à la chaumière
def avance(t): return .10*(t-C7)+D1*rampe(C8+.0, C8+1.95, t)+(D2-D1)*rampe(C10-.85, C10+1.20, t)
def nuit8(t): return R_(t, C8-.25, C8+1.25)
def pose8(s, by, d, dz, y0=None):
    """Une chose dessinée à sa place d'arrivée (pied en by), posée dans le paysage ; dz : ce que l'on a parcouru, d : ce qu'il fallait parcourir."""
    zf = FO*HO/(by-FY); z = zf+d-dz
    if z > LOIN or z < .55: return ''
    k = zf/z; return g(f'translate({FX*(1-k):.2f} {FY*(1-k):.2f}) scale({k:.5f})', P.pousse(s, R_(LOIN-z, 0, 4.5), by))
def _rangs():
    R = random.Random(11); z = -3.; L = []
    while z < 112: d = R.uniform(1.5, 3.1); L.append((z, z+d)); z += d
    return L
RANGS = _rangs()
def echelle11(t): zf = FO*HO/(834-FY); return zf/(zf+D2+.7-avance(t))
def champs8(dz, nuit):
    """La marqueterie des champs, sous nous."""
    T_ = (V, '#5f8a1c', VS, VP, '#7aa01c', VN, '#a9c43c', '#4d7a18'); fo = lambda c: teinte(c, '#071604', .80*nuit); c_ = lambda x, z: (FX+FO*x/z, FY+FO*HO/z); s = D([(-20, 300), (1100, 300), (1100, 1400), (-20, 1400)], fo(VS))
    for j, (a, b) in sorted(enumerate(RANGS), key=lambda q: -q[1][0]):
        za, zb = b-dz, a-dz
        if zb > LOIN or za < 2.6: continue
        zb = max(zb, 1.7); za = min(za, LOIN+1); R = random.Random(j*7+3); x = -17+R.uniform(0, 2)
        while x < 17:
            xb = x+R.uniform(1.8, 4.2); o = lambda q, z, w: c_(q+.45*math.sin(w*1.1+j), max(1.6, z+.30*math.sin(q*.8+j))); cc = T_[R.randrange(8)]; ray, n = R.random() < .38, R.randint(4, 7); hai = [(R.random(), R.uniform(.05, .095)) for _ in range(R.randint(1, 4))]; g1 = R.randrange(999); xm = (x+xb)/2
            pt = [o(x, za, b), o(xm, za, b), o(xb, za, b), o(xb, zb, a), o(xm, zb, a), o(x, zb, a)]
            if max(q[0] for q in pt) > -40 and min(q[0] for q in pt) < 1120:
                s += D(pt, fo(cc))
                if ray and zb < 13: s += ''.join(tr(M(tuple(np.array(pt[0])*(1-u)+np.array(pt[2])*u), tuple(np.array(pt[5])*(1-u)+np.array(pt[3])*u)), teinte(fo(cc), VX, .22), max(1, 9/zb)) for u in [(q+.5)/n for q in range(n)])
                for u, r in hai: q = np.array(pt[5])*(1-u)+np.array(pt[3])*u; r_ = r*FO/zb; s += feuillage(q[0], q[1]-r_*.4, r_, teinte(VX, DN, nuit), g1)
            x = xb
    return s
def horizon8(nuit): return S([(-20, 330), (160, 296), (380, 318), (600, 290), (820, 316), (1000, 292), (1100, 306, 1), (1100, 352, 1), (-20, 352, 1)], teinte(VS, '#071604', nuit))
def ciel8(nuit): x, y, r = ASTRE; return fond(teinte('#a9c43c', '#143609', nuit))+halo(x, y, 720, teinte(I, '#2f6414', nuit), 6, mix(.14, .16, nuit))+nuage(250, 90, 470, teinte(I, '#0d280a', nuit))+nuage(520, 215, 380, teinte('#e3e9b4', '#0d280a', nuit))
def village8():
    s = ''.join(D([(q, 470), (q, 446-h), (q+w*.5, 430-h), (q+w, 446-h), (q+w, 470)], VX) for q, w, h in ((150, 40, 0), (196, 30, 12), (232, 44, 4), (320, 38, 8))); return s+D([(286, 470), (286, 420), (297, 372), (308, 420), (308, 470)], VX)
def garcon8(): return D([(790, 1010), (810, 1010), (650, 1160), (604, 1150)], VX, .7)+au(800, 1010, .95, enfant_n(I, DN))
def pologne8():
    """Le manoir, au milieu ; des buissons à ses pieds, la lumière de sa porte sur l'allée."""
    s = D([(516, 772), (564, 772), (700, 1180), (380, 1180)], BL, .34); R = random.Random(8)
    s += ''.join(feuillage(540+z*R.uniform(330, 440), 760+R.uniform(-14, 14), R.uniform(30, 62), R.choice((VX, '#0d280a', VN)), i) for i in range(9) for z in (-1, 1))+P.manoir(540, 772, 2.0)+pied8(236, 844, 772, 3, 1., ((478, 602),))
    return s+''.join(feuillage(540+z*R.uniform(110, 330), 776+R.uniform(-4, 10), R.uniform(18, 34), R.choice(('#0d280a', VN, VS)), i+40) for i in range(8) for z in (-1, 1))
def pied8(x0, x1, y, gr, k=1., libres=()):
    """Le pied d'une maison : la terre remuée, un rang de pierres, l'herbe haute contre le mur, un peu de lierre aux angles. libres : où passe la lumière d'une porte ou d'une fenêtre."""
    R = random.Random(gr); li = lambda x: any(a < x < b for a, b in libres); w = x1-x0
    s = S([(x0-90*k, y+16*k), (x0-30*k, y-10*k), (x0+w*.3, y-4*k), (x0+w*.7, y-5*k), (x1+34*k, y-10*k), (x1+96*k, y+14*k), (x1-w*.1, y+34*k), (x0+w*.5, y+26*k), (x0+w*.12, y+36*k)], '#081a05')
    x = x0-6
    while x < x1:                                                            # les pierres du soubassement, inégales
        l = R.uniform(20, 44)*k; h = R.uniform(15, 27)*k
        if not li(x+l/2): s += S([(x+2, y+8*k, 1), (x+1, y-h*.7), (x+l*.2, y-h), (x+l*.8, y-h*R.uniform(.86, 1.04)), (x+l-1, y-h*.6), (x+l-2, y+8*k, 1)], ('#2b1b10', '#38241a', '#1f140c', '#432d1c')[R.randrange(4)])
        x += l
    for z, xa in ((1, x0), (-1, x1)):                                        # le lierre qui monte aux angles
        for i in range(46): v = R.random(); s += P.feuille(xa+z*R.uniform(-10, 46)*k*(1-v*.7), y-150*k*v, R.uniform(9, 16)*k, R.uniform(0, 360), ('#123a0b', '#1c4a0f', '#0d280a', VS)[R.randrange(4)], .97)
    for i in range(int(w*.42)):                                              # l'herbe, devant et sur les côtés
        x = R.uniform(x0-84*k, x1+84*k)
        if li(x) and R.random() < .8: continue
        yy = y+R.uniform(4, 30)*k; h = R.uniform(20, 50)*k*(.55 if li(x) else 1); s += tr(''.join(f'M{x+j*4*k:.0f} {yy:.0f}q{R.uniform(-3, 3):.0f} {-h*.6:.0f} {(j+R.uniform(-.8, .8))*h*.2:.0f} {-h*R.uniform(.7, 1.1):.0f}' for j in (-1.4, -.4, .6, 1.5)), ('#123a0b', '#1c4a0f', VS, '#0d280a', '#2f6414')[R.randrange(5)], 3.4*k)
        if R.random() < .12: s += el(x, yy-h, 4*k, 3.6*k, (I, VP, BL)[R.randrange(3)])
    return s
ALLEE = [(812, 322), (900, 368), (1010, 428), (1150, 506)]
@functools.lru_cache(None)
def bouleau9(x, y, h, g_):
    """Un bouleau entier : tronc blanc, branches fines, feuillage en petites facettes, une touffe d'herbe au pied."""
    R = random.Random(g_); w = h*.026; b = R.uniform(-.03, .03)*h; X = lambda v: x+b*v*v
    s = S([(x-w*1.25, y+3, 1), (x-w*.8, y-h*.05), (X(.5)-w*.62, y-h*.5), (X(1)-w*.2, y-h*.95, 1), (X(1)+w*.2, y-h*.95, 1), (X(.5)+w*.62, y-h*.5), (x+w*.8, y-h*.05), (x+w*1.25, y+3, 1)], I)+S([(x+w*.1, y+2, 1), (X(.5)+w*.1, y-h*.5), (X(1), y-h*.94, 1), (X(1)+w*.2, y-h*.95, 1), (X(.5)+w*.62, y-h*.5), (x+w*1.2, y+3, 1)], IO)
    for _ in range(13): v = R.uniform(.05, .72); q = R.choice((-1, 1)); yy = y-h*v; s += S([(X(v)+q*w*.66, yy), (X(v)-q*w*.15, yy+w*.16), (X(v)+q*w*.66, yy+w*.44)], DN)
    for i in range(7): v = .42+.075*i; q = (-1)**i; l = h*(.20-.012*i); s += tr(f'M{X(v):.0f} {y-h*v:.0f}q{q*l*.5:.0f} {-l*.55:.0f} {q*l:.0f} {-l*.45:.0f}', DN, max(1.5, h*.006))
    for i in range(64): a = R.uniform(0, 2*math.pi); q = math.sqrt(R.random()); fx, fy = X(.75)+q*math.cos(a)*h*.19, y-h*.74+q*math.sin(a)*h*.29; s += P.feuille(fx, fy, h*R.uniform(.022, .042), R.uniform(0, 360), (VP, '#8aa05a', V, '#5f8a1c', VS, I)[min(5, int(R.random()**1.5*6))], .96)
    return s+tr(''.join(f'M{x+R.uniform(-3, 3)*w:.0f} {y+5:.0f}q{R.uniform(-3, 3):.0f} {-h*.02:.0f} {R.uniform(-.5, .5)*w*2:.0f} {-h*R.uniform(.03, .05):.0f}' for _ in range(9)), VS, max(2, h*.006))
def lila8(): return ombre(540, 1070, 12, 540, 1240, 34, DN, .75)+au(540, 1070, 1.30, lila_n(VP, .3, corps=DN))
def verdure11(k):
    """Autour de la chaumière : une haie, des arbres de chaque côté, des touffes et quelques fleurs."""
    R = random.Random(21+k); s = ''
    if k == 0:                                                               # la haie, derrière la maison
        for i in range(26): s += feuillage(-20+i*44, 742+R.uniform(-12, 12), R.uniform(38, 66), ('#0a1f07', '#0d280a', VN)[i % 3], i+3)
        for x, h, g_ in ((900, 330, 5), (1010, 400, 8), (60, 300, 12)): s += arbre(x, 760, h, '#0a1f07', g_, '#0b0705')
    elif k == 1:                                                             # contre les murs
        s += pied8(292, 756, 832, 8, .95, ((392, 472), (592, 668)))
        for i in range(12): z = (-1)**i; s += feuillage(540+z*R.uniform(232, 330), 838+R.uniform(-8, 12), R.uniform(24, 46), (VN, '#0d280a', VS)[i % 3], i+60)
        for i in range(26): s += el(540+(-1)**i*R.uniform(215, 340), 826+R.uniform(-26, 22), 3.6, 3.2, (VP, BL, I)[i % 3])
    else:                                                                    # devant, de part et d'autre de la lumière
        for i in range(16): z = (-1)**i; s += feuillage(540+z*R.uniform(330, 620), 1090+R.uniform(-30, 60), R.uniform(44, 92), (DN, '#071604', '#0a1f07')[i % 3], i+90)
        for i in range(40): x = 540+(-1)**i*R.uniform(300, 600); y = 1040+R.uniform(-30, 110); s += tr(f'M{x:.0f} {y:.0f}q{R.uniform(-4, 4):.0f} -24 {R.uniform(-14, 14)+onde(1.5, x*.01, 5):.1f} -{R.uniform(34, 64):.0f}', (VS, '#5f8a1c')[i % 2], 5)
    return s
def sapin(g_, c, l):
    """Un sapin, en trois ou quatre étages découpés."""
    R = random.Random(g_); s = D([(-6, 0), (6, 0), (4, -60), (-4, -60)], '#0b0705'); n = 5
    for i in range(n):
        y0 = -34-i*48; w = 62*(1-i/(n+.6))*R.uniform(.9, 1.1); s += S([(-w, y0+R.uniform(-4, 6), 1), (-w*.45, y0-24), (-w*.16, y0-62), (0, y0-82, 1), (w*.16, y0-62), (w*.45, y0-24), (w, y0+R.uniform(-4, 6), 1), (w*.4, y0-6), (0, y0+4), (-w*.4, y0-6)], c)+tr(f'M{-w*.9:.0f} {y0-2:.0f}Q{-w*.4:.0f} {y0-26:.0f} {-w*.12:.0f} {y0-62:.0f}', l, 2.6)
    return s
def touffu(g_, c, c2, l):
    """Un arbre rond : des masses de feuillage, et des feuilles prises dans la lune."""
    R = random.Random(g_); s = S([(-10, 2, 1), (-6, -70), (-5, -150, 1), (6, -150, 1), (7, -70), (12, 2, 1)], '#0b0705')
    for i in range(9): a = R.uniform(0, 6.28); q = R.random()**.5; s += feuillage(82*q*math.cos(a), -196+72*q*math.sin(a), R.uniform(38, 56), (c, c2)[i % 3 == 0], g_*9+i)
    for _ in range(26): a = R.uniform(2.6, 5.4); q = R.uniform(.45, 1.12); s += P.feuille(96*q*math.cos(a), -196+92*q*math.sin(a), R.uniform(7, 13), R.uniform(0, 360), (l, c2)[R.random() < .45], .95)
    return s
def buisson(g_, c, c2, l):
    R = random.Random(g_); s = ''.join(feuillage(R.uniform(-90, 90), -R.uniform(20, 70), R.uniform(40, 66), (c, c2)[i % 2], g_*7+i) for i in range(6))
    s += ''.join(P.feuille(R.uniform(-120, 120), -R.uniform(50, 128), R.uniform(8, 15), R.uniform(0, 360), (l, c2)[R.random() < .4], .95) for _ in range(16))
    return s+tr(''.join(f'M{x:.0f} 6q{R.uniform(-4, 4):.0f} -26 {R.uniform(-16, 16):.0f} {-R.uniform(36, 66):.0f}' for x in range(-126, 130, 14)), c2, 4)
def fleurs(g_):
    R = random.Random(g_); return tr(''.join(f'M{x:.0f} 4q{R.uniform(-4, 4):.0f} -26 {R.uniform(-14, 14):.0f} {-R.uniform(40, 84):.0f}' for x in range(-110, 112, 12)), VS, 4)+''.join(el(R.uniform(-112, 112), -R.uniform(38, 90), 6, 5.4, (I, VP, BL)[i % 3]) for i in range(9))
@functools.lru_cache(None)
def plant(kind, i):
    """Chaque espèce, haute de 300, le pied en (0, 0)."""
    if kind == 'bouleau': return bouleau9(0, 0, 300, 31+i)
    if kind == 'sapin': return sapin(i, ('#0d280a', '#123a0b', '#1a470f')[i % 3], ('#2f6414', '#4d7a18', VS)[i % 3])
    if kind == 'rond': return touffu(i+3, ('#0a1f07', '#0d280a')[i % 2], ('#11330b', '#1c4a0f')[i % 2], (VS, '#4d7a18', V)[i % 3])
    if kind == 'buisson': return buisson(i+5, ('#0a1f07', '#0d280a')[i % 2], ('#1c4a0f', VS)[i % 2], ('#4d7a18', V, VP)[i % 3])
    return fleurs(i)
def _jardin():
    """Où pousse chaque chose : (distance, écart, hauteur, espèce, variante). D'abord des bosquets dans les champs, puis la forêt de bouleaux et de sapins du manoir, puis le verger de la chaumière."""
    R = random.Random(17); L = []; add = lambda z, x, h, k: L.append((z, x, h, k, R.randrange(5))); M_, C_ = 34.85, 54.5; pm = lambda i: (-1)**i
    for i in range(34): z = 13+16*R.random()**.7; add(z, pm(i)*R.uniform(1.9+.5*R.random(), 7.5), R.uniform(1.5, 2.4), ('rond', 'sapin', 'buisson', 'bouleau')[R.randrange(4)] if z > 17 else 'rond')
    for i in range(60): add(M_+R.uniform(1.0, 8), R.uniform(-11, 11), R.uniform(3.0, 4.5), 'sapin' if R.random() < .72 else 'bouleau')      # la forêt, derrière
    for i in range(30): add(M_-R.uniform(-1.0, 5.6), pm(i)*R.uniform(3.7, 8), R.uniform(2.8, 4.1), 'sapin' if i % 3 else 'bouleau')          # et de chaque côté
    for i in range(18): add(M_-1.0-i//2*.62-R.uniform(0, .2), pm(i)*(2.72-.10*(i//2)+R.uniform(-.10, .16)), R.uniform(2.7, 3.5), 'bouleau')      # l'allée
    for i in range(22): add(M_-.7-i//2*.5, pm(i)*(1.75+R.uniform(-.10, .9)), R.uniform(.55, .95), 'buisson')
    for i in range(16): add(M_-1.2-i//2*.55, pm(i)*R.uniform(1.05, 1.45), R.uniform(.35, .5), 'fleurs')
    for i in range(30): z = R.uniform(41, C_-3.2); add(z, pm(i)*R.uniform(2.0, 7), R.uniform(1.4, 2.5), ('rond', 'buisson', 'rond')[i % 3])           # le verger
    for i in range(44): add(C_+R.uniform(.9, 7), R.uniform(-9, 9), R.uniform(2.3, 3.7), 'rond' if R.random() < .75 else 'sapin')
    for i in range(20): add(C_-R.uniform(-.6, 2.6), pm(i)*R.uniform(2.6, 5.5), R.uniform(1.5, 2.9), ('rond', 'buisson')[i % 2])
    for i in range(26): add(C_-R.uniform(.3, 2.7), pm(i)*R.uniform(1.75, 4.2), R.uniform(.45, .85), ('buisson', 'fleurs')[i % 2])
    for i in range(34): add(C_-R.uniform(2.3, 4.6), R.uniform(-3.4, 3.4), R.uniform(.24, .42), 'fleurs')                                    # l'herbe et les fleurs, devant
    return sorted(L, key=lambda q: -q[0])
JARDIN = _jardin()
def plante(q, dz):
    Z, X, H, k, i = q; z = Z-dz
    if not .75 < z < LOIN: return ''
    x, y, e = FX+FO*X/z, FY+FO*HO/z, FO*H/z/300
    if x+130*e < -20 or x-130*e > 1100: return ''
    return g(f'translate({x:.2f} {y:.2f}) scale({e:.5f})', P.pousse(plant(k, i), R_(LOIN-z, 0, 4.5), 0))
def avion8(x, y, k, r=0):
    """Un bombardier vu d'en dessus, le nez à droite."""
    s = S([(118, 0), (100, -11), (30, -14), (-90, -9), (-126, -4, 1), (-126, 4, 1), (-90, 9), (30, 14), (100, 11)], DN)
    for z in (-1, 1): s += S([(44, z*8, 1), (22, z*150), (8, z*158), (-4, z*150), (-14, z*8, 1)], DN)+S([(62, z*52), (56, z*44), (4, z*44, 1), (4, z*60, 1), (56, z*60)], DN)+S([(-92, z*4, 1), (-108, z*46), (-122, z*46), (-122, z*4, 1)], DN)
    return au(x, y, k, s, r)
def guerre8(t):
    """Trois ombres d'avions courent sur les champs, plus vite que nous ; la nuit vient derrière elles."""
    s = ''
    for x, a in ((-.25, 0.), (-2.3, .20), (1.9, .30)):
        u = (t-C8+.50-a)/1.95
        if 0 < u < 1: z = 2.5*(LOIN/2.5)**u; s += g(f'translate({FX+FO*x/z:.2f} {FY+FO*HO/z:.2f}) scale(1 .66)', g('scale(1)', avion8(0, 0, 12.5/z, -90), .92*(1-R_(u, .82, 1))))
    return s
def vol(t):
    """Tout ce qui est au sol et au ciel, en couches."""
    TEMPS.update(u=max(1e-6, t-C7+1.2), t=t); dz, n = avance(t), nuit8(t); d8 = avance(C7+2.)
    J = lambda a, b: ''.join(plante(q, dz) for q in JARDIN if a <= q[0] < b)
    return [('ciel', ciel8(n)), ('soleil', el(*ASTRE[:2], ASTRE[2], ASTRE[2], I)), ('sol', horizon8(n)+champs8(dz, n)+pose8(village8(), 470, d8, dz)+pose8(garcon8(), 1010, d8, dz)+guerre8(t)),
            ('verdure', J(54.6, 99)+(pose8(verdure11(0), 756, D2+.7, dz) if dz > D1+4 else '')), ('maison', pose8(P.maison11(), 834, D2+.7, dz)+pose8(verdure11(1), 846, D2+.7, dz) if dz > D1+4 else ''),
            ('arbre', J(41, 54.6)+(pose8(P.arbre11(), 1010, D2+.7, dz)+pose8(verdure11(2), 1120, D2+.7, dz) if dz > D1+4 else '')),
            ('manoir', J(34.86, 41)+(pose8(pologne8(), 772, D1+.4, dz) if D1-22 < dz < D1+10 else '')+J(32.6, 34.86)+(pose8(lila8(), 1070, D1+.4, dz) if D1-22 < dz < D1+10 else '')+J(0, 32.6))]
def oiseau8(x, y, K_, r):
    """Le cerf-volant oiseau, en papier translucide, et sa queue."""
    P = [(a+onde(1.5, i*.9, 9+5*i), b+onde(1.2, i*1.1, 6)) for i, (a, b) in enumerate(((470, 790), (560, 870), (500, 960), (590, 1040), (548, 1130)))]; s = tr('M450 700'+''.join(f'Q{(a[0]+b[0])/2+30} {(a[1]+b[1])/2-20} {b[0]} {b[1]}' for a, b in zip([(450, 700)]+P, P)), DN, 6)
    s += au(*P[0], 1.6, D([(0, 0), (-46, -26), (-42, 26)], V)+D([(0, 0), (46, -26), (42, 26)], VP)+el(0, 0, 9, 9, VS), -14)+au(*P[1], 1.5, D([(0, 0), (-46, -26), (-42, 26)], BL)+D([(0, 0), (46, -26), (42, 26)], I)+el(0, 0, 9, 9, A), 16)+feuille(*P[2], 48, 24, VP)+tr(M((P[2][0]-16, P[2][1]-46), (P[2][0]+16, P[2][1]+46)), VS, 4)+au(*P[3], 1.4, D([(0, 0), (-46, -26), (-42, 26)], AC)+D([(0, 0), (46, -26), (42, 26)], A), -12)+au(*P[4], 1.1, D([(0, 0), (-46, -26), (-42, 26)], V)+D([(0, 0), (46, -26), (42, 26)], VP), 20)
    s += au(450+onde(1.3, .5, 16), 470+onde(1.7, 1.1, 13), 4.3, re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1])*.5:.2f}"', oiseau_v(tt(), (I, VP, V, BL, AC, V))), -16+onde(1.1, 0, 4))
    return g(f'translate({x:.2f} {y:.2f}) rotate({r:.2f}) scale({K_/4.3:.5f}) translate(-450 -470)', s)
def fil8(x, y, K_, gx, gy): X, Y = x+20*K_/4.3, y+170*K_/4.3; return tr(f'M{gx:.1f} {gy:.1f}Q{(gx+X)/2+60:.1f} {(gy+Y)/2+90:.1f} {X:.1f} {Y:.1f}', I, 4)
def suite(t):
    """De la fin du 7 au début du 11."""
    TEMPS.update(u=max(1e-6, t-C7+1.2), t=t); u = t-C7; e = douce(-1.03, -.02, u); s_ = douce(.04, 1.42, u); w0 = math.radians(-16)
    if u < .04: K_, L_, E_, r = math.exp(mix(math.log(7.), math.log(31.), e)), (55, -28), (540, mix(2050, 690, e)), mix(-26, 0, e)
    else: K_, L_, E_, r = math.exp(mix(math.log(31.), math.log(4.3), s_)), (mix(55, 0, s_), mix(-28, 0, s_)), (mix(540, 450, s_), mix(690, 470, s_)), 0
    w = w0+math.radians(r); x = E_[0]-K_*(L_[0]*math.cos(w)-L_[1]*math.sin(w)); y = E_[1]-K_*(L_[0]*math.sin(w)+L_[1]*math.cos(w))
    if u < .02: return scene67(t)+oiseau8(x, y, K_, r)
    v = rampe(-.18, .95, t-C8)**1.6; x -= 760*v; y -= 1500*v; r -= 62*v; K_ *= 1-.35*v   # le vent de la guerre l'arrache
    m = 1+.55*(1-s_); sol = ''.join(q for n, q in vol(t) if n not in ('ciel', 'soleil')); L = dict(vol_ciel(t)); s = L['ciel']+L['soleil']+(g(f'translate({790*(1-m):.2f} {420*(1-m)+130*(1-s_):.2f}) scale({m:.5f})', sol) if m > 1.0005 else sol)
    if v < .995:
        zf = FO*HO/(948-FY); k = zf/max(.6, zf+avance(C7+2.)-avance(t)); gx, gy = FX+(803-FX)*k, FY+(948-FY)*k; gx, gy = 790+(gx-790)*m, 420+(gy-420)*m+130*(1-s_); q_ = R_(t, C8-.12, C8+.42); s += (fil8(x, y, K_, mix(gx, x+20*K_/4.3-60, q_), mix(gy, y+170*K_/4.3+190, q_)) if q_ < 1 else tr(f'M{x+20*K_/4.3:.1f} {y+170*K_/4.3:.1f}q20 90 -60 190', I, 4))+oiseau8(x, y, K_, r)
    return s
def vol_ciel(t): return [('ciel', ciel8(nuit8(t))), ('soleil', el(*ASTRE[:2], ASTRE[2], ASTRE[2], I))]
