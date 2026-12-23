"""Livre 2 · 24 → 26, en grands aplats, sans machine. Un trait passe : l'ombre perd la tête, elle s'envole. « À mort » : la robe du procureur se referme.
La dernière ouverture monte vers le soleil et devient la lucarne de la cellule. PYTHONPATH=outils python3 …/lot12.py [instants…]"""
from lot11 import *
import lot11 as L11, lot3 as L3, lot2 as L2
from affiche import _f
OUT = 'out/camus-lot12'
T0, FIN_ = 57.60, 60.50
TRAIT, FERME, NOIR_ = 58.40, (58.92, 59.42), (59.34, 59.56)
# la robe : bras ouverts, puis bras qui descendent le long du cadre et se rejoignent sous lui
CLOS = [(540, 96), (470, 130), (380, 200), (180, 260), (-70, 420), (-70, 1420, 1), (541, 1420, 1), (541, 1110), (350, 1040), (285, 800), (350, 560), (730, 560), (795, 800), (730, 1040), (539, 1110), (539, 1420, 1), (1150, 1420, 1), (1150, 420), (900, 260), (700, 200), (610, 130)]
OUV = lissage([(541, 1176), (350, 1106), (285, 866), (350, 626), (730, 626), (795, 866), (730, 1106)], 14)


def robe(t):
    k, n = douce(*FERME, t), rampe(*NOIR_, t); bg, bd, inc = L3.plaide(t); w = lambda x: max(0, min(1, (abs(x-540)-90)/420))**1.25; P = []
    for i, (r, c) in enumerate(zip(L3.ROBE, CLOS)):
        x, y = mix(r[0], c[0], k), mix(634 if i in (10, 11) and k > 0 else r[1], c[1], k)      # le bas du buste quitte l'horizon sans passer devant
        if i < 5 or i > 16: x, y = mix(x, 540+(x-540)*2.2, n), mix(y, -420, n)      # les épaules montent : plus de ciel
        P.append((x, y)+((1,) if len(c) > 2 and k > .6 or len(r) > 2 and k <= .6 else ()))
    return [(x, y+66-(bg if x < 540 else bd)*w(x)*(1-k)) for x, y in lissage(P, 8)], inc*(1-k), k, n


def ombre25(t):
    """L'ombre au sol, coupée au cou ; la tête s'envole."""
    sy = mix(.94, .84, rampe(T0, 58.25, t))*(1+.015*S(2.2*t)); T = f'translate(540 880) scale(1.12 {sy:.4f})'; F = p(poly(L3.FACE), BF); c = 408
    if t < TRAIT+.06: s = g(T, F)
    else:
        u = _f(TRAIT+.06, 59.20, t); e = u**1.7; s = g(T, clip(f'M-300 -10H300V{c}H-300Z', F))
        if u < 1: s += g(f'translate({700*e:.1f} {16*min(1, u*8)-330*e:.1f})', g(T, g(f'rotate({62*e:.1f} 0 455)', clip(f'M-300 {c}H300V620H-300Z', F))))
    a, b = _f(TRAIT, TRAIT+.13, t), _f(TRAIT+.09, TRAIT+.24, t); y = 880+c*sy
    if a > 0 and b < 1: x0, x1 = mix(-60, 1160, b), mix(-60, 1160, a); s += p(f'M{x0:.0f} {y:.1f}L{(x0+x1)/2:.0f} {y-6:.1f}L{x1:.0f} {y:.1f}L{(x0+x1)/2:.0f} {y+6:.1f}Z', INK)
    return s


@lru_cache(None)
def _ouvs():
    a = contour(OUV, 160); return a, contour(OUV, 160)


def plan2526(t):
    z = 1+.006*(min(t, 59.56)-54.6); b = 14*S(2.6*t); k = douce(*FERME, t); T_ = lambda q: g(f'translate(560 1150) scale({z:.4f}) translate(-560 -1150)', q)
    sol = p('M-20 700Q540 660 1100 700V1500H-20Z', JA)+p('M-20 700Q540 660 1100 700V712Q540 672 -20 712Z', JO)+grains(-40, 1120, 800, 1390, 36, 4, JO)
    ciel = fond(PAP)+el(540, 350, 330, 330, JA); moi = g('translate(540 880) scale(.25)', homme(t=t, tete=4+3*S(1.4*t)))
    if t < NOIR_[1]:
        P, inc, k, n = robe(t); H_ = L3.mue(1, L3.angle(54.6))[1]; jus = f'rotate({inc:.2f} 540 900) translate(0 {b*.5*(1-k):.1f})'; op = 1-n
        rb = L3.RB(t); corps_ = g(jus, p(poly(P), rb)+g(f'rotate({-1.5*inc+2*S(1.9*t)*(1-k):.2f} 540 200)', (clip('M300 -200H780V198H300Z', p(poly(H_), teinte(INK, rb, n))) if rb != INK else p(poly(H_), INK))+(carre(494, 77, 92, 15, JA) if n <= 0 else p('M494 77H586V92H494Z', JA, op=op)))+g('translate(0 66)', p('M518 146H562L590 330H490Z', CR, op=op)+tr('M510 210H568M502 262H576', SAB, 6, op)))
        # bras ouverts, il est derrière l'horizon ; quand ils descendent, ils passent devant
        return T_(ciel+(corps_ if k <= 0 else '')+sol+ombre25(t)+moi+(clip('M-90 -500H1190V700Q540 660 -90 700Z', corps_)+(corps_ if k > .40 else clip('M-90 600H250V1500H-90ZM830 600H1190V1500H830Z', corps_)) if k > 0 else ''))
    # tout est noir, sauf l'ouverture : elle monte vers le soleil et se resserre en lucarne
    k = rampe(59.60, 60.14, t); A = _ouvs()[0]; n = len(A); O = []; cx, cy = 540, 880
    for x, y in A:
        x, y = 560+(x-560)*z, 1150+(y-1150)*z; a = math.atan2(y-cy, x-cx); u = max(abs(C(a))/80, abs(S(a))/90); O.append((mix(x, 770+C(a)/u, k), mix(y, 240+S(a)/u, k)))
    # la lucarne arrive à sa taille exacte, 160 × 180 : son cadre ne bouge plus ensuite
    X, Y = mix(540, 770, k), mix(880, 240, k); w_ = mix(255, 90, k); j = rampe(59.82, 60.08, t)
    m = rampe(60.10, 60.44, t); s = fond(teinte(L3.RB(t), BN, rampe(59.66, 60.0, t)))+(g('translate(0 0)', L2.cellule(t), m) if m > 0 else '')
    s += clip(poly(O), T_(ciel+sol+ombre25(t)+moi)+(fond(JA, j) if j > 0 else ''))
    br = rampe(59.86, 60.12, t); w = 13*br*mix(1.8, 1, k); s += clip(poly(O), ''.join(carre(X+d*w_/90-w/2, -20, w, 1300, BN) for d in (-40, 0, 40))) if br > 0 else ''
    return s


def episode(t): return plan2526(t) if T0 <= t < FIN_ else L11.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
