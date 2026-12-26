"""Livre 05, plan 24 : une porte rouge, toute simple ; la corne blanche la crève, puis on passe par le trou.
Même niveau de détail que les autres plans : des aplats, une moulure, presque pas de bois dessiné."""
from commun import *
from affiche import _f

COUP, CASSE = 49.94, 50.30                                            # la corne perce ; puis la bête charge et la porte vole en éclats
BOIS, BOIS_O = '#d8906a', '#8a3a22'                                   # le bois nu, là où il est cassé
CXP, CYP = 540, 560


def panneau(x, y, w, h):
    """Un panneau : une seule moulure, éclairée du haut à gauche, et un champ uni."""
    a = [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]; e = 26; b = [(x+e, y+e), (x+w-e, y+e), (x+w-e, y+h-e), (x+e, y+h-e)]
    return ''.join(p(poly([a[i], a[(i+1) % 4], b[(i+1) % 4], b[i]]), k) for i, k in enumerate((RM, '#a02a19', '#cf4a2c', '#7a1f12')))+p(carre(x+e, y+e, w-2*e, h-2*e), '#ad2e1b')


@lru_cache(None)
def face_porte():
    s = p(carre(-60, -160, 1200, 1700), RO)
    for x in (112, 598):
        for y, h in ((-190, 390), (302, 518), (932, 560)): s += panneau(x, y, 370, h)
    r = random.Random(21)
    for x, y, l in ((60, 330, 260), (36, 960, 300), (540, 40, 150), (528, 1010, 260), (1020, 380, 330), (1040, 1000, 220)): s += p(f'M{x} {y}Q{x+r.uniform(3, 8):.1f} {y+l/2} {x} {y+l}Q{x-2} {y+l/2} {x} {y}Z', '#9c2a19')      # quelques fils du bois
    return s


# ------------------------------------------------------------ le trou : le bois casse dans son fil, en longues échardes
TROU = [(-196, 40), (-168, -34), (-186, -96), (-142, -92), (-146, -214), (-104, -128), (-84, -292), (-46, -164), (-22, -232), (6, -176), (34, -356), (62, -178), (92, -246), (112, -140), (150, -190), (148, -84), (206, -60), (176, 6), (212, 84), (160, 92), (168, 196), (116, 122), (92, 262), (54, 140), (22, 214), (-8, 150), (-48, 306), (-70, 142), (-112, 206), (-122, 108), (-190, 132), (-160, 70)]
def ouvre(t):
    """La taille du trou : la corne l'ouvre d'un coup."""
    return mix(.34, 1.0, sort(COUP, COUP+.10, t))+.10*_f(CASSE-.10, CASSE, t)


def trou(t, z=1): k = ouvre(t)*z; return [(CXP+x*k, CYP+y*k) for x, y in TROU]
def zoom_porte(t): return 1+.07*max(0, t-49.5)


def fissures(t):
    """Le bois se fend de haut en bas, dans son fil."""
    u = t-COUP; s = ''
    if u <= 0: return s
    r = random.Random(6); k = 1-math.exp(-16*u)
    for x, sg, L in ((-84, -1, 300), (34, -1, 440), (-48, 1, 400), (92, 1, 300)):
        n = 9; P_ = [(CXP+x*ouvre(t)+r.uniform(-9, 9)*(j > 0), CYP+sg*(150+L*k*j/n)) for j in range(n+1)]; w = lambda j: 8*(1-j/n)+.6
        d = [(a-w(j), b) for j, (a, b) in enumerate(P_)]+[(a+w(j), b) for j, (a, b) in list(enumerate(P_))[::-1]]; s += p(poly([(a+5, b) for a, b in d]), BOIS_O)+p(poly(d), '#2a0d08')
    return s


@lru_cache(None)
def morceaux():
    """La porte cassée : des planches pointues autour du trou. Rend (contour, centre, direction)."""
    r = random.Random(12); n = 11; A = [i*2*PI/n+r.uniform(-.16, .16) for i in range(n)]; O = [(CXP+x*1.1, CYP+y*1.1) for x, y in TROU]; out = []
    def bord(a):
        m = min(O, key=lambda o: abs((math.atan2(o[1]-CYP, o[0]-CXP)-a+PI) % (2*PI)-PI)); return m
    def rayon(a, R0, R1): return [(CXP+R*C(a+.05*(-1)**k), CYP+R*S(a+.05*(-1)**k)) for k, R in enumerate(np.linspace(R0, R1, 5))]
    R1 = [r.uniform(430, 620) for _ in A]
    for i in range(n):
        a, b = A[i], A[(i+1) % n]+(2*PI if i == n-1 else 0); m = (a+b)/2; oa, ob = bord(a), bord(b); ka = O.index(oa); kb = O.index(ob); dedans = []; k = kb
        while k != ka and len(dedans) < 12: dedans.append(O[k]); k = (k-1) % len(O)
        ra, rb = rayon(a, math.hypot(oa[0]-CXP, oa[1]-CYP), R1[i]), rayon(b, math.hypot(ob[0]-CXP, ob[1]-CYP), R1[(i+1) % n]); pt = (CXP+(R1[i]+90)*C(m), CYP+(R1[i]+90)*S(m)); loin = lambda q_: (CXP+1500*C(q_), CYP+1500*S(q_))
        out += [([oa]+ra[1:]+[pt]+rb[:0:-1]+dedans, m, 0), ([ra[-1], loin(a), loin(m), loin(b), rb[-1], pt], m, 1)]
    return [(P, (sum(x for x, y in P)/len(P), sum(y for x, y in P)/len(P)) if e == 0 else (CXP+800*C(m), CYP+800*S(m)), m, e) for P, m, e in out]


def scene(t, corne='', dehors=''):
    """Tout le plan. corne : la corne de la bête, déjà à sa place dans l'image ; dehors : la rue derrière la porte, avec la bête à la même place."""
    from lot3 import eclat_bois
    u, v = t-COUP, t-CASSE; h = amorti(u, 26, 8, 44)+(4*S(60*t)*rampe(49.62, 49.9, t) if u < 0 else 0); Z = zoom_porte(t); G = lambda s: g(f'translate({h:.1f} {h*.6:.1f}) translate({CXP} {CYP}) scale({Z:.4f}) translate({-CXP} {-CYP})', s)
    if u <= 0: return G(face_porte())
    O = trou(min(t, CASSE)); r = random.Random(4); E = lambda s: ''.join(eclat_bois(CXP+q_*C(a), CYP+q_*S(a)+1100*w*w, (.45, .8, 1.15)[i % 3], i+7*w, 2*i+9*w, i*1.05+6*w, (RO, RM, BOIS)[i % 3], i) for w in (s,) for i in range(16) for a in (i*2*PI/16+.3,) for q_ in (170+1650*w*(.7+.05*(i*7 % 13)),)) if s < .75 else ''
    if v <= 0:
        bord_ = [(CXP+(x-CXP)+r.uniform(-1, 1)*13+(16 if x > CXP else -16), CYP+(y-CYP)*(1.10+r.uniform(-.03, .05))) for x, y in O]
        return G(face_porte()+fissures(t)+p(poly([(x+9, y+12) for x, y in bord_]), '#5a160c')+p(poly(bord_), BOIS)+p(poly(O), '#1a0906'))+clip(poly([(CXP+(x-CXP)*Z+h, CYP+(y-CYP)*Z+h*.6) for x, y in O])+carre(-100, -300, 1300, CYP+300+120), corne)+E(u)
    s = dehors; q = _f(0, .12, v)
    if q < 1: s += G(p(poly([(mix(x, CXP, q), mix(y, CYP+40, q)) for x, y in O]), '#1a0906'))+corne      # l'ombre du trou se retire derrière la bête ; la corne n'a pas bougé
    for i, (P_, (x, y), m, e) in enumerate(morceaux()):               # la porte vole vers nous et sort de l'image
        D = (520 if e else 760)*v+(4000 if e else 5200)*v*v; k = 1+1.5*v; a = (150+60*(i % 4))*(-1)**i*v; T_ = f'translate({x+D*C(m):.1f} {y+D*S(m)+500*v*v:.1f}) rotate({a:.2f}) scale({k:.3f}) translate({-x:.1f} {-y:.1f})'
        if D < 1500: s += G(g(T_, g('translate(10 13)', p(poly(P_), BOIS_O))+p(poly(P_), BOIS, BOIS, 9)+clip(poly(P_), face_porte())))
    return s+E(u)
