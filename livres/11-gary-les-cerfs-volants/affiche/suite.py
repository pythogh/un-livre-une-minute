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
def bouleau8(x, y, w, g_):
    R = random.Random(g_); s = S([(x-w*.62, y+8, 1), (x-w*.42, y-w*4), (x-w*.38, -900, 1), (x+w*.38, -900, 1), (x+w*.44, y-w*4), (x+w*.66, y+8, 1)], I)+D([(x+w*.12, -900), (x+w*.38, -900), (x+w*.5, y), (x+w*.2, y)], IO)
    for _ in range(20): q = R.choice((-1, 1)); yy = R.uniform(-60, y-w); s += S([(x+q*w*.42, yy), (x-q*w*.1, yy+w*.1), (x+q*w*.42, yy+w*.3)], DN)
    return s
def pologne8(): return D([(352, 772), (424, 772), (760, 1120), (560, 1120)], BL, .30)+P.manoir(388, 772, 1.72)
def lila8(): return ombre(640, 1090, 17, 730, 1330, 52, DN, .7)+au(640, 1090, 1.85, lila_n(VP, .3, corps=DN))
def avion8(x, y, k, r=0):
    """Un bombardier vu d'en dessus, le nez à droite."""
    s = S([(118, 0), (100, -11), (30, -14), (-90, -9), (-126, -4, 1), (-126, 4, 1), (-90, 9), (30, 14), (100, 11)], DN)
    for z in (-1, 1): s += S([(44, z*8, 1), (22, z*150), (8, z*158), (-4, z*150), (-14, z*8, 1)], DN)+S([(62, z*52), (56, z*44), (4, z*44, 1), (4, z*60, 1), (56, z*60)], DN)+S([(-92, z*4, 1), (-108, z*46), (-122, z*46), (-122, z*4, 1)], DN)
    return au(x, y, k, s, r)
def guerre8(t):
    """Trois ombres d'avions courent sur les champs, plus vite que nous ; la nuit vient derrière elles."""
    s = ''
    for x, a in ((-.25, 0.), (-2.3, .20), (1.9, .30)):
        u = (t-C8+.42-a)/1.65
        if 0 < u < 1: z = 2.5*(LOIN/2.5)**u; s += g(f'translate({FX+FO*x/z:.2f} {FY+FO*HO/z:.2f}) scale(1 .66)', g('scale(1)', avion8(0, 0, 9.6/z, -90), .72*(1-R_(u, .8, 1))))
    return s
def vol(t):
    """Tout ce qui est au sol et au ciel, en couches."""
    TEMPS.update(u=max(1e-6, t-C7+1.2), t=t); dz, n = avance(t), nuit8(t); d8 = avance(C7+2.)
    return [('ciel', ciel8(n)), ('soleil', el(*ASTRE[:2], ASTRE[2], ASTRE[2], I)), ('sol', horizon8(n)+champs8(dz, n)+pose8(village8(), 470, d8, dz)+pose8(garcon8(), 1010, d8, dz)+guerre8(t)),
            ('manoir', pose8(bouleau8(930, 700, 22, 4), 700, D1+.4, dz)+pose8(pologne8(), 772, D1+.4, dz)+pose8(bouleau8(214, 960, 40, 7), 960, D1+.4, dz)+pose8(lila8(), 1090, D1+.4, dz)+pose8(bouleau8(1000, 1210, 62, 9), 1210, D1+.4, dz) if D1-22 < dz < D1+10 else ''),
            ('maison', pose8(P.maison11(), 834, D2+.7, dz) if dz > D1+4 else ''), ('arbre', pose8(P.arbre11(), 1010, D2+.7, dz) if dz > D1+4 else '')]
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
