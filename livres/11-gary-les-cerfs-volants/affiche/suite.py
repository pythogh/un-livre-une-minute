"""Plans 5 à 11, d'un seul tenant. À chaque passage, une seule chose reste et un seul mouvement a lieu :
5 → 6 les lilas s'ouvrent ; 6 → 7 on s'approche ; 7 → 8 on recule, la scène était sur le cerf-volant ;
8 → 10 le cerf-volant ne bouge pas, la nuit tombe et le sol défile ; 10 → 11 la lune remplit l'image, puis se retire."""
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
PANIER = (432, 902)
def scene67(t):
    """Le sol, le soleil et Lila sont ceux du plan 5. Il arrive, il s'arrête ; puis la caméra avance vers le panier."""
    zb = math.exp(.034*(t-DEB[4]+.7)); k = douce(C6-.95, C6+1.0, t); zz = 2.05**k; q0 = lambda x, y: (540+(x-540)*zb, 640+(y-640)*zb); g0 = q0(*PANIER); G = (mix(g0[0], 540, k), mix(g0[1], 960, k)); z = zb*zz
    T_ = f'translate({G[0]-PANIER[0]*z:.3f} {G[1]-PANIER[1]*z:.3f}) scale({z:.5f})'; za = zz**.45*mix(1, zb, .8); Ta = f'translate({540*(1-za):.2f} {760*(1-za):.2f}) scale({za:.5f})'
    ci, so = fixe5(); A_, F_ = arbres5(); v = lambda i: R_(t, C5-.55+.05*i, C5+.45+.05*i); r = 196*zz**.42; sy = mix(640, 600, k)
    s = D([(-2500, -2500), (3600, -2500), (3600, 3900), (-2500, 3900)], '#7aa01c')+ci+el(540, sy, r, r, I)
    s += g(Ta, P.eclore(F_, R_(t, C5-.3, C5+.9))+''.join(P.pousse(x, v(i), y0) for i, (x, y0) in enumerate(A_)))
    xl, lu = ludo_marche(t, -72, 322, C5-.35, C5+2.80, 903, 262)
    f = ombre(540, 900, 17, 540, 1330, 74, VN, .8)+ombre(xl, 903, 15, xl-60, 1330, 66, VN, .8*R_(t, C5-.4, C5))
    return s+g(T_, D([(-3000, 1390), (4000, 1390), (4000, 4000), (-3000, 4000)], VS)+so+f+panier67()+au(540, 900, 2.45, fillette_n(I, VX, vent=6))+lu)
def panier67(): return ombre(PANIER[0], PANIER[1]+4, 34, PANIER[0]-14, 1120, 60, VN, .7)+au(*PANIER, .62, P.panier7())

# ------------------------------------------------------------ le cerf-volant qui porte leur souvenir
DISQUE = (540, 430, 372)
LOS = [(0, -100), (72, -18), (0, 100), (-72, -18)]
def souvenir(t, K_, C_, q, P_, r=0., cadre=1.):
    """Un losange de papier. Dessus, ce qu'il n'oublie pas."""
    d = poly3([(x*K_, y*K_) for x, y in LOS]); T_ = f'scale({q:.5f}) translate({-P_[0]:.2f} {-P_[1]:.2f})'
    s = clip(d, g(T_, scene67(t))+(D([(0, -100*K_), (72*K_, -18*K_), (0, 100*K_)], VN, .16*cadre) if cadre > .01 else ''))
    if cadre > .01: s += tr(d, DN, 4.6*K_*cadre)+tr(f'M0 {-100*K_:.1f}V{100*K_:.1f}M{-72*K_:.1f} {-18*K_:.1f}H{72*K_:.1f}', DN, 2.*K_*cadre)
    return g(f'translate({C_[0]:.2f} {C_[1]:.2f}) rotate({r:.3f})', s)
def vol(t): return 11*math.sin(1.05*t), 9*math.sin(1.4*t+1), 3.4*math.sin(.9*t+.4)           # le vent
def traine(x, y, t, k=1., vent=0.):
    """La queue du cerf-volant : un fil et quatre nœuds."""
    L = [(x+(26*math.sin(i*.8-2.6*t)+vent*i)*min(1, i/3)*k, y+i*30*k) for i in range(11)]; s = tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in lissage([(*L[0], 1), *L[1:-1], (*L[-1], 1)], 5)[:-5]), DN, 5*k)
    for n, i in enumerate((3, 5, 7, 9)): a, b = L[i]; s += au(a, b, .62*k, D([(0, 0), (-38, -20), (-34, 22)], (V, BL, AC, VP)[n])+D([(0, 0), (38, -20), (34, 22)], (VP, I, A, V)[n]), 12*(-1)**n)
    return s
K8 = 2.95
def cerf8(t, ancre, vent=0., tm=None):
    """Le cerf-volant devant le disque, son fil jusqu'à la main (ou la maison)."""
    dx, dy, r = vol(t); x, y = DISQUE[0]+dx, DISQUE[1]-6+dy; w = math.radians(r); bx, by = x-math.sin(w)*100*K8, y+math.cos(w)*100*K8
    fil_ = tr(f'M{bx:.1f} {by:.1f}Q{(bx+ancre[0])/2+30:.1f} {(by+ancre[1])/2+70:.1f} {ancre[0]:.1f} {ancre[1]:.1f}', I, 4)
    return fil_+traine(bx, by, t, 1., vent)+souvenir(tm or min(t, C7+.9), K8, (x, y), .245, (540, 742), r)
def avion8(x, y, k, r=0):
    """Un bombardier vu d'en dessous, le nez à droite."""
    s = S([(118, 0), (100, -11), (30, -14), (-90, -9), (-126, -4, 1), (-126, 4, 1), (-90, 9), (30, 14), (100, 11)], DN)
    for z in (-1, 1): s += S([(44, z*8, 1), (22, z*150), (8, z*158), (-4, z*150), (-14, z*8, 1)], DN)+S([(62, z*52), (56, z*44), (4, z*44, 1), (4, z*60, 1), (56, z*60)], DN)+S([(-92, z*4, 1), (-108, z*46), (-122, z*46), (-122, z*4, 1)], DN)
    return au(x, y, k, s, r)

# ------------------------------------------------------------ 8, 9 et 10 : un sol qui défile sous un cerf-volant immobile
def crete(x): return 1120+26*math.sin(x/300)
def monde(t, defile, nuit):
    """La campagne de Ludo, puis la Pologne : la même ligne d'horizon, dessinée sur toute la longueur du voyage."""
    X = range(-900, 3300, 60); a, b = teinte(VS, '#0a1f07', nuit), teinte(VN, DN, nuit); s = ''
    s += ''.join(P.arbre(x, crete(x)+8, h, teinte('#1c4a0f', '#071604', nuit), g_) for x, h, g_ in ((905, 210, 3), (1240, 150, 5), (1480, 230, 8)))
    s += P.manoir(2036, crete(2036)+14, 1.42)
    s += D([(x, crete(x)) for x in X]+[(3300, 1800), (-900, 1800)], a)+tr('M'+'L'.join(f'{x} {crete(x):.1f}' for x in X), teinte(V, '#5f8a1c', nuit), 5)
    for x, w in ((2292, 30), (2350, 22)):                                     # deux bouleaux : la Pologne
        R = random.Random(x); y = crete(x); s += S([(x-w*.62, y+26, 1), (x-w*.42, y-160), (x-w*.36, -140, 1), (x+w*.36, -140, 1), (x+w*.44, y-160), (x+w*.66, y+26, 1)], I)+''.join(S([(x+q*w*.40, yy), (x-q*w*.05, yy+4), (x+q*w*.40, yy+11)], DN) for yy, q in ((R.uniform(-40, y-40), R.choice((-1, 1))) for _ in range(17)))
    xl, yl = 262, crete(262)+34; s += D([(x, crete(x+500)+150) for x in X]+[(3300, 1800), (-900, 1800)], b)
    s += ombre(xl, yl, 15, xl-60, 1400, 60, VN, .7)+au(xl, yl, 2.0, enfant_n(teinte(I, VP, nuit), DN)); xg, yg = 1672, crete(1672)+40
    s += ombre(xg, yg, 18, xg-40, 1400, 70, DN, .7)+au(xg, yg, 2.05, lila_n(VP, .15, corps=DN))
    return g(f'translate({-defile:.2f} 0)', s), (xl+16-defile, yl-104)
def ciel8(nuit):
    x, y, r = DISQUE; return fond(teinte('#7aa01c', VN, nuit))+halo(x, y, 900, teinte(VP, '#2f6414', nuit), 6, mix(.17, .13, nuit))
def ancre11(t, zz=1.):
    """Le fil quitte la gauche du ciel et vient se nouer à la cheminée, pendant que la lune est seule."""
    x, y, _ = DISQUE; m = P.M11(648, 482); an = R_(t, C10-.35, C10+.55); return mix(-2600, x+(m[0]-x)*zz, an), mix(2300, y+(m[1]-y)*zz, an)
def cerf11(t, zz=1.): return cerf8(t, ancre11(t, zz))
def suite(t, onze=None):
    """De la fin du 7 au début du 11."""
    k8 = douce(C7-.75, C7+.85, t); nuit = R_(t, C8-.05, C8+1.15); de = 1300*douce(C8+.45, C8+2.35, t); lune = 3.25**(rampe(C10-.72, C10+.02, t)-rampe(C10+.02, C10+.98, t))
    x, y, r = DISQUE; s = ciel8(nuit)+el(x, y, r*lune, r*lune, I); zz = lune**1.05
    if t < C10+.02:
        m, main = monde(t, de, nuit); T_ = f'translate({x*(1-zz):.2f} {y*(1-zz):.2f}) scale({zz:.5f})'; s += g(T_, m) if zz > 1.0001 else m
    else: s += cerf11(t, zz)+onze(zz)
    maison = P.M11(648, 482); an = R_(t, C10-.35, C10+.55)
    if t < C10+.02: main = (x+(main[0]-x)*zz, y+(main[1]-y)*zz)
    ancre = (mix(main[0] if t < C10+.02 else -2600, maison[0] if zz < 1.0001 else x+(maison[0]-x)*zz, an), mix(main[1] if t < C10+.02 else 2300, maison[1] if zz < 1.0001 else y+(maison[1]-y)*zz, an))
    if k8 < 1:
        dx, dy, rr = vol(t); K_ = math.exp(mix(math.log(15.4), math.log(K8), k8)); C_ = (540+dx*k8, mix(830, y-6+dy, k8)); q = math.exp(mix(0, math.log(.245), k8)); f = rampe(.02, .35, k8); w = math.radians(rr*k8); bx, by = C_[0]-math.sin(w)*100*K_, C_[1]+math.cos(w)*100*K_
        fil_ = tr(f'M{bx:.1f} {by:.1f}Q{(bx+ancre[0])/2+30:.1f} {(by+ancre[1])/2+70:.1f} {ancre[0]:.1f} {ancre[1]:.1f}', I, 4)
        return s+fil_+traine(bx, by, t)+souvenir(t, K_, C_, q, (540, mix(830, 742, k8)), rr*k8, f)
    if t < C10+.02: s += cerf8(t, ancre, -16*(de/1300)*(1-de/1300)*4)
    for i, (y0, k, a) in enumerate(((470, .92, .0), (330, .74, .24), (640, .74, .24))):      # la guerre : trois ombres traversent le ciel
        u = (t-C8+.30-a)/2.0
        if 0 < u < 1: s += avion8(mix(-160, 1240, u), y0-130*u, k, -6)
    return s
