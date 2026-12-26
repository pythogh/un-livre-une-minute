"""Livre 05, plan 24 : une porte rouge, toute simple ; la corne blanche la crève, puis on passe par le trou.
Même niveau de détail que les autres plans : des aplats, une moulure, presque pas de bois dessiné."""
from commun import *
from affiche import _f

COUP, RECULE = 49.94, 50.30                                           # la corne perce ; puis la bête se retire et on voit la ville par le trou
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
    """La taille du trou : la corne l'ouvre d'un coup, puis la bête l'arrache en se retirant."""
    return mix(.34, 1.0, sort(COUP, COUP+.10, t))+.34*rampe(RECULE, RECULE+.24, t)


def trou(t, z=1): k = ouvre(t)*z; return [(CXP+x*k, CYP+y*k) for x, y in TROU]
def zoom_porte(t): return 1+.07*max(0, t-49.5)


def corne_jean():
    """La corne, blanche comme toutes celles de l'épisode. Origine au milieu de la base, 520 de haut."""
    d = 'M-124 96C-136 -40 -120 -250 48 -430C22 -310 70 -130 126 96Q0 146 -124 96Z'
    return p(d, CR)+clip(d, p('M48 -434C-8 -260 40 -60 34 170H160V-420Z', OM))


def fissures(t):
    """Le bois se fend de haut en bas, dans son fil."""
    u = t-COUP; s = ''
    if u <= 0: return s
    r = random.Random(6); k = 1-math.exp(-16*u)
    for x, sg, L in ((-84, -1, 300), (34, -1, 440), (-48, 1, 400), (92, 1, 300)):
        n = 9; P_ = [(CXP+x*ouvre(t)+r.uniform(-9, 9)*(j > 0), CYP+sg*(150+L*k*j/n)) for j in range(n+1)]; w = lambda j: 8*(1-j/n)+.6
        d = [(a-w(j), b) for j, (a, b) in enumerate(P_)]+[(a+w(j), b) for j, (a, b) in list(enumerate(P_))[::-1]]; s += p(poly([(a+5, b) for a, b in d]), BOIS_O)+p(poly(d), '#2a0d08')
    return s


def scene(t, z=1, dehors=''):
    """Tout le plan. z : la caméra entre dans le trou ; dehors : ce qu'on voit au travers, déjà dans le repère de l'image."""
    from lot3 import eclat_bois
    u = t-COUP; h = amorti(u, 26, 8, 44)+(4*S(60*t)*rampe(49.62, 49.9, t) if u < 0 else 0); Z = zoom_porte(t)*z; G = lambda s: g(f'translate({h:.1f} {h*.6:.1f}) translate({CXP} {CYP}) scale({Z:.4f}) translate({-CXP} {-CYP})', s)
    s = face_porte()
    if u <= 0: return G(s)
    O = trou(t); r = random.Random(4); bord_ = [(CXP+(x-CXP)*1.0+r.uniform(-1, 1)*13+(16 if x > CXP else -16), CYP+(y-CYP)*(1.10+r.uniform(-.03, .05))) for x, y in O]
    s += fissures(t)+p(poly([(x+9, y+12) for x, y in bord_]), '#5a160c')+p(poly(bord_), BOIS)+p(poly(O), '#1a0906')
    s = G(s); E = [(CXP+(x-CXP)*Z+h, CYP+(y-CYP)*Z+h*.6) for x, y in O]
    if dehors: s += clip(poly(E), dehors)
    rec = _f(RECULE, RECULE+.26, t)**1.5
    if rec < 1:                                                       # la bête : on n'en voit que la corne ; son corps, derrière, bouche le jour
        k = mix(.5, 1, sort(COUP, COUP+.10, t)); T_ = f'translate({CXP+8*S(23*t)*(1-rec):.1f} {CYP+40+900*rec:.1f}) scale({1-.25*rec:.3f})'; dedans = clip(poly(O), g(T_, p('M-420 440V-120C-300 -640 300 -640 420 -120V440Z', '#1a0906')))
        co = g(f'translate({CXP+4} {CYP+6+900*rec:.0f}) scale({(.30+.80*(k-.5)*2)*(1-.3*rec):.3f}) rotate({5*S(12*t):.1f})', corne_jean()); s += G(dedans+clip(poly(O)+(carre(-100, -300, 1300, 860) if rec < .36 else ''), co))
    for i in range(16):                                               # les éclats : le bois rouge et le bois nu
        a = i*2*PI/16+.3; q_ = 170+1650*u*(.7+.05*(i*7 % 13)); s += eclat_bois(CXP+q_*C(a), CYP+q_*S(a)+1100*u*u, (.45, .8, 1.15)[i % 3], i+7*u, 2*i+9*u, i*1.05+6*u, (RO, RM, BOIS)[i % 3], i) if u < .75 else ''
    return s
