"""Livre 2 · plan 6, deux idées à choisir (images fixes). On ne quitte plus Meursault : il s'éloigne au 5, il s'assoit sur le muret au 6.
PYTHONPATH=outils python3 …/plan6.py"""
from lot20 import *
import lot20 as L20
from lot1 import cigarette, fumee, bol
OUT = 'out/camus-plan6'
AX, AY = 486, 926                                            # où il s'assoit, sur le muret au bord de la route
def assis6(x, y, k, t, sens=1, bol_=True):
    """Assis de profil, la cigarette à la main, le bol posé à côté. sens 1 : tourné vers la gauche."""
    mv = (-132, -520); q = homme(t=0, allure=(346, [(pli((0, 0), A, 158, 156, 1), A, 0) for A in ((-112, 172), (-152, 160))], (44, -352), mv, 1, 2))
    s = g('translate(0 330)', q)+g(f'translate({mv[0]-12} {mv[1]+324}) rotate(180)', cigarette(t, 92).replace(JO, JF))
    return g(f'translate({x} {y}) scale({k*sens} {k})', (g('translate(142 14) scale(.165)', bol(t)) if bol_ else '')+s), (x+sens*k*(mv[0]-116), y+k*(mv[1]+320))


# ------------------------------------------------------------ A : la nuit tombe, la caméra reste au ciel et s'approche de lui
NUIT6 = [(JA, '#122c52'), (JO, '#173660'), (JF, '#0c2040'), (BLE, '#1b3f6d'), (CR, '#5279ad'), (PAP, '#46699a'), (SAB, '#355786'), (BF, '#0a1a33'), (BL, '#123a70'), (INK, '#081226'), ('#5a3600', '#081226')]
def passe(a, b, k): m = teinte(a, '#c2571a', .30 if a in (CR, PAP, SAB) else .62); return teinte(a, m, 2*k) if k < .5 else teinte(m, b, 2*k-1)
def de_nuit(s, k):
    for i, (a, _) in enumerate(NUIT6): s = s.replace(f'"{a}"', f'"@{i}@"')
    for i, (a, b) in enumerate(NUIT6): s = s.replace(f'"@{i}@"', f'"{passe(a, b, k)}"')
    return s
def comblee():
    """La tombe refermée : la terre, la croix de bois, la gerbe."""
    x, y = FX+44, FY+16; return p(f'M{x-62} {y+2}L{x-118} {y+30}H{x-8}L{x+62} {y+2}Z', JF)+p(poly(lissage([(x-62, y+4, 1), (x-46, y-17), (x-4, y-24), (x+44, y-16), (x+62, y+4, 1)], 8)), JO)+croix_(CR, JF, INK).replace('<', '<', 1).join(('<g transform="translate(%d %d) scale(1.15)">' % (x-52, y-12), '</g>'))+gerbe(x+8, y+4, 1.)
def nuitA(k, z, ex, ey, assis=True, vide=True, t=13.4):
    d = L3.pays(t, 1)+clos()+(''.join(g(f'translate({x} {y}) scale({q})', f(c, JF, INK)) for f, x, y, q, c in sorted(DECOR, key=lambda a: a[2]) if f is not terre_)+comblee() if vide else '')
    s = de_nuit(d, k); fu = ''
    if assis: h, (cx, cy) = assis6(AX, AY, .118, t); s += h; fu = fumee(cx, cy, t, 74, CR, .30, .9)+el(cx+2, cy, 2.6, 2.6, JA)
    return fond(passe(JA, NUIT6[0][1], k))+g(f'translate({ex} {ey}) scale({z}) translate({-AX} {-AY})', s+fu)


# ------------------------------------------------------------ B : en plein jour, on descend à sa hauteur ; l'enterrement continue, tout petit, derrière lui
def jourB(t=13.4):
    s = fond(BL)+el(850, 250, 118, 118, JA)+p(poly(lissage([(-60, 470, 1), (160, 420), (420, 452), (700, 398), (960, 436), (1140, 410, 1), (1140, 900, 1), (-60, 900, 1)], 8)), JO)+p(poly(lissage([(-60, 520, 1), (240, 486), (560, 520), (860, 480), (1140, 505, 1), (1140, 1400, 1), (-60, 1400, 1)], 8)), JA)
    s += p(poly(lissage([(560, 512, 1), (430, 540), (210, 574), (190, 610), (420, 640), (660, 678), (860, 726), (1140, 830, 1), (1140, 742, 1), (900, 672), (680, 628), (420, 596), (330, 584), (470, 556), (580, 515, 1)], 8)), CR)
    q = [(520, 60, .5), (980, 90, .8), (900, 40, .55), (60, 150, .9), (700, 20, .4)]
    for x, y, k in q: y += 520; s += p(poly([(x, y), (x-70*k, y+20*k), (x-52*k, y+28*k), (x+10*k, y+6*k)]), JF)+tr(f'M{x} {y}V{y-20*k}', INK, 6*k)+el(x, y-42*k, 27*k, 30*k, BF)+el(x+8*k, y-52*k, 10*k, 11*k, BL)
    for x, y in ((60, 566), (92, 560), (124, 567), (78, 580), (112, 582)): s += g(f'translate({x} {y}) scale(.62)', croix_(CR, JF, INK))
    s += g('translate(30 584) scale(.7)', cypres_(BF, JF, INK))+g('translate(156 574) scale(.62)', cypres_(BF, JF, INK))+p('M196 636H268L258 652H184Z', INK)+g('translate(232 636) scale(.72)', terre_(JO, JF, INK))
    L19.forme(0); R = [(330+38*i, 640+3.2*i+.25*i*i) for i in range(9)]
    for i, (x, y) in enumerate(R):
        if i == 1: s += p(f'M{x-34} {y+6}h70l-16 12h-72Z', INK, op=.8)+L19.boite(x+2, y+8, L15.TAILLE*.9, 14.)
        else: s += g(f'translate({x} {y}) scale({"-" if i == 0 else ""}.088 .088)', ombre(homme(vide=INK), -1.3, .4, INK)+homme(vide=INK)+(g('translate(0 -716)', chapeau()) if i > 2 else ''))
    L19.forme(1); r = random.Random(5)
    for i in range(70):
        x, y = r.uniform(0, 1080), r.uniform(560, 840); s += touffe(x, y, .5+(y-560)/260, JF if i % 2 else JO) if y > 700 or x > 700 else ''
    # le muret, de près : il traverse l'image
    y0 = 860
    for j in range(5):
        x = -40-50*(j % 2); yy = y0+104*j
        while x < 1120:
            w = r.uniform(120, 210); c = CR if r.random() < .6 else PAP; s += carre(x, yy, w, 110, OMB_)+p(poly(lissage([(x+6, yy+8), (x+w*.5, yy+2), (x+w-6, yy+8), (x+w-4, yy+92), (x+w*.5, yy+100), (x+5, yy+94)], 8)), c)+p(poly(lissage([(x+6, yy+84), (x+w*.5, yy+88), (x+w-5, yy+80), (x+w-6, yy+94), (x+w*.5, yy+101), (x+6, yy+96)], 6)), SAB); x += w
    h, (cx, cy) = assis6(730, 858, .60, t); return s+p('M548 862L470 890H640L735 862Z', '#c9b27c')+h+fumee(cx, cy, t, 330, CR, 1.5, .95)


VUES = {'A1': lambda: L20.episode(11.9), 'A2': lambda: nuitA(.5, 1.95, 640, 760, vide=True), 'A3': lambda: nuitA(1, 2.3, 740, 800), 'B1': lambda: L20.episode(11.9), 'B2': jourB}
if __name__ == '__main__':
    from affiche import image
    os.makedirs(OUT, exist_ok=True)
    K = list(VUES); rendre(lambda t: VUES[K[round(t*15)]](), OUT, 0, 0, instants=[i/15 for i in range(len(K))])
