"""Livre 8 · trois autres idées pour « Shakespeare » (plan 18), dans la même image que les plans 15 à 19. Essais, non montés.
PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/propositions.py"""
from commun import *
from affiche import _f
def _navire(c, l):
    """Un galion, voiles gonflées."""
    s = p('M-176 -46C-150 -34 -120 -30 -92 -30H96C130 -30 160 -44 186 -74L166 26C150 44 120 52 84 52H-96C-130 50 -154 30 -164 0Z', c)+tr('M-164 -36C-140 -22 -112 -18 -92 -18H96C126 -18 150 -30 172 -52', l, 4)+tr('M-96 -30V-268M6 -30V-318M104 -30V-250M176 -66L262 -116', c, 9)
    for x, y, w, h in ((-96, -250, 52, 78), (-96, -160, 64, 96), (6, -300, 58, 92), (6, -196, 76, 118), (104, -232, 48, 72), (104, -148, 58, 86)): s += p(f'M{x-w} {y}Q{x} {y+8} {x+w} {y}Q{x+w+26} {y+h*.5} {x+w*1.06} {y+h}Q{x+8} {y+h*.74} {x-w*1.02} {y+h}Q{x-w+18} {y+h*.5} {x-w} {y}Z', c)+tr(f'M{x+w-3} {y+5}Q{x+w+19} {y+h*.5} {x+w} {y+h-5}', l, 3)
    return s+p('M6 -318L58 -332L6 -346ZM-96 -268L-52 -280L-96 -292Z', c)
_rg = lambda P: contour(lissage(P, 10), 40)
def retour(t): return rampe(37.55, 38.95, t)
def lune(t): j = retour(t); return teinte(NO, BC, j/.45) if j < .45 else teinte(BC, PC, (j-.45)/.55)      # l'astre revient : bleu, puis clair
def crane18(t, X=540, Y=560):
    """Le soleil devient un crâne, puis redevient le soleil, sans fondu. Le vent apporte deux traînées de nuage devant lui, elles se ramassent en orbites ; à la fin elles s'étirent et repartent dans le même sens. La mâchoire descend du disque et y remonte."""
    if not 37.7 < t < 41.3: return ''
    a, pl, z = rampe(38.42, 39.12, t), rampe(39.7, 40.3, t), _f(39.85, 41.28, t)**1.7-.8*(1-_f(37.7, 39.1, t))**1.4; pl = max(pl, 1-a); m = rampe(38.45, 39.15, t)*(1-rampe(39.7, 40.4, t)); s = ''
    if m > 0:
        s += dep(0, -132*(1-m), p('M400 652C392 700 420 736 456 742V790H624V742C660 736 688 700 680 652Z', lune(t)))
        s += ''.join(p(poly([(X+sg*(148-(148-x)*m), Y+76+(y-76)*m) for x, y in bez('M150 40Q120 80 138 120Q176 80 150 40', 24)]), PF) for sg in (-1, 1))
        s += p(''.join(f'M{X+sg*6} {Y+50}L{X+sg*(6+22*m):.1f} {Y+50+50*m:.1f}Q{X+sg*(6+8*m):.1f} {Y+50+56*m:.1f} {X+sg*(6-2*m):.1f} {Y+50+42*m:.1f}Z' for sg in (-1, 1)), NN)+tr(''.join(f'M{X-72+i*24} {Y+136+48*(1-m)*.5:.1f}v{48*m:.1f}' for i in range(7)), NN, 6*min(1, m*3))
    for sg in (-1, 1):
        orb = _rg([(sg*x, y) for x, y in ((18, 18), (26, -30), (66, -46), (108, -22), (110, 22), (72, 46))])
        fil_ = _rg([(sg*68+x, y) for x, y in ((-62, 5), (-20, -6), (50, -10), (120, -7), (205, 5), (130, 8), (50, 10), (-20, 9))])      # deux traînées de nuage, dans le sens du vent
        F = np.array(mix(orb, fil_, pl)); dx = 700*z; dy = (-86 if sg > 0 else 30)*pl; tr__ = lambda P: poly([(X+x+dx, Y+dy+y) for x, y in P])
        s += p(tr__(F), NN); k = .60*(1-rampe(0, .4, pl))
        if k > .02: M = F.mean(0)+(0, 4); s += p(tr__(M+(F-F.mean(0))*k), teinte(NN, BN, rampe(0, .5, k)))
    return s
def derriere18(t, v):
    if v == 2: return crane18(t)
    k = sort(38.5, 39.25, t); u = t-38.5
    if k <= 0: return ''
    if v == 1:                                                   # le navire passe devant l'astre
        return clip('M-400 -400H1500V800H-400Z', mets(mix(820, 640, _f(38.45, 40.4, t)), 738+5*S(t*2.4)+260*(1-k), .60, _navire(NN, BC), 6*S(t*1.9)))
    return ''
def sol18(t, v):
    k = sort(38.5, 39.25, t)
    if k <= 0: return ''
    if v == 1:                                                   # la crête devient la mer
        s = ''
        for j, (y, h, c) in enumerate(((772, 20, BF), (806, 26, VN), (850, 34, BN), (910, 44, VF), (990, 56, BF), (1090, 70, VN), (1220, 86, BN))):
            w = 90+j*34; d = (t*(60+j*16)*(1 if j % 2 else -1)) % (2*w); y_ = y+900*(1-rampe(38.4+.03*(6-j), 39.0+.03*(6-j), t)); s += p(f'M{-600+d:.0f} {y_:.0f}'+''.join(f'q{w*.5:.0f} {-h-6*S(t*2+i+j):.0f} {w} 0' for i in range(28))+'V1900H-600Z', c)+tr(f'M{-600+d:.0f} {y_:.0f}'+''.join(f'q{w*.5:.0f} {-h-6*S(t*2+i+j):.0f} {w} 0' for i in range(28)), (BC, VE)[j % 2], 3+j*.6)
        return s+p('M478 762L500 744L584 742L612 764L640 800H446Z', NN)+tr('M478 762L500 744L584 742L612 764', BC, 5)
    if v == 3:                                                   # il se tient sur une page immense
        o = rampe(38.5, 39.1, t); s = p('M-400 1900L330 752H540V1900Z', PF, op=o)+p('M1480 1900L750 752H540V1900Z', PC, op=o)+p('M540 752L500 1900H580Z', PN, op=o); L = lambda sg, a, q: (540+sg*(14+(196+(740-196)*q*1.02)*a), 752+ (1500-752)*q)
        for i in range(17):
            q = .02+(i/17)**1.7*.98; n = 1-.35*(i % 4 == 3)
            for sg in (-1, 1):
                if sg < 0 and .15 < q < .31: continue
                a, b = L(sg, .10, q), L(sg, .10+.76*n, q); s += tr(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}', PN, 1.6+9*q, o)
        a = L(-1, .50, .235); return s+g(f'translate({a[0]:.0f} {a[1]:.0f}) scale(1 .55) skewX(-22)', mots('SHAKESPEARE', 23, NO), o)+tr('M330 752H750', BC, 6, o)
    return ''
def devant18(t, v):
    if v != 1: return ''
    k = rampe(38.6, 39.2, t); s = ''
    for j, (y, h, c) in enumerate(((1130, 80, VN), (1290, 100, NN))): w = 240+j*60; d = (t*(130+j*50)) % (2*w); y_ = y+600*(1-k); s += p(f'M{-700+d:.0f} {y_:.0f}'+''.join(f'q{w*.5:.0f} {-h:.0f} {w} 0' for i in range(12))+'V1900H-700Z', c)+tr(f'M{-700+d:.0f} {y_:.0f}'+''.join(f'q{w*.5:.0f} {-h:.0f} {w} 0' for i in range(12)), (VE, BC)[j], 6)
    return s
if __name__ == '__main__':
    import sys, functools
    from plaine import plaine
    for v in (1, 2, 3): rendre(functools.partial(plaine, v=v), f'out/huxley8-prop{v}', 36.4, 39.8, motifs=MOTIFS)
