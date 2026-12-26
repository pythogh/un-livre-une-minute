"""Livre 2 · 10 → 11 : le film comique finit sur un iris, comme au temps du muet ; le rond de lumière devient le soleil, la salle s'enfonce et la plage est là.
PYTHONPATH=outils python3 …/lot10.py [instants…]"""
from lot9 import *
import lot9 as L9
from affiche import _f
OUT = 'out/camus-lot10'
E0, E1 = 19.30, 19.74                                        # la salle s'installe
IA, IB, IC = 20.84, 21.18, 21.26                              # l'iris se ferme, tient, puis s'envole


# la salle rit, mais doucement : l'œil doit rester sur l'écran
_rang = L1.rang
def rang_calme(t, *a): return _rang(.42*t, *a)
L1.rang = rang_calme


def rond10(t):
    """Centre et rayon : l'iris du film, puis le soleil."""
    hx = 150+216+26*S(3*t); r = mix(720, 158, _f(IA, IB, t)**.55); k = rampe(IC, 21.66, t)
    return mix(hx, EX, k), mix(408, EY, k)-24*S(math.pi*k), mix(r, ER*Z9, k), k


def plan1011(t):
    cx, cy, r, k = rond10(t); s = fond(BN)+carre(136, 96, 808, 518, INK); ecran = 'M150 110H930V600H150Z'
    if t < IC: s += clip(ecran, clip(rond(cx, cy, r), g('translate(150 110)', L1.film(t, 780, 490))))
    if t > IC:                                                 # le jour : un disque qui s'ouvre depuis le soleil
        R = r+1500*_f(IC+.03, 21.70, t)**1.5
        s += clip(rond(cx, cy, R), L9.plan1113(t, True)+g(CAM9, q11(t))) if R > r+2 else ''
        s += el(cx, cy, r, r, teinte(CR, JA, _f(IC, IC+.24, t))); o = 1-_f(IC, IC+.16, t)          # le blanc de l'écran se teinte, le bonhomme s'efface
        if o > 0: x_, y_, r_, _ = rond10(IC); s += clip(rond(cx, cy, r), g(f'translate({cx-x_:.1f} {cy-y_:.1f}) translate(150 110)', L1.film(t, 780, 490), o))
    b = 1-_f(IA, IB, t)                                        # le faisceau s'éteint avec l'image
    if b > 0: s += p('M500 930L150 600H930L584 930Z', '#ffe9b0', op=.34*b)+tr('M500 930L150 600M584 930L930 600', '#ffe9b0', 9*b)
    ri = abs(S(8.5*t))*12*(1-_f(IA-.1, IA+.1, t)); D = lambda d, a: 1000*_f(21.48+d, 22.02+d, t)**1.8*a
    s += g(f'translate(0 {D(.06, 1.0):.0f})', L1.rang(t, 700, .62, 11, 0, '#142c50')+carre(-40, 780, 1160, 900, '#142c50'))+g(f'translate(0 {D(.03, 1.0):.0f})', L1.rang(t, 800, .84, 9, .5, '#102444')+carre(-40, 960, 1160, 900, '#102444'))
    q = ''
    for c, n in ((BL, 0), (JF, 1)):
        X = 452 if n == 0 else 628; kk = 1.62; q += p(poly([(X+a*kk, 940+b_*kk-ri*n) for a, b_ in lissage([(-46, 300, 1), (-46, 200, 1), (-46, 46), (-20, 22), (20, 22), (46, 46), (46, 200, 1), (46, 300, 1)], 6)]), c)+el(X, 940-ri*n, 25*kk, 29*kk, '#1b2f52' if n == 0 else JA)+p(f'M{X-10*kk:.0f} {940+20*kk:.0f}h{20*kk:.0f}v{12*kk:.0f}h{-20*kk:.0f}Z', INK)
    return s+g(f'translate(0 {D(-.02, 1.0):.0f})', q)+g(f'translate(0 {D(0, 1.0):.0f})', L1.rang(t, 1160, 1.28, 7, .5, '#0a1830', (452, 628))+carre(-40, 1360, 1160, 900, '#0a1830')+L1.rang(t, 1310, 1.6, 6, .5, '#07111f'))


def q11(t):
    """Lui, au milieu du cœur."""
    d, c = lui9(t); x, y = X0-KP*d, Y0; return g(f'translate({x:.1f} {y:.1f}) scale({KP})', ombre(moi9(t, JF), -.20, .40, JF))+g(f'translate({x:.1f} {y:.1f}) scale({-KP} {KP})', moi9(t))


def episode(t):
    if 18.9 <= t < E0: return L9.episode(mix(18.9, 19.459, _f(18.9, E0, t)))          # ils se rejoignent un peu plus vite
    if E0 <= t < E1: return L1.plan10(t, rampe(E0, E1, t))
    if E1 <= t < 22.08: return plan1011(t)
    return L9.episode(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
