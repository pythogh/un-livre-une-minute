"""Livre 2 · 13 (l'éclipse devient une alliance) et 13 → 14 (on passe dans l'anneau, c'est la nuit de Raymond), et l'ordre de l'épisode.
PYTHONPATH=outils python3 …/lot8.py [instants…]"""
from lot7 import *
import lot7 as L7
from affiche import _f
OUT = 'out/camus-lot8'
EX, EY, ER, LR, RO = 540, 470, 222, 224, 266                 # soleil ; alliance : bord intérieur, bord extérieur


def noir13(t):
    """L'ombre de l'éclipse : un bord net qui traverse le pays de gauche à droite."""
    x = mix(-420, 1500, rampe(27.02, 27.66, t)); return f'M-900 -700H{x:.0f}C{x+210:.0f} 200 {x+210:.0f} 900 {x-60:.0f} 1700H-900Z'


def sol13(c, l): return p('M-700 1000Q540 950 1800 1000V2200H-700Z', c)+p('M-700 1000Q540 950 1800 1000V1012Q540 962 -700 1012Z', l)


def gens13(t, omb, nuit):
    s = ''; d = 1-.75*nuit; pr = 1-nuit
    lev = -13*rampe(26.95, 27.4, t)                           # elle lève la tête vers le ciel ; lui, non
    F = lambda v=None: teinter(femme(t, v, -lev+1.2*S(2*t), 0), [] if v else [(JA, CR), (JO, SAB)])
    b = rampe(27.10, 27.36, t)*(1-rampe(27.66, 27.95, t)); mv = (mix(-104, -74, b), mix(-556, -636, b)); H = lambda v=None: homme(t=t, mav=mv, mar=(16, -346), vide=v, tete=3)
    K = .40
    if pr > .02: s += g(f'translate(650 1170) scale({K})', ombre(F(omb), .30, .42*pr, omb))+g(f'translate(400 1190) scale({K})', ombre(H(omb), -.22, .42*pr, omb))
    s += g(f'translate(650 1170) scale({K})', F())+g(f'translate(400 1190) scale({K})', H()+g(f'translate({mv[0]-24:.0f} {mv[1]-10:.0f}) rotate(180)', cigarette(t, 90)))
    return s+fumee(400+K*(mv[0]-114), 1190+K*(mv[1]-16), t, 230, CR, 1.2)


def plan13e(t):
    m = 1-(1-_f(26.62, 27.74, t))**1.9; mx = mix(-690, 0, m); my = mix(120, 0, m); N = _f(27.02, 27.66, t); nd = noir13(t); r = random.Random(6)
    s = carre(-700, -800, 2500, 3000, BL)+(clip(nd, carre(-700, -800, 2500, 3000, BN)) if N > 0 else '')
    if N > 0: s += clip(nd, ''.join(el(r.uniform(-60, 1140), r.uniform(-60, 900), a, a, MER) for a in [r.choice((2.5, 3, 4, 5)) for _ in range(80)]))
    s += el(EX, EY, ER, ER, JA)+el(EX+mx, EY+my, LR, LR, BN)
    s += sol13(JA, JO)+(clip(nd, sol13(NUIT, '#2b63a8')) if N > 0 else '')
    e = _f(27.70, 28.12, t); br = S(math.pi*e)**.7 if 0 < e < 1 else 0      # la dernière lumière : le diamant
    dia = sort(27.72, 27.92, t)
    if dia > 0:
        X, Y = EX, EY-ER-4; s += tr(f'M{EX-306} {EY-60}A312 312 0 0 1 {EX-130} {EY-283}', '#ffe08a', 13, min(1, dia))
        s += g(f'translate({X} {Y}) scale({1.25*dia:.3f})', p('M0 -62L-50 -8L0 50L50 -8Z', '#ffffff')+p('M0 -62L-19 -8L0 50L19 -8Z', MER))
        if br > .02: s += g(f'translate({X} {Y-6}) rotate({22*e:.1f}) scale({.62*br:.3f})', p('M0 -190Q11 -11 150 0Q11 11 0 190Q-11 11 -150 0Q-11 -11 0 -190Z', '#ffffff'))
    s += gens13(t, teinte(JF, BN, N), N)
    if t < 27.05:                                               # l'écume de la vague est déjà le blanc de sa robe : on recule
        k = douce(26.44, 27.04, t); s = g(L1.vers(t, 26.44, 27.04, (44, 640, 1072), (1.0, 540, 680)), s)
    return s


def plan1314e(t):
    """On passe dans l'alliance : derrière, c'est la nuit, et une seule fenêtre allumée."""
    k = _f(28.06, 28.72, t); k2 = k*k*(3-2*k); z = zoom(1, 5.2, k**1.5)
    ze = zoom(.30, 1.0, douce(28.02, 29.10, t))*(1+.03*_f(29.3, 32, t)); w = rampe(28.1, 29.1, t); cam = f'translate(540 {mix(EY, 640, w):.1f}) scale({ze:.4f}) translate({-mix(710, 540, w):.1f} {-mix(545, 700, w):.1f})'
    ch = sum(amorti(t-u, 1, 6, 30) for u in L1.COUPS); s14 = carre(-20, -20, 1120, 1400, '#0f2747')+L1.plan14(t, None, None, cam, (teinte(JA, '#ffd15a', max(0, .5*ch)), JO, 1))
    if k >= 1: return s14
    Y = mix(EY, 640, k2); s = g(f'translate(540 {Y:.1f}) scale({z:.4f}) translate({-EX} {-EY})', plan13e(t)); a = rampe(28.06, 28.24, t)
    return s+clip(rond(EX, Y, LR*z-1), g('translate(0 0)', s14, a)) if a > .01 else s


def episode(t):
    if 26.50 <= t < 28.06: return plan13e(t)
    if 28.06 <= t < 32.02: return plan1314e(t)
    return L7.episode(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
